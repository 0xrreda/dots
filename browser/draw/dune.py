"""Dune: the worm rises next to the sun of Arrakis."""
import math
import random

from lib import ROUND, Art, box, lens, n, poly, sparks, stars, strata, ticks

NIGHT, INK = '#0e0a08', '#150d08'


def bez(p, t):
    a, b, c, d = p
    u = 1 - t
    x = u**3 * a[0] + 3 * u * u * t * b[0] + 3 * u * t * t * c[0] + t**3 * d[0]
    y = u**3 * a[1] + 3 * u * u * t * b[1] + 3 * u * t * t * c[1] + t**3 * d[1]
    dx = 3 * u * u * (b[0] - a[0]) + 6 * u * t * (c[0] - b[0]) + 3 * t * t * (d[0] - c[0])
    dy = 3 * u * u * (b[1] - a[1]) + 6 * u * t * (c[1] - b[1]) + 3 * t * t * (d[1] - c[1])
    l = math.hypot(dx, dy) or 1
    return x, y, dx / l, dy / l


def paint(a):
    a.rad('g', [(0, '#ffd58f', .8), (.3, '#e08a2e', .42), (.65, '#a63d2b', .14), (1, '#a63d2b', 0)])
    a.lin('u', [(0, '#fff3d8'), (.45, '#f6cc80'), (1, '#e08a2e')])
    a.rad('b', [(0, '#e4faf8'), (.5, '#7cc4c4'), (1, '#2f7a80')], " cx='.35' cy='.35' r='.8'")
    a.lin('h', [(0, '#f3c27a', 0), (.7, '#f3c27a', .45), (1, '#f3c27a', 0)])


def sun(a, x, y, r, bands=True):
    a.circle(x, y, r * 3.8, 'url(#g)')
    a.circle(x, y, r * 1.273, stroke='#58b8c2', sw=n(r * .04), op=.95)
    a.path(ticks(x, y, r * 1.37, r * 1.49, 36), stroke='#58b8c2', sw=n(r * .036), op=.45)
    a.circle(x, y, r, 'url(#u)')
    if bands:
        a.path(lens(x - 2 * r, y + .36 * r, 2.7 * r, r * .09) + lens(x - r, y + .6 * r, 3.2 * r, r * .08) + lens(x - 1.36 * r, y - .4 * r, 1.55 * r, r * .045), '#c8743a', op=.5)
    for deg, q in ((207, .155), (292, .09)):
        t = math.radians(deg)
        a.circle(x + r * 1.273 * math.cos(t), y + r * 1.273 * math.sin(t), r * q, 'url(#b)')


def mesas(a, x0, x1, base, k, seed):
    """The shield wall, far away."""
    r = random.Random(seed)
    x, d, e, f = x0, f'M{n(x0)} {n(base)}', '', ''
    while x < x1:
        w, h, s, st = r.uniform(16, 38) * k, r.uniform(9, 15) * k, r.uniform(1.4, 2.6) * k, r.uniform(3, 5) * k
        y, q = base - h, w * r.uniform(.15, .3)
        d += f'L{n(x + 1)} {n(y + st)}H{n(x + q)}L{n(x + q + s)} {n(y)}H{n(x + w - s - 1)}L{n(x + w - 1)} {n(y + st + 1)}L{n(x + w)} {n(base)}'
        f += poly([(x + w - s - 1, y), (x + w - 1, y + st + 1), (x + w, base), (x + w - 4.5 * k, base), (x + w - s - 3.4 * k, y + 3 * k)])
        e += f'M{n(x + q + s)} {n(y)}H{n(x + w - s - 1)}'
        for _ in range(int(w / 9 / k)):
            xx = r.uniform(x + q + 2, x + w - 6 * k)
            f += f'M{n(xx)} {n(y + r.uniform(1, 2) * k)}l{n(1.6 * k)} 0l{n(-.5 * k)} {n(r.uniform(4, 8) * k)}z'
        x += w + r.uniform(-1, 10) * k
    a.path(d + 'z', '#5e2f16')
    a.path(f, '#b0611f', op=.8)
    a.path(e, stroke='#f0b468', sw=n(.7 * k), op=.75)


