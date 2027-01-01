"""The things of Two Baskets Lane in S2: rods and bands, the counting table, the cart, the white line, baskets, the squared book, strips, money, the clock and the guests.

A number has one picture in the whole volume (see "What the chapters share" in the plan of S2), so each tale takes the picture from here.
A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet. Many of them return where a thing stands.

The rods: one, ten with a red band, a hundred with a blue band
    rod, bundle, raft      one rod, ten rods, ten bundles; ghost=True draws only the dashed outline of a thing that has gone
    band                   an empty red or blue band: closed, open, or as it flies away
    heap, heap_width       a number that lies free: the big bundles at the left, the loose rods at the right
The place
    lane, room             the background outside and inside; people stand below the horizon
    willow, cottage, sign  a tree, a house with a red roof, the sign with the two baskets
    table                  the counting table with its three trays; it returns the places of the grooves, the edges and the digits
    cart, cart_place       the cart with up to ten big bundles, with or without the donkey
    wall                   the white line from 0 to 1000, or a part of it; it returns where a number stands
    open_line              the line in the dust, with only the marks that the writer names
Baskets, paper, money, time
    apple, basket          an apple; the round or the tall basket, closed with a number on it or open with the apples in it
    ten_basket             the small flat basket with room for ten apples
    squares, columns       a page of the squared book; an addition or a subtraction in it, in the English or the Vietnamese way
    strips                 paper strips end to end, and some of them folded away
    money, pay             a coin or a note; some of them in a row
    shell, price           the sign of the village money; a label with a price
    town_clock, tower      the clock with a mark for each minute; the tower that has it
Guests
    guest, hand_of         the ten people of the volume; where the hand of one of them is
    hanno, kip             the donkey and the parrot
    euclid_asleep          the cat, round like a 0
From landing: jump (one hop on a line), tally, clock, crate, meadow, cloud. From kit: cat, person for Oliver, Alice and Abel.
"""
from math import cos, pi, radians, sin
from types import SimpleNamespace

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, boat, clock, cloud, crate, jump, lighthouse, meadow, oak, tally  # noqa: F401

RED, BLUE, PLAIN = '#cf4a3c', '#2f66ad', '#d9bd86'       # the two bands, and the plain tray
RED_EDGE, BLUE_EDGE = '#86271c', '#173a68'
WILLOW, WILLOW_EDGE, CUT = '#b9bf6a', '#59622a', '#f4efc4'      # a rod, its outline, and its pale end
TRAYS = ('blue', 'red', 'plain')                         # from left to right, as the digits
TRAY = dict(blue=('#5b8fce', '#2c5688'), red=('#dd7466', '#8f2d22'), plain=('#e3cb9a', '#8a6238'))
TINT = dict(blue='#d3e3f5', red='#f8d6cf', plain='#f7ecd2')     # the same three colours for a column on paper
GROOVES = 9


# ---- the rods
def rod(x, y, k=1.0, turn=0, ghost=False):
    """One willow rod, 120 k long and 12 k wide. It stands on (x, y)."""
    look = f'fill="none" stroke="{WILLOW_EDGE}" stroke-width="3" stroke-dasharray="7 6"' if ghost else f'fill="{WILLOW}" stroke="{WILLOW_EDGE}" stroke-width="2.6"'
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><rect x="-6" y="-120" width="12" height="120" rx="5" {look}/>'
    return g + ('' if ghost else f'<ellipse cy="-115" rx="5" ry="4.4" fill="{CUT}" stroke="{WILLOW_EDGE}" stroke-width="1.8"/><path d="M0 -84 l4 -7 M0 -36 l-4 -7" stroke="{WILLOW_EDGE}" stroke-width="2" stroke-linecap="round"/>') + '</g>'


def bundle(x, y, k=1.0, turn=0, ghost=False):
    """Ten rods with a red band, 48 k wide and 132 k high, standing on (x, y). One can count the ten ends: four, three, two and one."""
    tips = [(-17.4 + 11.6 * i, -96) for i in range(4)] + [(-11.6 + 11.6 * i, -106) for i in range(3)] + [(-5.8 + 11.6 * i, -116) for i in range(2)] + [(0, -126)]
    assert len(tips) == 10
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke-linejoin="round">'
    if ghost:
        return g + f'<path d="M-23 0 V-98 L0 -131 L23 -98 V0 Z" fill="none" stroke="{WILLOW_EDGE}" stroke-width="3" stroke-dasharray="7 6"/></g>'
    g += f'<path d="M-23 0 V-96 H23 V0 Z" fill="{WILLOW}" stroke="{WILLOW_EDGE}" stroke-width="2.6"/><path d="M-11.6 -2 V-94 M0 -2 V-94 M11.6 -2 V-94" stroke="{WILLOW_EDGE}" stroke-width="2"/>'
    g += ''.join(f'<circle cx="{a:.1f}" cy="{b}" r="6" fill="{CUT}" stroke="{WILLOW_EDGE}" stroke-width="2"/>' for a, b in reversed(tips))
    return g + f'<rect x="-26" y="-60" width="52" height="20" rx="4" fill="{RED}" stroke="{RED_EDGE}" stroke-width="2.4"/>{knot(13, -50, RED, RED_EDGE)}</g>'


def raft(x, y, k=1.0, turn=0, ghost=False):
    """Ten red bundles side by side with one broad blue band: a hundred. Each bundle has its own ends and its own red band. It is 130 k wide and 120 k high and stands on (x, y)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke-linejoin="round">'
    if ghost:
        return g + f'<rect x="-64" y="-118" width="128" height="118" rx="6" fill="none" stroke="{BLUE_EDGE}" stroke-width="3.4" stroke-dasharray="10 7"/></g>'
    for i in range(10):
        a = -65 + 13 * i
        g += f'<path d="M{a + .8} 0 V-100 H{a + 12.2} V0 Z" fill="{WILLOW}" stroke="{WILLOW_EDGE}" stroke-width="2"/><path d="M{a + 4.6} -2 V-98 M{a + 8.4} -2 V-98" stroke="{WILLOW_EDGE}" stroke-width="1"/>'
        g += ''.join(f'<circle cx="{a + b:.1f}" cy="{c}" r="2.5" fill="{CUT}" stroke="{WILLOW_EDGE}" stroke-width="1.1"/>' for b, c in ((6.5, -110), (4.4, -106), (8.6, -106), (2.6, -101), (6.5, -101), (10.4, -101)))
        g += f'<rect x="{a - .2}" y="-90" width="13.4" height="13" rx="2.5" fill="{RED}" stroke="{RED_EDGE}" stroke-width="1.5"/>'
    return g + f'<rect x="-69" y="-62" width="138" height="30" rx="5" fill="{BLUE}" stroke="{BLUE_EDGE}" stroke-width="2.6"/>{knot(36, -47, BLUE, BLUE_EDGE, 1.5)}</g>'


def knot(x, y, colour, edge, k=1.0):
    """The bow of a band."""
    return (f'<g transform="translate({x} {y}) scale({k})" fill="{colour}" stroke="{edge}" stroke-width="{2 / k:.1f}" stroke-linejoin="round"><path d="M0 0 L-9 -9 Q-14 -2 -9 7 Z M0 0 L9 -9 Q14 -2 9 7 Z"/>'
            '<circle r="3.2"/></g>')


def band(x, y, k=1.0, colour='red', state='closed', turn=0):
    """An empty band with its middle at (x, y): red, 52 k wide, or blue, 130 k wide and broader. state: closed (a ring), open (a loose ribbon), or flying (a ribbon with the lines of its jump)."""
    c, edge, rx, ry, w = (RED, RED_EDGE, 24, 12, 9) if colour == 'red' else (BLUE, BLUE_EDGE, 62, 36, 14)
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" fill="none" stroke-linecap="round" stroke-linejoin="round">'
    d = f'M{-rx} 0 A{rx} {ry} 0 1 1 {rx} 0 A{rx} {ry} 0 1 1 {-rx} 0 Z' if state == 'closed' else f'M{-rx * 1.1} {ry * .5} Q{-rx * .6} {-ry * 1.5} 0 0 T{rx * 1.1} {-ry * .5}'
    g += f'<path d="{d}" stroke="{edge}" stroke-width="{w + 4}"/><path d="{d}" stroke="{c}" stroke-width="{w}"/>'
    if state == 'closed':
        g += knot(0, ry, c, edge, 1 if colour == 'red' else 1.7)
    if state == 'flying':
        g += ''.join(f'<path d="M{a * rx:.0f} {ry * 1.1 + 7:.0f} l{a * 9:.0f} 13" stroke="{INK}" stroke-width="3"/>' for a in (-.9, -.3, .3, .9))
    return g + '</g>'


GAPS = ((130, 18), (48, 16), (12, 15))                   # how wide a thing is, and the free room beside it


def heap_places(big, red, loose, k=1.0):
    """The middle of each thing of a heap that starts at 0, as three lists, and the width of the heap. After five things there is a wider gap."""
    a, places = 0, []
    for count, (wide, gap) in zip((big, red, loose), GAPS, strict=True):
        assert 0 <= count <= 20
        row = []
        for i in range(count):
            a += 14 if i and i % 5 == 0 else 0
            row.append((a + wide / 2) * k)
            a += wide + gap
        places.append(row)
        a += 22 if count else 0
    last = next((gap for count, (_, gap) in zip((loose, red, big), GAPS[::-1], strict=True) if count), 0)
    return places, (a - last - 22) * k if a else 0


def heap_width(big, red, loose, k=1.0):
    return heap_places(big, red, loose, k)[1]


def heap(x, y, big=0, red=0, loose=0, k=1.0, gone=(0, 0, 0)):
    """A number that lies free: heap(x, y, 2, 4, 6) is 246. (x, y) is the lower left corner. gone: how many of each are only an outline, from the right."""
    places, _ = heap_places(big, red, loose, k)
    return ''.join(thing(x + a, y, k, ghost=i >= len(row) - away) for thing, row, away in zip((raft, bundle, rod), places, gone, strict=True) for i, a in enumerate(row))


# ---- the place
def lane(s, horizon=150, sign_at=None, houses=True):
    """Sky, hills, the village street with willows, and the sandy lane from the horizon to the lower edge. Things and people stand below the horizon.
    sign_at: the x of the sign with the two baskets."""
    s.rect(0, 0, s.w, horizon + 20, '#dff0f4')
    s.add(cloud(s.w * .3, 40, .9), cloud(s.w * .68, 58, .7))
    s.path(f'M0 {horizon - 14} Q{s.w * .2:.0f} {horizon - 62} {s.w * .45:.0f} {horizon - 22} T{s.w} {horizon - 34} V{horizon + 20} H0 Z', fill='#c6d9c0')
    if houses:
        s.add(cottage(s.w * .2, horizon + 6, .62), cottage(s.w * .74, horizon + 6, .56, '#f4e6c8'), willow(s.w * .06, horizon + 10, .8), willow(s.w * .9, horizon + 10, .86))
    s.path(f'M0 {horizon} Q{s.w * .5:.0f} {horizon - 10} {s.w} {horizon} V{s.h} H0 Z', fill='#b7cf96')
    s.path(f'M0 {horizon + 46} Q{s.w * .4:.0f} {horizon + 24} {s.w} {horizon + 40} V{s.h} H0 Z', fill='#ecdcb4')
    for x, y in ((.12, .3), (.33, .62), (.58, .36), (.8, .7), (.93, .3), (.05, .85), (.5, .9)):
        s.add(f'<ellipse cx="{s.w * x:.0f}" cy="{horizon + 46 + (s.h - horizon - 46) * y:.0f}" rx="9" ry="3.4" fill="#d3bd8b"/>')
    if sign_at is not None:
        s.add(sign(sign_at, horizon + 50))


def room(s, horizon=200, wall='#f3e4c8', floor='#cfa673', window=None):
    """A room with a floor of boards. window: the x of a window, or None."""
    s.rect(0, 0, s.w, horizon, wall)
    s.rect(0, horizon, s.w, s.h - horizon, floor)
    s.rect(0, horizon - 9, s.w, 9, WOOD)
    for i in range(1, 9):
        y = horizon + (s.h - horizon) * (i / 8) ** 1.5
        s.line(0, round(y, 1), s.w, round(y, 1), '#b0855a', 1.4)
    if window is not None:
        s.add(f'<g transform="translate({window} {horizon - 50})" stroke="{DARK}" stroke-width="5"><rect x="-42" y="-86" width="84" height="86" rx="4" fill="#cfe8f1"/><path d="M0 -86 V0 M-42 -44 H42" stroke-width="4"/></g>')


def willow(x, y, k=1.0):
    """A willow with hanging branches; (x, y) is the foot of the trunk. It is about 150 k high."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M-10 0 Q-4 -50 -14 -92 H12 Q2 -50 11 0 Z" fill="{DARK}"/><ellipse cy="-106" rx="46" ry="38" fill="#8fab5c"/><g fill="none" stroke-linecap="round" stroke="#7b9a4a" stroke-width="10">'
    g += ''.join(f'<path d="M{a * .55:.0f} -118 Q{a * 1.05:.0f} -104 {a} {b}"/>' for a, b in ((-52, -42), (-38, -28), (-22, -50), (22, -48), (38, -26), (52, -40)))
    return g + '</g><g fill="none" stroke="#b4cb7e" stroke-width="3" stroke-linecap="round"><path d="M-22 -128 Q-44 -112 -45 -56 M-4 -132 Q-16 -104 -15 -66 M10 -132 Q20 -104 17 -62 M26 -126 Q45 -110 46 -54"/></g></g>'


