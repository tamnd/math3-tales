# ruff: noqa: E501  (the drawings are long lines of SVG, as in the figs.py of each tale)
"""The shared things of chapter 10: the back door of Edmund's shop, its counter, the things that he sells, a purse, a bucket and a pointing hand.

The money is the money of figs/lane.py, with a smaller 5. A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet.
"""
import kit
import lane
from lane import CREAM, DARK, GOLD, INK, WOOD, price, shell

WALL, STONE, DOOR, TOP, TOP_EDGE = '#f6ead2', '#d8c6a0', '#3f8f5b', '#efd9ab', '#a97c45'
MARK = '#c2410c'
FIVE = .88                                                  # lane.py draws the 5 almost as wide as the 2. Here one can see the order: 1, 2, 5, 10, from large to small


# ---- the money
def _size(value, k):
    return k * FIVE if value == 5 else k


def money(value, x, y, k=1.0, turn=0):
    """A coin or a note as in lane.money. The coins are 66, 56, 48 and 38 k wide."""
    return lane.money(value, x, y, _size(value, k), turn)


def money_width(value, k=1.0):
    return lane.money_width(value, _size(value, k))


def pay(s, x, y, values, k=1.0, gap=14):
    """Coins and notes in one row, as lane.pay: the row starts at x. Returns the middle of each piece."""
    middles = []
    for value in values:
        wide = money_width(value, k)
        middles.append(x + wide / 2)
        s.add(money(value, middles[-1], y, k))
        x += wide + gap * k
    return middles