def curve(x, y, L, r, base):
    h = base - y
    return ([(x - L, base), (x - L * .5, base - h * .12), (x - L * .2, y + h * .12), (x, y)],
            [(x, y), (x + r * .2, y + h * .12), (x + r * .5, base - h * .12), (x + r, base)])


def C(p):
    return 'C' + ' '.join(f'{n(q[0])} {n(q[1])}' for q in p[1:])


def dune(a, x, y, L, r, base, lit, shade, rim, rimop, sway, sunx, lines=0, sw=.9):
    """One side to the sun, one in shadow, split by a winding ridge."""
    l, rt = curve(x, y, L, r, base)
    h, k = base - y, 1 if x < sunx else -1
    left, right = f'M{n(x - L)} {n(base)}' + C(l), C(rt)
    ridge = f'C{n(x - k * sway)} {n(y + h * .3)} {n(x + k * sway * 1.7)} {n(y + h * .55)} {n(x - k * sway * .6)} {n(base)}'
    a.path(left + right + 'z', lit)
    if lines:       # wind ripples in the sand
        side, d = (rt if k > 0 else l), ''
        for j in range(1, lines + 1):
            u = (j / (lines + 1)) ** .8
            q = [(px, py + (base - py) * u) for px, py in side]
            d += f'M{n(q[0][0])} {n(q[0][1])}' + C(q)
        a.path(d, stroke=rim, sw=n(sw * .5), op=.16)
    if k > 0:
        a.path(left + ridge + 'z', shade)
        a.path(f'M{n(x)} {n(y)}' + right, stroke=rim, sw=sw, op=rimop)
    else:
        a.path(f'M{n(x)} {n(y)}' + right + f'H{n(x + sway * .6)}C{n(x - sway * 1.7)} {n(y + h * .55)} {n(x + sway)} {n(y + h * .3)} {n(x)} {n(y)}z', shade)
        a.path(left, stroke=rim, sw=sw, op=rimop)


def worm(a, P, w0, w1, rings, jaw):
    N = rings * 4
    pts = [bez(P, i / N) for i in range(N + 1)]
    wd = lambda t: w0 + (w1 - w0) * t - .11 * w0 * math.sin(math.pi * min(1, max(0, (t - .6) / .4)))

    def off(f, rg=0):
        return [(x - dy * wd(i / N) * f * (1 + rg * abs(math.sin(math.pi * i / 4))), y + dx * wd(i / N) * f * (1 + rg * abs(math.sin(math.pi * i / 4)))) for i, (x, y, dx, dy) in enumerate(pts)]

    def band(f0, f1, col, r0=0, r1=0):
        a.path(poly(off(f0, r0) + off(f1, r1)[::-1]), col)
    k = w0 / 10
    band(-1, 1, '#3d2213', .09, .09)
    band(-1, -.5, '#8a4a20', .07)
    band(-1, -.84, '#f0ac58', .07)
    band(.5, 1, '#22140c', 0, .09)
    a.path(poly(off(.98, .09), False), stroke='#58b8c2', sw=n(.8 * k), op=.55)
    d = ''
    for i in range(4, N - 1, 4):
        x, y, dx, dy = pts[i]
        w, q = wd(i / N) * 1.02, 2.6 * k
        d += f'M{n(x + dy * w)} {n(y - dx * w)}Q{n(x + dx * q)} {n(y + dy * q)} {n(x - dy * w)} {n(y + dx * w)}'
    a.path(d, stroke='#160c07', sw=n(.9 * k), op=.8)
    x, y, dx, dy = pts[-1]
    rw, rh, teeth, k2 = w1 * 1.13, w1 * .6 * jaw, '', 18
    for i in range(k2):
        q = 2 * math.pi * i / k2
        c, s = math.cos(q), math.sin(q)
        e, m, p = (.4 + rh * .88 * c, rw * .9 * s), (.1 + rh * .46 * c, rw * .5 * s), (-s * rh * .15, c * rw * .13)
        teeth += poly([(e[0] + p[0], e[1] + p[1]), m, (e[0] - p[0], e[1] - p[1])])
    a.add(f"<g transform='translate({n(x)} {n(y)}) rotate({n(math.degrees(math.atan2(dy, dx)))})'>"
          f"<ellipse rx='{n(rh)}' ry='{n(rw)}' fill='#d98f42'/><ellipse cx='.4' rx='{n(rh * .88)}' ry='{n(rw * .9)}' fill='#4a170c'/>"
          f"<ellipse cx='-.4' rx='{n(rh * .5)}' ry='{n(rw * .55)}' fill='#100604'/><path d='{teeth}' fill='#fff3d8'/></g>")


