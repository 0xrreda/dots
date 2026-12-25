"""Edgerunners: two people on a roof, and a rocket on its way to the moon."""
import math
import random

from cbrpnkd import FONT, buildings, car, sign, skyline
from lib import (
    ROUND,
    Art,
    arc,
    box,
    n,
    poly,
    puffs,
    smooth,
    sparks,
    stars,
    strata,
    ticks,
)

MINT, DEEP, YELLOW, CREAM, PINK, RED = '#4be8d2', '#2fb3a6', '#f7ee4b', '#fdfbd8', '#ff86cf', '#ff5277'
ORANGE, BLUE, LILAC, INK, NIGHT = '#ff9d5c', '#66c7ff', '#b9a4ff', '#14102b', '#0a0817'
WINDOWS = (YELLOW, YELLOW, CREAM, PINK, PINK, ORANGE, MINT)


def paint(a):
    a.rad('g', [(0, '#ffe9b0', .6), (.3, PINK, .3), (.65, '#8a4fd0', .12), (1, '#8a4fd0', 0)])
    a.rad('m', [(0, '#fffef4'), (.5, '#fdf6c4'), (.82, '#ffd9a6'), (1, '#ff9fb4')], " cx='.38' cy='.34' r='.74'")
    a.lin('h', [(0, '#ff7fb8', 0), (1, '#ff7fb8', .34)])
    for id, c in (('l', CREAM), ('r', RED), ('p', PINK), ('i', MINT), ('y', YELLOW)):
        a.rad(id, [(0, c, .75), (.4, c, .22), (1, c, 0)])
    for id, c in (('t1', MINT), ('t2', PINK), ('t3', YELLOW)):
        a.lin(id, [(0, c, 0), (1, c, .95)], x2=1, y2=0)
        a.lin(id + 'b', [(0, c, .95), (1, c, 0)], x2=1, y2=0)


def blob(x, y, w, h, seed):
    """A round shape with a wavy edge."""
    R = random.Random(seed)
    pts = []
    for i in range(11):
        t, q = 2 * math.pi * i / 11, R.uniform(.72, 1.16)
        pts.append((x + w * q * math.cos(t), y + h * q * math.sin(t)))
    return smooth([*pts, pts[0]], t=1) + 'z'


def moon(a, x, y, r, id='moon'):
    k = r / 58
    a.circle(x, y, r * 2.9, 'url(#g)')
    a.circle(x, y, r, 'url(#m)')
    a.defs(f"<clipPath id='{id}'><circle cx='{n(x)}' cy='{n(y)}' r='{n(r)}'/></clipPath>")
    a.add(f"<g clip-path='url(#{id})'>")
    seas = ((-20, -27, 17, 9, 1), (-34, -4, 9, 14, 2), (19, -16, 14, 8, 3), (31, -3, 7, 6, 4), (12, 17, 11, 5, 5), (-25, 19, 8, 4, 6), (4, -44, 6, 3, 7))
    for c, op, few in (('#f0b48e', .36, 1), ('#e08ba0', .24, .58)):
        a.path(''.join(blob(x + u * k, y + v * k, w * k * few, h * k * few, seed) for u, v, w, h, seed in seas), c, op=op)
    for u, v, q in ((-3, -6, 4.6), (34, -26, 3.4), (-44, -18, 2.6), (38, 14, 4), (-14, 20, 3.2), (2, 4, 1.8), (26, 28, 2.6), (-8, -46, 2.8), (44, -6, 2)):
        a.circle(x + u * k, y + v * k, q * k, '#eba889', op=.3)
        a.path(arc(x + u * k, y + v * k, q * k, 20, 170), stroke='#fffbe6', sw=n(.7 * k), op=.85)
        a.path(arc(x + u * k, y + v * k, q * k, 200, 350), stroke='#c9728c', sw=n(.6 * k), op=.5)
    a.add('</g>')


def rings(a, x, y, r, k=1):
    a.path(arc(x, y, r * 1.12, 166, 262) + arc(x, y, r * 1.12, 292, 374), stroke=MINT, sw=n(.8 * k), op=.9)
    a.path(arc(x, y, r * 1.12, 268, 286), stroke=YELLOW, sw=n(1.5 * k), op=.95)
    a.path(ticks(x, y, r * 1.18, r * 1.215, 144), stroke=MINT, sw=n(.45 * k), op=.4)
    a.path(ticks(x, y, r * 1.18, r * 1.25, 12), stroke=MINT, sw=n(.6 * k), op=.7)
    a.circle(x, y, r * 1.42, stroke=LILAC, sw=n(.45 * k), op=.28)
    a.circle(x, y, r * 1.8, stroke=LILAC, sw=n(.4 * k), op=.16)


