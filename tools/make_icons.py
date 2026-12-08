import os, sys, glob
from PIL import Image, ImageDraw

RES = 'android/app/src/main/res'
files = [f for f in sorted(glob.glob('assets/*')) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]
pref = [f for f in files if os.path.basename(f).lower().startswith('icon')]
src = (pref or files or [None])[0]
if not src:
    print('UYARI: assets klasorunde ikon resmi bulunamadi, varsayilan ikon kullanilacak.')
    sys.exit(0)
print('Ikon kaynagi:', src)

im = Image.open(src).convert('RGBA')
s = min(im.size)
l, t = (im.width - s) // 2, (im.height - s) // 2
im = im.crop((l, t, l + s, t + s))

px = im.getpixel((2, 2))
bg = '#%02x%02x%02x' % px[:3] if px[3] > 200 else '#9dd0d2'

SIZES = {'mdpi': (48, 108), 'hdpi': (72, 162), 'xhdpi': (96, 216), 'xxhdpi': (144, 324), 'xxxhdpi': (192, 432)}
for d, (leg, fg) in SIZES.items():
    folder = f'{RES}/mipmap-{d}'
    os.makedirs(folder, exist_ok=True)
    a = im.resize((leg, leg), Image.LANCZOS)
    a.save(f'{folder}/ic_launcher.png')
    mask = Image.new('L', (leg * 4, leg * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, leg * 4 - 1, leg * 4 - 1), fill=255)
    r = Image.new('RGBA', (leg, leg), (0, 0, 0, 0))
    r.paste(a, (0, 0), mask.resize((leg, leg), Image.LANCZOS))
    r.save(f'{folder}/ic_launcher_round.png')
    inner = int(fg * 0.70)
    c = Image.new('RGBA', (fg, fg), (0, 0, 0, 0))
    c.paste(im.resize((inner, inner), Image.LANCZOS), ((fg - inner) // 2, (fg - inner) // 2))
    c.save(f'{folder}/ic_launcher_foreground.png')

os.makedirs(f'{RES}/values', exist_ok=True)
with open(f'{RES}/values/ic_launcher_background.xml', 'w') as f:
    f.write(f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">{bg}</color>\n</resources>\n')
print('Ikonlar yazildi, arka plan rengi:', bg)
