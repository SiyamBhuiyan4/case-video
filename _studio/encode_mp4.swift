import Foundation
import AVFoundation
import CoreGraphics
import ImageIO

guard CommandLine.arguments.count == 5 else {
    fputs("Usage: encode_mp4 <frames_dir> <fps> <audio.wav> <out.mp4>\n", stderr)
    exit(1)
}

let framesDir = CommandLine.arguments[1]
let fps = Int32(CommandLine.arguments[2]) ?? 30
let audioPath = CommandLine.arguments[3]
let outPath = CommandLine.arguments[4]

let fm = FileManager.default
if fm.fileExists(atPath: outPath) {
    try fm.removeItem(atPath: outPath)
}

let frameFiles = try fm.contentsOfDirectory(atPath: framesDir)
    .filter { $0.hasPrefix("frame_") && ($0.hasSuffix(".png") || $0.hasSuffix(".jpg")) }
    .sorted()

guard !frameFiles.isEmpty else {
    fputs("No frame_*.png files found in \(framesDir)\n", stderr)
    exit(1)
}

let outURL = URL(fileURLWithPath: outPath)
let writer = try AVAssetWriter(outputURL: outURL, fileType: .mp4)

let width = 1920
let height = 1080
let videoSettings: [String: Any] = [
    AVVideoCodecKey: AVVideoCodecType.h264,
    AVVideoWidthKey: width,
    AVVideoHeightKey: height,
    AVVideoCompressionPropertiesKey: [
        AVVideoAverageBitRateKey: 6_000_000,
        AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel,
        AVVideoMaxKeyFrameIntervalKey: Int(fps)
    ]
]
let videoInput = AVAssetWriterInput(mediaType: .video, outputSettings: videoSettings)
videoInput.expectsMediaDataInRealTime = false

let pixelAttrs: [String: Any] = [
    kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA,
    kCVPixelBufferWidthKey as String: width,
    kCVPixelBufferHeightKey as String: height
]
let adaptor = AVAssetWriterInputPixelBufferAdaptor(
    assetWriterInput: videoInput,
    sourcePixelBufferAttributes: pixelAttrs
)
writer.add(videoInput)

// Configure audio reader + AAC writer input
let audioURL = URL(fileURLWithPath: audioPath)
let audioAsset = AVURLAsset(url: audioURL)
let audioReader = try AVAssetReader(asset: audioAsset)
guard let audioTrack = audioAsset.tracks(withMediaType: .audio).first else {
    fputs("No audio track found in \(audioPath)\n", stderr)
    exit(1)
}
let readerOutputSettings: [String: Any] = [
    AVFormatIDKey: kAudioFormatLinearPCM,
    AVSampleRateKey: 44100,
    AVNumberOfChannelsKey: 2,
    AVLinearPCMBitDepthKey: 16,
    AVLinearPCMIsFloatKey: false,
    AVLinearPCMIsBigEndianKey: false,
    AVLinearPCMIsNonInterleaved: false
]
let audioReaderOutput = AVAssetReaderTrackOutput(track: audioTrack, outputSettings: readerOutputSettings)
audioReader.add(audioReaderOutput)

let audioWriterSettings: [String: Any] = [
    AVFormatIDKey: kAudioFormatMPEG4AAC,
    AVSampleRateKey: 44100,
    AVNumberOfChannelsKey: 2,
    AVEncoderBitRateKey: 192_000
]
let audioInput = AVAssetWriterInput(mediaType: .audio, outputSettings: audioWriterSettings)
audioInput.expectsMediaDataInRealTime = false
writer.add(audioInput)

guard writer.startWriting() else {
    fputs("Writer failed to start: \(writer.error?.localizedDescription ?? "unknown")\n", stderr)
    exit(1)
}
writer.startSession(atSourceTime: .zero)
guard audioReader.startReading() else {
    fputs("Audio reader failed: \(audioReader.error?.localizedDescription ?? "unknown")\n", stderr)
    exit(1)
}

func loadPixelBuffer(from path: String, pool: CVPixelBufferPool?) -> CVPixelBuffer? {
    let url = URL(fileURLWithPath: path)
    guard let src = CGImageSourceCreateWithURL(url as CFURL, nil),
          let cgImg = CGImageSourceCreateImageAtIndex(src, 0, nil) else {
        return nil
    }
    var pb: CVPixelBuffer?
    if let pool = pool {
        CVPixelBufferPoolCreatePixelBuffer(nil, pool, &pb)
    } else {
        CVPixelBufferCreate(nil, width, height, kCVPixelFormatType_32BGRA, pixelAttrs as CFDictionary, &pb)
    }
    guard let buffer = pb else { return nil }
    CVPixelBufferLockBaseAddress(buffer, [])
    defer { CVPixelBufferUnlockBaseAddress(buffer, []) }
    guard let ctx = CGContext(
        data: CVPixelBufferGetBaseAddress(buffer),
        width: width,
        height: height,
        bitsPerComponent: 8,
        bytesPerRow: CVPixelBufferGetBytesPerRow(buffer),
        space: CGColorSpaceCreateDeviceRGB(),
        bitmapInfo: CGBitmapInfo.byteOrder32Little.rawValue | CGImageAlphaInfo.premultipliedFirst.rawValue
    ) else {
        return nil
    }
    ctx.draw(cgImg, in: CGRect(x: 0, y: 0, width: width, height: height))
    return buffer
}

let group = DispatchGroup()
let videoQueue = DispatchQueue(label: "video.encode")
let audioQueue = DispatchQueue(label: "audio.encode")

group.enter()
var frameIdx = 0
videoInput.requestMediaDataWhenReady(on: videoQueue) {
    while videoInput.isReadyForMoreMediaData && frameIdx < frameFiles.count {
        autoreleasepool {
            let path = (framesDir as NSString).appendingPathComponent(frameFiles[frameIdx])
            let pts = CMTime(value: Int64(frameIdx), timescale: fps)
            if let pb = loadPixelBuffer(from: path, pool: adaptor.pixelBufferPool) {
                adaptor.append(pb, withPresentationTime: pts)
            }
            frameIdx += 1
        }
    }
    if frameIdx >= frameFiles.count {
        videoInput.markAsFinished()
        group.leave()
    }
}

group.enter()
audioInput.requestMediaDataWhenReady(on: audioQueue) {
    while audioInput.isReadyForMoreMediaData {
        if let sample = audioReaderOutput.copyNextSampleBuffer() {
            audioInput.append(sample)
        } else {
            audioInput.markAsFinished()
            group.leave()
            break
        }
    }
}

group.wait()
let finishSem = DispatchSemaphore(value: 0)
writer.finishWriting {
    finishSem.signal()
}
finishSem.wait()

if writer.status != .completed {
    fputs("Export failed: \(writer.error?.localizedDescription ?? "unknown")\n", stderr)
    exit(1)
}
print("Encoded MP4 successfully: \(outPath) (\(frameFiles.count) frames @ \(fps)fps)")