def koi(a, x, y, k=1, turn=0, bend=1, id='k'):
    """A hologram fish, seen from above."""
    at = lambda t: ((t - .5) * 60, bend * 5.6 * math.sin(t * 5.4 - .5) * (.35 + t))
    wide = lambda t: 7.4 * math.sqrt(1 - (1 - t / .24) ** 2) if t < .24 else 7.4 * (1 - .86 * ((t - .24) / .76) ** 1.5)
    side = []
    for s in (1, -1):
        pts = []
        for t in (0, .006, .025, .06, .11, .17, .24, .33, .43, .53, .63, .73, .83, .92, 1):
            (px, py), (qx, qy) = at(t), at(t + .01)
            u = math.hypot(qx - px, qy - py)
            pts.append((px - (qy - py) / u * s * wide(t), py + (qx - px) / u * s * wide(t)))
        side.append(pts)
    body = smooth(side[0] + side[1][::-1] + side[0][:1])
    a.lin('b' + id, [(0, '#e9fffb', .95), (.35, MINT, .78), (.75, BLUE, .6), (1, PINK, .75)], x2=1, y2=0)
    a.lin('f' + id, [(0, PINK, .75), (1, PINK, .12)], x2=1, y2=0)
    a.defs(f"<clipPath id='c{id}'><path d='{body}'/></clipPath>")
    a.add(f"<g transform='translate({n(x)} {n(y)}) rotate({turn}) scale({k:g})'>")
    a.add("<ellipse rx='50' ry='22' fill='url(#i)' opacity='.34'/>")

    def fin(px, py, s, m, sw):
        at = lambda u, v: f'{n(px + u * m)} {n(py + s * v * m)}'
        a.path(f'M{at(0, 0)}C{at(3, 6.4)} {at(8, 11.4)} {at(17, 12.4)}C{at(16.4, 6.4)} {at(13, 1.4)} {at(8, -.6)}z', f'url(#f{id})', stroke=PINK, sw=sw)
        a.path(''.join(f'M{at(5, 1.4)}Q{at(u * .62, v * .8)} {at(u, v)}' for u, v in ((11, 9.4), (14.4, 10.4), (15.2, 7.4), (13.4, 3.8))), stroke=PINK, sw=sw * .5, op=.7)

    tx, ty = at(1)
    for s in (1, -1):       # tail, side fins, belly fins
        a.path(f'M{n(tx - 3)} {n(ty)}C{n(tx + 4)} {n(ty + s * 1)} {n(tx + 7)} {n(ty + s * 9)} {n(tx + 25)} {n(ty + s * 9 + bend * 5)}C{n(tx + 19)} {n(ty + s * 6 + bend * 3)} {n(tx + 15)} {n(ty + s * 2 + bend * 2)} {n(tx + 11)} {n(ty + bend * 1)}z', f'url(#f{id})', stroke=PINK, sw=.5)
        a.path(''.join(f'M{n(tx)} {n(ty)}Q{n(tx + 7)} {n(ty + s * v * .3)} {n(tx + u)} {n(ty + s * v + bend * w)}' for u, v, w in ((21, 8, 4.2), (17.6, 5.4, 2.8), (13.6, 2.6, 1.6))), stroke=PINK, sw=.25, op=.7)
        fin(at(.27)[0], at(.27)[1] + s * 5.6, s, 1, .5)
        fin(at(.6)[0], at(.6)[1] + s * 4.4, s, .62, .4)
    a.path(body, f'url(#b{id})', stroke='#e9fffb', sw=.6)
    a.add(f"<g clip-path='url(#c{id})'>")
    if k > 1.5:
        d = ''
        for i in range(24):     # scales
            for v in range(-4, 5):
                px, py = at(.2 + i * .034)
                q = 1.7 * wide(.2 + i * .034) / 7.4
                d += f'M{n(px)} {n(py + (v + .5 * (i % 2)) * 2 * q - q)}q{n(-1.5 * q)} {n(q)} 0 {n(2 * q)}'
        a.path(d, stroke='#e9fffb', sw=.22, op=.55)
    for i, (t, u, w, h) in enumerate(((.12, 1.4, 4.4, 2.4), (.2, -2.6, 3.4, 2.2), (.36, 2.2, 6.6, 3.4), (.47, -2.8, 6, 2.6), (.64, 1, 5.6, 2.6), (.78, -.6, 4, 1.8), (.92, .4, 3, 1.4))):
        px, py = at(t)
        a.path(blob(px, py + u, w, h, i + 3), RED if t < .5 else PINK, op=.8)
    pitch = 1.5 / max(1, k * .72)
    a.path(''.join(f'M-40 {n(v * pitch)}h80' for v in range(-int(24 / pitch), int(24 / pitch))), stroke=INK, sw=n(pitch * .28), op=.5)
    a.add('</g>')
    for s in (1, -1):
        px, py = at(.05)
        a.path(f'M{n(px - 1)} {n(py + s * 2.2)}q-4 {n(s * 1)} -6 {n(s * 4)}', stroke='#e9fffb', sw=.45, extra=ROUND)
        a.circle(px + 3.4, py + s * 4, .85, INK)
    a.add('</g>')


