"""Navigator: an old sea chart, with the compass rising like a sun."""
import math
import random

from lib import ROUND, Art, box, n, poly, smooth, sparks, stars, strata, ticks

BRASS, PALE, INK, RED, SEA = '#d1b187', '#f4e6c6', '#17140f', '#c8603f', '#6aa09b'


def paint(a):
    a.rad('g', [(0, '#ffeec2', .7), (.3, '#e6bd7a', .34), (.65, '#b08c52', .12), (1, '#b08c52', 0)])
    a.rad('d', [(0, '#fff8e4'), (.55, '#f2dfb6'), (1, '#cda366')], " cx='.42' cy='.36' r='.72'")
    a.lin('h', [(0, '#ffe9bd', 0), (.65, '#ffe9bd', .5), (1, '#ffe9bd', 0)])
    a.lin('b', [(0, '#d8b87c'), (.5, '#8f6c3c'), (1, '#5d4526')], x2=1, y2=1)
    a.rad('l', [(0, '#ffe09a', .85), (.4, '#ffc46a', .3), (1, '#ffc46a', 0)])


def rhumbs(a, cx, cy, r0, far=1300, k=1):
    """Lines of the winds, in the colours of the old charts."""
    rays = ['', '', '']
    for i in range(64):
        t = 2 * math.pi * i / 64
        if math.sin(t) > -.05:
            continue
        rays[0 if i % 8 == 0 else 1 if i % 4 == 0 else 2] += f'M{n(cx + r0 * math.cos(t))} {n(cy + r0 * math.sin(t))}L{n(cx + far * math.cos(t))} {n(cy + far * math.sin(t))}'
    a.path(rays[2], stroke=BRASS, sw=n(.4 * k), op=.22)
    a.path(rays[1], stroke=SEA, sw=n(.55 * k), op=.42)
    a.path(rays[0], stroke='#d98a62', sw=n(.6 * k), op=.46)


def compass(a, cx, cy, k=1):
    c = lambda r, **q: a.circle(cx, cy, r * k, **q)
    c(86, fill='url(#g)')
    c(26.4, stroke='url(#b)', sw=n(3.2 * k))
    c(28.1, stroke='#f0d9a4', sw=n(.5 * k), op=.9)
    c(24.8, stroke='#f0d9a4', sw=n(.4 * k), op=.7)
    a.path(ticks(cx, cy, 26.2 * k, 27.6 * k, 72, skip=lambda i: i % 6 == 0), stroke='#2a2015', sw=n(.4 * k), op=.8)
    a.path(ticks(cx, cy, 25.3 * k, 27.6 * k, 12), stroke='#2a2015', sw=n(.8 * k))
    c(23.2, fill='url(#d)')
    c(17.4, stroke='#8a6a3a', sw=n(.5 * k), op=.8)
    c(19.6, stroke='#8a6a3a', sw=n(.35 * k), op=.7)
    a.path(ticks(cx, cy, 20.4 * k, 22.6 * k, 24), stroke='#8a6a3a', sw=n(.6 * k), op=.8)

    def winds(m, off, r, w, light, dark, step=90):
        A = B = ''
        for i in range(m):
            t, h = math.radians(off + step * i), math.radians(step / 2)
            tip = (cx + r * k * math.cos(t), cy + r * k * math.sin(t))
            left, right = ((cx + w * k * math.cos(u), cy + w * k * math.sin(u)) for u in (t - h, t + h))
            A += poly([(cx, cy), left, tip])
            B += poly([(cx, cy), right, tip])
        a.path(A, light)
        a.path(B, dark)
    winds(8, 22.5, 13.4, 3.1, '#d9b877', '#8a6a3a', 45)
    winds(4, 45, 17.6, 4.8, '#8fbdb0', '#2f5f5c')
    winds(4, 0, 22.4, 5.6, '#d8734c', '#4a2015')
    c(3, fill='#e9cd92')
    c(3, stroke='#4a3318', sw=n(.6 * k))
    c(1.1, fill='#4a3318')