def cottage(x, y, k=1.0, wall='#fdf6e6'):
    """A house with a red roof, 150 x 140 times k; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><rect x="34" y="-142" width="18" height="40" fill="#b98f7a"/><rect x="-62" y="-82" width="124" height="82" fill="{wall}"/>'
            f'<path d="M-76 -78 L-46 -136 H46 L76 -78 Z" fill="{RED}"/><rect x="-46" y="-54" width="32" height="54" rx="3" fill="{WOOD}"/><rect x="8" y="-58" width="36" height="30" fill="#cfe8f1"/><path d="M26 -58 V-28 M8 -43 H44" stroke-width="2"/></g>')


def sign(x, y, k=1.0):
    """The sign at the start of the lane: a round and a tall basket, and nothing written. (x, y) is the foot of its post; it is 150 k high."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><path d="M0 0 V-146" stroke-width="9" stroke-linecap="round"/><path d="M-4 -140 H92 M16 -140 V-126 M80 -140 V-126" fill="none" stroke-width="5"/>'
            f'<rect x="6" y="-126" width="84" height="66" rx="6" fill="{CREAM}"/></g>' + basket(x + 31 * k, y - 70 * k, .21 * k) + basket(x + 69 * k, y - 70 * k, .23 * k, 'tall'))


# ---- the counting table
CELL, RIM, SIDE, TRAY_W = (68, 78), 46, 6, 216           # one groove of a tray, the broad upper edge, the other edges
TRAY_H = RIM + 3 * CELL[1] + SIDE
TABLE_GAP, TABLE_ROOM, TABLE_FACE = 12, 74, 50


def table_width(trays=TRAYS, k=1.0):
    return k * (len(trays) * (TRAY_W + TABLE_GAP) + TABLE_GAP)


def table(s, x, y, k=1.0, big=0, red=0, loose=0, trays=TRAYS, waiting=(), front=(0, 0, 0), gone=(0, 0, 0), digits=None, mark=None, legs=34, top=True):
    """The counting table with its upper left corner at (x, y), 696 x 308 times k for the top, then 50 k for its front board.
    big, red, loose: how many things lie in the blue, the red and the plain tray, at most nine. Grooves are filled as one reads: three rows of three.
    trays: the trays that are on the table. An empty tray stays; a tray that somebody carried away is not in this list.
    waiting: 'red' puts a tied bundle on the upper edge of the red tray, 'blue' a big bundle on the edge of the blue one.
    front: things without a groove, in front of their tray (at most 3, 10 and 10). gone: how many of the things in each tray are only an outline.
    digits: True for the number of things that are still in each tray, or three words for the cards under the trays. mark: the name of a tray with a golden frame. top=False draws the trays alone, for the cart.
    It returns groove(tray, i) for i from 1 to 9, edge(tray), front(tray, i) and digit(tray): each one is a place (x, y) for the foot of a thing."""
    counts = dict(zip(TRAYS, (big, red, loose), strict=True))
    assert all(0 <= n <= GROOVES for n in counts.values()), 'a tray has nine grooves: tie ten, or use front'
    assert all(n == 0 or name in trays for name, n in counts.items()), 'this tray is not on the table'
    assert all(0 <= n <= most for n, most in zip(front, (3, 10, 10), strict=True))
    assert all(0 <= n <= most for n, most in zip(gone, counts.values(), strict=True)), 'more is gone than was there'
    extra, missing = dict(zip(TRAYS, front, strict=True)), dict(zip(TRAYS, gone, strict=True))
    left = {name: x + k * (TABLE_GAP + i * (TRAY_W + TABLE_GAP)) for i, name in enumerate(trays)}
    y0, wide = y + k * TABLE_GAP, table_width(trays, k)
    deep = k * (TRAY_H + 2 * TABLE_GAP + (TABLE_ROOM if any(front) else 0))

    def groove(tray, i):
        assert 1 <= i <= GROOVES
        row, column = divmod(i - 1, 3)
        return left[tray] + k * (SIDE + CELL[0] * (column + .5)), y0 + k * (RIM + CELL[1] * (row + 1) - 7)

    def edge(tray):
        return left[tray] + k * TRAY_W / 2, y0 + k * (RIM - 5)

    def before(tray, i):
        step = 70 if tray == 'blue' else 21.4
        return left[tray] + k * (step * (i - .5) + (3 if tray == 'blue' else 1)), y0 + k * (TRAY_H + 66)

    def digit(tray):
        return left[tray] + k * TRAY_W / 2, y + deep + k * 36

    if top:
        for a in (x + 22 * k, x + wide - 42 * k):
            s.rect(a, y + deep, 20 * k, k * (TABLE_FACE + legs), DARK)
        s.rect(x - 6 * k, y, wide + 12 * k, deep, '#c69a68', DARK, 3 * k, r=8 * k)
        s.rect(x - 6 * k, y + deep - 4 * k, wide + 12 * k, k * TABLE_FACE, WOOD, DARK, 3 * k, r=5 * k)
    for name in trays:
        fill, dark = TRAY[name]
        a = left[name]
        if name == mark:
            s.rect(a - 6 * k, y0 - 6 * k, k * (TRAY_W + 12), k * (TRAY_H + 12), GOLD, INK, 2 * k, r=12 * k)
        s.rect(a, y0, k * TRAY_W, k * TRAY_H, fill, dark, 3.4 * k, r=9 * k)
        s.rect(a + 5 * k, y0 + k * 5, k * (TRAY_W - 10), k * (RIM - 11), '#ffffff', r=6 * k, opacity=.3)
        slot = dict(blue=64, red=32, plain=16)[name]
        for i in range(1, GROOVES + 1):
            gx, gy = groove(name, i)
            s.rect(gx - k * slot / 2, gy - k * 68, k * slot, k * 72, dark, r=min(8, slot / 2) * k, opacity=.62)
        thing, size = dict(blue=(raft, .46), red=(bundle, .48), plain=(rod, .53))[name]
        for i in range(counts[name]):
            s.add(thing(*groove(name, i + 1), size * k) if i < counts[name] - missing[name] else ghost_in_groove(name, *groove(name, i + 1), k))
        for i in range(extra[name]):
            s.add(thing(*before(name, i + 1), (.46 if name == 'blue' else .36 if name == 'red' else .5) * k))
        if name in waiting:
            assert name != 'plain', 'only a tied bundle waits on an edge'
            ex, ey = edge(name)
            s.add(raft(ex, ey + 1 * k, .41 * k) if name == 'blue' else bundle(ex - 32 * k, ey - 16 * k, .5 * k, 90))
    if digits:
        words = digits if digits is not True else [counts[name] - missing[name] for name in TRAYS]
        for name, word in zip(TRAYS, words, strict=True):
            if name in trays:
                dx, dy = digit(name)
                s.rect(dx - 23 * k, dy - 31 * k, 46 * k, 40 * k, TINT[name], TRAY[name][1], 3 * k, r=5 * k)
                s.text(dx, dy, str(word), size=round(33 * k, 1), bold=True)
    return SimpleNamespace(groove=groove, edge=edge, front=before, digit=digit, width=wide, bottom=y + deep + (k * (TABLE_FACE + legs) if top else 0))


