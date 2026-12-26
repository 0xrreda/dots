"""Kintsugi: a broken plate for a moon, mended with gold, over the great wave."""
import math
import random
from itertools import pairwise

from lib import ROUND, Art, box, n, poly, puffs, smooth, stars, strata

GOLD, GLOW, INK, CREAM = '#c4933f', '#ffe6a6', '#10153a', '#f5edd6'


def paint(a):
    a.rad('g', [(0, '#fdeec6', .6), (.32, '#eebd8c', .26), (.65, '#93a0ea', .12), (1, '#93a0ea', 0)])
    a.rad('p', [(0, '#fff', .3), (.6, '#fff', 0), (.86, '#5a4a5c', .12), (1, '#3a3560', .42)], " cx='.42' cy='.38' r='.64'")
    a.lin('f', [(0, '#33408f'), (.55, '#5663ab'), (1, '#a99bb4')])
    a.lin('v', [(0, '#3c57bd'), (.45, '#26378d'), (1, '#161c49')])
    a.lin('h', [(0, '#ffe3bd', 0), (.6, '#ffe3bd', .5), (1, '#ffe3bd', 0)])
    a.rad('t', [(0, '#ffcf86', .7), (1, '#ffcf86', 0)])


def jag(pts, amp=1.1, step=5.5, seed=1):
    r, o = random.Random(seed), [pts[0]]
    for (ax, ay), (bx, by) in pairwise(pts):
        l = math.hypot(bx - ax, by - ay) or 1
        k, nx, ny = max(1, round(l / step)), -(by - ay) / l, (bx - ax) / l
        for i in range(1, k + 1):
            t, q = i / k, 0 if i == k else r.uniform(-amp, amp)
            o.append((ax + (bx - ax) * t + nx * q, ay + (by - ay) * t + ny * q))
    return o


def gild(a, d, w0, w1, op=1):
    a.path(d, stroke=GOLD, sw=n(w0), op=op, extra=ROUND)
    a.path(d, stroke=GLOW, sw=n(w1), op=op, extra=ROUND)


def plate(a, X, Y, k=1):
    """Drawn around (256, 31) with radius 22, then moved and scaled."""
    MX, MY, MR = 256, 31, 22
    with a.zoom(k, MX, MY, X - MX, Y - MY):
        a.circle(MX, MY, 80, 'url(#g)')
        a.defs(f"<clipPath id='c'><circle cx='{MX}' cy='{MY}' r='{MR}'/></clipPath>")
        rim = lambda d, r=MR + .6: (MX + r * math.cos(math.radians(d)), MY + r * math.sin(math.radians(d)))
        J1, J2 = (246.6, 35.4), (260.4, 27.4)
        L = lambda q, sd: jag(q, 1.5, 6, sd)
        west, mid, east = L([rim(188), J1], 31), L([J1, J2], 32), L([J2, rim(332)], 33)
        south, north, low = L([J1, rim(107)], 34), L([J2, rim(275)], 35), L([J2, (263, 37), rim(58)], 36)
        arc_ = lambda d0, d1: [rim(d0 + (d1 - d0) * q / 6, 40) for q in range(7)]
        a.add("<g clip-path='url(#c)'>")
        a.circle(MX, MY, MR, '#f3e7c9')
        for pts, c in ((west + arc_(188, 107) + south[::-1], '#e6d6b0'), (west + mid[1:] + north[1:] + arc_(275, 188), '#fdf5df'), (north[::-1] + east[1:] + arc_(332, 275), '#eddfbd'),
                       (south[::-1] + mid[1:] + low[1:] + arc_(58, 107), '#f5eacd'), (low[::-1] + east[1:] + arc_(-28, 58), '#e0cfa8')):
            a.path(poly(pts), c)
        a.circle(MX, MY, 19.6, stroke='#4a5fc4', sw=1.1, op=.85)
        a.circle(MX, MY, 17.6, stroke='#4a5fc4', sw=.5, op=.7)
        a.path('M236 43Q246 41 249 31T263 15.5M249 31q-5 -3 -7 -9M252.6 25q5 1 9.4 -1.4M245 38q5.6 2 10 .6', stroke='#33479f', sw=1.1, extra=ROUND)
        a.path(''.join(f'M{x} {y}h.01' for x, y in ((241, 20.6), (263.6, 22.4), (266, 15), (257.6, 37.6), (239.6, 39.4))), stroke='#33479f', sw=2, extra=ROUND)
        d = e = ''
        for x, y, r, t in ((243.4, 26.4, 1.75, 0), (255.4, 20.4, 1.9, 20), (248, 33.6, 1.6, 40), (261, 17, 1.5, 10), (253.4, 39.2, 1.6, 30)):
            for i in range(5):
                q = math.radians(72 * i + t)
                px, py = x + math.cos(q) * r, y + math.sin(q) * r
                d += f'M{n(px - r * .72)} {n(py)}a{n(r * .72)} {n(r * .72)} 0 1 1 {n(r * 1.44)} 0a{n(r * .72)} {n(r * .72)} 0 1 1 {n(-r * 1.44)} 0z'
            e += f'M{x} {y}h.01'
        a.path(d, '#dd6a40')
        a.path(e, stroke='#ffe08f', sw=1.5, extra=ROUND)
        a.circle(MX, MY, MR, 'url(#p)')
        d = ''.join(poly(l, False) for l in (west + mid[1:] + east[1:], south, north, low))
        a.path(d, stroke='#8f6524', sw=1.9, op=.4)
        gild(a, d, 1.35, .55)
        a.path(poly([(244.8, 34.6), (247.4, 33.4), (249, 35.4), (246.4, 37.6)]), GOLD)
        a.path(poly([(245.8, 34.9), (247.3, 34.2), (248, 35.4), (246.4, 36.4)]), GLOW)
        a.add('</g>')
        a.circle(MX, MY, MR, stroke='#d9ac5c', sw=1.1)
        a.circle(MX, MY, MR + .9, stroke='#fff0c4', sw=.4, op=.7)


