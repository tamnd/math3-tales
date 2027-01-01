"""The things of the white lighthouse in S4: stairs, doors, peppermints, strips, squares, lamps, the road and the guests.

The plan of S4 has three pictures for numbers: the peppermints for the places, the stairs for the order, a rectangle of squares for a product.
A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet. k is a scale. No function has words
of a language in it: the writer gives the words, and also the finished text of each number from 10 000 on, because the two languages can write it in different ways.

The stairs as the number line
    tower      the lighthouse cut open, whole or some floors of it: a window at each tenth step, a door at each hundredth, the lamp at 1000
    stairs     a piece of the stairs pulled straight, from ten steps seen near to some hundred steps; chalk marks on any of them
    tag        a small label with a tip that points at a place
    door       a door with its number and the sign of its room
    sign       only the sign of a room: pot, label, peppermint, mirror, straw, (500 is empty), thread, newspaper, old lamp, bed, lamp

Places for a scene
    quay       outside at the foot of the lighthouse: sky, sea, stones and the white wall with the front door, by day or by night
    room       inside behind a door: a round wall, a window with the sea, a floor
    wall       only the round wall of a room with its stones, as the ground of a sheet
    coast      sky, sea and grass for the road
    road       the coast road with a white stone after each 1000 steps and an inn after each 10 000

Peppermints
    mint, roll, tin, crate   one thing of 1, 10, 100, 1000
    opened     a roll, a tin or a crate opened, so that one counts the ten things in it
    packs      a number as crates, tins, rolls and singles that lie free
    card       a paper card with one of the four things and a number

Numbers
    board      the board with four hooks at the front door; a hook can be empty
    plate      one wooden plate with a digit, for a plate that fell
    strip      a label strip of Ulla with folds between the groups of digits

Squares
    square     one tile, one mirror or one patch of cloth
    rectangle  rows of such squares, cut into parts if one likes

More things
    lantern    the top of the lighthouse with the gallery and the big lamp, dark or with its flash
    quay_lamp  the small lamp on the quay, dark or with its flash
    tube       the brass speaking tube along some points, with a horn at each end
    horn       one end of the tube, seen near
    bubble     what somebody says or shouts
    cap        William's cap

People and the goat
    guest      vesta, ulla, yola, tibor, william, sorrel, clara, nell, edmund, eleanor
    zita       the old white goat with a post bag on each side

Boats, clouds, chalk strokes and the clock are in landing.py. Oliver, Alice, Professor Abel and Euclid are in kit.py.
"""
from math import atan2, cos, degrees, pi, radians, sin
from xml.sax.saxutils import escape

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, cloud, waves

STONE, JOINT, GLASS = '#f6ead0', '#e2d2b0', '#a9d3e6'                       # the wall of the lighthouse inside, and a window
PAPER, LEAF, MINT = '#3f8f5b', '#256b40', '#ffffff'                         # the green paper of a roll, its edge, a peppermint
TIN, BRASS, RED = '#c3d0d6', '#d9a63a', '#cf4a3c'
CHALK, FLASH, NIGHT = '#fffdf7', '#ffe58a', '#24344f'
TINTS = ('#f3d9a4', '#bcd9e6', '#cfe0b4', '#efc3b0')                        # the four parts of a floor
KINDS = dict(mint=1, roll=10, tin=100, crate=1000)
ROOMS = {0: '#f7e3c4', 100: '#e9e4f2', 200: '#dff0e0', 300: '#dcebf2', 400: '#f3ecc8', 500: '#efece6', 600: '#f6e0e2', 700: '#ece6dc', 800: '#dfe3e6', 900: '#dde4f4', 1000: '#fdf3d0'}