def coast(a, x0, x1, y0, amp, seed, c, op=1, k=1):
    r, pts, x = random.Random(seed), [], x0
    while x < x1:
        pts.append((x, y0 - r.uniform(0, amp)))
        x += r.uniform(5, 12) * k
    a.path(smooth([(x0, y0 + 1)] + pts + [(x1, y0 + 1)], None, 1) + 'z', c, op=op)


def engraved(a, x0, x1, ylo, yhi, c, op, seed, grow=.09, dens=.5):
    """Waves the way a copper plate shows them."""
    r, d, y = random.Random(seed), '', ylo
    while y < yhi:
        k = 1 + (y - ylo) * grow
        w, x = 5 * k, x0 + r.uniform(-8, 0)
        while x < x1:
            m = r.randint(2, 5)
            if r.random() < dens:
                d += f'M{n(x)} {n(y)}' + ''.join(f'q{n(w / 2)} {n(-1.5 * k)} {n(w)} 0' for _ in range(m))
            x += w * m + r.uniform(4, 16) * k
        y += 2.5 * k
    a.path(d, stroke=c, sw=.7, op=op)


def figure(a, pts, links, k=1):
    """A constellation."""
    a.path(''.join(f'M{n(pts[i][0])} {n(pts[i][1])}L{n(pts[j][0])} {n(pts[j][1])}' for i, j in links), stroke=BRASS, sw=n(.45 * k), op=.6)
    a.path(''.join(f'M{n(x)} {n(y)}h.01' for x, y in pts), stroke='#fff3d2', sw=n(1.7 * k), extra=ROUND)


def dipper(a, x, y, k):
    pts = [(x + px * k, y + py * k) for px, py in ((0, 0), (9, -3), (17, -1.6), (26, 1.2), (29, 8), (43, 7.4), (44, -1.4))]
    figure(a, pts, ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 3)), k)


