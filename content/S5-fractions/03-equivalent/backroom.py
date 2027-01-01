"""The things of S5 chapter 3 that cakes.py does not have: notes, keys, boards, the children of the street, the wall of shelves, the thread with the nut, tea towels, small buns and cards.

A figs.py of this chapter imports it. All places are calculated as fractions of the length of one tray, as in cakes.py.
"""
# ruff: noqa: E501
from fractions import Fraction

import kit
from cakes import CREAM, CUT, DARK, INK, RUST, WOOD, fraction

BOARD_CM, TRAY_CM = 4, 60                                                          # the top of the counter is made of boards, 4 cm wide
BOARDS = TRAY_CM // BOARD_CM                                                       # 15 boards from one nail to the next
ROWS = (1, 2, 3, 4, 5, 6, 8, 10, 12)                                               # the shelves of 3.4 and the strips of the workshop, from the top
TINTS = ('#e7b072', '#f6dfb4')                                                     # two neighbours on a shelf differ
CAT = '#26241f'
# the children of the street: who they are drawn like, and how they look. Six come in the morning, nine in the afternoon
KIDS = [('alice', dict(h=84, coat='#4a8f5f', hair='#7b3f1f')), ('oliver', dict(h=92, coat='#a8472f', hair='#2a2120')), ('oliver', dict(h=76, coat='#7a55a8', hair='#d9a441')),
        ('alice', dict(h=94, coat='#c2557f', hair='#2a2120')), ('oliver', dict(h=82, coat='#3f78b5', hair='#8a5a2b')), ('alice', dict(h=74, coat='#d9822b', hair='#d9a441')),
        ('oliver', dict(h=90, coat='#4f7f6d', hair='#b5622d')), ('alice', dict(h=80, coat='#5a66a8', hair='#4a3a2c')), ('oliver', dict(h=72, coat='#c9503f', hair='#4a3a2c'))]


def child(i, x, y, k=1.0, look=1, arm=-62, face=None):
    """One of the nine children of the street; they have the numbers 0 to 8. face: "oh" or "sad" instead of the smile."""
    who, other = KIDS[i]
    return kit.person((who, other), x, y, k, look, arm) + (mouth(x, y, k, look, other['h'], face) if face else '')


def mouth(x, y, k, look, h, face):
    """Another mouth for a person of the kit who is h high: "oh" or "sad"."""
    a, b = x + look * k * 7.5, y + k * (24.5 - h)
    g = f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{5.2 * k:.1f}" ry="{3.4 * k:.1f}" fill="{kit.SKIN}"/>'
    if face == 'oh':
        return g + f'<ellipse cx="{a:.1f}" cy="{b + k:.1f}" rx="{2.8 * k:.1f}" ry="{3.4 * k:.1f}" fill="#7d1f1f" stroke="{INK}" stroke-width="{1.1 * k:.1f}"/>'
    return g + f'<path d="M{a - 4 * k:.1f} {b + 2.4 * k:.1f} q{4 * k:.1f} {-4 * k:.1f} {8 * k:.1f} 0" fill="none" stroke="{INK}" stroke-width="{1.6 * k:.1f}" stroke-linecap="round"/>'


def note(x, y, word, name, k=1.0, turn=0):
    """A note of Berta: paper with a small word and a fraction below it, 104 x 138 times k. (x, y) is its middle."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M-52 -69 H52 V54 L36 69 H-52 Z" fill="{CREAM}" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M52 54 H36 V69" fill="#e9dcb8" stroke="{DARK}" stroke-width="2"/>'
            f'<text y="-36" font-size="25" text-anchor="middle" fill="{INK}">{word}</text>' + fraction(0, 16, name, 38) + '</g>')


def key(x, y, k=1.0, turn=0):
    """The brass key of the back room, 84 x 30 times k, with its middle at (x, y)."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{DARK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-8 -4 H40 V14 H32 V7 H26 V12 H18 V4 H-8 Z" fill="#f2c230"/>'
            '<path fill-rule="evenodd" d="M-26 -16 a16 16 0 1 0 .1 0 Z M-26 -8 a8 8 0 1 1 -.1 0 Z" fill="#f2c230"/></g>')


