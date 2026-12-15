import sys
from PIL import Image, ImageDraw, ImageFont
font_path, text, out = sys.argv[1], sys.argv[2], sys.argv[3]
target_w = 799          # even breed als swoosh-links tot Cools-rechts
color = (201, 160, 42, 255)
size = 100
f0 = ImageFont.truetype(font_path, size)
base = sum(f0.getlength(c) for c in text)
track_px = (target_w - base) / (len(text) - 1)
track = track_px / size
f = ImageFont.truetype(font_path, size)
asc, desc = f.getmetrics()
W = target_w + 4; H = asc + desc + 8
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
x = 2.0
for c in text:
    d.text((x, 4), c, font=f, fill=color); x += f.getlength(c) + track * size
im.save(out); print('fontsize', size, 'png', im.size)
