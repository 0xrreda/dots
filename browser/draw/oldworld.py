"""Old World: a full moon over the castle, the bridge and the harbour town."""
import math
import random

from lib import ROUND, Art, box, lens, n, poly, smooth, sparks, stars, strata, ticks

WALL, WARM = '#1c1a25', '#ffd9ae'


def paint(a):
    a.rad('g', [(0, '#eac5ae', .62), (.35, '#e6a99d', .3), (.7, '#aca1cf', .1), (1, '#aca1cf', 0)])
    a.rad('m', [(0, '#fff3e6'), (.55, '#f3dcc8'), (1, '#e2b0a0')], " cx='.36' cy='.34' r='.75'")
    a.rad('l', [(0, '#ffd9ae', .75), (.4, '#ffbf8f', .28), (1, '#ffbf8f', 0)])
    a.lin('h', [(0, '#a58aa3', 0), (.6, '#a58aa3', .42), (1, '#a58aa3', 0)])


def moon(a, x, y, r):
    k = r / 21
    a.circle(x, y, r * 3.7, 'url(#g)')
    a.circle(x, y, r * 1.286, stroke='#aca1cf', sw=n(.9 * k), op=.9)
    a.path(ticks(x, y, r * 1.39, r * 1.53, 36), stroke='#aca1cf', sw=n(.8 * k), op=.5)
    a.circle(x, y, r, 'url(#m)')
    for dx, dy, q, f in ((-7, -6, 5.2, .8), (3, -9, 3.6, .7), (-1, 3, 4.6, .6), (-11, 5, 3, .9), (8, -1, 2.6, 1), (6, 8, 3.6, .6), (-3, 13, 2.4, .6), (-14, -3, 1.6, 1)):
        a.add(f"<ellipse cx='{n(x + dx * k)}' cy='{n(y + dy * k)}' rx='{n(q * k)}' ry='{n(q * f * k)}' fill='#d79f95' opacity='.42'/>")
    for deg, q, c in ((204, 2.1, '#ea83a5'), (290, 1.6, '#e6b99d')):
        t = math.radians(deg)
        a.circle(x + r * 1.286 * math.cos(t), y + r * 1.286 * math.sin(t), q * k, c)
    a.path(lens(x - 46 * k, y + 9 * k, 62 * k, 2.2 * k) + lens(x - 20 * k, y + 14 * k, 70 * k, 2 * k) + lens(x - 36 * k, y - 8 * k, 26 * k, .9 * k), '#8a6a7c', op=.6)


def birds(a, pts):
    d = ''
    for x, y, s in pts:
        d += f'M{n(x - s)} {n(y - s * .45)}q{n(s * .7)} {n(-s * .25)} {n(s)} {n(s * .45)}q{n(s * .3)} {n(-s * .7)} {n(s)} {n(-s * .45)}'
    a.path(d, stroke='#d9cfdc', sw=.8, op=.8, extra=ROUND)


def mountains(a, R, x0, x1, base, lo, hi, step, mx, c, lit, op=.7):
    xs, x = [], x0
    while x < x1 + step * 2:
        xs.append((x, base - R.uniform(lo, lo + (hi - lo) * .25)))
        x += R.uniform(.65, 1.3) * step
        xs.append((x, base - R.uniform(lo + (hi - lo) * .45, hi)))
        x += R.uniform(.65, 1.3) * step
    a.path(poly(xs + [(xs[-1][0], base + 8), (x0, base + 8)]), c)
    d, s = '', step / 13
    for i in range(1, len(xs) - 1, 2):
        (ax, ay), (bx, by), (cx, cy) = xs[i - 1:i + 2]
        if bx < mx:
            d += poly([(bx, by), (cx, cy), (bx + 1.5 * s, by + 7 * s), (bx - 1.5 * s, by + 4 * s)])
        else:
            d += poly([(bx, by), (ax, ay), (bx - 1.5 * s, by + 7 * s), (bx + 1.5 * s, by + 4 * s)])
    a.path(d, lit, op=op)