def ghost_in_groove(tray, x, y, k=1.0):
    """The pale outline of a thing that somebody took out of its groove."""
    wide = dict(blue=58, red=26, plain=10)[tray]
    return f'<rect x="{x - wide * k / 2:.1f}" y="{y - 64 * k:.1f}" width="{wide * k:.1f}" height="{64 * k:.1f}" rx="{4 * k:.1f}" fill="#fff" fill-opacity=".3" stroke="{'#fff' if tray != 'plain' else DARK}" stroke-width="{2.6 * k:.1f}" stroke-dasharray="{5 * k:.1f} {4 * k:.1f}"/>'


# ---- the cart
CART_BED, CART_W = 66, 330


def cart_place(x, y, k=1.0, i=1, look=1):
    """The foot of the big bundle i on cart(x, y, k). 1 to 5 stand below, 6 to 10 on top of them."""
    assert 1 <= i <= 10
    row, column = divmod(i - 1, 5)
    return x + look * k * (-126 + 63 * column), y - k * (CART_BED + 3 + 58 * row)


def cart(x, y, k=1.0, big=0, look=1, donkey=True, step=False, rack=True):
    """The cart from the side, 330 k wide; (x, y) is the ground under its middle. With the donkey it goes 250 k farther in the direction of look.
    big: how many big bundles it holds; ten fill it. rack=False is a flat cart: its bed is at y - 66 k, and a writer puts the trays on it."""
    assert 0 <= big <= 10 and (rack or big == 0)
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">'
    if donkey:
        g += f'<path d="M150 {-CART_BED + 8} L318 -70" stroke-width="8"/>'
    if rack:
        g += f'<path d="M-163 {-CART_BED} V-190 M163 {-CART_BED} V-190" stroke-width="9"/><path d="M-163 -186 H163" stroke-width="5"/>'
    g += f'<rect x="{-CART_W / 2 - 6}" y="{-CART_BED}" width="{CART_W + 12}" height="20" rx="4" fill="{WOOD}"/></g>'
    g += ''.join(raft(*cart_place(x, y, k, i + 1, look), .44 * k) for i in range(big))
    for a in (-95, 95):
        g += f'<g transform="translate({x + look * a * k} {y - 34 * k}) scale({k})" stroke="{DARK}" fill="none"><circle r="31" fill="#f0dfb8" stroke-width="8"/>'
        g += ''.join(f'<path d="M0 0 L{27 * cos(j * pi / 4):.1f} {27 * sin(j * pi / 4):.1f}" stroke-width="5"/>' for j in range(8)) + f'<circle r="7" fill="{DARK}"/></g>'
    return g + (hanno(x + look * 262 * k, y, k, look, step) + f'<path d="M{x + look * 226 * k} {y - 71 * k} L{x + look * 318 * k} {y - 70 * k}" stroke="{DARK}" stroke-width="{7 * k}" stroke-linecap="round"/>' if donkey else '')


# ---- the white line on the wall, and the line with nothing on it
def wall(s, x, y, length, first=0, last=1000, numbers=True, size=20, stones=True):
    """The low wall across the sheet with the white line at the height y: first stands at x and last at x + length. Returns where the number n stands.
    The wall goes from y - 34, where one can sit, to y + 64. Each ten has a thin mark and each hundred a thick one; the marks of the ones come if they have room.
    numbers: True for the hundreds, or a list of the numbers to write. If first is not 0, the line goes on at the edges of the sheet.
    A hop on the wall needs a light colour: jump(s, at(246), at(346), y - 8, 30, GOLD)."""
    assert 0 <= first < last <= 1000
    unit = length / (last - first)
    at = lambda n: x + (n - first) * unit                                        # noqa: E731
    s.rect(0, y - 34, s.w, 98, '#7f6f5d')
    if stones:
        for row in range(3):
            s.line(0, y - 4 + 27 * row, s.w, y - 4 + 27 * row, '#6b5c4c', 1.6)
            for a in range(30 + 37 * (row % 2), s.w, 74):
                s.line(a, y - 31 + 27 * row, a, y - 6 + 27 * row, '#6b5c4c', 1.6)
        s.rect(0, y + 24, s.w, 40, '#7f6f5d', opacity=.8)
    s.rect(0, y - 42, s.w, 12, '#a89782', '#5d5043', 1.5, r=3)
    low, high = max(0, int(first - x / unit)), min(1000, int(last + (s.w - x - length) / unit))
    s.line(max(0, at(low)) if low else at(0), y, min(s.w, at(high)), y, '#ffffff', 5)
    for n in range(low, high + 1):
        if not 0 <= at(n) <= s.w:
            continue
        if n % 100 == 0:
            s.rect(at(n) - 3.5, y - 22, 7, 44, '#ffffff', r=2)
        elif n % 10 == 0 and unit * 10 >= 4:
            s.line(at(n), y - 12, at(n), y + 12, '#ffffff', 2 if unit * 10 < 12 else 3.2)
        elif unit >= 5:
            s.line(at(n), y - 6, at(n), y + 6, '#ffffff', 1.8)
    for n in ([n for n in range(0, 1001, 100) if 0 <= at(n) <= s.w] if numbers is True else sorted(numbers or ())):
        s.text(at(n), y + 24 + size, str(n), '#ffffff', size=size, bold=True)
    return at


def open_line(s, x, y, length, first, last, marks=(), size=20, dust=True):
    """The line that Jonas scratches into the dust. It has no numbers of its own. Returns where the number n stands, in its true distance.
    marks: the numbers that somebody wrote, or a dict from a number to its words. Hops: jump(s, at(46), at(66), y - 4, words='20')."""
    at = lambda n: x + (n - first) * length / (last - first)                     # noqa: E731
    if dust:
        s.add(f'<ellipse cx="{x + length / 2:.0f}" cy="{y + 8}" rx="{length / 2 + 34:.0f}" ry="{size * 2.1:.0f}" fill="#ecdcb4"/>')
    s.path(f'M{x - 16} {y} Q{x + length * .3:.0f} {y - 1.5} {x + length / 2:.0f} {y} T{x + length + 16} {y}', stroke=DARK, width=5, opacity=0, extra='stroke-linecap="round"')
    for n, words in (marks.items() if isinstance(marks, dict) else ((n, n) for n in marks)):
        s.line(at(n), y - 9, at(n), y + 9, DARK, 4)
        s.text(at(n), y + 13 + size, str(words), size=size, bold=True)
    return at


