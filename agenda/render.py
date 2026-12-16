import sys, json
from PIL import Image, ImageDraw, ImageFont
# usage: render.py base_panel.png rows.json out.png fontdir
base, rows_f, out, fd = sys.argv[1:5]
P = json.load(open('agenda/params.json'))
im = Image.open(base).convert('RGB')
BG = tuple(P['bg'])
d = ImageDraw.Draw(im)
# wis rijengebied
d.rectangle([40, 128, 742, 690], fill=BG)
LINE = tuple(P['line'])
def font(name, size, wght):
    f = ImageFont.truetype(f"{fd}/{name}", size)
    try:
        print(name, f.get_variation_axes())
        f.set_variation_by_axes([wght])
    except Exception as e: print('var fail', name, e)
    return f
CG = 'CormorantGaramond.ttf'; LO = 'Lora.ttf'
f_day = font(CG, P['day_size'], 700); f_mon = font(CG, P['mon_size'], 700)
f_title = font(CG, P['title_size'], 700); f_sub = font(LO, P['sub_size'], 400)
f_pr = font(LO, P['price_size'], 700); f_pr_s = font(LO, P['price_small_size'], 700)
rows = json.load(open(rows_f))
def spaced(x, y, text, f, fill, track, anchor_center=False):
    w = sum(f.getlength(c) for c in text) + track*(len(text)-1)
    if anchor_center: x = x - w/2
    for c in text:
        d.text((x, y), c, font=f, fill=fill, anchor='ls'); x += f.getlength(c) + track
for r in range(8):
    y = 132 + 76*r
    d.rectangle([50, y, 730, y+1], fill=LINE)
for r, row in enumerate(rows):
    ys = 132 + 76*r
    d.text((P['day_x'], ys+P['day_base']), row['dag'], font=f_day, fill=tuple(P['burg']), anchor='ms')
    spaced(P['day_x'], ys+P['mon_base'], row['maand'], f_mon, tuple(P['gold']), P['mon_track'], True)
    d.text((150, ys+P['title_base']), row['titel'], font=f_title, fill=tuple(P['burg']), anchor='ls')
    d.text((151, ys+P['sub_base']), row['tijd'], font=f_sub, fill=tuple(P['dark']), anchor='ls')
    small = 'leden' in row['prijs']
    f = f_pr_s if small else f_pr
    d.text((730, ys+P['price_base'][r]), row['prijs'], font=f, fill=tuple(P['gold']), anchor='rs')
im.save(out)
