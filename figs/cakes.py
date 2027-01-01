"""The things of the Cake Shop in S5: the long cake, the counter with its brass nails, wire frames, tags, the square cake, paper strips, the corner table, and the guests.

A fraction has one picture in the whole volume (see "What the chapters share" in the plan of S5), so each tale takes the picture from here.
A function whose first parameter is s draws on that Sheet. The others return SVG for s.add(...).

One number holds all pictures together: unit, the length of one tray on the sheet. One tray is 60 cm, and the distance of two nails is one tray.
So a cake, a strip, a frame, a box and the counter with the same unit fit to each other. All places are calculated as fractions, and only the last step rounds to a hundredth of a unit.

A number can be 2, Fraction(3, 4), 0.75, (3, 4) for three quarters, or (1, 3, 4) for one and three quarters. A tuple keeps its name: (6, 8) is written 6/8 and not 3/4.
Parts have the numbers 1, 2, 3, ... from nail 0 on. They go on after the first cake: with n = 4, part 5 is the first quarter of the second cake.

Numbers
    value, fraction        the exact number; a fraction with its level line, as in the text
The cake
    cake                   long cakes end to end, cut into n equal parts; parts can be there, gone, marked, moved, cut again
    pieces                 pieces of any sizes end to end, for example a half and a third
    square_cake            the square cake from above, cut into columns and rows, with chocolate on columns and cherries on rows
    box                    a box that holds a certain part of a cake, with its lid open, shut, or too high
The counter
    counter                the oak counter with the nails 0 to 5; paper=True is the one of paper for the home. It returns at(number)
    point, string          a dashed line from the end of a cake down to its number; a string with two knots
    plate, tag             a brass plate under a nail; the wooden tag with the painted number below and the chalk number above
The tools
    frame, frames          one wire frame for 2, 3, 4, 5, 6, 8, 10 or 12 parts; all eight in a row on the wall
    strip                  a strip of paper with folds, also the strip of a story
The places
    shop, oven             the long room with its wall, its rail and its floor; the oven
    square, shop_front     the square outside with the shop in the gap between two houses; the shop front alone
    corner                 the corner table with the professor, his tea, and the cushion of Euclid under it
    handcart               the cart of Celia
Guests
    guest, hand            Berta and the ten guests, and the place of the hand

From landing: jump (one step on the counter), clock, tally, cloud. From market: brace, cloth, table, label. From lane: euclid_asleep. From kit: cat, person for Oliver, Alice and Abel.
"""
from fractions import Fraction
from math import ceil, cos, radians, sin

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, clock, cloud, jump, tally  # noqa: F401
from lane import euclid_asleep
from market import brace, cloth, label, table  # noqa: F401

TRAY = 60                                                          # the length of one tray in cm
FRAMES = (2, 3, 4, 5, 6, 8, 10, 12)                                # the eight frames on the wall, from left to right
NAILS = 5                                                          # the last nail of the counter
OAK, OAK_TOP, BRASS, TIN = '#c89a63', '#e3bd86', '#f2c230', '#aebac0'
SPONGE, JAM, CUT = '#f3d79b', '#c9403f', '#452a16'
ICING = dict(rose='#f3a9b8', vanilla='#fff3cf', chocolate='#8d5838', lemon='#f5d93f', nut='#cf9a5c')    # each has its own pattern too
CHERRY, PAINT, BOARD = '#c81e2e', '#1f4f96', '#43352b'             # a cherry; the paint and the chalk ground of a tag
PAPER_A, PAPER_B, CARD = '#fffdf4', '#f4e6bd', '#d9b382'
HIGH, TOP, RIM = 30, 22, 6                                         # the front of a cake, its icing from above, and the tray under it
FULL = HIGH + TOP + RIM                                            # a cake on its tray is FULL * k high


# ---- numbers
def value(number):
    """The exact number as a Fraction. A decimal is read as it is written: 0.99 is 99/100."""
    if isinstance(number, tuple):
        assert len(number) in (2, 3), 'write (3, 4), or (1, 3, 4) for one and three quarters'
        return Fraction(*number) if len(number) == 2 else number[0] + Fraction(*number[1:])
    return Fraction(str(number)) if isinstance(number, float) else Fraction(number)


def _f(number):
    """A number for the SVG: the only place where a length is rounded."""
    return f'{float(number):.2f}'.rstrip('0').rstrip('.')


def fraction(x, y, name, size=26, colour=INK, top_colour=None, bold=True, line=None):
    """A fraction with a level line, and (x, y) is the middle of this line. name: (3, 4), (1, 3, 4), a whole number, or a word such as "?".
    It is 2.2 times size high. size is the height of the type, and 20 is good for a phone. top_colour: another colour for the number above."""
    assert size >= 15, 'a smaller number cannot be read on a phone'
    weight = ' font-weight="700"' if bold else ''
    put = lambda a, b, word, c: f'<text x="{_f(a)}" y="{_f(b)}" font-size="{_f(size)}" text-anchor="middle" fill="{c}"{weight}>{word}</text>'
    if not isinstance(name, tuple):
        return put(x, y + size * .36, name, colour)
    *whole, top, bottom = name
    wide = lambda word: max(1, len(str(word))) * size * .58
    half, g = max(wide(top), wide(bottom)) / 2 + size * .14, ''
    if whole:
        room = wide(whole[0]) + size * .2
        g, x = put(x - half - size * .1, y + size * .36, whole[0], colour), x + room / 2
    return g + (f'<path d="M{_f(x - half)} {_f(y)} H{_f(x + half)}" stroke="{line or colour}" stroke-width="{_f(max(2.2, size * .1))}" stroke-linecap="round"/>'
                + put(x, y - size * .24, top, top_colour or colour) + put(x, y + size * .97, bottom, colour))


# ---- the long cake
def _pattern(kind, x, y, w, h, k):
    """The sign of an icing, in the rectangle with its upper left corner at (x, y). Two icings differ also without colours."""
    x, y, w, h = (float(v) for v in (x, y, w, h))
    if kind == 'rose' or w < 7 * k:
        return ''
    many = lambda each: max(1, round(w / (each * k)))
    if kind == 'chocolate':
        n, rows = many(9) * 2, max(1, round(h / (26 * k)))
        d = ''.join(f'{"L" if i else "M"}{_f(x + w * (i + .5) / (n + 1))} {_f(y + h * (j + (.74 if i % 2 else .26)) / rows)}' for j in range(rows) for i in range(n + 1))
        return f'<path d="{d}" fill="none" stroke="#f6e3c0" stroke-width="{_f(1.9 * k)}" stroke-linejoin="round" stroke-linecap="round"/>'
    n, rows = many(11), max(1, round(h / (11 * k)))
    colour = dict(vanilla='#dba63a', lemon='#a87c00', nut='#6e421c')[kind]
    mark = dict(vanilla='h.1', lemon='l{0} -{1}', nut='l{1} {0} l{1} -{0}')[kind].format(_f(4 * k), _f(4.4 * k))
    shift = dict(vanilla=0, lemon=-2, nut=-4)[kind] * k
    d = ''.join(f'M{_f(x + w * (i + .5) / n + shift)} {_f(y + h * (j + .5) / rows + (2 * k if kind == "lemon" else 0))} {mark}' for i in range(n) for j in range(rows))
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{_f((3.4 if kind == "vanilla" else 2) * k)}" stroke-linecap="round" stroke-linejoin="round"/>'


def _piece(a, b, y, k, kind, front=True):
    """One piece of cake from a to b. It stands on the height y."""
    w, low, line = b - a, y - HIGH * k, _f(max(1.5, 2.1 * k))
    rect = lambda top, h, fill, more='': f'<rect x="{_f(a)}" y="{_f(top)}" width="{_f(w)}" height="{_f(h)}" fill="{fill}" {more}/>'
    edge = f'stroke="{CUT}" stroke-width="{line}" stroke-linejoin="round"'
    if not front:
        top, h = y - (HIGH + TOP) * k, (HIGH + TOP) * k
        return rect(top, h, ICING[kind], edge) + _pattern(kind, a, top + 4 * k, w, h - 8 * k, k)
    g = rect(low, HIGH * k, SPONGE) + rect(low + 15 * k, 5 * k, JAM) + rect(low - TOP * k, TOP * k, ICING[kind])
    n = max(1, round(float(w) / (15 * k)))                          # the icing runs down a little over the front
    step = w / n
    g += f'<path d="M{_f(a)} {_f(low)}' + ''.join(f' q{_f(step / 2)} {_f((15 if i % 2 else 11) * k)} {_f(step)} 0' for i in range(n)) + f' Z" fill="{ICING[kind]}"/>'
    g += _pattern(kind, a, low - TOP * k + 2 * k, w, TOP * k - 3 * k, k)
    return g + f'<path d="M{_f(a)} {_f(low)} H{_f(b)}" stroke="{CUT}" stroke-width="{_f(1.2 * k)}" opacity=".45"/>' + rect(low - TOP * k, (HIGH + TOP) * k, 'none', edge)


def _tray(s, x, y, unit, k, front=True):
    """One tray. Its length is exactly one unit, so that one sees the whole when a part of the cake is gone."""
    a, w, top = _f(x + 1), _f(unit - 2), (HIGH + TOP) * k
    if front:
        s.add(f'<path d="M{a} {_f(y - RIM * k)} h{w} l{_f(-3 * k)} {_f(RIM * k)} h{_f(6 * k + 2 - unit)} Z" fill="{TIN}" stroke="#5d6a71" stroke-width="{_f(max(1.3, 1.6 * k))}" stroke-linejoin="round"/>')
    else:
        s.add(f'<rect x="{a}" y="{_f(y - RIM * k - top - 5 * k)}" width="{w}" height="{_f(top + 10 * k)}" rx="{_f(3 * k)}" fill="{TIN}" stroke="#5d6a71" stroke-width="{_f(max(1.3, 1.6 * k))}"/>')


def _ghost(a, b, y, k):
    return (f'<rect x="{_f(a + 2)}" y="{_f(y - (HIGH + TOP) * k)}" width="{_f(b - a - 4)}" height="{_f((HIGH + TOP) * k)}" fill="#fff" fill-opacity=".35" stroke="{CUT}" '
            f'stroke-width="{_f(max(1.4, 1.8 * k))}" stroke-dasharray="{_f(6 * k)} {_f(5 * k)}"/>')