def _at(x, y, k=1.0, body='', turn=0, look=1, line=2.2):
    """body at (x, y) with a dark edge. look -1 turns it round."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k * look:.3f} {k:.3f})" stroke="{DARK}" stroke-width="{line}" stroke-linejoin="round" stroke-linecap="round">{body}</g>')


def _words(x, y, words, size, colour=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" font-weight="600" text-anchor="middle" fill="{colour}" stroke="none">{escape(str(words))}</text>'


def plain(n):
    """The text of a number below 10 000. From 10 000 on the writer gives a function of their own."""
    assert 0 <= n < 10000, f'give text= for {n}: a big number has groups'
    return str(n)


# ---- the signs of the rooms, each about 44 x 44 round (0, 0)
def sign(number, x, y, k=1.0):
    """The sign of the room behind the door with this number. 0 is the kitchen at the foot. The hall at 500 is empty and has an empty frame."""
    rays = ''.join(f'<path d="M{15 * cos(a):.1f} {15 * sin(a):.1f} L{21 * cos(a):.1f} {21 * sin(a):.1f}" stroke="{BRASS}" stroke-width="4"/>' for a in (pi * i / 4 for i in range(8)))
    straw = ''.join(f'<path d="M{a} {b} l{c} {d}" stroke="#a8862f" stroke-width="1.8"/>' for a, b, c, d in ((-14, 6, 14, -4), (-4, 12, 16, -5), (-10, -1, 12, 3), (4, 2, 12, 5), (-18, 14, 12, -2)))
    return _at(x, y, k, {
        0: '<path d="M-9 -12 q-4 -4 0 -8 M3 -12 q-4 -4 0 -8 M-22 0 h-5 M22 0 h5" fill="none" stroke-width="3"/><path d="M-20 -6 H20 V10 Q20 18 12 18 H-12 Q-20 18 -20 10 Z" fill="#c2410c"/><path d="M-23 -6 H23" stroke-width="4"/>',
        100: f'<path d="M-22 -10 H10 L22 1 L10 12 H-22 Z" fill="{CREAM}"/><circle cx="11" cy="1" r="3" fill="{INK}"/><path d="M-16 -3 H2 M-16 5 H-4" stroke-width="3"/>',
        200: f'<circle r="18" fill="{MINT}" stroke="{PAPER}" stroke-width="5"/><path d="M0 0 Q8 -3 8 -11 M0 0 Q-2 8 -11 8 M0 0 Q-6 -6 -12 -5" fill="none" stroke="{PAPER}" stroke-width="2.6"/>',
        300: f'<rect x="-19" y="-19" width="38" height="38" fill="#dcecf3" stroke="{BRASS}" stroke-width="5"/><path d="M-9 6 L6 -9 M-3 10 L10 -3" stroke="#fff" stroke-width="4"/>',
        400: f'<path d="M-24 18 Q-26 2 -10 -2 Q2 -10 12 0 Q26 4 24 18 Z" fill="#ecd07a"/>{straw}',
        500: '<rect x="-18" y="-18" width="36" height="36" fill="none" stroke-dasharray="7 6"/>',
        600: f'<path d="M-8 -14 H8 V14 H-8 Z" fill="#7c4d86"/><path d="M-13 -18 H13 V-12 H-13 Z M-13 12 H13 V18 H-13 Z" fill="{WOOD}"/><path d="M-8 -5 L8 -8 M-8 3 L8 0 M-8 9 L8 6" stroke="#fff" stroke-width="1.6"/><path d="M8 4 Q22 6 20 -14" fill="none" stroke="#7c4d86" stroke-width="2.6"/>',
        700: '<path d="M-19 -18 H15 V18 H-19 Z" fill="#fff"/><path d="M15 -10 H21 V14 Q21 18 15 18" fill="#dfe3e6"/><path d="M-13 -10 H9" stroke-width="5"/><path d="M-13 0 H-3 M-13 6 H-3 M-13 12 H-3" stroke-width="2"/><rect x="1" y="-1" width="9" height="13" fill="#8fa3ad" stroke="none"/>',
        800: f'<path d="M-9 -12 Q0 -28 9 -12" fill="none" stroke-width="2.6"/><path d="M-11 -12 H11 L8 12 H-8 Z" fill="#aab4b8"/><path d="M-13 12 H13 V18 H-13 Z" fill="#6f7c82"/><path d="M-3 -8 L3 0 L-2 8" fill="none" stroke="{INK}" stroke-width="1.8"/>',
        900: '<path d="M-22 -14 V18 M22 0 V18" stroke-width="4"/><path d="M-21 2 H21 V12 H-21 Z" fill="#3f78b5"/><path d="M-20 -4 Q-20 -9 -14 -9 H-8 Q-3 -9 -3 2 H-20 Z" fill="#fff"/>',
        1000: f'{rays}<circle r="11" fill="{FLASH}"/>',
    }[number])


def door(number, x, y, k=1.0, text=plain, open=False, with_sign=True):  # noqa: A002
    """The door of a room, 64 x 112 times k with its frame. (x, y) is the middle of its base. open: one looks into the room, and its sign hangs there."""
    inside = ROOMS[number]
    g = f'<path d="M-32 0 V-84 Q-32 -112 0 -112 Q32 -112 32 -84 V0 Z" fill="{WOOD}"/>'
    if open:
        g += f'<path d="M-25 0 V-82 Q-25 -104 0 -104 Q25 -104 25 -82 V0 Z" fill="{inside}"/><path d="M-25 0 L-46 10 V-90 L-25 -96 Z" fill="#3f78b5"/><circle cx="-41" cy="-38" r="2.6" fill="{BRASS}"/>'
    else:
        g += f'<path d="M-25 0 V-82 Q-25 -104 0 -104 Q25 -104 25 -82 V0 Z" fill="#3f78b5"/><path d="M-9 -2 V-28 M9 -2 V-28" stroke-width="1.2" opacity=".6"/><circle cx="18" cy="-36" r="3.4" fill="{BRASS}"/>'
    g += f'<rect x="-23" y="-90" width="46" height="25" rx="4" fill="{CREAM}"/>' + _words(0, -71, text(number), 18 if number < 1000 else 17)
    if with_sign:
        g += sign(number, 0, -34, .86) if open else f'<circle cx="-3" cy="-40" r="16.5" fill="{CREAM}" stroke-width="1.6"/>' + sign(number, -3, -40, .52)
    return _at(x, y, k, g)


# ---- the stairs
def _flight(x0, y0, x1, y1, steps, thick, colour, width):
    """Some steps from (x0, y0) up to (x1, y1) as one band with a stepped upper side."""
    dx, dy = (x1 - x0) / steps, (y1 - y0) / steps
    d = f'M{x0:.1f} {y0:.1f}' + ''.join(f' V{y0 + dy * (i + 1):.1f} H{x0 + dx * (i + 1):.1f}' for i in range(steps))
    return f'<path d="{d} V{y1 + thick:.1f} L{x0:.1f} {y0 + thick:.1f} Z" fill="{colour}" stroke="{DARK}" stroke-width="{width}" stroke-linejoin="round"/>'


def _label(s, x, y, words, size, side):
    """A plate whose middle line is at y. side -1: its right edge is at x; 1: its left edge is at x."""
    wide = max(1.5, len(words) * .6 + .6) * size
    left = x if side > 0 else x - wide
    s.rect(round(left, 1), round(y - size * .68, 1), round(wide, 1), round(size * 1.36, 1), CREAM, DARK, 1.6, r=5)
    s.text(round(left + wide / 2, 1), round(y + size * .36, 1), words, size=size, bold=True)


def tower(s, x, y, height=440, low=0, high=1000, half=104, labels=True, text=plain, side=-1, rooms=True, band=(), on=False, size=18):
    """The lighthouse cut open, with the step low at y and the step high at y - height; (x, y) is the middle of its foot. Returns where the step n is: at(n) = (x, y).
    low and high are hundreds. Each turn has ten steps: five go to the right in front, five come back behind, and one stands at a window again.
    With high = 1000 the lamp is on top and needs about 1.3 * half more. Below and above a piece one sees that the tower goes on.
    half: half of its width at the foot. labels: True for all doors, False for none, or any steps, for example {372, 400}. side: -1 at the left, 1 at the right.
    band: pieces of the stairs in a colour, for example [(350, 449, GOLD)]. on: the lamp flashes."""
    assert low % 100 == high % 100 == 0 and 0 <= low < high <= 1000
    per, wall = height / (high - low), 9
    up = lambda n: y - per * (n - low)                                       # noqa: E731
    edge = lambda n: half * (1 - .2 * (n - low) / 1000)                      # noqa: E731
    left, post = lambda n: x - edge(n) + wall, lambda n: x + edge(n) * .04

    def at(n):
        assert low <= n <= high
        part = n % 10 / 5
        return round(left(n) + (post(n) - left(n)) * min(part, 2 - part), 1), round(up(n), 1)

    a, b = edge(low), edge(high)
    if high == 1000:
        s.add(lantern(x, up(1000), b / 78, on))
    else:
        s.path(f'M{x - b:.1f} {up(high)} q{b / 4:.1f} -14 {b / 2:.1f} -5 t{b / 2:.1f} -3 t{b / 2:.1f} 1 t{b / 2:.1f} 7 Z', fill='#fff', stroke=INK, width=2)
    if low:
        s.path(f'M{x - a:.1f} {y} q{a / 4:.1f} 14 {a / 2:.1f} 5 t{a / 2:.1f} 3 t{a / 2:.1f} -1 t{a / 2:.1f} -7 Z', fill='#fff', stroke=INK, width=2)
    s.poly([(x - a, y), (x - b, up(high)), (x + b, up(high)), (x + a, y)], fill='#fff', stroke=INK, width=2.4)
    s.poly([(x - a + wall, y), (x - b + wall, up(high)), (x + b - wall, up(high)), (x + a - wall, y)], fill=STONE, stroke=INK, width=1)
    for n in range(low, high, 100):                                          # the rooms: a wall, a door and the sign
        p, q, top = post(n), x + edge(n) - wall, post(n + 100)
        s.poly([(p, up(n)), (top, up(n + 100)), (x + edge(n + 100) - wall, up(n + 100)), (q, up(n))], fill=ROOMS[n], stroke=DARK, width=1.2)
        if rooms:
            k = min(per * 100 / 52, (q - p) / 84)
            s.add(_at(p + 16 * k, up(n), k, f'<path d="M-9 0 V-24 Q-9 -33 0 -33 Q9 -33 9 -24 V0 Z" fill="#3f78b5"/><circle cx="5" cy="-14" r="1.6" fill="{BRASS}" stroke="none"/>', line=1.6),
                  sign(n, p + 53 * k, up(n) - 24 * k, .86 * k))
    for first, last, colour in band:
        assert low <= first <= last <= high
        s.poly([(left(first), up(first)), (left(last), up(last)), (post(last), up(last)), (post(first), up(first))], fill=colour, opacity=.75)
    near, thick = per * 10 >= 22, max(1.6, min(7, per * 2.2))
    for behind in (True, False):                                             # first all flights at the back, then all in front
        for n in range(low, high, 10):
            (p, q), (u, v) = at(n + 5), (at(n + 10) if behind else at(n))
            if near:
                s.add(_flight(p, q, u, v, 5, thick, '#dcc39b', .8) if behind else _flight(u, v, p, q, 5, thick, WOOD, .9))
            else:
                s.line(p, q + .5, u, v + .5, '#cdb288' if behind else DARK, 1.3 if behind else 1.9)
    for n in range(low, high + 1, 10):
        if 0 < n < high:                                                     # the window of each tenth step, in the wall and, seen near, beside it
            tall = per * 10 * (.5 if near else .6)
            s.rect(round(x - edge(n) - 1, 1), round(up(n) - tall - per * 2, 1), wall + 2, round(tall, 1), '#4f86a8' if not near else GLASS, INK if near else None, 1)
            if near:
                s.add(_window(left(n) + per * 3.4, up(n) - per * 1.6, per * 3.6, per * 5))
    for n in range(low, high + 1, 100):
        s.line(round(left(n), 1), up(n) + 1.5, round(x + edge(n) - wall, 1), up(n) + 1.5, DARK, 3.4)
    for n in (range(low, high + 1, 100) if labels is True else sorted(labels or ())):
        start = x + side * edge(n)
        s.line(round(start, 1), up(n), round(start + side * 14, 1), up(n), INK, 2.4)
        _label(s, start + side * 14, up(n), text(n), size, side)
    return at


def _window(x, y, w, h):
    """A window with a round top. (x, y) is the middle of its lower edge."""
    r = w / 2
    return (f'<path d="M{x - r:.1f} {y:.1f} V{y - h + r:.1f} A{r:.1f} {r:.1f} 0 0 1 {x + r:.1f} {y - h + r:.1f} V{y:.1f} Z" fill="{GLASS}" stroke="{DARK}" stroke-width="{max(1.2, min(4, w * .09)):.1f}" stroke-linejoin="round"/>'
            f'<path d="M{x:.1f} {y:.1f} V{y - h:.1f} M{x - r:.1f} {y - h * .45:.1f} H{x + r:.1f}" stroke="{DARK}" stroke-width="{max(.8, min(2.4, w * .05)):.1f}"/>')


def wall(s, colour=STONE, joint=JOINT, bottom=None):
    """The stones of the lighthouse from inside, over the whole sheet down to bottom."""
    bottom = s.h if bottom is None else bottom
    s.rect(0, 0, s.w, bottom, colour)
    for i, y in enumerate(range(34, int(bottom), 46)):
        for j in range(-1, int(s.w / 150) + 1):
            x = j * 150 + (i * 67) % 150
            s.path(f'M{x} {y} h{58 + (i * 31 + j * 47) % 40} M{x + 20} {y} v{18 if y + 18 < bottom else 0}', stroke=joint, width=2.4, opacity=0, extra='stroke-linecap="round"')


def stairs(s, x, y, low, high, wide, rise, labels=None, text=plain, windows=True, doors=True, chalk=(), body=46, behind=True, size=18):
    """A piece of the stairs pulled straight: it rises to the right from the step low to the step high. Returns where one stands on the step n: at(n) = (x, y).
    (x, y) is the left end of the step low, each step is wide long and rise high, and the lowest step is body high. So it needs (high - low + 1) * wide and (high - low) * rise + body.
    Ten steps near: wide 60, rise 24. A hundred steps: wide 6.4, rise 2.4. labels None takes what has room; or give the steps.
    windows, doors: True, or False for a piece without. chalk: the steps with a stroke of chalk in front. behind: paint the stone wall over the whole sheet first."""
    assert 0 <= low < high and wide > 0
    at = lambda n: (round(x + wide * (n - low + .5), 1), round(y - rise * (n - low), 1))           # noqa: E731
    if behind:
        wall(s)
    steps, tens, k = range(low, high + 1), [n for n in range(low, high + 1) if n % 10 == 0], min(1.0, max(wide * 10 / 150, .4))
    if tens and windows and wide * 10 >= 24:
        for n in tens:
            if n and not (doors and n % 100 == 0):
                s.add(_window(at(n)[0], at(n)[1] - 78 * k, 44 * k, 66 * k))
    if doors:
        for n in tens:
            if n % 100 == 0 and n in ROOMS:
                s.add(door(n, *at(n), max(.84, k), text, with_sign=k > .6))
    foot = y + body
    d = f'M{x} {foot} V{y}' + ''.join(f' H{x + wide * (i + 1):.1f} V{y - rise * (i + 1):.1f}' for i in range(len(steps) - 1)) + f' H{x + wide * len(steps):.1f} V{foot} Z'
    s.path(d, fill=WOOD, stroke=DARK, width=2.4 if wide >= 12 else 1.6, extra='stroke-linejoin="round"')
    end, under = x + wide * len(steps), body + 20                             # the wood under the steps is paler, so the big brown piece stays calm
    if foot - (at(high)[1] + under) > 30:
        s.poly([(x + 3 + wide + wide * 20 / rise, foot - 3), (end - 3, at(high)[1] + under), (end - 3, foot - 3)], fill='#d9bd92', stroke='#c29c68', width=2)
    if wide >= 24:
        for n in steps:                                                      # a lighter tread, so that one counts the steps
            s.rect(round(x + wide * (n - low), 1), at(n)[1], wide, 7, '#d6b384', DARK, 1.6)
    if labels is None:
        each = next((e for e in (1, 10, 100) if wide * e >= (len(text(high)) * .62 + .7) * size), 1000)
        labels = [n for n in steps if n % each == 0]
    for n in chalk:
        assert low <= n <= high
        w = min(8, wide * .6)
        s.line(at(n)[0], at(n)[1] + (12 if wide >= 24 else 3 + w / 2), at(n)[0], at(n)[1] + (body - 10 if wide >= 24 else 15 + w / 2), CHALK, round(w, 1))
    for n in sorted(labels):
        px, py = at(n)
        low_edge = py + (11 if wide >= 24 else 24 if chalk else 9)
        w = (len(text(n)) * .6 + .5) * size
        s.rect(round(px - w / 2, 1), low_edge, round(w, 1), round(size * 1.3, 1), CREAM, DARK, 1.4, r=4)
        s.text(px, low_edge + size, text(n), size=size, bold=True)
    return at


def tag(s, x, y, words, dx=0, dy=-46, size=20, colour=GOLD):
    """A label with a tip at (x, y). Its middle is at (x + dx, y + dy)."""
    w, h, mx, my = (len(words) * .58 + 1) * size, size * 1.5, x + dx, y + dy
    flat = abs(dy) * w < abs(dx) * h
    base = [(mx - (w / 2 - 4) * (1 if dx > 0 else -1), my - 7), (mx - (w / 2 - 4) * (1 if dx > 0 else -1), my + 7)] if flat else [(max(mx - w / 2 + 12, min(mx + w / 2 - 12, x + dx * .5)) + e, my + (h / 2 - 3) * (1 if dy < 0 else -1)) for e in (-7, 7)]
    s.poly([(x, y), *base], fill=colour, stroke=INK, width=2)
    s.rect(round(mx - w / 2, 1), round(my - h / 2, 1), round(w, 1), h, colour, INK, 2, r=7)
    s.poly([(base[0][0] + (x - base[0][0]) * .16, base[0][1] + (y - base[0][1]) * .16), (base[1][0] + (x - base[1][0]) * .16, base[1][1] + (y - base[1][1]) * .16), (mx, my)], fill=colour)
    s.text(mx, my + size * .36, words, size=size, bold=True)


# ---- places for a scene
def quay(s, ground=230, night=False, door_at=70, open_door=False):
    """Outside, at the foot of the lighthouse. People stand on the stones at y = ground or a little below; the water is behind them.
    door_at: where the front door is, with the white wall round it, or None for a quay without the lighthouse. night: dark, with stars."""
    sky, sea, stones = ((NIGHT, '#1b2a44', '#7a7f8a') if night else ('#dff0f4', '#9dcbd8', '#d9cfbd'))
    s.rect(0, 0, s.w, s.h, sky)
    if night:
        for i in range(26):
            s.dot((i * 137 + 40) % s.w, (i * 53 + 14) % max(30, ground - 90), '#fdf3d0', 1.6 + (i % 3) * .6)
    else:
        s.add(cloud(s.w * .5, 46), cloud(s.w * .8, 74, .7))
        s.path(f'M{s.w * .45} {ground - 62} Q{s.w * .62} {ground - 100} {s.w * .78} {ground - 72} T{s.w} {ground - 78} V{ground - 50} H{s.w * .45} Z', fill='#c6d9c0')
    s.rect(0, ground - 62, s.w, 66, sea)
    waves(s, [(u, ground - 44 + (u // 110 % 2) * 20) for u in range(200, int(s.w) - 30, 110)], 2.2)
    s.rect(0, ground - 8, s.w, s.h - ground + 8, stones)
    s.line(0, ground - 8, s.w, ground - 8, DARK, 2.4)
    joint = '#666b77' if night else '#bfb39d'
    for i, y in enumerate(range(ground + 26, int(s.h), 34)):
        s.line(0, y, s.w, y, joint, 1.6)
        for u in range((i * 55) % 110, int(s.w), 110):
            s.line(u, y - 34, u, y, joint, 1.6)
    if door_at is not None:
        s.path(f'M{door_at - 96} {ground} L{door_at - 74} 0 H{door_at + 74} L{door_at + 96} {ground} Z', fill='#c9cfda' if night else '#fff', stroke=INK, width=2.4)
        s.rect(door_at - 52, ground - 6, 104, 12, '#a8a294', DARK, 2, r=3)
        s.path(f'M{door_at - 36} {ground - 6} V{ground - 94} Q{door_at - 36} {ground - 128} {door_at} {ground - 128} Q{door_at + 36} {ground - 128} {door_at + 36} {ground - 94} V{ground - 6} Z', fill=RED if not open_door else ROOMS[0], stroke=DARK, width=5)
        if open_door:
            s.add(sign(0, door_at + 2, ground - 50, .9))
        else:
            s.path(f'M{door_at - 12} {ground - 8} V{ground - 124} M{door_at + 12} {ground - 8} V{ground - 124}', stroke='#8f2d22', width=1.6)
            s.dot(door_at + 24, ground - 58, BRASS, 5)


def room(s, number=None, floor=240, window=(560, 120), colour=None):
    """Inside the lighthouse behind the door with this number: a round wall in the colour of the room, a window with the sea, and a floor of boards.
    floor: where the wall ends at the two sides. People stand below it. window: the middle of the window, or None. The writer puts the furniture."""
    wall(s, colour or ROOMS.get(number, STONE), '#00000012')
    if window:
        x, y = window
        s.path(f'M{x - 42} {y + 56} V{y - 18} A42 42 0 0 1 {x + 42} {y - 18} V{y + 56} Z', fill='#dff0f4')
        s.rect(x - 42, y + 14, 84, 42, '#9dcbd8')
        waves(s, [(x - 34, y + 30), (x + 2, y + 44)], 2.2)
        s.path(f'M{x - 42} {y + 56} V{y - 18} A42 42 0 0 1 {x + 42} {y - 18} V{y + 56} Z M{x} {y - 60} V{y + 56} M{x - 42} {y} H{x + 42}', stroke=DARK, width=5, opacity=0)
        s.rect(x - 52, y + 54, 104, 11, WOOD, DARK, 2, r=3)
    s.path(f'M0 {floor} Q{s.w / 2} {floor - 30} {s.w} {floor} V{s.h} H0 Z', fill='#dcbb8c', stroke=DARK, width=2.4)
    for i, y in enumerate(range(floor + 26, int(s.h), 30)):
        s.line(0, y, s.w, y, '#c29c68', 1.8)
        for u in range(60 + (i * 90) % 200, int(s.w), 200):
            s.line(u, y, u, min(s.h, y + 30), '#c29c68', 1.8)


def coast(s, horizon=110):
    """Sky, sea and grass for the road. The road lies in the grass, for example at y = horizon + 110."""
    s.rect(0, 0, s.w, horizon + 10, '#dff0f4')
    s.add(cloud(s.w * .3, 40), cloud(s.w * .74, 58, .7))
    s.rect(0, horizon - 16, s.w, 50, '#9dcbd8')
    waves(s, [(u, horizon - 2 + (u // 130 % 2) * 12) for u in range(150, int(s.w) - 30, 130)], 2)
    s.path(f'M0 {horizon + 26} Q{s.w * .25} {horizon + 4} {s.w * .5} {horizon + 24} T{s.w} {horizon + 18} V{s.h} H0 Z', fill='#bcd6a0')


def road(s, x0, x1, y, low=0, high=10000, labels=True, text=plain, size=18, lamp_house=True):
    """The coast road from the step low at x0 to the step high at x1; people walk at y. Returns where the step n is: at(n) = (x, y).
    A white stone stands after each 1000 steps and an inn after each 10 000, both behind the road, and the small lighthouse stands at 0.
    If the stones have less than 12 from one to the next, only the inns are drawn.
    labels: True for each stone and inn that has room, False, or the steps. text: a function for the number, needed from 10 000 on."""
    assert 0 <= low < high and high - low <= 200000
    at = lambda n: (round(x0 + (x1 - x0) * (n - low) / (high - low), 1), y)   # noqa: E731
    s.path(f'M0 {y - 12} H{s.w} V{y + 18} H0 Z', fill='#e9dab4', stroke='#b79f6c', width=2)
    s.path(f'M0 {y + 4} H{s.w}', stroke='#cdb67f', width=2.4, opacity=0, extra='stroke-dasharray="22 16"')
    space = (x1 - x0) * 1000 / (high - low)
    marks = [n for n in range(-(-low // 1000) * 1000, high + 1, 1000) if n and (space >= 12 or n % 10000 == 0)]
    q = min(1, max(.4, ((space if space >= 12 else space * 10) * .7 - 1) / 31))                          # an inn must not hide the stones beside it
    if low == 0 and lamp_house:
        s.add(_at(x0, y - 12, q, '<path d="M-20 0 L-13 -82 H13 L20 0 Z" fill="#fff"/><path d="M-16.2 -46 H16.2 L18 -24 H-18 Z" fill="#cf4a3c" stroke="none"/><path d="M-7 0 V-14 Q0 -22 7 -14 V0 Z" fill="#8a6238"/>'
                  '<rect x="-12" y="-102" width="24" height="20" fill="#fbdc86"/><path d="M-18 -102 L0 -120 L18 -102 Z" fill="#cf4a3c"/>'))
    for n in marks:
        px = at(n)[0]
        shown = n in labels if not isinstance(labels, bool) else labels and (n % 10000 == 0 or space >= (len(text(n)) * .6 + 1.1) * size)
        words = text(n) if shown else ''
        if n % 10000 == 0:
            wide = max(66, (len(words) * .58 + .8) * size)
            s.add(_at(px, y - 12, q, f'<rect x="-31" y="-56" width="62" height="56" fill="{CREAM}"/><path d="M-41 -54 L-24 -90 H24 L41 -54 Z" fill="{RED}"/><path d="M12 -84 V-102 H21 V-84" fill="{CREAM}"/>'
                      '<path d="M-7 0 V-24 Q0 -32 7 -24 V0 Z" fill="#8a6238"/><rect x="-25" y="-28" width="12" height="13" fill="#fbdc86"/><rect x="13" y="-28" width="12" height="13" fill="#fbdc86"/>'))
            if words:
                board_y = y - 68 if q == 1 else round(y - 20 - 102 * q - size * 1.3, 1)                  # on the wall, or over the roof of a small inn
                s.rect(round(px - wide / 2, 1), board_y, round(wide, 1), round(size * 1.3, 1), CREAM, DARK, 2, r=4)
                s.text(px, board_y + size, words, size=size, bold=True)
        else:
            half = max(8, (len(words) * .6 + .5) * size / 2) if words else min(9, space * .3)
            tall = size * 1.9 if words else max(12, min(20, space * .7))
            s.path(f'M{px - half:.1f} {y - 12} V{y - 12 - tall * .7:.1f} Q{px - half:.1f} {y - 12 - tall:.1f} {px - half * .5:.1f} {y - 12 - tall:.1f} H{px + half * .5:.1f} Q{px + half:.1f} {y - 12 - tall:.1f} {px + half:.1f} {y - 12 - tall * .7:.1f} V{y - 12} Z', fill='#fff', stroke=INK, width=2)
            if words:
                s.text(px, round(y - 12 - size * .55, 1), words, size=size, bold=True)
    return at


# ---- the peppermints
SIZE = dict(mint=(22, 22), roll=(92, 26), tin=(74, 60), crate=(108, 88))      # how wide and how high each thing is with k = 1


def mint(x, y, k=1.0):
    """One white peppermint, 22 wide. For all four things (x, y) is the middle of the lower edge."""
    return _at(x, y, k, f'<circle cy="-11" r="10" fill="{MINT}" stroke="#55806a" stroke-width="2"/><path d="M0 -11 Q5 -12 5 -17 M0 -11 Q-2 -6 -7 -7 M0 -11 Q-4 -15 -7 -14" fill="none" stroke="#9cc5ad" stroke-width="1.8"/>')


def roll(x, y, k=1.0):
    """Ten peppermints in green paper, 92 x 26. In the gap of the paper one counts the ten."""
    g = f'<path d="M-32 -13 L-45 -23 L-41 -13 L-45 -3 Z M32 -13 L45 -23 L41 -13 L45 -3 Z" fill="{PAPER}" stroke="{LEAF}"/><rect x="-35" y="-25" width="70" height="24" rx="6" fill="{PAPER}" stroke="{LEAF}"/><rect x="-29" y="-20.5" width="58" height="15" rx="2" fill="{LEAF}" stroke="none"/>'
    return _at(x, y, k, g + ''.join(f'<rect x="{-28.2 + 5.7 * i:.1f}" y="-20" width="4.6" height="14" rx="2" fill="{MINT}" stroke="none"/>' for i in range(10)))


def tin(x, y, k=1.0, number=''):
    """A tin of ten rolls, 74 x 60, with a lid and a green band. number: a text in the place of its peppermint sign."""
    g = f'<rect x="-34" y="-48" width="68" height="47" rx="5" fill="{TIN}" stroke="#5b6a72"/><rect x="-34" y="-37" width="68" height="27" fill="{PAPER}" stroke="#5b6a72" stroke-width="1.4"/><rect x="-37" y="-59" width="74" height="13" rx="4" fill="#e3eaed" stroke="#5b6a72"/>'
    return _at(x, y, k, g + (_words(0, -16, number, 21, '#fff') if number else '<circle cy="-23.5" r="10" fill="#fff" stroke="none"/><path d="M0 -23.5 Q5 -25 5 -30 M0 -23.5 Q-2 -18 -7 -19 M0 -23.5 Q-4 -28 -7 -27" fill="none" stroke="#3f8f5b" stroke-width="1.8"/>'))


def crate(x, y, k=1.0, number=''):
    """A wooden crate of ten tins, 108 x 88. number: a text in the place of its peppermint sign."""
    g = '<rect x="-52" y="-86" width="104" height="85" rx="2" fill="#dcbb8c" stroke-width="2.6"/><path d="M-52 -58 H52 M-52 -29 H52" stroke-width="1.8"/><path d="M-52 -86 H-39 V-1 H-52 Z M39 -86 H52 V-1 H39 Z" fill="#c79f68"/>'
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="1.8" fill="{DARK}" stroke="none"/>' for a in (-45.5, 45.5) for b in (-73, -44, -14))
    return _at(x, y, k, g + (f'<rect x="-35" y="-58" width="70" height="30" rx="4" fill="{CREAM}"/>' + _words(0, -35, number, 25) if number else f'<circle cy="-43.5" r="17" fill="#fff" stroke="{PAPER}" stroke-width="5"/><path d="M0 -43.5 Q8 -46 8 -54 M0 -43.5 Q-3 -35 -11 -36 M0 -43.5 Q-6 -50 -11 -49" fill="none" stroke="{PAPER}" stroke-width="2.6"/>'))


THING = dict(mint=mint, roll=roll, tin=tin, crate=crate)


def opened(kind, x, y, k=1.0):
    """A roll, a tin or a crate that is opened, 290 x 130 times k: the ten things in it stand in two rows of five. (x, y) is the middle of the lower edge.
    So each one shows the same thing: one big piece is ten of the next smaller ones."""
    inner, edge, inside, dx, small = dict(roll=('mint', LEAF, '#7dbb92', 46, 1.55), tin=('roll', '#5b6a72', TIN, 55, .56), crate=('tin', DARK, '#dcbb8c', 53, .62))[kind]
    g = f'<rect x="-143" y="-128" width="286" height="126" rx="{dict(roll=4, tin=14, crate=2)[kind]}" fill="{inside}" stroke="{edge}" stroke-width="{6 if kind != "roll" else 2.4}"/>'
    if kind == 'roll':
        g += f'<path d="M-143 -128 q-14 16 0 32 q-14 16 0 32 q-14 16 0 32 q-14 16 0 30 M143 -128 q14 16 0 32 q14 16 0 32 q14 16 0 32 q14 16 0 30" fill="{PAPER}" stroke="{LEAF}"/>'
    if kind == 'tin':
        g += f'<rect x="-136" y="-69" width="272" height="8" fill="{PAPER}" stroke="none"/>'
    if kind == 'crate':
        g += '<path d="M-140 -65 H140" stroke-width="4"/>'
    places = [(dx * (i % 5 - 2), -74 if i < 5 else -14) for i in range(10)]
    if kind == 'tin':
        places = [(a, b - 10) for a, b in places]
    assert len(set(places)) == 10
    return _at(x, y, k, g + ''.join(THING[inner](a, b, small) for a, b in places))


ROW = dict(crate=(2, 122, 100), tin=(3, 86, 72), roll=(1, 102, 36), mint=(2, 34, 34))     # things in a row, the step to the right, the step up
HIGH = dict(crate=2, tin=3, roll=5, mint=5)


def packs(s, x, y, crates=0, tins=0, rolls=0, mints=0, k=1.0, gap=34):
    """A number as peppermints that lie free: from the left crates, tins, rolls, singles, each group from the bottom up. (x, y) is the lower left corner.
    Returns dict(crate=[...], tin=[...], roll=[...], mint=[...], end=x): the middle of the lower edge of each thing, and where the last group ends.
    A row has at most 2 crates, 3 tins, 1 roll, 2 singles. With more than 4, 9, 5 or 10 of a kind the group gets wider and not higher.
    With k = 1 full groups are 230, 246, 92 and 56 wide, and nothing is higher than 204; use k = .9 for a number with four digits."""
    places = {}
    for kind, n in (('crate', crates), ('tin', tins), ('roll', rolls), ('mint', mints)):
        assert 0 <= n <= 40
        row, dx, dy = ROW[kind]
        block, places[kind] = row * HIGH[kind], []
        columns = max(min(row, n), -(-n // block) * row if n > block else 0)
        if n > block:                                                       # fill whole columns of the full height
            order = [(c, r) for c in range(-(-n // HIGH[kind])) for r in range(HIGH[kind])][:n]
            columns = order[-1][0] + 1
        else:
            order = [(i % row, i // row) for i in range(n)]
        for c, r in order:
            px, py = x + k * (dx * c + SIZE[kind][0] / 2), y - k * dy * r
            places[kind].append((px, py))
            s.add(THING[kind](px, py, k))
        assert len(places[kind]) == n
        if n:
            x += k * (dx * columns - (dx - SIZE[kind][0]) + gap)
    return places | dict(end=x - k * gap if any(places.values()) else x)


def card(kind, x, y, k=1.0, words=''):
    """A paper card for playing, 104 x 128 times k, with one mint, roll, tin or crate and its number under it. (x, y) is the middle of the lower edge."""
    small = dict(mint=1.7, roll=.94, tin=.95, crate=.72)[kind]
    g = f'<rect x="-50" y="-126" width="100" height="125" rx="10" fill="#fffdf7" stroke="{INK}"/>'
    return _at(x, y, k, g + THING[kind](0, (-62 if words else -38) + SIZE[kind][1] * small / 2 - 12, small) + (_words(0, -14, words, 26) if words else ''))


# ---- the board with four hooks
def plate(x, y, digit, k=1.0, turn=0):
    """One wooden plate with a digit and the hole for the hook, 62 x 78 times k. (x, y) is its hole."""
    assert len(str(digit)) == 1
    return _at(x, y, k, f'<rect x="-31" y="-12" width="62" height="78" rx="7" fill="#ecd2a8" stroke-width="2.6"/><path d="M-24 2 q10 4 18 0 M4 58 q10 -4 20 0" fill="none" stroke="#cba06b" stroke-width="2"/><circle r="5" fill="{DARK}"/>' + _words(0, 56, digit, 50), turn)


def board(s, x, y, digits, k=1.0):
    """The board at the front door with four hooks, 344 x 128 times k, its upper left corner at (x, y). digits: four signs from the left, and a space is an empty hook: '4007', '4  7'.
    Returns where the hook i is, 0 at the left: a plate hangs there with plate(*at(i), digit, k)."""
    assert len(digits) == 4, 'the board has four hooks'
    at = lambda i: (round(x + k * (52 + 80 * i), 1), round(y + k * 38, 1))    # noqa: E731
    s.add(_at(x, y, k, f'<path d="M110 2 L172 -24 L234 2" fill="none" stroke-width="4"/><circle cx="172" cy="-25" r="5" fill="{INK}"/><rect width="344" height="128" rx="10" fill="#7f9c8e" stroke-width="6"/>'))
    for i, digit in enumerate(digits):
        if digit != ' ':
            s.add(plate(*at(i), digit, k))
        s.add(_at(*at(i), k, f'<path d="M0 -18 V-3 Q0 9 9 7 Q14 4 12 -2" fill="none" stroke="{INK}" stroke-width="7"/><path d="M0 -18 V-3 Q0 9 9 7 Q14 4 12 -2" fill="none" stroke="{BRASS}" stroke-width="3.6"/>'))
    return at


# ---- the label strips of Ulla
def strip(s, x, y, groups, size=44, folded=True, signs=None, mark=(), colour=CREAM):
    """A strip of paper with a long number, folded between the groups of digits. x is its RIGHT end and y its upper edge, so strips under each other have ones under ones.
    groups: the digits from left to right, for example ('3', '040', '500'), and a space in a group is an empty field. folded False: one flat strip without gaps.
    signs: one word for each fold, for example ('万',), written on the strip at the fold. mark: places with a yellow ground, 0 is the ones at the right.
    It is 1.5 * size high. Returns where the place i is, counted from the right: at(0) is the middle of the ones, and at(0, 1) is at the lower edge under them, for the tip of a tag."""
    groups, signs = [str(g) for g in groups], list(signs or [''] * (len(groups) - 1))
    assert groups and all(groups) and len(signs) == len(groups) - 1
    field, pad, high, tilt, places = size * .74, size * (.2 if folded else 0), size * 1.5, size * (.17 if folded else 0), []
    edge = x if folded else x - size * .2
    panels = []
    for i, group in enumerate(reversed(groups)):
        extra = size * 1.08 if i and signs[-i] else 0
        wide = len(group) * field + 2 * pad + extra
        panels.append((edge - wide, wide, group, extra, i))
        edge -= wide
    if not folded:
        s.rect(round(edge - size * .2, 1), y, round(x - edge + size * .2, 1), high, colour, DARK, 2.4, r=3)
    for left, wide, group, extra, i in panels:
        y0, y1 = (y + tilt, y) if i % 2 == 0 else (y, y + tilt)             # the next panel goes the other way, as in a paper fan
        slope = (y1 - y0) / wide
        if folded:
            s.poly([(left, y0), (left + wide, y1), (left + wide, y1 + high), (left, y0 + high)], fill=colour if i % 2 == 0 else '#eadfc6', stroke=DARK, width=2.4)
        for j, digit in enumerate(reversed(group)):
            px = left + wide - extra - pad - field * (j + .5)
            top = y0 + slope * (px - left)
            turn = f'transform="translate({px:.1f} {top:.1f}) skewY({degrees(atan2(slope, 1)):.2f})"'
            places.append((round(px, 1), round(top + high / 2, 1)))
            if len(places) - 1 in mark:
                s.add(f'<g {turn}><rect x="{-field / 2 + 1.5:.1f}" y="{size * .12:.1f}" width="{field - 3:.1f}" height="{high - size * .24:.1f}" rx="5" fill="{GOLD}" stroke="{RUST}" stroke-width="2.4"/></g>')
            if digit == ' ':
                s.add(f'<g {turn}><rect x="{-field / 2 + 4:.1f}" y="{size * .24:.1f}" width="{field - 8:.1f}" height="{high - size * .48:.1f}" rx="4" fill="#fff" stroke="{RUST}" stroke-width="2" stroke-dasharray="5 4"/></g>')
            else:
                s.add(f'<g {turn}>{_words(0, size * 1.12, digit, size)}</g>')
        if extra:
            px = left + wide - extra / 2 - pad
            s.add(f'<g transform="translate({px:.1f} {y0 + slope * (px - left):.1f}) skewY({degrees(atan2(slope, 1)):.2f})">{_words(0, size * 1.1, signs[-i], size * .92, RUST)}</g>')
    if not folded and len(groups) > 1:                                      # where the folds will be
        for left, *_ in panels[:-1]:
            s.line(round(left, 1), y - 7, round(left, 1), y + high + 7, RUST, 2, '5 5')

    def at(i, under=0):
        assert 0 <= i < len(places)
        return places[i][0], round(places[i][1] + under * high / 2, 1)
    return at


# ---- squares: tiles, mirrors, cloth
CLOTH = ('#d98a8a', '#7fa8c9', '#e6c774', '#8fbf9f', '#b39ac6')


def square(kind, x, y, a=40, n=0, tint=None):
    """One square with its upper left corner at (x, y): a 'tile' of the floor, a 'mirror' of Clara or a patch of 'cloth' of Nell. n chooses the pattern of the cloth."""
    if kind == 'mirror':
        return (f'<rect x="{x + 1:.1f}" y="{y + 1:.1f}" width="{a - 2:.1f}" height="{a - 2:.1f}" rx="2" fill="{tint or "#d3e6ee"}" stroke="{BRASS}" stroke-width="{max(2, a * .1):.1f}"/>'
                f'<path d="M{x + a * .28:.1f} {y + a * .58:.1f} L{x + a * .58:.1f} {y + a * .28:.1f} M{x + a * .44:.1f} {y + a * .72:.1f} L{x + a * .72:.1f} {y + a * .44:.1f}" stroke="#fff" stroke-width="{a * .09:.1f}" stroke-linecap="round"/>')
    if kind == 'cloth':
        c, r = tint or CLOTH[n % 5], a * .11
        dots = (f'<circle cx="{x + a / 2:.1f}" cy="{y + a / 2:.1f}" r="{r:.1f}" fill="#fff" opacity=".8"/>', f'<path d="M{x + a * .3:.1f} {y + a / 2:.1f} H{x + a * .7:.1f} M{x + a / 2:.1f} {y + a * .3:.1f} V{y + a * .7:.1f}" stroke="#fff" stroke-width="{a * .07:.1f}" opacity=".8"/>', '')[n % 3]
        return (f'<rect x="{x + .8:.1f}" y="{y + .8:.1f}" width="{a - 1.6:.1f}" height="{a - 1.6:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>{dots}'
                f'<rect x="{x + a * .13:.1f}" y="{y + a * .13:.1f}" width="{a * .74:.1f}" height="{a * .74:.1f}" fill="none" stroke="{CREAM}" stroke-width="{max(1.2, a * .045):.1f}" stroke-dasharray="{a * .12:.1f} {a * .08:.1f}"/>')
    assert kind == 'tile'
    return f'<rect x="{x + 1:.1f}" y="{y + 1:.1f}" width="{a - 2:.1f}" height="{a - 2:.1f}" rx="{a * .06:.1f}" fill="{tint or TINTS[0]}" stroke="{DARK}" stroke-width="{max(1.2, min(2.2, a * .07)):.1f}"/>'


def rectangle(s, x, y, columns, rows, a, kind='tile', across=None, down=None, gap=0, words=None, size=20, tints=TINTS):
    """A rectangle of columns x rows squares with the side a, its upper left corner at (x, y): a product.
    across, down: the parts of the two sides, for example across=(20, 4), down=(10, 5); gap is the space between the parts. A part can be 0, as the tens of 305.
    Each part of a floor has its own colour and its own small sign. Below a = 7 only each tenth line is drawn.
    words: two lists with the texts over the parts of the upper side and beside the parts of the left side.
    Returns part(i, j) = (middle x, middle y, width, height) for the part i from the left and j from the top."""
    across, down = tuple(across or (columns,)), tuple(down or (rows,))
    assert sum(across) == columns and sum(down) == rows and min(across + down) >= 0
    xs = [x + a * sum(across[:i]) + gap * i for i in range(len(across))]
    ys = [y + a * sum(down[:j]) + gap * j for j in range(len(down))]
    number = 0
    for j, (top, high) in enumerate(zip(ys, down, strict=True)):
        for i, (left, wide) in enumerate(zip(xs, across, strict=True)):
            tint = tints[(i + 2 * j) % len(tints)]
            if not wide or not high:
                continue
            if kind != 'tile' or wide * high <= 40:
                for r in range(high):
                    for c in range(wide):
                        s.add(square(kind, left + a * c, top + a * r, a, c + 2 * r + number, tint if kind == 'tile' else None))
                number += wide * high
                continue
            s.rect(round(left, 1), round(top, 1), round(a * wide, 1), round(a * high, 1), tint, DARK, 2.2)
            each, thin = (1, max(.7, min(1.6, a * .08))) if a >= 7 else (10, .8)
            d = ''.join(f'M{left + a * c:.1f} {top:.1f} v{a * high:.1f}' for c in range(each, wide, each)) + ''.join(f'M{left:.1f} {top + a * r:.1f} h{a * wide:.1f}' for r in range(each, high, each))
            if d:
                s.path(d, stroke=DARK, width=round(thin, 1), opacity=0)
            if a >= 11 and (i + 2 * j) % 4:                                 # a small sign on each tile: dot, cross, stroke
                e, mark = a * .14, (i + 2 * j) % 4
                one = {1: f'm-{e:.1f} 0 h{2 * e:.1f}', 2: f'm0 -{e:.1f} v{2 * e:.1f}', 3: f'm-{e:.1f} -{e:.1f} l{2 * e:.1f} {2 * e:.1f} m0 -{2 * e:.1f} l-{2 * e:.1f} {2 * e:.1f}'}[mark]
                s.path(''.join(f'M{left + a * (c + .5):.1f} {top + a * (r + .5):.1f}{one}' for r in range(high) for c in range(wide)), stroke=DARK, width=1.4, opacity=0, extra='stroke-opacity=".45"')
    part = lambda i, j: (xs[i] + a * across[i] / 2, ys[j] + a * down[j] / 2, a * across[i], a * down[j])        # noqa: E731
    if words:
        for i, t in enumerate(words[0]):
            s.text(round(part(i, 0)[0], 1), y - 10, t, size=size, bold=True)
        for j, t in enumerate(words[1]):
            s.text(x - 12, round(part(0, j)[1] + size * .36, 1), t, at='end', size=size, bold=True)
    return part


# ---- the lamps
def lantern(x, y, k=1.0, on=False, beam=300):
    """The top of the lighthouse: the round gallery, the room of glass with the big lamp, the red roof. (x, y) is the middle of the floor of step 1000; it is 128 k high and 184 k wide.
    on: the lamp flashes, with a beam to each side. beam: how long a beam is."""
    g = ''
    if on:
        g += f'<path d="M0 -50 L{-beam} -112 V12 Z M0 -50 L{beam} -112 V12 Z" fill="{FLASH}" stroke="none" opacity=".75"/>'
    g += f'<path d="M-42 0 V-84 H42 V0 Z" fill="{"#fff6cf" if on else "#cfdde3"}"/><path d="M-50 -84 Q-30 -116 0 -120 Q30 -116 50 -84 Z" fill="{RED}"/><path d="M0 -120 V-132" stroke-width="4"/><circle cy="-133" r="4" fill="{BRASS}"/>'
    g += f'<path d="M0 -4 V-24" stroke-width="7"/><path d="M-15 -24 H15 L19 -34 H-19 Z" fill="{BRASS}"/><ellipse cy="-52" rx="18" ry="19" fill="{FLASH if on else "#8796a0"}"/><path d="M-16 -60 H16 M-18 -52 H18 M-16 -44 H16" stroke-width="1.5"/>'
    if on:
        g += ''.join(f'<path d="M{25 * cos(t):.1f} {-52 + 25 * sin(t):.1f} L{34 * cos(t):.1f} {-52 + 34 * sin(t):.1f}" stroke="{RUST}" stroke-width="4"/>' for t in (radians(30 + 60 * i) for i in range(6)))
    g += '<path d="M-42 -84 V0 M42 -84 V0" stroke-width="3"/><path d="M-90 -28 H-42 M42 -28 H90 M-90 -14 H-42 M42 -14 H90 M-88 0 V-28 M-72 0 V-28 M-56 0 V-28 M56 0 V-28 M72 0 V-28 M88 0 V-28" fill="none" stroke-width="2.6"/>'
    return _at(x, y, k, g + f'<rect x="-92" y="0" width="184" height="12" rx="3" fill="{RED}"/>')


def quay_lamp(x, y, k=1.0, on=False):
    """The small lamp on the quay: a post with an arm and a round glass that hangs from it, 150 k high. (x, y) is the foot of the post. on: it flashes, with a ring of light and no beam."""
    light = f'<circle cx="34" cy="-92" r="44" fill="{FLASH}" stroke="none" opacity=".35"/><circle cx="34" cy="-92" r="30" fill="{FLASH}" stroke="none" opacity=".55"/>' if on else ''
    rays = ''.join(f'<path d="M{34 + 22 * cos(t):.1f} {-92 + 22 * sin(t):.1f} L{34 + 31 * cos(t):.1f} {-92 + 31 * sin(t):.1f}" stroke="{RUST}" stroke-width="4"/>' for t in (radians(a) for a in (-20, 40, 90, 140, 200))) if on else ''
    return _at(x, y, k, f'{light}<path d="M0 0 V-142 H34 V-118 M0 -118 L22 -142" fill="none" stroke="{INK}" stroke-width="7"/><path d="M-13 0 H13 V-10 H-13 Z" fill="{INK}"/><path d="M0 -4 V-140 H33" fill="none" stroke="#4d7c5a" stroke-width="3"/>'
               f'<circle cx="34" cy="-92" r="16" fill="{FLASH if on else "#8796a0"}"/><path d="M19 -104 Q34 -126 49 -104 Z" fill="#4d7c5a"/>{rays}')


# ---- the speaking tube and words
def horn(x, y, k=1.0, turn=0):
    """One end of the speaking tube. The pipe ends at (x, y) and the mouth opens to the right, 44 k further; turn is in degrees with the clock."""
    return _at(x, y, k, f'<path d="M-4 -7 Q20 -8 40 -27 V27 Q20 8 -4 7 Z" fill="{BRASS}" stroke="#7a5a1c" stroke-width="2.6"/><ellipse cx="40" rx="8" ry="27" fill="#6b4c16" stroke="#7a5a1c" stroke-width="2.6"/><path d="M4 -3 Q20 -5 31 -14" fill="none" stroke="#f6dc94" stroke-width="3"/><path d="M-4 -9 V9" stroke="#7a5a1c" stroke-width="5"/>', turn)


def tube(s, points, k=1.0, clips=True):
    """The brass speaking tube along some points, with a horn at each end that looks the way the pipe goes. From the top of the stairs to the kitchen:
    tube(s, [(400, 60), (360, 60), (360, 330), (410, 330)]). clips: small holders on the long pieces."""
    assert len(points) >= 2
    d = 'M' + ' L'.join(f'{a} {b}' for a, b in points)
    for colour, width in (('#7a5a1c', 15), (BRASS, 10), ('#f6dc94', 2.6)):
        s.path(d, stroke=colour, width=round(width * k, 1), opacity=0, extra='stroke-linejoin="round"')
    for (a, b), (c, e) in zip(points, points[1:], strict=False):
        if clips and abs(a - c) + abs(b - e) > 90 * k:
            u, v, upright = (a + c) / 2, (b + e) / 2, abs(b - e) > abs(a - c)
            s.add(_at(u, v, k, f'<rect x="-13" y="-5" width="26" height="10" rx="3" fill="{DARK}"/>', 0 if upright else 90))
    for (a, b), (c, e) in ((points[1], points[0]), (points[-2], points[-1])):
        s.add(horn(c, e, k, round(degrees(atan2(e - b, c - a)), 1)))


def bubble(s, x, y, w, h, tip, words=(), size=20, shout=False, colour='#ffffff'):
    """What somebody says. Its upper left corner is at (x, y), and its tail goes to tip, near a mouth or a horn. words: the lines. shout: an edge with teeth."""
    mx, my, (tx, ty) = x + w / 2, y + h / 2, tip
    if abs(ty - my) * w >= abs(tx - mx) * h:
        side = y + h if ty > my else y
        c = max(x + 24, min(x + w - 24, tx))
        tail = [(c - 11, side), tip, (c + 11, side)]
    else:
        side = x + w if tx > mx else x
        c = max(y + 20, min(y + h - 20, ty))
        tail = [(side, c - 10), tip, (side, c + 10)]
    if shout:
        across, down = max(4, round(w / 26)), max(2, round(h / 26))
        corner = [(x + w * i / across, y) for i in range(across)] + [(x + w, y + h * i / down) for i in range(down)] + [(x + w - w * i / across, y + h) for i in range(across)] + [(x, y + h - h * i / down) for i in range(down)]
        out = []
        for (a, b), (c, d) in zip(corner, corner[1:] + corner[:1], strict=True):
            u, v = (a + c) / 2, (b + d) / 2
            out += [(a, b), (u + (9 if u == x + w else -9 if u == x else 0), v + (9 if v == y + h else -9 if v == y else 0))]
        s.poly(tail, fill=colour, stroke=INK, width=2.6)
        s.poly(out, fill=colour, stroke=INK, width=2.6)
    else:
        s.poly(tail, fill=colour, stroke=INK, width=2.6)
        s.rect(x, y, w, h, colour, INK, 2.6, r=14)
    inner = [(a + (mx - a) * .06, b + (my - b) * .12) if (a, b) != tuple(tip) else ((tail[0][0] + tail[2][0]) / 2 + (tx - (tail[0][0] + tail[2][0]) / 2) * .6, (tail[0][1] + tail[2][1]) / 2 + (ty - (tail[0][1] + tail[2][1]) / 2) * .6) for a, b in tail]
    s.poly(inner, fill=colour)
    for i, t in enumerate(words):
        s.text(mx, round(my + size * .36 + (i - (len(words) - 1) / 2) * size * 1.25, 1), t, size=size, bold=True)


# ---- the guests. The feet stand at (x, y), as for kit.person
GUESTS = dict(
    vesta=dict(h=124, coat='#2f63a8', hair='#f1eee6', wide=20, hem=27),                                  # stout, a blue coat with brass buttons, white curls, big red felt slippers
    ulla=dict(h=140, coat='#cfc3a0', hair='#e0bd62', wide=8, hem=11),                                    # thin, a pale dress with ink on the sleeve, a long fair plait, a pen behind her ear
    yola=dict(h=120, coat='#f3f0e4', hair='#3a2418', wide=10, hem=15, skin='#c98f62'),                   # young, a green apron with a peppermint, dark curls that are tied up
    tibor=dict(h=160, coat='#a9573a', hair='#33261f', wide=13, hem=15, trousers=.34, legs='#4a4a55'),    # tall, a cook's hat, a white apron, floury arms
    william=dict(h=132, coat='#4d7c5a', hair='#a7a096', wide=13, hem=13, trousers=.42, legs='#5b4a3a'),  # a flat cap, a green waistcoat, a short grey beard, a belt with a folded rule
    eleanor=dict(h=146, coat='#8d2f4a', hair='#1f1a1c', wide=9, hem=17, skin='#eebf9c'),                 # a long dark red dress, black hair in a low knot with a white streak, a newspaper under her arm
)


def cap(x, y, k=1.0, turn=0):
    """William's flat cap. (x, y) is the middle of its lower edge; a stick of tiles fits under it if it is lifted."""
    return _at(x, y, k, '<path d="M-18 0 Q-24 -16 -4 -18 Q16 -19 18 -5 L29 -1 Q30 4 20 3 Q0 -2 -18 0 Z" fill="#7a6248"/><path d="M-16 -6 Q0 -10 18 -5" fill="none" stroke-width="1.4"/><circle cx="-1" cy="-18" r="2" fill="#5b4a3a"/>', turn, line=1.6)


