import json, math, random, sys, numpy as np, subprocess
sys.path.insert(0, '/home/claude/shorts-canal/duo-bloxyy/motor')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FB = '/home/claude/shorts-canal/duo-bloxyy/motor/fonts/Poppins-Bold.ttf'

SPEED = 1.3
segs = json.load(open('segs.json')); db = np.load('db.npy')
# ---- timeline: habla a 1.3x, silencios largos en cámara rápida
START = 2.5
clips = []  # (src_s, src_e, kind, speed)
prev = START
for s, e in segs:
    s = max(s, START)
    if e <= s: continue
    gap = s - prev
    if gap >= 1.0:
        sp = min(12.0, max(4.0, gap / 2.5)); clips.append((prev, s, 'fast', round(sp, 2)))
    clips.append((s, e, 'talk', SPEED)); prev = e
out = []; t = 0; zoom = []; fast = []; nt = 0
for i, (s, e, k, sp) in enumerate(clips):
    d = (e - s) / sp
    if k == 'talk':
        out.append((s, e, t, t + d)); nt += 1
    else: fast.append((t, t + d, sp))
    t += d
TOTAL = t; print('total out', round(TOTAL, 1), 'clips', len(clips), 'fast', len(fast))
json.dump(clips, open('clips.json', 'w'))
# stickers on loud peaks
cands = []
for s, e, a, b in out:
    i0, i1 = int(s * 10), int(e * 10)
    if i1 - i0 < 3: continue
    k = i0 + int(np.argmax(db[i0:i1])); cands.append((db[k], a + (k / 10 - s) / SPEED))
cands.sort(reverse=True); stick = []
for v, tt in cands:
    if 6 < tt < TOTAL - 8 and all(abs(tt - x) > 28 for x in stick): stick.append(tt)
stick.sort(); print('stickers', len(stick))
json.dump(dict(out=out, fast=fast, stick=stick, total=TOTAL), open('timeline.json', 'w'))
W, H = 1920, 1080
COLS = [(226, 35, 26), (0, 162, 255), (0, 190, 90), (255, 180, 0), (140, 60, 220)]
def font(sz): return ImageFont.truetype(FB, sz)
def text(d, xy, s, sz, fill, stroke=10, anchor='mm'):
    d.text(xy, s, font=font(sz), fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0), anchor=anchor)
# ---- background frame
rng = random.Random(3)
bg = Image.new('RGB', (W, H)); px = np.zeros((H, W, 3), np.float32)
yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt((xx - W / 2) ** 2 + (yy - H / 2) ** 2) / 1100
c1, c2 = np.array((0, 120, 230), np.float32), np.array((5, 25, 80), np.float32)
px = c2 + (c1 - c2) * np.clip(1 - r, 0, 1)[..., None]
grid = ((xx % 90) < 5) | ((yy % 90) < 5); px += grid[..., None] * 18
bg = Image.fromarray(np.clip(px, 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(bg)
def cube(d, cx, cy, r, col):
    top = [(cx, cy - r), (cx + r * .87, cy - r * .5), (cx, cy), (cx - r * .87, cy - r * .5)]
    lf = [(cx - r * .87, cy - r * .5), (cx, cy), (cx, cy + r), (cx - r * .87, cy + r * .5)]
    rt = [(cx, cy), (cx + r * .87, cy - r * .5), (cx + r * .87, cy + r * .5), (cx, cy + r)]
    for poly, f in ((top, 1.0), (lf, .75), (rt, .5)):
        d.polygon(poly, fill=tuple(int(v * f) for v in col), outline=(0, 0, 0), width=4)
for x in (150, 1770):
    for k, y in enumerate(range(260, 1000, 150)):
        cube(d, x + rng.randint(-30, 30), y, rng.randint(38, 58), COLS[(k + (x > 900)) % 5])
# game window 960x720 -> 1280x960 at (320, 100)
GX, GY, GW, GH = 320, 104, 1280, 960
for i, col in enumerate(COLS):
    pass
d.rounded_rectangle((GX - 16, GY - 16, GX + GW + 16, GY + GH + 16), radius=26, fill=(0, 0, 0))
segw = (GW + 24) / 5
for i, col in enumerate(COLS):  # borde multicolor estilo bloques
    d.rectangle((GX - 12 + i * segw, GY - 12, GX - 12 + (i + 1) * segw, GY + GH + 12), fill=col)
d.rectangle((GX, GY, GX + GW, GY + GH), fill=(0, 0, 0))
# logo arriba
d.rounded_rectangle((W / 2 - 250, 14, W / 2 + 250, 86), radius=36, fill=(226, 35, 26), outline=(0, 0, 0), width=6)
text(d, (W / 2, 50), 'DUO BLOXYY', 52, (255, 255, 255), 6)
text(d, (150, 120), 'ROBLOX', 40, (255, 210, 0), 6); text(d, (150, 165), 'EN FAMILIA', 34, (255, 255, 255), 6)
text(d, (1770, 120), '¡SUSCRIBITE!', 34, (255, 210, 0), 6); text(d, (1770, 165), 'y dale like', 32, (255, 255, 255), 6)
bg.convert('RGB').save('bg.png')
# ---- title card (intro) & outro
def banner(lines, path, w=1500):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    h = 60 + 150 * len(lines); y0 = H / 2 - h / 2
    d.rounded_rectangle((W / 2 - w / 2 + 14, y0 + 14, W / 2 + w / 2 + 14, y0 + h + 14), radius=40, fill=(0, 0, 0, 160))
    d.rounded_rectangle((W / 2 - w / 2, y0, W / 2 + w / 2, y0 + h), radius=40, fill=(255, 180, 0, 255), outline=(0, 0, 0, 255), width=10)
    for i, (s, col, sz) in enumerate(lines):
        text(d, (W / 2, y0 + 30 + 75 + 150 * i), s, sz, col, 10)
    im.save(path)
banner([('UN DÍA EN BROOKHAVEN', (255, 255, 255), 110), ('¡EN FAMILIA!', (226, 35, 26), 130)], 'intro.png')
banner([('¡SUSCRIBITE A', (255, 255, 255), 110), ('DUO BLOXYY!', (0, 120, 230), 140)], 'outro.png', 1300)
# stickers
WORDS = [('¡WOW!', (255, 210, 0)), ('JAJAJA', (0, 230, 120)), ('¡NOOO!', (255, 60, 60)), ('OMG', (0, 190, 255)), ('XD', (255, 120, 0)), ('¡ÉPICO!', (200, 90, 255))]
for i, tt in enumerate(stick):
    s, col = WORDS[i % len(WORDS)]
    im = Image.new('RGBA', (700, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    text(d, (350, 160), s, 150, col, 14)
    im = im.rotate(random.Random(i).choice([-10, -7, 7, 10]), resample=Image.BICUBIC)
    im.save(f'st{i}.png')

# badge cámara rápida
im = Image.new('RGBA', (420, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((6, 6, 414, 124), radius=60, fill=(226, 35, 26, 235), outline=(0, 0, 0, 255), width=8)
d.polygon([(40, 30), (85, 65), (40, 100)], fill=(255, 255, 255)); d.polygon([(85, 30), (130, 65), (85, 100)], fill=(255, 255, 255))
text(d, (275, 64), 'RÁPIDO', 62, (255, 255, 255), 6); im.save('fast.png')