def kumo(a, x, y, w, c='#f6dcb4', o='#d98458', op=.95, s=1):
    """Clouds, the way prints draw them."""
    h, d = 2.5 * s, ''
    for dx, dy, q in ((0, 0, 1), (.17, -1.7, .6), (.3, -3.2, .32)):
        l = w * q
        d += f'M{n(x + w * dx)} {n(y + dy * h / 2 - h / 2)}h{n(l)}a{n(h / 2)} {n(h / 2)} 0 0 1 0 {n(h)}h{n(-l)}a{n(h / 2)} {n(h / 2)} 0 0 1 0 {n(-h)}z'
    a.path(d, stroke=o, sw=n(1.3 * s ** .5), op=op)
    a.path(d, c, op=op)


def crane(a, x, y, s, c='#fff6e2'):
    q = lambda *v: ' '.join(f'{n(x + px * s)} {n(y + py * s)}' for px, py in v)
    a.path(f'M{q((-7, .2))}Q{q((-4, -1.2), (-1.6, -.5))}Q{q((0, -5.6), (4.4, -7.4))}Q{q((3, -3), (2.4, -.7))}L{q((7.4, .5))}L{q((2, .9))}Q{q((-1.5, 1.3), (-3, .4))}Q{q((-5, -.1), (-7, .2))}z', c)
    a.path(f'M{q((.4, -3.4))}Q{q((2, -6.2), (4.4, -7.4))}Q{q((3.6, -5.2), (3, -3.4))}z', INK)
    a.path(f'M{q((-6.8, .1))}l{n(-1.8 * s)} {n(.3 * s)}', stroke='#e58a55', sw=n(.6 * s))


def hills(a, x0, x1, col, y0, amp, seed, base, op=None, k=1):
    r = random.Random(seed)
    p = [r.uniform(0, 6) for _ in range(3)]
    f = lambda x: y0 + amp * (math.sin(x / 41 / k + p[0]) + .55 * math.sin(x / 19 / k + p[1]) + .5 * math.sin(x / 97 / k + p[2]))
    a.path(smooth([(x, f(x)) for x in range(int(x0), int(x1) + 13, 13)], base), col, op=op)


def fuji(a, cx, y, k=1, base=58):
    q = lambda *v: ' '.join(f'{n(cx + px * k)} {n(y + py * k)}' for px, py in v)
    a.path(f'M{q((-2.6, 0))}L{q((-1, .7), (.8, -.2), (2.6, .3))}C{q((12, 8.4), (34, 16.5), (70, 20))}V{n(base)}H{n(cx - 64 * k)}V{n(y + 20 * k)}C{q((-32, 16.5), (-10.5, 8.4), (-2.6, 0))}z', 'url(#f)')
    a.path(f'M{q((2.6, .3))}C{q((12, 8.4), (34, 16.5), (70, 20))}H{n(cx + 14 * k)}L{q((9, 13), (10, 9.6), (4.4, 5))}z', '#2b3780', op=.5)
    a.path(f'M{q((-2.6, 0))}L{q((-1, .7), (.8, -.2), (2.6, .3))}C{q((6.4, 4), (11, 7.4), (16.4, 10.2))}L{q((12.4, 9.4), (12.6, 12.4), (8.6, 8.8), (7, 13), (3.6, 8.6), (1, 14.4), (-2, 9), (-5, 12.4), (-7, 8.6), (-10.6, 11), (-11.4, 8.8), (-15.6, 10))}C{q((-10, 7), (-6, 4), (-2.6, 0))}z', CREAM)
    a.path(f'M{q((2.6, .3))}C{q((6.4, 4), (11, 7.4), (16.4, 10.2))}L{q((12.4, 9.4), (12.6, 12.4), (8.6, 8.8), (7, 13), (3.6, 8.6), (3, 4))}z', '#a9b6ea', op=.95)


def ripple(a, R, x0, x1, k, c, op, sw, ylo, yhi, cx=None, sd=20, grow=.28):
    d = ''
    for _ in range(k):
        x = R.gauss(cx, sd) if cx else R.uniform(x0, x1)
        y = ylo + (yhi - ylo) * R.random() ** 1.3
        w = R.uniform(3, 6) + (y - ylo) * grow
        if x0 < x < x1 - w:
            d += f'M{n(x)} {n(y)}q{n(w / 2)} {n(-w * .1)} {n(w)} 0'
    a.path(d, stroke=c, sw=sw, op=op, extra=ROUND)