def rocket(a, pts, k=1):
    """Its trail follows the points; it is thin and bright at the end."""
    for wide, c, op in ((7.5, PINK, .1), (4.4, PINK, .2), (2.4, ORANGE, .5), (1.1, CREAM, .95)):
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            (px, py), (qx, qy) = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
            u = math.hypot(qx - px, qy - py)
            w = wide * k * (1 - .8 * i / (len(pts) - 1))
            left.append((x - (qy - py) / u * w, y + (qx - px) / u * w))
            right.append((x + (qy - py) / u * w, y - (qx - px) / u * w))
        a.path(smooth(left) + 'L' + smooth(right[::-1])[1:] + 'z', c, op=op)
    (px, py), (x, y) = pts[-2:]
    turn = math.degrees(math.atan2(y - py, x - px))
    a.circle(x, y, 9 * k, 'url(#l)')
    a.add(f"<g transform='translate({n(x)} {n(y)}) rotate({n(turn)}) scale({k:g})'>")
    a.path('M-3 -1.3H1.6Q4.6 -1 5.6 0Q4.6 1 1.6 1.3H-3z', '#ffffff')
    a.path('M-3 -1.3L-4.6 -2.7V-.6zM-3 1.3L-4.6 2.7V.6z', RED)
    a.add('</g>')


RIM = '#fffbe0'


def clothes(a):
    a.lin('jk', [(0, '#fff36b'), (.45, '#eccb35'), (1, '#b9792c')])
    a.lin('sl', [(0, '#f7dd45'), (1, '#a96a2a')])
    a.lin('hr', [(0, '#ffffff'), (.35, '#dccbff'), (.68, PINK), (1, '#7af0df')])
    a.lin('dk', [(0, '#4a3b8c'), (1, '#1b1542')])


def him(a):
    """From behind, down to the belt: a yellow jacket with a high collar."""
    a.path('M-6.3 -13.3C-9 -11.8 -10.4 -6 -10.8 -.4L-7 .5C-6.8 -4 -6 -7 -5.2 -9z', 'url(#sl)', stroke=RIM, sw=.28)
    a.path('M6.3 -13.3C8.6 -11.8 9.6 -6 9.8 -.4L6.4 .5C6.4 -4 6 -7 5.2 -9z', 'url(#sl)')
    a.path('M-6.5 .6C-7.1 -4 -7.5 -9 -6.7 -12.7C-6 -15 -3.8 -15.6 -2.8 -16.6H2.8C3.8 -15.6 6 -15 6.7 -12.7C7.5 -9 7.1 -4 6.5 .6z', 'url(#jk)', stroke=RIM, sw=.28)
    a.path('M-7 -7.6C-3 -6.7 3 -6.7 7 -7.6V-6.2C3 -5.3 -3 -5.3 -7 -6.2z', RIM)
    a.path('M-6.9 -5.6C-3 -4.7 3 -4.7 6.9 -5.6V-5C3 -4.1 -3 -4.1 -6.9 -5z', RED)
    a.path('M0 -13.6V-7M-4.6 -13.8L-5.4 -7.4M4.6 -13.8L5.4 -7.4', stroke='#a8782a', sw=.35)
    a.path('M0 -12.4L1.9 -9.2H-1.9z', stroke=DEEP, sw=.55, extra=ROUND)
    a.path('M-2.6 -21H2.6V-16H-2.6z', '#a8654f')
    a.add("<ellipse cx='-3.75' cy='-22.2' rx='.8' ry='1.2' fill='#d08a6c'/><ellipse cx='3.75' cy='-22.2' rx='.8' ry='1.2' fill='#a8654f'/>")
    a.path('M-3.7 -23.6C-3.8 -20.4 -2.4 -18.6 0 -18.6C2.4 -18.6 3.8 -20.4 3.7 -23.6C3.7 -26.6 2 -27.6 0 -27.6C-2 -27.6 -3.7 -26.6 -3.7 -23.6z', '#4d2d3d')
    hair = 'M-4 -23.2C-5 -25.8 -4.7 -28.2 -3.3 -29.6L-2.7 -28.3L-1.3 -31L-.3 -29.1L1.5 -31.4L2.2 -29.4L4.2 -30.2L3.9 -28.2C5 -26.6 4.7 -24.8 4 -23.2'
    a.path(hair + 'L3 -24.2L2.2 -22.6L1.1 -23.9L0 -22.2L-1.1 -23.9L-2.2 -22.6L-3 -24.2z', '#2a1730')
    a.path(hair, stroke='#ffd9a6', sw=.3, extra=ROUND)
    a.path('M-4.5 -14.6C-4.8 -17 -4.6 -18.9 -4.1 -20.2C-2 -19.4 2 -19.4 4.1 -20.2C4.6 -18.9 4.8 -17 4.5 -14.6C2 -13.4 -2 -13.4 -4.5 -14.6z', '#f4dc3f', stroke=RIM, sw=.28)
    a.path('M-4 -19.7C-2 -18.9 2 -18.9 4 -19.7', stroke=MINT, sw=.55)