def cloud(a, cx, cy, k, sx, sy, c, lo, hi, seed, op=1):
    r, d = random.Random(seed), ''
    for _ in range(k):
        q = r.uniform(lo, hi)
        x = cx + max(-1.7, min(1.7, r.gauss(0, 1))) * sx
        y = cy - abs(r.gauss(0, 1)) * sy * (1 - abs(x - cx) / (sx * 2.6))
        d += f'M{n(x - q)} {n(y)}a{n(q)} {n(q)} 0 1 1 {n(2 * q)} 0a{n(q)} {n(q)} 0 1 1 {n(-2 * q)} 0z'
    a.path(d, c, op=op)


def shai_hulud(a, R, P, w0, w1, rings, k):
    bx, by = P[0]
    cloud(a, bx + 2 * k, by - 22 * k, 22, 15 * k, 8 * k, '#a9642f', 2.6 * k, 5.6 * k, 4)
    worm(a, P, w0, w1, rings, 1.15)
    d = ''
    for _ in range(26):     # sand falling off its back
        t = R.uniform(.3, .85)
        x, y, dx, dy = bez(P, t)
        d += f'M{n(x + dy * w0 + R.uniform(-1, 1) * k)} {n(y - dx * w0 + R.uniform(0, 2) * k)}v{n(R.uniform(2, 8) * k)}'
    a.path(d, stroke='#f0ac58', sw=n(.7 * k), op=.55)
    cloud(a, bx - 2 * k, by - 18 * k, 24, 15 * k, 6 * k, '#c98546', 2 * k, 4.6 * k, 9)
    cloud(a, bx - 4 * k, by - 15 * k, 20, 17 * k, 4.5 * k, '#e6b072', 1.5 * k, 3.4 * k, 21)
    a.path(''.join(f'M{n(bx + R.gauss(-2, 17) * k)} {n(by - (24 + abs(R.gauss(0, 9))) * k)}h.01' for _ in range(40)), stroke='#ffd9a0', sw=n(1.1 * k), op=.85, extra=ROUND)


def fremen(a, x, y, s=1, staff=False):
    a.path(f'M{n(x - 2.4 * s)} {n(y)}L{n(x - 1.3 * s)} {n(y - 5.8 * s)}Q{n(x - 1.2 * s)} {n(y - 8.8 * s)} {n(x + .6 * s)} {n(y - 8.4 * s)}Q{n(x + 1.9 * s)} {n(y - 7.6 * s)} {n(x + 1.4 * s)} {n(y - 5.6 * s)}'
           f'L{n(x + 2.1 * s)} {n(y)}zM{n(x - 1.3 * s)} {n(y - 5.2 * s)}Q{n(x - 4 * s)} {n(y - 3.8 * s)} {n(x - 4.4 * s)} {n(y - 1 * s)}L{n(x - 1.6 * s)} {n(y - 1.6 * s)}z', INK)
    if staff:
        a.path(f'M{n(x + 3 * s)} {n(y + .2)}V{n(y - 9.6 * s)}', stroke=INK, sw=n(.8 * s))
    a.circle(x + .8 * s, y - 6.8 * s, .8 * s, '#8ff0f7')


