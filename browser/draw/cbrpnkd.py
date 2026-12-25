"""C B R P N K D: the neon city in front of a striped sun."""
import math
import random

from lib import ROUND, Art, arc, box, n, poly, stars, ticks

NEON, DEEP, WARM, AMBER, RED = '#4fc292', '#329975', '#ffe0a2', '#e0a05f', '#f37565'
FONT = 'Noto Sans CJK JP,Noto Sans JP,sans-serif'


def paint(a):
    a.rad('g', [(0, AMBER, .6), (.45, '#c25247', .24), (1, '#c25247', 0)])
    a.lin('m', [(0, WARM), (.5, AMBER), (1, '#c25247')])
    a.lin('h', [(0, AMBER, 0), (1, AMBER, .22)])
    for id, c in (('l', WARM), ('r', RED)):
        a.rad(id, [(0, c, .75), (.4, c, .24), (1, c, 0)])
    for id, c in (('t1', NEON), ('t2', RED), ('t3', AMBER)):
        a.lin(id, [(0, c, 0), (1, c, .95)], x2=1, y2=0)
        a.lin(id + 'b', [(0, c, .95), (1, c, 0)], x2=1, y2=0)


def sun(a, x, y, r, cut=7, glow=3.4):
    a.circle(x, y, r * glow, 'url(#g)')
    d = ''
    for i in range(cut):    # the stripes get wider towards the bottom
        d += box(x - r - 1, y + r * (.04 + .143 * i), x + r + 1, y + r * (.04 + .143 * i) + r * (.022 + .011 * i))
    a.defs(f"<mask id='c'><path fill='#fff' d='{box(x - r - 2, y - r - 2, x + r + 2, y + r + 2)}'/><path fill='#000' d='{d}'/></mask>")
    a.circle(x, y, r, 'url(#m)', extra=" mask='url(#c)'")


def hud(a, x, y, r, k=1):
    a.path(arc(x, y, r * 1.19, 206, 270) + arc(x, y, r * 1.19, 298, 361) + arc(x, y, r * 1.19, 140, 178) + arc(x, y, r * 1.19, 30, 48), stroke=NEON, sw=n(.72 * k), op=.85)
    a.path(ticks(x, y, r * 1.24, r * 1.285, 120), stroke=NEON, sw=n(.45 * k), op=.4)
    a.path(arc(x, y, r * 1.43, 298, 320), stroke=RED, sw=n(.5 * k), op=.75)
    a.path(f'M{n(x)} {n(y - r * 1.66)}V{n(y - r * 1.28)}M{n(x + r * 1.28)} {n(y)}H{n(x + r * 1.68)}', stroke=NEON, sw=n(.45 * k), op=.75)


def skyline(R, x0, x1, base, height, wlo, whi, gap=0):
    """Boxes, steps and slanted roofs. height(x) -> how tall it may get there."""
    out, x = [], x0
    while x < x1:
        w = R.uniform(wlo, whi)
        h = height(x + w / 2) * R.uniform(.62, 1)
        y, kind = base - h, R.random()
        if kind < .34:
            top = [(x, y), (x + w, y)]
        elif kind < .68:
            s, u = w * R.uniform(.12, .24), min(h * .16, w * .22)
            top = [(x, y + u), (x + s, y + u), (x + s, y), (x + w - s, y), (x + w - s, y + u), (x + w, y + u)]
        elif kind < .84:
            top = [(x, y + w * .16), (x + w, y)]
        else:
            top = [(x, y), (x + w, y + w * .16)]
        out.append((x, w, y, top))
        x += w + R.uniform(0, gap)
    return out


