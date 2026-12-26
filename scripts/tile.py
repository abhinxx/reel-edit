"""Put transparent/wordmark logos on a white tile (STYLE: logos sit on their own tile).
Usage: python3 tile.py <in.png> <out.png> [bg_hex]
Opaque images are copied unchanged unless bg_hex is given."""
import sys
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
bg = sys.argv[3] if len(sys.argv) > 3 else "FFFFFF"
im = Image.open(src).convert("RGBA")
alpha = im.getchannel("A")
has_alpha = alpha.getextrema()[0] < 250
if not has_alpha and len(sys.argv) <= 3:
    im.convert("RGB").save(dst)
    print(dst, im.size, "opaque, unchanged")
    sys.exit()
bbox = alpha.getbbox() if has_alpha else (0, 0, *im.size)
logo = im.crop(bbox)
lw, lh = logo.size
tw = int(lw * 1.35)
th = max(int(lh * 1.7), int(tw * 0.5))
# keep a sane long side
scale = 1200 / max(tw, th)
tile = Image.new("RGBA", (tw, th), "#" + bg)
tile.alpha_composite(logo, ((tw - lw) // 2, (th - lh) // 2))
tile = tile.convert("RGB")
if scale < 1:
    tile = tile.resize((int(tw * scale), int(th * scale)), Image.LANCZOS)
tile.save(dst)
print(dst, tile.size)