def bob(a):
    """Her hair: short and white, with pink and mint ends."""
    a.path('M0 -27.3C-4.1 -27.3 -5.9 -24.2 -5.8 -20.6C-5.8 -18 -6 -16 -6.5 -14.2L-4.8 -15L-4.1 -13.5L-2.6 -14.7L-1.4 -13.2L.1 -14.6L1.6 -13.2L2.8 -14.7L4.3 -13.5L4.9 -15L6.6 -14.2C6 -16 5.8 -18 5.8 -20.6C5.9 -24.2 4.1 -27.3 0 -27.3z', 'url(#hr)', stroke='#8b5fbf', sw=.3)
    a.path('M1.2 -25.8C-1.6 -23.6 -3.2 -19.6 -3.6 -16.4M1.6 -25.4C1 -22.6 .2 -19.4 .2 -16.8M2 -25.6C3.6 -23.4 4 -20 3.9 -17.2M-2.6 -26C-4 -24.6 -4.6 -22.8 -4.7 -21', stroke='#9a78d8', sw=.28, op=.7, extra=ROUND)


def pair(a, x, y, k=1):
    """The two of them from behind, sitting on the edge. She leans on him."""
    clothes(a)
    a.add(f"<g transform='translate({n(x)} {n(y)}) scale({k:g})'><g transform='translate(-7.2 0) rotate(2)'>")
    him(a)
    a.add("</g><g transform='translate(7.4 0) rotate(-9)'>")
    a.path('M-4.4 -12.4C-6.4 -10.4 -7 -5 -6.4 -.2L-4.2 .4C-4.4 -4 -4 -7 -3.4 -9zM4.4 -12.4C6.6 -10.4 7.8 -5 8.2 .6L5.8 1.2C5.4 -4 4.6 -7 3.6 -9z', 'url(#dk)', stroke='#ffc4e4', sw=.25)
    a.path('M-4.2 .6C-4 -3 -3.4 -5 -3.9 -7.4C-4.5 -9.6 -5 -10.8 -4.6 -12.2C-3.6 -13.8 -1.8 -14 -1.2 -15H1.2C1.8 -14 3.6 -13.8 4.6 -12.2C5 -10.8 4.5 -9.6 3.9 -7.4C3.4 -5 4.2 -3 4.8 1.2z', 'url(#dk)', stroke='#ffc4e4', sw=.25)
    a.path('M-4.2 -7.9C-1.6 -7.3 1.6 -7.3 4.2 -7.9', stroke=MINT, sw=.6)
    a.path('M-3.9 -6.6C-1.6 -6 1.6 -6 3.9 -6.6', stroke=PINK, sw=.45)
    bob(a)
    a.add('</g>')
    a.add("<ellipse cx='1.6' cy='.1' rx='1.5' ry='.8' fill='#c98468'/><ellipse cx='.9' cy='-.3' rx='1.2' ry='.7' fill='#f6d3c4'/><ellipse cx='-17.6' cy='.2' rx='1.6' ry='.8' fill='#c98468'/>")
    a.add('</g>')


def cat(a, x, y, k=1):
    a.add(f"<g transform='translate({n(x)} {n(y)}) scale({k:g})'>")
    a.path('M-2.8 .3C-3.6 -3 -2.6 -5.4 -1.8 -6.4C-2.4 -7.6 -2.3 -8.8 -2.1 -10.2L-.9 -9.2H.9L2.1 -10.2C2.3 -8.8 2.4 -7.6 1.8 -6.4C2.6 -5.4 3.6 -3 2.8 .3z', '#120d2a', stroke='#ffd9ec', sw=.3)
    a.path('M2.2 -.2C4.6 .6 5 3.4 3.8 5.4C3.2 6.6 4 7.8 5 7.4', stroke='#120d2a', sw=1.1, extra=ROUND)
    a.add('</g>')


