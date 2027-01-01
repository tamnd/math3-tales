"""The things of S4 Chapter 5 that figs/lighthouse.py does not have: sticks and packets of tiles, written sums in two layouts, bare boards, paper, and the cast from above.

A tile is one. A stick is ten tiles on edge with a red string. A packet is ten sticks, five on five. They have the same size in a whole tale: give the same k.
"""
# ruff: noqa: E501
import kit
from landing import CREAM, DARK, INK, RUST
from lighthouse import RED, TINTS, _at, square
from sheet import BLUE

SAND = TINTS[0]
SLAB = 6                                                                           # the thickness of a tile in a stick
STICK = (SLAB * 10, 14)                                                            # how wide and how high a stick is with k = 1
PACKET = (2 * STICK[0] + 2, 5 * STICK[1])
TOP = dict(oliver=dict(coat='#2f6f8f', hair='#8a5a2b'), alice=dict(coat='#d9a41c', hair='#2f2320'), william=dict(coat='#4d7c5a', hair='#a7a096'), abel=dict(coat='#6b5a94', hair='#e9e6df'))


def _stick(x, y, tint=SAND):
    """The body of a stick with its lower left corner at (x, y)."""
    w, h = STICK
    slabs = ''.join(f'<rect x="{x + SLAB * i:.1f}" y="{y - h}" width="{SLAB}" height="{h}" fill="{tint}" stroke-width="1"/>' for i in range(10))
    return slabs + f'<path d="M{x} {y - h / 2} H{x + w}" stroke="{RED}" stroke-width="2.2"/>'


def stick(x, y, k=1.0, tint=SAND, turn=0):
    """Ten tiles in a stick, 60 x 14 times k. (x, y) is the middle of its lower edge."""
    return _at(x, y, k, _stick(-STICK[0] / 2, 0, tint), turn, line=1.4)


def packet(x, y, k=1.0, tint=SAND):
    """Ten sticks in a packet, 122 x 70 times k, two beside each other and five high. (x, y) is the middle of its lower edge."""
    g = ''.join(_stick(-PACKET[0] / 2 + c * (STICK[0] + 2), -STICK[1] * r, tint) for r in range(5) for c in range(2))
    return _at(x, y, k, g + f'<rect x="{-PACKET[0] / 2}" y="{-PACKET[1]}" width="{PACKET[0]}" height="{PACKET[1]}" fill="none" stroke="{INK}" stroke-width="2.6"/><path d="M0 0 V{-PACKET[1]}" stroke="{RUST}" stroke-width="5"/>', line=1)


def tiles(s, places, a=26, tint=SAND):
    """Single tiles with their upper left corners at the places."""
    for x, y in places:
        s.add(square('tile', x, y, a, tint=tint))