def boat(a, x, y, s=1, flip=1):
    q = lambda *v: ' '.join(f'{n(x + px * s * flip)} {n(y + py * s)}' for px, py in v)
    a.path(f'M{q((-9, -1.4))}Q{q((0, 1.6), (10, -2.6))}L{q((7.6, 1.4))}Q{q((0, 3), (-6.6, 1.4))}z', '#161b45')
    a.path(f'M{q((-9, -1.4))}Q{q((0, 1.6), (10, -2.6))}', stroke='#e8cf9c', sw=n(.6 * s), op=.9)
    a.path(f'M{q((-3.4, -12.4))}Q{q((.6, -13), (4.6, -12.4))}Q{q((6.4, -6), (5, -1))}Q{q((.6, -.2), (-4, -1))}Q{q((-2.2, -6), (-3.4, -12.4))}z', '#f7ecd0')
    a.path(f'M{q((-1, -12.7))}Q{q((.6, -6), (-1, -.6))}M{q((1.8, -12.8))}Q{q((3.4, -6), (2, -.6))}', stroke='#8d95cf', sw=n(.5 * s))
    a.path(f'M{q((-3, -8))}Q{q((1, -7.4), (5.6, -8))}L{q((5.6, -5.6))}Q{q((1, -5), (-2.8, -5.6))}z', '#dd6a40', op=.95)
    a.path(f'M{q((-5, 4))}h{n(7 * s)}M{q((-3, 6))}h{n(8 * s)}M{q((0, 8))}h{n(4 * s)}', stroke='#f7ecd0', sw=n(.8 * s), op=.4)


def bridge(a, x0, y0, x1, y1, rise, s=1):
    """A red garden bridge from one shore to the other."""
    def at(u, up=0):
        return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - rise * 4 * u * (1 - u) - up * s
    arch = lambda up: poly([at(i / 16, up) for i in range(17)], False)
    legs = [at(u) for u in (.2, .46, .72)]
    low = max(y0, y1) + 1.4 * s
    a.path(''.join(f'M{n(x)} {n(low + s)}V{n(low + 6 * s)}' for x, _ in legs), stroke='#dd6a40', sw=n(1.3 * s), op=.4, extra=f" stroke-dasharray='{n(1.4 * s)} {n(1.1 * s)}'")
    a.path(''.join(f'M{n(x)} {n(y)}V{n(low)}' for x, y in legs), stroke='#8f3a26', sw=n(1.1 * s))
    a.path(arch(-.9), stroke=INK, sw=n(1.1 * s))
    a.path(arch(0), stroke='#d15a33', sw=n(1.5 * s))
    a.path(arch(2), stroke='#d15a33', sw=n(.55 * s))
    a.path(''.join(f'M{n(x)} {n(y)}v{n(-4.2 * s)}' for x, y in (at(i / 8) for i in range(9))), stroke='#d15a33', sw=n(.9 * s))
    a.path(arch(3.7), stroke='#d15a33', sw=n(.9 * s))
    a.path(arch(4.1) + arch(.6), stroke='#ffa873', sw=n(.4 * s), op=.9)


def islet(a, x, y, s=1):
    """A rock with a pine on it."""
    P = lambda *v: poly([(x + px * s, y + py * s) for px, py in v])
    with a.zoom(.3 * s, 288, 53, x - 288 - .6 * s, y - 53 - 5.6 * s):
        pine(a)
    a.path(P((-12, 1), (-10.4, -2.2), (-7, -3), (-5, -6.4), (-1.6, -7.4), (1.8, -6.2), (3.4, -3.4), (6.6, -3.8), (9.4, -1.6), (11, 1), (4, 2.4), (-6, 2.4)), '#141a45')
    a.path(P((-10.4, -2.2), (-7, -3), (-5, -6.4), (-1.6, -7.4), (-3, -3.6), (-6, -.6), (-10.8, .4)) + P((3.4, -3.4), (6.6, -3.8), (5.6, -1.4), (3, -.2)), '#56649f', op=.85)
    a.path(''.join(f'M{n(x + dx * s)} {n(y + dy * s)}q{n(w * .25 * s)} {n(-1.2 * s)} {n(w * .5 * s)} 0t{n(w * .5 * s)} 0' for dx, dy, w in ((-14, 1.6, 13), (-1, 2.4, 14), (-9, 4, 12))), stroke=CREAM, sw=n(.9 * s), op=.75, extra=ROUND)