def board_of(number):
    """Which board lies under this number, counted from nail 0. The number must not be at the edge of two boards."""
    place = Fraction(number) * BOARDS
    assert place.denominator != 1, 'two boards meet here'
    return int(place) + 1


def open_board(s, at, y, n, k=1.0):
    """The board with the number n stands open: a dark hole in the top of the counter, and the board beside it. at comes from counter(..., steps=BOARDS)."""
    a, b = at(Fraction(n - 1, BOARDS)), at(Fraction(n, BOARDS))
    s.rect(a + 1.5, y + 1, b - a - 3, 23, '#3a2413', DARK, 2)
    s.add(f'<g transform="translate({b - 2:.1f} {y}) rotate(24)"><rect x="0" y="{-52 * k:.1f}" width="{9 * k:.1f}" height="{52 * k:.1f}" fill="#e3bd86" stroke="{DARK}" stroke-width="2.2"/></g>')


def dashed(s, a, b, y, k):
    """One empty place on a tray, from a to b, as cakes.cake draws it, but of any length. y is the height on which the tray stands."""
    s.add(f'<rect x="{a + 2:.1f}" y="{y - 58 * k:.1f}" width="{b - a - 4:.1f}" height="{52 * k:.1f}" fill="#fff" fill-opacity=".35" stroke="{CUT}" stroke-width="{1.8 * k:.1f}" stroke-dasharray="{6 * k:.1f} {5 * k:.1f}"/>')


# ---- the wall of 3.4
def shelves(s, x, y, unit, each=44, high=32, rows=ROWS, labels=True, size=22):
    """The shelves from the front, one below another, each exactly unit long. On each stand that many equal boxes as its number in rows says.
    (x, y) is the upper left corner. It returns floor(row), the height of the board of this shelf; the boxes end `high` above it."""
    total = each * len(rows)
    s.rect(x - 9, y - 4, 9, total + 8, WOOD, DARK, 2)
    s.rect(x + unit, y - 4, 9, total + 8, WOOD, DARK, 2)
    for i, n in enumerate(rows):
        base = y + each * (i + 1) - 6
        s.rect(x, base, unit, 6, WOOD, DARK, 1.6)
        for j in range(n):
            a, b = x + unit * Fraction(j, n), x + unit * Fraction(j + 1, n)
            s.rect(float(a) + 1.6, base - high, float(b - a) - 3.2, high, TINTS[j % 2], DARK, 2, r=2)
            s.line(float(a) + 2, base - high + 9, float(b) - 2, base - high + 9, '#a87b47', 1.6)
        if labels:
            s.text(x - 18, base - high / 2 + size * .36, str(n), size=size, bold=True, at='end')
    return lambda n: y + each * (rows.index(n) + 1) - 6


def gaps(number, rows=ROWS):
    """The shelves that have a gap exactly at this number."""
    return [n for n in rows if n > 1 and (Fraction(number) * n).denominator == 1]


def nut(x, y, k=1.0):
    """The heavy nut. (x, y) is the place where the thread is tied."""
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.2" stroke-linejoin="round"><path fill-rule="evenodd" d="M-9 0 H9 L18 15 L9 30 H-9 L-18 15 Z M0 8 a7 7 0 1 0 .1 0 Z" fill="#aebac0"/></g>'


def thread(s, x1, y1, x2, y2, k=1.0):
    """The red thread from the finger to the nut."""
    s.line(x1, y1, x2, y2, CREAM, 6)
    s.line(x1, y1, x2, y2, '#c8102e', 3)
    s.add(nut(x2, y2 - 2, k))


