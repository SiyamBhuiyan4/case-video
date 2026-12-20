#!/usr/bin/env python3
"""make_thumb.py <case folder name>  -> <case>/thumbnail.jpg (1280x720), the same layout as cases 007 and 009:
dark blurred background, two-line title (white, then gold), a red bar, two framed photos. Settings per case are in CASES below.
Real photos only (no drawn faces). Needs Pillow and the Impact font (macOS). Run from anywhere."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
ROOT = Path(__file__).resolve().parent.parent
FONT = "/System/Library/Fonts/Supplemental/Impact.ttf"
CASES = {
    "008_USA_John_Wayne_Gacy": dict(l1="29 FOUND AT", l2="HIS OWN HOUSE", bar="JOHN WAYNE GACY · THE KILLER CLOWN",
        bg="video/extra/chicagonight.jpg", big="media/01_John_Wayne_Gacy_1978_mugshot.jpg", small="media/07_John_Gacy_Pogo_December_1976_Martin_Zielinski.jpg", big_top=0.12, small_top=0.05),
    "010_USA_Edmund_Kemper": dict(l1="THE POLICE KNEW", l2="HIM AS BIG ED", bar="EDMUND KEMPER · THE CO-ED KILLER",
        bg="video/extra/pueblo.jpg", big="media/01_Kempermugshot.jpg", small="media/05_Edmund_Kemper_1964_Mugshot.jpg", big_top=0.0, small_top=0.0),
    "011_USA_Aileen_Wuornos": dict(l1="THE PHONE CALL", l2="THAT MADE HER CONFESS", bar="AILEEN WUORNOS · FLORIDA 1989 TO 1990",
        bg="video/extra/highway_night.jpg", big="media/01_Aileen_Wuornos_4x5_cropped.jpg", small="media/02_The_Last_Resort_-_Port_Orange_FL_7113274795_cropped.jpg", big_top=0.0, small_top=0.0),
}

def stroke_text(d, xy, text, font, fill):
    d.text(xy, text, font=font, fill=fill, stroke_width=7, stroke_fill="black")

def frame(photo, w, angle, top=0.0, small=False):
    im = Image.open(photo).convert("RGB")
    ratio = 4 / 5                                   # crop to a 4:5 portrait or 5:4 landscape window
    if small:
        if im.width > im.height: ratio, w = 5 / 4, 360
        else: w = 200
    cw = min(im.width, int(im.height * ratio)); ch = int(cw / ratio)
    if ch > im.height: ch = im.height; cw = int(ch * ratio)
    y0 = int((im.height - ch) * top) if im.height > ch else 0
    im = im.crop(((im.width - cw) // 2, y0, (im.width - cw) // 2 + cw, y0 + ch)).resize((w, int(w / ratio)))
    pad = 14; card = Image.new("RGB", (im.width + 2 * pad, im.height + 2 * pad + 6), (240, 232, 214)); card.paste(im, (pad, pad))
    card = card.convert("RGBA"); shadow = Image.new("RGBA", (card.width + 60, card.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle((30, 40, 30 + card.width, 40 + card.height), fill=(0, 0, 0, 170))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14)); shadow.alpha_composite(card, (30, 30))
    return shadow.rotate(angle, expand=True, resample=Image.BICUBIC)

def make(name):
    c = CASES[name]; case = ROOT / name
    bg = Image.open(case / c["bg"]).convert("RGB").resize((1280, 720), Image.LANCZOS).filter(ImageFilter.GaussianBlur(18))
    bg = ImageEnhance.Brightness(bg).enhance(0.32); canvas = bg.convert("RGBA")
    d = ImageDraw.Draw(canvas); size = 104
    while max(d.textlength(c["l1"], font=ImageFont.truetype(FONT, size)), d.textlength(c["l2"], font=ImageFont.truetype(FONT, size))) > 700: size -= 4
    big = ImageFont.truetype(FONT, size)
    stroke_text(d, (40, 40), c["l1"], big, "white"); stroke_text(d, (40, 40 + int(size * 1.06)), c["l2"], big, (255, 196, 36))
    fs = 44
    while d.textlength(c["bar"], font=ImageFont.truetype(FONT, fs)) + 60 > 700: fs -= 2
    f = ImageFont.truetype(FONT, fs); bar_w = int(d.textlength(c["bar"], font=f)) + 60
    d.rectangle((40, 285, 40 + bar_w, 350), fill=(200, 20, 28)); d.text((70, 292 + (44 - fs) // 2), c["bar"], font=f, fill="white")
    p1 = frame(case / c["big"], 400, 3, c["big_top"]); canvas.alpha_composite(p1, (1280 - p1.width - 30, 720 - p1.height - 70 if p1.height < 650 else 20))
    p2 = frame(case / c["small"], 330, -3, c["small_top"], small=True); canvas.alpha_composite(p2, (60, 720 - p2.height - 4))
    out = case / "thumbnail.jpg"; canvas.convert("RGB").save(out, quality=92); print(out)

if __name__ == "__main__":
    for n in sys.argv[1:] or CASES: make(n)
