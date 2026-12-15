#!/usr/bin/env python3
"""capture.py URL "exact phrase" out_prefix
Opens the real page in headless Chrome, hides pictures and pop-ups (no faces), finds the phrase,
saves out_prefix.png (screenshot) and out_prefix.json (boxes of the phrase). Fails if the phrase is absent."""
import base64, json, os, socket, struct, subprocess, sys, tempfile, time, urllib.request

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

class WS:
    def __init__(self, url):
        host, path = url[5:].split("/", 1); h, p = host.split(":")
        self.s = socket.create_connection((h, int(p)), timeout=90); self.buf = b""; self.n = 0
        self.s.sendall((f"GET /{path} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                        f"Sec-WebSocket-Key: {base64.b64encode(os.urandom(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        while b"\r\n\r\n" not in self.buf: self.buf += self.s.recv(65536)
        self.buf = self.buf.split(b"\r\n\r\n", 1)[1]
    def take(self, n):
        while len(self.buf) < n:
            d = self.s.recv(1 << 20)
            if not d: raise OSError("closed")
            self.buf += d
        out, self.buf = self.buf[:n], self.buf[n:]
        return out
    def recv(self):
        data = b""
        while True:
            a, b = self.take(2); n = b & 127
            if n == 126: n = struct.unpack(">H", self.take(2))[0]
            elif n == 127: n = struct.unpack(">Q", self.take(8))[0]
            data += self.take(n)
            if a & 128: return json.loads(data)
    def call(self, method, **params):
        self.n += 1
        msg = json.dumps({"id": self.n, "method": method, "params": params}).encode()
        n = len(msg); mask = os.urandom(4)
        head = bytes([0x81]) + (bytes([128 | n]) if n < 126 else bytes([254]) + struct.pack(">H", n) if n < 65536 else bytes([255]) + struct.pack(">Q", n))
        self.s.sendall(head + mask + bytes(c ^ mask[i % 4] for i, c in enumerate(msg)))
        while True:
            r = self.recv()
            if r.get("id") == self.n:
                if "error" in r: raise RuntimeError(r["error"])
                return r["result"]

JS = r"""(phrase) => {
  const st = document.createElement('style');
  st.textContent = 'html{scroll-behavior:auto!important} video,iframe,ins,[class*="advert" i],[id*="banner" i],[class*="banner" i],[id^="sp_message"],#siteNotice,.vector-sticky-header{display:none!important} html,body{overflow:auto!important}';
  document.head.append(st);
  document.querySelectorAll('*').forEach(e => { const s = getComputedStyle(e); if (e !== document.body && (s.position === 'fixed' || (s.position === 'sticky' && e.getBoundingClientRect().height < 400))) e.style.display = 'none';
    });
  const norm = c => c.replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/ /g, ' ');
  const want = norm(phrase);
  for (const el of document.querySelectorAll('p,li,h1,h2')) {
    const nodes = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let full = '';
    while (w.nextNode()) { nodes.push([w.currentNode, full.length]); full += norm(w.currentNode.data); }
    const i = full.indexOf(want); if (i < 0 || !el.getClientRects().length) continue;
    const at = k => { let j = nodes.length - 1; while (nodes[j][1] > k) j--; return [nodes[j][0], k - nodes[j][1]]; };
    const r = document.createRange(); r.setStart(...at(i)); r.setEnd(...at(i + want.length));
    
    return {found: true, rects: [...r.getClientRects()].filter(q => q.width > 2).map(q => [q.x + scrollX, q.y + scrollY, q.width, q.height]), title: document.title};
  }
  return {found: false, title: document.title, hints: [...document.querySelectorAll('p')].map(p => p.innerText).filter(t => /cipher|shirt/i.test(t)).slice(0, 8)};
}"""

url, phrase, out = sys.argv[1:4]
tmp = tempfile.mkdtemp(prefix="cap_")
proc = subprocess.Popen([CHROME, "--headless=new", "--no-first-run", f"--user-data-dir={tmp}", "--remote-debugging-port=0",
                         "--window-size=1280,900", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    pf = os.path.join(tmp, "DevToolsActivePort")
    for _ in range(200):
        if os.path.exists(pf) and open(pf).read().strip(): break
        time.sleep(0.1)
    port = open(pf).read().split()[0]
    tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
    ws = WS(next(t for t in tabs if t["type"] == "page")["webSocketDebuggerUrl"])
    ws.call("Emulation.setDeviceMetricsOverride", width=1100, height=1100, deviceScaleFactor=2, mobile=False)
    ws.call("Page.navigate", url=url); time.sleep(12)
    res = ws.call("Runtime.evaluate", expression=f"({JS})({json.dumps(phrase)})", returnByValue=True)["result"]["value"]
    if phrase == "DUMP":
        print(ws.call("Runtime.evaluate", expression="[...document.querySelectorAll('h1,h2,p,li')].filter(e=>e.getClientRects().length).map(e=>e.innerText.trim()).filter(t=>t.length>60).join('\\n')", returnByValue=True)["result"]["value"][:9000]); sys.exit()
    if not res["found"]:
        sys.exit("PHRASE NOT FOUND: " + json.dumps(res, indent=1))
    time.sleep(2)
    res = ws.call("Runtime.evaluate", expression=f"({JS})({json.dumps(phrase)})", returnByValue=True)["result"]["value"]
    time.sleep(1)
    top = max(0, res["rects"][0][1] - 540)
    res["rects"] = [[x, y - top, w, h] for x, y, w, h in res["rects"]]
    open(out + ".png", "wb").write(base64.b64decode(ws.call("Page.captureScreenshot", format="png", captureBeyondViewport=True,
        clip={"x": 0, "y": top, "width": 1100, "height": 1100, "scale": 1})["data"]))
    json.dump({"url": url, "phrase": phrase, "scale": 2, "rects": res["rects"], "title": res["title"]}, open(out + ".json", "w"), indent=1)
    print("OK", res["title"], res["rects"])
finally:
    proc.terminate(); proc.wait(timeout=10)
