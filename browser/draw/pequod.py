"""Pequod: the white whale leaps in front of the moon, and the smoke of the ship takes its shape."""
import math
import random
from itertools import pairwise

from dune import bez
from edgerunners import blob
from lib import ROUND, Art, box, n, poly, smooth, sparks, stars, strata, ticks
from navigator import engraved
from oldworld import birds, glints

BONE, AMBER, ROSE, STORM, INK = '#f1e4d6', '#ebc38a', '#d0607a', '#91a9b5', '#140e16'


def paint(a):
    a.rad('g', [(0, '#ffe9c4', .62), (.32, '#ebc38a', .26), (.65, '#a8607a', .12), (1, '#a8607a', 0)])
    a.rad('m', [(0, '#fff6e4'), (.55, '#f6dcb2'), (1, '#d9a873')], " cx='.4' cy='.36' r='.74'")
    a.rad('l', [(0, '#ffd98c', .9), (.4, '#f09a4a', .32), (1, '#f09a4a', 0)])
    a.lin('h', [(0, '#f0c08c', 0), (.65, '#f0c08c', .42), (1, '#f0c08c', 0)])
    a.lin('c', [(0, '#a58a94'), (.55, '#d3ab92'), (1, '#f3bd78')])     # sails, lit by the fire below


def moon(a, x, y, r):
    a.circle(x, y, r * 3.1, 'url(#g)')
    a.circle(x, y, r, 'url(#m)')
    a.defs(f"<clipPath id='moon'><circle cx='{n(x)}' cy='{n(y)}' r='{n(r)}'/></clipPath>")
    a.add("<g clip-path='url(#moon)'>")
    seas = ((-.42, -.4, .34, .2), (-.02, -.64, .26, .12), (-.62, .08, .19, .26), (.5, -.32, .26, .17), (.66, .16, .2, .28), (-.36, .5, .32, .15), (.3, .66, .24, .12), (-.12, -.06, .18, .11))
    for few, op in ((1, .28), (.58, .22)):
        a.path(''.join(blob(x + u * r, y + v * r, w * r * few, h * r * few, i) for i, (u, v, w, h) in enumerate(seas)), '#c0855c', op=op)
    a.add('</g>')


def table(points, u):
    """A smooth value between the given (u, value) points."""
    for (a, p), (b, q) in pairwise(points):
        if u <= b:
            return p + (q - p) * (1 - math.cos(math.pi * (u - a) / (b - a))) / 2
    return points[-1][1]


BACK = ((0, .74), (.32, 1), (.6, .97), (.82, .93), (1, .84))
BELLY = ((0, .74), (.32, .98), (.56, .92), (.7, .6), (1, .5))