def buildings(a, R, row, base, fill, line, sw, lights, step, size, masts=0, k=1, colors=(WARM, WARM, AMBER, AMBER, NEON), pole=NEON, lamp=RED):
    a.path(''.join(poly([(x, base)] + top + [(x + w, base)]) for x, w, y, top in row), fill, stroke=line, sw=sw)
    win = {}
    for x, w, y, top in row:
        if not lights:
            break
        m = max(1, int((w - step) / step))
        off, p = (w - (m - 1) * step) / 2, R.uniform(.12, .5) * lights
        yy = y + w * .2 + step * .8
        while yy < base - step:
            for i in range(m):
                if R.random() < p:
                    c = R.choice(colors)
                    win[c] = win.get(c, '') + f'M{n(x + off + i * step)} {n(yy)}v{n(size * 1.45)}'
            yy += step * 1.45
    for c, d in win.items():
        a.path(d, stroke=c, sw=n(size), op=.9)
    for x, w, y, top in row:
        if R.random() < masts and w > 5 * k:
            mast(a, x + w * R.uniform(.35, .65), y, R.uniform(8, 15) * k, k, pole, lamp)


def mast(a, x, y, h, k=1, pole=NEON, lamp=RED):
    a.path(f'M{n(x)} {n(y)}v{n(-h)}M{n(x - 1.5 * k)} {n(y - h * .42)}h{n(3 * k)}M{n(x - 1 * k)} {n(y - h * .66)}h{n(2 * k)}', stroke=pole, sw=n(.4 * k))
    a.circle(x, y - h, 4 * k, 'url(#r)')
    a.circle(x, y - h, .75 * k, lamp)


def sign(a, x, y, word, c, s=1, dark='#0c0a06', back='#090703'):
    h = 5.6 * len(word) * s + 1.8 * s
    a.path(f"M{n(x)} {n(y)}h{n(8 * s)}v{n(h)}h{n(-8 * s)}z", back, stroke=c, sw=n(1.5 * s), op=.35, extra=ROUND)
    a.path(f"M{n(x)} {n(y)}h{n(8 * s)}v{n(h)}h{n(-8 * s)}z", dark, stroke=c, sw=n(.5 * s), extra=ROUND)
    for i, ch in enumerate(word):
        a.add(f"<text x='{n(x + 4 * s)}' y='{n(y + (5.7 + 5.6 * i) * s)}' text-anchor='middle' font-size='{n(5.6 * s)}' font-weight='700' font-family='{FONT}' fill='{c}'>{ch}</text>")


def car(a, x, y, trail, c, k=1, left=False):
    """A flying car with its light trail."""
    s = 1 if left else -1
    a.path(box(min(x, x + s * trail), y - .3 * k, max(x, x + s * trail), y + .3 * k), f"url(#{c}{'b' if left else ''})")
    a.circle(x, y, 4.6 * k, 'url(#l)')
    a.path(f'M{n(x)} {n(y)}h{n(2.6 * k * s)}', stroke='#ffe9bd', sw=n(1.05 * k), extra=ROUND)