def vending(a, x, y, k=1):
    """A drinks machine that lights up its corner of the roof."""
    a.circle(x + 5 * k, y - 9 * k, 24 * k, 'url(#i)', op=.55)
    a.add(f"<g transform='translate({n(x)} {n(y)}) scale({k:g})'>")
    a.path(box(0, -18, 10.5, 0), '#123a4a', stroke=MINT, sw=.5)
    a.path(box(1, -14.6, 7.4, -4.6), '#d8fff8')
    a.path(box(1, -17.2, 9.6, -15.6), RED)
    for row in range(3):
        for i, c in enumerate((RED, YELLOW, BLUE, PINK, ORANGE)):
            if (row * 2 + i) % 6:
                a.path(box(1.5 + i * 1.16, -13.8 + row * 3.1, 2.3 + i * 1.16, -12.1 + row * 3.1), c)
    a.path('M1 -11.6h6.4M1 -8.5h6.4M1 -5.4h6.4', stroke='#123a4a', sw=.35)
    a.path(box(1.2, -3.2, 7.2, -1.2), '#0a0817')
    a.path(box(8.2, -13.6, 9.6, -11), YELLOW)
    a.path('M8.9 -9.6v3', stroke=CREAM, sw=.5)
    a.add('</g>')


def fan(a, x, y, s):
    """The outdoor part of an air conditioner."""
    a.path(box(x, y - .72 * s, x + s, y), '#241b52', stroke='#4a3a96', sw=.35)
    a.circle(x + .4 * s, y - .36 * s, .27 * s, '#120d2a', stroke='#6a55c0', sw=.3)
    a.path(f'M{n(x + .4 * s)} {n(y - .36 * s)}l{n(.2 * s)} {n(-.1 * s)}M{n(x + .4 * s)} {n(y - .36 * s)}l{n(-.02 * s)} {n(.22 * s)}M{n(x + .4 * s)} {n(y - .36 * s)}l{n(-.18 * s)} {n(-.12 * s)}', stroke='#6a55c0', sw=.45)
    a.path(f'M{n(x + .76 * s)} {n(y - .56 * s)}h{n(.16 * s)}M{n(x + .76 * s)} {n(y - .4 * s)}h{n(.16 * s)}', stroke='#6a55c0', sw=.3)


def tower(a, x, w, top, base, fill, light, kind):
    """One of the landmarks."""
    if kind == 'slab':          # a round top and a lit slot
        a.path(f'M{n(x)} {n(base)}V{n(top + w * .5)}Q{n(x)} {n(top)} {n(x + w * .5)} {n(top)}T{n(x + w)} {n(top + w * .5)}V{n(base)}z', fill, stroke=light, sw=.35)
        a.path(box(x + w * .44, top + w * .5, x + w * .56, base), light, op=.85)
        a.path(''.join(f'M{n(x + 1.4)} {n(y)}H{n(x + w * .38)}M{n(x + w * .62)} {n(y)}H{n(x + w - 1.4)}' for y in [top + w * .7 + i * 3.4 for i in range(int((base - top) / 3.4))]), stroke=PINK, sw=.6, op=.55)
    elif kind == 'mega':        # floors and floors
        s = w * .16
        a.path(poly([(x, base), (x, top + 16), (x + s, top + 16), (x + s, top + 5), (x + 2 * s, top + 5), (x + 2 * s, top), (x + w - 2 * s, top), (x + w - 2 * s, top + 5), (x + w - s, top + 5), (x + w - s, top + 16), (x + w, top + 16), (x + w, base)]), fill, stroke=light, sw=.35)
        y, i = top + 8, 0
        while y < base:
            e = s if y < top + 16 else 0
            a.path(f'M{n(x + e + 1.6)} {n(y)}H{n(x + w - e - 1.6)}', stroke=(YELLOW, ORANGE, PINK)[i % 3], sw=.8, op=.75, extra=f" stroke-dasharray='{(3.2, 5, 2.2)[i % 3]} {(1.2, 1.8, 2.6)[i % 3]}' stroke-dashoffset='{i * 1.7:.1f}'")
            y, i = y + 3.3, i + 1
    else:                       # a needle
        a.path(poly([(x, base), (x + w * .24, top + 26), (x + w * .4, top + 14), (x + w * .5, top), (x + w * .6, top + 14), (x + w * .76, top + 26), (x + w, base)]), fill, stroke=light, sw=.35)
        a.path(f'M{n(x + w * .5)} {n(top + 14)}V{n(base)}', stroke=light, sw=.7, op=.9)
        a.circle(x + w * .5, top, 5, 'url(#r)')
        a.circle(x + w * .5, top, .9, RED)


def wheel(a, x, y, r, k=1):
    """The big wheel at the coast."""
    a.circle(x, y, r * 1.7, 'url(#p)', op=.5)
    a.path(ticks(x, y, 0, r, 16), stroke=LILAC, sw=n(.3 * k), op=.7)
    a.circle(x, y, r, stroke=PINK, sw=n(.8 * k))
    a.circle(x, y, r * .72, stroke=MINT, sw=n(.45 * k), op=.9)
    a.path(ticks(x, y, r * 1.08, r * 1.085, 16), stroke=YELLOW, sw=n(1.5 * k), extra=ROUND)
    a.path(f'M{n(x)} {n(y)}L{n(x - r * .6)} {n(y + r * 1.35)}M{n(x)} {n(y)}L{n(x + r * .6)} {n(y + r * 1.35)}', stroke='#6a4fb8', sw=n(1 * k))