def keep(a, cx, base, s=1):
    """The white keep of a castle on its stone foot, with a golden fish on each end of the roof."""
    q = lambda *v: ' '.join(f'{n(cx + px * s)} {n(base + py * s)}' for px, py in v)
    X, Y = (lambda v: n(cx + v * s)), (lambda v: n(base + v * s))
    a.path(f'M{q((-19, 1.4))}Q{q((-14.8, -3), (-13.8, -8))}H{X(13.8)}Q{q((14.8, -3), (19, 1.4))}z', '#55619f')
    a.path(f'M{q((3, 1.4))}V{Y(-8)}H{X(13.8)}Q{q((14.8, -3), (19, 1.4))}z', '#363f82')
    d = ''
    for i, y in enumerate((-6, -4, -2, 0)):
        w = 14 + 1.3 * i
        d += f'M{q((-w, y))}H{X(w)}' + ''.join(f'M{q((x + 1.7 * (i % 2), y))}v{n(-2 * s)}' for x in range(-13, 14, 4))
    a.path(d, stroke='#1d2559', sw=n(.45 * s), op=.75)
    wall = shade = wood = win = roof = lit = eave = ''
    # half the width of a storey, its floor and its top, how far the roof stands out, its height and half its ridge
    for hw, y0, y1, out, h, r in ((12.4, -8, -15, 4, 4.4, 9.4), (9.2, -18, -24, 3.8, 4.2, 6.4), (6.2, -27, -32, 4, 5.4, 5.2)):
        wall += f'M{q((-hw, y0))}V{Y(y1)}H{X(hw)}V{Y(y0)}z'
        shade += f'M{q((hw * .3, y0))}V{Y(y1)}H{X(hw)}V{Y(y0)}z'
        wood += f'M{q((-hw, y0))}V{Y(y0 - 1.9)}H{X(hw)}V{Y(y0)}z'
        k = int(hw / 2)
        win += ''.join(f'M{q(((i - (k - 1) / 2) * hw * 1.8 / k, y0 - 2.7))}v{n(-1.8 * s)}' for i in range(k))
        e, w = y1 + .8, hw + out
        roof += f'M{q((-w, e - 1.7))}Q{q((-w * .84, e), (-w * .64, e + .2))}H{X(w * .64)}Q{q((w * .84, e), (w, e - 1.7))}Q{q((w * .76, e - 1.9), (r, e - h))}H{X(-r)}Q{q((-w * .76, e - 1.9), (-w, e - 1.7))}z'
        lit += f'M{q((-w, e - 1.7))}Q{q((-w * .76, e - 1.9), (-r, e - h))}H{X(r)}'
        eave += f'M{q((-w * .66, e + .35))}H{X(w * .66)}'
    a.path(wall, '#efe4d6')
    a.path(shade, '#aeaad2')
    a.path(wood, '#2c2552')
    a.path(win, stroke='#ffb65c', sw=n(1.3 * s))
    a.path(roof, '#27316f')
    a.path(eave, stroke='#e58a55', sw=n(.6 * s), op=.9)
    a.path(lit, stroke='#e6c98c', sw=n(.7 * s), extra=ROUND)
    side = lambda x, w, y, h: f'M{q((x - w, y))}Q{q((x - w * .42, y - h * .36), (x, y - h))}Q{q((x + w * .42, y - h * .36), (x + w, y))}'
    curl = lambda x, w, y, h: f'M{q((x - w, y))}C{q((x - w * .45, y), (x - w * .5, y - h), (x, y - h))}C{q((x + w * .5, y - h), (x + w * .45, y), (x + w, y))}'
    a.path(side(0, 8, -14.2, 6.6) + 'z', '#27316f')         # a gable in each of the lower roofs
    a.path(side(0, 5, -14.2, 4.2) + 'z', '#efe4d6')
    a.path(side(0, 8, -14.2, 6.6), stroke='#e6c98c', sw=n(.7 * s), extra=ROUND)
    a.path(curl(0, 6.6, -23.2, 3.6) + 'z', '#efe4d6')
    a.path(curl(0, 6.6, -23.2, 3.6), stroke='#27316f', sw=n(1.7 * s), extra=ROUND)
    a.path(curl(0, 6.6, -24, 3.6), stroke='#e6c98c', sw=n(.6 * s), extra=ROUND)
    for f in (-1, 1):
        g = lambda *v, f=f: q(*((f * (4.7 + px), -36.6 + py) for px, py in v))
        a.path(f'M{g((-1.4, .2))}Q{g((-.4, -.3), (-.3, -1.5))}L{g((-.7, -2.9), (.3, -2.4), (1.3, -3.1))}Q{g((.6, -2), (.8, -1.2))}Q{g((1, -.2), (.2, .2))}z', '#e8bd62')
    a.path(f'M{q((-7.6, 1.4))}V{Y(-4.4)}H{X(-1)}V{Y(1.4)}z', INK)       # the gate, open
    a.path(f'M{q((-6.4, 1.4))}V{Y(-3)}H{X(-2.2)}V{Y(1.4)}z', '#ffc06e')
    a.path(f'M{q((-10, -4))}Q{q((-8.2, -4.4), (-7, -6.2))}H{X(-1.6)}Q{q((-.4, -4.4), (1.4, -4))}z', INK)
    a.path(f'M{q((-10, -4))}Q{q((-8.2, -4.4), (-7, -6.2))}H{X(-1.6)}', stroke='#e6c98c', sw=n(.5 * s), extra=ROUND)