def _mark(a, b, y, k):
    """A thick line round a marked piece, inside of its edges, so that it never looks longer than it is."""
    out, h = '', (HIGH + TOP) * k
    w = min(4.6 * k, float(b - a) / 4)
    for colour, wide in ((CREAM, w * 1.7), (RUST, w)):
        out += f'<rect x="{_f(a + wide / 2)}" y="{_f(y - h + wide / 2)}" width="{_f(b - a - wide)}" height="{_f(h - wide)}" fill="none" stroke="{colour}" stroke-width="{_f(wide)}"/>'
    return out


def cake(s, x, y, unit, n=1, here=None, k=1.0, whole=0, mark=(), moved=None, again=1, icing='rose', gone='ghost', gap=0, tray=True, trays=None, front=True):
    """Long cakes end to end. The left end, nail 0, is at x, and the tray stands on the height y. One cake is unit long and, with its tray, FULL * k high.
    n: each cut cake has n equal parts, and n is 1 or a number of FRAMES. whole: so many cakes before them are not cut, for 3 2/5.
    here: the parts that are there. None is all of one cake, a number is the first ones (7 with n = 4 is 7/4), a set names them.
    mark: parts with a thick line. moved: {part: (dx, dy)}, a part that somebody has moved; its old place stays empty.
    again: each part is cut again into so many (dashed lines), or {part: so many} for the parts that are cut again.
    icing: a name of ICING, or {part: name}. gone: "ghost" draws a dashed line round a part that is not there, "none" draws only the tray.
    gap: free room between two parts, for parts that lie apart; not on the counter. tray False: without trays. trays: how many, if more than needed.
    front False: the same cake from above, for a frame that lies on it.
    It returns at(i) for the part i: (left end, middle, right end) on the sheet. at(0) is the last uncut cake."""
    assert n == 1 or n in FRAMES, f'there is no frame for {n} parts'
    assert gone in ('ghost', 'none') and whole >= 0
    here = set(range(1, n + 1)) if here is None and (n > 1 or not whole) else set(range(1, (here or 0) + 1)) if here is None or isinstance(here, int) else set(here)
    assert all(i >= 1 for i in here), 'the parts have the numbers 1, 2, 3, ...'
    moved, mark = moved or {}, set(mark)
    assert mark <= here and set(moved) <= here, 'one can only mark or move a part that is there'
    cut = ceil(Fraction(max(here, default=0), n))
    trays = trays or max(1, whole + cut)
    assert trays >= whole + cut, 'there are more cakes than trays'
    unit, x = value(unit), value(x)

    def place(i):
        if i <= 0:
            return x + unit * (whole - 1 + i), x + unit * (whole + i)
        left = x + unit * (whole + Fraction(i - 1, n)) + (i - 1) * value(gap)
        return left, left + unit / n
    base = value(y)
    low = base - value(RIM * k) if tray else base
    if tray:
        last = place(n * max(1, trays - whole))[1] if gap else None
        for i in range(trays if not gap else 1):
            _tray(s, x + unit * i, base, last - x if gap else unit, k, front)
    for i in range(whole):
        a, b = x + unit * i, x + unit * (i + 1)
        s.add(_piece(a, b, low, k, icing if isinstance(icing, str) else icing.get(0, 'rose'), front))
    for i in range(1, n * (trays - whole) + 1):
        a, b = place(i)
        if i not in here or i in moved:
            if gone == 'ghost':
                s.add(_ghost(a, b, low, k))
            if i not in here:
                continue
    for i in sorted(here, key=lambda i: (i in moved, i)):
        a, b = place(i)
        dx, dy = (value(v) for v in moved.get(i, (0, 0)))
        a, b, low_i = a + dx, b + dx, low + dy
        s.add(_piece(a, b, low_i, k, icing if isinstance(icing, str) else icing.get(i, 'rose'), front))
        m = again if isinstance(again, int) else again.get(i, 1)
        for j in range(1, m):
            c = a + (b - a) * Fraction(j, m)
            for colour, wide, dash in ((CREAM, 5, ''), (RUST, 2.8, f'stroke-dasharray="{_f(5 * k)} {_f(4 * k)}"')):
                s.add(f'<path d="M{_f(c)} {_f(low_i - (HIGH + TOP) * k)} V{_f(low_i)}" stroke="{colour}" stroke-width="{_f(min(wide * k, float(b - a) / m / 3))}" {dash}/>')
        if i in mark:
            s.add(_mark(a, b, low_i, k))

    def at(i):
        a, b = place(i)
        dx = value(moved.get(i, (0, 0))[0])
        return float(a + dx), float((a + b) / 2 + dx), float(b + dx)
    return at


def pieces(s, x, y, unit, sizes, icings=None, k=1.0, tray=True, trays=None, mark=(), front=True):
    """Pieces of any sizes end to end, from x on: pieces(s, x, y, unit, [(1, 2), (1, 3)]) is a half and a third, and together they end at 5/6.
    icings: one name of ICING for each piece; without it two neighbours differ. It returns at(i) as cake does, for i = 1, 2, ..."""
    sizes = [value(size) for size in sizes]
    assert all(size > 0 for size in sizes)
    icings = icings or [('rose', 'lemon', 'vanilla')[i % 3] for i in range(len(sizes))]
    unit, left, base = value(unit), value(x), value(y)
    ends = []
    for size in sizes:
        ends.append((left, left + unit * size))
        left += unit * size
    if tray:
        for i in range(trays or max(1, ceil(sum(sizes)))):
            _tray(s, value(x) + unit * i, base, unit, k, front)
    low = base - value(RIM * k) if tray else base
    for i, ((a, b), kind) in enumerate(zip(ends, icings, strict=True), 1):
        s.add(_piece(a, b, low, k, kind, front) + (_mark(a, b, low, k) if i in mark else ''))
    return lambda i: (float(ends[i - 1][0]), float(sum(ends[i - 1]) / 2), float(ends[i - 1][1]))


def box(s, x, y, unit, holds=1, k=1.0, lid='open', name=None, size=22):
    """A box of card from the side, cut open at the front. Inside it is exactly as long as the part of a cake that it holds: (1, 2), (3, 4), (2, 10), 1.
    (x, y) is the lower left corner of the room inside, so draw the cake after it with the same x, y and unit, and with tray=False.
    lid: "open" (it stands up at the right), "shut", "high" (it sits on something that is too much) or None. name: a number or a word on a paper label under the box.
    It returns (left end, middle, right end) of the room inside."""
    assert lid in ('open', 'shut', 'high', None)
    a, w = value(x), value(unit) * value(holds)
    b, h, t = a + w, (HIGH + TOP + 8) * k, 5 * k
    look = f'stroke="{DARK}" stroke-width="{_f(2.2 * k)}" stroke-linejoin="round"'
    s.add(f'<rect x="{_f(a)}" y="{_f(y - h)}" width="{_f(w)}" height="{_f(h)}" fill="#ecd3ab"/>'
          f'<path d="M{_f(float(a) - t)} {_f(y - h)} H{_f(a)} V{_f(y)} H{_f(b)} V{_f(y - h)} H{_f(float(b) + t)} V{_f(y + t)} H{_f(float(a) - t)} Z" fill="{CARD}" {look}/>')
    top, a, b = y - h, float(a), float(b)
    if lid == 'open':
        s.add(f'<path d="M{_f(b + t)} {_f(top)} L{_f(b + t + 20 * k)} {_f(top - 34 * k)} l{_f(6 * k)} {_f(3 * k)} L{_f(b + t + 7 * k)} {_f(top + 2 * k)} Z" fill="{CARD}" {look}/>')
    elif lid:
        up, turn = (16 * k, -5) if lid == 'high' else (0, 0)
        s.add(f'<rect x="{_f(a - t - 2 * k)}" y="{_f(top - up - 9 * k)}" width="{_f(b - a + 2 * t + 4 * k)}" height="{_f(10 * k)}" rx="2" fill="#c79a5f" {look} transform="rotate({turn} {_f((a + b) / 2)} {_f(top - up)})"/>')
    if name is not None:
        room = size * (2.5 if isinstance(name, tuple) else 1.5)
        wide = size * (2.6 if isinstance(name, tuple) and len(name) == 3 else 1.7 if isinstance(name, tuple) else max(1.5, len(str(name)) * .62 + .6))
        s.add(f'<rect x="{_f((a + b - wide) / 2)}" y="{_f(y + t + 5)}" width="{_f(wide)}" height="{_f(room)}" rx="4" fill="{CREAM}" stroke="{DARK}" stroke-width="2"/>' + fraction((a + b) / 2, y + t + 5 + room / 2, name, size))
    return a, (a + b) / 2, b