def finger(x, y, sleeve, k=1.0, turn=0):
    """A hand that comes from above and holds a thread between two fingers at (x, y)."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><path d="M0 -44 V-90" stroke="{sleeve}" stroke-width="24"/><circle cy="-26" r="15" fill="{kit.SKIN}" stroke="{DARK}" stroke-width="2"/>'
            f'<path d="M-6 -18 L-2 -2 M7 -18 L3 -2" stroke="{DARK}" stroke-width="10"/><path d="M-6 -18 L-2 -2 M7 -18 L3 -2" stroke="{kit.SKIN}" stroke-width="6.5"/></g>')


# ---- the towel of 3.5
def hill(s, x, y, unit, k=1.0, colour='#7fa8c9'):
    """A tea towel over a tray. It hides how long the cake under it is, so each hill has the same shape. (x, y) is the left end of the tray."""
    w, h = unit, 74 * k
    s.add(f'<path d="M{x - 12} {y} C{x - 4} {y - h * .55} {x + w * .05:.1f} {y - h} {x + w * .18:.1f} {y - h * .97:.1f} C{x + w * .3:.1f} {y - h * 1.08:.1f} {x + w * .42:.1f} {y - h * .9:.1f} {x + w * .55:.1f} {y - h:.1f} C{x + w * .72:.1f} {y - h * 1.02:.1f} {x + w * .86:.1f} {y - h * .78:.1f} {x + w + 12} {y} Z" fill="#fdfbf3" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    for u, a, b in ((.1, .74, .0), (.27, .9, .02), (.45, .88, -.01), (.63, .9, .01), (.8, .78, .03)):
        s.add(f'<path d="M{x + w * u:.1f} {y - 3} Q{x + w * (u + b + .02):.1f} {y - h * a * .5:.1f} {x + w * (u + b):.1f} {y - h * a:.1f}" fill="none" stroke="{colour}" stroke-width="{7 * k:.1f}" opacity=".75"/>')
    s.add(f'<path d="M{x - 12} {y} H{x + w + 12}" stroke="{INK}" stroke-width="2.4"/>')


# ---- the small buns of 3.3
def buns(s, x, y, rows, columns, here, size=52, groups=(1, 1), apart=10, tart=False):
    """A tray from above with rows x columns places for small buns; the first `here` places, as one reads, have one. (x, y) is the upper left corner of the tray.
    groups: (rows, columns) of one group; inside a group the buns touch, and between two groups is the free room `apart`. tart: a tart with jam instead of a bun.
    It returns the width and the height of the tray and at(row, column), the middle of a place, which start at 1."""
    gr, gc = groups
    assert rows % gr == 0 and columns % gc == 0, 'the groups must cover the tray'
    at = lambda r, c: (x + 14 + size * (c - .5) + apart * ((c - 1) // gc), y + 14 + size * (r - .5) + apart * ((r - 1) // gr))
    w, h = 28 + size * columns + apart * (columns // gc - 1), 28 + size * rows + apart * (rows // gr - 1)
    s.rect(x, y, w, h, '#aebac0', '#5d6a71', 2.4, r=8)
    r0 = size * .47
    for i in range(rows * columns):
        a, b = at(i // columns + 1, i % columns + 1)
        if i >= here:
            s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r0 - 3:.1f}" fill="#fff" fill-opacity=".35" stroke="{CUT}" stroke-width="1.8" stroke-dasharray="5 4"/>')
        elif tart:
            s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r0:.1f}" fill="#e3b568" stroke="{CUT}" stroke-width="2.2"/><circle cx="{a:.1f}" cy="{b:.1f}" r="{r0 * .62:.1f}" fill="#c9403f"/>')
        else:
            s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r0:.1f}" fill="#d9964a" stroke="{CUT}" stroke-width="2.2"/><path d="M{a - r0 * .55:.1f} {b - r0 * .15:.1f} q{r0 * .5:.1f} {-r0 * .55:.1f} {r0 * 1.05:.1f} {-r0 * .1:.1f}" fill="none" stroke="#f6d9a4" stroke-width="{size * .08:.1f}" stroke-linecap="round"/>')
    return w, h, at


def ring(s, x, y, w, h):
    """A thick round line, for a group."""
    s.rect(x, y, w, h, 'none', CREAM, 7, r=16)
    s.rect(x, y, w, h, 'none', RUST, 4, r=16)


def card(x, y, name, k=1.0, turn=0):
    """A playing card with a fraction, 84 x 116 times k, with its middle at (x, y). name None: its back."""
    face = fraction(0, 0, name, 40) if name else '<path d="M-30 -46 L30 46 M30 -46 L-30 46" stroke="#fff" stroke-width="5"/>'
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><rect x="-42" y="-58" width="84" height="116" rx="9" fill="{"#fffdf7" if name else "#be123c"}" stroke="{DARK}" stroke-width="2.6"/>{face}</g>'