def wide_price(x, y, n, k=1.0):
    """A label as lane.price, 124 x 44 times k, that has room for three digits. (x, y) is the hole at its left end."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M-8 0 L10 -22 H116 V22 H10 Z" fill="{CREAM}" stroke="{DARK}" stroke-width="2.8" stroke-linejoin="round"/><circle cx="5" r="3.4" fill="{DARK}"/>'
            f'<text x="47" y="11" font-size="30" font-weight="600" text-anchor="middle" fill="{INK}">{n}</text></g>' + shell(x + 96 * k, y, .8 * k))


# ---- the place
def stones(x, y, w, h):
    """A few stones that show through the plaster of the wall."""
    return ''.join(f'<path d="M{x + w * a:.0f} {y + h * b:.0f} h{c} v13 h-{c} Z" fill="{STONE}" stroke="#bfa877" stroke-width="1.4"/>' for a, b, c in ((.02, .2, 34), (.07, .32, 26), (.9, .14, 36), (.86, .6, 30), (.03, .78, 30), (.55, .07, 30)))


def backdoor(s, floor=300, door=150, bell=True):
    """The wall of the shop with its open back door, and the sandy lane before it. floor: where the wall ends. door: the middle of the door."""
    s.rect(0, 0, s.w, floor, WALL)
    s.add(stones(0, 0, s.w, floor))
    s.rect(0, floor - 12, s.w, 12, STONE)
    s.rect(0, floor, s.w, s.h - floor, '#ecdcb4')
    for a, b in ((.1, .4), (.3, .8), (.56, .3), (.78, .75), (.94, .35)):
        s.add(f'<ellipse cx="{s.w * a:.0f}" cy="{floor + (s.h - floor) * b:.0f}" rx="9" ry="3.4" fill="#d3bd8b"/>')
    top = floor - 226
    s.rect(door - 62, top, 124, 226, '#6d5238', DARK, 6)
    s.rect(door - 54, top + 8, 108, 218, '#e9cf9c')                                                                                # the back wall of the room
    s.poly([(door - 54, floor), (door + 54, floor), (door + 36, floor - 40), (door - 36, floor - 40)], '#b98a56')                 # its floor, which goes away from us
    s.poly([(door - 54, top + 8), (door - 36, top + 8), (door - 36, floor - 40), (door - 54, floor)], '#cfae74')
    s.poly([(door + 54, top + 8), (door + 36, top + 8), (door + 36, floor - 40), (door + 54, floor)], '#cfae74')
    s.path(f'M{door - 18} {floor} L{door - 12} {floor - 40} M{door + 18} {floor} L{door + 12} {floor - 40}', stroke='#9a7040', width=1.6)
    s.rect(door - 36, top + 84, 72, 6, '#a97c45')                                                                                  # one shelf far back in the room
    for j, c in enumerate(('#cf4a3c', '#f3ecd9', '#2f66ad')):
        s.rect(door - 29 + 21 * j, top + 62 - 4 * (j % 2), 15, 22 + 4 * (j % 2), c, DARK, 1.4, 3)
    s.rect(door - 74, floor - 6, 148, 16, STONE, DARK, 2.2, 3)                                                                     # the doorstep
    s.poly([(door - 62, top), (door - 112, top + 14), (door - 112, floor + 16), (door - 62, floor)], DOOR, DARK, 3)                 # the open door
    s.path(f'M{door - 79} {top + 6} V{floor + 4} M{door - 95} {top + 10} V{floor + 10}', stroke='#2f6e45', width=2)
    s.dot(door - 72, floor - 100, GOLD, 4.5)
    if bell:
        s.add(shop_bell(door + 92, top + 20))


def shop_bell(x, y, ring=False):
    """The bell of the door on its iron arm."""
    g = f'<path d="M{x - 30} {y - 14} H{x} V{y - 6}" fill="none" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
    g += f'<g transform="rotate({18 if ring else 0} {x} {y - 8})"><path d="M{x - 13} {y + 20} Q{x - 10} {y + 14} {x - 9} {y + 4} Q{x - 7} {y - 7} {x} {y - 7} Q{x + 7} {y - 7} {x + 9} {y + 4} Q{x + 10} {y + 14} {x + 13} {y + 20} Z" fill="{GOLD}" stroke="{DARK}" stroke-width="2"/><circle cx="{x}" cy="{y + 23}" r="4" fill="{DARK}"/></g>'
    if ring:
        g += f'<path d="M{x + 24} {y - 4} q8 12 2 24 M{x + 34} {y - 9} q12 17 3 35 M{x - 22} {y + 2} q-7 9 -2 20" fill="none" stroke="{MARK}" stroke-width="3" stroke-linecap="round"/>'
    return g


def counter(s, x, y, w, deep=92, foot=None):
    """The counter: a light board on two barrels. (x, y) is the upper left corner of the board, and things lie on it between y and y + deep."""
    foot = foot or s.h - 14
    for bx in (x + w * .17, x + w * .83):
        s.path(f'M{bx - 42:.0f} {y + deep} Q{bx - 54:.0f} {(y + deep + foot) / 2:.0f} {bx - 40:.0f} {foot} H{bx + 40:.0f} Q{bx + 54:.0f} {(y + deep + foot) / 2:.0f} {bx + 42:.0f} {y + deep} Z', fill=WOOD, stroke=DARK, width=2.6)
        if foot - y - deep > 46:
            s.path(f'M{bx - 47:.0f} {y + deep + 30} H{bx + 47:.0f} M{bx - 46:.0f} {foot - 14} H{bx + 46:.0f}', stroke=DARK, width=4)
    s.poly([(x + 12, y), (x + w - 12, y), (x + w, y + deep), (x, y + deep)], TOP, TOP_EDGE, 3)
    s.rect(x, y + deep, w, 15, '#c99f62', TOP_EDGE, 2.4)


def board(s):
    """The top of the counter from above: it fills the whole sheet."""
    s.rect(0, 0, s.w, s.h, TOP)
    for i in range(1, 4):
        y = s.h * i / 4
        s.path(f'M0 {y:.0f} Q{s.w * .3:.0f} {y - 4:.0f} {s.w * .6:.0f} {y:.0f} T{s.w} {y:.0f}', stroke='#dfc38c', width=2.4)
    s.path(f'M6 6 H{s.w - 6} V{s.h - 6} H6 Z', stroke=TOP_EDGE, width=8)


# ---- a hand
def finger(x, y, turn=0, k=1.0, sleeve='#2f6f8f'):
    """A hand whose first finger points at (x, y), from below if turn is 0. Blue sleeve: Oliver, yellow: Alice, grey: Edmund."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M-6 6 Q0 -4 6 6 V34 Q10 28 16 32 Q22 28 26 34 Q33 32 33 40 V54 Q33 70 18 72 H4 Q-4 70 -12 56 L-20 44 Q-18 36 -10 42 L-6 46 Z" fill="{kit.SKIN}"/>'
            f'<path d="M4 72 H24 V90 H4 Z" fill="{sleeve}"/></g>')


OLIVER, ALICE, EDMUND = '#2f6f8f', '#d9a41c', '#4a5560'


# ---- the things
def _g(x, y, k, body, turn=0):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">{body}</g>'


def spinning_top(x, y, k=1.0):
    """A wooden top, 60 x 74 times k, standing on its point at (x, y)."""
    return _g(x, y, k, '<path d="M-3 -74 H3 V-50 H-3 Z" fill="#c79a62"/><path d="M-30 -40 Q-28 -52 0 -52 Q28 -52 30 -40 Q24 -18 0 0 Q-24 -18 -30 -40 Z" fill="#cf4a3c"/><path d="M-27 -30 Q0 -22 27 -30 Q20 -18 12 -9 Q0 -5 -12 -9 Q-20 -18 -27 -30 Z" fill="#e98a78"/>', 8)


