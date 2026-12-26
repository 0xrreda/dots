"""Draws the browser themes into the folders next to this one.

    python3 browser/draw/make.py [theme ...]

Needs resvg, Pillow and the font Noto Sans CJK JP. One wide drawing runs through the whole top of the window:
  frame            behind the tabs
  tab_background   the same behind dark glass, for the tabs that are not open
  toolbar          the open tab, and the ground of the scene fading out behind the address bar
new-tab is the big scene on the new tab page.
"""
import importlib
import io
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

REPO = Path(__file__).resolve().parents[2]
# name, and what the icon shows of the big scene: x, y, radius
THEMES = {
    'cbrpnkd': ('C B R P N K D', (256, 8, 52)),
    'dune': ('Dune', (272, -4, 62)),
    'edgerunners': ('Edgerunners', (260, 4, 43)),
    'kintsugi': ('Kintsugi', (256, 8, 38)),
    'navigator': ('Navigator', (256, 21, 45)),
    'oldworld': ('Old World', (256, 10, 48)),
    'pequod': ('Pequod', (253, -9, 49)),
}
# Rows of the wide drawing: the text of the tabs, the line under the open tab, and
# where the ground has faded out. The tabs of Helium end below the line, Brave's
# are 5 pixels taller.
TEXT, LINE, GROUND_END = range(26, 45), 45, 81
EDGE = 4            # these columns are also the border around the page, so keep them plain
DIM = .7            # Brave shows the text of the other tabs at this strength


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def mix(a, b, k):
    return tuple(round(x + (y - x) * k) for x, y in zip(a, b))


def luminance(c):
    f = [v / 255 / 12.92 if v <= 10 else ((v / 255 + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]


def contrast(a, b):
    lo, hi = sorted((luminance(a), luminance(b)))
    return (hi + .05) / (lo + .05)


def draw(svg):
    png = subprocess.run(['resvg', '-', '-c'], input=svg.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert('RGB')


def veil(im, color, strength):
    return Image.blend(im, Image.new('RGB', im.size, color), strength)


def readable(row, text):
    """Is the text clear on 97 of 100 pixels? A star behind a letter is fine."""
    c = sorted(contrast(mix(p, text, DIM), p) for p in row.get_flattened_data())
    return c[len(c) * 3 // 100] >= 4.5


def glass(im, color, text, strength=.3):
    """A dark glass, in every row just strong enough to read the text on it."""
    out = im.copy()
    for y in range(im.height):
        row = im.crop((0, y, im.width, y + 1))
        while y in TEXT and strength < .9 and not readable(veil(row, color, strength).resize((480, 1)), text):
            strength += .01
        out.paste(veil(row, color, strength), (0, y))
    return out


def toolbar(strip, bg, accent):
    cover = Image.new('L', strip.size, 255)
    d = ImageDraw.Draw(cover)
    for y in range(LINE + 2, GROUND_END):
        k = (y - LINE - 2) / (GROUND_END - LINE - 2)
        d.line((EDGE, y, strip.width - EDGE - 1, y), fill=round(255 * (.5 + .5 * k ** .8)))
    # Helium paints a bit of this one below the close button, so leave a gap there.
    d.rectangle((strip.width - 40, LINE + 2, strip.width - EDGE - 1, LINE + 4), fill=0)
    out = strip.copy()
    out.paste(bg, mask=cover)
    d = ImageDraw.Draw(out)
    for i in range(12):     # the light of the line shines on the open tab
        k = 1 if i < 2 else .3 * (1 - (i - 2) / 10) ** 1.6
        d.line((EDGE, LINE + 1 - i, strip.width - EDGE - 1, LINE + 1 - i), fill=mix(bg, accent, k))
    return out


def icon(page, x, y, r):
    k = page.width / 400        # the scenes are 400 units wide and start at -49, -118
    x, y, r = (x + 49) * k, (y + 118) * k, r * k
    out = page.crop([round(v) for v in (x - r, y - r, x + r, y + r)]).resize((512, 512), Image.Resampling.LANCZOS)
    mask = Image.new('L', out.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 511, 511), 115, fill=255)
    out.putalpha(mask)
    return out.resize((128, 128), Image.Resampling.LANCZOS)


def build(id):
    name, spot = THEMES[id]
    palette = (REPO / 'themes' / f'{id}.theme').read_text()
    p = {k: rgb(v) for k, v in re.findall(r'^(\w+)=(#[0-9a-f]{6})$', palette, re.MULTILINE)}
    scene = importlib.import_module(id)
    strip, page = draw(scene.strip()), draw(scene.page())
    dark = p['bg_darker']
    images = {
        'frame': strip,
        'frame_inactive': veil(strip, dark, .5),
        'tab_background': glass(strip, dark, p['fg']),
        'tab_background_inactive': glass(strip, dark, p['fg'], .6),
        'toolbar': toolbar(strip, p['bg'], p['accent']),
        'ntp_background': page,
    }
    colors = {
        'frame': p['bg_dark'],
        'frame_inactive': p['bg_dark'],
        'toolbar': p['bg'],
        'toolbar_text': p['fg'],
        'toolbar_button_icon': p['accent'],
        'bookmark_text': p['fg'],
        'tab_text': p['cursor'],
        'tab_background_text': p['fg'],
        'tab_background_text_inactive': p['fg'],
        'omnibox_background': p['surface_low'],
        'omnibox_text': p['fg'],
        'ntp_background': p['bg'],
        'ntp_text': p['fg'],
        'ntp_link': p['accent'],
        'ntp_header': p['accent_dim'],
    }

    to = REPO / 'browser' / id
    to.mkdir(exist_ok=True)
    files = {k: 'new-tab.png' if k == 'ntp_background' else f'{k}.png' for k in images}
    for k, im in images.items():
        if k.startswith(('frame', 'tab')):
            im = im.crop((0, 0, im.width, 100))
        im.save(to / files[k], optimize=True)
    icon(page, *spot).save(to / 'icon.png', optimize=True)
    manifest = {
        'manifest_version': 3,
        'name': name,
        'version': '1.0',
        'icons': {'128': 'icon.png'},
        'theme': {
            'images': {f'theme_{k}': file for k, file in files.items()},
            'colors': {k: list(v) for k, v in colors.items()},
            # Without this the browser paints white over the windows without focus.
            'tints': {'frame': [-1, -1, -1], 'frame_inactive': [-1, -1, -1]},
            'properties': {'ntp_background_alignment': 'bottom', 'ntp_background_repeat': 'no-repeat'},
        },
    }
    text = re.sub(r'\[\s+(-?\d+),\s+(-?\d+),\s+(-?\d+)\s+\]', r'[\1, \2, \3]', json.dumps(manifest, indent=2))
    (to / 'manifest.json').write_text(text + '\n')
    for cache in to.glob('*.pak'):      # with it, the browser would keep showing the old pictures
        cache.unlink()
    print(to)


if __name__ == '__main__':
    for id in sys.argv[1:] or THEMES:
        build(id)