def pine(a):
    """Leans over the plate from the right. Drawn in place, scale it from outside."""
    def pad(cx, cy, w, h=4):
        k = max(3, int(w / 3))
        u, r = w / k, random.Random(int(cx * 7 + cy))
        d, t, prev = f'M{n(cx - w / 2)} {n(cy)}', '', (cx - w / 2, cy)
        for i in range(k):
            nx, ny = cx - w / 2 + u * (i + 1), cy - (h * .72 * math.sin(math.pi * (i + 1) / k) if i < k - 1 else 0)
            top = cy - h * (.45 + .75 * math.sin(math.pi * (i + .5) / k)) * r.uniform(.85, 1.15)
            t += f'Q{n((prev[0] + nx) / 2)} {n(top)} {n(nx)} {n(ny)}'
            prev = (nx, ny)
        return d + t + f'Q{n(cx)} {n(cy + 1.7)} {n(cx - w / 2)} {n(cy)}z', d + t
    a.path('M288 53C285 46 293 42 288.6 35.6S279 30 282 23.4M289.6 41C283 41.4 278 42 273 40M288 35C293 32 296 31.6 299 32.4', stroke='#0c1030', sw=1.9, extra=ROUND)
    a.path('M286.6 51.6C284 46 291.6 41.6 287.6 36', stroke='#9a8a86', sw=.6, op=.9)
    dk = hl = ''
    for x, y, w, h in ((272.4, 41.6, 15, 4.6), (280.6, 25.4, 17, 5.4), (277.4, 33, 12, 3.8), (297, 33.4, 13, 4.4), (286.4, 19.6, 11, 4.2), (292.6, 26.6, 9, 3.4)):
        d, t = pad(x, y, w, h)
        dk += d
        hl += t
    a.path(dk, '#121a40')
    a.path(hl, stroke='#8fae9a', sw=.8, op=.9)


def castle_hill(a, foot=88, end=((352, 46.6), (380, 46), (380, 200))):
    P = lambda *p: poly(p)
    a.path(P((240, 70), (249, 65), (257, 63.4), (262, 59), (268, 57.6), (273, 53.4), (283, 51.6), (296, 49.4), (312, 48.4), (334, 48.4), *end, (232, foot)), '#141a45')
    a.path(P((249, 65), (257, 63.4), (262, 59), (268, 57.6), (273, 53.4), (283, 51.6), (278, 56), (271, 60.4), (266, 64), (258, 67), (246, 69)), '#56649f', op=.85)
    a.path('M313 48.6C309 52 318 54 307 57S282 60 288 64.6S276 69 262 70L266 72.6C282 71.6 297 69 294.6 65S304 62 312 59S319 52 318.6 48.6z', '#7a82b8', op=.7)
    a.path(''.join(f'M{x} {y}h{w}' for x, y, w in ((312, 50.4, 6), (312.4, 52.4, 5.6), (311.6, 54.6, 5.6), (306, 57.2, 8), (298, 59.4, 9), (289, 61.6, 10), (287.6, 64, 8), (288, 66.4, 8), (278, 68.8, 14))), stroke='#141a45', sw=.7, op=.8)
    r, d = random.Random(5), ''
    for _ in range(46):
        x, y = r.uniform(270, 366), r.uniform(54, foot - 12)
        if not (284 < x < 322 and y < 66) and x < end[-1][0] - 40 + (y < 60) * 20:
            d += f'M{n(x)} {n(y)}q1 -2 2.4 -2.4'
    a.path(d, stroke='#3d4a92', sw=.8, op=.9)
    a.path(''.join(f'M{x} {y}q{n(w * .25)} -1.5 {n(w * .5)} 0t{n(w * .5)} 0' for x, y, w in ((238, 70.4, 12), (248, 66.6, 10), (262, 62.6, 7), (244, 73.4, 18), (236, 77.4, 12), (232, 81.6, 9), (237, 86, 14))), stroke=CREAM, sw=1, op=.75, extra=ROUND)
    a.path('M347 50Q346 42 349 34M346.4 44Q342 40 340 35', stroke=INK, sw=1.8)
    for cx, cy, k, sx, sy, c, lo, hi, sd in ((345.6, 32.6, 44, 5.2, 4.4, '#c9785c', 1, 1.9, 3), (344.6, 31.4, 46, 5, 4, '#f0b898', .8, 1.5, 4), (343.6, 30.2, 32, 4.8, 3.4, '#fde3cd', .5, 1, 5)):
        a.path(puffs(random.Random(sd), cx, cy, k, sx, sy, lo, hi), c)
    keep(a, 319.4, 48.6, .94)
    a.path(puffs(random.Random(11), 299, 48.6, 12, 4, 1.2, 1.5, 2.6) + puffs(random.Random(12), 332, 48.6, 14, 6, 1.3, 1.3, 2.8), INK)
    for x, y in ((302.6, 56.4), (282.4, 61.8), (326.4, 53.4)):
        a.circle(x, y - 5, 5, 'url(#t)')
        a.path(f'M{x} {y}V{n(y - 4)}', stroke='#4a2f3a', sw=1)
        a.path(P((x - 1.5, y - 3.2), (x + 1.5, y - 3.2), (x + 1.8, y - 6.6), (x - 1.8, y - 6.6)), '#ffd48d')
        a.path(P((x - 2.5, y - 6.4), (x + 2.5, y - 6.4), (x + 1.2, y - 7.6), (x - 1.2, y - 7.6)) + P((x - 1.8, y - 2.7), (x + 1.8, y - 2.7), (x + 1.8, y - 3.4), (x - 1.8, y - 3.4)), '#4a2f3a')
    pine(a)


