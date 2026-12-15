import AVFoundation
let a = CommandLine.arguments
let comp = AVMutableComposition()
var at = CMTime.zero
for p in a.dropFirst(2) {
    let asset = AVURLAsset(url: URL(fileURLWithPath: p))
    try comp.insertTimeRange(CMTimeRange(start: .zero, duration: asset.duration), of: asset, at: at)
    at = at + asset.duration
}
let out = URL(fileURLWithPath: a[1]); try? FileManager.default.removeItem(at: out)
let ex = AVAssetExportSession(asset: comp, presetName: AVAssetExportPresetPassthrough)!
ex.outputURL = out; ex.outputFileType = .mp4; ex.shouldOptimizeForNetworkUse = true
let done = DispatchSemaphore(value: 0)
ex.exportAsynchronously { done.signal() }
done.wait()
if ex.status != .completed { print("join failed: \(ex.error?.localizedDescription ?? "?")"); exit(1) }
print("joined \(a.count - 2) chapters, \(Int(CMTimeGetSeconds(at))) seconds -> \(a[1])")
