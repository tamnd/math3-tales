"""The things of Edmund's shop in S4 chapter 10: scales with a dial, jugs and glasses, a ruler, ropes, a cart with a piano, bags of nails and drawers.

A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet. k is a scale.
No function has words of a language in it. The writer gives the words. What a thing shows is always drawn from its number.
"""
# ruff: noqa: E501
from math import cos, pi, radians, sin

import kit
from landing import CREAM, DARK, GOLD, INK, WOOD
from landing import cloud as _cloud

WALL, SHELF, TOP, EDGE, RED = '#f4e6c8', '#c99f62', '#efd9ab', '#a97c45', '#c8452f'
GLASS, MILK, WATER, IRON, KRAFT, BRASS = '#d3e6ee', '#fffef9', '#9fcfe4', '#6f7b82', '#dcb98a', '#d9a63a'
EUCLID = '#26241f'
SANS = 'Helvetica, Arial, Liberation Sans, sans-serif'


def _g(x, y, k, body, turn=0, look=1, line=2.4):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k * look:.3f} {k:.3f})" stroke="{DARK}" stroke-width="{line}" stroke-linejoin="round" stroke-linecap="round">{body}</g>'


def words(x, y, text, size, colour=INK, at='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{SANS}" font-size="{size}" font-weight="600" text-anchor="{at}" fill="{colour}" stroke="none">{text}</text>'


# ---- the shop
def inside(s, floor=250, shelves=True, colour=WALL):
    """The shop from inside: a wall, two shelves with jars and boxes, a floor of boards."""
    s.rect(0, 0, s.w, s.h, colour)
    s.rect(0, floor, s.w, s.h - floor, '#dcbb8c')
    s.line(0, floor, s.w, floor, DARK, 2.4)
    for y in range(floor + 26, int(s.h), 30):
        s.line(0, y, s.w, y, '#c29c68', 1.8)
    if shelves:
        s.rect(20, 74, s.w - 40, 9, SHELF, EDGE, 1.6)
        for i, x in enumerate(range(44, int(s.w) - 50, 62)):
            kind = (i * 5 + 2) % 4
            tint = ('#c98f6e', '#8fb3a6', '#d9c27a', '#a9a3bd')[(i * 3) % 4]
            if kind == 0:
                s.path(f'M{x - 15} 74 V38 Q{x - 15} 30 {x} 30 Q{x + 15} 30 {x + 15} 38 V74 Z', fill='#e3eef0', stroke='#a59b86', width=1.8)
                s.rect(x - 15, 50, 30, 24, tint, '#a59b86', 1.6)
                s.rect(x - 11, 24, 22, 8, '#b8a888', '#a59b86', 1.4)
            elif kind == 1:
                s.rect(x - 20, 44, 40, 30, tint, '#a59b86', 1.8)
                s.line(x - 20, 54, x + 20, 54, '#a59b86', 1.6)
            elif kind == 2:
                s.path(f'M{x - 17} 74 Q{x - 24} 50 {x - 7} 40 L{x - 10} 32 H{x + 10} L{x + 7} 40 Q{x + 24} 50 {x + 17} 74 Z', fill='#e5d3ae', stroke='#a59b86', width=1.8)
            else:
                s.ring(x, 58, 15, 15, '#b89a5c', 6, '')
                s.ring(x, 58, 15, 15, '#e0c68e', 2.4, '')


def counter(s, y, x=0, w=None, foot=None):
    """The counter of boards in front of the people. Its top is at y."""
    w, foot = s.w - x if w is None else w, s.h if foot is None else foot
    s.rect(x, y + 14, w, foot - y - 14, '#cfa568', EDGE, 2)
    for u in range(int(x) + 70, int(x + w), 70):
        s.line(u, y + 18, u, foot, '#b48a4f', 2)
    s.rect(x - 6, y, w + 12, 15, TOP, EDGE, 2.6, r=3)


def table(s):
    """The top of the counter from above, over the whole sheet."""
    s.rect(0, 0, s.w, s.h, TOP)
    for i in range(1, 4):
        y = s.h * i / 4
        s.path(f'M0 {y:.0f} Q{s.w * .3:.0f} {y - 4:.0f} {s.w * .6:.0f} {y:.0f} T{s.w} {y:.0f}', stroke='#dfc38c', width=2.4)
    s.path(f'M6 6 H{s.w - 6} V{s.h - 6} H6 Z', stroke=EDGE, width=7)


def paper(x, y, w, h, lines, size=26, turn=0, pin=False, gap=1.3):
    """A sheet of paper with its middle at (x, y) and lines of writing."""
    g = f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="3" fill="{CREAM}"/>'
    if pin:
        g += f'<circle cy="{-h / 2 + 9}" r="4.6" fill="{RED}"/>'
    for i, t in enumerate(lines):
        g += words(0, (i - (len(lines) - 1) / 2) * size * gap + size * .36, t, size)
    return _g(x, y, 1, g, turn)


def luggage(x, y, w, lines, size=22, turn=0):
    """A label with a hole at its left end and a string. (x, y) is its middle."""
    h = size * 1.3 * len(lines) + 14
    g = f'<path d="M{-w / 2 - 20} 0 Q{-w / 2 - 44} -14 {-w / 2 - 50} -34" fill="none" stroke-width="2"/><path d="M{-w / 2} {-h / 2} H{w / 2} V{h / 2} H{-w / 2} L{-w / 2 - 24} {h / 4} V{-h / 4} Z" fill="{CREAM}"/><circle cx="{-w / 2 - 10}" r="4.5" fill="#fff"/>'
    for i, t in enumerate(lines):
        g += words(2, (i - (len(lines) - 1) / 2) * size * 1.3 + size * .36, t, size)
    return _g(x, y, 1, g, turn)


# ---- lengths
def ruler(s, x, y, mm, length, high=70, size=22, numbers=True, torn=True):
    """A ruler that is drawn with mm pixels for one millimetre and shows length millimetres. Its edge with the lines is above, at y, and 0 is at x."""
    end = x + mm * length
    right = f'L{end + 16} {y} l-7 {high * .25} l9 {high * .25} l-8 {high * .25} l6 {high * .25}' if torn else f'H{end + 16} V{y + high}'
    s.path(f'M{x - 16} {y} H{end} {right} H{x - 16} Z', fill='#f2cf7c', stroke=DARK, width=2.2)
    for i in range(length + 1):
        u = x + mm * i
        s.line(u, y, u, y + (26 if i % 10 == 0 else 19 if i % 5 == 0 else 12), INK, 2.2 if i % 10 == 0 else 1.6)
        if numbers and i % 10 == 0:
            s.text(u, y + 30 + size * .8, str(i // 10), size=size, bold=True)


def strand(s, x1, x2, y, colour=RED, width=6, wave=0):
    """A thread, a shoelace or a rope that lies straight from x1 to x2."""
    n = max(1, round((x2 - x1) / 60))
    d = f'M{x1} {y}' + ''.join(f' q{(x2 - x1) / n / 2:.1f} {wave * (-1) ** i:.1f} {(x2 - x1) / n:.1f} 0' for i in range(n))
    s.path(d, stroke=DARK, width=width + 2.4, extra='stroke-linecap="butt"')
    s.path(d, stroke=colour, width=width, extra='stroke-linecap="butt"')


def lace(s, x1, x2, y, k=1.0, colour='#3a6ea5'):
    """A piece of shoelace from x1 to x2 with a hard tip at each end."""
    s.path(f'M{x1} {y} H{x2}', stroke=DARK, width=13 * k)
    s.path(f'M{x1} {y} H{x2}', stroke=colour, width=9.5 * k)
    s.path(f'M{x1 + 2} {y} H{x2 - 2}', stroke='#fff', width=3 * k, extra=f'stroke-dasharray="{5 * k} {7 * k}"')
    for a, b in ((x1, x1 + 14 * k), (x2 - 14 * k, x2)):
        s.path(f'M{a} {y} H{b}', stroke=DARK, width=13 * k)
        s.path(f'M{a + 1} {y} H{b - 1}', stroke='#cdd3d6', width=9.5 * k)


def coil(x, y, k=1.0):
    """A roll of rope that lies on its flat side, 76 x 40 times k, standing at (x, y)."""
    g = ''.join(f'<rect x="-36" y="{-12 - 9 * i}" width="72" height="11" rx="5.5" fill="{"#e9cf97" if i % 2 else "#dfc084"}" stroke="#8a6a35" stroke-width="1.8"/>' for i in range(4))
    return _g(x, y, k, g + '<path d="M-10 -41 V0 M10 -41 V0" stroke="#8a6a35" stroke-width="4"/>')


# ---- the scales
def dial(cx, cy, r, grams, full=6000, small=100, numbers=True, size=18):
    """A round face: 0 at the top, a long line for each kilogram, a little line for each small, a red needle at grams."""
    way = lambda g: radians(360 * g / full - 90)
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fffdf7" stroke="{DARK}" stroke-width="3"/>'
    for i in range(full // small):
        a, long = way(i * small), i * small % 1000 == 0
        q = r * (.78 if long else .88)
        out += f'<path d="M{cx + q * cos(a):.1f} {cy + q * sin(a):.1f} L{cx + r * .96 * cos(a):.1f} {cy + r * .96 * sin(a):.1f}" stroke="{INK}" stroke-width="{3 if long else 1.4}"/>'
        if long and numbers:
            out += words(cx + r * .6 * cos(a), cy + r * .6 * sin(a) + size * .36, str(i * small // 1000), size)
    a = way(grams)
    out += f'<path d="M{cx - r * .18 * cos(a):.1f} {cy - r * .18 * sin(a):.1f} L{cx + r * .9 * cos(a):.1f} {cy + r * .9 * sin(a):.1f}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
    return out + f'<circle cx="{cx}" cy="{cy}" r="{r * .09:.1f}" fill="{RED}" stroke="{DARK}"/>'


TRAY = 222                                   # the tray of scales(x, y, 1) is so high above y


def scales(x, y, k, grams, full=6000, small=100, unit='kg', unit_y=-72):
    """Edmund's green scales with a round face and a tray. They stand at (x, y), and things lie on the tray at y - TRAY * k."""
    g = '<path d="M-12 -196 H12 V-212 H-12 Z" fill="#8b979c"/><path d="M-84 -6 L-92 -176 Q-92 -198 -70 -198 H70 Q92 -198 92 -176 L84 -6 Z" fill="#4f8a6b"/><path d="M-96 -8 H96 V0 H-96 Z" fill="#35624b"/>'
    g += f'<path d="M-122 {-TRAY} H122 Q116 -206 96 -206 H-96 Q-116 -206 -122 {-TRAY} Z" fill="#cfd7da"/>' + dial(0, -100, 82, grams, full, small, True, 21)
    return _g(x, y, k, g + words(0, unit_y, unit, 15))


def near(s, grams, low=3700, high=5300, radius=560, top=92, step=3.6, size=36, jumps=0, needle=True, ghost=None, centre=4500, unit='kg'):
    """A part of the face from near, torn off at both sides. It returns at(g, r): the place for g grams, r pixels outside the edge with the lines.
    jumps: so many jumps from line to line, beginning at 4 kg. ghost: a second, dashed needle."""
    cx, cy = s.w / 2, top + radius
    at = lambda g, r=0: (round(cx + (radius + r) * sin(radians((g - centre) / 100 * step)), 1), round(cy - (radius + r) * cos(radians((g - centre) / 100 * step)), 1))
    (a, b), (c, d), (e, f), (u, v) = at(low - 60, 44), at(high + 60, 44), at(high + 60, -150), at(low - 60, -150)
    s.path(f'M{a} {b} A{radius + 44} {radius + 44} 0 0 1 {c} {d} L{(c * 3 + e) / 4 - 9} {(d * 3 + f) / 4} L{(c + e) / 2 + 8} {(d + f) / 2} L{(c + e * 3) / 4 - 8} {(d + f * 3) / 4} L{e} {f} A{radius - 150} {radius - 150} 0 0 0 {u} {v} '
           f'L{(a + u * 3) / 4 + 8} {(b + v * 3) / 4} L{(a + u) / 2 - 8} {(b + v) / 2} L{(a * 3 + u) / 4 + 9} {(b * 3 + v) / 4} Z', fill='#fffdf7', stroke=DARK, width=2.6)
    for g in range(low, high + 1, 100):
        long = g % 1000 == 0
        s.line(*at(g), *at(g, -44 if long else -24), INK, 5 if long else 2.8)
        if long:
            x, y = at(g, -78)
            s.text(x, y + size * .36, f'{g // 1000} {unit}', size=size, bold=True)
    for i in range(jumps):
        (x1, y1), (x2, y2), (x3, y3) = at(4000 + 100 * i, 5), at(4050 + 100 * i, 36), at(4100 + 100 * i, 5)
        s.path(f'M{x1} {y1} Q{x2} {y2} {x3} {y3}', stroke='#2a6fbb', width=3.4, extra='stroke-linecap="round"')
    for value, dash, colour in ((ghost, '9 8', '#8a8a8a'), (grams if needle else None, '', RED)):
        if value is not None:
            (x1, y1), (x2, y2) = at(value, -147), at(value, -2)
            s.line(x1, y1, x2, y2, colour, 7, dash)
    return at


# ---- jugs and glasses. One centimetre is 14 pixels at k = 1, and the milk has the height that belongs to its amount
CM = 14
JUGS = dict(tall=(6.0, 15.8, 400), fat=(11.0, 8.2, 600), glass=(6.4, 7.0, 200), bottle=(8.0, 23.0, 1000), litre=(10.0, 15.0, 1000))      # inner width in cm, height of the wall in cm, the most in mL


def level(kind, ml):
    """The height of so much milk in a round jug, in centimetres."""
    return ml / (pi * (JUGS[kind][0] / 2) ** 2)


def jug(kind, x, y, ml, k=1.0, layers=False, liquid=MILK, handle=None, colour=GLASS):
    """A jug, glass or measure of JUGS that stands at (x, y), seen from the side. layers: a line after each 200 mL."""
    wide, high, most = JUGS[kind]
    assert 0 <= ml <= most
    w, h, up = wide * CM / 2, high * CM, level(kind, ml) * CM
    assert up <= h
    handle = (1 if kind in ('tall', 'fat') else 0) if handle is None else handle
    g = ''
    if handle:
        g += f'<path d="M{handle * w} {-h * .82:.1f} q{handle * 34} {h * .05:.1f} {handle * 30} {h * .32:.1f} q{-handle * 4} {h * .22:.1f} {-handle * 30} {h * .2:.1f}" fill="none" stroke="{DARK}" stroke-width="11"/><path d="M{handle * w} {-h * .82:.1f} q{handle * 34} {h * .05:.1f} {handle * 30} {h * .32:.1f} q{-handle * 4} {h * .22:.1f} {-handle * 30} {h * .2:.1f}" fill="none" stroke="{colour}" stroke-width="6"/>'
    g += f'<path d="M{-w} {-h} V0 H{w} V{-h}" fill="{colour}" fill-opacity=".38" stroke="none"/>'
    if ml:
        g += f'<rect x="{-w}" y="{-up:.1f}" width="{2 * w}" height="{up:.1f}" fill="{liquid}" stroke="none"/><path d="M{-w} {-up:.1f} H{w}" stroke="#8fa3ad" stroke-width="2.4"/>'
        if layers:
            g += ''.join(f'<path d="M{-w} {-level(kind, m) * CM:.1f} H{w}" stroke="#2a6fbb" stroke-width="3" stroke-dasharray="8 6"/>' for m in range(200, ml, 200))
    lip = f'M{-w - 8} {-h - 5} Q{-w} {-h - 2} {-w} {-h + 6}' if kind in ('tall', 'fat') else f'M{-w} {-h}'
    return _g(x, y, k, g + f'<path d="{lip} V0 H{w} V{-h}" fill="none" stroke-width="3.6"/>')


# ---- the cart, the horse and the piano
def piano(x, y, k=1.0):
    """An upright piano, 120 x 104 times k, standing at (x, y)."""
    g = '<path d="M-58 -104 H58 V-94 H-58 Z" fill="#7a4a2b"/><path d="M-54 -94 H54 V-8 H-54 Z" fill="#8f5733"/><path d="M-42 -86 H-6 V-62 H-42 Z M6 -86 H42 V-62 H6 Z" fill="#a66a40" stroke-width="1.6"/><path d="M-62 -52 H62 V-42 H-62 Z" fill="#fff"/>'
    g += ''.join(f'<path d="M{u} -52 V-42" stroke-width="1"/>' for u in range(-54, 62, 8)) + ''.join(f'<path d="M{u} -52 V-46" stroke-width="3.4" stroke-linecap="butt"/>' for u in range(-54, 58, 8) if (u + 54) // 8 % 7 not in (2, 6))
    return _g(x, y, k, g + '<path d="M-62 -42 H62 V-36 H-62 Z" fill="#7a4a2b"/><path d="M-58 -36 V-2 M58 -36 V-2" stroke-width="7"/><path d="M-62 0 H62" stroke-width="5"/><path d="M-10 -14 V-4 M10 -14 V-4" stroke="#d9a63a" stroke-width="4"/>')


def wheel(x, y, r):
    """A wheel whose lowest point is at (x, y)."""
    g = f'<circle cy="{-r}" r="{r - 3}" fill="#e7d2a8" stroke-width="6"/>' + ''.join(f'<path d="M0 {-r} L{(r - 5) * cos(i * pi / 4):.1f} {-r + (r - 5) * sin(i * pi / 4):.1f}" stroke-width="3.6"/>' for i in range(8))
    return _g(x, y, 1, g + f'<circle cy="{-r}" r="6" fill="{GOLD}"/>')


SEATS = (-32, 20, 72)                        # the three seats of the back bench of cart(0, 0), and the driver's seat is at 146


def cart(s, x, y, k=1.0, seats=True):
    """Edmund's cart with the shafts at the right, standing at (x, y): a loading board, a bench with three seats and the seat of the driver in front.
    Returns the middle of the driver's seat and of the three others, on their cushions, from the front to the back is from the right to the left in the picture."""
    g = f'<path d="M150 -40 Q210 -36 262 -58" fill="none" stroke-width="7"/><path d="M-150 -58 H168 V-40 H-150 Z" fill="{WOOD}"/>'
    if seats:
        g += f'<path d="M-62 -76 H98 V-58 H-62 Z" fill="#8a6238"/><path d="M-62 -76 V-116" stroke-width="6"/>' + ''.join(f'<rect x="{u - 23}" y="-88" width="46" height="13" rx="6" fill="#b5483a"/>' for u in SEATS) + '<path d="M122 -96 H170 V-58 H122 Z" fill="#8a6238"/><rect x="121" y="-108" width="50" height="13" rx="6" fill="#3f78b5"/>'
    s.add(_g(x, y, k, g))
    for u in (-96, 104):
        s.add(wheel(x + u * k, y, 31 * k))
    return (x + 146 * k, y - 108 * k), *((x + u * k, y - 88 * k) for u in SEATS)


def horse(x, y, k=1.0, look=1, colour='#8a5a3a'):
    """A brown horse with a dark mane, about 140 k high, standing at (x, y)."""
    g = f'<path d="M-54 -88 Q-78 -78 -72 -34" fill="none" stroke="#3a2a20" stroke-width="10"/><path d="M-42 -46 V-4 M-27 -44 V-4 M34 -44 V-4 M49 -48 V-4" fill="none" stroke="#744a2e" stroke-width="11"/><path d="M-46 -3 h8 M-31 -3 h8 M30 -3 h8 M45 -3 h8" stroke-width="8"/>'
    g += f'<path d="M-52 -90 Q-10 -100 34 -94 L58 -128 Q66 -138 78 -132 L104 -106 Q110 -94 98 -90 Q86 -88 80 -96 L72 -74 Q64 -42 44 -40 Q0 -32 -40 -40 Q-62 -60 -52 -90 Z" fill="{colour}"/><path d="M62 -130 L62 -148 L74 -134 Z" fill="{colour}"/>'
    g += f'<path d="M62 -132 Q40 -120 34 -92" fill="none" stroke="#3a2a20" stroke-width="9"/><circle cx="80" cy="-117" r="2.9" fill="{INK}" stroke="none"/><path d="M99 -101 h.1" stroke-width="4"/><path d="M76 -130 L80 -97" stroke="#d9a63a" stroke-width="3.4"/>'
    return _g(x, y, k, g, 0, look)


DRIVER = ('dealer', dict(coat='#6f7f4f', hair='#4a3626', legs='#3b3a36'))


def sitter(who, x, y, k=1.0, look=1, arm=None, drop=32):
    """A person who sits: the lower part is hidden by the seat. (x, y) is the top of the seat. Draw it before the seat."""
    return kit.person(who, x, y + drop * k, k, look, arm)


def beet(x, y, k=1.0, up=True):
    """A beet in the ground: dark red, with three leaves. (x, y) is the line of the earth."""
    g = '<path d="M-3 -10 Q-20 -24 -17 -40 Q-4 -34 0 -12 M3 -10 Q20 -24 17 -40 Q4 -34 0 -12 M0 -12 Q-8 -34 0 -50 Q8 -34 0 -12" fill="#5b9a52"/>'
    g += '<path d="M-14 0 Q-14 -14 0 -14 Q14 -14 14 0 Z" fill="#9b2f4f"/>' if up else '<path d="M0 -14 Q16 -14 14 2 Q10 16 0 24 Q-10 16 -14 2 Q-16 -14 0 -14 Z" fill="#9b2f4f"/>'
    return _g(x, y, k, g, line=1.8)


def field(s, top, rows=3):
    """Brown furrows from the line top to the lower edge."""
    s.rect(0, top, s.w, s.h - top, '#a47a52')
    for i in range(1, rows + 1):
        y = top + (s.h - top) * i / (rows + .5)
        s.path(f'M0 {y:.0f} Q{s.w / 2} {y - 10:.0f} {s.w} {y:.0f}', stroke='#8a6340', width=7)


def outdoors(s, horizon=120):
    """Sky, far hills and grass."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(_cloud(s.w * .24, 44), _cloud(s.w * .72, 60, .7))
    s.path(f'M0 {horizon} Q{s.w * .25} {horizon - 34} {s.w * .5} {horizon - 6} T{s.w} {horizon - 12} V{s.h} H0 Z', fill='#bcd6a0')


def post(x, y, k=1.0, text='', size=24, wide=86, shift=0):
    """A white road sign with a red top, 74 k high. It stands at (x, y); shift moves the board to the side."""
    g = f'<path d="M-4 0 V-40 H4 V0 Z" fill="{WOOD}"/><rect x="{shift - wide / 2}" y="-76" width="{wide}" height="38" rx="4" fill="#fff"/><path d="M{shift - wide / 2} -70 H{shift + wide / 2}" stroke="{RED}" stroke-width="7"/>'
    return _g(x, y, k, g + words(shift, -45, text, size))


# ---- nails, drawers and bottles
def bag(x, y, k=1.0, text='100 g', size=21):
    """A small paper bag of nails, 76 x 66 times k, with its middle at (x, y)."""
    g = f'<path d="M-34 -22 L-26 -33 L-16 -25 L-5 -33 L6 -25 L17 -33 L26 -25 L34 -32 L37 33 H-37 Z" fill="{KRAFT}"/><path d="M-18 -12 H14 M-18 -17 V-7 M14 -12 l6 0" stroke="{IRON}" stroke-width="4"/>'
    return _g(x, y, k, g + words(0, 23, text, size), line=2)


def kilo(x, y, k=1.0, text='1 kg', size=38):
    """A large packet of one kilogram with a red string, 150 x 104 times k, with its middle at (x, y)."""
    g = f'<rect x="-75" y="-52" width="150" height="104" rx="6" fill="#c79a62"/><path d="M-75 -24 H75 M-44 -52 V52" stroke="{RED}" stroke-width="5"/>'
    return _g(x, y, k, g + words(16, 28, text, size))


def drawer(s, x, y, w, h, text='', size=26, front=30):
    """An open drawer from above with its upper left corner at (x, y). The front with the knob is at the lower side."""
    s.rect(x - 8, y - 8, w + 16, h + 8 + front, '#a97c45', DARK, 2.6, r=4)
    s.rect(x, y, w, h, '#f3e3c2', DARK, 2)
    s.rect(x - 14, y + h, w + 28, front + 4, '#8a6238', DARK, 2.6, r=5)
    s.add(f'<circle cx="{x + w / 2}" cy="{y + h + front + 10}" r="8" fill="{BRASS}" stroke="{DARK}" stroke-width="2"/>')
    if text:
        s.text(x + w / 2, y + h + front * .5 + size * .36 - 3, text, '#fff', size=size, bold=True)


def flat_cat(x, y, k=1.0, look=1):
    """Euclid asleep, flat as a rug, 190 x 36 times k. (x, y) is the middle of his lower side."""
    g = f'<path d="M-96 0 Q-104 -22 -66 -28 Q0 -38 56 -25 Q60 -30 62 -32 L62 -47 L74 -37 L86 -37 L96 -47 L98 -31 Q108 -20 98 -6 Q92 0 84 0 Z" fill="{EUCLID}" stroke="none"/><path d="M-90 -6 Q-124 -4 -118 24" fill="none" stroke="{EUCLID}" stroke-width="8"/><path d="M40 -4 L46 20 M62 -4 L70 17" stroke="{EUCLID}" stroke-width="10"/><path d="M80 -17 q5 4 10 0" fill="none" stroke="#fffdf7" stroke-width="2.2"/>'
    return _g(x, y, k, g, 0, look)


def button(x, y, k=1.0):
    """A big brass button from above, 44 k wide, with four holes."""
    return _g(x, y, k, f'<circle r="21" fill="{BRASS}"/><circle r="15" fill="none" stroke-width="1.6"/>' + ''.join(f'<circle cx="{a}" cy="{b}" r="2.8" fill="{DARK}" stroke="none"/>' for a in (-5, 5) for b in (-5, 5)))