def wave(a, ox, oy, k, foot, flip=1):
    """The great wave."""
    g = lambda x, y: (ox + x * k * flip, oy + y * k)
    crest = [(-46, 84), (-14, 50), (20, 20), (58, 4), (96, 5), (124, 20), (136, 42)]
    lip = [(136, 42), (122, 33), (105, 35), (92, 50), (91, 70), (104, 88), (132, 100), (170, 98), (206, 90), (250, 100)]
    slope = [(250, 100), (286, 114), (322, 140), (350, 176)]
    G = lambda pts: [g(*p) for p in pts]
    a.path(smooth(G(crest), None, 1) + 'C' + smooth(G(lip), None, 1).split('C', 1)[1] + 'C' + smooth(G(slope), None, 1).split('C', 1)[1] + f'V{n(foot)}H{n(g(-46, 0)[0])}z', 'url(#v)')
    d = e = ''
    for j in range(7):
        u = j / 6
        d += smooth(G([(8 + 76 * u, 34 - 17 * u), (4 + 76 * u, 56 - 10 * u), (16 + 72 * u, 82 - 4 * u), (52 + 62 * u, 104 - 2 * u), (104 + 60 * u, 112 - 6 * u)]), None, 1)
    a.path(d, stroke='#b9c8fb', sw=n(3.1 * k), op=.8, extra=ROUND)
    for j in range(3):
        e += smooth(G([(-30 + 22 * j, 84 - 14 * j), (-26 + 24 * j, 104 - 8 * j), (-8 + 26 * j, 124)]), None, 1)
    a.path(e, stroke='#8ea3ee', sw=n(2.6 * k), op=.6, extra=ROUND)
    r = random.Random(9)

    def at(pts, t):
        s = t * (len(pts) - 1)
        i = min(int(s), len(pts) - 2)
        u, p0, p1, p2, p3 = s - i, pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        f = lambda c: .5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * u + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * u * u + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * u ** 3)
        return f(0), f(1)

    def blobs(pts, k0, lo, hi, t0=0, t1=1, dy=0):
        d = ''
        for i in range(k0):
            x, y = g(*at(pts, t0 + (t1 - t0) * i / (k0 - 1)))
            q = (lo + (hi - lo) * r.random()) * k
            d += f'M{n(x - q)} {n(y + dy * k)}a{n(q)} {n(q)} 0 1 1 {n(2 * q)} 0a{n(q)} {n(q)} 0 1 1 {n(-2 * q)} 0z'
        return d

    def claw(x, y, ang, l, w, bend=.75):
        A = math.radians(ang)
        tip = (x + math.cos(A + bend * .7) * l, y + math.sin(A + bend * .7) * l)
        m, px, py = (x + math.cos(A - .25) * l * .72, y + math.sin(A - .25) * l * .72), -math.sin(A) * w / 2, math.cos(A) * w / 2
        p = [g(x - px, y - py), g(m[0] - px * .9, m[1] - py * .9), g(*tip), g(m[0] + px * .5, m[1] + py * .5), g(x + px, y + py)]
        return f'M{n(p[0][0])} {n(p[0][1])}Q{n(p[1][0])} {n(p[1][1])} {n(p[2][0])} {n(p[2][1])}Q{n(p[3][0])} {n(p[3][1])} {n(p[4][0])} {n(p[4][1])}z'
    a.path(blobs(crest, 22, 5, 8, .2, 1, 2.6), '#8fa3ea')
    c = ''
    for i in range(12):
        x, y = at(crest, .5 + .5 * i / 11)
        c += claw(x, y, -52 + 112 * i / 11 + r.uniform(-9, 9), r.uniform(12, 19), 6.4)
    for i in range(9):
        x, y = at(lip, .33 * i / 8)
        c += claw(x, y + 1, 58 + 52 * i / 8 + r.uniform(-10, 10), r.uniform(13, 20), 6.4, .6)
    a.path(blobs(crest, 26, 4.4, 7.4, .16, 1) + blobs(lip, 10, 3.6, 6, 0, .36) + c, CREAM)
    a.path(''.join('M{} {}h.01'.format(*map(n, g(136 + abs(r.gauss(0, 17)), r.uniform(-6, 74)))) for _ in range(30)), stroke=CREAM, sw=n(2.6 * k), op=.9, extra=ROUND)
    a.path(smooth(G([(128, 101), (156, 99), (188, 93), (214, 95), (246, 103)]), None, 1) + smooth(G([(150, 108), (182, 102), (210, 104)]), None, 1), stroke=CREAM, sw=n(2.4 * k), op=.55, extra=ROUND)


def petals(a, R, k, x0, x1, y0, y1, s=1.5, skip=lambda x, y: False):
    d = ''
    for _ in range(k):
        x, y, t = R.uniform(x0, x1), R.uniform(y0, y1), R.uniform(0, 3.1)
        if skip(x, y):
            continue
        dx, dy = math.cos(t) * s, math.sin(t) * s
        d += f'M{n(x - dx)} {n(y - dy)}Q{n(x - dy)} {n(y + dx)} {n(x + dx)} {n(y + dy)}Q{n(x + dy * .4)} {n(y - dx * .4)} {n(x - dx)} {n(y - dy)}z'
    a.path(d, '#fbd3b8', op=.85)