def thopter(a, x, y, s=1, flip=1):
    q = lambda px, py: f'{n(x + px * s * flip)} {n(y + py * s)}'
    a.path(f'M{q(0, 0)}L{q(-3, -5.4)}L{q(9, -6.8)}zM{q(0, 0)}L{q(-7, -4.4)}L{q(-12, -6.6)}zM{q(1, .4)}L{q(6, 3.6)}L{q(13, 3)}zM{q(-1, .4)}L{q(-8, 2.6)}L{q(-13, 1.4)}z', '#ffe2b0', op=.55)
    a.path(f'M{q(-5.4, 0)}Q{q(-3.6, -2.2)} {q(0, -1.7)}L{q(10, -.5)}L{q(12.4, -2)}L{q(12, .8)}L{q(1, 1.6)}Q{q(-4, 2)} {q(-5.4, 0)}z', INK)
    a.circle(x - 3.4 * s * flip, y - .3 * s, .9 * s, '#8ff0f7')


def harvester(a, hx, y=58, k=1):
    q = lambda *p: poly([(hx + x * k, y + v * k) for x, v in p])
    cloud(a, hx + 34 * k, y - 6 * k, 20, 14 * k, 5 * k, '#a9642f', 1.8 * k, 4.4 * k, 31, .9)
    cloud(a, hx + 30 * k, y - 4 * k, 16, 13 * k, 3 * k, '#d99a58', 1.4 * k, 3 * k, 33, .9)
    a.path(q((-24, -2.5), (-19, -9), (-15, -10), (-13, -14.5), (-2, -14.5), (1, -11.5), (18, -11.5), (20, -6), (-15, -4)), '#1d110a')
    a.path(q((-2, -14.5), (1, -11.5), (18, -11.5), (20, -6), (15, -6), (13, -9.5), (-1, -9.5)), '#8a4a20')
    a.path(q((-14, -6), (18, -6), (20.4, -4.6), (20.4, -1.6), (18, -.2), (-14, -.2), (-16.4, -1.6), (-16.4, -4.6)), '#130b07')
    a.path(f'M{n(hx - 13 * k)} {n(y - 3.1 * k)}h{n(31 * k)}', stroke='#a8632c', sw=n(2.6 * k), extra=f" stroke-dasharray='.01 {n(5.16 * k)}' stroke-linecap='round'")
    a.path(f'M{n(hx - 10 * k)} {n(y - 14 * k)}v{n(-5.4 * k)}M{n(hx + 12 * k)} {n(y - 11 * k)}v{n(-5 * k)}', stroke='#1d110a', sw=n(k))
    a.circle(hx - 10 * k, y - 19.8 * k, .9 * k, '#ffcf7a')
    a.path(''.join(f'M{n(hx + x * k)} {n(y - 12 * k)}h{n(1.6 * k)}' for x in (-11, -7.4, -3.8)), stroke='#8ff0f7', sw=n(1.3 * k))