def lamp(x, y, k=1.0):
    """A lantern with a handle, 64 x 104 times k, standing at (x, y)."""
    return _g(x, y, k, '<path d="M-22 -72 Q-24 -104 0 -104 Q24 -104 22 -72" fill="none" stroke-width="4"/><path d="M-26 -60 L-14 -82 H14 L26 -60 Z" fill="#2f66ad"/><path d="M-22 -60 H22 V-12 H-22 Z" fill="#fff3c4"/><path d="M-8 -60 V-12 M8 -60 V-12" stroke-width="1.6"/>'
              '<path d="M0 -20 Q-9 -30 0 -46 Q9 -30 0 -20 Z" fill="#f0a93a" stroke-width="1.4"/><path d="M-28 -12 H28 V0 H-28 Z" fill="#2f66ad"/>')


def kite(x, y, k=1.0, turn=0, tail=True):
    """A kite with its middle at (x, y), 84 x 116 times k, without the tail."""
    body = '<path d="M0 -50 L42 -8 L0 66 L-42 -8 Z" fill="#cf4a3c"/><path d="M0 -50 L42 -8 H0 Z M0 66 L-42 -8 H0 Z" fill="#e98a78"/><path d="M0 -50 V66 M-42 -8 H42" stroke-width="1.8"/>'
    if tail:
        body += '<path d="M0 66 q16 14 2 28 q-14 13 2 28" fill="none" stroke-width="2"/>' + ''.join(f'<path d="M{a} {b} l-11 -6 v12 Z M{a} {b} l11 -6 v12 Z" fill="#2f66ad" stroke-width="1.4"/>' for a, b in ((7, 82), (-3, 104)))
    return _g(x, y, k, body, turn)


def ball(x, y, k=1.0):
    """A ball, 68 x 68 times k, lying at (x, y)."""
    return _g(x, y, k, '<circle cy="-34" r="34" fill="#fff"/><path d="M-10 -66.5 Q-36 -34 -10 -1.5 Q14 -34 -10 -66.5 Z M15 -64.5 Q26 -34 15 -3.5 A34 34 0 0 0 15 -64.5 Z" fill="#2f66ad"/><circle cy="-34" r="34" fill="none"/>')


def book(x, y, k=1.0):
    """A thick green book with a sailing boat on it, 60 x 76 times k, standing at (x, y)."""
    return _g(x, y, k, '<path d="M-30 -76 H24 L30 -70 V0 H-24 L-30 -6 Z" fill="#f3ecd9"/><path d="M-30 -76 H24 V-6 H-30 Z" fill="#3f8f5b"/><path d="M-22 -76 V-6" stroke-width="1.6"/><path d="M-12 -28 H14 L8 -18 H-6 Z M1 -28 V-58 L14 -32 H1" fill="#fff" stroke-width="1.8"/>')


def cap(x, y, k=1.0):
    """A yellow cap with a peak, 84 x 44 times k, lying at (x, y)."""
    return _g(x, y, k, '<path d="M-32 -6 Q-34 -42 2 -42 Q34 -42 32 -6 Z" fill="#f0c536"/><path d="M28 -12 Q46 -12 52 0 Q34 -2 14 -3 Z" fill="#cf9a1e"/><path d="M-32 -6 Q0 2 32 -6" fill="none"/><circle cx="1" cy="-43" r="4" fill="#cf9a1e"/>')


def bucket(x, y, k=1.0, coins=True):
    """A tin bucket, 104 x 100 times k, standing at (x, y). coins: brown ones look over its edge."""
    g = _g(x, y, k, '<path d="M-50 -84 Q-46 -132 0 -132 Q46 -132 50 -84" fill="none" stroke-width="4"/><ellipse cy="-84" rx="52" ry="14" fill="#8f999f"/>')
    if coins:
        g += ''.join(money(1, x + a * k, y + b * k, .62 * k) for a, b in ((-26, -92), (24, -92), (-2, -98), (-12, -84), (16, -82)))
    return g + _g(x, y, k, '<path d="M-52 -84 Q0 -58 52 -84 L40 -3 Q0 8 -40 -3 Z" fill="#c3ccd1"/><path d="M-48 -56 Q0 -32 48 -56" fill="none" stroke-width="1.8"/><path d="M-36 -60 L-29 -10" stroke="#fff" stroke-width="5" stroke-opacity=".6"/>')


def purse(x, y, k=1.0, turn=0):
    """An open leather purse with a clasp, 110 x 84 times k. (x, y) is the middle of its mouth."""
    return _g(x, y, k, '<path d="M-46 0 Q-66 60 -34 70 H34 Q66 60 46 0 Q0 20 -46 0 Z" fill="#8a4a2e"/><path d="M-46 0 Q0 -26 46 0 Q0 20 -46 0 Z" fill="#4d2517"/><path d="M-46 0 Q0 20 46 0" fill="none" stroke="#f0c536" stroke-width="5"/><path d="M-46 0 Q0 -26 46 0" fill="none" stroke="#f0c536" stroke-width="5"/><circle cx="-5" cy="-15" r="5" fill="#f0c536"/><circle cx="5" cy="11" r="5" fill="#f0c536"/>', turn)