def page():
    R, a = random.Random(1482), Art()
    x0, x1, y0, y1, MX, MY, HZ = -60, 364, -120, 110, 256, 8, 55.4
    paint(a)
    a.lin('s', [(0, '#0a0e27'), (.28, '#0f1435'), (.5, '#1a2152'), (.68, '#2e3875'), (.8, '#535a9a'), (.89, '#9a87a2'), (.95, '#dca57a'), (1, '#f6d6a4')], 0, y0, 0, HZ + 2, True)
    a.path(box(x0, y0, x1, y1), 'url(#s)')
    strata(a, R, 40, x0, x1, -70, 24, '#6f7ed0', .14, 60, 190, 1.8)
    strata(a, R, 30, x0, x1, 24, 50, '#ffd9b0', .22, 40, 150, 1.8)
    far = lambda x, y: math.hypot(x - MX, y - MY) < 42
    stars(a, R, (('#e8cf9c', 90, .8, .7), ('#c4933f', 60, .95, .8), ('#b0d8ee', 40, .8, .6), ('#ffe6a6', 26, 1.25, .85)), x0, x1, y0, 20, 1.3, far)
    # the sky itself is cracked and mended
    seams = [[], []]

    def seam(pts, thin=0, seed=1, amp=1.1, shade=None):
        l = jag(pts, amp, 12, seed)
        seams[thin].append(poly(l, False))
        if shade:
            a.path(poly(l + shade[0]), '#05081c', op=shade[1])
    r = lambda d, q=36.5: (MX + q * math.cos(math.radians(d)), MY + q * math.sin(math.radians(d)))
    seam([r(205), (206, -20), (196, -44), (168, -50), (143, -68), (106, -62), (76, -80), (40, -70), (8, -84), (-28, -74), (-62, -88)], seed=3, shade=([(-62, -122), (300, -122), (262, -60), (256, -28)], .26))
    seam([r(262), (246, -46), (258, -72), (250, -96), (262, -122)], seed=5)
    seam([r(318), (300, -38), (322, -48), (334, -74), (366, -82)], seed=7, shade=([(366, -122), (262, -122), (250, -96), (258, -72)], .16))
    for p, sd in (([(168, -50), (160, -76), (172, -98), (166, -122)], 2), ([(143, -68), (138, -88)], 4), ([(106, -62), (92, -44), (58, -38), (44, -24)], 6), ([(76, -80), (84, -104), (78, -122)], 10), ([(40, -70), (30, -52), (2, -48)], 9),
                  ([(8, -84), (2, -106), (10, -122)], 8), ([(-28, -74), (-36, -52), (-62, -44)], 13), ([(322, -48), (340, -34), (366, -36)], 16), ([(334, -74), (326, -96), (336, -122)], 14), ([(58, -38), (52, -52)], 18), ([(250, -96), (228, -104), (212, -122)], 19), ([(196, -44), (184, -26)], 20)):
        seam(p, 1, sd)
    gild(a, ''.join(seams[1]), .8, .3, .75)
    gild(a, ''.join(seams[0]), 1.35, .55, .95)
    plate(a, MX, MY, 1.62)
    # Fuji and the sea
    hills(a, x0, x1, '#7f83bb', 49, 2.4, 8, 60, .75)
    fuji(a, 122, 27.6, 1.38, 58)
    a.path(box(x0, 40, x1, 59), 'url(#h)', op=.75)
    a.lin('w', [(0, '#7f8dcf'), (.06, '#4c5cb0'), (.26, '#2f3e8e'), (.6, '#1e2661'), (1, '#151a3d')], 0, HZ, 0, 106, True)
    a.path(box(x0, HZ, x1, y1), 'url(#w)')
    a.path(f'M{x0} {HZ}H{x1}', stroke='#ffe3bd', sw=.6, op=.7)
    ripple(a, R, x0, x1, 150, '#93a4ec', .42, .8, 57, 106, grow=.32)
    ripple(a, R, x0, x1, 40, '#f0c9a4', .4, .7, 56, 61)
    ripple(a, R, 196, 300, 54, '#fff0c9', .85, .9, 56.6, 82, 236, 13, .3)
    boat(a, 152, 57.8, .7)
    boat(a, 118, 63, 1.15)
    kumo(a, 60, 44, 30, s=1.1)
    kumo(a, 148, 47, 24, s=.9)
    crane(a, 66, -4, 1.7)
    crane(a, 44, -15, 1.2)
    crane(a, 80, -20, 1)
    with a.zoom(1.34, 351, 92):
        castle_hill(a, 106)
    kumo(a, 218, 45, 26, s=1.05)
    islet(a, 168, 74, 1)
    bridge(a, 176, 72, 206, 71, 6, 1.3)
    wave(a, -52, 16, .66, y1)
    boat(a, 146, 88, 1.7, -1)
    petals(a, random.Random(77), 64, x0, x1, -70, 98, 1.6, lambda x, y: far(x, y) or (92 < x < 212 and -20 < y < 30) or (284 < x < 330 and -22 < y < 36))
    a.lin('fy', [(0, '#151a3d', 0), (1, '#151a3d', .85)])
    a.path(box(x0, 88, x1, y1), 'url(#fy)')
    return a.svg(1920, 1080, '-49 -118 400 225')