def page():
    R, a = random.Random(2077), Art()
    x0, x1, y0, y1, MX, MY, MR = -60, 364, -120, 110, 262, -16, 57
    paint(a)
    a.lin('s', [(0, '#0b0819'), (.26, INK), (.5, '#2b1c58'), (.68, '#5a2f86'), (.83, '#a84c9d'), (.94, '#f27fae'), (1, '#ffb38f')], 0, y0, 0, 76, True)
    a.path(box(x0, y0, x1, y1), 'url(#s)')
    away = lambda x, y: math.hypot(x - MX, y - MY) < 66
    stars(a, R, ((CREAM, 130, .7, .6), (LILAC, 80, .6, .6), (PINK, 50, .7, .7), (MINT, 40, .7, .7), (CREAM, 34, 1.15, .9)), x0, x1, y0, 24, 1.3, away)
    sparks(a, ((-34, -98, 3.4), (22, -106, 2.4), (112, -92, 3), (206, -104, 2.6), (340, -96, 3.2), (-14, -72, 2), (334, -52, 2.2)), CREAM)
    strata(a, R, 16, x0, x1, 4, 50, '#ffc1d8', .2, 40, 130, 1.8)
    strata(a, R, 12, x0, x1, -34, 20, '#8a5fd0', .22, 40, 120, 1.6)
    moon(a, MX, MY, MR)
    rings(a, MX, MY, MR)
    strata(a, R, 5, 200, 320, -4, 26, '#c76fa8', .4, 34, 70, 1.5)

    tall = lambda x, c, w: math.exp(-((x - c) / w) ** 2)
    env = lambda lo, left, right: lambda x: lo + left * tall(x, -14, 56) + right * tall(x, 352, 40)
    city = lambda *args, **more: buildings(a, R, *args, colors=WINDOWS, pole=LILAC, lamp=RED, **more)
    city(skyline(R, x0, x1, 92, env(38, 56, 60), 9, 20, 6), 92, '#7a4aa6', None, None, 0, 1, 1)
    a.path(box(x0, 20, x1, 92), 'url(#h)')
    wheel(a, 142, 51, 13)
    # the start, behind the houses
    a.circle(70, 58, 46, 'url(#p)', op=.8)
    rocket(a, [(70, 72), (70.5, 40), (72, 14), (76, -14), (84, -42), (98, -66), (120, -85), (150, -97)])
    a.path(puffs(R, 70, 64, 30, 14, 4, 3, 7), '#ff9fc0', op=.8)
    a.path(puffs(R, 70, 67, 24, 10, 3, 2, 6), '#ffd9bd', op=.85)
    a.path('M158 -99C178 -103 196 -96 209 -80', stroke=CREAM, sw=.7, op=.8, extra=" stroke-dasharray='.1 3.2' stroke-linecap='round'")
    city(skyline(R, x0, x1, 96, env(33, 62, 74), 9, 18, 4), 96, '#46308a', '#6a4fb8', .3, .4, 3.4, .75, masts=.1, k=.9)
    a.path(box(x0, 30, x1, 96), 'url(#h)', op=.8)
    tower(a, 88, 20, 17, 100, '#3a2878', MINT, 'slab')
    tower(a, 44, 13, -44, 100, '#38276f', MINT, 'needle')
    tower(a, -32, 40, -42, 100, '#35256b', PINK, 'mega')
    koi(a, 6, -58, .92, -14)
    city(skyline(R, x0, x1, 104, env(34, 48, 88), 11, 21, 1), 104, '#281c5a', '#5a45a8', .4, .95, 3, .9, masts=.26, k=1.05)
    a.path(box(x0, 50, x1, 104), 'url(#h)', op=.45)
    car(a, 28, -4, 40, 't2')
    car(a, 118, 21, 34, 't1')
    car(a, -20, 6, 34, 't3', left=True)
    car(a, 176, -38, 30, 't1', left=True)
    car(a, 190, 30, 34, 't2', left=True)

    near = skyline(R, x0, 236, 116, lambda x: 47 + 20 * tall(x, -46, 34) + 7 * tall(x, 70, 30), 15, 26, 1)
    city(near, 116, '#170f3a', DEEP, .45, 1.1, 3.3, 1, masts=.3, k=1.1)
    used = set()
    for at, word, c in ((-42, '電脳', PINK), (-12, '夢', YELLOW), (32, '月へ', MINT), (84, '義体', RED), (128, '夜', PINK)):
        x, _, y, _ = min((b for b in near if abs(b[0] + b[1] / 2 - at) < 24 and b[0] not in used), key=lambda b: abs(b[0] + b[1] / 2 - at))
        used.add(x)
        a.circle(x + 7, y + 11, 17, 'url(#l)', op=.16)
        sign(a, x + 3, y + 4, word, c, 1.05, dark='#0e0a24', back=NIGHT)
    # traffic
    road = lambda dy: smooth([(x0, 102 + dy), (-10, 99 + dy), (50, 101 + dy), (112, 97 + dy), (176, 100 + dy), (240, 96 + dy)])
    a.path(road(1), stroke='#0e0a26', sw=7.5)
    a.path(road(-2.4), stroke='#6a4fb8', sw=.5)
    for dy, c, dash in ((-.9, CREAM, '7 3 2 4'), (0, YELLOW, '3 5 9 6'), (1.9, RED, '5 4 11 5'), (2.8, PINK, '2 6 6 4')):
        a.path(road(dy), stroke=c, sw=.75, op=.95, extra=f" stroke-dasharray='{dash}' stroke-linecap='round'")
    front = skyline(R, x0, 236, 118, lambda x: 13 + 5 * tall(x, 20, 40), 18, 34, 0)
    a.path(''.join(poly([(x, 118)] + top + [(x + w, 118)]) for x, w, y, top in front), '#0c0820', stroke='#3a2a7a', sw=.35)

    roof(a, R)
    a.lin('fy', [(0, NIGHT, 0), (1, NIGHT, .6)])
    a.path(box(x0, 92, x1, y1), 'url(#fy)')
    return a.svg(1920, 1080, '-49 -118 400 225')


