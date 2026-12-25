"""Small helpers to draw the scenes as SVG."""
import math
from contextlib import contextmanager

ROUND = " stroke-linecap='round' stroke-linejoin='round'"


def n(v):
    s = f'{v:.2f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


class Art:
    def __init__(self):
        self.o, self.d = [], []

    def add(self, x):
        self.o.append(x)

    def defs(self, x):
        self.d.append(x)

    def path(self, d, fill=None, stroke=None, sw=None, op=None, extra=''):
        if not d:
            return
        a = f"<path d='{d}'"
        if fill:
            a += f" fill='{fill}'"
        elif stroke:
            a += " fill='none'"
        if stroke:
            a += f" stroke='{stroke}'"
        if sw:
            a += f" stroke-width='{sw}'"
        if op is not None:
            a += f" opacity='{op:g}'"
        self.add(a + extra + '/>')

    def circle(self, x, y, r, fill=None, op=None, stroke=None, sw=None, extra=''):
        a = f"<circle cx='{n(x)}' cy='{n(y)}' r='{n(r)}'"
        a += f" fill='{fill}'" if fill else " fill='none'"
        if stroke:
            a += f" stroke='{stroke}'"
        if sw:
            a += f" stroke-width='{sw}'"
        if op is not None:
            a += f" opacity='{op:g}'"
        self.add(a + extra + '/>')

    def lin(self, id, stops, x1=0, y1=0, x2=0, y2=1, user=False):
        u = " gradientUnits='userSpaceOnUse'" if user else ''
        self.defs(f"<linearGradient id='{id}' x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}'{u}>{_stops(stops)}</linearGradient>")

    def rad(self, id, stops, extra=''):
        self.defs(f"<radialGradient id='{id}'{extra}>{_stops(stops)}</radialGradient>")

    @contextmanager
    def zoom(self, k, ox=0, oy=0, dx=0, dy=0, extra=''):
        """Draw k times bigger around the point (ox, oy), then move by (dx, dy)."""
        self.add(f"<g transform='translate({n(ox - ox * k + dx)} {n(oy - oy * k + dy)}) scale({k:g})'{extra}>")
        yield
        self.add('</g>')

    def svg(self, w, h, view):
        return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='{view}'>"
                f"<defs>{''.join(self.d)}</defs>{''.join(self.o)}</svg>")


def _stops(stops):
    return ''.join(f"<stop offset='{t[0]:g}' stop-color='{t[1]}'" + (f" stop-opacity='{t[2]:g}'" if len(t) > 2 else '') + '/>' for t in stops)


def box(x0, y0, x1, y1):
    return f'M{n(x0)} {n(y0)}H{n(x1)}V{n(y1)}H{n(x0)}z'


def poly(pts, close=True):
    return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + ('z' if close else '')


def smooth(pts, close=None, t=.5):
    """A soft curve through the points; close=y drops it to a base line."""
    d = f'M{n(pts[0][0])} {n(pts[0][1])}'
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        d += f'C{n(c1[0])} {n(c1[1])} {n(c2[0])} {n(c2[1])} {n(p2[0])} {n(p2[1])}'
    return d + (f'V{n(close)}H{n(pts[0][0])}z' if close is not None else '')


def lens(x, y, w, h):
    """A thin cloud stroke with pointed ends."""
    return f'M{n(x)} {n(y)}q{n(w * .5)} {n(-h)} {n(w)} 0q{n(-w * .5)} {n(h)} {n(-w)} 0z'


def strata(a, R, k, x0, x1, ylo, yhi, c, op, wlo, whi, h):
    d = ''
    for _ in range(k):
        w = R.uniform(wlo, whi)
        d += lens(R.uniform(x0 - w * .5, x1 - w * .3), R.uniform(ylo, yhi), w, h * R.uniform(.6, 1.3))
    a.path(d, c, op=op)


def stars(a, R, layers, x0, x1, y0, y1, fall=1.5, skip=lambda x, y: False):
    """layers: (color, how many, size, opacity). Fewer stars near the horizon."""
    for c, k, sw, op in layers:
        d = ''
        for _ in range(k):
            x, y = R.uniform(x0, x1), y0 + (y1 - y0) * R.random() ** fall
            if not skip(x, y):
                d += f'M{n(x)} {n(y)}h.01'
        a.path(d, stroke=c, sw=sw, op=op, extra=ROUND)


def sparks(a, pts, c, op=.95):
    d = ''
    for x, y, r in pts:
        d += (f'M{n(x - r)} {n(y)}Q{n(x)} {n(y)} {n(x)} {n(y - r)}Q{n(x)} {n(y)} {n(x + r)} {n(y)}'
              f'Q{n(x)} {n(y)} {n(x)} {n(y + r)}Q{n(x)} {n(y)} {n(x - r)} {n(y)}z')
    a.path(d, c, op=op)


def ticks(cx, cy, r0, r1, k, off=0, skip=lambda i: False):
    d = ''
    for i in range(k):
        if not skip(i):
            t = 2 * math.pi * (i + off) / k
            d += f'M{n(cx + r0 * math.cos(t))} {n(cy + r0 * math.sin(t))}L{n(cx + r1 * math.cos(t))} {n(cy + r1 * math.sin(t))}'
    return d


def arc(cx, cy, r, a0, a1):
    p, q = math.radians(a0), math.radians(a1)
    big = 1 if a1 - a0 > 180 else 0
    return f'M{n(cx + r * math.cos(p))} {n(cy + r * math.sin(p))}A{n(r)} {n(r)} 0 {big} 1 {n(cx + r * math.cos(q))} {n(cy + r * math.sin(q))}'


def puffs(R, cx, cy, k, sx, sy, lo, hi):
    """A cluster of round shapes, for dust, bushes and leaves."""
    d = ''
    for _ in range(k):
        q = R.uniform(lo, hi)
        x, y = cx + max(-1.8, min(1.8, R.gauss(0, 1))) * sx, cy + max(-1.8, min(1.8, R.gauss(0, 1))) * sy
        d += f'M{n(x - q)} {n(y)}a{n(q)} {n(q)} 0 1 1 {n(2 * q)} 0a{n(q)} {n(q)} 0 1 1 {n(-2 * q)} 0z'
    return d