def guest(name, x, y, k=1.0, look=1, arm=None, bare=False):
    """Vesta, Ulla, Yola, Tibor, William or Eleanor of this volume, and Sorrel, Clara, Nell or Edmund of the village. Each one looks the same in each chapter.
    look is 1 (right) or -1 (left), and arm is the angle of the front arm in degrees, 0 = forward. bare: William without his cap."""
    if name in ('sorrel', 'clara', 'nell', 'edmund'):
        return kit.person(name, x, y, k, look, arm)
    c = dict(skin=kit.SKIN, trousers=.1, legs='#3b3a36') | GUESTS[name]
    h, skin, hair, coat, wide, hem = (c[i] for i in ('h', 'skin', 'hair', 'coat', 'wide', 'hem'))
    hy, sh, hip, a = 17 - h, 36 - h, -h * c['trousers'], radians(-62 if arm is None else arm)
    ax, ay = wide - 4 + 42 * cos(a), sh + 6 - 42 * sin(a)
    mix = lambda t: (wide - 4 + 42 * t * cos(a), sh + 6 - 42 * t * sin(a))     # noqa: E731
    sleeve = lambda t, u, colour, w: '<path d="M{:.1f} {:.1f} L{:.1f} {:.1f}" stroke="{}" stroke-width="{}"/>'.format(*mix(t), *mix(u), colour, w)       # noqa: E731
    smile = f'<path d="M4 {hy + 6} q4 3.5 7 0" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    fringe = f'<path d="M-15.5 {hy + 5} C-20 {hy - 18} 12 {hy - 24} 15 {hy - 5} C6 {hy - 7} -5 {hy - 8} -15.5 {hy + 5} Z" fill="{hair}" stroke="none"/>'
    swirl = lambda u, v, r: f'<circle cx="{u}" cy="{v}" r="{r}" fill="#fff" stroke="none"/><path d="M{u} {v} q{r * .5} -{r * .1} {r * .5} -{r * .6} M{u} {v} q-{r * .2} {r * .5} -{r * .7} {r * .4} M{u} {v} q-{r * .4} -{r * .4} -{r * .7} -{r * .3}" fill="none" stroke="{PAPER}" stroke-width="1.4"/>'   # noqa: E731
    back = front = over = tail = ''                                          # behind the body, on the coat, on the arm, on the head
    feet = ''.join(f'<path d="M{d} {hip - 4:.1f} V-3 h6" fill="none" stroke="{c["legs"]}" stroke-width="7"/>' for d in (-6, 7))
    if name == 'vesta':
        feet = f'<path d="M-9 {hip - 4:.1f} V-6 M9 {hip - 4:.1f} V-6" stroke="#d8c9b0" stroke-width="8"/>' + ''.join(f'<path d="M{d} 0 Q{d - 2} -13 {d + 8} -12 Q{d + 23} -10 {d + 23} 0 Z" fill="{RED}" stroke="{INK}" stroke-width="1.6"/><circle cx="{d + 15}" cy="-9" r="3.4" fill="{CREAM}" stroke="{INK}" stroke-width="1"/>' for d in (-18, 2))
        front = f'<path d="M5 {sh + 2} L9 {hip:.1f}" stroke="#1d3f70" stroke-width="1.8"/>' + ''.join(f'<circle cx="{13 + i * .9:.1f}" cy="{sh + 12 + 15 * i}" r="3.1" fill="{GOLD}" stroke="#7a5a1c" stroke-width=".8"/>' for i in range(5)) + f'<path d="M-9 {sh - 1} Q3 {sh + 9} 15 {sh - 1}" fill="none" stroke="#1d3f70" stroke-width="5"/>'
        tail = ''.join(f'<circle cx="{u}" cy="{hy + v}" r="{r}" fill="{hair}" stroke="#a9a499" stroke-width="1.2"/>' for u, v, r in ((-14, 4, 6), (-16, -5, 6.5), (-11, -14, 7), (-1, -18, 7), (9, -14, 6))) + f'<circle cx="2" cy="{hy + 5}" r="3" fill="#e79a8a" stroke="none" opacity=".7"/>' + smile
    if name == 'ulla':
        front = f'<path d="M-8 {sh + 30} H9" stroke="#9a8d68" stroke-width="2.4"/><path d="M-5 {sh - 2} L1 {sh + 6} L8 {sh - 2}" fill="none" stroke="#fff" stroke-width="3.4"/>'
        over = sleeve(.58, .82, '#26365e', 8) + '<circle cx="{:.1f}" cy="{:.1f}" r="2.8" fill="#26365e" stroke="none"/><circle cx="{:.1f}" cy="{:.1f}" r="1.9" fill="#26365e" stroke="none"/>'.format(*mix(.4), *mix(.24))
        tail = fringe + f'<path d="M-13 {hy + 1} C-22 {hy + 14} -15 {hy + 30} -18 {hy + 50}" fill="none" stroke="#a9812c" stroke-width="9"/><path d="M-13 {hy + 1} C-22 {hy + 14} -15 {hy + 30} -18 {hy + 50}" fill="none" stroke="{hair}" stroke-width="6.5" stroke-dasharray="6 3.4"/><path d="M-20 {hy + 48} l5 8" stroke="#26365e" stroke-width="4"/>'
        tail += f'<path d="M-14 {hy + 4} L-2 {hy - 24} Q6 {hy - 34} 4 {hy - 24} Q2 {hy - 16} -6 {hy - 10}" fill="#fff" stroke="{INK}" stroke-width="1.3"/><path d="M5 {hy + 7} h5" stroke="{INK}" stroke-width="1.4"/>'
    if name == 'yola':
        front = ''.join(f'<path d="M{-10 - i} {sh + 9 + 14 * i} H{12 + i}" stroke="#d98a8a" stroke-width="2.6"/>' for i in range(5)) + f'<path d="M-3 {sh - 1} L-1 {sh + 14} L{-9} {hip - 1:.1f} H{hem} L12 {sh + 14} L9 {sh - 1}" fill="{PAPER}" stroke="{LEAF}" stroke-width="2"/>{swirl(6, sh + 28, 7)}<path d="M-7 {sh + 46} H14" stroke="{LEAF}" stroke-width="2"/>'
        back = ''.join(f'<circle cx="{u}" cy="{hy + v}" r="{r}" fill="{hair}" stroke="none"/>' for u, v, r in ((-17, -15, 8), (-25, -10, 7), (-26, 0, 6.5), (-20, -5, 7)))
        tail = fringe + f'<path d="M-15 {hy - 2} Q-4 {hy - 20} 14 {hy - 8}" fill="none" stroke="{PAPER}" stroke-width="5"/><path d="M3 {hy + 5} q5 6 9 0 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
    if name == 'tibor':
        front = f'<path d="M-4 {sh - 2} L-1 {sh + 16} H12 L10 {sh - 2}" fill="none" stroke="#fff" stroke-width="3.4"/><path d="M-4 {sh + 14} H14 L17 {hip + 14:.1f} H-9 Z" fill="#fff" stroke="#b9b2a6" stroke-width="1.6"/><path d="M-3 {sh + 42} H14" stroke="#b9b2a6" stroke-width="2"/>'
        over = sleeve(.42, .95, skin, 8) + ''.join('<circle cx="{:.1f}" cy="{:.1f}" r="{}" fill="#fff" stroke="none"/>'.format(*mix(t), r) for t, r in ((.5, 3.4), (.62, 3), (.74, 3.8), (.86, 3.4)))
        over += ''.join(f'<circle cx="{ax + u:.1f}" cy="{ay + v:.1f}" r="1.5" fill="#fff" stroke="#b9b2a6" stroke-width=".6"/>' for u, v in ((9, 5), (4, 11), (12, 12)))
        tail = f'<path d="M-15 {hy + 6} C-20 {hy - 3} -17 {hy - 10} -10 {hy - 10} L-9 {hy} Z" fill="{hair}" stroke="none"/><path d="M-15 {hy - 8} L-17 {hy - 26} C-30 {hy - 34} -16 {hy - 50} -6 {hy - 43} C0 {hy - 54} 14 {hy - 50} 13 {hy - 42} C28 {hy - 42} 26 {hy - 26} 16 {hy - 24} L15 {hy - 8} Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M-15 {hy - 9} H15" stroke="#b9b2a6" stroke-width="2"/>'
        tail += f'<path d="M0 {hy + 7} Q6 {hy + 1} 8 {hy + 5} Q11 {hy + 1} 18 {hy + 7} Q11 {hy + 9} 8 {hy + 7} Q5 {hy + 9} 0 {hy + 7} Z" fill="{hair}" stroke="none"/>'
    if name == 'william':
        front = f'<path d="M0 {sh - 2} L6 {sh + 14} L11 {sh - 2} Z" fill="#fff" stroke="none"/><path d="M6 {sh + 14} V{hip - 6:.1f}" stroke="#2d5138" stroke-width="1.8"/><path d="M-13 {hip - 3:.1f} H14" stroke="#7a4a2b" stroke-width="6"/><path d="M-8 {hip - 5:.1f} l-3 24 M-4 {hip - 5:.1f} l1 24" stroke="{GOLD}" stroke-width="4"/>'
        over = sleeve(.0, .95, CREAM, 8) + sleeve(.68, .9, '#d8c9b0', 8)
        tail = f'<path d="M-15 {hy + 6} C-20 {hy - 4} -17 {hy - 13} -7 {hy - 12} L-8 {hy + 2} Z" fill="{hair}" stroke="none"/><path d="M-11 {hy + 3} C-10 {hy + 16} 0 {hy + 21} 9 {hy + 18} C15 {hy + 15} 16 {hy + 8} 14 {hy + 4} C8 {hy + 7} -4 {hy + 8} -11 {hy + 3} Z" fill="{hair}" stroke="none"/><path d="M5 {hy + 9} q4 3 7 0" fill="none" stroke="{INK}" stroke-width="1.4"/>'
        tail += f'<path d="M-15 {hy - 1} C-17 {hy - 20} 8 {hy - 21} 13 {hy - 9} C4 {hy - 9} -6 {hy - 9} -15 {hy - 1} Z" fill="{hair}" stroke="none"/>' if bare else cap(0, hy - 7)
    if name == 'eleanor':
        front = f'<path d="M-5 {sh - 2} L2 {sh + 9} L9 {sh - 2}" fill="#fff" stroke="#fff" stroke-width="3"/><path d="M1 {sh + 20} v-9 l6 -2 v9" fill="none" stroke="{GOLD}" stroke-width="2"/><circle cx="-.6" cy="{sh + 20}" r="2.2" fill="{GOLD}" stroke="none"/><circle cx="5.4" cy="{sh + 18}" r="2.2" fill="{GOLD}" stroke="none"/>'
        back = f'<circle cx="-15" cy="{hy + 8}" r="9" fill="{hair}" stroke="none"/>'
        over = f'<g transform="translate(-9 {sh + 32}) rotate(-14)"><rect x="-15" y="-11" width="30" height="36" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M-10 -5 H10" stroke="{INK}" stroke-width="3.4"/><path d="M-10 3 H-2 M-10 8 H-2 M-10 13 H-2 M-10 18 H10" stroke="{INK}" stroke-width="1.3"/><rect x="2" y="1" width="8" height="12" fill="#8fa3ad" stroke="none"/></g>'
        tail = fringe + f'<path d="M-13 {hy - 2} Q-7 {hy - 15} 8 {hy - 13}" fill="none" stroke="#f1eee6" stroke-width="3"/><path d="M5 {hy + 6} q3 2.4 6 -.5" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    g = back + feet + f'<path d="M{-wide} {sh} L{wide} {sh} L{hem} {hip:.1f} L{-hem} {hip:.1f} Z" fill="{coat}" stroke="{coat}" stroke-width="6"/>' + front
    if name == 'eleanor':
        g, over = g + over, ''
    if name in ('yola', 'ulla'):
        g += f'<path d="M{-wide - 2} {sh - 2} L{-hem - 2} {hip:.1f} H{hem + 2}" fill="none" stroke="{DARK}" stroke-width="1" opacity=".45"/>'
    g += sleeve(0, 1, kit.PAPER, 11) + sleeve(0, 1, coat, 8) + over + f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{skin}" stroke="none"/><circle cx="0" cy="{hy}" r="15.5" fill="{skin}" stroke="none"/>{tail}'
    g += f'<circle cx="4" cy="{hy - 1}" r="1.7" fill="{INK}" stroke="none"/><circle cx="11" cy="{hy - 1}" r="1.7" fill="{INK}" stroke="none"/>'
    return f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke-linecap="round" stroke-linejoin="round">{g}</g>'