def page():
    R, a = random.Random(10191), Art()
    x0, x1, y0, y1, SX = -60, 364, -120, 110, 256
    paint(a)
    a.lin('s', [(0, '#0a1012'), (.3, '#11171a'), (.5, '#1f1a16'), (.64, '#46240f'), (.77, '#87411a'), (.89, '#cc7429'), (1, '#f5c882')], 0, y0, 0, 57, True)
    a.path(box(x0, y0, x1, y1), 'url(#s)')
    stars(a, R, (('#f0ddba', 90, .7, .55), ('#f0ddba', 34, 1.15, .8), ('#e3b468', 40, .9, .7), ('#7cc4c4', 34, .9, .75)), x0, x1, y0, 6, 1.35, lambda x, y: math.hypot(x - SX, y - 20) < 60)
    sparks(a, ((-22, -70, 3.4), (62, -88, 2.4), (150, -62, 2.8), (196, -96, 3.6), (22, -34, 2), (338, -84, 3)), '#fbe6bf', .9)
    strata(a, R, 30, x0, x1, -52, 6, '#a8561d', .2, 50, 170, 1.7)
    strata(a, R, 34, x0, x1, 8, 40, '#ffd9a0', .2, 40, 150, 1.7)
    # orbits of the two moons, drawn like an old star chart
    for r, op in ((66, .3), (88, .22), (118, .16)):
        a.circle(SX, 21, r, stroke='#58b8c2', sw=.5, op=op)
    a.path(ticks(SX, 21, 84.5, 88, 120, skip=lambda i: i % 10 == 0) + ticks(SX, 21, 82, 88, 12), stroke='#58b8c2', sw=.5, op=.3)
    for r, deg, q in ((66, 222, 2.3), (88, 252, 1.7), (118, 205, 2.6)):
        t = math.radians(deg)
        a.circle(SX + r * math.cos(t), 21 + r * math.sin(t), q, 'url(#b)')
    sun(a, SX, 21, 35)
    mesas(a, x0, 118, 57, 1.15, 3)
    a.path(box(x0, 38, x1, 58), 'url(#h)', op=.75)
    a.lin('e', [(0, '#b5662a'), (.3, '#6e3b1b'), (.7, '#24150d'), (1, '#120c09')])
    a.path(box(x0, 55.5, x1, y1), 'url(#e)')
    G = lambda id, y1, c1, y2, c2: a.lin(id, [(0, c1), (1, c2)], 0, y1, 0, y2, True)
    G('l1', 45, '#d07d36', 58, '#aa6028')
    G('d1', 45, '#7a411d', 58, '#a55c26')
    G('l2', 48, '#a65c29', 74, '#663719')
    G('d2', 48, '#3d200e', 74, '#643618')
    G('l3', 60, '#6b391b', 96, '#2a180e')
    G('d3', 60, '#22150d', 96, '#170f0a')
    G('l4', 78, '#3a2011', 112, '#160e0a')
    G('d4', 78, '#140d09', 112, '#0e0a08')
    for x, y, L, r in ((-52, 47, 60, 58), (45, 46.5, 80, 70), (146, 45, 64, 80), (218, 48, 60, 60), (352, 47, 60, 60)):
        dune(a, x, y, L, r, 58, 'url(#l1)', 'url(#d1)', '#ffd9a0', .85, 4, SX)
    harvester(a, -22, 57.6, 1)
    thopter(a, 176, 38, 1)
    for x, y, L, r in ((-70, 52, 90, 80), (92, 48.5, 84, 104), (232, 54.5, 70, 60)):
        dune(a, x, y, L, r, 74, 'url(#l2)', 'url(#d2)', '#f3c678', .85, 7, SX, 4)
    crest = curve(92, 48.5, 84, 104, 74)[1]
    for x, s, st in ((132, 1, True), (121, .95, False), (110.5, 1, True), (100, .9, False)):
        fremen(a, x, min((abs(bez(crest, i / 200)[0] - x), bez(crest, i / 200)[1]) for i in range(201))[1] + .5, s, st)
    shai_hulud(a, R, [(306, 88), (345, 36), (334, -36), (276, -27)], 15, 16.5, 27, 1.45)
    thopter(a, 24, -22, 1.5)
    thopter(a, 52, -33, .85)
    for x, y, L, r in ((-20, 63, 90, 120), (172, 66, 110, 100), (322, 68, 100, 120)):
        dune(a, x, y, L, r, 98, 'url(#l3)', 'url(#d3)', '#e3a04e', .8, 9, SX, 6)
    for x, y, L, r in ((60, 83, 130, 140), (250, 84, 130, 122)):
        dune(a, x, y, L, r, 124, 'url(#l4)', 'url(#d4)', '#b46f30', .6, 12, SX, 5)
    for c, k in (('#ffcf7a', 60), ('#e08a2e', 60)):     # spice in the air
        a.path(''.join(f'M{n(R.uniform(x0, x1))} {n(R.uniform(40, 96))}h.01' for _ in range(k)), stroke=c, sw=.9, op=.6, extra=ROUND)
    a.lin('fy', [(0, NIGHT, 0), (1, NIGHT, .92)])
    a.path(box(x0, 84, x1, y1), 'url(#fy)')
    return a.svg(1920, 1080, '-49 -118 400 225')