def strip():
    R, a = random.Random(1482), Art()
    W, HZ, MX, MY = 1920, 48, 1690, 37
    paint(a)
    a.lin('s', [(0, '#0e1230'), (.35, '#1a2050'), (.62, '#2c3670'), (.8, '#4d5695'), (.9, '#94839f'), (.96, '#dca274'), (1, '#f6d6a4')], 0, 12, 0, HZ + 1, True)
    a.path(box(0, 0, W, 200), 'url(#s)')
    strata(a, R, 60, 0, W, 15, 32, '#6f7ed0', .2, 60, 190, 1.4)
    strata(a, R, 50, 0, W, 32, 46, '#ffd9b0', .24, 50, 170, 1.4)
    far = lambda x, y: math.hypot(x - MX, y - MY) < 22
    stars(a, R, (('#e8cf9c', 110, .9, .75), ('#c4933f', 70, 1, .8), ('#b0d8ee', 40, .9, .6)), 0, W, 12, 36, 1, far)
    r, seams = random.Random(4), ['', '']
    pts: list[tuple[float, float]] = [(MX - 17, MY - 9)]
    x, up = MX - 30, True
    while x > -40:      # one long golden crack behind the tabs
        pts.append((x, r.uniform(17.5, 20) if up else r.uniform(24, 28)))
        up, x = not up, x - r.uniform(26, 52)
    seams[0] += poly(jag(pts, .9, 12, 3), False)
    for px, py in pts[1:]:
        if r.random() < .62:
            s = r.choice((-1, 1))
            l = [(px, py)] + ([(px + s * r.uniform(3, 6), py - r.uniform(6, 9))] if py < 21 else [(px + s * r.uniform(7, 14), py + r.uniform(2, 5)), (px + s * r.uniform(20, 32), py + r.uniform(4, 8))])
            seams[1] += poly(jag(l, .6, 8, int(px)), False)
    seams[0] += poly(jag([(MX + 16, MY - 10), (1722, 20), (1748, 25), (1778, 18), (1812, 26), (1846, 19), (1884, 26), (1930, 18)], .9, 12, 6), False)
    gild(a, seams[1], .8, .3, .75)
    gild(a, seams[0], 1.25, .5, .95)
    plate(a, MX, MY, .86)
    hills(a, 0, W, '#7f83bb', 44.6, 1.6, 8, 60, .75)
    fuji(a, 1548, 32, .8, HZ + 3)
    fuji(a, 1010, 34, .7, HZ + 3)
    fuji(a, 250, 33, .74, HZ + 3)
    a.path(box(0, HZ - 10, W, HZ + 3), 'url(#h)', op=.75)
    a.lin('w', [(0, '#7f8dcf'), (.1, '#4c5cb0'), (.36, '#2c3a86'), (.72, '#1b2258'), (1, '#151a3d')], 0, HZ, 0, 82, True)
    a.path(box(0, HZ, W, 200), 'url(#w)')
    a.path(f'M0 {HZ}H{W}', stroke='#ffe3bd', sw=.6, op=.7)
    ripple(a, R, 0, W, 330, '#93a4ec', .45, .8, HZ + 1.5, 78)
    ripple(a, R, 0, W, 90, '#f0c9a4', .4, .7, HZ + 1, HZ + 6)
    ripple(a, R, 1640, 1720, 34, '#fff0c9', .85, .9, HZ + 1.2, 68, 1674, 9)
    for x, y, s, f in ((1604, 50.4, .62, 1), (1480, 51.6, .84, 1), (1390, 50, .6, -1), (1250, 51.4, .8, 1), (1110, 50, .6, 1), (930, 51.4, .8, -1), (890, 50, .55, -1), (690, 51, .74, 1)):
        boat(a, x, y, s, f)
    for x, y, w in ((1580, 42, 20), (1430, 40, 26), (1190, 41, 28), (970, 42, 22), (700, 41, 26), (440, 42, 26), (180, 41, 24), (60, 43, 22)):
        kumo(a, x, y, w, s=.84)
    for x, y, s in ((1640, 27, .95), (1624, 32, .7), (1330, 26, .9), (1348, 31, .66), (600, 27, .85), (584, 32, .62)):
        crane(a, x, y, s)
    with a.zoom(.62, 1712, 52):
        a.add("<g transform='translate(1430 4)'>")
        castle_hill(a, 110, ((350, 49), (364, 54), (378, 62), (396, 80), (410, 110)))
        a.add('</g>')
    islet(a, 1648, 53, .7)
    islet(a, 1160, 52, .7)
    wave(a, 770, 21, .32, 110)
    wave(a, 1290, 32, .2, 110)
    petals(a, R, 90, 0, W, 18, 66, 1.4, far)
    return a.svg(W, 200, f'0 0 {W} 200')


if __name__ == '__main__':
    print(page())