def zita(x, y, k=1.0, look=1, step=False, rest=False, turn=0):
    """Zita, the old white goat with a long beard and a post bag on each side. Her feet stand at (x, y); she is 106 k long and 92 k high.
    step: she walks. rest: she lies. turn: degrees, for example -20 if she climbs to the right."""
    legs = '' if rest else 'M-24 -26 L-32 -2 M-15 -24 L-12 -2 M14 -24 L8 -2 M22 -26 L31 -3' if step else 'M-24 -26 V-2 M-16 -24 V-2 M14 -24 V-2 M22 -26 V-2'
    down = 20 if rest else 0
    bag = lambda u, v, colour: f'<path d="M{u - 15} {v} H{u + 15} V{v + 19} Q{u + 15} {v + 25} {u + 9} {v + 25} H{u - 9} Q{u - 15} {v + 25} {u - 15} {v + 19} Z" fill="{colour}" stroke="{INK}"/>'     # noqa: E731
    g = bag(-10, -55, '#8a5a2b') + f'<path d="{legs}" fill="none" stroke="{INK}" stroke-width="8"/><path d="{legs}" fill="none" stroke="#e9e5da" stroke-width="5"/>' if legs else bag(-10, -55, '#8a5a2b')
    if rest:
        g += f'<path d="M-26 -24 q-12 4 -6 4 h30 M18 -24 q20 2 24 4 h-26" fill="none" stroke="{INK}" stroke-width="8"/><path d="M-26 -24 q-12 4 -6 4 h30 M18 -24 q20 2 24 4 h-26" fill="none" stroke="#e9e5da" stroke-width="5"/>'
    g += f'<path d="M-32 -46 q-10 -2 -11 -12 q9 0 14 6" fill="#fff" stroke="{INK}"/>'
    g += f'<path d="M-31 -48 Q-4 -56 20 -49 L32 -72 Q40 -82 52 -76 L63 -62 Q63 -55 54 -55 L46 -56 Q42 -38 29 -26 Q26 -20 18 -21 L-20 -20 Q-34 -20 -36 -34 Q-36 -44 -31 -48 Z" fill="#fff" stroke="{INK}"/>'
    g += f'<path d="M50 -55 Q50 -42 44 -36 Q57 -40 58 -55 Z" fill="#e3dccb" stroke="{INK}" stroke-width="1.6"/><path d="M38 -77 Q32 -98 14 -92 M44 -78 Q42 -100 24 -102" fill="none" stroke="{INK}" stroke-width="6.4"/><path d="M38 -77 Q32 -98 14 -92 M44 -78 Q42 -100 24 -102" fill="none" stroke="#c9b894" stroke-width="3.6"/>'
    g += f'<path d="M36 -70 Q24 -72 20 -63 Q30 -59 37 -64 Z" fill="#efe9dc" stroke="{INK}" stroke-width="1.6"/><circle cx="48" cy="-69" r="2.2" fill="{INK}" stroke="none"/><path d="M44 -74 l7 1" stroke="{INK}" stroke-width="1.6"/><path d="M56 -58 h5" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M-19 -50 L-15 -38 M7 -52 L4 -38" stroke="#6b4423" stroke-width="4.4"/>{bag(-5, -44, "#c98f4e")}<path d="M-20 -44 H10 L-5 -31 Z" fill="#b57a3a" stroke="{INK}"/><circle cx="-5" cy="-31" r="2.6" fill="{GOLD}" stroke="{INK}" stroke-width="1"/><path d="M-13 -44 V-52 H1 V-44" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k * look} {k}) translate(0 {down})" stroke-linecap="round" stroke-linejoin="round" stroke-width="2">{g}</g>'