# ---- the square cake
def square_cake(s, x, y, unit, columns=1, rows=1, here=None, icing='rose', chocolate=0, cherries=0, mark=(), gap=0, tray=True, words=None, size=20):
    """The square cake from above, unit x unit, with its upper left corner at (x, y). It is cut into columns (lines from top to bottom) and rows (lines from left to right).
    here: None for all pieces, a number (row by row, as one reads), or a set of (row, column), which start at 1. What is not there is a dashed line on the tray.
    icing: a name of ICING or {(row, column): name}. chocolate: so many columns from the left have chocolate. cherries: so many rows from the top have cherries, one on each piece.
    mark: pieces with a thick line. gap: free room between the pieces. words: {(row, column): text}. It returns at(row, column), the middle of a piece."""
    for n in (columns, rows):
        assert n == 1 or n in FRAMES, f'there is no frame for {n} parts'
    assert 0 <= chocolate <= columns and 0 <= cherries <= rows
    every = [(row, column) for row in range(1, rows + 1) for column in range(1, columns + 1)]
    here = set(every if here is None else every[:here] if isinstance(here, int) else here)
    assert here <= set(every) and set(mark) <= here, f'there is no piece {sorted((here | set(mark)) - set(every))}'
    unit, gap = value(unit), value(gap)
    w, h = unit / columns, unit / rows
    at = lambda row, column: (float(x + (column - 1) * (w + gap) + w / 2), float(y + (row - 1) * (h + gap) + h / 2))
    if tray:
        s.add(f'<rect x="{_f(x - 7)}" y="{_f(y - 7)}" width="{_f(unit + (columns - 1) * gap + 14)}" height="{_f(unit + (rows - 1) * gap + 14)}" rx="6" fill="{TIN}" stroke="#5d6a71" stroke-width="2.2"/>')
    for row, column in every:
        mx, my = at(row, column)
        a, b, w1, h1 = mx - float(w) / 2, my - float(h) / 2, float(w), float(h)
        if (row, column) not in here:
            s.add(f'<rect x="{_f(a + 2.5)}" y="{_f(b + 2.5)}" width="{_f(w1 - 5)}" height="{_f(h1 - 5)}" fill="#fff" fill-opacity=".3" stroke="{CUT}" stroke-width="1.8" stroke-dasharray="6 5"/>')
            continue
        kind = 'chocolate' if column <= chocolate else icing if isinstance(icing, str) else icing.get((row, column), 'rose')
        s.add(f'<rect x="{_f(a)}" y="{_f(b)}" width="{_f(w1)}" height="{_f(h1)}" fill="{ICING[kind]}" stroke="{CUT}" stroke-width="2.2"/>')
        if row > cherries and not (words and (row, column) in words):
            s.add(_pattern(kind, a + 3, b + 4, w1 - 6, h1 - 8, 1))
        if row <= cherries:
            r = min(w1, h1) * (.27 if not (words and (row, column) in words) else .16)
            u = mx if not (words and (row, column) in words) else a + w1 - r * 1.5
            v = my if u == mx else b + r * 1.6
            s.add(f'<path d="M{_f(u)} {_f(v - r * .8)} q{_f(r * .1)} {_f(-r * .7)} {_f(r * .9)} {_f(-r * .7)}" fill="none" stroke="#2e6b35" stroke-width="{_f(max(2, r * .2))}" stroke-linecap="round"/>'
                  f'<circle cx="{_f(u)}" cy="{_f(v + r * .1)}" r="{_f(r)}" fill="{CHERRY}" stroke="{CREAM}" stroke-width="2"/><circle cx="{_f(u - r * .35)}" cy="{_f(v - r * .25)}" r="{_f(r * .2)}" fill="#fff"/>')
        if words and (row, column) in words:
            s.add(fraction(mx, my, words[row, column], size, CREAM if kind == 'chocolate' else INK))
    for row, column in mark:
        mx, my = at(row, column)
        for colour, wide in ((CREAM, 8), (RUST, 4.6)):
            s.add(f'<rect x="{_f(mx - float(w) / 2 + wide / 2)}" y="{_f(my - float(h) / 2 + wide / 2)}" width="{_f(float(w) - wide)}" height="{_f(float(h) - wide)}" fill="none" stroke="{colour}" stroke-width="{wide}"/>')
    return at


# ---- the counter
def nail(x, y, k=1.0):
    """One brass nail from the front."""
    return f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(7.5 * k)}" fill="{BRASS}" stroke="{DARK}" stroke-width="{_f(2 * k)}"/><circle cx="{_f(x - 2.2 * k)}" cy="{_f(y - 2.4 * k)}" r="{_f(2 * k)}" fill="#fff" opacity=".85"/>'