class Whale:
    """Out of the water along a Bezier curve, the back to the right. u runs from the
    water to the head, v from -1 on the back to 1 on the belly."""
    count = 0

    def __init__(self, P, wide):
        N = 160
        self.wide, self.pts, run = wide, [bez(P, i / N) for i in range(N + 1)], [0.0]
        for p, q in pairwise(self.pts):
            run.append(run[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
        self.long, self.run = run[-1], run

    def frame(self, u):
        s = max(0, min(1, u)) * self.long
        i = max(1, next((i for i, r in enumerate(self.run) if r >= s), len(self.run) - 1))
        t = (s - self.run[i - 1]) / (self.run[i] - self.run[i - 1])
        return [p + (q - p) * t for p, q in zip(self.pts[i - 1], self.pts[i])]

    def at(self, u, v, out=0.0, snout=True):
        x, y, dx, dy = self.frame(u)
        w = self.wide * table(BELLY if v > 0 else BACK, u) * v
        if snout:       # blunt, like a box with round corners
            w *= (1 - min(1, max(0, (u - .925) / .075)) ** 3.2) ** (1 / 3.2)
        return x + dy * (w + out), y - dx * (w + out)

    def line(self, v, u0, u1, k=36, out=0.0, snout=True):
        return [self.at(u0 + (u1 - u0) * i / k, v, out, snout) for i in range(k + 1)]

    def draw(self, a, R, fine=True):
        w, k = self.wide, self.wide / 17
        body = self.line(1, 0, 1, 70) + self.line(-1, 0, 1, 70)[::-1]
        # the jaw hangs open below the head
        hinge, tip, gap = .665, .955, .2 * self.long
        inner = [self.at(hinge + (tip - hinge) * i / 14, 1, w * .02 + gap * (tip - hinge) * i / 14) for i in range(15)]
        thick = lambda t: w * (.37 - .2 * t) * (1 - (1 - min(1, t / .16)) ** 2) ** .5 * (1 - max(0, (t - .9) / .1) ** 2 * .6)
        outer = [self.at(hinge - .05 + (tip + .055 - hinge) * i / 20, 1, thick(i / 20) + gap * (tip - hinge) * i / 20) for i in range(21)]
        a.path(poly([self.at(hinge - .04, .9)] + inner + self.line(1, hinge - .04, tip, 14)[::-1]), '#4a2432')
        teeth = ''
        for i in range(2, 14):
            (x, y), (p, q) = inner[i], inner[i - 1]
            m = ((x + p) / 2, (y + q) / 2)
            hx, hy = self.at(hinge + (tip - hinge) * (i - .5) / 14, 1)
            f = .5 if i > 3 else .34
            teeth += poly([(p, q), (m[0] + (hx - m[0]) * f, m[1] + (hy - m[1]) * f), (x, y)])
        a.path(teeth, '#fff6e6')
        a.path(poly(inner + outer[::-1]), '#cdb0a6')
        a.path(poly(outer, False), stroke='#fff3dc', sw=n(.8 * k), op=.75, extra=ROUND)
        a.path(poly(body), BONE)
        Whale.count += 1
        a.defs(f"<clipPath id='whale{Whale.count}'><path d='{poly(body)}'/></clipPath>")
        a.add(f"<g clip-path='url(#whale{Whale.count})'>")
        for v, c in ((-.36, '#cbb2ad'), (-.7, '#98808b')):
            a.path(poly(self.line(-1.2, 0, 1, 40, 0, False) + self.line(v, 0, 1, 40, 0, False)[::-1]), c)
        # the lines of an engraving: close on the back, few towards the belly
        d = e = ''
        rows = 15 if fine else 5
        for j in range(rows):
            v = -.95 + 1.35 * (j / rows) ** 1.1
            u = R.uniform(0, .05)
            while u < .96:
                l = R.uniform(.1, .3) * (1.15 - .75 * j / rows)
                if R.random() < .97 - .62 * j / rows:
                    d += poly(self.line(v, u, min(.975, u + l), 12, 0, False), False)
                u += l + R.uniform(.012, .05) * (1 + 2 * j / rows)
        a.path(d, stroke='#5b4453', sw=n((.62 if fine else 1.1) * k), op=.85, extra=ROUND)
        if fine:
            for i in range(17):         # its skin is wrinkled behind the head
                u, v = .1 + .44 * i / 17, R.uniform(-.34, .3)
                l = R.uniform(.3, .62)
                e += smooth([self.at(u + .014 * math.sin(math.pi * j / 6), v + l * j / 6) for j in range(7)], None, 1)
            for u, v, l, q in ((.74, -.2, .13, .05), (.765, -.06, .1, .06), (.79, .06, .06, .04), (.88, -.46, .06, -.2), (.68, -.5, .12, .16), (.6, .14, .07, .2)):      # old scars
                e += smooth([self.at(u, v), self.at(u + l * .5, v + q * .2), self.at(u + l, v + q)], None, 1)
            a.path(e, stroke='#a18891', sw=n(.55 * k), op=.75, extra=ROUND)
        a.add('</g>')
        a.path(poly(self.line(1, .03, 1, 70), False), stroke='#fffaf0', sw=n(.9 * k), op=.95, extra=ROUND)
        a.path(poly(self.line(-1, .03, 1, 70), False), stroke='#ffe3b4', sw=n(.7 * k), op=.7, extra=ROUND)
        x, y = self.at(.625, .56)
        a.circle(x, y, 1.7 * k, '#b0959a')
        a.circle(x, y, 1.05 * k, INK)
        a.circle(x - .35 * k, y - .4 * k, .34 * k, '#fff')
        a.path(smooth([self.at(.6, .36), self.at(.64, .4), self.at(.662, .6)]), stroke='#7d6370', sw=n(.6 * k), extra=ROUND)
        self.fin(a, .49, .5, 1.3, '#e3d0c4', '#8f7680')

    def fin(self, a, u, v, l, c, line):
        """A flipper, thrown out to its side of the body."""
        s, w = (1 if v > 0 else -1), self.wide
        x, y = self.at(u, v)
        _, _, dx, dy = self.frame(u)
        f = lambda p, q: (x + dy * s * p * w * l - dx * q * w * l, y - dx * s * p * w * l - dy * q * w * l)
        top = [f(.02, -.2), f(.44, -.17), f(.9, .08), f(1.22, .5)]
        low = [f(1.22, .5), f(1.17, .72), f(.8, .68), f(.34, .5), f(.02, .36)]
        side, root = smooth(top, None, 1) + smooth(low, None, 1).replace('M', 'L', 1), (f(-.3, .2), f(-.24, -.14))
        a.path(side + f'C{n(root[0][0])} {n(root[0][1])} {n(root[1][0])} {n(root[1][1])} {n(top[0][0])} {n(top[0][1])}z', c)
        a.path(''.join(smooth([f(.2, q * .5 + .04), f(.62, q * .62 + .1), f(1.04, q * .4 + .42)], None, 1) for q in (.02, .28, .54)), stroke=line, sw=n(.034 * w), op=.7, extra=ROUND)
        a.path(side, stroke='#fff6e6', sw=n(.05 * w), op=.8, extra=ROUND)


def splash(a, x, y, k, seed, c, m, lo, hi, wide, op=1):
    """Water thrown up around the whale, in curved points."""
    r, d = random.Random(seed), ''
    for i in range(m):
        q = -1 + 2 * (i + r.uniform(.1, .9)) / m
        t, l, w = math.radians(-90 + q * 62 + r.uniform(-7, 7)), r.uniform(lo, hi) * (1.1 - .5 * abs(q)) * k, r.uniform(2.4, 4.4) * k
        bx, by = x + q * wide * k, y - r.uniform(0, 2) * k
        tx, ty = bx + math.cos(t) * l, by + math.sin(t) * l + abs(q) * l * .3
        mx, my = bx + math.cos(t) * l * .42, by + math.sin(t) * l * .78
        d += f'M{n(bx - w)} {n(by)}Q{n(mx - w * .5)} {n(my)} {n(tx)} {n(ty)}Q{n(mx + w * .6)} {n(my + w * .5)} {n(bx + w)} {n(by)}z'
    a.path(d, c, op=op)


def foam(a, x, y, k, seed, wide=34):
    r = random.Random(seed)
    for c, up, lo, hi, m in (('#8d7480', 3.4, 2.6, 5.2, 26), ('#cbb2ad', 1.6, 2, 4.2, 26), (BONE, 0, 1.4, 3.2, 30)):
        d = ''
        for _ in range(m):
            q, s = r.triangular(-1, 1, 0), r.uniform(lo, hi) * k
            d += f'M{n(x + q * wide * k - s)} {n(y - up * k * (1 - q * q) + r.uniform(0, 1.6) * k)}a{n(s)} {n(s * .8)} 0 1 1 {n(2 * s)} 0a{n(s)} {n(s * .8)} 0 1 1 {n(-2 * s)} 0z'
        a.path(d, c)
    a.path(''.join(f'M{n(x + r.gauss(0, wide * .74) * k)} {n(y - abs(r.gauss(4, 15)) * k)}h.01' for _ in range(70)), stroke='#fff3dc', sw=n(1.15 * k), op=.9, extra=ROUND)


def flukes(a, x, y, k=1, c='#2a1d2a', lit='#e6b98f'):
    """A tail going down."""
    q = lambda *v: ' '.join(f'{n(x + px * k)} {n(y + py * k)}' for px, py in v)
    a.path(f'M{q((-3.4, 0))}C{q((-3, -7), (-4, -12), (-7.4, -15.4))}C{q((-12, -19.6), (-20, -20.6), (-27, -17.6))}C{q((-22, -25.4), (-11, -28), (-3.2, -23.6))}Q{q((-1, -22.4), (0, -20.4))}'
           f'Q{q((1, -22.4), (3.2, -23.6))}C{q((11, -28), (22, -25.4), (27, -17.6))}C{q((20, -20.6), (12, -19.6), (7.4, -15.4))}C{q((4, -12), (3, -7), (3.4, 0))}z', c)
    a.path(f'M{q((-27, -17.6))}C{q((-22, -25.4), (-11, -28), (-3.2, -23.6))}Q{q((-1, -22.4), (0, -20.4))}Q{q((1, -22.4), (3.2, -23.6))}C{q((11, -28), (22, -25.4), (27, -17.6))}', stroke=lit, sw=n(1.1 * k), extra=ROUND)
    a.path(f'M{q((-1.4, -3))}Q{q((-1.6, -14), (-9, -20.6))}M{q((1.4, -3))}Q{q((1.6, -14), (9, -20.6))}M{q((-13, -21.6))}Q{q((-17, -21.8), (-21, -20.4))}M{q((13, -21.6))}Q{q((17, -21.8), (21, -20.4))}', stroke=lit, sw=n(.55 * k), op=.5, extra=ROUND)
    a.path(''.join(f'M{q((px, py))}v{n(l * k)}' for px, py, l in ((-23, -17, 3), (-18, -17.6, 5), (-11, -15.4, 3.6), (12, -15.8, 5), (17, -17.6, 3), (22, -17.2, 4.4))), stroke=BONE, sw=n(.6 * k), op=.7, extra=ROUND)
    a.path(f'M{q((-11, 1))}q{n(5.5 * k)} {n(-3.4 * k)} {n(11 * k)} 0t{n(11 * k)} 0M{q((-16, 3))}h{n(9 * k)}M{q((5, 3.4))}h{n(12 * k)}', stroke=BONE, sw=n(k), op=.8, extra=ROUND)


def spout(a, x, y, k=1):
    """There she blows."""
    q = lambda *v: ' '.join(f'{n(x + px * k)} {n(y + py * k)}' for px, py in v)
    a.path(f'M{q((-13, .4))}Q{q((-9, -4), (0, -3.8))}T{q((13, .4))}z', '#4b3947')
    a.path(f'M{q((-13, .4))}Q{q((-9, -4), (0, -3.8))}T{q((13, .4))}', stroke='#b59a9c', sw=n(.7 * k))
    a.path(f'M{q((-9, -3))}Q{q((-10, -11), (-16, -14))}M{q((-9, -3))}Q{q((-10.6, -13), (-13, -18))}M{q((-9, -3))}Q{q((-10, -12), (-9.4, -17))}M{q((-9, -3))}Q{q((-9, -9), (-5.6, -13))}', stroke=BONE, sw=n(1.1 * k), op=.85, extra=ROUND)
    a.path(f'M{q((-18, 1.6))}h{n(14 * k)}M{q((2, 1.8))}h{n(16 * k)}', stroke=BONE, sw=n(.8 * k), op=.6)


def man(px, py, lean=0.0, s=1.0):
    """A sailor from the waist up, as points for a path."""
    return ((px - 1.5 * s, py), (px - 1.7 * s + lean, py - 4 * s), (px - .6 * s + lean, py - 5.2 * s), (px + .9 * s + lean, py - 5.1 * s), (px + 1.8 * s + lean, py - 3.8 * s), (px + 1.5 * s, py)), (px + .2 * s + lean * 1.3, py - 6.7 * s)


def whaleboat(a, x, y, k=1, flip=1):
    q = lambda *v: ' '.join(f'{n(x + px * k * flip)} {n(y + py * k)}' for px, py in v)
    d, heads = '', []
    for px, lean in ((-9, -1.5), (-4.4, -1.5), (.2, -1.5), (4.8, -1.5)):       # four at the oars
        b, h = man(px, -1.4, lean, .92)
        d += f'M{q(b[0])}L{q(*b[1:])}z'
        heads.append(h)
    a.path(d, INK)
    # the mate steers, the harpooner stands in the bow
    a.path(f'M{q((-14, -4))}L{q((-14.6, -10.4), (-13.4, -11.8), (-11.8, -11.6), (-11.2, -10), (-11.6, -4))}zM{q((10.6, -4))}L{q((11, -8), (10.2, -12.4), (11.4, -14), (13.4, -13.8), (14.4, -12), (14, -8), (15, -4), (13.6, -4), (12.6, -7.4), (12, -4))}z', INK)
    a.path(f'M{q((-12.4, -10.6))}L{q((-16, -8), (-24, 2.6))}M{q((13.6, -12.8))}L{q((17, -15.6), (15.4, -18.4))}M{q((11.4, -13))}L{q((8.4, -15.8), (9.4, -18.6))}', stroke=INK, sw=n(1.15 * k), extra=ROUND)
    a.path(f'M{q((-1, -16.6))}L{q((26, -20.4))}', stroke='#c9a184', sw=n(.7 * k), extra=ROUND)
    a.path(f'M{q((25.6, -21.5))}L{q((30.4, -21), (25.9, -19.2), (26.8, -20.5))}z', BONE)
    for px, py in heads + [(-13.1, -13.6), (12.6, -16)]:
        a.circle(x + px * k * flip, y + py * k, 1.45 * k, INK)
    a.path(f'M{q((-18, -6.4))}Q{q((0, 1.4), (18.4, -7))}Q{q((14, 2.4), (5, 3))}H{n(x - 6 * k * flip)}Q{q((-13.4, 2.4), (-18, -6.4))}z', '#1c131e')
    a.path(f'M{q((-18, -6.4))}Q{q((0, 1.4), (18.4, -7))}', stroke=AMBER, sw=n(.75 * k), op=.9)
    a.path(f'M{q((-16, -3))}Q{q((0, 3.4), (16.4, -3.6))}', stroke='#7a5a48', sw=n(.6 * k), op=.9)
    a.path(''.join(f'M{q((px, -2.4))}L{q((px - 7, 6))}' for px in (-6.4, -1.8, 2.8, 7.4)), stroke='#c9a184', sw=n(.6 * k), extra=ROUND)
    a.path(''.join(f'M{q((px - 5.4, 4.1))}L{q((px - 7.4, 6.5))}' for px in (-6.4, -1.8, 2.8, 7.4)), stroke='#c9a184', sw=n(1.5 * k), extra=ROUND)
    f = k * flip
    a.path(f'M{q((-20, 3.2))}q{n(5 * f)} {n(-2 * k)} {n(10 * f)} 0t{n(10 * f)} 0t{n(10 * f)} 0t{n(10 * f)} 0', stroke=BONE, sw=n(.8 * k), op=.7, extra=ROUND)


def whaler(a, x, y, k=1, flip=1, fire=True):
    """A bark with whaleboats on its side, and the fire that boils the oil."""
    f = k * flip
    q = lambda *v: ' '.join(f'{n(x + px * f)} {n(y + py * k)}' for px, py in v)
    if fire:
        a.circle(x + 6 * f, y - 13 * k, 30 * k, 'url(#l)')
    a.path(f'M{q((15, -8))}V{n(y - 43 * k)}M{q((-3, -8))}V{n(y - 48 * k)}M{q((-19, -8))}V{n(y - 39 * k)}M{q((26, -11))}L{q((41, -18.6))}', stroke=INK, sw=n(1.15 * k))
    a.path(f'M{q((40, -18))}L{q((15, -42), (-3, -47), (-19, -38), (-29, -11))}M{q((33, -14.6))}L{q((15, -33))}M{q((15, -40))}L{q((9.6, -9))}M{q((15, -40))}L{q((21, -9))}M{q((-3, -45))}L{q((-9.4, -9))}M{q((-3, -45))}L{q((3.6, -9))}M{q((-19, -37))}L{q((-24, -9))}M{q((-19, -37))}L{q((-14, -9))}', stroke='#3a2a38', sw=n(.42 * k), op=.95)

    def sail(c, t, b, wt, wb):
        g = 2.4 * (b - t) / 10
        body = f'M{q((c - wt, t))}Q{q((c, t + .5), (c + wt, t))}Q{q((c + wt + g * .9, (t + b) / 2), (c + wb, b))}Q{q((c + g * .4, b - 1.9), (c - wb, b))}Q{q((c - wt + g * .5, (t + b) / 2), (c - wt, t))}z'
        shade = f'M{q((c - wt, t))}Q{q((c - wt * .6, t + .3), (c - wt * .36, t + .3))}Q{q((c - wt * .3 + g * .6, (t + b) / 2), (c - wb * .4, b - 1.3))}Q{q((c - wb * .7, b - .8), (c - wb, b))}Q{q((c - wt + g * .5, (t + b) / 2), (c - wt, t))}z'
        return body, shade
    S = [sail(15, -41, -36, 3.4, 4.6), sail(15, -35, -28, 5, 6.4), sail(15, -27, -18.4, 6.8, 7.8), sail(15, -17.4, -10.4, 8, 8.4),
         sail(-3, -46, -40.4, 3.8, 5.2), sail(-3, -39.4, -31.4, 5.6, 7.2), sail(-3, -30.4, -20.6, 7.6, 8.8), sail(-3, -19.6, -11, 9, 9.4)]
    a.path(''.join(s[0] for s in S), 'url(#c)')
    a.path(''.join(s[1] for s in S), '#6f5763', op=.55)
    a.path(f'M{q((-19.4, -34))}L{q((-29, -29.6), (-32, -12.4), (-19.4, -11))}z', 'url(#c)')       # the spanker
    a.path(f'M{q((-19.4, -34))}L{q((-23, -32.4), (-24, -11.6), (-19.4, -11))}z', '#6f5763', op=.5)
    for t in (f'M{q((39, -17.6))}L{q((16.6, -38))}Q{q((27, -22), (28.6, -13.4))}z', f'M{q((32, -14.4))}L{q((16.6, -28))}Q{q((22, -18), (23, -12))}z'):
        a.path(t, '#c39c8c', op=.94)
    if fire:
        a.path(f'M{q((3, -9))}V{n(y - 14 * k)}H{n(x + 9.4 * f)}V{n(y - 9 * k)}z', '#7a4a3a')
        a.path(f'M{q((3.6, -13.6))}Q{q((3, -17), (5, -19.4))}Q{q((5.2, -17.4), (6.2, -17))}Q{q((6, -20.6), (7.8, -22.4))}Q{q((7.8, -18.6), (9, -17))}Q{q((9.6, -15), (8.8, -13.6))}z', '#ffb550')
        a.path(f'M{q((4.8, -13.6))}Q{q((4.8, -15.6), (6.2, -17))}Q{q((7.8, -15.4), (7.6, -13.6))}z', '#fff0b8')
        a.path(f'M{q((4.4, -11.6))}h{n(3.6 * f)}', stroke='#ffd98c', sw=n(1.6 * k))
    a.path(f'M{q((-30, -12.6))}L{q((-27.4, -11.4))}Q{q((-2, -6.4), (27.6, -12.4))}Q{q((27, -4), (22, .6))}Q{q((0, 2.6), (-22, .8))}Q{q((-28, -4), (-30, -12.6))}z', INK)
    a.path(f'M{q((-28.6, -9))}Q{q((-2, -3.4), (27, -9))}', stroke='#d9c2ae', sw=n(1.5 * k), op=.9)
    a.path(''.join(f'M{q((px, py))}h{n(1.5 * f)}' for px, py in ((-24, -8.2), (-19, -7.4), (-14, -6.8), (-9, -6.4), (-4, -6.2), (1, -6.2), (6, -6.4), (11, -6.8), (16, -7.4), (21, -8.2))), stroke=INK, sw=n(1.5 * k))
    a.path(f'M{q((-30, -12.6))}L{q((-27.4, -11.4))}Q{q((-2, -6.4), (27.6, -12.4))}', stroke='#e9b579', sw=n(.8 * k))
    for px in (-21, -8, 14):        # whaleboats on their davits
        a.path(f'M{q((px - 5.4, -13.4))}Q{q((px, -10.6), (px + 5.4, -13.4))}Q{q((px + 3.4, -9.4), (px, -9.4))}Q{q((px - 3.4, -9.4), (px - 5.4, -13.4))}z', '#caa694')
        a.path(f'M{q((px - 5.4, -13.4))}Q{q((px, -10.6), (px + 5.4, -13.4))}M{q((px - 3.4, -9.4))}V{n(y - 14.6 * k)}M{q((px + 3.4, -9.4))}V{n(y - 14.6 * k)}', stroke='#4a3440', sw=n(.55 * k))
    a.path(f'M{q((-3, -48.6))}C{q((2, -50.8), (6, -46.6), (11, -48.2))}S{q((18, -49.6), (23, -50.4))}C{q((18, -47.4), (15, -46.4), (11, -45.8))}S{q((2, -47.2), (-3, -45.4))}z', ROSE)
    a.circle(x - 28.6 * f, y - 15.4 * k, 4.6 * k, 'url(#l)')
    a.circle(x - 28.6 * f, y - 15.4 * k, 1 * k, '#fff0c0')
    a.path(f'M{q((-29, 1.6))}q{n(6 * f)} {n(-2.4 * k)} {n(12 * f)} 0t{n(12 * f)} 0t{n(12 * f)} 0t{n(12 * f)} 0t{n(9 * f)} {n(.4 * k)}', stroke=BONE, sw=n(.9 * k), op=.75, extra=ROUND)


CLOUD = ((-52, 9), (-61, 15), (-72, 17), (-66, 8), (-70, -3), (-76, -12), (-64, -9), (-53, -1), (-40, -5), (-22, -11), (2, -15), (24, -16), (44, -20), (60, -20.5), (69, -16), (72, -6), (71, 5), (66, 11),
         (58, 13), (61, 16), (46, 18), (30, 16.4), (14, 18.4), (-8, 18), (-28, 14), (-42, 9.6), (-52, 9))


def smoke(a, R, x, y, k, fx, fy, id):
    """The smoke from the fire at (fx, fy) drifts into a cloud, and the cloud is a whale."""
    # the column of smoke, wider as it rises
    top = (x - 7 * k, y + 8 * k)
    for j, (c, op, w) in enumerate((('#8a6470', .34, 1), ('#d79a72', .34, .62), ('#ffd08c', .42, .3))):
        l, r = [], []
        for i in range(13):
            t = i / 12
            cx, cy = fx + (top[0] - fx) * t ** 1.5 + math.sin(t * 7 + j * .4) * 2.2 * k * t, fy + (top[1] - fy) * t
            q = (1 + 9.5 * t ** 1.25) * k * w
            l.append((cx - q, cy))
            r.append((cx + q, cy))
        a.lin(f'{id}{j}', [(0, c, 0), (.3, c, op * .8), (1, c, op)], 0, n(top[1]), 0, n(fy), True)
        a.path(smooth(l) + smooth(r[::-1]).replace('M', 'L', 1) + 'z', f'url(#{id}{j})')
    pts = [(x + px * k, y + py * k) for px, py in CLOUD]
    d = smooth(pts, t=.9) + 'z'
    gone = 0
    for (ax, ay), (bx, by) in pairwise(pts):        # soft edges
        l = math.hypot(bx - ax, by - ay)
        while gone < l:
            q = R.uniform(2, 5.4) * k * (.5 if ax < x - 50 * k else 1)
            d += f'M{n(ax + (bx - ax) * gone / l - q)} {n(ay + (by - ay) * gone / l)}a{n(q)} {n(q)} 0 1 1 {n(2 * q)} 0a{n(q)} {n(q)} 0 1 1 {n(-2 * q)} 0z'
            gone += q * R.uniform(.9, 1.6)
        gone -= l
    a.defs(f"<clipPath id='{id}'><path d='{d}'/></clipPath>")
    a.lin(id + 'c', [(0, '#6e5364'), (.5, '#94707a'), (1, '#dba47c')], 0, n(y - 22 * k), 0, n(y + 20 * k), True)
    a.path(d, f'url(#{id}c)', op=.6)
    a.add(f"<g clip-path='url(#{id})'>")
    strata(a, R, 30, x - 80 * k, x + 76 * k, y - 24 * k, y + 6 * k, '#e6c3b4', .17, 24 * k, 60 * k, 2.6 * k)
    strata(a, R, 30, x - 80 * k, x + 76 * k, y, y + 22 * k, '#ffd9a6', .2, 24 * k, 60 * k, 2.6 * k)
    a.add('</g>')
    strata(a, R, 9, x - 84 * k, x - 20 * k, y - 10 * k, y + 14 * k, '#c9a095', .3, 24 * k, 50 * k, 1.5 * k)      # wisps
    strata(a, R, 7, x - 10 * k, x + 84 * k, y - 18 * k, y + 17 * k, '#c9a095', .24, 24 * k, 50 * k, 1.3 * k)
    a.path(f'M{n(x + 45 * k)} {n(y + 3 * k)}q{n(3 * k)} {n(-2.4 * k)} {n(6.4 * k)} {n(.4 * k)}', stroke=INK, sw=n(1.2 * k), op=.7, extra=ROUND)      # its eye
    a.path(f'M{n(x + 61 * k)} {n(y + 12.4 * k)}Q{n(x + 46 * k)} {n(y + 10.6 * k)} {n(x + 35 * k)} {n(y + 12 * k)}', stroke=INK, sw=n(.9 * k), op=.5, extra=ROUND)


def swell(a, x0, x1, y, amp, step, seed, c, rim, op, base, sw=.9):
    """A row of heavy waves: a long back, a sharp crest and a short hollow front, cut like a copper plate."""
    r = random.Random(seed)
    x, d, tops, cuts = x0 - r.uniform(0, step), '', '', ''
    d = f'M{n(x)} {n(base)}V{n(y)}'
    while x < x1:
        w, h = step * r.uniform(.7, 1.35), amp * r.uniform(.55, 1.2)
        px, py = x + w * .66, y - h
        d += f'C{n(x + w * .34)} {n(y)} {n(px - w * .16)} {n(py + h * .3)} {n(px)} {n(py)}C{n(px + w * .02)} {n(py + h * .5)} {n(px + w * .12)} {n(y)} {n(x + w)} {n(y)}'
        tops += f'M{n(x + w * .3)} {n(y - h * .2)}C{n(x + w * .46)} {n(y - h * .34)} {n(px - w * .13)} {n(py + h * .26)} {n(px)} {n(py)}C{n(px + w * .02)} {n(py + h * .36)} {n(px + w * .05)} {n(py + h * .6)} {n(px + w * .1)} {n(py + h * .8)}'
        for j in range(1, 6):
            u = j / 6
            sx, sy = px - w * .36 * u, py + h * (.16 + .5 * u ** .8)
            cuts += f'M{n(sx)} {n(sy)}C{n(sx + w * .1)} {n(sy + h * .22)} {n(sx + w * (.16 + .1 * u))} {n(sy + h * .62)} {n(sx + w * (.3 + .16 * u))} {n(sy + h * (.78 + .1 * u))}'
        x += w
    a.path(d + f'V{n(base)}z', c)
    a.path(cuts, stroke=rim, sw=n(sw * .5), op=op * .5, extra=ROUND)
    a.path(tops, stroke=rim, sw=n(sw), op=op, extra=ROUND)


def page():
    R, a = random.Random(1851), Art()
    x0, x1, y0, y1, MX, MY, HZ = -60, 364, -120, 110, 250, -2, 56
    paint(a)
    a.lin('s', [(0, '#0b080d'), (.3, '#130e15'), (.52, '#231926'), (.68, '#412d3e'), (.81, '#74505a'), (.91, '#b67f68'), (1, '#efc795')], 0, y0, 0, HZ + 2, True)
    a.path(box(x0, y0, x1, y1), 'url(#s)')
    far = lambda x, y: math.hypot(x - MX, y - MY) < 62 or (abs(x - 38) < 78 and abs(y + 42) < 26)
    stars(a, R, ((BONE, 90, .7, .6), (BONE, 34, 1.15, .85), (AMBER, 40, .9, .7), (STORM, 34, .9, .75)), x0, x1, y0, 10, 1.3, far)
    sparks(a, ((-34, -92, 3.4), (30, -100, 2.4), (150, -96, 3), (186, -62, 2.2), (334, -92, 3.6), (322, -30, 2.4)), '#fbe9cf', .92)
    strata(a, R, 30, x0, x1, -56, 8, '#8d6b7c', .17, 50, 170, 1.7)
    strata(a, R, 36, x0, x1, 8, 46, '#ffd3a0', .22, 40, 150, 1.8)
    for r, op in ((66, .3), (90, .22), (122, .16)):
        a.circle(MX, MY, r, stroke=STORM, sw=.5, op=op)
    a.path(ticks(MX, MY, 86.5, 90, 120, skip=lambda i: i % 10 == 0) + ticks(MX, MY, 84, 90, 12), stroke=STORM, sw=.5, op=.34)
    moon(a, MX, MY, 43)
    a.path(box(x0, 38, x1, HZ + 3), 'url(#h)', op=.8)
    a.lin('w', [(0, '#c08f7c'), (.05, '#7d5f6c'), (.24, '#4b394b'), (.55, '#2a1f2d'), (1, '#17121a')], 0, HZ, 0, 106, True)
    a.path(box(x0, HZ, x1, y1), 'url(#w)')
    a.path(f'M{x0} {HZ}H{x1}', stroke='#ffe0b0', sw=.6, op=.8)
    engraved(a, x0, x1, HZ + 3, 104, '#e9cfc0', .26, 3, .055, .55)
    a.path(glints(R, MX, 26, HZ + 1, 92, 70, 4, 13), stroke='#ffe0a8', sw=.95, op=.75, extra=ROUND)
    flukes(a, 128, HZ + 5, .92)
    spout(a, 176, HZ + 2, .5)
    # the ship, its fire and its smoke
    smoke(a, R, 38, -42, 1.02, 47.6, 34, 'k')
    whaler(a, 40, 62, 1.22)
    a.path(glints(R, 47, 12, 64.5, 88, 34, 3, 10), stroke='#ffb866', sw=.9, op=.7, extra=ROUND)
    swell(a, x0, x1, 73, 6.4, 50, 5, '#33263a', '#e9cfc0', .6, y1)
    engraved(a, x0, x1, 77, 104, '#e9cfc0', .2, 8, .05, .4)
    # the white whale
    W = Whale([(289, 89), (293, 52), (278, 6), (238, -44)], 18.5)
    splash(a, 288, 80, 1.1, 5, '#8d7480', 17, 22, 40, 34, .95)
    W.draw(a, R)
    drops = [W.at(R.uniform(.3, .9), -1) for _ in range(26)] + [W.at(R.uniform(.24, .4), 1) for _ in range(9)]
    a.path(''.join(f'M{n(x)} {n(y)}v{n(R.uniform(4, 13))}' for x, y in drops), stroke='#fff3dc', sw=.5, op=.6, extra=ROUND)
    for u, v, t, l in ((.4, -.62, -38, 21), (.52, -.5, -16, 17), (.31, -.7, -56, 19)):      # harpoons from other hunts
        (x, y), c, s = W.at(u, v), math.cos(math.radians(t)), math.sin(math.radians(t))
        a.path(f'M{n(x)} {n(y)}l{n(c * l)} {n(s * l)}', stroke='#3a2a30', sw=.95, extra=ROUND)
        a.path(f'M{n(x + c * l)} {n(y + s * l)}q{n(6 + l * .3)} {n(12)} {n(3)} {n(30 + l)}', stroke='#c9a184', sw=.4, op=.8)
    splash(a, 288, 86, 1.1, 8, '#cbb2ad', 15, 16, 31, 31)
    splash(a, 288, 90, 1.1, 21, BONE, 17, 9, 23, 33)
    foam(a, 288, 89, 1.1, 4)
    birds(a, ((196, -16, 3), (207, -23, 2.4), (189, -27, 2.2), (318, 4, 3), (329, -4, 2.3), (108, 26, 2.2), (118, 21, 1.9)))
    # the boat that dares to come close
    a.path('M206 76C222 84 240 66 262 58', stroke='#c9a184', sw=.55, op=.9)
    whaleboat(a, 184, 87, 1.28)
    swell(a, x0, x1, 101, 8, 84, 12, '#1f1622', '#cbb2ad', .55, y1 + 4, 1)
    a.lin('fy', [(0, '#17121a', 0), (1, '#17121a', .9)])
    a.path(box(x0, 88, x1, y1), 'url(#fy)')
    return a.svg(1920, 1080, '-49 -118 400 225')


def strip():
    R, a = random.Random(1851), Art()
    W, HZ, MX, MY = 1920, 48, 1690, 34
    paint(a)
    a.lin('s', [(0, '#120d14'), (.3, '#241a27'), (.56, '#422e3f'), (.78, '#76525b'), (.92, '#b67f68'), (1, '#e9bd8b')], 0, 12, 0, HZ + 1, True)
    a.path(box(0, 0, W, 200), 'url(#s)')
    far = lambda x, y: math.hypot(x - MX, y - MY) < 28
    stars(a, R, ((BONE, 110, .9, .75), (AMBER, 60, .9, .7), (STORM, 60, .9, .75)), 0, W, 12, 34, 1, far)
    sparks(a, ((84, 23, 2.6), (430, 26, 2.4), (760, 22, 2.8), (1080, 25, 2.2), (1360, 22, 2.8), (1560, 25, 2.2), (1874, 22, 2.6)), '#fbe9cf')
    strata(a, R, 56, 0, W, 16, 28, '#8d6b7c', .24, 60, 190, 1.4)
    strata(a, R, 60, 0, W, 29, 45, '#ffd3a0', .24, 50, 170, 1.4)
    moon(a, MX, MY, 19)
    a.path(box(0, HZ - 11, W, HZ + 2), 'url(#h)', op=.8)
    a.lin('w', [(0, '#c08f7c'), (.08, '#7d5f6c'), (.34, '#43323f'), (.72, '#251b28'), (1, '#17121a')], 0, HZ, 0, 82, True)
    a.path(box(0, HZ, W, 200), 'url(#w)')
    a.path(f'M0 {HZ}H{W}', stroke='#ffe0b0', sw=.6, op=.8)
    engraved(a, 0, W, HZ + 3, 78, '#e9cfc0', .32, 3, .05)
    a.path(glints(R, MX, 14, HZ + 1, 74, 46, 3, 9), stroke='#ffe0a8', sw=.9, op=.8, extra=ROUND)
    for x, k, f in ((1530, .62, 1), (820, .62, 1), (250, .56, -1), (1180, .4, -1)):
        smoke(a, R, x - 22 * f, 23.5, .36, x + 6 * f * k, 53 - 19 * k, f'k{x}') if k > .5 else None
        whaler(a, x, 52, k, f, k > .5)
        if k > .5:
            a.path(glints(R, x + 4 * f, 5, 54, 66, 12, 3, 7), stroke='#ffb866', sw=.8, op=.7, extra=ROUND)
    for x, k in ((1330, .62), (560, .7), (60, .5), (1840, .6)):
        flukes(a, x, 54, k)
    for x, k in ((1030, .6), (400, .55), (1446, .5), (1786, .5)):
        spout(a, x, 53, k)
    P = Whale([(1705, 60.6), (1706, 46), (1700, 29), (1684, 12)], 7.4)
    splash(a, 1704, 57, .42, 5, '#8d7480', 13, 18, 32, 32, .95)
    P.draw(a, R, False)
    splash(a, 1704, 60, .42, 8, BONE, 13, 12, 24, 31)
    foam(a, 1704, 60, .42, 4, 30)
    for x, k, f in ((1652, .56, 1), (1392, .5, -1), (970, .52, 1), (640, .5, -1), (480, .5, 1), (130, .5, -1)):
        whaleboat(a, x, 56, k, f)
    birds(a, ((1640, 24, 2.4), (1648, 28, 1.9), (1746, 26, 2.2), (1290, 25, 2.3), (1298, 29, 1.8), (900, 25, 2.3), (700, 28, 2), (330, 25, 2.2), (338, 29, 1.8)))
    return a.svg(W, 200, f'0 0 {W} 200')


if __name__ == '__main__':
    print(page())