def page():
    R, a = random.Random(2077), Art()
    x0, x1, y0, y1, HZ, SX, SY, SR = -60, 364, -120, 110, 72, 256, 8, 41
    paint(a)
    a.lin('s', [(0, '#070c0a'), (.28, '#0a1712'), (.5, '#10291f'), (.68, '#1f4a3a'), (.84, '#5c4a2c'), (1, '#a8623a')], 0, y0, 0, HZ, True)
    a.path(box(x0, y0, x1, y1), 'url(#s)')
    stars(a, R, ((WARM, 110, .7, .55), ('#e7d5b9', 60, .55, .5), (NEON, 70, .7, .6), (WARM, 30, 1.1, .8)), x0, x1, y0, 20, 1.3, lambda x, y: math.hypot(x - SX, y - SY) < 50)
    d = ''.join(f'M{x - 2.2} {y}h4.4M{x} {y - 2.2}v4.4' for x, y in ((-5, -84), (45, -98), (94, -62), (176, -92), (314, -90), (20, -40), (338, -46)))
    a.path(d, stroke=WARM, sw=.4, op=.8)
    for r, op in ((72, .26), (94, .2), (126, .14)):
        a.circle(SX, SY, r, stroke=NEON, sw=.45, op=op)
    a.path(ticks(SX, SY, 91, 94, 120, skip=lambda i: i % 10 == 0) + ticks(SX, SY, 88, 94, 12), stroke=NEON, sw=.45, op=.28)
    a.path(arc(SX, SY, 126, 186, 214), stroke=RED, sw=.7, op=.5)
    sun(a, SX, SY, SR)
    hud(a, SX, SY, SR)
    tall = lambda x, c, w: math.exp(-((x - c) / w) ** 2)
    env = lambda lo, l, r: lambda x: lo + l * tall(x, 18, 52) + r * tall(x, 344, 40)
    buildings(a, R, skyline(R, x0, x1, HZ, env(30, 62, 58), 9, 20, 7), HZ, '#2b5a46', None, None, 0, 1, 1)
    a.path(box(x0, 20, x1, HZ), 'url(#h)')
    buildings(a, R, skyline(R, x0, x1, HZ, env(25, 64, 62), 8, 17, 4), HZ, '#1b4536', '#256350', .3, .35, 3.4, .75, .1, .9)
    a.path(box(x0, 30, x1, HZ), 'url(#h)', op=.8)
    buildings(a, R, skyline(R, x0, x1, HZ, env(23, 62, 48), 11, 21, 1), HZ, '#10291f', '#2a7a5e', .4, 1, 2.9, .85, .3, 1.1)
    car(a, 23, -16, 44, 't2')
    car(a, 92, -36, 34, 't1')
    car(a, 46, 3, 36, 't2', left=True)
    car(a, 203, -48, 30, 't1', left=True)
    car(a, 330, -24, 38, 't3')
    # the monorail
    rail = 'M-60 45C20 39 70 53 140 49S280 41 364 48'
    for x in range(-52, 364, 26):
        a.path(f'M{x} {HZ}V{n(48 + 2 * math.sin(x / 38))}', stroke='#0a1612', sw=2)
    a.path(rail, stroke='#0a1612', sw=3)
    a.path('M-60 43.6C20 37.6 70 51.6 140 47.6S280 39.6 364 46.6', stroke=DEEP, sw=.45)
    a.path('M66 44.4C84 46.6 104 49.2 134 46.4', stroke='#163b2e', sw=5.4, extra=" stroke-linecap='round'")
    a.path('M67 44C85 46.2 104 48.7 133 46', stroke=WARM, sw=1.7, op=.95, extra=" stroke-dasharray='3 1.5'")
    a.circle(136.6, 46.4, 5, 'url(#l)')
    near = skyline(R, x0, x1, HZ, env(17, 30, 26), 13, 25, 1)
    buildings(a, R, near, HZ, '#0a1612', DEEP, .45, 1.15, 3.1, .95, .28, 1.1)
    # the signs hang on the tallest house around that spot
    hung, used = [], set()
    for at, word, c in ((-40, '電脳', RED), (-14, '夜間', NEON), (40, '独創', AMBER), (328, '未来', RED), (354, '機械', NEON)):
        x, w, y, _ = min((b for b in near if abs(b[0] + b[1] / 2 - at) < 20 and b[2] < HZ - 18 and b[0] not in used), key=lambda b: b[2])
        used.add(x)
        hung.append(x + 6.4)
        sign(a, x + 2.4, y + 5, word, c)
    # the water
    a.lin('w', [(0, '#0d1c17'), (.5, '#0a100c'), (1, '#0c0a06')], 0, HZ, 0, 107, True)
    a.path(box(x0, HZ, x1, y1), 'url(#w)')
    a.path(f'M{x0} {HZ}H{x1}', stroke=NEON, sw=.5, op=.85)
    for cx, sp, c, k, op in ((SX, 15, AMBER, 90, .75), (SX, 11, WARM, 34, .8), (SX, 18, RED, 46, .6), *((x, 2, c, 25, .6) for x, c in zip(hung, (RED, NEON, AMBER, RED, NEON))), (102, 12, WARM, 30, .4)):
        d = ''
        for _ in range(k):
            y = HZ + 1.4 + 34 * R.random() ** 1.25
            w = R.uniform(2, 7) * (1 + (y - HZ) * .03) * (1.5 if sp > 9 else .8)
            d += f'M{n(R.gauss(cx, sp * (1 + (y - HZ) * .025)) - w / 2)} {n(y)}h{n(w)}'
        a.path(d, stroke=c, sw=.45, op=op, extra=ROUND)
    a.path(''.join(f'M{n(R.uniform(x0, x1))} {n(R.uniform(HZ + 2, 107))}h{n(R.uniform(5, 24))}' for _ in range(90)), stroke='#2b5a46', sw=.4, op=.5)
    a.lin('fy', [(0, '#0e0b05', 0), (1, '#0e0b05', .75)])
    a.path(box(x0, 88, x1, y1), 'url(#fy)')
    return a.svg(1920, 1080, '-49 -118 400 225')