# ---- baskets and apples
def apple(x, y, k=1.0, colour=RED, ghost=False):
    """One apple, 24 k wide, with its middle at (x, y)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><path d="M0 -8 C-8 -14 -13 -6 -12 1 C-11 9 -5 13 0 10 C5 13 11 9 12 1 C13 -6 8 -14 0 -8 Z" '
    if ghost:
        return g + f'fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="4 4"/></g>'
    return g + f'fill="{colour}" stroke="{RED_EDGE}" stroke-width="1.8"/><path d="M0 -8 Q0 -14 3 -16" fill="none" stroke="{DARK}" stroke-width="2.6"/><path d="M2 -13 Q9 -19 12 -13 Q7 -9 2 -13 Z" fill="#6d9a4c" stroke="none"/><path d="M-7 -3 Q-7 -6 -4 -7" fill="none" stroke="#fff" stroke-width="2.2" opacity=".8"/></g>'


BASKET = dict(round=(170, 92, 5, 2), tall=(94, 166, 2, 5))      # wide, high, and how ten apples lie in it


def apple_place(x, y, k=1.0, kind='round', i=1):
    """The middle of the apple i, from 1 to 10, in the open basket(x, y, k, kind). It is filled from below."""
    assert 1 <= i <= 10
    w, h, across, _ = BASKET[kind]
    row, column = divmod(i - 1, across)
    return x + k * (column - (across - 1) / 2) * 29, y - k * (22 + 29 * row)


def basket(x, y, k=1.0, kind='round', inside=None, label='', heaped=0, colour=RED):
    """One of the two baskets; (x, y) is the middle of its base. kind: round (170 x 92 times k) or tall (94 x 166 times k), both without the handle.
    inside: a number up to ten opens the front, and each apple lies free. label: a number on a paper label, for many apples. heaped: apples that look over the edge, for a full basket, at most 4 and 2."""
    w, h, across, down = BASKET[kind]
    assert inside is None or 0 <= inside <= 10
    assert 0 <= heaped <= (4 if kind == 'round' else 2)
    low = w * (.35 if kind == 'round' else .42)
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-linejoin="round" stroke-linecap="round">'
    g += f'<path d="M{-w / 2 + 8} {-h} C{-w / 2 + 6} {-h - w * .55:.0f} {w / 2 - 6} {-h - w * .55:.0f} {w / 2 - 8} {-h}" fill="none" stroke-width="9"/><path d="M{-w / 2 + 8} {-h} C{-w / 2 + 6} {-h - w * .55:.0f} {w / 2 - 6} {-h - w * .55:.0f} {w / 2 - 8} {-h}" fill="none" stroke="#d8ae74" stroke-width="4"/></g>'
    g += ''.join(apple(x + k * 31 * (i - (heaped - 1) / 2), y - k * (h + 6), 1.3 * k, colour) for i in range(heaped))
    g += f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-linejoin="round" stroke-linecap="round">'
    bulge = w / 2 + (8 if kind == 'round' else -1)
    d = f'M{-w / 2} {-h} Q{-bulge} {-h * .3:.0f} {-low:.0f} 0 H{low:.0f} Q{bulge} {-h * .3:.0f} {w / 2} {-h} Z'
    g += f'<path d="{d}" fill="#d8ae74" stroke-width="3.6"/>'
    rows = h // 18
    for j in range(rows):
        b, half = -h + 20 + j * 17, (w / 2 - 5) - (w / 2 - low) * max(0, (j - rows * .4) / rows) * .9
        if b < -6:
            g += f'<path d="M{-half:.0f} {b}' + ''.join(f' q{half / 8:.1f} {7 if i % 2 else -7} {half / 4:.1f} 0' for i in range(8)) + f'" fill="none" stroke="#a87b45" stroke-width="{4}"/>'
    if inside is not None:
        ow, oh = across * 29 + 8, down * 29 + 8
        g += f'<rect x="{-ow / 2}" y="{-oh - 3}" width="{ow}" height="{oh}" rx="10" fill="#fff6df" stroke-width="2.6"/>'
    g += f'<rect x="{-w / 2 - 6}" y="{-h - 7}" width="{w + 12}" height="14" rx="7" fill="#c99a5c" stroke-width="3"/></g>'
    g += ''.join(apple(*apple_place(x, y, k, kind, i + 1), k, colour) for i in range(inside or 0))
    if label != '':
        half, mid = (40 if kind == 'round' else 35), -h * .47
        g += (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><rect x="{-half}" y="{mid - 23:.0f}" width="{2 * half}" height="44" rx="6" fill="{CREAM}" stroke="{DARK}" stroke-width="3"/>'
              f'<text y="{mid + 11:.0f}" font-size="34" font-weight="600" text-anchor="middle" fill="{INK}">{label}</text></g>')
    return g


def ten_basket(x, y, k=1.0, n=10, moved=0):
    """The small flat basket for ten apples, two rows of five, 162 x 74 times k; (x, y) is its middle. Free places stay visible. moved: how many of the last apples came from the other basket; they are yellow."""
    assert 0 <= moved <= n <= 10
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}"><rect x="-81" y="-37" width="162" height="74" rx="24" fill="#c99a5c" stroke-width="3.4"/><rect x="-74" y="-30" width="148" height="60" rx="18" fill="#f5e3bb" stroke-width="1.8"/>'
    g += ''.join(f'<path d="M{a} -36 l6 6 M{a + 8} 36 l-6 -6" stroke-width="2.4"/>' for a in range(-56, 57, 16)) + '</g>'
    for i in range(10):
        a, b = x + k * 28 * (i % 5 - 2), y + k * (-14 + 29 * (i // 5))
        g += apple(a, b, k, GOLD if i >= n - moved else RED) if i < n else f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{9.5 * k:.1f}" fill="#e6cb92" stroke="#c3a061" stroke-width="{1.6 * k:.1f}"/>'
    return g


# ---- the squared book
def squares(s, x, y, rows=4, columns=3, size=54, sign_column=True, tinted=True):
    """A page of Luka's book: squares, and the last columns have the colours of the trays. (x, y) is the upper left corner of the squares.
    Returns at(row, place): the middle of a square. Row 0 is the highest; place 0 has the ones, 1 the tens, 2 the hundreds, and the next one is the empty column for the sign."""
    assert 1 <= columns <= 3
    wide = columns + (1 if sign_column else 0)
    at = lambda row, place: (x + size * (wide - place - .5), y + size * (row + .5))       # noqa: E731
    s.rect(x - 27, y - 11, size * wide + 42, size * rows + 26, '#8a6238', r=7)
    s.rect(x - 24, y - 14, size * wide + 38, size * rows + 26, CREAM, DARK, 2.4, r=6)
    for i in range(rows):
        s.add(f'<circle cx="{x - 13}" cy="{y + size * (i + .5):.1f}" r="4" fill="{DARK}"/>')
    for place in range(columns):
        if tinted:
            s.rect(at(0, place)[0] - size / 2, y, size, size * rows, TINT[TRAYS[2 - place]])
    for i in range(rows + 1):
        s.line(x, y + size * i, x + size * wide, y + size * i, '#a9b4bd', 1.3)
    for i in range(wide + 1):
        s.line(x + size * i, y, x + size * i, y + size * rows, '#a9b4bd', 1.3)
    return at


def digits_of(n, columns=3):
    """The digits of n from the ones on, without the zeros in front."""
    assert 0 <= n < 10 ** columns
    return [int(c) for c in reversed(str(n))]


def work(a, sign, b, steps, columns=3):
    """What stands on the page after some steps from the right: the digits of the answer, the small digits of an addition or of the Vietnamese subtraction ({place: 1}), and the new digits of the English subtraction ({place: digit})."""
    top = (digits_of(a, columns) + [0] * 3)[:columns]
    low = (digits_of(b, columns) + [0] * 3)[:columns]
    answer, carried, new, small, now = [], {}, {}, 0, list(top)
    for i in range(steps):
        if sign == '+':
            small, d = divmod(top[i] + low[i] + small, 10)
        else:
            d = top[i] - low[i] - small
            small, d = (1, d + 10) if d < 0 else (0, d)
            if now[i] < low[i]:                                                    # open a band: the next place that is not empty, and ten become nine on the way
                j = next(j for j in range(i + 1, columns) if now[j])
                for m in range(i + 1, j):
                    now[m] = new[m] = 9
                now[j] = new[j] = now[j] - 1
                now[i] = new[i] = now[i] + 10
            assert now[i] - low[i] == d
        answer.append(d)
        if small:
            carried[i + 1] = 1
    return answer, carried, new


def columns(s, x, y, a, b, sign='+', way='en', steps=None, width=3, size=54, word='', small=True):
    """An addition or a subtraction in the squared book, four squares high and one square wider than width. (x, y) is the upper left corner of the squares.
    way 'en': the sign stands beside the lower number, and in a subtraction an opened digit is crossed out with the new one above it.
    way 'vi': the sign stands between the two numbers, nothing is crossed out, and the small 1 stands at the lower digit of the next column.
    steps: how many columns are finished, from the right (None for all). word: the word before the small 1, as in word='nhớ'. small=False leaves the small digits away.
    The signs are '+' and the real minus '−'. The program works out each digit. Returns at(row, place) of the squares: row 0 small digits, 1 and 2 the numbers, 3 the answer."""
    assert sign in '+−' and way in ('en', 'vi') and size >= 44
    assert not word or size >= 52, 'two words side by side need wider squares'
    total = a + b if sign == '+' else a - b
    assert 0 <= total < 10 ** width, 'the answer needs more columns'
    steps = width if steps is None else steps
    answer, carried, new = work(a, sign, b, steps, width)
    at = squares(s, x, y, 4, width, size)
    big, tiny, drop = round(size * .66), max(15, round(size * .4)), size * .24
    crossed = new if sign == '−' and way == 'en' and small else {}
    for row, n in ((1, a), (2, b)):
        for place, d in enumerate(digits_of(n, width)):
            px, py = at(row, place)
            s.text(px, py + drop + (size * .1 if row == 2 else 0), str(d), size=big, bold=True)
            if row == 1 and place in crossed:
                s.line(px - size * .28, py + size * .26, px + size * .28, py - size * .26, RUST, 4)
                s.text(px, at(0, place)[1] + size * .32, str(crossed[place]), RUST, size=round(size * .5), bold=True)
    if small and not crossed and (sign == '+' or way == 'vi'):
        for place in carried:
            if place >= width or (place >= steps and place >= max(len(digits_of(a)), len(digits_of(b))) and not word):
                continue
            px, py = at(0, place) if sign == '+' else at(2, place)
            colour = (INK, RED_EDGE, BLUE_EDGE)[place]
            words = f'{word} 1'.strip()
            if sign == '+':
                s.text(px, py + size * .32, words, colour, size=max(15, round(size * .3)) if word else tiny, bold=True)
            else:
                s.text(px if word else px - size * .3, py - size * (.27 if word else .2), words, colour, size=max(15, round(size * .28)) if word else max(15, round(size * .36)), bold=True)
    px, py = at(2, width)
    s.text(px, (py + drop + size * .1) if way == 'en' else py - size * .5 + drop, sign, size=big, bold=True)
    s.line(x + size * .12, y + 3 * size, x + size * (width + 1) - 3, y + 3 * size, INK, 4)
    shown = len(digits_of(total)) if steps >= width else steps
    for place, d in enumerate(answer[:shown]):
        px, py = at(3, place)
        s.text(px, py + drop, str(d), size=big, bold=True)
    return at


# ---- paper strips
STRIP = ('#fffaf0', '#a9cbe9', '#f5cf7a', '#c9dfae')     # white, blue, yellow, green; each one also has its own pattern


def strips(s, x, y, parts, unit, labels=None, h=50, folded=(), whole='', under=False, colours=(0, 1, 2, 3), size=24):
    """Paper strips end to end in one row; (x, y) is the upper left corner. parts: the numbers, and a strip is unit times its number long.
    labels: the words on the strips, or None for the numbers ('' for a blank strip, '?' for the one that one looks for). folded: the indexes of the parts that are folded away.
    whole: the words at a bracket over all of them (under=True: below). colours: the index of the paper of each part, so two rows can have two papers.
    Returns the edges from left to right: one more than the parts."""
    edges = [x]
    for n in parts:
        assert n > 0
        edges.append(edges[-1] + n * unit)
    labels = [str(n) for n in parts] if labels is None else labels
    for i, (a, b) in enumerate(zip(edges, edges[1:], strict=False)):
        paper = colours[i % len(colours)]
        if i in folded:
            s.rect(a, y + 2, b - a, h - 4, '#ffffff', INK, 2, opacity=.25)
            s.add(f'<path d="M{a:.1f} {y} H{b:.1f} V{y + h} H{a:.1f} Z" fill="none" stroke="{CREAM}" stroke-width="3.2" stroke-dasharray="9 7"/>')
            side = -1 if i else 1                                                 # the lip lies on the part that stays
            edge = a if i else b
            s.poly([(edge, y), (edge + side * 15, y + 7), (edge + side * 15, y + h + 5), (edge, y + h)], STRIP[paper], INK, 2)
        else:
            s.rect(a + 2.5, y + 4, b - a, h, '#5d4a33', opacity=.3)
            s.rect(a, y, b - a, h, STRIP[paper], INK, 2.2)
            marks = ''
            for c in range(int(a) + 12, int(b) - 6, 16):
                marks += {0: '', 1: f'M{c} {y + 9} h.1 M{c} {y + h - 9} h.1 ', 2: f'M{c - 4} {y + 12} l7 -7 M{c - 4} {y + h - 5} l7 -7 ', 3: f'M{c} {y + 4} v6 M{c} {y + h - 10} v6 '}[paper]
            if marks:
                s.path(marks, stroke=INK, width=5 if paper == 1 else 2, opacity=0, extra='stroke-linecap="round" stroke-opacity=".38"')
        if labels[i] != '':
            s.text((a + b) / 2, y + h / 2 + size * .35, labels[i], size=size, bold=True)
    if whole != '':
        side = 1 if under else -1
        base = y + h + 9 if under else y - 9
        mid = (edges[0] + edges[-1]) / 2
        s.path(f'M{edges[0]:.1f} {base} q0 {side * 12} 12 {side * 12} H{mid - 12:.1f} q12 0 12 {side * 10} q0 {-side * 10} 12 {-side * 10} H{edges[-1] - 12:.1f} q12 0 12 {-side * 12}', stroke=INK, width=3, opacity=0, extra='stroke-linecap="round"')
        s.text(mid, base + (28 + size * .75 if under else -29), whole, size=size + 2, bold=True)
    return edges


# ---- the village money
COINS = {1: (33, '#a8683a', '#5b3216'), 2: (28, '#dba286', '#7c452c'), 5: (25, '#d5dbdf', '#5d6a72'), 10: (19, '#f0c536', '#7d5c0c')}     # radius, colour, edge
NOTES = {20: ('#a9cf9b', '#2f6a35'), 50: ('#a3c4e8', '#234f86'), 100: ('#eda79c', '#8f2d22')}


def money(value, x, y, k=1.0, turn=0):
    """A coin of 1, 2, 5 or 10 shells or a note of 20, 50 or 100, with its middle at (x, y). The 1 is the largest coin and brown, the 2 has a hole, the 5 a wavy edge, and the gold 10 is the smallest.
    The coins are 66, 56, 50 and 38 k wide, and a note is 132 x 70 k."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke-linejoin="round">'
    word = lambda a, b, size, c: f'<text x="{a}" y="{b}" font-size="{size}" font-weight="600" text-anchor="middle" fill="{c}">{value}</text>'      # noqa: E731
    if value in COINS:
        r, c, edge = COINS[value]
        if value == 5:
            ring = [(r + 1.9 * cos(12 * t)) for t in (i * pi / 72 for i in range(144))]
            d = 'M' + ' L'.join(f'{q * cos(i * pi / 72):.1f} {q * sin(i * pi / 72):.1f}' for i, q in enumerate(ring)) + ' Z'
            g += f'<path d="{d}" fill="{c}" stroke="{edge}" stroke-width="2.6"/>'
        else:
            g += f'<circle r="{r}" fill="{c}" stroke="{edge}" stroke-width="2.6"/>'
        if value == 2:
            return g + f'<circle cy="14" r="7" fill="{CREAM}" stroke="{edge}" stroke-width="2.4"/>{word(0, 3, 28, INK)}</g>'
        g += f'<circle r="{r - 5}" fill="none" stroke="{edge}" stroke-width="1.4"/>' if value != 10 else ''
        return g + word(0, dict([(1, 12), (5, 11), (10, 8)])[value], {1: 34, 5: 30, 10: 22}[value], '#fff' if value == 1 else INK) + '</g>'
    c, edge = NOTES[value]
    g += f'<rect x="-66" y="-35" width="132" height="70" rx="5" fill="{c}" stroke="{edge}" stroke-width="3"/><rect x="-60" y="-29" width="120" height="58" rx="3" fill="#fff" fill-opacity=".45" stroke="{edge}" stroke-width="1.4"/>'
    if value == 20:
        picture = f'<path d="M4 17 q6 -5 12 0 t12 0 t12 0 t12 0" fill="none" stroke="{edge}" stroke-width="2.6"/><path d="M14 8 H46 L40 17 H20 Z M30 8 V-24 M33 -22 L44 2 H33 Z M27 -16 L17 2 H27 Z" fill="{edge}" stroke="{edge}" stroke-width="2"/>'
    elif value == 50:
        picture = f'<path d="M20 22 L24 -10 H36 L40 22 Z" fill="#fff" stroke="{edge}" stroke-width="2.4"/><path d="M23 0 H37 L38.5 11 H21.5 Z M21 -19 L30 -27 L39 -19 Z" fill="{edge}"/><rect x="24" y="-19" width="12" height="9" fill="{GOLD}" stroke="{edge}" stroke-width="2"/><path d="M18 -15 L8 -19 M18 -12 L8 -8 M42 -15 L52 -19 M42 -12 L52 -8" stroke="{edge}" stroke-width="2.4" stroke-linecap="round"/>'
    else:
        picture = f'<path d="M31 22 Q35 6 31 -4 H41 Q37 6 41 22 Z" fill="{edge}"/><g fill="{edge}"><circle cx="26" cy="-4" r="9"/><circle cx="46" cy="-4" r="9"/><circle cx="36" cy="-14" r="11"/></g>'
    return g + picture + word(-28, 12, 34 if value < 100 else 31, INK) + '</g>'