def counter(s, x0, y, unit, last=NAILS, steps=0, labels=True, size=24, front=76, paper=False):
    """The oak counter from the front, and it is the number line: nail 0 is at x0, and its top is at the height y, so a cake stands with y. unit is the distance of two nails.
    last: the last nail that one sees. The counter ends at nail 5, and with a smaller last it goes on to the right edge of the sheet.
    steps: small lines that cut each unit into so many equal spaces; 12 is for the twelfths. labels: True, False, or a set of the nails that have their number.
    front: how far the front goes down, 76 or more with numbers. paper: the counter of paper for the home, 1 m 20 cm long, with the same numbers.
    It returns at(number), the x of any number: at(1), at((3, 4)), at((1, 3, 4)), at(0.99). Steps over the counter: jump(s, at(0), at((1, 4)), y - 6, 24)."""
    assert 1 <= last <= NAILS, 'the counter has the nails 0 to 5'
    x0, unit = value(x0), value(unit)

    def at(number):
        number = value(number)
        assert 0 <= number <= NAILS, f'{number} is not on the counter'
        return float(x0 + unit * number)
    ends = last == NAILS
    left, right = at(0) - 14, at(last) + 14 if ends else s.w + 6
    if paper:
        s.add(f'<rect x="{_f(at(0))}" y="{_f(y)}" width="{_f((at(NAILS) if ends else right) - at(0))}" height="{_f(front)}" fill="{PAPER_A}" stroke="{DARK}" stroke-width="2"/>')
    else:
        s.rect(left + 8, y + 24, right - left - 16, front - 24, OAK, DARK, 2)
        for i in range(1, int((front - 24) // 30) + 1):
            s.line(left + 9, y + 24 + 30 * i, right - 9, y + 24 + 30 * i, '#a87b47', 1.5)
        s.rect(left, y, right - left, 26, OAK_TOP, DARK, 2.4, r=3)
    for i in range(last * steps + 1 if steps else 0):
        a = at(Fraction(i, steps))
        s.line(a, y + 1.5, a, y + (21 if steps <= 6 else 17), DARK, 2.2)
    for n in range(last + 1):
        a = at(n)
        s.line(a, y, a, y + 13, DARK, 2.6)
        s.add(f'<circle cx="{_f(a)}" cy="{_f(y + 14)}" r="6" fill="{INK}"/>' if paper else nail(a, y + 14))
        if labels is True or n in (labels or ()):
            if not paper:
                s.add(f'<rect x="{_f(a - size * .62)}" y="{_f(y + 31)}" width="{_f(size * 1.24)}" height="{_f(size * 1.3)}" rx="5" fill="{CREAM}" stroke="{DARK}" stroke-width="1.6"/>')
            inside = size * .45 * ((n == 0) - (n == NAILS)) if paper else 0    # the first and the last number stay on the paper
            s.text(a + inside, y + 31 + size, str(n), size=size, bold=True)
    return at


def point(s, x, y1, y2, colour=RUST, head=True):
    """A dashed line straight down from the end of a cake to its number: point(s, at((3, 4)), y - 60, y + 20). head: an arrow at its lower end."""
    s.add(f'<path d="M{_f(x)} {_f(y1)} V{_f(y2 - (11 if head else 0))}" stroke="{CREAM}" stroke-width="6.5"/><path d="M{_f(x)} {_f(y1)} V{_f(y2 - (11 if head else 0))}" stroke="{colour}" stroke-width="3.2" stroke-dasharray="7 5"/>')
    if head:
        s.add(f'<path d="M{_f(x)} {_f(y2)} l-8 -14 h16 Z" fill="{colour}" stroke="{CREAM}" stroke-width="1.5"/>')


def string(s, x1, x2, y, colour=RUST):
    """A string from x1 to x2 with a knot at each end: a length that one can carry to another place."""
    s.add(f'<path d="M{_f(x1)} {_f(y)} H{_f(x2)}" stroke="{INK}" stroke-width="7" stroke-linecap="butt"/><path d="M{_f(x1)} {_f(y)} H{_f(x2)}" stroke="{colour}" stroke-width="4.4" stroke-dasharray="9 2"/>')
    for x, side in ((x1, 1), (x2, -1)):
        s.add(f'<circle cx="{_f(x + 5 * side)}" cy="{_f(y)}" r="6" fill="{colour}" stroke="{INK}" stroke-width="2"/>')


def plate(s, x, y, name, size=22):
    """A brass plate with a number; (x, y) is the nail from which it hangs, or any place to which it belongs. It returns the y for a second plate below it."""
    wide, high = size * (3 if isinstance(name, tuple) and len(name) == 3 else 2 if isinstance(name, tuple) else 1.5), size * (2.6 if isinstance(name, tuple) else 1.5)
    s.add(f'<path d="M{_f(x)} {_f(y)} L{_f(x - wide * .3)} {_f(y + 12)} H{_f(x + wide * .3)} Z" fill="none" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"/>'
          f'<rect x="{_f(x - wide / 2)}" y="{_f(y + 11)}" width="{_f(wide)}" height="{_f(high)}" rx="5" fill="{BRASS}" stroke="{DARK}" stroke-width="2.2"/><path d="M{_f(x - wide / 2 + 5)} {_f(y + 15)} H{_f(x + wide / 2 - 5)}" stroke="#fff3bd" stroke-width="2.4" stroke-linecap="round"/>'
          + fraction(x, y + 12 + high / 2, name, size))
    return y + 11 + high


# ---- the tag
def tag(x, y, top, bottom, k=1.0, gold=False, wiped=False):
    """The small wooden tag, 54 x 88 times k; it stands on (x, y). The number below its line is painted: blue on cream paint. The number above is chalk on dark wood, because it changes.
    top or bottom can be "" (nothing there yet) or "?". wiped: one sees that there was another number before this one. gold: Fabian wrote it with gold paint.
    The type is 34 k high, so for a phone k is .8 or more on a sheet of 700; k = .55 is the smallest."""
    assert k >= .55, 'nobody can read this tag on a phone'
    wide = 30 + 6 * max(0, max(len(str(top)), len(str(bottom))) - 2)
    g = f'<g transform="translate({_f(x)} {_f(y)}) scale({k})" stroke-linejoin="round" stroke-linecap="round"><path d="M{-wide + 6} 0 L{-wide + 12} -9 H{wide - 12} L{wide - 6} 0 Z" fill="{WOOD}" stroke="{DARK}" stroke-width="2.4"/>'
    g += f'<path d="M{3 - wide} -6 V-82 Q{3 - wide} -88 {9 - wide} -88 H{wide - 9} Q{wide - 3} -88 {wide - 3} -82 V-6 Z" fill="{BOARD}" stroke="{DARK}" stroke-width="3.6"/>'
    g += f'<path d="M{6 - wide} -45 H{wide - 6} V-9 H{6 - wide} Z" fill="{"#7a2230" if gold else CREAM}"/>'
    if wiped:
        g += '<path d="M-15 -60 q7 -10 14 -5 t15 -6 M-12 -71 q8 -7 13 -2 t11 -4" fill="none" stroke="#fffdf7" stroke-width="7" opacity=".28"/>'
    g += f'<path d="M{6 - wide} -45 H{wide - 6}" stroke="{GOLD if gold else WOOD}" stroke-width="5"/>'
    write = lambda word, v, colour, more: f'<text y="{v}" font-size="34" font-weight="700" text-anchor="middle" fill="{colour}" {more}>{word}</text>'
    if gold:
        g += write(top, -53, GOLD, '') + write(bottom, -14, GOLD, '') + f'<path d="M{wide - 14} -50 q9 5 5 11 q-7 2 -5 -5" fill="none" stroke="{GOLD}" stroke-width="2.2"/>'
    else:
        g += write(top, -53, '#fffdf7', 'stroke="#fffdf7" stroke-width=".8"')
        if top != '':                                               # chalk dust lies on the line
            g += '<path d="M-12 -50 h.1 M-3 -49 h.1 M7 -50 h.1 M14 -49 h.1" stroke="#fffdf7" stroke-width="2.4"/>'
        g += write(bottom, -14, PAINT, '')
    return g + '</g>'


# ---- the wire frames
def frame(x, y, size, n, turn=0, k=1.0, wood=True, colour='#2f4a5c'):
    """One wire frame for n parts. Its opening is size x size with the upper left corner at (x, y), so with size = unit it fits exactly on a cake, and with cake(..., front=False) one sees through it.
    It has n - 1 wires, from top to bottom. turn = 1: the same frame after a quarter turn, and the wires go from left to right. wood False: only the wires.
    Two frames on each other are frame(x, y, a, 3) + frame(x, y, a, 4, 1). Lay a frame with its middle on a long cake: y = middle of the cake - unit / 2."""
    assert n in FRAMES, f'Berta has no frame for {n} parts'
    x, y, a = value(x), value(y), value(size)
    g, t = '', 9 * k
    if wood:
        o = float(a) + 2 * t
        g += (f'<path fill-rule="evenodd" d="M{_f(float(x) - t)} {_f(float(y) - t)} h{_f(o)} v{_f(o)} h{_f(-o)} Z M{_f(x)} {_f(y)} v{_f(a)} h{_f(a)} v{_f(-a)} Z" fill="#a9713d" stroke="{DARK}" stroke-width="{_f(1.8 * max(k, .7))}" stroke-linejoin="round"/>')
        g += ''.join(f'<path d="M{_f(float(x) + u * float(a) - (t if u == 0 else 0))} {_f(float(y) + v * float(a) - (t if v == 0 else 0))} l{_f(t)} {_f(t if u == v else -t)}" transform="translate(0 {_f(0 if u == v else t)})" stroke="{DARK}" stroke-width="1.2"/>'
                     for u in (0, 1) for v in (0, 1))
    wires = [a * Fraction(i, n) for i in range(1, n)]
    assert len(wires) == n - 1
    d = ''.join(f'M{_f(x)} {_f(y + w)} h{_f(a)}' if turn % 2 else f'M{_f(x + w)} {_f(y)} v{_f(a)}' for w in wires)
    wide = max(1.3, 2.6 * k)
    return g + f'<path d="{d}" stroke="#fff" stroke-width="{_f(wide * 2)}" opacity=".7"/><path d="{d}" stroke="{colour}" stroke-width="{_f(wide)}"/>'


def frames(s, x, y, width=640, gone=(), mark=(), labels=True, size=20):
    """The eight frames in a row on the wall, from 2 to 12. x is the left end of the rail, y its height; the row is width wide.
    On a phone a child reads the numbers here; where the wires must be counted, draw this frame alone and large.
    gone: frames that somebody has taken; one sees only the hook. mark: frames with a thick line. It returns at(n), the middle of this frame and the length of its opening."""
    assert set(gone) | set(mark) <= set(FRAMES), 'there are eight frames'
    assert width >= 560, 'in a smaller row the wires of 12 run together: draw some frames alone with frame'
    each, k = width / len(FRAMES), width / 1000
    opening = each - 18 * k - 6
    at = lambda n: (x + each * (FRAMES.index(n) + .5), y + 20 + 9 * k + opening / 2, opening)
    s.rect(x - 6, y - 5, width + 12, 9, WOOD, DARK, 1.8, r=3)
    for n in FRAMES:
        a, b, _ = at(n)
        s.add(f'<path d="M{_f(a)} {_f(y)} v9 q0 6 -5 6" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>')
        if n not in gone:
            s.add(f'<path d="M{_f(a - 15)} {_f(b - opening / 2 - 9 * k)} L{_f(a)} {_f(y + 9)} L{_f(a + 15)} {_f(b - opening / 2 - 9 * k)}" fill="none" stroke="{DARK}" stroke-width="2"/>'
                  f'<rect x="{_f(a - opening / 2)}" y="{_f(b - opening / 2)}" width="{_f(opening)}" height="{_f(opening)}" fill="#fffaf0"/>' + frame(a - opening / 2, b - opening / 2, opening, n, k=k))
            if n in mark:
                s.rect(a - opening / 2 - 10 * k - 2, b - opening / 2 - 10 * k - 2, opening + 20 * k + 4, opening + 20 * k + 4, 'none', RUST, 4.5, r=3)
        if labels:
            s.text(a, b + opening / 2 + 9 * k + size + 2, str(n), size=size, bold=True)
    return at


# ---- paper
def strip(s, x, y, unit, n=1, mark=(), h=44, total=1, folds='fold', away=0, words=None, size=22, colour='#f0b45c'):
    """A strip of paper that is as long as a tray: its left end is at x, its upper edge at y, and it is unit long and h high. n equal parts; each number is permitted, also 7.
    total: how many wholes long it is, for 7/4 on one strip take total=(7, 4); then n is still the number of parts in one whole.
    mark: the parts with colour and hatching, as a number (the first ones) or a set. folds: "fold" (dashes, and each second part is a little darker), "line" (the parts of a story) or None.
    away: so many parts at the right end are folded back; one sees their place as a dashed line. words: {part: word or number}, for example {1: (1, 4)}.
    It returns at(i): (left end, middle, right end) of the part i. A curly line with a number: brace(s, at(1)[0], at(3)[2], y - 6, "15")."""
    assert folds in ('fold', 'line', None) and n >= 1
    parts = value(total) * n
    assert parts.denominator == 1, 'the strip must end where a part ends'
    parts, unit, x = int(parts), value(unit), value(x)
    mark = set(range(1, mark + 1)) if isinstance(mark, int) else set(mark)
    assert mark <= set(range(1, parts + 1)) and 0 <= away < parts
    place = lambda i: (x + unit * Fraction(i - 1, n), x + unit * Fraction(i, n))
    shown = parts - away
    s.add(f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(unit * Fraction(shown, n))}" height="{_f(h)}" fill="{PAPER_A}"/>')
    for i in range(1, parts + 1):
        a, b = place(i)
        if i > shown:
            continue
        if i in mark or folds == 'fold' and i % 2 == 0:
            s.add(f'<rect x="{_f(a)}" y="{_f(y)}" width="{_f(b - a)}" height="{_f(h)}" fill="{colour if i in mark else PAPER_B}"/>')
        if i in mark:                                               # the hatching starts again in each part, so each part looks the same
            lines, w = '', float(b - a)
            m = max(1, round(w / 13))
            for j in range(m):
                u = float(a) + w * (j + .5) / m
                lines += f'M{_f(u - min(4, w / m / 3))} {_f(y + h - 5)} L{_f(u + min(4, w / m / 3))} {_f(y + 5)}'
            s.add(f'<path d="{lines}" stroke="#b5651d" stroke-width="1.7" opacity=".55"/>')
    for i in range(1, shown):
        b = place(i)[1]
        if folds:
            s.add(f'<path d="M{_f(b)} {_f(y)} V{_f(y + h)}" stroke="{INK}" stroke-width="{2.4 if folds == "line" else 2}" {"" if folds == "line" else "stroke-dasharray=" + chr(34) + "6 4" + chr(34)}/>')
    a, b, e = x, place(shown)[1], place(parts)[1]
    s.add(f'<rect x="{_f(a)}" y="{_f(y)}" width="{_f(b - a)}" height="{_f(h)}" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    if away:
        s.add(f'<path d="M{_f(b)} {_f(y)} H{_f(e)} V{_f(y + h)} H{_f(b)}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>'
              f'<path d="M{_f(b)} {_f(y)} L{_f(float(b) - 9)} {_f(y + 5)} V{_f(y + h + 5)} L{_f(b)} {_f(y + h)} Z" fill="#d8c48f" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    for i, word in (words or {}).items():
        a, b = place(i)
        if i in mark:
            wide = size * (1.7 if isinstance(word, tuple) else len(str(word)) * .6 + .5)
            high = size * 2.3 if isinstance(word, tuple) else size * 1.3
            s.add(f'<rect x="{_f((a + b) / 2 - value(round(wide / 2, 2)))}" y="{_f(y + h / 2 - high / 2)}" width="{_f(wide)}" height="{_f(high)}" rx="4" fill="{PAPER_A}"/>')
        s.add(fraction(float((a + b) / 2), y + h / 2, word, size))
    return lambda i: tuple(float(v) for v in (place(i)[0], sum(place(i)) / 2, place(i)[1]))


# ---- the places
def shop(s, ground=300, rail=True, lamp=True):
    """The long narrow room of the cake shop: a warm wall, wooden boards, a floor of tiles. People stand on the height ground. Draw frames, the counter and the corner table on it.
    rail: a shelf with plates and a jar near the ceiling; leave it out if the eight frames hang there. lamp: two lamps."""
    s.rect(0, 0, s.w, s.h, '#f8ead0')
    for x in range(0, s.w, 44):
        s.line(x + 22, 0, x + 22, ground, '#f1dcb6', 7)
    top = ground - 70
    s.rect(0, top, s.w, 70, '#9fbfae')
    for x in range(36, s.w, 72):
        s.rect(x - 28, top + 14, 56, 44, 'none', '#7c9f8d', 2, r=3)
    s.rect(-4, top - 7, s.w + 8, 9, '#6f9380', '#4f7261', 1.5)
    s.rect(0, ground, s.w, s.h - ground, '#e9d8bd')
    for row, y in enumerate(range(ground, s.h, 26)):
        for x in range(-26 if row % 2 else 0, s.w, 52):
            s.rect(max(x, 0), y, min(26, x + 26, s.w - x), min(26, s.h - y), '#cf9f7c')
    s.line(0, ground, s.w, ground, DARK, 2.4)
    if rail:
        for x0 in (s.w * .06, s.w * .66):
            s.rect(x0, 78, s.w * .28, 8, WOOD, DARK, 1.8)
            for i, c in enumerate(('#7fa8c9', '#fffaf0', '#d98a8a')):
                s.add(f'<circle cx="{_f(x0 + 30 + 44 * i)}" cy="58" r="19" fill="{c}" stroke="{INK}" stroke-width="2"/><circle cx="{_f(x0 + 30 + 44 * i)}" cy="58" r="11" fill="none" stroke="{INK}" stroke-width="1.3" opacity=".5"/>')
            s.add(f'<path d="M{_f(x0 + 150)} 78 V50 Q{_f(x0 + 150)} 44 {_f(x0 + 156)} 44 h18 q6 0 6 6 V78 Z" fill="#f4dfa8" stroke="{INK}" stroke-width="2"/><rect x="{_f(x0 + 152)}" y="36" width="26" height="9" rx="3" fill="{RUST}" stroke="{INK}" stroke-width="1.8"/>')
    if lamp:
        for x in (s.w * .42, s.w * .58):
            s.add(f'<path d="M{_f(x)} 0 V30" stroke="{INK}" stroke-width="2.4"/><circle cx="{_f(x)}" cy="52" r="8" fill="#fff6c9" stroke="{INK}" stroke-width="1.6"/><path d="M{_f(x - 24)} 50 Q{_f(x - 20)} 28 {_f(x)} 28 Q{_f(x + 20)} 28 {_f(x + 24)} 50 Z" fill="#c9503f" stroke="{INK}" stroke-width="2"/>')


def oven(x, y, k=1.0):
    """Berta's oven of bricks, 150 x 190 times k; it stands on (x, y). It is shut, and one sees the warm light through its small window."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-30 -140 V-196 H30 V-140 Z" fill="#b76a4c"/><path d="M-75 0 V-96 Q-72 -160 0 -160 Q72 -160 75 -96 V0 Z" fill="#c87c5a"/>'
    g += '<path d="M-74 -24 H74 M-74 -48 H-46 M46 -48 H74 M-74 -72 H-46 M46 -72 H74 M-74 -96 H-46 M46 -96 H74 M-66 -122 H-40 M40 -122 H66 M-50 -24 V0 M0 -24 V0 M50 -24 V0 M-60 -48 V-24 M60 -48 V-24 M-60 -96 V-72 M60 -96 V-72 M-20 -160 V-140 M20 -160 V-140" fill="none" stroke="#8f4c33" stroke-width="1.6"/>'
    return g + f'<path d="M-46 -34 V-92 Q-46 -128 0 -128 Q46 -128 46 -92 V-34 Z" fill="#3b3a36"/><path d="M-28 -66 V-88 Q-28 -108 0 -108 Q28 -108 28 -88 V-66 Z" fill="#ffb84d"/><path d="M0 -108 V-66 M-28 -84 H28" stroke-width="2"/><path d="M-20 -48 H20" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/></g>'


def shop_front(x, y, k=1.0, wide=1.0):
    """The cake shop from outside, 118 x 260 times k; (x, y) is the middle of its base. One door, one narrow window with a cake, a striped roof over it, and the sign with the cut cake. wide 1 is as narrow as the plan wants it."""
    w = 59 * wide
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M{-w} 0 V-214 H{w} V0 Z" fill="#f6c9cf"/><path d="M{-w - 4} -212 L0 -262 L{w + 4} -212 Z" fill="#c9503f"/>'
    g += f'<rect x="{-w + 8}" y="-98" width="{w - 14}" height="98" fill="#4f7f6d"/><rect x="{-w + 16}" y="-88" width="{w - 30}" height="42" fill="#fbdc86"/><circle cx="-13" cy="-36" r="3.4" fill="{GOLD}"/>'
    g += f'<rect x="4" y="-92" width="{w - 12}" height="58" fill="#fff6d8"/><path d="M{4 + (w - 12) * .12:.1f} -40 v-15 h{(w - 12) * .76:.1f} v15 Z" fill="{SPONGE}" stroke-width="1.8"/><path d="M{4 + (w - 12) * .12:.1f} -55 v-7 h{(w - 12) * .76:.1f} v7 Z" fill="{ICING["rose"]}" stroke-width="1.8"/><rect x="2" y="-34" width="{w - 8}" height="7" fill="{WOOD}"/>'
    n = 8
    for i in range(n):
        a, b = -w - 6 + (2 * w + 12) * i / n, -w - 6 + (2 * w + 12) * (i + 1) / n
        g += f'<path d="M{a * .92:.1f} -126 L{a:.1f} -98 q{(b - a) / 2:.1f} 9 {b - a:.1f} 0 L{b * .92:.1f} -126 Z" fill="{"#fff" if i % 2 else RUST}" stroke-width="1.6"/>'
    g += f'<g transform="translate(0 -168)"><rect x="-44" y="-30" width="88" height="56" rx="7" fill="{CREAM}"/><path d="M-32 14 V-2 H32 V14 Z" fill="{SPONGE}" stroke-width="2"/><path d="M-32 7 H32" stroke="{JAM}" stroke-width="3.4"/><path d="M-32 -2 V-14 H32 V-2 Z" fill="{ICING["rose"]}" stroke-width="2"/>'
    return g + '<path d="M-10.67 -14 V14 M10.67 -14 V14" stroke-width="2.4"/></g></g>'


def _house(x, y, w, h, wall, k=1.0):
    g = f'<g transform="translate({_f(x)} {_f(y)}) scale({k})" stroke="{DARK}" stroke-width="2.2" stroke-linejoin="round"><rect x="0" y="{-h}" width="{w}" height="{h}" fill="{wall}"/><path d="M-10 {-h} L18 {-h - 48} H{w - 18} L{w + 10} {-h} Z" fill="#c9503f"/>'
    g += f'<path d="M1 {-h - 15} H{w - 1} M9 {-h - 31} H{w - 9}" stroke="#93331f" stroke-width="1.6"/>'
    for i in range(max(1, int(w // 62))):
        a = (i + .5) * w / max(1, int(w // 62)) - 15
        for v in (h - 22, h - 86):
            if v > 44:
                g += f'<rect x="{a:.1f}" y="{-v}" width="30" height="36" fill="#bfe0ea"/><path d="M{a + 15:.1f} {-v} v36 M{a:.1f} {-v + 18} h30" stroke-width="1.6"/>'
    return g + '</g>'


def square(s, ground=280, at=None, k=1.0):
    """The square outside: sky, a row of houses with red roofs, and in the gap between two of them the narrow cake shop, with its middle at the x "at". People stand on the height ground or below."""
    at = s.w / 2 if at is None else at
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(s.w * .16, 40, .9), cloud(s.w * .84, 58, .7))
    foot, half = ground - 24, 59 * k
    for i, (w, h, wall) in enumerate(((150, 150, '#fdf3dc'), (130, 126, '#e7ecd9'), (160, 160, '#f7e0c0'), (140, 136, '#e5edf1'))):
        left = at - half - 12 * k - sum((150, 130, 160, 140)[:i + 1]) * k - 22 * k * i
        if left + w * k > -20:
            s.add(_house(left, foot, w, h, wall, k))
        right = at + half + 12 * k + sum((160, 140, 150, 130)[:i]) * k + 22 * k * i
        if right < s.w + 20:
            s.add(_house(right, foot, (160, 140, 150, 130)[i], h + 6, ('#e7ecd9', '#fdf3dc', '#e5edf1', '#f7e0c0')[i], k))
    s.add(shop_front(at, foot, k))
    s.rect(0, foot, s.w, s.h - foot, '#dccdb2')
    s.line(0, foot, s.w, foot, DARK, 2.2)
    for row, y in enumerate(range(foot + 20, s.h, 24)):
        for x in range(20 + 45 * (row % 2), s.w, 90):
            s.path(f'M{x} {y} h26', stroke='#bba682', width=2.6, opacity=0, extra='stroke-linecap="round"')


def _abel_sits(x, y, k, look):
    """The professor on his chair; (x, y) is the floor under the seat."""
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke-linecap="round" stroke-linejoin="round"><path d="M-20 0 L-17 -40 V-104 M20 0 V-40" fill="none" stroke="{DARK}" stroke-width="6"/><path d="M-17 -96 v44" stroke="{WOOD}" stroke-width="3"/>'
    g += f'<path d="M4 -46 H34 V-4 h7" fill="none" stroke="{INK}" stroke-width="10"/>'
    g += f'<g transform="translate(2 -34)">{kit.person(("abel", dict(h=106, legs=WOOD)), 0, 0, 1, 1, 6)}</g><rect x="-22" y="-43" width="46" height="8" rx="2" fill="{WOOD}" stroke="{DARK}" stroke-width="2"/>'
    return g + '<path d="M-10 -51 H28" stroke="#6b5b8c" stroke-width="15"/></g>'


def corner(s, x, y, k=1.0, abel=True, tea=True, cat=True, sardine=False, look=1):
    """The corner table, 130 x 70 times k; (x, y) is the middle of its base. Under it lies the red cushion of Euclid, on the floor.
    abel: the professor sits at its left side (look = -1: at the right) and drinks tea. tea: his cup. cat: Euclid sleeps on the cushion. sardine: one whole sardine on a plate beside the cushion."""
    if abel:
        s.add(_abel_sits(x - 86 * k * look, y, k, look))
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-52 -66 L-57 0 M52 -66 L57 0" stroke-width="8"/>'
    g += f'<path d="M-44 -4 Q-50 -12 -43 -19 Q0 -25 43 -19 Q50 -12 44 -4 Q0 2 -44 -4 Z" fill="#cf4a3c"/><path d="M-44 -4 l-6 4 M44 -4 l6 4 M-43 -19 l-6 -3 M43 -19 l6 -3" stroke="{GOLD}" stroke-width="4"/>'
    if cat:
        g += '<g stroke="none">' + euclid_asleep(0, -28, .62).replace('scale(0.62)', 'scale(.8 .56)') + '</g>'
    if tea:
        g += f'<g transform="translate({-18 * look} -74)"><path d="M14 -17 q13 0 11 8 q-3 7 -14 5" fill="none" stroke="#3f78b5" stroke-width="3.4"/><path d="M-15 -21 H15 Q15 -2 6 0 H-6 Q-15 -2 -15 -21 Z" fill="#fff"/><path d="M-14 -13 H14" stroke="#3f78b5" stroke-width="4"/><path d="M-18 1 H18" stroke="{INK}" stroke-width="3"/><path d="M-5 -27 q-5 -6 0 -11 t0 -10 M5 -27 q-5 -6 0 -11 t0 -10" fill="none" stroke="#9aa5a8" stroke-width="2.4"/></g>'
    g += f'<rect x="-66" y="-74" width="132" height="11" rx="4" fill="{WOOD}"/>'
    if sardine:
        g += f'<g transform="translate({82 * look} -3) scale({-look} 1)"><ellipse cy="0" rx="31" ry="7" fill="#fff"/><path d="M-22 -4 Q-4 -16 14 -5 L24 -12 V3 L14 -3 Q-4 5 -22 -4 Z" fill="#9db4c2" stroke="{INK}" stroke-width="2"/><circle cx="-14" cy="-5" r="1.8" fill="{INK}" stroke="none"/></g>'
    s.add(g + '</g>')


BED = 52


def handcart(x, y, k=1.0, look=1):
    """Celia's handcart, 170 wide; (x, y) is the place under its wheel. What it carries stands on the height y - BED * k and has 150 k of room. Draw the load after it. look = 1: the handle is at the left, and Celia pushes it to the right."""
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-70 -44 L-116 -74 h-12" fill="none" stroke-width="7"/><path d="M-62 -38 V-2" stroke-width="7"/>'
    g += f'<rect x="-80" y="{-BED}" width="166" height="16" rx="3" fill="#6fa08c"/><path d="M82 {-BED} v-24" stroke-width="6"/><circle cx="24" cy="-25" r="23" fill="{CREAM}" stroke-width="6"/>'
    g += ''.join(f'<path d="M24 -25 L{24 + 21 * cos(radians(60 * i)):.1f} {-25 + 21 * sin(radians(60 * i)):.1f}" stroke-width="3.2"/>' for i in range(6))
    return g + f'<circle cx="24" cy="-25" r="5" fill="{GOLD}"/></g>'


# ---- the guests. The feet stand at (x, y), as for kit.person, and they fit to Oliver and Alice with the same k
GUESTS = dict(
    berta=dict(h=130, hip=-16, top=17, edge=27, coat='#b04a3a', legs='#6b5a48', hair='#f3ecdd', skin='#dd9f78'),      # the baker: broad, a high white hat and apron, thick white eyebrows
    anton=dict(h=134, hip=-48, top=12, edge=14, coat='#d8893b', legs='#3e5a78', hair='#b9b2a6', skin='#e2b088'),      # the carpenter: bald, a grey moustache, a pencil behind each ear, a folding rule
    dora=dict(h=104, hip=-20, top=10, edge=23, coat='#2f8f83', legs='#8a4f33', hair='#1f1a1c', skin='#9a6242'),       # small and loud: a wide open mouth, a yellow headscarf with dots, a teddy bear in her pocket
    bruno=dict(h=144, hip=-52, top=14, edge=15, coat='#ffffff', legs='#e2b088', hair='#2a2626', skin='#e2b088'),      # the judge: a shirt with black and white stripes, a whistle, one eye shut, short trousers
    celia=dict(h=126, hip=-15, top=11, edge=17, coat='#55774f', legs='#3b3a36', hair='#9d968c', skin=kit.SKIN),       # the leftovers: a blue knitted cap with a bobble, a long yellow scarf, a small book on a string
    fabian=dict(h=138, hip=-54, top=10, edge=15, coat='#e9eef3', legs='#4a5a78', hair='#b5622d', skin=kit.SKIN),      # the sign painter: a purple beret, a smock with spots of gold, gold on his nose, a brush
    frida=dict(h=152, hip=-62, top=8, edge=8, coat='#c0392b', legs='#26365e', hair='#6b3f22', skin='#eabf98'),        # the band: as thin as a flute, a tall cap with a feather, gold cords, a baton
    cosmo=dict(h=116, hip=-20, top=12, edge=20, coat='#8c7a53', legs='#4a4a55', hair='#4a3a2c', skin='#c98f62'),      # the store room: round, a grey-brown coat, a lamp on his forehead, a list
    erna=dict(h=108, hip=-15, top=10, edge=17, coat='#7d5aa0', legs='#3b3a36', hair='#fbf9f2', skin='#eabf98'),       # the doll's houses: very strong glasses, white curls, a tiny screwdriver
    conrad=dict(h=142, hip=-54, top=13, edge=14, coat='#22305c', legs='#22305c', hair='#2a2120', skin='#8a5638'),     # the night train: two rows of gold buttons, a cap with a red band, white gloves
    dario=dict(h=134, hip=-36, top=12, edge=17, coat='#c9ab74', legs='#4a4a55', hair='#2a2120', skin='#d9a377'),      # the newspaper: a hat with a card in its band, a coat with a belt, a notebook full of lines
)
ARMS = dict(anton=-50, fabian=12, frida=34, erna=8, dario=4, cosmo=-20)                                               # where the front arm is if the writer says nothing


def hand(name, x, y, k=1.0, look=1, arm=None):
    """Where the hand of this guest is, so that the guest can hold a tag or point at a nail. arm as in guest."""
    C = GUESTS[name]
    a = radians(ARMS.get(name, -62) if arm is None else arm)
    return x + k * look * (C['top'] - 5 + 42 * cos(a)), y + k * (42 - C['h'] - 42 * sin(a))


def _pencil(x, y, turn):
    """A carpenter's pencil, flat and red, 30 long, from its end at (x, y). turn is in degrees: 0 is to the right, 90 is up."""
    return (f'<g transform="translate({x} {y}) rotate({-turn})" stroke="{INK}" stroke-width="1.5"><path d="M0 -2.6 H21 L30 0 L21 2.6 H0 Z" fill="#d23b2c"/><path d="M21 -2.6 L30 0 L21 2.6 Z" fill="#f6e0b8"/><path d="M27 -.9 L30 0 L27 .9 Z" fill="{INK}"/></g>')


def guest(name, x, y, k=1.0, look=1, arm=None, holds=True):
    """Berta, Anton, Dora, Bruno, Celia, Fabian, Frida, Cosmo, Erna, Conrad or Dario, each with the thing that belongs to them. A guest looks the same in each chapter.
    look is 1 (right) or -1 (left); arm is the angle of the front arm in degrees: 0 = forward, 90 = up, -90 = down. holds False: nothing in the hand (Fabian's brush, Frida's baton, Erna's screwdriver, Dario's notebook, Cosmo's list)."""
    C = GUESTS[name]
    h, hip, top, edge, coat, legs, hair, skin = (C[i] for i in ('h', 'hip', 'top', 'edge', 'coat', 'legs', 'hair', 'skin'))
    hy, sh, a = 17 - h, 36 - h, radians(ARMS.get(name, -62) if arm is None else arm)
    sx = top - 5
    ax, ay, ex, ey = sx + 42 * cos(a), sh + 6 - 42 * sin(a), sx + 21 * cos(a), sh + 6 - 21 * sin(a)
    fringe = f'<path d="M-16 {hy + 4} C-21 {hy - 19} 12 {hy - 25} 15.5 {hy - 6} C5 {hy - 6} -5 {hy - 9} -9 {hy - 3} C-10 {hy + 1} -12 {hy + 4} -16 {hy + 4} Z" fill="{hair}"/>'
    back = front = over = head = ''                                 # behind the body, on the coat, in the hand, on the head
    feet = ''.join(f'<path d="M{d} {hip - 4} V-5" stroke="{legs}" stroke-width="10"/><path d="M{d} -4 h7" stroke="{INK}" stroke-width="8"/>' for d in (-7, 7))
    body = f'<path d="M{-top} {sh} H{top} L{edge} {hip} H{-edge} Z" fill="{coat}" stroke="{coat}" stroke-width="6"/>'
    sleeve, glove, eyes = coat, skin, None
    mouth = f'<path d="M4 {hy + 6} q4 3.5 7 0" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    if name == 'berta':
        front = f'<path d="M-6 {sh - 2} L-5 {sh + 16} M15 {sh - 2} L14 {sh + 16}" stroke="#fffdf7" stroke-width="5"/><path d="M-9 {sh + 16} H18 L27 {hip + 2} H-12 Z" fill="#fffdf7" stroke="#c9bda6" stroke-width="2"/><path d="M0 {sh + 44} h18 v14 q-9 5 -18 0 Z" fill="none" stroke="#c9bda6" stroke-width="2"/>'
        back = f'<circle cx="-15" cy="{hy + 6}" r="8" fill="{hair}" stroke="#b9ae98" stroke-width="1.4"/>'
        head = f'<path d="M-16 {hy + 3} C-18 {hy - 7} -14 {hy - 12} -4 {hy - 10} L-9 {hy + 1} Z" fill="{hair}" stroke="#b9ae98" stroke-width="1"/><path d="M-16 {hy - 9} L-17 {hy - 22} C-32 {hy - 24} -28 {hy - 44} -12 {hy - 39} C-8 {hy - 52} 10 {hy - 51} 12 {hy - 39} C26 {hy - 43} 31 {hy - 25} 16 {hy - 22} L15 {hy - 9} Q0 {hy - 14} -16 {hy - 9} Z" fill="#fffdf7" stroke="#8d8674" stroke-width="2"/>'
        head += f'<path d="M-9 {hy - 15} V{hy - 24} M0 {hy - 17} V{hy - 27} M8 {hy - 15} V{hy - 24}" stroke="#c9bda6" stroke-width="1.6"/>'
        head += f'<path d="M0 {hy - 6} q3 -3.4 6.5 -.5 M9.5 {hy - 6.5} q3.4 -2.6 6.4 .6" fill="none" stroke="#8f6a52" stroke-width="6.4"/><path d="M0 {hy - 6} q3 -3.4 6.5 -.5 M9.5 {hy - 6.5} q3.4 -2.6 6.4 .6" fill="none" stroke="#fff" stroke-width="4.4"/><circle cx="-2" cy="{hy + 6}" r="3.6" fill="#fff" opacity=".65"/>'
    elif name == 'anton':
        front = f'<path d="M-9 {sh - 3} V{sh + 14} M9 {sh - 3} V{sh + 14}" stroke="{legs}" stroke-width="5"/><path d="M-13 {sh + 14} H13 L14 {hip + 2} H-14 Z" fill="{legs}" stroke="{legs}" stroke-width="4"/>'
        front += f'<g transform="translate(-12 {hip - 2})" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"><rect x="-4" y="-18" width="7" height="44" rx="2"/><path d="M-4 -8 h3 M-4 0 h3 M-4 8 h3 M-4 16 h3" stroke-width="1.3"/></g>'
        back = _pencil(2, hy - 5, 24)
        head = f'<path d="M-15 {hy + 9} C-22 {hy + 4} -19 {hy - 9} -11 {hy - 9} L-7 {hy} C-8 {hy + 6} -11 {hy + 9} -15 {hy + 9} Z" fill="{hair}" stroke="#8b857b" stroke-width="1.2"/>' + _pencil(-25, hy - 5, 24)
        head += f'<ellipse cx="-8" cy="{hy + 2}" rx="4.6" ry="6" fill="{skin}" stroke="#8f5f3f" stroke-width="1.4"/><path d="M0 {hy + 9} Q3 {hy + 2} 8 {hy + 4} Q13 {hy + 2} 18 {hy + 9} Q12 {hy + 11} 9 {hy + 8} Q5 {hy + 11} 0 {hy + 9} Z" fill="{hair}" stroke="#8b857b" stroke-width="1.2"/>'
        mouth = ''
    elif name == 'dora':
        front = f'<path d="M0 {sh + 24} H19 L22 {hip - 6} H-4 Z" fill="#f4e2b8" stroke="#b9a176" stroke-width="1.8"/>'
        front = (f'<g transform="translate(-9 {sh + 32})" fill="#b9763f" stroke="#5f3a1a" stroke-width="1.7"><circle cx="-6.5" cy="-13" r="4"/><circle cx="6.5" cy="-13" r="4"/><circle cy="-6" r="9.5"/><ellipse cy="-3" rx="4.4" ry="3.2" fill="#f0d9b0" stroke="none"/><path d="M-3.6 -9 h.1 M3.6 -9 h.1" stroke-width="3"/></g>'
                 f'<path d="M-22 {sh + 34} H5 L4 {sh + 53} Q-9 {sh + 58} -22 {sh + 53} Z" fill="#f4e2b8" stroke="#8d7434" stroke-width="2"/>')
        head = f'<path d="M-16 {hy + 6} C-23 {hy - 20} 13 {hy - 27} 15.5 {hy - 6} C4 {hy - 9} -6 {hy - 8} -10 {hy + 6} Z" fill="{GOLD}" stroke="#8d6f26" stroke-width="1.6"/><path d="M-14 {hy + 4} l-13 -3 l3 9 l-7 6 l16 -3 Z" fill="{GOLD}" stroke="#8d6f26" stroke-width="1.6"/><path d="M-11 {hy - 6} h.1 M-3 {hy - 13} h.1 M6 {hy - 12} h.1" stroke="{RUST}" stroke-width="4.4"/><circle cx="3" cy="{hy - 9}" r="3.4" fill="{hair}"/><circle cx="9" cy="{hy - 9.5}" r="3.4" fill="{hair}"/><circle cx="14" cy="{hy - 7.5}" r="2.8" fill="{hair}"/>'
        mouth = f'<ellipse cx="9" cy="{hy + 7.5}" rx="5.4" ry="5.8" fill="#7d1f1f" stroke="{INK}" stroke-width="1.5"/><path d="M5.4 {hy + 4.3} h7" stroke="#fff" stroke-width="2.2"/><path d="M21 {hy - 1} l9 -5 M22 {hy + 7} h10 M21 {hy + 14} l9 5" stroke="{INK}" stroke-width="2.4"/>'
    elif name == 'bruno':
        feet = ''.join(f'<path d="M{d} {hip + 12} V-26" stroke="{skin}" stroke-width="9"/><path d="M{d} -26 V-6" stroke="#cf4a3c" stroke-width="11"/><path d="M{d - 1} -24 h3" stroke="#fff" stroke-width="3.4"/><path d="M{d} -4 h7" stroke="{INK}" stroke-width="8"/>' for d in (-7, 7))
        feet += f'<path d="M-9 {hip - 2} V{hip + 12} M9 {hip - 2} V{hip + 12}" stroke="{INK}" stroke-width="15" stroke-linecap="butt"/>'
        body = f'<path d="M{-top} {sh} H{top} L{edge} {hip} H{-edge} Z" fill="#fff" stroke="{INK}" stroke-width="7"/><path d="M{-top} {sh} H{top} L{edge} {hip} H{-edge} Z" fill="#fff" stroke="#fff" stroke-width="3.6"/>'
        body += f'<path d="M-11 {sh - 2} L-12 {hip + 2} M-1 {sh - 2} V{hip + 2} M9 {sh - 2} L10 {hip + 2}" stroke="{INK}" stroke-width="5" stroke-linecap="butt"/>'
        front = f'<path d="M-7 {sh - 3} L3 {sh + 25} L11 {sh - 3}" fill="none" stroke="{RUST}" stroke-width="3.2"/><g transform="translate(3 {sh + 31})" stroke="{INK}" stroke-width="1.8"><path d="M-2 -6 H15 V1 H7 A8 8 0 1 1 -2 -6 Z" fill="{GOLD}"/><circle cx="-1" cy="2" r="2.6" fill="{INK}" stroke="none"/></g>'
        sleeve = '#fff'
        head = fringe + f'<path d="M1 {hy + 9} Q4 {hy + 3} 8 {hy + 5} Q13 {hy + 3} 17 {hy + 9} Q8 {hy + 7} 1 {hy + 9} Z" fill="{hair}"/>'
        eyes = f'<circle cx="4" cy="{hy - 1}" r="2.2" fill="{INK}"/><path d="M8.5 {hy - 2} q3 3.4 6.4 0 M8.5 {hy - 6} l6 1.6" fill="none" stroke="{INK}" stroke-width="2"/>'
        mouth = ''
    elif name == 'celia':
        front = f'<path d="M-3 {sh + 2} L1 {sh + 44} L12 {sh + 42} L10 {sh + 2} Z" fill="{GOLD}" stroke="#9a7420" stroke-width="1.6"/><path d="M-1 {sh + 16} h11 M0 {sh + 28} h11" stroke="#9a7420" stroke-width="2.4"/><path d="M-13 {sh - 3} Q0 {sh + 7} 13 {sh - 3}" fill="none" stroke="#9a7420" stroke-width="11"/><path d="M-13 {sh - 3} Q0 {sh + 7} 13 {sh - 3}" fill="none" stroke="{GOLD}" stroke-width="8"/>'
        front += f'<path d="M-10 {sh + 4} L-12 {sh + 36}" stroke="{INK}" stroke-width="2"/><rect x="-24" y="{sh + 34}" width="21" height="26" rx="2" fill="{CREAM}" stroke="{INK}" stroke-width="2"/><path d="M-20 {sh + 42} h13 M-20 {sh + 48} h13 M-20 {sh + 54} h8" stroke="#3f78b5" stroke-width="1.8"/>'
        head = f'<path d="M-15 {hy - 4} Q-20 {hy + 6} -13 {hy + 13} L-7 {hy + 3} Z" fill="{hair}"/><path d="M-17 {hy - 7} C-18 {hy - 28} 14 {hy - 29} 16 {hy - 8} Z" fill="#3f78b5" stroke="#21466f" stroke-width="1.6"/><path d="M-17 {hy - 7} H16" stroke="#21466f" stroke-width="8.4"/><path d="M-17 {hy - 7} H16" stroke="#7fa8d6" stroke-width="5.6"/><circle cx="-2" cy="{hy - 27}" r="6.5" fill="{CREAM}" stroke="#21466f" stroke-width="1.6"/>'
    elif name == 'fabian':
        body = f'<path d="M{-top} {sh} H{top} L{edge + 3} {hip + 6} H{-edge - 3} Z" fill="{coat}" stroke="#8d9aa8" stroke-width="7"/><path d="M{-top} {sh} H{top} L{edge + 3} {hip + 6} H{-edge - 3} Z" fill="{coat}" stroke="{coat}" stroke-width="4"/>'
        front = ''.join(f'<circle cx="{u}" cy="{sh + v}" r="{r}" fill="{GOLD}" stroke="#a87c1c" stroke-width="1"/>' for u, v, r in ((-6, 16, 3.6), (5, 27, 4.4), (-10, 38, 3), (8, 46, 3.4), (-3, 52, 4)))
        back, sleeve = '', '#c9d4de'
        head = fringe + f'<path d="M-15 {hy - 8} C-30 {hy - 12} -24 {hy - 28} -4 {hy - 26} C14 {hy - 26} 20 {hy - 14} 12 {hy - 10} Q-2 {hy - 15} -15 {hy - 8} Z" fill="#6a3f86" stroke="{INK}" stroke-width="1.6"/><path d="M-7 {hy - 26} l-2 -7" stroke="{INK}" stroke-width="3"/><path d="M12 {hy + 1} q3 -4 6 -1 q3 3 -1 5 q-1 4 -2.4 .4 q-4 -.4 -2.6 -4.4 Z" fill="{GOLD}" stroke="#8d6a10" stroke-width="1.2"/><circle cx="8" cy="{hy + 10.5}" r="1.5" fill="{GOLD}" stroke="#8d6a10" stroke-width=".8"/>'
        over = f'<g transform="rotate(24)" stroke="{INK}" stroke-width="1.5"><rect x="-2.4" y="-22" width="4.8" height="38" rx="2" fill="{WOOD}"/><path d="M-4.4 -27 C-8 -36 -1 -41 1 -48 C6 -40 7 -34 4.4 -27 Z" fill="{GOLD}"/><rect x="-4.4" y="-28" width="8.8" height="8" fill="{TIN}"/></g>'
    elif name == 'frida':
        front = ''.join(f'<path d="M-7 {sh + v} H8" stroke="{GOLD}" stroke-width="3"/>' for v in (8, 18, 28, 38)) + f'<path d="M-11 {hip - 2} H11" stroke="#fff" stroke-width="5"/><path d="M-12 {sh - 2} h7" stroke="{GOLD}" stroke-width="6"/>'
        feet += f'<path d="M-3 {hip} V-8 M11 {hip} V-8" stroke="{GOLD}" stroke-width="2"/>'
        back = f'<path d="M-12 {hy - 2} Q-22 {hy + 10} -14 {hy + 24}" fill="none" stroke="{hair}" stroke-width="8"/>'
        head = fringe + f'<path d="M-13 {hy - 8} L-15 {hy - 37} H13 L14 {hy - 8} Z" fill="#26365e" stroke="{INK}" stroke-width="1.8"/><path d="M-14 {hy - 13} H14" stroke="{GOLD}" stroke-width="4.4"/><path d="M0 {hy - 7} H23" stroke="{INK}" stroke-width="5"/><path d="M4 {hy - 36} C-4 {hy - 52} 6 {hy - 64} 14 {hy - 58} C18 {hy - 50} 12 {hy - 44} 6 {hy - 35} Z" fill="#fff" stroke="#8d8674" stroke-width="1.8"/><circle cx="4" cy="{hy - 28}" r="5" fill="{GOLD}"/>'
        over = f'<path d="M-4 8 L12 -30" stroke="{INK}" stroke-width="5"/><path d="M-4 8 L12 -30" stroke="#fff" stroke-width="2.6"/><circle cx="-4.5" cy="9" r="4.4" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>'
    elif name == 'cosmo':
        body = f'<ellipse cx="2" cy="{(sh + hip) / 2 + 1}" rx="33" ry="{(hip - sh) / 2 + 6}" fill="{coat}" stroke="#5f5234" stroke-width="2"/>'
        front = f'<path d="M12 {sh - 1} Q22 {(sh + hip) / 2} 12 {hip + 3}" fill="none" stroke="#5f5234" stroke-width="1.8"/>' + ''.join(f'<circle cx="{u}" cy="{sh + v}" r="3" fill="{CREAM}" stroke="#5f5234" stroke-width="1.2"/>' for u, v in ((23, 20), (25, 33), (23, 46))) + f'<path d="M-22 {sh + 38} h15 v13 q-8 4 -15 0 Z" fill="none" stroke="#5f5234" stroke-width="2"/>'
        head = f'<path d="M-15 {hy + 8} C-21 {hy + 1} -18 {hy - 10} -10 {hy - 9} L-8 {hy + 1} Z" fill="{hair}"/><path d="M-15 {hy - 7} Q0 {hy - 13} 15 {hy - 8}" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="12" cy="{hy - 11}" r="7.5" fill="#fff3b0" stroke="{INK}" stroke-width="2.4"/><path d="M22 {hy - 14} l7 -3 M22 {hy - 9} h8 M20 {hy - 19} l5 -6" stroke="{GOLD}" stroke-width="2.6"/><path d="M0 {hy + 10} q5 4 11 0" fill="none" stroke="{hair}" stroke-width="3.4"/>'
        mouth = f'<path d="M5 {hy + 6} h5" stroke="{INK}" stroke-width="1.8"/>'
        over = f'<g transform="translate(6 4) rotate(10)"><rect x="-13" y="-22" width="26" height="36" rx="2" fill="#8a6238" stroke="{INK}" stroke-width="1.8"/><rect x="-10" y="-18" width="20" height="29" fill="{CREAM}"/><path d="M-7 -12 v6 M-3 -12 v6 M1 -12 v6 M-7 -2 v6 M-3 -2 v6 M-7 8 h12" stroke="{INK}" stroke-width="1.8"/></g>'
    elif name == 'erna':
        front = f'<path d="M-11 {sh - 2} Q1 {sh + 16} 12 {sh - 2} L14 {sh + 9} Q1 {sh + 27} -14 {sh + 9} Z" fill="#e7d9f0" stroke="#5a3d78" stroke-width="1.5"/><g transform="translate(-4 {sh + 54})" stroke="{INK}" stroke-width="1.6"><path d="M-11 0 V-15 H11 V0 Z" fill="#fdf3dc"/><path d="M-14 -14 L0 -27 L14 -14 Z" fill="#c9503f"/><rect x="-4" y="-10" width="7" height="10" fill="#3f78b5"/></g>'
        head = ''.join(f'<circle cx="{u}" cy="{hy + v}" r="{r}" fill="{hair}" stroke="#a9a499" stroke-width="1.3"/>' for u, v, r in ((-15, 5, 6), (-17, -4, 6.5), (-12, -13, 7), (-2, -18, 7.5), (8, -16, 6)))
        eyes = ''.join(f'<circle cx="{u}" cy="{hy}" r="7.6" fill="#e3f2f7" stroke="{INK}" stroke-width="2.8"/><circle cx="{u + 1}" cy="{hy}" r="3.9" fill="{INK}"/><circle cx="{u + 2.2}" cy="{hy - 1.5}" r="1.2" fill="#fff"/>' for u in (1, 16)) + f'<path d="M-6.5 {hy} H-13" stroke="{INK}" stroke-width="2.4"/>'
        mouth = f'<path d="M5 {hy + 11} q4 2.6 7 -.4" fill="none" stroke="{INK}" stroke-width="1.6"/>'
        over = f'<path d="M0 4 V-9" stroke="{INK}" stroke-width="7.4"/><path d="M0 4 V-9" stroke="#e0503f" stroke-width="4.6"/><path d="M0 -13 V-23" stroke="{INK}" stroke-width="2.2"/><path d="M-3 -23 h6 l-1 -4 h-4 Z" fill="{INK}" stroke="{INK}" stroke-width="1"/>'
    elif name == 'conrad':
        front = ''.join(f'<circle cx="{u}" cy="{sh + v}" r="3.1" fill="{GOLD}" stroke="#7a5a1c" stroke-width="1"/>' for u in (-3, 10) for v in (8, 20, 32, 44)) + f'<path d="M-4 {sh - 4} L3 {sh + 5} L10 {sh - 4} Z" fill="#fff"/><path d="M{-top - 2} {sh - 1} h9" stroke="{GOLD}" stroke-width="5"/>'
        sleeve, glove = '#33457d', '#ffffff'
        head = f'<path d="M-15 {hy + 7} C-20 {hy} -17 {hy - 8} -10 {hy - 9} L-7 {hy} C-8 {hy + 5} -11 {hy + 8} -15 {hy + 7} Z" fill="{hair}"/><path d="M-15 {hy - 7} L-19 {hy - 23} Q0 {hy - 31} 19 {hy - 23} L15 {hy - 7} Z" fill="{coat}" stroke="{INK}" stroke-width="1.8"/><path d="M-15.5 {hy - 10} H15.5" stroke="#d23b2c" stroke-width="6"/><path d="M3 {hy - 6} H23" stroke="{INK}" stroke-width="5"/><circle cx="6" cy="{hy - 19}" r="3.6" fill="{GOLD}"/>'
    elif name == 'dario':
        front = f'<path d="M-3 {sh - 3} L4 {sh + 14} L11 {sh - 3} Z" fill="#fff"/><path d="M4 {sh + 2} l3 15 l-4 5 l-3 -6 Z" fill="#cf4a3c"/><path d="M-9 {sh - 3} L3 {sh + 21} L13 {sh - 3} M4 {sh + 21} L5 {hip + 2}" fill="none" stroke="#8d7138" stroke-width="2"/><path d="M-17 {sh + 39} H17" stroke="#7a5a2c" stroke-width="6.4"/><rect x="2" y="{sh + 34}" width="9" height="10" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'
        head = f'<path d="M-15 {hy + 7} C-20 {hy} -17 {hy - 8} -10 {hy - 9} L-7 {hy} C-8 {hy + 5} -11 {hy + 8} -15 {hy + 7} Z" fill="{hair}"/><path d="M-14 {hy - 9} L-11 {hy - 28} Q0 {hy - 23} 11 {hy - 28} L14 {hy - 9} Z" fill="#6b5a48" stroke="{INK}" stroke-width="1.8"/><path d="M-14 {hy - 12} H14" stroke="{INK}" stroke-width="6"/><path d="M-24 {hy - 8} Q0 {hy - 13} 25 {hy - 6}" fill="none" stroke="{INK}" stroke-width="6.6"/><path d="M-23 {hy - 8} Q0 {hy - 13} 24 {hy - 6}" fill="none" stroke="#6b5a48" stroke-width="4"/>'
        head += f'<rect x="-9" y="{hy - 27}" width="13" height="17" rx="1" fill="#fff" stroke="{INK}" stroke-width="1.5" transform="rotate(-12 -3 {hy - 18})"/><path d="M-6 {hy - 21} l7 -1.5 M-5 {hy - 17} l7 -1.5" stroke="{RUST}" stroke-width="1.8"/>'
        over = f'<rect x="-3" y="-27" width="25" height="32" rx="2" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M1 -20 q3 -4 5 0 t5 0 t6 0 M1 -13 q3 -4 5 0 t5 0 t6 0 M1 -6 q3 -4 5 0 t5 0 M1 1 q3 -4 5 0 t5 0 t6 0" fill="none" stroke="#3f78b5" stroke-width="1.8"/><path d="M12 -10 L27 -32" stroke="{INK}" stroke-width="5.4"/><path d="M13 -12 L26 -31" stroke="{GOLD}" stroke-width="3"/>'
    thick = 13 if name in ('berta', 'cosmo') else 8 if name == 'frida' else 10
    reach = f'M{sx} {sh + 6} L{ax:.1f} {ay:.1f}'
    rim = INK if name == 'bruno' else '#8d9aa8' if name == 'fabian' else kit.PAPER
    front += f'<path d="{reach}" stroke="{rim}" stroke-width="{thick + 3}"/><path d="{reach}" stroke="{sleeve}" stroke-width="{thick}"/>'
    if name == 'bruno':
        front += f'<path d="M{sx + 14 * cos(a):.1f} {sh + 6 - 14 * sin(a):.1f} L{sx + 18 * cos(a):.1f} {sh + 6 - 18 * sin(a):.1f} M{ex + 8 * cos(a):.1f} {ey - 8 * sin(a):.1f} L{ex + 12 * cos(a):.1f} {ey - 12 * sin(a):.1f}" stroke="{INK}" stroke-width="{thick}" stroke-linecap="butt"/>'
    if name == 'berta':                                             # her sleeves are rolled up
        front += f'<path d="M{ex + 4 * cos(a):.1f} {ey - 4 * sin(a):.1f} L{ax:.1f} {ay:.1f}" stroke="{skin}" stroke-width="10"/><path d="M{sx} {sh + 6} L{ex:.1f} {ey:.1f}" stroke="{coat}" stroke-width="{thick}"/>'
    eyes = eyes or ''.join(f'<circle cx="{u}" cy="{hy - 1}" r="1.9" fill="{INK}"/>' for u in (4, 11))
    paw = f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="5.6" fill="{glove}"' + (f' stroke="{INK}" stroke-width="1.5"' if name == 'conrad' else '') + '/>'
    hold = f'<g transform="translate({ax:.1f} {ay:.1f})">{over}</g>' if over and holds else ''
    return (f'<g transform="translate({_f(x)} {_f(y)}) scale({k * look} {k})" stroke-linecap="round" stroke-linejoin="round">{feet}{back}{body}{front}'
            f'<circle cy="{hy}" r="15.5" fill="{skin}"/>{head}{eyes}{mouth}{hold}{paw}</g>')