def strip():
    R, a = random.Random(2088), Art()
    W, HZ, SX, SY, SR = 1920, 50, 1702, 41, 18
    paint(a)
    a.lin('s', [(0, '#091410'), (.3, '#0f251c'), (.62, '#1f4a3a'), (.82, '#5c4a2c'), (1, '#a8623a')], 0, 10, 0, HZ, True)
    a.path(box(0, 0, W, 200), 'url(#s)')
    stars(a, R, ((WARM, 90, .9, .6), (NEON, 60, .9, .6), ('#e7d5b9', 60, .8, .5)), 0, W, 12, 34, 1, lambda x, y: math.hypot(x - SX, y - SY) < 26)
    sun(a, SX, SY, SR, 6, 3.2)
    hud(a, SX, SY, SR, 1.7)
    env = lambda x: 9 + 13 * math.exp(-((x - 860) / 90) ** 2) + 12 * math.exp(-((x - 1800) / 62) ** 2) + 7 * math.exp(-((x - 1470) / 110) ** 2) + 5 * math.exp(-((x - 300) / 190) ** 2)
    buildings(a, R, skyline(R, 0, W, HZ, lambda x: env(x) * 1.25, 9, 22, 10), HZ, '#24503e', None, None, 0, 1, 1)
    a.path(box(0, 30, W, HZ), 'url(#h)', op=.8)
    for x, y, t, c, l in ((560, 25, 46, 't2', False), (742, 22, 40, 't1', False), (1010, 27, 44, 't2', True), (1250, 22, 50, 't3', False), (1560, 24, 44, 't1', False), (1862, 21, 30, 't3', True), (190, 24, 40, 't1', False)):
        car(a, x, y, t, c, .85, l)
    buildings(a, R, skyline(R, 0, W, HZ, lambda x: env(x) * 1.08, 8, 18, 5), HZ, '#133327', '#2a7a5e', .6, .9, 3.4, 1, .16, .55)
    a.path(box(0, HZ - .5, W, 200), '#0f211a')
    near = skyline(R, 0, W, HZ + 30, lambda x: 30 + env(x) * .62, 10, 24, 2)
    buildings(a, R, near, HZ + 30, '#0a1612', DEEP, .7, 1, 3.8, 1.15, .14, .55)
    for at, c in ((230, NEON), (420, RED), (640, AMBER), (822, RED), (890, NEON), (1130, AMBER), (1330, NEON), (1500, RED), (1604, AMBER), (1776, NEON), (1816, RED)):
        x, _, y, _ = min(near, key=lambda b: abs(b[0] + b[1] / 2 - at))
        a.path(box(x + 2.5, y + 2.4, x + 5.5, y + 9.4), '#0c0a06', stroke=c, sw=.9)
        a.path(f'M{n(x + 4)} {n(y + 4)}v1.4M{n(x + 4)} {n(y + 6.6)}v1.4', stroke=c, sw=1.1)
    return a.svg(W, 200, f'0 0 {W} 200')


if __name__ == '__main__':
    print(page())
