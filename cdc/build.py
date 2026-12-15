import sys
from PIL import Image, ImageDraw, ImageFont
font_path, text, out = sys.argv[1], sys.argv[2], sys.argv[3]
target_w = 814          # even breed als swoosh-links tot Cools-rechts
track = 0.06            # letterspatiering t.o.v. lettergrootte
color = (201, 160, 42, 255)
def width(size):
    f = ImageFont.truetype(font_path, size)
    return sum(f.getlength(c) + track * size for c in text) - track * size
size = 40
for s in range(40, 200):
    if width(s) <= target_w: size = s
f = ImageFont.truetype(font_path, size)
asc, desc = f.getmetrics()
W = target_w + 4; H = asc + desc + 8
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
x = 2.0
for c in text:
    d.text((x, 4), c, font=f, fill=color); x += f.getlength(c) + track * size
im.save(out); print('fontsize', size, 'png', im.size)
