// usage: sheet <video> <out.jpg> <cols> <cellW> t1 t2 ...
import AVFoundation
import AppKit
let a = CommandLine.arguments
let gen = AVAssetImageGenerator(asset: AVURLAsset(url: URL(fileURLWithPath: a[1])))
gen.appliesPreferredTrackTransform = true
gen.requestedTimeToleranceBefore = .zero; gen.requestedTimeToleranceAfter = .zero
let cols = Int(a[3])!; let cw = CGFloat(Double(a[4])!)
let ts = a[5...].map { Double($0)! }
var imgs: [(Double, CGImage)] = []
for t in ts { if let im = try? gen.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) { imgs.append((t, im)) } }
let f = imgs[0].1; let ch = cw * CGFloat(f.height) / CGFloat(f.width)
let rows = (imgs.count + cols - 1) / cols; let W = Int(cw) * cols, H = Int(ch) * rows
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: W, pixelsHigh: H, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.saveGraphicsState(); NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
NSColor.black.setFill(); NSRect(x: 0, y: 0, width: W, height: H).fill()
for (i, (t, im)) in imgs.enumerated() {
  let x = CGFloat(i % cols) * cw, y = CGFloat(H) - CGFloat(i / cols + 1) * ch
  NSImage(cgImage: im, size: .zero).draw(in: NSRect(x: x, y: y, width: cw, height: ch))
  (String(format: " %.2f ", t) as NSString).draw(at: NSPoint(x: x + 3, y: y + ch - 22), withAttributes: [.font: NSFont.boldSystemFont(ofSize: 15), .foregroundColor: NSColor.yellow, .backgroundColor: NSColor.black])
}
NSGraphicsContext.restoreGraphicsState()
try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.7])!.write(to: URL(fileURLWithPath: a[2]))
print(a[2], W, H)