def strip():
    R, a = random.Random(1965), Art()
    W, HZ, SX, SY = 1920, 50, 1692, 44
    paint(a)
    a.lin('s', [(0, '#0e1516'), (.3, '#1b1a17'), (.55, '#4a260f'), (.77, '#8f4517'), (.92, '#cf7a2c'), (1, '#f0b868')], 0, 12, 0, HZ, True)
    a.path(box(0, 0, W, 200), 'url(#s)')
    stars(a, R, (('#f0ddba', 90, .9, .7), ('#e3b468', 60, .9, .6), ('#7cc4c4', 50, .9, .75)), 0, W, 12, 30, 1, lambda x, y: math.hypot(x - SX, y - SY) < 30)
    strata(a, R, 60, 0, W, 16, 28, '#a8561d', .3, 60, 190, 1.4)
    strata(a, R, 64, 0, W, 29, 44, '#ffd9a0', .22, 50, 170, 1.4)
    sun(a, SX, SY, 20.5)
    for s, e, k, sd in ((-20, 420, .62, 3), (470, 700, .7, 8), (930, 1290, .62, 5), (1360, 1560, .7, 11), (1800, 1960, .6, 14)):
        mesas(a, s, e, HZ + 2, k, sd)
    a.lin('e', [(0, '#b5662a'), (.3, '#6e3b1b'), (.75, '#24150d'), (1, '#120c09')], 0, HZ, 0, 82, True)
    a.path(box(0, HZ - .6, W, 200), 'url(#e)')
    G = lambda id, y1, c1, y2, c2: a.lin(id, [(0, c1), (1, c2)], 0, y1, 0, y2, True)
    G('l1', 42, '#d07d36', 56, '#9a5526')
    G('d1', 42, '#6e3a19', 56, '#8a4a1f')
    G('l2', 48, '#8a4a20', 76, '#2a180e')
    G('d2', 48, '#2c180d', 76, '#170f0a')
    x = -30
    while x < W + 40:
        dune(a, x, R.uniform(43.5, 46.5), R.uniform(46, 74), R.uniform(46, 74), 56, 'url(#l1)', 'url(#d1)', '#ffd9a0', .8, 3, SX)
        x += R.uniform(70, 118)
    harvester(a, 812, 52.5, .82)
    thopter(a, 906, 26.5, .8)
    thopter(a, 716, 23.5, .62)
    thopter(a, 1612, 25, .8)
    thopter(a, 1350, 27, .66)
    thopter(a, 330, 25, .6)
    dune(a, 1560, 42.6, 66, 74, 58, 'url(#l1)', 'url(#d1)', '#ffd9a0', .9, 3, SX)
    crest = curve(1560, 42.6, 66, 74, 58)[1]
    for x, st in ((1589, True), (1581, False), (1573, True), (1565, False)):
        fremen(a, x, min((abs(bez(crest, i / 200)[0] - x), bez(crest, i / 200)[1]) for i in range(201))[1] + .5, .84, st)
    shai_hulud(a, R, [(1754, 62), (1772, 43), (1764, 19), (1739, 26)], 5.4, 5.9, 17, .42)
    x = -40
    while x < W + 60:
        dune(a, x, R.uniform(52, 56), R.uniform(70, 110), R.uniform(70, 110), 82, 'url(#l2)', 'url(#d2)', '#e3a04e', .7, 6, SX, 2)
        x += R.uniform(110, 170)
    for c, k in (('#ffcf7a', 90), ('#e08a2e', 70)):
        a.path(''.join(f'M{n(R.uniform(0, W))} {n(R.uniform(38, 62))}h.01' for _ in range(k)), stroke=c, sw=1, op=.7, extra=ROUND)
    return a.svg(W, 200, f'0 0 {W} 200')


if __name__ == '__main__':
    print(page())
