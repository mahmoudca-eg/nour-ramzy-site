from PIL import Image
import os

d = "/workspace/nour-site/assets/img"
files = sorted(os.listdir(d))
strips = []
for f in files:
    im = Image.open(os.path.join(d, f)).convert("RGB")
    w, h = im.size
    strip = im.crop((0, h - int(h * 0.10), w, h)).resize((520, int(520 * (h * 0.10) / w)), Image.LANCZOS)
    strips.append((f, strip))

total_h = sum(s.height + 22 for _, s in strips)
canvas = Image.new("RGB", (540, total_h), (255, 255, 255))
y = 0
from PIL import ImageDraw
dr = ImageDraw.Draw(canvas)
for name, s in strips:
    dr.text((4, y + 4), name, fill=(200, 0, 0))
    canvas.paste(s, (10, y + 18))
    y += s.height + 22
canvas.save("/workspace/nour-site/shots/watermark-check.png")
print(canvas.size)
