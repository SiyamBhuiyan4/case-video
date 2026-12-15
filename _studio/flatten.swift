// Rewrites a joined video as one continuous video track (copied) and one continuous AAC audio track.
import AVFoundation
let src = URL(fileURLWithPath: CommandLine.arguments[1]), dst = URL(fileURLWithPath: CommandLine.arguments[2])
let a = AVURLAsset(url: src)
let vt = a.tracks(withMediaType: .video)[0], at = a.tracks(withMediaType: .audio)[0]
let r = try! AVAssetReader(asset: a), w = try! AVAssetWriter(outputURL: dst, fileType: .mp4)
let vo = AVAssetReaderTrackOutput(track: vt, outputSettings: nil)
let ao = AVAssetReaderTrackOutput(track: at, outputSettings: [AVFormatIDKey: kAudioFormatLinearPCM, AVLinearPCMBitDepthKey: 16, AVLinearPCMIsFloatKey: false, AVLinearPCMIsBigEndianKey: false, AVLinearPCMIsNonInterleaved: false, AVSampleRateKey: 48000, AVNumberOfChannelsKey: 2])
r.add(vo); r.add(ao)
let vi = AVAssetWriterInput(mediaType: .video, outputSettings: nil, sourceFormatHint: (vt.formatDescriptions[0] as! CMFormatDescription))
let ai = AVAssetWriterInput(mediaType: .audio, outputSettings: [AVFormatIDKey: kAudioFormatMPEG4AAC, AVSampleRateKey: 48000, AVNumberOfChannelsKey: 2, AVEncoderBitRateKey: 192000])
for i in [vi, ai] { i.expectsMediaDataInRealTime = false; w.add(i) }
precondition(r.startReading() && w.startWriting(), "could not start")
w.startSession(atSourceTime: .zero)
let g = DispatchGroup()
func pump(_ i: AVAssetWriterInput, _ o: AVAssetReaderOutput, _ q: String) {
    g.enter()
    i.requestMediaDataWhenReady(on: DispatchQueue(label: q)) {
        while i.isReadyForMoreMediaData {
            if let s = o.copyNextSampleBuffer() { if CMSampleBufferGetNumSamples(s) > 0 { _ = i.append(s) } }
            else { i.markAsFinished(); g.leave(); return }
        }
    }
}
pump(vi, vo, "v"); pump(ai, ao, "a")
g.wait()
let done = DispatchSemaphore(value: 0)
w.finishWriting { done.signal() }; done.wait()
if r.status != .completed || w.status != .completed { print("failed", r.error ?? "", w.error ?? ""); exit(1) }
print("flattened", CMTimeGetSeconds(AVURLAsset(url: dst).duration))