def boat(x, y, k=1.0):
    """A blue rowing boat with one oar, 190 x 90 times k, lying at (x, y)."""
    return _g(x, y, k, '<path d="M30 -58 L92 -88" stroke="#8a6238" stroke-width="6"/><path d="M88 -82 L112 -98 L117 -88 L94 -77 Z" fill="#c79a62"/><path d="M-95 -50 Q0 -34 95 -50 Q84 0 52 0 H-56 Q-84 0 -95 -50 Z" fill="#2f66ad"/><path d="M-95 -50 Q0 -34 95 -50 Q0 -66 -95 -50 Z" fill="#c79a62"/>'
              '<path d="M-88 -30 Q0 -14 87 -30" fill="none" stroke="#fff" stroke-width="5"/><path d="M-30 -56 V-43 M24 -57 V-43" stroke-width="4"/>')


# ---- things from the kitchen, for the shop at home
def cup(x, y, k=1.0, turn=0):
    """A blue cup, 104 x 102 times k, with its middle at (x, y)."""
    return _g(x, y, k, '<path d="M34 -30 q34 -2 28 26 q-5 20 -32 18" fill="none" stroke-width="7"/><path d="M-40 -46 H40 L32 46 H-32 Z" fill="#7fb0d8"/><ellipse cy="-46" rx="40" ry="11" fill="#3d5f80"/>', turn)


def spoon(x, y, k=1.0, turn=0):
    """A wooden spoon, 36 x 130 times k, with its middle at (x, y)."""
    return _g(x, y, k, '<path d="M-5 -18 H5 L7 62 Q0 68 -7 62 Z" fill="#c79a62"/><ellipse cy="-42" rx="18" ry="25" fill="#c79a62"/><ellipse cy="-43" rx="11" ry="17" fill="#b08148" stroke-width="1.4"/>', turn)


def sock(x, y, k=1.0, turn=0):
    """A striped sock, 80 x 108 times k, with its middle at (x, y)."""
    return _g(x, y, k, '<path d="M-24 -54 H10 V4 Q12 14 30 18 Q46 24 42 40 Q38 54 20 54 H-6 Q-26 52 -26 30 Z" fill="#fff"/><path d="M-24 -54 H10 V-40 H-24 Z M-25 -26 H10 V-12 H-25 Z M-25 2 H10 Q12 12 22 16 H-26 Z" fill="#cf4a3c" stroke-width="1.6"/><path d="M24 54 Q20 34 38 23 Q46 30 42 40 Q38 54 24 54 Z" fill="#cf4a3c" stroke-width="1.6"/>', turn)


def tagged(s, thing, x, y, n, k=1.0, tag=.9, dx=0, dy=14):
    """A thing that stands at (x, y), and under it the label with its price."""
    s.add(thing(x, y, k), price(x - 48 * tag + dx, y + dy + 22 * tag, n, tag))


# ---- money in an order
def spread(s, values, y, left, right, k=1.0):
    """Coins and notes in one row with equal gaps between left and right. Returns the middle of each piece."""
    wide = [money_width(v, k) for v in values]
    gap = (right - left - sum(wide)) / (len(values) - 1) if len(values) > 1 else 0
    assert gap > 3, f'the pieces {values} do not fit: gap {gap:.1f}'
    x, middles = left, []
    for v, w in zip(values, wide, strict=True):
        middles.append(x + w / 2)
        s.add(money(v, middles[-1], y, k))
        x += w + gap
    return middles


def empty(x, y, r):
    """The place of a coin that is not there."""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{CREAM}" fill-opacity=".6" stroke="{DARK}" stroke-width="2.2" stroke-dasharray="6 6"/>'


def fewest(n, pieces=(100, 50, 20, 10, 5, 2, 1)):
    """The pieces that one gets by taking each time the one with the biggest number that still fits."""
    got = []
    for p in pieces:
        while n >= p:
            got.append(p)
            n -= p
    return got


def least_count(n, pieces=(100, 50, 20, 10, 5, 2, 1)):
    """The smallest possible number of pieces for n, found by trying all."""
    best = [0] + [10 ** 6] * n
    for i in range(1, n + 1):
        best[i] = 1 + min(best[i - p] for p in pieces if p <= i)
    return best[n]


assert all(len(fewest(n)) == least_count(n) for n in range(1, 1001))           # with this money the biggest first is also the fewest pieces