def boards(s, x, y, w, h, line='#b08a58'):
    """Bare floorboards. They run from left to right."""
    s.rect(x, y, w, h, '#dcbb8c')
    step = 20
    for i in range(int(h // step) + 1):
        top = y + i * step
        if top > y and top < y + h:
            s.line(x, top, x + w, top, line, 1.4)
        for u in range(60 + (i * 97) % 170, int(w), 170):
            if top + step <= y + h:
                s.line(x + u, top, x + u, top + step, line, 1.4)


def paper(s, x, y, w, h, turn=0, colour='#fffdf7'):
    """A sheet of paper with a shadow. Nothing is written on it yet."""
    s.add(f'<g transform="rotate({turn} {x + w / 2} {y + h / 2})"><rect x="{x + 5}" y="{y + 6}" width="{w}" height="{h}" rx="4" fill="#00000022"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{colour}" stroke="{DARK}" stroke-width="2"/></g>')


def written(s, x, y, top, times, rows, total, lang, size=34, carries=(), places=5, hide=(), colours=(), lines=1.3, mark=None, side=None):
    """A multiplication in columns, as the school of the language writes it. x is the right edge of the ones, y is the line on which the upper number stands.
    rows: the partial products as pairs (digits, shift); shift 1 moves a row one column to the left, as in a Vietnamese school. An empty list means one line of result only.
    English puts the sign × before the lower number, Vietnamese puts it between the two numbers. colours: a colour behind each row.
    carries: triples (column from the right, digit, colour) for the small digits over the upper number. hide: pairs (line, column) that are a hole; line 0 is the upper number.
    Returns where(line, column) = the middle of that digit."""
    c, step = size * .78, size * lines
    top, times, total = str(top), str(times), str(total)
    ys = [y, y + step]
    ys += [ys[-1] + step * 1.18 + step * i for i in range(len(rows))]
    ys.append(ys[-1] + step * 1.18)
    where = lambda line, column: (x - c * (column + .5), ys[line] - size * .36)     # noqa: E731

    def number(line, digits, shift=0, bold=False):
        for i, d in enumerate(reversed(digits)):
            px = x - c * (i + shift + .5)
            if (line, i + shift) in hide:
                s.rect(round(px - c * .44, 1), round(ys[line] - size * .84, 1), round(c * .88, 1), round(size * 1.02, 1), '#e8dcc2', DARK, 2, r=5)
            elif d != ' ':
                s.text(px, ys[line], d, size=size, bold=bold)

    left = x - c * places
    for i, ((digits, shift), tint) in enumerate(zip(rows, list(colours) + [None] * len(rows), strict=False)):
        if tint:
            s.rect(round(x - c * (len(digits) + shift) - 4, 1), round(ys[2 + i] - size * .9, 1), round(c * len(digits) + 8, 1), round(size * 1.14, 1), tint, r=6)
        if mark and i == mark[0]:                                                  # the empty column
            s.rect(round(x - c * .94, 1), round(ys[2 + i] - size * .84, 1), round(c * .88, 1), round(size * 1.02, 1), 'none', mark[1], 2.4, r=5)
    number(0, top)
    number(1, times)
    s.text(x - c * (max(len(top), len(times)) + .9), y + step * .5 if lang == 'vi' else ys[1], '×', size=size)
    s.line(round(left, 1), round(ys[1] + size * .3, 1), x, round(ys[1] + size * .3, 1), INK, 2.6)
    for i, (digits, shift) in enumerate(rows):
        number(2 + i, digits, shift)
    if rows:
        s.line(round(left, 1), round(ys[-2] + size * .3, 1), x, round(ys[-2] + size * .3, 1), INK, 2.6)
    number(len(ys) - 1, total, bold=True)
    for column, digit, colour in carries:
        s.text(where(0, column)[0], y - size * .92, digit, colour, size=round(size * .62), bold=True)
    return where


def above(who, x, y, k=1.0, turn=0):
    """Oliver, Alice, William or the professor (abel) from above, 76 wide times k. turn 0: the person looks down the page, 90: to the left, 180: up, -90: to the right."""
    c = TOP[who]
    g = ''
    for side in (-1, 1):
        arm = f'M{side * 27} 2 Q{side * 34} 18 {side * 24} 34'
        g += f'<path d="{arm}" fill="none" stroke="{INK}" stroke-width="14"/><path d="{arm}" fill="none" stroke="{c["coat"]}" stroke-width="10"/><circle cx="{side * 23}" cy="37" r="6" fill="{kit.SKIN}"/>'
    g += f'<ellipse rx="36" ry="16" fill="{c["coat"]}"/>'
    if who == 'oliver':
        g += '<path d="M-27 -8 V8 M27 -8 V8" stroke="#fff" stroke-width="4"/>'
    g += f'<path d="M-4 19 L0 26 L4 19 Z" fill="{kit.SKIN}"/><circle cy="4" r="18" fill="{kit.SKIN}"/><path d="M-17 10 C-22 -20 22 -20 17 10 C10 4 -6 4 -17 10 Z" fill="{c["hair"]}"/>'
    if who == 'alice':
        g += f'<path d="M12 -8 Q26 -16 22 -34" fill="none" stroke="{c["hair"]}" stroke-width="9"/><path d="M17 -28 h11" stroke="{RED}" stroke-width="5"/>'
    if who == 'william':
        g += '<ellipse cy="1" rx="22" ry="20" fill="#7a6248"/><path d="M-16 16 Q0 34 16 16 Q0 22 -16 16 Z" fill="#5b4a3a"/><circle cy="-1" r="2.6" fill="#5b4a3a"/>'
    return _at(x, y, k, g, turn, line=2)


def cat_above(x, y, k=1.0, turn=0, long=70):
    """Euclid from above, sitting small and round with his tail beside him. turn 0: the head is at the right."""
    a, c = long / 2, '#26241f'
    g = f'<path d="M{-a} 10 C{-a - 26} 26 {-a + 6} 44 {-a + 34} 32" fill="none" stroke="{c}" stroke-width="8"/><ellipse rx="{a}" ry="24" fill="{c}" stroke="#6b675c" stroke-width="1.6"/>'
    g += ''.join(f'<path d="M{a - 10} {u * 11} L{a - 5} {u * 27} L{a + 9} {u * 17} Z" fill="{c}" stroke="#6b675c" stroke-width="1.6"/>' for u in (-1, 1))
    g += f'<circle cx="{a + 2}" r="18" fill="{c}" stroke="#6b675c" stroke-width="1.6"/><path d="M{a + 11} -8 h.1 M{a + 11} 8 h.1" stroke="{CREAM}" stroke-width="4.5"/><path d="M{a + 20} 0 h.1" stroke="#e9a0a0" stroke-width="5"/>'
    return _at(x, y, k, g, turn, line=2)


def paws(s, points, k=1.0):
    """The way of a cat: small prints in pairs along the points."""
    for i, (x, y) in enumerate(points):
        d = 5 * k * (1 if i % 2 else -1)
        s.add(f'<g transform="translate({x:.1f} {y + d:.1f}) scale({k})" fill="#3d3a33"><ellipse rx="4.4" ry="3.6"/><circle cx="5" cy="-4" r="1.7"/><circle cx="7" cy="0" r="1.7"/><circle cx="5" cy="4" r="1.7"/></g>')


def squared(s, x, y, columns, rows, a, colour='#fffdf7', line='#8fb0c4'):
    """A piece of squared paper, each square with the side a."""
    s.rect(x, y, columns * a, rows * a, colour)
    s.path(''.join(f'M{x + a * i:.1f} {y}v{rows * a:.1f}' for i in range(1, columns)) + ''.join(f'M{x} {y + a * i:.1f}h{columns * a:.1f}' for i in range(1, rows)), stroke=line, width=1, opacity=0)
    s.rect(x, y, columns * a, rows * a, 'none', INK, 2)


def scissors(x, y, k=1.0, turn=0):
    return _at(x, y, k, f'<path d="M0 0 L60 -16 M0 0 L60 16" stroke="#8d979c" stroke-width="7"/><path d="M0 0 L60 -16 M0 0 L60 16" stroke="#dfe5e7" stroke-width="3"/><circle cx="-20" cy="-15" r="13" fill="none" stroke="{BLUE}" stroke-width="7"/><circle cx="-20" cy="15" r="13" fill="none" stroke="{BLUE}" stroke-width="7"/><path d="M-9 -7 L4 1 M-9 7 L4 -1" stroke="{BLUE}" stroke-width="7"/><circle r="3.4" fill="{DARK}"/>', turn)


def button(x, y, k=1.0, colour='#7a5a9b'):
    return _at(x, y, k, f'<circle r="13" fill="{colour}" stroke="{INK}" stroke-width="2"/><circle r="8.5" fill="none" stroke="#fff" stroke-width="1.4" opacity=".7"/><path d="M-3 -3 h.1 M3 3 h.1 M3 -3 h.1 M-3 3 h.1" stroke="{INK}" stroke-width="3.4"/>')


def barrow(x, y, k=1.0, load=''):
    """William's cart from the side, 190 wide times k, with its wheel at the right. (x, y) is the point on the ground under the middle. load: SVG that lies in the cart, its lower edge at y = -62."""
    g = f'<path d="M-96 -58 L-40 -36 H44 L70 -12" fill="none" stroke="{DARK}" stroke-width="7"/><path d="M-30 -36 L-38 0" stroke="{DARK}" stroke-width="7"/>'
    g += load + f'<path d="M-58 -86 H74 L52 -36 H-40 Z" fill="#8d979c"/><path d="M-58 -86 H74" stroke-width="5"/><circle cx="72" cy="-20" r="20" fill="#6b5a48"/><circle cx="72" cy="-20" r="6" fill="{CREAM}"/>'
    return _at(x, y, k, g)


def barrow_above(x, y, k=1.0, turn=0, load=0):
    """The cart from above, 150 long times k. turn 0: the wheel is at the right and the handles are at the left. load: how many packets lie in it."""
    g = f'<path d="M-92 -22 H-40 M-92 22 H-40" stroke="{DARK}" stroke-width="7"/><rect x="44" y="-5" width="26" height="10" rx="4" fill="#6b5a48"/><path d="M-44 -32 L44 -24 V24 L-44 32 Z" fill="#8d979c"/><path d="M-36 -24 L36 -17 V17 L-36 24 Z" fill="#b9c2c6" stroke-width="1.4"/>'
    g += ''.join(f'<rect x="{-32 + 22 * i}" y="-15" width="19" height="30" fill="{SAND}" stroke-width="1.4"/><path d="M{-32 + 22 * i} 0 h19" stroke="{RUST}" stroke-width="3"/>' for i in range(load))
    return _at(x, y, k, g, turn)