def roof(a, R):
    """The house in front, with everything on it."""
    Y = 39
    # behind the edge: machine, tank, antennas
    a.path(f'M331 {Y}V-42M327 -30h8M328.4 -22h5.2M325.6 -12h10.8', stroke='#1a1240', sw=1.1)
    a.path(f'M331 {Y}V-42', stroke=LILAC, sw=.3, op=.7)
    a.circle(331, -42, 6, 'url(#r)')
    a.circle(331, -42, 1, RED)
    a.path('M331 -30C312 -6 300 20 288 38M331 -22C346 -8 356 0 364 4M331 -12C346 2 356 10 364 14', stroke='#1a1240', sw=.45)
    a.path(box(337, 8, 358, 28), '#1c1446', stroke='#4a3a96', sw=.4)
    a.path('M337 13h21M337 18h21M337 23h21', stroke='#4a3a96', sw=.35)
    a.path(poly([(335.6, 8), (347.5, 1.5), (359.4, 8)]), '#241b52', stroke='#6a55c0', sw=.4)
    a.path(f'M339 28V{Y}M356 28V{Y}M339 28L356 {Y}', stroke='#1c1446', sw=1.2)
    vending(a, 312, Y, .98)
    fan(a, 297, Y, 11)
    # the wall
    a.lin('wl', [(0, '#1d1448'), (.4, '#130d30'), (1, '#0b0820')], 0, Y, 0, 110, True)
    a.path(poly([(222, 112), (222, Y + 1), (364, Y + 1), (364, 112)]), 'url(#wl)')
    a.path(box(217, Y, 364, Y + 4.2), '#33266e')
    a.path(f'M217 {Y}H364', stroke='#ffd0e2', sw=.7)
    a.path(f'M217 {Y + 4.2}H364', stroke='#0b0820', sw=.8)
    a.path(f'M222 {Y + 5}V112', stroke=DEEP, sw=.45)
    a.path(''.join(f'M{x} {Y + 4.6}V112' for x in (238, 318, 343)), stroke='#2a1f5c', sw=1)
    for x, y, c, lit in ((325, 52, YELLOW, 1), (325, 70, '#1d1550', 0), (325, 88, PINK, 1), (349, 52, '#1d1550', 0), (349, 70, ORANGE, 1), (349, 88, '#1d1550', 0), (226, 56, ORANGE, 1), (226, 74, '#1d1550', 0), (226, 92, YELLOW, 1)):
        a.path(box(x, y, x + 9, y + 11), c, stroke='#4a3a96', sw=.45, op=.92 if lit else 1)
        a.path(f'M{x + 4.5} {y}v11M{x} {y + 4}h9', stroke='#1a1240', sw=.5)
        if lit:
            a.circle(x + 4.5, y + 5, 13, 'url(#l)', op=.22)
    fan(a, 325, 86, 9.5)
    fan(a, 348, 86, 10)
    # the billboard
    a.circle(278, 74, 62, 'url(#y)', op=.24)
    a.path('M252 57V50M304 57V50M262 57V50M294 57V50', stroke='#2a1f5c', sw=1)
    a.path(box(243, 56, 313, 92), '#0b0820', stroke='#4a3a96', sw=.8)
    a.path(box(244.4, 57.4, 311.6, 90.6), YELLOW)
    a.path(poly([(244.4, 90.6), (244.4, 80), (266, 57.4), (277, 57.4), (245, 90.6)]), '#ffffff', op=.28)
    for dx, c in ((-.9, DEEP), (.9, RED), (0, NIGHT)):
        a.add(f"<text x='{247.6 + dx}' y='80.4' font-size='20.4' font-weight='900' font-family='{FONT}' fill='{c}'>エッジ</text>")
    a.path(box(247, 69.4, 311.6, 70.6), YELLOW)
    a.path('M248 85.6H284' , stroke=NIGHT, sw=.9)
    a.path(''.join(f'M{n(288 + i * 1.32)} 83v5' for i in range(15) if i not in (3, 7, 8, 12)), stroke=NIGHT, sw=.62)
    a.path(box(300.6, 60, 308.6, 62.6), RED)
    # the sign on the corner
    a.circle(229, 66, 26, 'url(#p)', op=.4)
    cat(a, 288, Y, .95)
    pair(a, 260, Y + .3, 1.02)


