"""The things of the house, drawn for the pictures of F1 4. Each one stands on the point (x, y) and is about 50 high."""
# ruff: noqa: E501
from math import sqrt

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND

CARD, FLAP, EDGE = '#e6c99a', '#d3ae74', '#8a6a3b'
SILVER, TEA, RED, WOOD, GREEN = '#c3ccd6', '#b9773f', '#c8372d', '#b98a4e', '#398d76'


def at(x, y, body, k=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke-linecap="round" stroke-linejoin="round">{body}</g>'


def p(d, fill='none', stroke=INK, width=1.8):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def cup(colour='#fff', broken=False):
    body = p('M-16 -30 H16 C16 -10 10 -2 0 -2 C-10 -2 -16 -10 -16 -30 Z', colour) + p('M16 -26 C28 -28 28 -10 12 -11') + p('M-18 0 H18')
    if broken:
        body += p('M-3 -31 L4 -23 L-3 -17 L5 -10 L1 -3', width=2.4) + p('M-14 -31 L-8 -24 L-3 -31 Z', '#fff', '#fff', 2.5) + p('M-15 -30 L-8 -23 L-3 -30', width=2)
    return body


SHAPES = {
    'kettle': p('M-17 -4 C-24 -30 24 -30 17 -4 Z', '#7a8794') + p('M-12 -22 C-10 -46 10 -46 12 -22') + p('M16 -14 L28 -26', width=4) + p('M-4 -24 H4', width=5),
    'spoon': p('M0 0 L0 -28', width=4, stroke='#8a939c') + p('M0 -28 C-10 -30 -9 -50 0 -50 C9 -50 10 -30 0 -28 Z', SILVER),
    'string': p('M-17 -17 a17 17 0 1 0 34 0 a17 17 0 1 0 -34 0', '#e3c07a') + p('M-14 -24 C-4 -14 6 -12 15 -14 M-16 -14 C-4 -6 6 -5 12 -7 M-8 -31 C-2 -20 8 -20 16 -21 M12 -5 C20 0 26 -3 30 1', width=1.4),
    'duck': p('M-20 -14 C-20 2 16 4 20 -12 C12 -14 10 -18 11 -24 C12 -36 -4 -38 -6 -27 C-6 -18 -14 -18 -20 -14 Z', '#e9bd3f') + p('M11 -28 L21 -25 L11 -22 Z', ORANGE) + '<circle cx="4" cy="-29" r="1.8" fill="#3b3a36"/>',
    'candle': p('M-20 0 H15 V-14 H-20 C-25 -14 -25 0 -20 0 Z', '#fbf3dd') + p('M15 0 C20 0 20 -14 15 -14 C10 -14 10 0 15 0 Z', '#fff', width=1.4) + p('M15 -7 C20 -7 21 -10 25 -9', width=2.4),
    'button': '<circle cx="0" cy="-13" r="12" fill="#2f6f8f" stroke="#3b3a36" stroke-width="1.8"/>' + ''.join(f'<circle cx="{a}" cy="{b}" r="1.8" fill="#fff"/>' for a in (-4, 4) for b in (-17, -9)),
    'needle': p('M-15 -2 L13 -30', width=2.6, stroke='#7a8794') + p('M9 -26 C6 -38 20 -36 14 -31', width=1.6, stroke=RED) + p('M14 -31 C24 -26 12 -14 24 -8', width=1.4, stroke=RED),
    'clock': p('M-18 0 V-32 C-18 -52 18 -52 18 -32 V0 Z', WOOD) + '<circle cx="0" cy="-28" r="12" fill="#fff" stroke="#3b3a36" stroke-width="1.6"/>' + p('M0 -28 V-37 M0 -28 L6 -25'),
    'lamp': p('M-12 0 H12 M0 0 V-22', width=4) + p('M-18 -22 L-10 -46 H10 L18 -22 Z', '#f2c14e'),
    'tin': p('M-17 -2 V-24 H17 V-2 Z', '#9fb8c9') + p('M-19 -24 H19 V-31 H-19 Z', '#7f9cb0'),
    'teapot': p('M-18 -4 C-26 -32 26 -32 18 -4 Z', SILVER) + p('M18 -10 C24 -12 24 -24 32 -27', width=5, stroke='#8a939c') + p('M-20 -20 C-36 -24 -34 -4 -18 -8') + p('M-9 -26 H9') + '<circle cx="0" cy="-30" r="3.5" fill="#8a939c"/>',
    'tongs': p('M-2 -48 C-12 -46 -14 -20 -7 0 M-2 -48 C8 -46 10 -20 3 0', width=4, stroke='#8a939c') + p('M-7 0 l5 0 M3 0 l-5 0', width=3, stroke='#8a939c'),
    'stick': p('M-15 0 H15 L8 -7 H-8 Z', SILVER) + p('M-4 -7 V-28 H4 V-7 Z', SILVER) + p('M-9 -28 H9', width=4, stroke='#8a939c') + p('M-3 -30 V-46 H3 V-30 Z', '#fbf3dd'),
    'bell': p('M-17 -6 C-10 -12 -14 -36 0 -36 C14 -36 10 -12 17 -6 Z', SILVER) + p('M0 -36 V-46', width=4) + '<circle cx="0" cy="-3" r="4" fill="#3b3a36"/>',
    'cup': cup(),
    'cosy': p('M-21 0 C-24 -44 24 -44 21 0 Z', '#d98fa0') + p('M-20 -14 H20 M-16 -26 H16', width=1.4) + '<circle cx="0" cy="-35" r="5" fill="#d98fa0" stroke="#3b3a36" stroke-width="1.6"/>',
    'strainer': p('M-16 -20 C-14 0 10 0 12 -20 Z', '#e7e2d3') + p('M12 -20 L30 -26', width=4) + ''.join(f'<circle cx="{a}" cy="{b}" r="1.3" fill="#3b3a36"/>' for a, b in ((-9, -15), (-2, -15), (5, -15), (-5, -9), (2, -9))),
    'boot': p('M-10 -44 H6 V-16 C20 -14 22 -6 21 0 H-10 Z', '#6d4b34') + p('M-10 -5 H21', width=2.4),
    'umbrella': p('M-24 -24 C-20 -48 20 -48 24 -24 C16 -30 10 -30 8 -24 C4 -30 -4 -30 -8 -24 C-10 -30 -16 -30 -24 -24 Z', GREEN) + p('M0 -28 V-4 C0 3 9 3 9 -4', width=2.6),
    'globe': '<circle cx="0" cy="-27" r="16" fill="#9cc3dd" stroke="#3b3a36" stroke-width="1.8"/>' + p('M-8 -36 C0 -38 2 -30 -3 -27 C-8 -24 -12 -28 -8 -36 Z M4 -24 C10 -26 12 -20 8 -16 C4 -16 2 -20 4 -24 Z', GREEN, GREEN, 1) + p('M0 -11 V-3 M-12 0 H12', width=3),
    'top': p('M-12 -8 L-14 -40 H14 L12 -8 Z', '#4a4a55') + p('M-24 -6 H24', width=6) + p('M-12.5 -15 H12.5', stroke=RED, width=5),
    'straw': p('M-13 -9 C-14 -30 14 -30 13 -9 Z', '#efd27e') + p('M-27 -6 C-10 -12 10 -12 27 -6 C10 0 -10 0 -27 -6 Z', '#efd27e') + p('M-13 -12 C-4 -15 4 -15 13 -12', stroke=BLUE, width=4),
    'night': p('M-15 -4 C-14 -30 8 -44 24 -20 C16 -26 14 -18 15 -4 Z', '#a9c4e0') + p('M-17 -4 H17', stroke='#fff', width=7) + p('M-17 -8 H17 M-17 0 H17 M-17 -8 V0 M17 -8 V0', width=1.4) + '<circle cx="25" cy="-16" r="5" fill="#fff" stroke="#3b3a36" stroke-width="1.5"/>',
    'grey': p('M-13 -46 H13 L22 -14 L14 -11 L14 0 H-14 V-11 L-22 -14 Z', '#8d959c') + p('M0 -46 V0 M-6 -46 L0 -36 L6 -46', width=1.4),
    'red': p('M-13 -46 H13 L22 -14 L14 -11 L14 0 H-14 V-11 L-22 -14 Z', '#c0564a') + p('M0 -46 V0 M-6 -46 L0 -36 L6 -46', width=1.4) + ''.join(f'<circle cx="4" cy="{b}" r="1.7" fill="#fff"/>' for b in (-28, -18, -8)),
    'flat': p('M-26 0 V-12 H26 V0 Z', '#c9c9c4') + p('M-28 -12 H28 V-18 H-28 Z', '#aeaea8'),
}


def signs(s):
    """Give all signs of union and intersection of a sheet one font, so that they have one size."""
    for a in '∪∩⋃⋂':
        s.body = [x.replace(a, f'<tspan font-family="STIX Two Math, Cambria Math, DejaVu Sans, sans-serif">{a}</tspan>') if x.startswith('<text') else x for x in s.body]


def thing(s, name, x, y, k=1.0, words=None, size=14):
    """Draw a thing whose foot is at (x, y), and its name below it."""
    s.add(at(x, y, SHAPES[name], k))
    if words:
        s.text(x, y + 18, words, size=size)


def card(s, name, x, y, k=1.0):
    """A small card with a thing drawn on it. (x, y) is the middle of its lower side."""
    s.rect(x - 25.5 * k, y - 50 * k, 51 * k, 53 * k, '#fff', GREY, 1.2, r=2)
    thing(s, name, x, y - 5 * k, .78 * k)


def carton(s, x, y, w, h, words=None, flaps=True, fill=CARD, size=16):
    """An open box seen from the front. (x, y) is the upper left corner of its opening. The words stand on a label at its foot."""
    if flaps:
        s.poly([(x, y), (x - 20, y - 16), (x + 26, y - 16), (x + 40, y)], FLAP, EDGE, 1.5)
        s.poly([(x + w, y), (x + w + 20, y - 16), (x + w - 26, y - 16), (x + w - 40, y)], FLAP, EDGE, 1.5)
    s.rect(x, y, w, h, fill, EDGE, 2, r=2, opacity=.55)
    if words:
        s.text(x + w / 2, y + h - 10, words, size=size, bold=True)


def paper(s, x, y, w, lines, title=None, step=24, size=15, mark=(), h=None):
    """A list on paper. The lines in mark have a colour and a sign."""
    top = 34 if title else 12
    high = h or top + step * len(lines) + 10
    s.rect(x, y, w, high, '#fffdf5', GREY, 1.5, r=3)
    if title:
        s.text(x + w / 2, y + 23, title, size=size, bold=True)
        s.line(x + 12, y + 31, x + w - 12, y + 31, PALE, 1.5)
    for i, words in enumerate(lines):
        if i in mark:
            s.rect(x + 6, y + top + step * i + 2, w - 12, step - 2, ORANGE, r=3, opacity=.2)
        s.text(x + 16, y + top + step * i + 18, words, at='start', size=size, bold=i in mark)
    return high


def block(s, x, y, w, title, line=None, h=60, fill=SAND, stroke=INK):
    """A step in the last picture of a tale. It returns the middle of its upper side and of its lower side."""
    s.rect(x, y, w, h, fill, stroke, r=9)
    s.text(x + w / 2, y + (26 if line else h / 2 + 6), title, bold=True)
    if line:
        s.text(x + w / 2, y + 47, line, size=14)
    return (x + w / 2, y), (x + w / 2, y + h)


def ruler(s, x, y, unit, a, b, num=str, step=1):
    """A number line from a to b. x is the place of the number 0. It returns the place of a number."""
    s.arrow(x + a * unit - 14, y, x + b * unit + 26, y, GREY, 1.5, head=8)
    for i in range(a, b + 1, step):
        s.line(x + i * unit, y - 5, x + i * unit, y + 5, GREY, 1.5)
        s.text(x + i * unit, y + 23, num(i), GREY, size=14)
    return lambda v: x + float(v) * unit


def piece(s, place, y, a, b, left=True, right=True, colour=BLUE, width=6):
    """A piece of a number line. A full dot takes the end in, an empty one leaves it out. right=None: no end, with an arrow."""
    if right is None:
        s.arrow(place(a), y, place(b), y, colour, width, head=16)
    else:
        s.line(place(a), y, place(b), y, colour, width)
    for v, full in ((a, left), (b, right)):
        if full is not None:
            s.add(f'<circle cx="{place(v):.1f}" cy="{y}" r="7" fill="{colour if full else "#fff"}" stroke="{colour}" stroke-width="3"/>')


def rope(s, x, y, r, colour=EDGE, ry=None):
    s.ring(x, y, r, ry, colour, 5, '')
    s.ring(x, y, r, ry, '#e8d3ab', 1.6, '7 6')


def lens(x1, x2, y, r):
    """The common part of two discs with the middles (x1, y) and (x2, y)."""
    m, h = (x1 + x2) / 2, sqrt(r * r - ((x2 - x1) / 2) ** 2)
    return f'M{m:.1f} {y - h:.1f} A{r} {r} 0 0 1 {m:.1f} {y + h:.1f} A{r} {r} 0 0 1 {m:.1f} {y - h:.1f} Z'


def moon(x1, x2, y, r, left):
    """The part of one disc that is outside the other one."""
    m, h = (x1 + x2) / 2, sqrt(r * r - ((x2 - x1) / 2) ** 2)
    a, b = (0, 1) if left else (1, 0)
    return f'M{m:.1f} {y - h:.1f} A{r} {r} 0 1 {a} {m:.1f} {y + h:.1f} A{r} {r} 0 0 {b} {m:.1f} {y - h:.1f} Z'


def quonna(x, y, s=1.0, look=1, arm=None):
    """The packer in a green coat, with a pencil behind each ear."""
    pencils = ''.join(f'<path d="M{a} {b} L{c} {d}" stroke="{colour}" stroke-width="4" stroke-linecap="round"/>' for a, b, c, d, colour in
                      ((-19, -101, 2, -117, '#e0a93b'), (12, -118, 23, -103, '#e0a93b')))
    who = ('clara', dict(coat='#4b7a5a', hair='#6a4a33'))
    return person(who, x, y, s, look, arm) + f'<g transform="translate({x} {y}) scale({s * look} {s})">{pencils}</g>'


__all__ = ['BLUE', 'CARD', 'EDGE', 'GREEN', 'GREY', 'INK', 'ORANGE', 'PALE', 'RED', 'SAND', 'SHAPES', 'SILVER', 'TEA', 'WOOD', 'carton', 'at', 'block', 'cup', 'lens', 'moon', 'paper', 'piece', 'quonna', 'rope', 'ruler', 'signs', 'thing']