def money_width(value, k=1.0):
    return k * (2 * COINS[value][0] + (4 if value == 5 else 0) if value in COINS else 132)


def pay(s, x, y, values, k=1.0, gap=14):
    """Coins and notes in one row, in the order of the list, with their middles at the height y; the row starts at x. Returns the middle of each piece."""
    middles = []
    for value in values:
        wide = money_width(value, k)
        middles.append(x + wide / 2)
        s.add(money(value, middles[-1], y, k))
        x += wide + gap * k
    return middles


def shell(x, y, k=1.0, colour='#f3c9a8'):
    """The sign of the village money, 30 k wide, with its middle at (x, y)."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M-5 13 L-15 -2 Q-13 -13 -5 -11 Q0 -17 5 -11 Q13 -13 15 -2 L5 13 Z" fill="{colour}"/><path d="M-2 10 L-7 -7 M0 10 V-10 M2 10 L7 -7" fill="none" stroke-width="1.6"/></g>'


def price(x, y, n, k=1.0):
    """A paper label with a price in shells, 104 x 44 times k; (x, y) is the hole at its left end, where the thread is."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M-8 0 L10 -22 H96 V22 H10 Z" fill="{CREAM}" stroke="{DARK}" stroke-width="2.8" stroke-linejoin="round"/><circle cx="5" r="3.4" fill="{DARK}"/>'
            f'<text x="38" y="11" font-size="30" font-weight="600" text-anchor="middle" fill="{INK}">{n}</text></g>' + shell(x + 76 * k, y, .8 * k))


# ---- the clock of the tower
def town_clock(x, y, r, hour, minute=0, numbers=True, minutes=False):
    """The clock of the village: clock of landing with a mark for each minute. minutes=True writes 5, 10, 15 and so on outside of the ring, which needs r * 1.3."""
    g = clock(x, y, r, hour, minute, numbers)
    for n in range(60):
        if n % 5:
            a, b = sin(n * pi / 30), cos(n * pi / 30)
            g += f'<path d="M{x + r * .93 * a:.1f} {y - r * .93 * b:.1f} L{x + r * .885 * a:.1f} {y - r * .885 * b:.1f}" stroke="{INK}" stroke-width="{max(1.1, r * .014):.1f}"/>'
    if minutes:
        size = max(15, r * .17)
        g += ''.join(f'<text x="{x + r * 1.19 * sin(n * pi / 6):.1f}" y="{y - r * 1.17 * cos(n * pi / 6) + size * .36:.1f}" font-size="{size:.0f}" text-anchor="middle" fill="{INK}">{5 * n}</text>' for n in range(1, 13))
    return g


