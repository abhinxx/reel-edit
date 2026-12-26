import AVFoundation
import AppKit
let a = CommandLine.arguments
let gen = AVAssetImageGenerator(asset: AVURLAsset(url: URL(fileURLWithPath: a[1])))
gen.appliesPreferredTrackTransform = true
gen.requestedTimeToleranceBefore = .zero; gen.requestedTimeToleranceAfter = .zero
let ts = a[3...].map { Double($0)! }
let cw = 270, ch = 60, cols = 4, rows = (ts.count + 3) / 4
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: cw*cols, pixelsHigh: ch*rows, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.saveGraphicsState(); NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
for (i, t) in ts.enumerated() {
  guard let im = try? gen.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) else { continue }
  let crop = im.cropping(to: CGRect(x: 0, y: 1340, width: 1080, height: 240))!
  let x = CGFloat((i % cols) * cw), y = CGFloat(ch * rows - (i / cols + 1) * ch)
  NSImage(cgImage: crop, size: .zero).draw(in: NSRect(x: x, y: y, width: CGFloat(cw), height: CGFloat(ch)))
}
NSGraphicsContext.restoreGraphicsState()
try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.75])!.write(to: URL(fileURLWithPath: a[2]))
