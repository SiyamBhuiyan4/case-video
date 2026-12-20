// concat <out.mp4> <part1.mp4> ... : decode each part (any encoder) in turn and write ONE continuous 1080p30 H.264 + AAC file. No composition, so no frames can be dropped.
import AVFoundation
let args = CommandLine.arguments; let dst = URL(fileURLWithPath: args[1]); try? FileManager.default.removeItem(at: dst)
let parts = args.dropFirst(2).map { AVURLAsset(url: URL(fileURLWithPath: $0)) }
let w = try! AVAssetWriter(outputURL: dst, fileType: .mp4)
let vi = AVAssetWriterInput(mediaType: .video, outputSettings: [AVVideoCodecKey: AVVideoCodecType.h264, AVVideoWidthKey: 1920, AVVideoHeightKey: 1080,
  AVVideoCompressionPropertiesKey: [AVVideoAverageBitRateKey: 7_000_000, AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel, AVVideoAllowFrameReorderingKey: false, AVVideoMaxKeyFrameIntervalKey: 60, AVVideoExpectedSourceFrameRateKey: 30]])
let ai = AVAssetWriterInput(mediaType: .audio, outputSettings: [AVFormatIDKey: kAudioFormatMPEG4AAC, AVSampleRateKey: 48000, AVNumberOfChannelsKey: 2, AVEncoderBitRateKey: 192000])
for i in [vi, ai] { i.expectsMediaDataInRealTime = false; w.add(i) }
precondition(w.startWriting(), "could not start"); w.startSession(atSourceTime: .zero)
var offsets: [CMTime] = []; var t = CMTime.zero
for p in parts { offsets.append(t); t = t + p.duration }
func retime(_ s: CMSampleBuffer, _ off: CMTime) -> CMSampleBuffer {
    var n: CMItemCount = 0; CMSampleBufferGetSampleTimingInfoArray(s, entryCount: 0, arrayToFill: nil, entriesNeededOut: &n)
    var info = [CMSampleTimingInfo](repeating: CMSampleTimingInfo(), count: n)
    CMSampleBufferGetSampleTimingInfoArray(s, entryCount: n, arrayToFill: &info, entriesNeededOut: &n)
    for k in 0..<n { info[k].presentationTimeStamp = info[k].presentationTimeStamp + off; if info[k].decodeTimeStamp.isValid { info[k].decodeTimeStamp = info[k].decodeTimeStamp + off } }
    var out: CMSampleBuffer?; CMSampleBufferCreateCopyWithNewTiming(allocator: nil, sampleBuffer: s, sampleTimingEntryCount: n, sampleTimingArray: &info, sampleBufferOut: &out); return out!
}
final class Feed {
    let kind: AVMediaType; var idx = 0; var rd: AVAssetReader?; var out: AVAssetReaderTrackOutput?; var count = 0
    init(_ k: AVMediaType) { kind = k }
    func open() -> Bool {
        while idx < parts.count {
            let a = parts[idx]
            if let tr = a.tracks(withMediaType: kind).first, let r = try? AVAssetReader(asset: a) {
                let set: [String: Any] = kind == .video ? [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_420YpCbCr8BiPlanarVideoRange]
                    : [AVFormatIDKey: kAudioFormatLinearPCM, AVLinearPCMBitDepthKey: 16, AVLinearPCMIsFloatKey: false, AVLinearPCMIsBigEndianKey: false, AVLinearPCMIsNonInterleaved: false, AVSampleRateKey: 48000, AVNumberOfChannelsKey: 2]
                let o = AVAssetReaderTrackOutput(track: tr, outputSettings: set); r.add(o)
                if r.startReading() { rd = r; out = o; return true }
            }
            idx += 1
        }
        return false
    }
    func next() -> CMSampleBuffer? {
        while true {
            if out == nil { if !open() { return nil } }
            if let s = out!.copyNextSampleBuffer() { if CMSampleBufferGetNumSamples(s) == 0 { continue }; count += 1; return retime(s, offsets[idx]) }
            print("  \(kind == .video ? "video" : "audio"): part \(idx + 1) done, \(count) samples so far"); fflush(stdout)
            out = nil; rd = nil; idx += 1
        }
    }
}
let g = DispatchGroup()
func pump(_ i: AVAssetWriterInput, _ f: Feed, _ q: String) {
    g.enter()
    i.requestMediaDataWhenReady(on: DispatchQueue(label: q)) {
        while i.isReadyForMoreMediaData {
            if let s = f.next() { if !i.append(s) { print("append failed", q, w.error.map { "\($0)" } ?? ""); i.markAsFinished(); g.leave(); return } }
            else { i.markAsFinished(); g.leave(); return }
        }
    }
}
pump(vi, Feed(.video), "v"); pump(ai, Feed(.audio), "a")
g.wait()
let done = DispatchSemaphore(value: 0); w.finishWriting { done.signal() }; done.wait()
if w.status != .completed { print("failed", w.error.map { "\($0)" } ?? ""); exit(1) }
print("joined \(parts.count) parts, \(Int(CMTimeGetSeconds(t))) seconds -> \(args[1])")