def tower(x, y, k=1.0, hour=9, minute=0):
    """The clock tower with the 211 steps, 110 x 300 times k; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><path d="M-44 0 L-40 -236 H40 L44 0 Z" fill="#e8d6b4"/><path d="M-52 -230 L0 -304 L52 -230 Z" fill="{RED}"/><path d="M0 -304 V-322" stroke-width="4"/>'
            f'<path d="M-15 0 V-34 Q0 -54 15 -34 V0 Z" fill="{WOOD}"/><path d="M-6 -72 h12 v22 h-12 Z M-6 -118 h12 v22 h-12 Z" fill="#6b5c4c" stroke-width="2"/><path d="M-43 -140 H43" stroke-width="5"/></g>{clock(x, y - 187 * k, 33 * k, hour, minute, numbers=False)}')


# ---- the guests. The feet stand at (x, y), as for kit.person
PEOPLE = dict(
    greta=dict(h=130, coat='#7d5a86'),                                     # small, on a stool that is too high; green headscarf, a basket on her knees, eyes down
    jonas=dict(h=138, coat='#d29a2e'),                                     # broad, a round basket on one arm and a tall one on the other
    luka=dict(h=156, coat='#5b6c7d'),                                      # thin and long, a pencil behind each ear, the squared book under his arm
    ida=dict(h=134, coat='#a84a7c'),                                       # young, short red curls, chalk on her sleeves and in her hand
    magnus=('magnus', dict(h=162)),                                        # fair giant in orange with a blue belt
    boris=('boris', dict(h=158)),                                          # dark giant in blue with rolled sleeves
    nell=('nell', dict(h=136)),                                            # the sailmaker with her scissors
    william=('bernard', dict(h=136, coat='#5c7f45', hair='#6b4a2e')),      # the builder: brown beard, a cap of paper and a hammer
    edmund=('edmund', dict(h=130)),                                        # the shopkeeper: a green eye shade and a coin on his apron
    rosamund=('clara', dict(h=134, coat='#3a68a8', hair='#f4f1e8')),       # white hair, a blue dress and a large watch without hands
)


def height(name):
    return (PEOPLE[name][1] if isinstance(PEOPLE[name], tuple) else PEOPLE[name])['h']


def hand_of(name, x, y, k=1.0, look=1, arm=-62):
    """Where the front hand of guest(name, x, y, k, look, arm) is. Not for Greta and Jonas, who have no hand free."""
    assert name not in ('greta', 'jonas')
    a, x0 = radians(arm), 9 if name in ('magnus', 'boris') else 7
    return x + k * look * ((7 if x0 == 9 else x0) + 42 * cos(a)), y + k * (-height(name) + 42 - 42 * sin(a))


def guest(name, x, y, k=1.0, look=1, arm=None, **more):
    """One of the ten people of S2. A guest looks the same in each chapter. look: 1 to the right, -1 to the left. arm: the angle of the front arm, 0 is forward.
    magnus takes belt=False when his blue belt holds a big bundle: then his trousers slip. jonas takes apples=(3, 2) for what looks over the edge of his baskets, or labels=(47, 8) for a number on each. rosamund and nell take holding=False for empty hands."""
    if name == 'greta':
        return greta(x, y, k, look)
    if name == 'jonas':
        return jonas(x, y, k, look, **more)
    h = height(name)
    top, sh = -h, -h + 36
    hy, hip = top + 17, -h * .14
    a = radians(arm if arm is not None else {'ida': 34, 'boris': -50}.get(name, -62))
    if arm is None and name == 'magnus' and more.get('belt', True) is False:
        a = radians(-80)
    ax, ay = 7 + 42 * cos(a), sh + 6 - 42 * sin(a)
    turn = a * 180 / pi
    extra = ''
    if name == 'luka':
        body = figure(PEOPLE['luka'], a, narrow=True)
        extra = (f'<path d="M-15.5 {hy + 1} C-20 {hy - 20} 6 {hy - 25} 15 {hy - 7} C7 {hy - 5} 3 {hy - 12} -3 {hy - 12} C-6 {hy - 5} -10 {hy - 3} -15.5 {hy + 1} Z" fill="#3a2a20"/>'
                 + ''.join(f'<g transform="translate({b} {hy + c}) rotate(-98)" stroke="{INK}" stroke-width="1.3"><rect x="-2.6" y="{-d}" width="5.2" height="{d + 8}" fill="{GOLD}"/><path d="M-2.6 8 L0 16 L2.6 8 Z" fill="{CREAM}"/><path d="M-.8 13.6 L0 16 L.8 13.6 Z" fill="{INK}"/>{f'<rect x="-2.6" y="{-d - 4}" width="5.2" height="5" fill="{RED}"/>' if d > 9 else ''}</g>' for b, c, d in ((-11, -3, 15), (18, -8, 4)))
                 + f'<circle cx="-10" cy="{hy + 2}" r="4" fill="{kit.SKIN}" stroke="{INK}" stroke-width="1"/>'
                 + f'<path d="M6 {hy + 5} q5 -1 8 1" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/><path d="M-9 {sh + 2} L0 {sh + 14} L9 {sh + 2}" fill="{CREAM}" stroke="{INK}" stroke-width="1.2"/>'
                 + (small_book(-15, sh + 46, flip=look < 0) if more.get('holding', True) else ''))
    elif name == 'ida':
        body = figure(PEOPLE['ida'], a, dress=True)
        curls = ''.join(f'<circle cx="{b}" cy="{hy + c}" r="{r}"/>' for b, c, r in ((-13, 5, 6.4), (-16, -4, 6.6), (-12, -12, 7), (-4, -17, 7), (5, -17, 6.6), (12, -12, 5.6)))
        sleeve = ''.join(f'<circle cx="{7 + q * cos(a) + w * sin(a):.1f}" cy="{sh + 6 - q * sin(a) + w * cos(a):.1f}" r="{r}"/>' for q, w, r in ((14, 1.5, 2.4), (22, -2, 2), (29, 1.8, 2.8), (35, -1, 2)))
        extra = (f'<g fill="#b5502a">{curls}</g><path d="M-9 {sh - 2} Q0 {sh + 9} 10 {sh - 2} L6 {sh + 10} L1 {sh + 4} L-5 {sh + 10} Z" fill="#fff" stroke="{INK}" stroke-width="1"/><g fill="#fff">{sleeve}<circle cx="4" cy="{sh + 40}" r="3"/><circle cx="9" cy="{sh + 47}" r="2"/></g>'
                 f'<rect x="{ax - 3:.1f}" y="{ay - 15:.1f}" width="6" height="14" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
    else:
        who, other = PEOPLE[name]
        body = kit.person((who, other), 0, 0, 1, 1, turn)
        if name == 'magnus':
            body = magnus_body(x, y, a, more.get('belt', True))
        elif name == 'boris':
            b, c = 9 + 20 * cos(a), sh + 6 - 20 * sin(a)
            extra = f'<path d="M{b:.1f} {c:.1f} L{ax:.1f} {ay:.1f}" stroke="{kit.SKIN}" stroke-width="10" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="6.8" fill="{kit.SKIN}"/><path d="M{b - 6.5 * sin(a):.1f} {c - 6.5 * cos(a):.1f} L{b + 6.5 * sin(a):.1f} {c + 6.5 * cos(a):.1f}" stroke="#8fb0e6" stroke-width="5" stroke-linecap="round"/>'
            extra += f'<circle cx="-12" cy="{hy + 1}" r="4.4" fill="{kit.SKIN}"/><path d="M1 {hy - 5} h5 M9 {hy - 5} h5" stroke="{INK}" stroke-width="2.4"/><path d="M3 {hy + 12} q4.5 4 9 0" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
        elif name == 'nell' and more.get('holding', True):
            extra = f'<g transform="translate({ax:.1f} {ay:.1f}) rotate({-turn - 20:.0f})" stroke="{INK}" stroke-width="1.4"><path d="M4 0 L32 -8 L30 -3 Z M4 0 L32 7 L28 8 Z" fill="#cfd8dc"/><circle cx="-4" cy="-5" r="5" fill="none" stroke="{RED}" stroke-width="3.4"/><circle cx="-4" cy="6" r="5" fill="none" stroke="{RED}" stroke-width="3.4"/></g>'
        elif name == 'william':
            extra = (f'<path d="M-15 {hy - 12} L0 {hy - 33} L15 {hy - 12} Z M0 {hy - 33} V{hy - 14} M-20 {hy - 4} L-17 {hy - 14} H17 L20 {hy - 4} Z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><path d="M-12 {hy - 9} H-2 M3 {hy - 9} H13 M4 {hy - 18} h4" stroke="#9aa0a6" stroke-width="2"/>'
                     f'<path d="M-15 {hip - 22:.1f} H15" stroke="{DARK}" stroke-width="6"/><g transform="translate(-7 {hip - 20:.1f}) rotate(8)" stroke="{INK}" stroke-width="1.3"><rect x="-2.5" y="-7" width="5" height="27" fill="#d9a860"/><path d="M-10 -14 H8 L10 -6 H-10 Z" fill="#7d8790"/></g>')
        elif name == 'edmund':
            extra = f'<path d="M-16 {hy - 8} Q0 {hy - 24} 15 {hy - 8} L25 {hy - 3} Q8 {hy - 9} -16 {hy - 5} Z" fill="#3f8f5b" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/><circle cx="6" cy="{sh + 30}" r="7" fill="{GOLD}" stroke="{DARK}" stroke-width="1.6"/><path d="M6 {sh + 26} v8" stroke="{DARK}" stroke-width="2"/>'
        elif name == 'rosamund':
            extra = f'<path d="M-8 {sh - 1} Q-5 {sh + 22} 3 {sh + 30} Q8 {sh + 20} 9 {sh}" fill="none" stroke="{GOLD}" stroke-width="2.4"/>' + watch(3, sh + 44, .8)
    return f'<g transform="translate({x} {y}) scale({k * look} {k})">{body}{extra}</g>'


def magnus_body(x, y, a, belt=True):
    """Magnus with a jacket that ends at the waist, so that one can see his trousers. belt=False: the belt is lent, the trousers slip, the white shirt shows, and his front hand holds them. (x, y) only names the clip of his head."""
    grey, edge, coat = '#6f7684', '#3b3f4a', '#b8501e'
    left, right = (-82, -82) if belt else (-62, -76)           # the upper edge of the trousers
    g = '<path d="M-22 -92 H22 L22 -62 H-22 Z" fill="#fff" stroke="#9aa0a6" stroke-width="1.6"/><path d="M-12 -84 V-64 M0 -84 V-64 M12 -84 V-64" stroke="#c9d6dd" stroke-width="2"/>'
    g += f'<path d="M-23 {left} L23 {right} L21 -6 H3 L0 -48 L-3 -6 H-21 Z" fill="{grey}" stroke="{edge}" stroke-width="2.4" stroke-linejoin="round"/><path d="M-20 -3 H-2 M4 -3 H24" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    g += f'<path d="M-25 -126 H25 L23 -86 H-23 Z" fill="{coat}" stroke="{coat}" stroke-width="5" stroke-linejoin="round"/>'
    if belt:
        g += f'<path d="M-24 -81 H24" stroke="{BLUE_EDGE}" stroke-width="12"/><path d="M-23 -81 H23" stroke="{BLUE}" stroke-width="9"/><rect x="-2" y="-89" width="17" height="16" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/><rect x="3" y="-85" width="7" height="8" fill="{BLUE}"/>'
    else:
        g += f'<path d="M-9 -60 q3 10 0 20 M11 -68 q-4 12 -2 24 M-17 -14 h12 M6 -14 h12 M-16 -20 h10" fill="none" stroke="{edge}" stroke-width="2" stroke-linecap="round"/>'
    g += redraw_hand(7 + 42 * cos(a), -120 - 42 * sin(a), a, -126, coat)
    head = f'm{int(x)}{int(y)}'
    return f'<clipPath id="{head}"><rect x="-60" y="-190" width="120" height="62"/></clipPath>{g}<g clip-path="url(#{head})">{kit.person(PEOPLE["magnus"], 0, 0, 1, 1, -88)}</g>'


def figure(look, a, narrow=False, dress=False):
    """The body of a guest who is not in kit: legs, coat, front arm at the angle a, head, eyes and mouth. Hair and things come on top."""
    h, c = look['h'], look['coat']
    sh, hy, hip = -h + 36, -h + 17, -h * (.2 if dress else .14)
    half, low = (8, 10) if narrow else (10, 20 if dress else 14)
    ax, ay = 7 + 42 * cos(a), sh + 6 - 42 * sin(a)
    g = ''.join(f'<path d="M{d} {hip - 4:.1f} V-3 h6" fill="none" stroke="#3b3a46" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for d in (-6, 6))
    g += f'<path d="M{-half} {sh} H{half} L{low} {hip:.1f} H{-low} Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<path d="M7 {sh + 6} L{ax:.1f} {ay:.1f}" stroke="{kit.PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M7 {sh + 6} L{ax:.1f} {ay:.1f}" stroke="{c}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{kit.SKIN}"/>'
    g += f'<circle cy="{hy}" r="15.5" fill="{kit.SKIN}"/><circle cx="4" cy="{hy - 1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{hy - 1}" r="1.7" fill="{INK}"/>'
    return g if narrow else g + f'<path d="M4 {hy + 6} q4 3.5 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'


def redraw_hand(ax, ay, a, sh, coat):
    """The arm of a giant once more, when it lies over his belt."""
    return f'<path d="M9 {sh + 6} L{ax:.1f} {ay:.1f}" stroke="{kit.PAPER}" stroke-width="15" stroke-linecap="round"/><path d="M9 {sh + 6} L{ax:.1f} {ay:.1f}" stroke="{coat}" stroke-width="12" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="6.4" fill="{kit.SKIN}"/>'


def small_book(x, y, k=1.0, flip=False):
    """Luka's book, closed or in his arm: three columns in the colours of the trays. 30 x 36 times k, its middle at (x, y). flip=True inside of a drawing that is turned over, so that blue stays on the left."""
    g = f'<g transform="translate({x} {y}) scale({-k if flip else k} {k})" stroke="{INK}" stroke-width="1.6"><rect x="-15" y="-18" width="30" height="36" rx="2" fill="{CREAM}"/>'
    g += ''.join(f'<rect x="{-12 + 8 * i}" y="-15" width="8" height="30" fill="{TRAY[name][0]}" stroke-width="1"/>' for i, name in enumerate(TRAYS))
    return g + '<path d="M-12 -7.5 H12 M-12 0 H12 M-12 7.5 H12" stroke-width="1"/></g>'