def wood(a, x0, x1, col, y0, amp, seed, lo, hi, base, k=1, drop=0):
    r = random.Random(seed)
    p = [r.uniform(0, 6) for _ in range(3)]
    f = lambda x: y0 + amp * (math.sin(x / 61 + p[0]) + .6 * math.sin(x / 27 + p[1]) + .3 * math.sin(x / 143 + p[2])) + drop * math.exp((x0 - x) / 16)
    x, d = x0, f'M{n(x0)} {n(base)}V{n(f(x0))}'
    while x < x1:
        w, h = r.uniform(2.2, 4) * k, r.uniform(lo, hi)
        d += f'L{n(x + w / 2)} {n(f(x + w / 2) - h)}L{n(x + w)} {n(f(x + w))}'
        x += w
    a.path(d + f'V{n(base)}z', col)


def lamp(a, x, y, h=5, k=1):
    a.path(f'M{n(x)} {n(y)}v{n(-h * k)}', stroke='#1b1923', sw=n(k))
    a.circle(x, y - (h + 1) * k, 6.5 * k, 'url(#l)')
    a.circle(x, y - (h + 1) * k, 1.2 * k, '#ffe9cd')


def bridge(a, x0, x1, k, deck, foot, lamps=(.24, .52, .8)):
    pier = 4.6
    aw = ((x1 - x0) - pier * (k + 1)) / k
    f = lambda x: deck - 2.6 * (1 - ((x - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2)
    d, x = f'M{n(x0)} {n(f(x0))}Q{n((x0 + x1) / 2)} {n(deck - 5.2)} {n(x1)} {n(f(x1))}V{n(foot)}H{n(x1 - pier)}', x1 - pier
    r, y = '', deck + aw * .5 + .6
    for _ in range(k):
        d += f'V{n(y)}A{n(aw / 2)} {n(aw / 2)} 0 0 0 {n(x - aw)} {n(y)}V{n(foot)}H{n(x - aw - pier)}'
        r += f'M{n(x - aw)} {n(foot)}V{n(y)}A{n(aw / 2)} {n(aw / 2)} 0 0 1 {n(x - aw / 2)} {n(y - aw / 2)}'
        x -= aw + pier
    a.path(d + 'z', '#26222f')
    a.path(f'M{n(x0)} {n(f(x0) + .2)}Q{n((x0 + x1) / 2)} {n(deck - 5)} {n(x1)} {n(f(x1) + .2)}', stroke='#c3a3ad', sw=1, op=.85)
    a.path(r, stroke='#8a7590', sw=.8, op=.8)
    for q in lamps:
        lamp(a, x0 + (x1 - x0) * q, f(x0 + (x1 - x0) * q))


def crag(a, foot=88):
    P = lambda *p: poly(p)
    a.path(P((230, 78), (240, 66), (246, 60), (250, 54), (256, 50.5), (262, 47.5), (267, 45), (300, 44), (331, 45), (336, 50), (341, 54), (346, 57), (352, 58), (380, 62), (380, foot), (222, foot)), '#201e2a')
    a.path(P((246, 60), (250, 54), (256, 50.5), (262, 47.5), (267, 45), (264, 52), (258, 58), (252, 66), (240, 74)), '#51465f', op=.9)
    a.path(P((272, 46), (281, 46), (277, 55), (271, 63), (264, 70)) + P((300, 46), (309, 46), (306, 54), (312, 62), (302, 68), (297, 55)) + P((331, 45), (336, 50), (341, 54), (333, 58), (329, 52)), '#383247', op=.9)


def castle(a):
    P = lambda *p: poly(p)
    lit, dark, rl, rd = '#564c65', '#1f1d28', '#84677d', '#2c2736'
    G = []

    def tower(x, w, top, base=47, apex=None, o=1.4):
        m = x + w * .42
        L, D, A, B = f'M{n(x)} {n(top)}H{n(m)}V{base}H{n(x)}z', f'M{n(m)} {n(top)}H{n(x + w)}V{base}H{n(m)}z', '', ''
        if apex is not None:
            c = x + w / 2
            A, B = f'M{n(x - o)} {n(top)}L{n(c)} {n(apex)}L{n(m)} {n(top)}z', f'M{n(c)} {n(apex)}L{n(x + w + o)} {n(top)}H{n(m)}z'
        else:
            q = w / 5
            D += ''.join(f'M{n(x + q * i)} {n(top - 1.8)}h{n(q)}v2h{n(-q)}z' for i in (2, 4))
            L += f'M{n(x)} {n(top - 1.8)}h{n(q)}v2h{n(-q)}z'
        G.append((L, D, A, B))

    def flush():
        for i, c in ((1, dark), (0, lit), (3, rd), (2, rl)):
            a.path(''.join(g[i] for g in G), c)
        G.clear()
    tower(292, 7, 16.5, 25, 6.5, 1.2)
    tower(280, 5, 28, 47, 18, 1.2)
    flush()
    tower(287, 17, 24)
    tower(314, 9, 26, 47, 13, 1.6)
    tower(325.5, 6, 33.5, 47, 24.5, 1.3)
    flush()
    a.path(P((302, 47), (302, 36), (316, 36), (316, 47)), dark)
    a.path(P((302, 36), (305, 30.5), (316, 30.5), (316, 36)), rl)
    a.path(''.join(f'M{277 + 4 * i} 39.2h2v2h-2z' for i in range(14)) + 'M276 41H332V48H276z', '#2f2a3a')
    a.path('M276 41.2H332', stroke='#8a7590', sw=.7, op=.75)
    tower(267.5, 9, 30.5, 47, 18.5, 1.5)
    flush()
    a.path(P((275, 52), (277, 47.2), (282, 46.2), (288, 47.4), (295, 45.8), (303, 47), (311, 45.6), (319, 47.2), (326, 46), (331, 46.6), (335.5, 50), (338, 54), (300, 56)), '#201e2a')
    for x, y in ((295.5, 6.5), (318.5, 13)):
        a.path(f'M{x} {n(y + .6)}v-4.6', stroke='#c9c7cd', sw=.6)
        a.path(f'M{x} {n(y - 4)}q1.9 -.8 3 .2q1.2 .7 2.4 0l-1.1 1.1l.7 1.1q-1.5 .5 -2.5 -.2q-1.2 -.5 -2.5 .1z', '#ea83a5')
    w = ((271.6, 34.5), (282, 32), (291, 29), (296, 29), (300.6, 29), (291, 34.6), (296, 34.6), (296, 19.6), (318, 31), (318, 36), (306, 37.4), (311, 37.4), (328.6, 36.5))
    a.path(''.join(f'M{x} {y}v2' for x, y in w), stroke=WARM, sw=1.3)
    a.path(P((270.2, 47), (270.2, 43.6), (271.8, 42), (273.4, 43.6), (273.4, 47)), '#ffcf9e', op=.95)


class Town:
    def __init__(self, a, R, foot, last):
        self.a, self.R, self.foot, self.last, self.lights = a, R, foot, last, []
        self.clear()

    def clear(self):
        self.S = {'wall': '', 'rl': '', 'rd': '', 'w0': '', 'w1': '', 'w2': ''}

    def windows(self, x, w, y0, p=.42):
        y = y0
        while y < self.last:
            xx = x + 2
            while xx < x + w - 1.4:
                if self.R.random() < p:
                    self.S['w' + str(self.R.choice([0, 0, 1, 2]))] += f'M{n(xx)} {n(y)}v1.9'
                    if y > self.last - 12:
                        self.lights.append(xx)
                xx += 3
            y += 4.6

    def house(self, x, w, eave, rise, gable):
        S, R = self.S, self.R
        S['wall'] += box(x, eave, x + w, self.foot)
        if gable:
            c = x + w / 2
            S['wall'] += f'M{n(x - .8)} {n(eave)}L{n(c)} {n(eave - rise)}L{n(x + w + .8)} {n(eave)}z'
            S['rl'] += f'M{n(c)} {n(eave - rise)}L{n(x + w + .8)} {n(eave)}h-2.2L{n(c)} {n(eave - rise + 2.4)}z'
        else:
            e = rise * .45
            S['rd'] += f'M{n(x - .8)} {n(eave)}l{n(e)} {n(-rise)}h{n(w + 1.6 - 2 * e)}l{n(e)} {n(rise)}z'
            if R.random() < .75:
                S['wall'] += f'M{n(x + w * R.uniform(.25, .7))} {n(eave - rise - 2.4)}h2v4h-2z'
        self.windows(x, w, eave + 2.4)

    def row(self, x0, x1, elo, ehi, k=1):
        x, R = x0, self.R
        while x < x1 - 3:
            w, g = min(R.uniform(8, 14) * k, x1 - x), R.random() < .55
            self.house(x, w, R.uniform(elo, ehi), (R.uniform(6, 9.5) if g else R.uniform(4.5, 6.5)) * k, g)
            x += w + R.uniform(-.5, .8)

    def flush(self):
        a, S = self.a, self.S
        a.path(S['rd'], '#453c54')
        a.path(S['wall'], WALL)
        a.path(S['rl'], '#7b6680', op=.9)
        for k, c in (('w0', WARM), ('w1', '#f5a191'), ('w2', '#eac5ae')):
            a.path(S[k], stroke=c, sw=1.3, op=.9)
        self.clear()

    def town_hall(self, cx, y=42):
        """Two wings with a clock tower between them."""
        a, S, d = self.a, self.S, y - 42
        P = lambda *p: poly([(cx + px, py + d) for px, py in p])
        teeth = lambda x0, k: ''.join(box(cx + x0 + 2.8 * i, 27.6 + d, cx + x0 + 2.8 * i + 1.6, 29.6 + d) for i in range(k))
        S['rd'] += P((-12.6, 50), (-9.8, 43.6), (9.8, 43.6), (12.6, 50))
        S['wall'] += box(cx - 11.6, 50 + d, cx + 11.6, self.foot) + box(cx - 4, 32 + d, cx + 4, self.foot)
        S['wall'] += P((-4, 34), (-5, 32), (-5, 29.2), (5, 29.2), (5, 32), (4, 34)) + teeth(-5, 4)
        S['wall'] += P((-2.2, 29.4), (-2.2, 25), (-3, 25), (0, 21), (3, 25), (2.2, 25), (2.2, 29.4))
        yy, i = 52.6 + d, 0
        while yy < self.last:
            for j, x in enumerate((-9.6, -6.8, 6.8, 9.6)):
                if (i + 2 * j) % 5:
                    S['w' + '0120'[(i + j) % 4]] += f'M{n(cx + x)} {n(yy)}v1.9'
            yy, i = yy + 4.6, i + 1
        S['w0'] += f'M{n(cx)} {n(44.4 + d)}v2.2M{n(cx)} {n(49.6 + d)}v2.2'
        self.flush()
        a.path(P((2, 34), (2, 29.2), (5, 29.2), (5, 32), (4, 34)) + teeth(3.4, 1) + box(cx + 2, 34 + d, cx + 4, self.foot) + P((1, 29.2), (1, 25), (2.2, 25), (2.2, 29.2)), '#5d5068')
        a.path(P((0, 21), (3, 25), (.8, 25)), '#84677d')
        a.path(f'M{n(cx)} {n(21.6 + d)}v-4.6', stroke='#c9c7cd', sw=.6)
        a.path(f'M{n(cx)} {n(17 + d)}q1.9 -.8 3 .2q1.2 .7 2.4 0l-1.1 1.1l.7 1.1q-1.5 .5 -2.5 -.2q-1.2 -.5 -2.5 .1z', '#ea83a5')
        a.circle(cx, 38.6 + d, 8, 'url(#l)')
        a.circle(cx, 38.6 + d, 3, '#ffe9cd', stroke='#2c2736', sw=.7)
        a.path(f'M{n(cx - 1.3)} {n(37.5 + d)}L{n(cx)} {n(38.6 + d)}L{n(cx + 1.5)} {n(36.9 + d)}', stroke=WALL, sw=.6, extra=ROUND)

    def mill(self, cx, cy, r, ang):
        a, f = self.a, self.foot
        a.path(f'M{n(cx - 3)} {n(cy)}L{n(cx - 5.4)} {n(f)}h10.8L{n(cx + 3)} {n(cy)}z', WALL)
        a.path(f'M{n(cx + .6)} {n(cy)}L{n(cx + 2)} {n(f)}h3.4L{n(cx + 3)} {n(cy)}z', '#5d5068')
        a.path(f'M{n(cx - 3.6)} {n(cy + .6)}q3.6 -6.4 7.2 0z', '#7b6680')
        d = g = ''
        for i in range(4):
            t = math.radians(ang + 90 * i)
            ux, uy = math.cos(t), math.sin(t)
            px, py = -uy, ux
            d += f'M{n(cx)} {n(cy)}L{n(cx + ux * r)} {n(cy + uy * r)}'
            g += poly([(cx + ux * r * .26, cy + uy * r * .26), (cx + ux * r, cy + uy * r), (cx + ux * r + px * 2.6, cy + uy * r + py * 2.6), (cx + ux * r * .26 + px * 2.6, cy + uy * r * .26 + py * 2.6)])
        a.path(g, '#d3b9c0', op=.85)
        a.path(d, stroke='#2a2634', sw=.9)
        a.circle(cx, cy, 1.1, WARM)


def lighthouse(a, x, y, s=1):
    P = lambda *p: poly([(x + px * s, y + py * s) for px, py in p])
    a.lin('b', [(0, '#ffe2bd', .55), (1, '#ffe2bd', 0)], x2=1, y2=0)
    a.path(P((-40, 34), (-26, 8), (-14, 1), (6, -1), (16, 3), (26, 10), (36, 34)), '#201e2a')
    a.path(P((-5.6, 0), (-4, -23), (3, -23), (4.6, 0)), '#8b7590')
    a.path(P((0, 0), (0, -23), (3, -23), (4.6, 0)), '#c3a3ad')
    a.path(P((-5, -8), (4.2, -8), (4.4, -4.4), (-5.2, -4.4)) + P((-4.3, -16), (3.5, -16), (3.7, -12.6), (-4.5, -12.6)), '#7d4f6b', op=.9)
    a.path(P((-.5, -25.5), (50, -34), (50, -18)), 'url(#b)')
    a.circle(x - .5 * s, y - 25.5 * s, 8 * s, 'url(#l)')
    a.path(P((-3.5, -27.6), (2.5, -27.6), (2.5, -23), (-3.5, -23)), '#ffe9cd')
    a.path(P((-4.6, -27.4), (-.5, -31.8), (3.6, -27.4)), '#2a2634')


def ship(a, x, y, s, hull=WALL, rim=None):
    a.path(f'M{n(x - 20 * s)} {n(y - 7 * s)}L{n(x - 16 * s)} {n(y - 5 * s)}Q{n(x)} {n(y - 2.6 * s)} {n(x + 13 * s)} {n(y - 6 * s)}L{n(x + 18 * s)} {n(y - 9 * s)}L{n(x + 15 * s)} {n(y)}H{n(x - 14 * s)}z', hull)
    if rim:
        a.path(f'M{n(x - 20 * s)} {n(y - 7 * s)}L{n(x - 16 * s)} {n(y - 5 * s)}Q{n(x)} {n(y - 2.6 * s)} {n(x + 13 * s)} {n(y - 6 * s)}L{n(x + 18 * s)} {n(y - 9 * s)}', stroke=rim, sw=n(.7 * s))
    a.path(''.join(f'M{n(x + m * s)} {n(y - 4 * s)}V{n(y - h * s)}' for m, h in ((-10, 26), (1, 31), (11, 24))) + f'M{n(x - 17 * s)} {n(y - 6 * s)}L{n(x - 27 * s)} {n(y - 12 * s)}', stroke=WALL, sw=n(s))
    d = ''
    for m, tiers in ((-10, ((-22, -17, 5), (-16, -8, 7))), (1, ((-28, -22, 5), (-21, -14, 7), (-13, -6, 8.4))), (11, ((-21, -15, 5), (-14, -8, 6.4)))):
        for t, b, w in tiers:
            X, Y = (lambda v: n(x + v * s)), (lambda v: n(y + v * s))
            d += (f'M{X(m - w * .8)} {Y(t)}H{X(m + w * .8)}Q{X(m + w * 1.35)} {Y((t + b) / 2)} {X(m + w)} {Y(b)}Q{X(m)} {Y(b - 1.6)} {X(m - w)} {Y(b)}Q{X(m - w * .45)} {Y((t + b) / 2)} {X(m - w * .8)} {Y(t)}z')
    a.path(d, '#cbaeb4', op=.92)
    a.path(poly([(x + px * s, y + py * s) for px, py in ((-26, -11.4), (-11, -23), (-13, -8))]), '#a58aa3', op=.9)
    a.path(''.join(f'M{n(x + m * s)} {n(y - h * s)}l{n(4.6 * s)} {n(1.2 * s)}l{n(-4.6 * s)} {n(1.4 * s)}z' for m, h in ((-10, 26), (1, 31), (11, 24))), '#ea83a5')
    a.path(f'M{n(x + 12 * s)} {n(y - 5 * s)}h{n(1.4 * s)}M{n(x + 14.6 * s)} {n(y - 5.6 * s)}h{n(1.4 * s)}', stroke=WARM, sw=n(1.4 * s))
    a.path(''.join(f'M{n(x - 13 * s + i * 4 * s)} {n(y + (1.5 + i % 3 * 1.6) * s)}h{n((6 + i % 2 * 4) * s)}' for i in range(6)), stroke=WALL, sw=n(s), op=.55)


def rowboat(a, x, y, s=1):
    q = lambda *v: ' '.join(f'{n(x + px * s)} {n(y + py * s)}' for px, py in v)
    a.path(f'M{q((-13, -3.4))}Q{q((0, 1.6), (13, -3.6))}Q{q((9, 3.2), (2, 3.2))}H{n(x - 4 * s)}Q{q((-10, 3), (-13, -3.4))}z', '#15141c')
    a.path(f'M{q((-13, -3.4))}Q{q((0, 1.6), (13, -3.6))}', stroke='#8a7590', sw=n(.6 * s))
    a.path(f'M{q((-4.6, -.8))}Q{q((-5.6, -8), (-2.4, -9.6))}Q{q((.6, -8.4), (.6, -.6))}z', '#15141c')     # the one who rows
    a.circle(x - 2.3 * s, y - 11 * s, 1.9 * s, '#15141c')
    a.path(f'M{q((-1.6, -6.4))}L{q((4.6, -4.4))}M{q((6.6, -6.4))}L{q((1.6, 3.6))}', stroke='#15141c', sw=n(.9 * s), extra=ROUND)
    a.path(f'M{q((10.6, -3.2))}v{n(-7 * s)}', stroke='#15141c', sw=n(.7 * s))
    a.circle(x + 10.6 * s, y - 11 * s, 9 * s, 'url(#l)')
    a.circle(x + 10.6 * s, y - 11 * s, 1.5 * s, '#ffe9cd')


def glints(R, cx, spread, y0, y1, k, lo, hi, grow=.02):
    d = ''
    for _ in range(k):
        y = y0 + (y1 - y0) * R.random() ** 1.2
        w = R.uniform(lo, hi) * (1 + (y - y0) * grow)
        d += f'M{n(R.gauss(cx, spread * (1 + (y - y0) * .02)) - w / 2)} {n(y)}h{n(w)}'
    return d


def page():
    R, a = random.Random(1642), Art()
    x0, x1, y0, y1, MX, MY = -60, 364, -120, 110, 256, 10
    paint(a)
    a.lin('s', [(0, '#100f17'), (.3, '#17161f'), (.52, '#26222f'), (.68, '#41364e'), (.81, '#6b4f66'), (.91, '#a8787f'), (1, '#d9a893')], 0, y0, 0, 60, True)
    a.path(box(x0, y0, x1, y1), 'url(#s)')
    far = lambda x, y: math.hypot(x - MX, y - MY) < 56
    stars(a, R, (('#f3dcc8', 90, .7, .6), ('#f3dcc8', 36, 1.15, .85), ('#aca1cf', 50, .95, .75), ('#ea83a5', 14, .95, .6)), x0, x1, y0, 12, 1.3, far)
    sparks(a, ((-26, -66, 3.6), (40, -92, 2.6), (104, -58, 3), (172, -88, 3.8), (18, -30, 2.2), (340, -78, 3.2), (206, -44, 2)), '#f6e6d8', .92)
    strata(a, R, 34, x0, x1, -60, 10, '#8d84ab', .17, 50, 170, 1.7)
    strata(a, R, 32, x0, x1, 6, 40, '#d3a3a4', .24, 40, 150, 1.8)
    for r, op in ((68, .3), (90, .22), (120, .16)):     # an astrolabe around the moon
        a.circle(MX, MY, r, stroke='#aca1cf', sw=.5, op=op)
    a.path(ticks(MX, MY, 86.5, 90, 120, skip=lambda i: i % 10 == 0) + ticks(MX, MY, 84, 90, 12), stroke='#aca1cf', sw=.5, op=.32)
    for r, deg, q, c in ((68, 218, 2, '#e6b99d'), (90, 250, 1.6, '#ea83a5'), (120, 203, 2.3, '#aca1cf')):
        t = math.radians(deg)
        a.circle(MX + r * math.cos(t), MY + r * math.sin(t), q, c, .85)
    moon(a, MX, MY, 36)
    birds(a, ((152, -22, 3), (163, -27, 2.4), (146, -29, 2.2), (172, -18, 2), (30, -14, 3), (40, -20, 2.4), (22, -22, 2)))
    mountains(a, R, x0, x1, 53, 5, 24, 21, MX, '#5a4d6b', '#94799a', .62)
    wood(a, x0, x1, '#3d3650', 50.5, 1.9, 5, 2, 4.6, 80, 1.1)
    a.path(box(x0, 40, x1, 60), 'url(#h)', op=.7)
    # the river under the bridge
    a.lin('w', [(0, '#6b566f'), (.4, '#3a3247'), (1, '#131314')], 0, 57, 0, 108, True)
    a.path(box(x0, 57, x1, y1), 'url(#w)')
    a.path(glints(R, 172, 26, 58.5, 80, 40, 3, 11), stroke='#eac5ae', sw=.8, op=.6)
    bridge(a, 124, 216, 3, 51.5, 80, (.2, .5, .8))
    with a.zoom(1.36, 352, 88):
        crag(a, 90)
        castle(a)
    road = 'M209 51.5C218 50 224 47.6 222 44.4S228 38.6 236.6 32.8'       # up to the gate
    a.path(road, stroke='#8a7590', sw=2.4, op=.75, extra=ROUND)
    a.path(road, stroke='#c3a3ad', sw=.6, op=.8, extra=" stroke-dasharray='1.4 1.6'")
    lamp(a, 224.6, 42.2, 4, .8)
    # the town
    t = Town(a, R, 81, 76)
    t.row(-62, 30, 49, 57, 1.05)
    t.flush()
    t.mill(42, 42, 12, 22)
    t.row(52, 92, 50, 56)
    t.row(113, 122, 50, 54)
    t.town_hall(102.5, 41)
    P = lambda *p: poly(p)
    a.path(P((119, 81), (119, 42), (130, 42), (130, 81)), '#25222f')
    a.path(P((126, 81), (126, 42), (130, 42), (130, 81)), '#5d5068')
    a.path(P((117.4, 42), (124.5, 32), (131.6, 42)), '#2c2736')
    a.path(P((124.5, 32), (131.6, 42), (126.4, 42)), '#84677d')
    a.path('M122.4 46v2.2M122.4 53v2.2M128 46v2.2', stroke=WARM, sw=1.3)
    # the quay and the water in front
    a.path(box(x0, 79, 132, 83.4), '#2a2634')
    a.path(f'M{x0} 79H132', stroke='#8a7590', sw=.7, op=.8)
    a.path(''.join(f'M{n(x)} 81h5' for x in range(-58, 130, 9)) + ''.join(f'M{n(x)} 82.6h5' for x in range(-54, 130, 9)), stroke='#1c1a25', sw=.6)
    quay = (-34, 8, 50, 92)
    a.lin('w2', [(0, '#332c40'), (.45, '#1d1a25'), (1, '#131314')], 0, 83, 0, 108, True)
    a.path(box(x0, 83.4, x1, y1), 'url(#w2)')
    bank = [(170, y1), (184, 100), (200, 91), (222, 84.6), (262, 83), (300, 80), (364, 84)]
    a.path(smooth(bank, y1), '#17151e')
    a.path(smooth(bank[1:]), stroke='#5d5068', sw=.6, op=.7)
    for x in quay:
        lamp(a, x, 79.4, 6)
    a.path(''.join(glints(R, x, 1.6, 85, 101, 15, 2, 6) for x in quay), stroke='#ffcf9e', sw=.8, op=.62)
    a.path(''.join(f'M{n(x + R.uniform(-2, 1))} {n(R.uniform(84.6, 97))}h{n(R.uniform(1.4, 3.6))}' for x in t.lights if x < 118), stroke='#eac5ae', sw=.7, op=.36)
    a.path(''.join(f'M{n(R.uniform(x0, 150))} {n(R.uniform(85, 107))}h{n(R.uniform(6, 22))}' for _ in range(46)), stroke='#8d84ab', sw=.6, op=.26)
    ship(a, 18, 94, 1.15, '#4a3a4c', '#e2b0a0')
    rowboat(a, 104, 97, 1)
    wood(a, 178, x1, '#121118', 96, 3, 12, 4, 10, y1, 2, 16)
    a.lin('fy', [(0, '#131314', 0), (1, '#131314', .9)])
    a.path(box(x0, 90, x1, y1), 'url(#fy)')
    return a.svg(1920, 1080, '-49 -118 400 225')


def strip():
    R, a = random.Random(1492), Art()
    W, HZ, MX, MY = 1920, 50, 1694, 40
    paint(a)
    a.lin('s', [(0, '#16151d'), (.3, '#231f2e'), (.56, '#40364d'), (.79, '#6b4f66'), (.93, '#a8787f'), (1, '#d3a08f')], 0, 12, 0, HZ + 2, True)
    a.path(box(0, 0, W, 200), 'url(#s)')
    far = lambda x, y: math.hypot(x - MX, y - MY) < 27
    stars(a, R, (('#f3dcc8', 110, .9, .75), ('#aca1cf', 80, .9, .7), ('#ea83a5', 24, .9, .55)), 0, W, 12, 34, 1, far)
    sparks(a, ((120, 24, 2.4), (470, 22, 2.8), (690, 26, 2.2), (1100, 23, 2.8), (1420, 25, 2.4), (1868, 22, 2.6)), '#f6e6d8')
    strata(a, R, 60, 0, W, 16, 28, '#8d84ab', .24, 60, 190, 1.4)
    strata(a, R, 60, 0, W, 28, 44, '#c99a9f', .26, 50, 170, 1.5)
    moon(a, MX, MY, 18)
    birds(a, ((1610, 24, 2.4), (1618, 28, 1.9), (1602, 29, 1.7), (980, 24, 2.4), (990, 28, 1.9), (560, 26, 2.2), (1790, 25, 2.2), (1799, 29, 1.7)))
    mountains(a, R, -10, W, 48, 3, 14, 15, MX, '#574b68', '#8b7590')
    wood(a, 0, W, '#3d3650', 46.6, 1, 5, 1.4, 3.2, 60)
    a.path(box(0, 38, W, 54), 'url(#h)', op=.6)
    a.lin('w', [(0, '#6b566f'), (.35, '#3a3247'), (1, '#131314')], 0, 49, 0, 80, True)
    a.path(box(0, 49, W, 200), 'url(#w)')
    a.path(''.join(f'M{n(R.uniform(0, W))} {n(R.uniform(50.5, 74))}h{n(R.uniform(4, 16))}' for _ in range(190)), stroke='#b99aa6', sw=.7, op=.45)
    a.path(glints(R, MX, 13, 50, 76, 40, 3, 9), stroke='#eac5ae', sw=.8, op=.7)
    with a.zoom(.72, 0, HZ):        # the lighthouse and the tall ship
        lighthouse(a, 1144, 47, 1)
        ship(a, 1246, 51, 1, '#2b2433', '#e2b0a0')
        ship(a, 1010, 50, .62, '#2b2433')
    with a.zoom(.66, 0, HZ):        # town, bridge and castle
        t = Town(a, R, 60, 52)
        for s, e in ((0, 330), (560, 735), (1000, 1068), (1560, 1880), (2185, 2338)):
            t.row(s, e, 29, 37)
        t.flush()
        t.mill(352, 26, 9, 20)
        t.mill(980, 26, 9, 48)
        t.mill(1900, 27, 9, 30)
        t.town_hall(640, 33)
        t.town_hall(1700, 33)
        t.town_hall(2300, 33)
        bridge(a, 2338, 2520, 5, 43, 62, (.12, .36, .6, .84))
        bridge(a, 735, 860, 3, 43, 62, (.2, .5, .8))
        a.add(f"<g transform='translate({n(2516 - 230)} 2)'>")
        crag(a, 80)
        castle(a)
        a.add('</g>')
    return a.svg(W, 200, f'0 0 {W} 200')


if __name__ == '__main__':
    print(page())