def on_hump(u, w, h):
    """The point at u (0 to 1) along a hump of the serpent, w wide and h high."""
    a, b, c, d = (1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u * u, u ** 3
    return (c + d - a - b) * w / 2, -h * 1.32 * (b + c)


def serpent(a, ox, oy, k=1, flip=1):
    q = lambda *v: ' '.join(f'{n(ox + px * k * flip)} {n(oy + py * k)}' for px, py in v)
    hi, mid, lo, belly = '#86bba9', '#4a837a', '#1d3f3d', '#d8c89a'
    fins = body = light = bel = ''
    for x, w, h in ((-22, 17, 12.4), (-39, 13.4, 8.6), (-53, 10, 5.6)):
        t = w * .27
        body += f'M{q((x - w / 2, 0))}C{q((x - w / 2, -h * 1.32), (x + w / 2, -h * 1.32), (x + w / 2, 0))}H{n(ox + (x + w / 2 - t) * k * flip)}C{q((x + w / 2 - t, -h * .86), (x - w / 2 + t, -h * .86), (x - w / 2 + t, 0))}z'
        light += f'M{q((x - w * .46, -h * .36))}C{q((x - w * .36, -h * 1.12), (x + w * .3, -h * 1.16), (x + w * .45, -h * .4))}'
        bel += f'M{q((x - w / 2 + t, 0))}C{q((x - w / 2 + t, -h * .86), (x + w / 2 - t, -h * .86), (x + w / 2 - t, 0))}'
        for j in range(5):
            u, s = .2 + .15 * j, 2.7 * (h / 12.4) ** .5
            (ax, ay), (bx, by) = on_hump(u, w, h), on_hump(u + .13, w, h)
            fins += f'M{q((x + ax, ay + .5), (x + (ax + bx) / 2 - 1.6, min(ay, by) - s), (x + bx, by + .5))}z'
    fins += f'M{q((-62, 0))}Q{q((-63.4, -4), (-67.6, -6.6))}Q{q((-63.6, -6), (-62.2, -4.6))}Q{q((-61.8, -6.8), (-58.6, -8.6))}Q{q((-60, -4.6), (-60, 0))}z'
    a.path(fins, RED)
    a.path(body, mid)
    a.path(light, stroke=hi, sw=n(1.5 * k), extra=ROUND)
    a.path(bel, stroke=lo, sw=n(1.4 * k), op=.9)
    a.path(f'M{q((-10.4, -3.4), (-13.6, -5), (-10, -7.4), (-12.4, -10), (-8.4, -11.4), (-9, -15), (-5.4, -14.6), (-5, -18.4), (-1.8, -16.6), (-4, -10), (-6, 0))}z', RED)
    a.path(f'M{q((-11, 0))}C{q((-11.6, -7), (-6, -9), (-5.8, -13))}C{q((-5.6, -17.4), (-1.6, -18.6), (2, -17.8))}L{q((9.6, -15.6))}Q{q((11.6, -14.6), (10.8, -13.4))}L{q((4, -13.2), (9.4, -11.4))}Q{q((9.6, -10.4), (8.2, -10.2))}L{q((1.6, -10.8))}C{q((-1, -9.4), (-3, -5), (-2.6, 0))}z', mid)
    a.path(f'M{q((-3.8, 0))}C{q((-4, -5), (-2, -9.4), (.6, -11))}L{q((-.8, -12.4))}C{q((-3.6, -9.6), (-6.4, -5), (-6.2, 0))}z', belly, op=.95)
    a.path(f'M{q((-9.6, -2))}C{q((-9.4, -7), (-4.6, -9.4), (-4.5, -13.4))}C{q((-4.4, -16.6), (-1, -17.4), (2, -16.8))}L{q((8.6, -15))}', stroke=hi, sw=n(1.1 * k), extra=ROUND)
    a.path(f'M{q((4.4, -13.1))}l{n(.7 * k * flip)} {n(1.1 * k)}l{n(.7 * k * flip)} {n(-1.1 * k)}M{q((7.4, -13.2))}l{n(.6 * k * flip)} {n(k)}l{n(.6 * k * flip)} {n(-k)}', '#fff6dc')
    a.path(f'M{q((5, -12.2))}Q{q((9, -12.4), (12.6, -11.8))}', stroke='#e2835a', sw=n(.7 * k))
    a.path(f'M{q((-1.6, -17.4))}Q{q((-3.6, -20.6), (-7.4, -21))}Q{q((-4.8, -18.6), (-4.4, -15.6))}z', '#e2835a')
    a.circle(ox + 1.6 * k * flip, oy - 15.4 * k, 1.05 * k, '#ffe9a8')
    a.circle(ox + 1.8 * k * flip, oy - 15.4 * k, .5 * k, INK)
    a.path(''.join(f'M{q((x, 1))}q{n(w * .25 * k)} {n(-1.3 * k)} {n(w * .5 * k)} 0t{n(w * .5 * k)} 0' for x, w in ((-13, 13), (-31, 9), (-19, 10), (-46, 8), (-37, 7), (-58, 6), (-65, 8))), stroke='#eaf6e6', sw=n(k), op=.85, extra=ROUND)


def galleon(a, ox, oy, k=1, flip=1):
    f = k * flip
    q = lambda *v: ' '.join(f'{n(ox + px * f)} {n(oy + py * k)}' for px, py in v)
    a.path(f'M{q((-13, -6))}L{q((-13.4, -37))}M{q((1, -6))}L{q((.8, -46.6))}M{q((14, -9))}L{q((14.4, -35))}M{q((-20, -9))}L{q((-32, -16.6))}', stroke='#2a1d10', sw=n(1.2 * k))
    a.path(f'M{q((-31, -16))}L{q((-13.4, -36), (-20, -9))}M{q((-13.4, -36))}L{q((.8, -45), (14.4, -34), (23, -17))}M{q((.8, -45))}L{q((-12, -8))}M{q((.8, -45))}L{q((11, -9))}M{q((14.4, -34))}L{q((21, -15))}M{q((-13.4, -35))}L{q((-3, -7))}', stroke='#4a3621', sw=n(.4 * k), op=.9)

    def sail(cx, t, b, wt, wb):
        bl = 2.6 * (b - t) / 12
        d = f'M{q((cx - wt, t))}Q{q((cx, t + .7), (cx + wt, t))}Q{q((cx + wt + .2 - bl * .5, (t + b) / 2), (cx + wb, b))}Q{q((cx - bl, b - 2.2), (cx - wb, b))}Q{q((cx - wb - bl * 1.5, (t + b) / 2), (cx - wt, t))}z'
        sh = f'M{q((cx + wt * .3, t + .5))}Q{q((cx + wt * .7, t + .3), (cx + wt, t))}Q{q((cx + wt + .2 - bl * .5, (t + b) / 2), (cx + wb, b))}Q{q((cx + wb * .6, b - 1.3), (cx + wb * .24, b - 1.6))}Q{q((cx + wb * .34 - bl * .6, (t + b) / 2), (cx + wt * .3, t + .5))}z'
        return d, sh, f'M{q((cx - wt - .8, t))}Q{q((cx, t + .6), (cx + wt + .8, t))}'

    def stripe(cx, t, b, wt, wb, u, v):
        """A strip of the sail from u to v, where -1 is the left edge and 1 the right one."""
        bl, foot = 2.6 * (b - t) / 12, lambda e: b - 2 * (1 - e * e)
        side = lambda e: (cx + (wt + wb) / 2 * e - bl * (1.1 - .3 * e), (t + b) / 2)
        return f'M{q((cx + wt * u, t + .4))}Q{q(side(u), (cx + wb * u - bl * (1 - abs(u)) * .5, foot(u)))}L{q((cx + wb * v - bl * (1 - abs(v)) * .5, foot(v)))}Q{q(side(v), (cx + wt * v, t + .4))}z'
    S = [sail(-13.6, -22.4, -10, 6.6, 7.6), sail(-13.6, -32, -23.4, 4.8, 6), sail(.6, -26, -10.4, 8, 9.2), sail(.6, -37.6, -27.2, 5.8, 7.4), sail(.6, -44.4, -38.6, 3.6, 5), sail(14.2, -31.6, -23.6, 4, 5)]
    a.path(''.join(s[0] for s in S), '#f5e8c9')
    a.path(''.join(s[1] for s in S), '#c6a675', op=.85)
    for (u, v), c in (((-.74, -.42), RED), ((-.1, .22), RED), ((.52, .8), '#93482c')):
        a.path(stripe(-13.6, -22.4, -10, 6.6, 7.6, u, v) + stripe(.6, -26, -10.4, 8, 9.2, u, v), c)
    a.path(f'M{q((14.2, -23))}L{q((8.4, -9.6))}Q{q((14, -10.4), (20.6, -14))}z', '#e2cb9d')
    a.path(f'M{q((14.2, -23))}Q{q((15, -14), (20.6, -14))}Q{q((17, -11.8), (13.4, -10.8))}z', '#b3925f', op=.8)
    a.path(f'M{q((-31, -16.4))}Q{q((-26, -20), (-15.4, -30))}Q{q((-20, -18), (-19.4, -10.6))}Q{q((-25, -13.6), (-31, -16.4))}z', '#e2cb9d', op=.96)
    a.path(''.join(s[2] for s in S), stroke='#3a2815', sw=n(.7 * k))
    a.path(''.join(f'M{q((x, y))}q{n(-3 * f)} {n(-1.6 * k)} {n(-5 * f)} {n(-.2 * k)}t{n(-4.4 * f)} {n(-.2 * k)}l{n(1.6 * f)} {n(1.2 * k)}l{n(-1.2 * f)} {n(1.2 * k)}q{n(2.6 * f)} {n(-1.4 * k)} {n(4.4 * f)} {n(-.1 * k)}t{n(4.6 * f)} {n(.4 * k)}z' for x, y in ((.8, -47.4), (-13.4, -38), (14.4, -36))), '#d8734c')
    a.path(f'M{q((-23, -10.6))}L{q((-18.6, -10.4), (-17.6, -7))}Q{q((-4, -4.4), (8, -6.4))}L{q((9, -10.6), (16.6, -12), (17.4, -16.4), (24.4, -18))}Q{q((24.6, -8), (20.6, .4))}Q{q((2, 2.4), (-14, .6))}Q{q((-19.4, -3), (-23, -10.6))}z', '#2b1c0f')
    a.path(f'M{q((-21.6, -8))}Q{q((-18, -5.4), (-16, -5))}Q{q((-3, -2.4), (9, -4.4))}L{q((23.4, -8.8))}M{q((-18.8, -4))}Q{q((-3, .2), (21.6, -3.8))}', stroke='#c69a55', sw=n(.8 * k))
    a.path(f'M{q((9, -10.6))}L{q((16.6, -12), (17.4, -16.4), (24.4, -18))}M{q((-23, -10.6))}L{q((-18.6, -10.4))}', stroke='#e6c184', sw=n(.8 * k))
    a.path(f'M{q((-23, -10.6))}L{q((-18.6, -10.4), (-17.6, -7))}Q{q((-16, -3), (-14, .6))}Q{q((-19.4, -3), (-23, -10.6))}z', '#7a552a', op=.8)
    a.path(''.join(f'M{q((x, y))}h{n(1.5 * k)}' for x, y in ((-13, -2.7), (-8.6, -2), (-4.2, -1.6), (.2, -1.5), (4.6, -1.7), (9, -2.2), (13.4, -2.9))), stroke='#0f0a05', sw=n(1.5 * k))
    a.path(f'M{q((12.6, -8.6))}h{n(1.6 * f)}M{q((16, -9.2))}h{n(1.6 * f)}M{q((19.6, -9.9))}h{n(1.8 * f)}M{q((19, -14))}h{n(1.5 * f)}M{q((21.8, -14.6))}h{n(1.5 * f)}', stroke='#ffd27a', sw=n(1.7 * k))
    a.path(f'M{q((23.4, -17.4))}Q{q((24, -20), (25.6, -21))}', stroke='#c69a55', sw=n(.8 * k))
    a.circle(ox + 25.6 * f, oy - 22 * k, 6 * k, 'url(#l)')
    a.circle(ox + 25.6 * f, oy - 22 * k, 1.3 * k, '#fff0c0')
    a.path(f'M{q((-23, 1.8))}Q{q((-18.6, -2), (-14, .5))}Q{q((-4, 2.3), (6, 1.5))}T{q((22, 0))}Q{q((12, 3), (-2, 2.8))}Q{q((-14, 2.9), (-23, 1.8))}z', '#eaf6e6', op=.85)
    a.path(f'M{q((-20, 5.4))}h{n(16 * f)}M{q((0, 6.4))}h{n(18 * f)}M{q((-12, 8.6))}h{n(12 * f)}', stroke='#eaf6e6', sw=n(.8 * k), op=.45)


def island(a, x0, x1, y, peaks, seed):
    r, m, l, sh = random.Random(seed), '', '', ''
    for x, h, w in peaks:
        top = (x, y - h)
        m += poly([(x - w, y), (x - w * .34, y - h * .62), top, (x + w * .4, y - h * .55), (x + w, y)])
        sh += poly([top, (x + w * .4, y - h * .55), (x + w, y), (x + w * .1, y), (x + w * .16, y - h * .4)])
        for j in range(4):
            u = (j + 1) / 5
            l += f'M{n(x + w * (.12 + .62 * u))} {n(y - h * (1 - u * .94))}l{n(-w * .1)} {n(h * .34)}'
    a.path(m, '#d8b87c')
    a.path(sh, '#7d5f36')
    a.path(l, stroke='#3f2d17', sw=.5, op=.85)
    w = x1 - x0
    pts = [(x0, y + 1.6)] + [(x0 + w * i / 9, y - 1.4 - 1.6 * math.sin(math.pi * i / 9) + r.uniform(-.5, .5)) for i in range(1, 9)] + [(x1, y + 1.8)]
    a.path(smooth(pts, None, 1) + f'Q{n((x0 + x1) / 2)} {n(y + 6)} {n(x0)} {n(y + 1.6)}z', '#e6cd97')
    a.path(smooth(pts[1:-1], None, 1) + f'Q{n((x0 + x1) / 2)} {n(y + 2.4)} {n(pts[1][0])} {n(pts[1][1])}z', '#7f8a4a')
    d = ''
    for _ in range(int(w / 3.4)):
        x, yy, s = r.uniform(x0 + w * .14, x1 - w * .22), y - r.uniform(1.2, 3.4), r.uniform(1.1, 1.9)
        d += f'M{n(x - s)} {n(yy)}L{n(x)} {n(yy - s * 2.6)}L{n(x + s)} {n(yy)}z'
    a.path(d, '#4d5a30')
    a.path(f'M{n(x0 + w * .06)} {n(y + 4.6)}q{n(w * .44)} 5 {n(w * .9)} .4M{n(x0 + w * .16)} {n(y + 7.4)}q{n(w * .36)} 3.6 {n(w * .7)} .2', stroke='#d9efe2', sw=.8, op=.7)


def palm(a, x, y, h, s=1):
    a.path(f'M{n(x)} {n(y)}Q{n(x + 1.4 * s)} {n(y - h * .6)} {n(x + 4 * s)} {n(y - h)}', stroke='#5b4022', sw=n(1.2 * s))
    cx, cy, d = x + 4 * s, y - h, ''
    for ang, l in ((200, 7), (168, 7.4), (232, 5.4), (-20, 7), (12, 7), (-52, 5.4), (-90, 4.6)):
        t = math.radians(ang)
        ex, ey = cx + math.cos(t) * l * s, cy + math.sin(t) * l * .7 * s + 1.7 * s
        mx, my = cx + math.cos(t) * l * .55 * s, cy + math.sin(t) * l * .8 * s - 1.6 * s
        d += f'M{n(cx)} {n(cy)}Q{n(mx)} {n(my - s)} {n(ex)} {n(ey)}Q{n(mx)} {n(my + 1.2 * s)} {n(cx)} {n(cy)}z'
    a.path(d, '#5f7038')
    a.path(d, stroke='#a6b25e', sw=.35, op=.9)


def whale(a, ox, oy, k=1):
    q = lambda *v: ' '.join(f'{n(ox + px * k)} {n(oy + py * k)}' for px, py in v)
    a.path(f'M{q((-20, 1))}C{q((-21, -8), (-10, -11.6), (0, -9.6))}C{q((9, -8), (13, -3), (18.4, -5.4))}Q{q((17.4, -10), (13.4, -12.6))}Q{q((19.4, -12), (21.6, -8.6))}Q{q((24.6, -12), (29, -11))}Q{q((24.6, -8.6), (23.4, -3.6))}Q{q((17, 3), (6, 1.4))}z', '#35625e')
    a.path(f'M{q((-20, 1))}Q{q((-20.4, -3), (-18, -5))}Q{q((-8, -1), (4, 1.2))}z', '#d8c89a')
    a.path(f'M{q((-17.6, -6))}C{q((-12, -10.4), (-4, -10), (2, -8.4))}', stroke='#86bba9', sw=n(1.2 * k), extra=ROUND)
    a.circle(ox - 13 * k, oy - 4.4 * k, .8 * k, '#ffe9a8')
    a.path(f'M{q((-8, -10.6))}Q{q((-8, -18), (-13, -19))}M{q((-8, -10.6))}Q{q((-7.6, -20), (-7.6, -21))}M{q((-8, -10.6))}Q{q((-8, -18), (-2.6, -19))}', stroke='#eaf6e6', sw=n(k), op=.9, extra=ROUND)
    a.path(f'M{q((-25, 1.6))}q{n(6 * k)} {n(-2.4 * k)} {n(12 * k)} 0t{n(12 * k)} 0t{n(12 * k)} 0t{n(12 * k)} 0', stroke='#eaf6e6', sw=n(k), op=.8)


def border(a, x0, x1, y, step=12, flip=1):
    """The scale bar along the edge of a chart."""
    a.path(f'M{x0} {n(y)}H{x1}', stroke='#5a4427', sw=2.4)
    a.path(''.join(f'M{n(x)} {n(y)}h{step}' for x in range(int(x0), int(x1), step * 2)), stroke='#c4a36c', sw=1.3)
    a.path(f'M{x0} {n(y + 1.9 * flip)}H{x1}', stroke='#a5834e', sw=.5, op=.8)


def page():
    R, a = random.Random(1569), Art()
    x0, x1, y0, y1, CX, HZ = -60, 364, -120, 110, 256, 55
    CY, K = HZ - 34, 1.5
    paint(a)
    a.lin('s', [(0, '#0f0e0d'), (.3, '#171614'), (.52, '#26231f'), (.68, '#40382d'), (.81, '#74603f'), (.91, '#b2935f'), (1, '#e6cc99')], 0, y0, 0, HZ + 3, True)
    a.path(box(x0, y0, x1, y1), 'url(#s)')
    rhumbs(a, CX, CY, 30 * K, 700, 1)
    for r, op in ((66, .3), (90, .24), (124, .18)):
        a.circle(CX, CY, r, stroke=BRASS, sw=.45, op=op)
    a.path(ticks(CX, CY, 86.6, 90, 120, skip=lambda i: i % 10 == 0) + ticks(CX, CY, 84, 90, 12), stroke=BRASS, sw=.45, op=.34)
    far = lambda x, y: math.hypot(x - CX, y - CY) < 52
    stars(a, R, ((PALE, 90, .7, .55), (PALE, 36, 1.1, .8), (BRASS, 40, .9, .7), ('#8fbdb0', 26, .9, .7)), x0, x1, y0, 10, 1.35, far)
    strata(a, R, 30, x0, x1, -46, 14, '#8a7a5c', .15, 50, 170, 1.6)
    strata(a, R, 34, x0, x1, 10, 48, '#ffe3b0', .22, 40, 150, 1.8)
    dipper(a, -28, -62, 1.5)
    pts = [(128, -84), (141, -90), (150, -78), (163, -72), (172, -83), (158, -60), (149, -52)]      # the lion
    figure(a, pts, ((0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (5, 6)), 1.3)
    pts = [(62, -36), (70, -45), (81, -39), (92, -47), (101, -40)]                                  # the queen
    figure(a, pts, ((0, 1), (1, 2), (2, 3), (3, 4)), 1.3)
    sparks(a, ((74, -86, 4.2), (-36, -28, 2.8), (196, -66, 3), (330, -78, 3.6), (18, -14, 2.2)), '#fff3d2')
    compass(a, CX, CY, K)
    for s, e in ((-60, 40), (60, 176), (300, 364)):
        coast(a, s, e, HZ + .2, 6 if s < 0 else 4.5, s + 70, '#8f7a55', .75, 1.2)
    a.path(box(x0, HZ - 16, x1, HZ + 3), 'url(#h)', op=.7)
    a.lin('w', [(0, '#a9cdbf'), (.05, '#6aa09b'), (.22, '#447571'), (.5, '#294a48'), (.8, '#1e2f2e'), (1, '#1a1f1e')], 0, HZ, 0, 106, True)
    a.path(box(x0, HZ, x1, y1), 'url(#w)')
    a.path(f'M{x0} {HZ}H{x1}', stroke='#fff0c8', sw=.6, op=.8)
    engraved(a, x0, x1, HZ + 3, 104, '#bfe0d2', .36, 3, .055, .55)
    d = ''
    for _ in range(80):
        y = HZ + 1.4 + 40 * R.random() ** 1.5
        w = R.uniform(4, 13) * (1 + (y - HZ) * .02)
        d += f'M{n(R.gauss(CX, 9 + (y - HZ) * .75) - w / 2)} {n(y)}h{n(w)}'
    a.path(d, stroke='#ffe7b0', sw=.95, op=.8, extra=ROUND)
    with a.zoom(1.12, -34, 60):
        island(a, -36, 68, 60, ((-14, 15, 16), (8, 21, 17), (27, 14, 13)), 7)
        palm(a, 48, 59.4, 13)
        palm(a, 55, 60, 10, .85)
        a.path('M58.4 60l6.4 5M65.2 59.8l-7.2 5.4', stroke='#d1431f', sw=2.2, extra=ROUND)
    a.path('M280 72C258 80 236 70 208 74S150 97 116 93S86 72 74 67.6', stroke='#ef8a60', sw=1.7, extra=" stroke-dasharray='5 3.4' stroke-linecap='round'")
    serpent(a, 178, 82, 1.38)
    galleon(a, 310, 69, 1.32)
    whale(a, 6, 93, 1.12)
    a.lin('fy', [(0, '#1d1c1a', 0), (1, '#1d1c1a', .8)])
    a.path(box(x0, 88, x1, y1), 'url(#fy)')
    border(a, x0, x1, 105.4, 12, -1)
    return a.svg(1920, 1080, '-49 -118 400 225')


def strip():
    R, a = random.Random(1492), Art()
    W, HZ, CX, CY = 1920, 48, 1694, 43
    paint(a)
    a.lin('s', [(0, '#151412'), (.35, '#23211d'), (.6, '#40382d'), (.82, '#77623f'), (.94, '#b2935f'), (1, '#dcc08c')], 0, 12, 0, HZ + 1, True)
    a.path(box(0, 0, W, 200), 'url(#s)')
    rhumbs(a, CX, CY, 25, 2600, 1.3)
    far = lambda x, y: math.hypot(x - CX, y - CY) < 30
    stars(a, R, ((PALE, 110, .9, .65), (BRASS, 50, .9, .7), ('#8fbdb0', 30, .9, .7)), 0, W, 12, 32, 1, far)
    strata(a, R, 40, 0, W, 16, 28, '#8a7a5c', .2, 60, 190, 1.4)
    strata(a, R, 60, 0, W, 29, 46, '#ffe3b0', .24, 50, 170, 1.5)
    dipper(a, 1300, 26, .85)
    dipper(a, 560, 26, .85)
    sparks(a, ((90, 24, 2.6), (420, 27, 2.2), (700, 23, 2.6), (1010, 24, 2.6), (1240, 22, 2.2), (1420, 25, 2.8), (1590, 22, 2.4), (1880, 23, 2.6)), '#fff3d2')
    compass(a, CX, CY, .86)
    for s, e, sd in ((-20, 150, 3), (260, 420, 9), (960, 1080, 5), (1180, 1290, 7), (1820, 1940, 12)):
        coast(a, s, e, HZ + .3, 5, sd, '#8f7a55', .8)
    a.path(box(0, HZ - 11, W, HZ + 2), 'url(#h)', op=.7)
    a.lin('w', [(0, '#a9cdbf'), (.08, '#6aa09b'), (.35, '#3a6663'), (.75, '#233a39'), (1, '#1d1c1a')], 0, HZ, 0, 82, True)
    a.path(box(0, HZ, W, 200), 'url(#w)')
    a.path(f'M0 {HZ}H{W}', stroke='#fff0c8', sw=.6, op=.8)
    engraved(a, 0, W, HZ + 3, 78, '#bfe0d2', .4, 3, .05)
    d = ''
    for _ in range(46):
        y = HZ + 1 + 26 * R.random() ** 1.4
        w = R.uniform(3, 9)
        d += f'M{n(R.gauss(CX, 7 + (y - HZ) * .8) - w / 2)} {n(y)}h{n(w)}'
    a.path(d, stroke='#ffe7b0', sw=.9, op=.8, extra=ROUND)
    with a.zoom(.8, 1480, 52):
        island(a, 1434, 1540, 52, ((1456, 15, 16), (1478, 21, 17), (1498, 14, 13)), 7)
        palm(a, 1520, 51.4, 13)
        palm(a, 1527, 52, 10, .85)
    a.path('M1534 55C1560 58 1580 60 1610 58S1680 60 1742 57', stroke='#ef8a60', sw=1.4, extra=" stroke-dasharray='4 2.8' stroke-linecap='round'")
    a.path('M1524 52.4l5 4M1529.4 52.2l-5.8 4.4', stroke='#d1431f', sw=1.7, extra=ROUND)
    serpent(a, 1640, 52.6, .98)
    galleon(a, 1762, 53.4, .7)
    with a.zoom(.8, 700, 52):
        island(a, 640, 734, 52, ((662, 12, 13), (684, 20, 18), (708, 11, 12)), 11)
        palm(a, 716, 51.4, 11, .85)
    galleon(a, 822, 53.6, .7, -1)
    whale(a, 896, 53.4, .84)
    serpent(a, 1160, 52.6, .8, -1)
    galleon(a, 1370, 52, .5)
    galleon(a, 200, 52, .5, -1)
    whale(a, 480, 53, .7)
    return a.svg(W, 200, f'0 0 {W} 200')


if __name__ == '__main__':
    print(page())