def watch(x, y, k=1.0):
    """Rosamund's watch: twelve marks and no hands. 40 k wide, its middle at (x, y)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><circle cy="-22" r="5" fill="none" stroke="{DARK}" stroke-width="3"/><circle r="18" fill="{CREAM}" stroke="{GOLD}" stroke-width="5"/><circle r="20.5" fill="none" stroke="{DARK}" stroke-width="1.6"/>'
    return g + ''.join(f'<path d="M{13.5 * sin(i * pi / 6):.1f} {-13.5 * cos(i * pi / 6):.1f} L{10.5 * sin(i * pi / 6):.1f} {-10.5 * cos(i * pi / 6):.1f}" stroke="{INK}" stroke-width="2"/>' for i in range(12)) + '</g>'


def greta(x, y, k=1.0, look=1):
    """Greta on the stool that is too high: her feet hang in the air. She looks down at the basket on her knees. (x, y) is the ground under the stool; she is 152 k high."""
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke-linejoin="round" stroke-linecap="round"><path d="M-16 -60 L-24 -2 M16 -60 L24 -2 M-20 -30 H20" fill="none" stroke="{DARK}" stroke-width="6"/>'
    g += '<path d="M14 -64 L31 -60 L33 -34 h8 M8 -62 L24 -56 L25 -30 h8" fill="none" stroke="#4a4a55" stroke-width="7"/>'
    g += f'<rect x="-25" y="-66" width="50" height="9" rx="4" fill="{WOOD}" stroke="{DARK}" stroke-width="2"/><path d="M-10 -116 H8 L14 -84 L34 -74 L32 -54 L-20 -66 Z" fill="#7d5a86" stroke="#7d5a86" stroke-width="6"/>'
    g += f'<circle cx="2" cy="-134" r="15.5" fill="{kit.SKIN}"/><path d="M-13 -126 C-22 -152 6 -158 17 -141 C6 -143 -3 -137 -5 -122 C-8 -117 -13 -117 -13 -126 Z" fill="#4f8a5b" stroke="#2f5b39" stroke-width="1.6"/><path d="M-13 -123 L-25 -113 L-14 -115 Z" fill="#4f8a5b" stroke="#2f5b39" stroke-width="1.6"/>'
    g += f'<g fill="#f2e7b4"><circle cx="-10" cy="-139" r="1.9"/><circle cx="-2" cy="-146" r="1.9"/><circle cx="7" cy="-145" r="1.9"/><circle cx="-10" cy="-129" r="1.9"/></g><path d="M5 -140 Q10 -143 13 -139" fill="none" stroke="#dcd8cc" stroke-width="4"/><path d="M4 -131 q3 3 6 0 M12 -131 q2.5 3 5 0" fill="none" stroke="{INK}" stroke-width="1.8"/><path d="M8 -123 q3 2 6 0" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    g += ''.join(f'<path d="M{24 + b} -98 L{24 + b * 1.35:.0f} -122" stroke="{WILLOW_EDGE}" stroke-width="5"/><path d="M{24 + b} -98 L{24 + b * 1.35:.0f} -122" stroke="{WILLOW}" stroke-width="2.6"/>' for b in (-20, -10, 0, 10, 20))
    g += f'<path d="M0 -100 H48 L42 -70 H7 Z" fill="#d8ae74" stroke="{DARK}" stroke-width="2.4"/><path d="M3 -92 q5.5 -5 11 0 t11 0 t11 0 t10 0 M5 -83 q5 5 10 0 t10 0 t10 0 t9 0" fill="none" stroke="#a87b45" stroke-width="3"/>'
    return g + f'<path d="M2 -110 L16 -96" stroke="{kit.PAPER}" stroke-width="11"/><path d="M2 -110 L16 -96" stroke="#7d5a86" stroke-width="8"/><circle cx="18" cy="-95" r="4.6" fill="{kit.SKIN}"/><circle cx="44" cy="-101" r="4.6" fill="{kit.SKIN}"/></g>'


def jonas(x, y, k=1.0, look=1, apples=(3, 2), labels=('', '')):
    """Jonas with the round basket on one arm and the tall one on the other: no hand is free. With his baskets he is 170 k wide. look=-1 turns his head, and the round basket stays at the left."""
    h, c = 138, '#d29a2e'
    sh, hy = -h + 36, -h + 17
    g = f'<g transform="translate({x} {y}) scale({k})" stroke-linejoin="round" stroke-linecap="round">' + ''.join(f'<path d="M{d} -24 V-3 h{6 * look}" fill="none" stroke="#3b3a46" stroke-width="8"/>' for d in (-8, 8))
    g += f'<path d="M-15 {sh} H15 L20 -20 H-20 Z" fill="{c}" stroke="{c}" stroke-width="7"/><path d="M-11 {sh + 22} H11 L19 -19 H-19 Z" fill="#4f7350" stroke="#4f7350" stroke-width="5"/><path d="M-10 {sh + 22} L-12 {sh - 2} M10 {sh + 22} L12 {sh - 2}" stroke="#4f7350" stroke-width="5"/>'
    g += ''.join(f'<path d="M{d * 15} {sh + 5} L{d * 47} {sh + 17} L{d * 53} {sh - 5}" fill="none" stroke="{kit.PAPER}" stroke-width="13"/><path d="M{d * 15} {sh + 5} L{d * 47} {sh + 17} L{d * 53} {sh - 5}" fill="none" stroke="{c}" stroke-width="10"/><circle cx="{d * 54}" cy="{sh - 8}" r="5.4" fill="{kit.SKIN}"/>' for d in (-1, 1))
    g += (f'<g transform="scale({look} 1)"><circle cy="{hy}" r="16.5" fill="{kit.SKIN}"/><path d="M-16 {hy + 3} Q-19 {hy + 20} 2 {hy + 21} Q16 {hy + 20} 16 {hy + 4} Q10 {hy + 9} 7 {hy + 5} Q-4 {hy + 9} -16 {hy + 3} Z" fill="#9a4a22"/><circle cx="17" cy="{hy + 2}" r="4.6" fill="#eaa48a"/><circle cx="4" cy="{hy - 2}" r="1.8" fill="{INK}"/><circle cx="12" cy="{hy - 2}" r="1.8" fill="{INK}"/>'
          f'<path d="M4 {hy + 11} q4 3 8 0" fill="none" stroke="#fff" stroke-width="2"/><path d="M-17 {hy - 7} C-19 {hy - 27} 15 {hy - 28} 16 {hy - 8} Z" fill="{RED}" stroke="{INK}" stroke-width="1.5"/><path d="M-17 {hy - 8} L25 {hy - 6}" stroke="{RED_EDGE}" stroke-width="5"/><path d="M0 {hy - 23} q2 -9 9 -9" fill="none" stroke="{DARK}" stroke-width="3"/></g></g>')
    return g + basket(x - 53 * k, y - 28 * k, .42 * k, 'round', heaped=apples[0], label=labels[0]) + basket(x + 53 * k, y - 16 * k, .46 * k, 'tall', heaped=apples[1], label=labels[1])


def hanno(x, y, k=1.0, look=1, step=False, grass=False):
    """Hanno, the grey donkey, 110 k high with his long ears; (x, y) is the ground under his middle. step: he walks. Without it all four hooves stand, and his ears lie back. grass: he has a tuft of grass in his mouth."""
    legs = 'M-34 -40 L-44 -3 M-24 -38 L-16 -3 M26 -40 L16 -3 M36 -42 L48 -5' if step else 'M-34 -40 V-3 M-22 -38 V-3 M26 -40 V-3 M38 -42 V-3'
    ears = 'M46 -96 Q32 -122 41 -134 Q52 -122 54 -98 Z M56 -98 Q50 -124 62 -133 Q70 -118 64 -95 Z' if step else 'M46 -94 Q20 -102 12 -116 Q30 -120 53 -101 Z M55 -98 Q36 -112 32 -128 Q50 -126 62 -98 Z'
    g = f'<g transform="translate({x:.1f} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"><path d="M-44 -66 Q-56 -56 -52 -38" fill="none" stroke="#8c9197" stroke-width="5"/><path d="M-52 -40 l-5 14 l9 -2 Z" fill="#4b4a4e"/>'
    g += f'<path d="{legs}" fill="none" stroke="{INK}" stroke-width="13"/><path d="{legs}" fill="none" stroke="#9aa0a6" stroke-width="9"/>'
    g += '<path d="M-46 -68 Q-20 -80 20 -72 L42 -94 Q52 -104 64 -97 L86 -76 Q92 -62 78 -59 L62 -66 L48 -48 Q42 -34 24 -34 H-34 Q-50 -42 -46 -68 Z" fill="#9aa0a6"/><path d="M70 -90 L86 -76 Q92 -62 78 -59 L66 -64 Q62 -78 70 -90 Z" fill="#ece7dc"/><path d="M-34 -36 Q-6 -46 24 -35 Z" fill="#d6d6d2" stroke="none"/>'
    g += f'<path d="{ears}" fill="#9aa0a6"/><path d="M18 -73 L42 -95" stroke="#4b4a4e" stroke-width="7"/><path d="M52 -101 l8 9" stroke="#4b4a4e" stroke-width="7"/><circle cx="64" cy="-85" r="2.6" fill="{INK}" stroke="none"/><circle cx="82" cy="-71" r="1.9" fill="{INK}" stroke="none"/><path d="M70 -65 Q76 -66 80 -63" fill="none"/>'
    g += f'<path d="M30 -82 Q44 -70 50 -50" fill="none" stroke="{GOLD}" stroke-width="7"/><circle cx="48" cy="-44" r="6" fill="{GOLD}"/>'
    if grass:
        g += '<path d="M78 -61 l10 14 M79 -61 l4 17 M80 -62 l16 9" fill="none" stroke="#5f8f3a" stroke-width="3.6"/>'
    return g + '</g>'


def kip(x, y, k=1.0, look=1, fly=False, beak=False):
    """Kip, the green parrot, 74 k high; he sits with his feet at (x, y), or he flies with (x, y) under him. beak: he calls."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">'
    if fly:
        g += '<path d="M-14 -34 L-62 -8 L-50 -22 L-60 -30 Z" fill="#2f66ad"/><path d="M2 -40 Q-6 -80 -40 -88 Q-38 -76 -32 -70 Q-36 -62 -24 -56 Q-26 -46 -10 -36 Z" fill="#3f8f45"/>'
    else:
        g += f'<path d="M-12 -18 L-24 22 L-14 18 L-10 26 L2 -6 Z" fill="#2f66ad"/><path d="M-4 -2 v6 M6 -2 v6" fill="none" stroke="{DARK}" stroke-width="4"/>'
    body = 'M-22 -22 Q-20 -46 12 -50 Q30 -44 24 -24 Q8 -8 -22 -22 Z' if fly else 'M-16 -16 Q-22 -44 -6 -56 H16 Q24 -30 14 -10 Q0 4 -16 -16 Z'
    hx, hy = (24, -48) if fly else (6, -58)
    g += f'<path d="{body}" fill="#5bb04f"/><path d="M{hx - 10} {hy - 12} Q{hx - 16} {hy - 26} {hx - 6} {hy - 24} Q{hx - 6} {hy - 32} {hx + 4} {hy - 24} L{hx + 6} {hy - 12} Z" fill="{GOLD}"/><circle cx="{hx}" cy="{hy}" r="15.5" fill="#5bb04f"/><circle cx="{hx + 4}" cy="{hy - 2}" r="6.4" fill="#fff"/><circle cx="{hx + 5.5}" cy="{hy - 2}" r="2.6" fill="{INK}" stroke="none"/>'
    g += f'<path d="M{hx + 11} {hy - 7} Q{hx + 30} {hy - 8} {hx + 25} {hy + 10} Q{hx + 20} {hy} {hx + 11} {hy + 2} Z" fill="{RED}"/>' + (f'<path d="M{hx + 9} {hy + 6} Q{hx + 18} {hy + 7} {hx + 17} {hy + 15} Q{hx + 9} {hy + 14} {hx + 9} {hy + 6} Z" fill="{RED}"/><path d="M{hx + 32} {hy - 12} l10 -6 M{hx + 34} {hy + 2} h11 M{hx + 31} {hy + 14} l9 7" fill="none" stroke-width="3"/>' if beak else '')
    return g + ('<path d="M4 -42 Q-4 -84 30 -96 Q32 -84 26 -78 Q32 -70 22 -64 Q24 -52 14 -40 Z" fill="#3f8f45"/>' if fly else '<path d="M-14 -44 Q-22 -22 -10 -4 Q6 -12 4 -40 Q-4 -50 -14 -44 Z" fill="#3f8f45"/><path d="M-10 -16 Q-2 -18 2 -24 M-13 -26 Q-4 -28 2 -34" fill="none"/>') + '</g>'


def euclid_asleep(x, y, k=1.0):
    """Euclid from above, curled up and round like a 0, 76 x 62 times k, with his middle at (x, y). In the red tray of table(..., k) he fits with the same k times 2."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke-linecap="round"><path d="M-36 2 C-36 -38 36 -40 37 0 C38 34 -16 40 -32 18" fill="none" stroke="{INK}" stroke-width="2"/><ellipse rx="37" ry="30" fill="{INK}"/><ellipse cx="-2" cy="3" rx="12" ry="7.5" fill="#5d5a52"/>'
            f'<path d="M35 6 Q30 27 4 26 Q-8 25 -13 19" fill="none" stroke="#5d5a52" stroke-width="3"/><path d="M-32 -12 L-33 -32 L-19 -24 Z M-12 -25 L-1 -33 L0 -15 Z" fill="{INK}"/><circle cx="-16" cy="-10" r="17" fill="{INK}" stroke="#5d5a52" stroke-width="2.4"/>'
            '<path d="M-26 -10 q3.5 4 7 0 M-13 -10 q3.5 4 7 0" fill="none" stroke="#fffdf7" stroke-width="2.2"/><path d="M-17.5 -4 h3 l-1.5 2 Z" fill="#e9a9a0"/></g>')