def strip():
    R, a = random.Random(2088), Art()
    W, HZ = 1920, 50
    paint(a)
    a.lin('s', [(0, '#120e28'), (.3, '#24184c'), (.6, '#5a2f86'), (.84, '#b8559f'), (1, '#ff9fa8')], 0, 10, 0, HZ, True)
    a.path(box(0, 0, W, 200), 'url(#s)')
    stars(a, R, ((CREAM, 110, .9, .7), (PINK, 60, .9, .7), (MINT, 50, .9, .7)), 0, W, 12, 32, 1, lambda x, y: math.hypot(x - 1702, y - 35) < 24)
    moon(a, 1702, 35, 16.5)
    a.path(arc(1702, 35, 19.6, 150, 262) + arc(1702, 35, 19.6, 292, 392), stroke=MINT, sw=1, op=.9)
    a.path(arc(1702, 35, 19.6, 268, 286), stroke=YELLOW, sw=1.6)
    env = lambda x: 9 + 12 * math.exp(-((x - 860) / 90) ** 2) + 13 * math.exp(-((x - 1800) / 56) ** 2) + 8 * math.exp(-((x - 1500) / 90) ** 2) + 6 * math.exp(-((x - 300) / 190) ** 2)
    city = lambda *args, **more: buildings(a, R, *args, colors=WINDOWS, pole=LILAC, lamp=RED, **more)
    city(skyline(R, 0, W, HZ, lambda x: env(x) * 1.25, 9, 22, 10), HZ, '#6a3f98', None, None, 0, 1, 1)
    a.path(box(0, 30, W, HZ), 'url(#h)')
    wheel(a, 1096, 38, 11, 1.3)
    a.circle(1236, 46, 34, 'url(#p)', op=.8)
    rocket(a, [(1236, 52), (1240, 42), (1252, 32), (1274, 25), (1306, 21), (1350, 19)], .62)
    koi(a, 1560, 27, .5, -8, id='q')
    for x, y, t, c, left in ((560, 25, 46, 't2', False), (742, 22, 40, 't1', False), (1010, 26, 44, 't3', True), (1460, 24, 44, 't1', False), (1862, 21, 30, 't2', True), (190, 24, 40, 't1', False)):
        car(a, x, y, t, c, .85, left)
    city(skyline(R, 0, W, HZ, lambda x: env(x) * 1.08, 8, 18, 5), HZ, '#2c1e60', '#6a4fb8', .6, .9, 3.4, 1, masts=.16, k=.55)
    a.path(box(0, HZ - .5, W, 200), '#1a123e')
    near = skyline(R, 0, W, HZ + 30, lambda x: 30 + env(x) * .5, 10, 24, 2)
    city(near, HZ + 30, '#130d30', DEEP, .7, 1, 3.8, 1.15, masts=.14, k=.55)
    for at, c in ((230, MINT), (420, PINK), (640, YELLOW), (822, RED), (890, MINT), (1130, YELLOW), (1330, PINK), (1500, RED), (1604, YELLOW), (1776, MINT), (1816, PINK)):
        x, _, y, _ = min(near, key=lambda b: abs(b[0] + b[1] / 2 - at))
        a.path(box(x + 2.5, y + 2.4, x + 5.5, y + 9.4), '#0e0a24', stroke=c, sw=.9)
        a.path(f'M{n(x + 4)} {n(y + 4)}v1.4M{n(x + 4)} {n(y + 6.6)}v1.4', stroke=c, sw=1.1)
    a.path(box(1676, 45, 1728, 82), '#130d30', stroke=DEEP, sw=.7)
    a.path(''.join(f'M{x} {y}v1.7' for x in range(1682, 1726, 6) for y in (51, 56, 61) if R.random() < .5), stroke=YELLOW, sw=1.2)
    pair(a, 1700, 45.3, .5)
    return a.svg(W, 200, f'0 0 {W} 200')


if __name__ == '__main__':
    print(page())
