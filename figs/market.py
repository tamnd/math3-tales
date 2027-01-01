"""The things of the Egg Market in S3: trays, racks, eggs, baskets, the two kinds of bar, and the guests.

A number has one picture in the whole volume (see the plan of S3), so each tale takes the picture from here.
A function whose first parameter is s draws on that Sheet. The others return SVG for s.add(...).

Where (x, y) is: for a thing seen from above (tray, rack, Hundred Tray, turning table, open egg box, squares) it is the middle.
For a thing, a person or an animal that stands, it is the middle of the base, as for kit.person.
The scale k fits all things to each other: an egg with k lies in a nest of a tray with the same k. With k = 1 two nests are NEST = 44 apart.

The order of the factors is not the same in the two languages. So nothing here writes a product: the writer gives each text from TEXT.

    egg            one egg: plain, brown with specks, or china with a blue stripe
    nest           a straw nest with 0 to 8 eggs
    tray           a tray of any size with the red dot, also after a quarter turn. SMALL and MARKET are the two fixed trays
    frame          a coloured line round a row, a column or a block of a tray
    rack           ten nests with a handle at each end, from above; rack_side is the same rack on a shelf or on a cart
    hundred        the Hundred Tray with its numbers and the two sliding bars
    turning_table  the round table with its four clicks
    egg_box        the open box with 6 nests; closed_box is the same box from the front, for stacks
    basket, hooks  one basket with a ribbon, and up to six of them on their hooks
    label          a paper label with a word or a number
    squares        squared paper or green felt, also as an L or another form
    chalk_line     the number line on the floor; landing.jump draws the steps
    strip, brace   the bar of a story (Chapter 11), and the line that shows how long it is
    board          the board by the door with its scale (Chapter 10); its method bar draws one bar
    hall, yard     the two places; cloth is a table from above, and table is a table from the side
    cart, donkey   the cart, also with a roof for racks, and Quin's donkey, also when it sits
    guest, hand    Pim, Nora, Rufus, Mina and Quin, and the place of the hand
    market_goose, gosling, hen

From S1 come landing.crate, landing.stack, landing.jump, landing.clock and landing.tally.
"""
from math import cos, pi, radians, sin

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, cloud

NEST = 44
LIGHT, HOLLOW, DOT = '#ecd2a4', '#a97a48', '#d92d20'             # the wood of a tray, a nest with nothing in it, the red dot
SHELL, CHINA, STRAW = '#fdf0da', '#2f6fb3', '#dcb95a'
LID, CARD, ROOF_RED, FELT = '#3f78b5', '#b9bcbb', '#c9503f', '#8fbd86'
RIBBONS = dict(red='#cf4a3c', blue='#3f78b5', yellow='#edc03e', green='#4f8a5b', purple='#8161ab', pink='#ee9dba')   # from left to right
SMALL, MARKET = (3, 5), (4, 6)                                    # rows, columns: tray(s, x, y, *SMALL)


# ---- eggs
def egg(x, y, k=1.0, kind='plain', turn=0):
    """One egg, 27 x 35 times k, with its middle at (x, y). kind: plain, brown (it has specks) or china (it has a blue stripe). turn is in degrees."""
    edge, fill = dict(plain=('#9a7343', SHELL), brown=('#6f4323', '#c98a57'), china=(CHINA, '#ffffff'))[kind]
    more = dict(plain='<path d="M-7 -5 Q-5 -11 0 -13" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>',
                brown='<path d="M-5 -7 h.1 M5 -4 h.1 M-7 4 h.1 M1 3 h.1 M6 8 h.1 M-2 11 h.1" stroke="#6f4323" stroke-width="3" stroke-linecap="round"/>',
                china=f'<path d="M-13.2 -1 Q0 5 13.2 -1 L13.4 7 Q0 13 -13.4 7 Z" fill="{CHINA}"/>')[kind]
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k:.3f})"><path d="M0 -17.5 C8 -17.5 13.5 -4 13.5 4 C13.5 12 8 17.5 0 17.5 C-8 17.5 -13.5 12 -13.5 4 C-13.5 -4 -8 -17.5 0 -17.5 Z" '
            f'fill="{fill}" stroke="{edge}" stroke-width="2.2"/>{more}</g>')


def _kinds(eggs, nests):
    """What lies where. eggs: True for all nests, a number (filled in the order in which one reads), a set of nests, or a dict nest: kind."""
    nests = list(nests)
    if eggs is True:
        eggs = nests
    elif isinstance(eggs, int):
        assert 0 <= eggs <= len(nests), f'{eggs} eggs do not fit into {len(nests)} nests'
        eggs = nests[:eggs]
    eggs = dict(eggs) if isinstance(eggs, dict) else dict.fromkeys(eggs or (), 'plain')
    assert set(eggs) <= set(nests), f'there is no nest {sorted(set(eggs) - set(nests))}'
    return eggs


def _hollow(x, y, r, width=1.6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{HOLLOW}" stroke="{DARK}" stroke-width="{width:.1f}"/>'


def _lying(n, kind, size=.56):
    """Up to 8 eggs in a round opening, in one or two rows, none on top of another."""
    assert 0 <= n <= 8, 'a nest and a basket have room for 8 eggs that one can count'
    rows = [(n, 0)] if n <= 4 else [(n // 2, -12), (n - n // 2, 12)]
    return ''.join(egg((i - (m - 1) / 2) * 20, y, size, kind) for m, y in rows for i in range(m))


def nest(x, y, eggs=0, k=1.0, kind='plain'):
    """A nest of straw with 0 to 8 eggs, 116 x 72 times k. (x, y) is the middle of its base."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round"><ellipse cx="0" cy="-36" rx="57" ry="35" fill="{STRAW}" stroke="#8d6f26" stroke-width="2.4"/>'
    for i in range(22):
        a = 2 * pi * i / 22
        g += f'<path d="M{47 * cos(a):.1f} {-36 + 28 * sin(a):.1f} L{60 * cos(a + .22):.1f} {-36 + 37 * sin(a + .22):.1f}" stroke="{"#8d6f26" if i % 2 else "#f2dc94"}" stroke-width="2.6"/>'
    return g + f'<ellipse cx="0" cy="-37" rx="45" ry="26.5" fill="#604717" stroke="#4b3710" stroke-width="2"/><g transform="translate(0 -37)">{_lying(eggs, kind)}</g></g>'


# ---- trays
def tray_size(rows, columns, k=1.0, turn=0):
    """Width and height of the board of a tray. After one quarter turn they change places."""
    w, h = (columns * NEST + 32) * k, (rows * NEST + 32) * k
    return (h, w) if turn % 2 == 1 else (w, h)


def tray(s, x, y, rows, columns, k=1.0, eggs=True, turn=0, dot=True):
    """A tray with its middle at (x, y). rows and columns are those of the tray before it turns, when the red dot is at the top left.
    eggs: True for all nests, a number (filled as one reads, row by row), a set of nests, or a dict nest: kind.
    A nest is (row, column), and both start at 1. So {(1, 5): "china"} is one china egg at the end of the first row.
    turn: quarter turns to the right. With 1 the dot is at the top right, and each egg has come along. .5 is half way.
    dot False is for a piece of a tray that was cut. It returns at(row, column): the place of this nest on the sheet, also after a turn."""
    assert rows >= 1 and columns >= 1
    w, h = tray_size(rows, columns)
    inside = lambda row, column: ((column - (columns + 1) / 2) * NEST, (row - (rows + 1) / 2) * NEST)
    nests = [(row, column) for row in range(1, rows + 1) for column in range(1, columns + 1)]
    kinds = _kinds(eggs, nests)
    g = (f'<g transform="translate({x} {y}) rotate({90 * turn}) scale({k})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="12" fill="{LIGHT}" stroke="{DARK}" stroke-width="3"/>'
         f'<rect x="{-w / 2 + 4.5}" y="{-h / 2 + 4.5}" width="{w - 9}" height="{h - 9}" rx="8" fill="none" stroke="#fbeccb" stroke-width="2"/>')
    for place in nests:
        a, b = inside(*place)
        g += _hollow(a, b, 19.5) + (egg(a, b, .92, kinds[place]) if place in kinds else '')
    if dot:
        g += f'<circle cx="{-w / 2 + 13}" cy="{-h / 2 + 13}" r="8" fill="{DOT}" stroke="#fff" stroke-width="1.6"/>'
    s.add(g + '</g>')

    def at(row, column):
        assert 1 <= row <= rows and 1 <= column <= columns, f'there is no nest ({row}, {column})'
        (a, b), t = inside(row, column), turn * pi / 2
        return x + k * (a * cos(t) - b * sin(t)), y + k * (a * sin(t) + b * cos(t))
    return at


def frame(s, at, first, last, k=1.0, colour=RUST, pad=21, r=20):
    """A thick line round the nests from first to last: a row, a column or a block. at is what tray, squares or egg_box returned.
    For squares give pad = size / 2 and r = 3."""
    (x1, y1), (x2, y2) = at(*first), at(*last)
    a, b, p = min(x1, x2) - pad * k, min(y1, y2) - pad * k, 2 * pad * k
    s.rect(round(a, 1), round(b, 1), round(abs(x2 - x1) + p, 1), round(abs(y2 - y1) + p, 1), 'none', CREAM, 7 * max(k, .8), r=round(r * k))
    s.rect(round(a, 1), round(b, 1), round(abs(x2 - x1) + p, 1), round(abs(y2 - y1) + p, 1), 'none', colour, 4 * max(k, .8), r=round(r * k))


def rack(s, x, y, k=1.0, eggs=True, upright=False):
    """The rack of ten from above, 540 x 58 times k, with its middle at (x, y). upright: it stands on its end, and nest 1 is at the top.
    eggs: a number from 0 to 10, a set of nests, or a dict nest: kind. It returns at(n) for the nests 1 to 10."""
    kinds = _kinds(eggs, range(1, 11))
    g = f'<g transform="translate({x} {y}) rotate({90 if upright else 0}) scale({k})"><g fill="none" stroke-linecap="round">'
    for side in (-1, 1):
        g += f'<path d="M{side * 224} -15 H{side * 248} Q{side * 264} -15 {side * 264} 0 Q{side * 264} 15 {side * 248} 15 H{side * 224}" stroke="{DARK}" stroke-width="11"/>'
        g += f'<path d="M{side * 224} -15 H{side * 248} Q{side * 264} -15 {side * 264} 0 Q{side * 264} 15 {side * 248} 15 H{side * 224}" stroke="{WOOD}" stroke-width="6"/>'
    g += f'</g><rect x="-230" y="-27" width="460" height="54" rx="9" fill="{LIGHT}" stroke="{DARK}" stroke-width="3"/>'
    for n in range(1, 11):
        a = (n - 5.5) * NEST
        g += _hollow(a, 0, 19.5) + (egg(a, 0, .92, kinds[n], -90 if upright else 0) if n in kinds else '')
    s.add(g + '</g>')

    def at(n):
        assert 1 <= n <= 10, 'a rack has ten nests'
        a = (n - 5.5) * NEST * k
        return (x, y + a) if upright else (x + a, y)
    return at


def rack_side(x, y, k=1.0, eggs=10, kind='plain'):
    """The same rack from the side: it stands on a shelf, on a cart or on another rack. 300 x 42 times k, and the next one stands 46 k higher.
    The ten eggs look out of the board, and one can count them."""
    assert 0 <= eggs <= 10, 'a rack has ten nests'
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-linejoin="round"><path d="M-133 -22 H-150 V-8 H-133 M133 -22 H150 V-8 H133" fill="none" stroke-width="5"/>'
    g += ''.join(f'<path d="M{(n - 5.5) * 26 - 10:.1f} -23 q10 9 20 0" fill="none" stroke-width="2"/>' if n > eggs else egg((n - 5.5) * 26, -24, .8, kind) for n in range(1, 11))
    return g + f'<rect x="-134" y="-20" width="268" height="20" rx="4" fill="{LIGHT}" stroke-width="2.6"/></g>'


def hundred(s, x, y, k=1.0, rows=10, columns=10, eggs=None, numbers=True, mark=None):
    """The Hundred Tray with its middle at (x, y). It is 472 x 472 times k, and with a bar in use 30 k more at the right or below.
    rows, columns: what the two bars leave open. 10 means that this bar is pushed away.
    eggs: a set of numbers from 1 to 100, or a dict number: kind. numbers: True, False, or a set of numbers that one sees. mark: {number: colour}.
    It returns at(n), the middle of the nest n.
    Take care: in 3 rows of 7 the last nest has the number 27, and 27 is not the product. For two factors take numbers=False, or a tray."""
    assert 1 <= rows <= 10 and 1 <= columns <= 10
    assert not numbers or k >= .75, 'the numbers would be too small to read'
    kinds = _kinds(eggs or (), range(1, 101))
    cell, half, high = NEST * k, 5 * NEST * k, max(15, 15.5 * k)
    r = (cell - high * .74 - 9 * k) / 2 if numbers else cell * .4

    def at(n):
        assert 1 <= n <= 100
        row, column = divmod(n - 1, 10)
        return x - half + cell * (column + .5), y - half + cell * row + (r + 2.9 * k if numbers else cell / 2)
    s.rect(x - half - 14 * k, y - half - 14 * k, 2 * half + 28 * k, 2 * half + 28 * k, LIGHT, DARK, 3 * k, r=round(10 * k))
    for n in range(1, 101):
        a, b = at(n)
        row, column = divmod(n - 1, 10)
        s.rect(round(x - half + cell * column + 1.4 * k, 1), round(y - half + cell * row + 1.4 * k, 1), round(cell - 2.8 * k, 1), round(cell - 2.8 * k, 1), (mark or {}).get(n, '#f8e7c4'), r=round(6 * k))
        s.add(_hollow(a, b, r, 1.3 * k))
        if n in kinds:
            s.add(egg(a, b, r / 18.6, kinds[n]))
        if numbers is True or n in (numbers or ()):
            s.text(round(a, 1), round(y - half + cell * (row + 1) - 4.4 * k, 1), str(n), size=round(high, 1), bold=True)
    right, low = x - half + cell * columns, y - half + cell * rows
    for shut, box in ((columns < 10, (right, y - half, x + half - right, 2 * half)), (rows < 10, (x - half, low, right - x + half, y + half - low))):
        if shut:
            s.rect(*(round(v, 1) for v in box), LIGHT, opacity=.86)
    if columns < 10:
        s.add(_slider(right + 5 * k, y - half - 14 * k, 2 * half + 44 * k, k, True))
    if rows < 10:
        s.add(_slider(x - half - 14 * k, low + 6.5 * k, 2 * half + 44 * k, k, False))
    return at


def _slider(x, y, length, k, down):
    """One wooden bar with a knob at its end."""
    w = 13 * k
    a, b = (w, length) if down else (length, w)
    c, d = (x, y + length) if down else (x + length, y)
    x1, y1 = (x - w / 2, y) if down else (x, y - w / 2)
    return (f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{a:.1f}" height="{b:.1f}" rx="{4 * k:.1f}" fill="{DARK}" stroke="{INK}" stroke-width="{1.6 * k:.1f}"/>'
            f'<circle cx="{c:.1f}" cy="{d:.1f}" r="{11 * k:.1f}" fill="{GOLD}" stroke="{INK}" stroke-width="{1.8 * k:.1f}"/>')


def turning_table(s, x, y, r, arrow=False):
    """The round table from above. At four places at its edge it clicks, and a brass pin at the top holds it. Lay a tray with the same middle on it.
    The market tray needs r = 205 k. arrow: one quarter turn to the right, drawn outside of the edge; it needs 30 more on each side."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7f5a36" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r - 14}" fill="#b9895a" stroke="{DARK}" stroke-width="2"/>'
          f'<circle cx="{x}" cy="{y}" r="{r * .62:.1f}" fill="none" stroke="{DARK}" stroke-width="1.6" opacity=".45"/>')
    for q in range(4):
        s.add(f'<path d="M0 {-r + 2} L-9 {-r + 15} H9 Z" fill="{CREAM}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" transform="translate({x} {y}) rotate({90 * q})"/>')
    s.add(f'<path d="M{x - 8} {y - r - 15} H{x + 8} V{y - r - 5} L{x} {y - r + 5} L{x - 8} {y - r - 5} Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
    if arrow:
        R, a, b = r + 18, radians(14), radians(76)
        ax, ay, bx, by = x + R * sin(a), y - R * cos(a), x + R * sin(b), y - R * cos(b)
        s.path(f'M{ax:.1f} {ay:.1f} A{R} {R} 0 0 1 {bx:.1f} {by:.1f}', stroke=RUST, width=6, opacity=0, extra='stroke-linecap="round"')
        s.add(f'<path d="M0 17 L-12 -4 H12 Z" fill="{RUST}" transform="translate({bx:.1f} {by:.1f}) rotate(-14)"/>')


# ---- the egg box
def egg_box(s, x, y, k=1.0, eggs=6):
    """The open egg box: grey card with 2 rows of 3 nests, and the blue lid behind it. The middle of the nests is at (x, y).
    It is 156 wide, and goes from y - 112 to y + 52, all times k. eggs: as in tray. It returns at(row, column)."""
    nests = [(row, column) for row in (1, 2) for column in (1, 2, 3)]
    kinds = _kinds(eggs, nests)
    g = (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-76 -50 L-68 -104 Q-67 -112 -58 -112 H58 Q67 -112 68 -104 L76 -50 Z" fill="{LID}"/>'
         f'<path d="M-62 -58 L-56 -101 H56 L62 -58 Z" fill="#2f5f93" stroke-width="1.4"/><rect x="-78" y="-52" width="156" height="104" rx="10" fill="{CARD}"/>')
    for row, column in nests:
        a, b = (column - 2) * 48, (row - 1.5) * 47
        g += f'<circle cx="{a}" cy="{b}" r="20" fill="#7d8281" stroke="#5f6463" stroke-width="1.8"/>' + (egg(a, b, .96, kinds[row, column]) if (row, column) in kinds else '')
    s.add(g + '</g>')
    return lambda row, column: (x + k * (column - 2) * 48, y + k * (row - 1.5) * 47)


BOX = 58


def closed_box(x, y, k=1.0):
    """A shut egg box from the front, 150 x BOX times k. (x, y) is the middle of its base, so the next one in a stack stands at y - BOX * k."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-73 -26 L-66 -2 H66 L73 -26 Z" fill="{CARD}"/>'
            f'<path d="M-36 -20 q3 9 0 16 M0 -20 v16 M36 -20 q-3 9 0 16" fill="none" stroke="#7d8281"/><path d="M-75 -25 L-66 -50 Q-64 -56 -57 -56 H57 Q64 -56 66 -50 L75 -25 Z" fill="{LID}"/>'
            f'<rect x="-11" y="-32" width="22" height="13" rx="3" fill="{CREAM}" stroke-width="2"/></g>')


# ---- the baskets
def basket(x, y, ribbon='red', eggs=0, k=1.0, kind='plain'):
    """A wicker basket with its handle, 104 x 122 times k; (x, y) is the middle of its base. One looks into it and counts 0 to 8 eggs.
    ribbon: a name of RIBBONS. Each ribbon has a pattern too, so that one can tell two baskets apart without the colours."""
    c, white = RIBBONS[ribbon], f'fill="none" stroke="{CREAM}" stroke-width="2.8" stroke-linecap="round"'
    pattern = dict(red='', blue=f'<path d="M-34 -14 h.1 M-20 -12 h.1 M-6 -11 h.1 M8 -11 h.1 M22 -12 h.1 M35 -14 h.1" {white.replace("2.8", "5.5")}/>',
                   yellow=f'<path d="M-36 -19 v11 M-24 -18 v11 M-12 -17 v11 M0 -16 v11 M12 -17 v11 M24 -18 v11 M36 -19 v11" {white.replace(CREAM, DARK)}/>',
                   green=f'<path d="M-40 -14 Q0 -8 40 -14" {white}/>', purple=f'<path d="M-39 -10 l9 -7 l9 9 l9 -8 l9 9 l9 -9 l9 8 l9 -9 l9 7" {white} stroke-linejoin="round"/>',
                   pink=f'<path d="M-36 -18 l8 8 m0 -8 l-8 8 M-12 -16 l8 8 m0 -8 l-8 8 M12 -16 l8 8 m0 -8 l-8 8 M30 -18 l8 8 m0 -8 l-8 8" {white.replace(CREAM, "#8a2f52")}/>')[ribbon]
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="#70451d" stroke-linejoin="round" stroke-linecap="round"><path d="M-44 -50 C-40 -136 40 -136 44 -50" fill="none" stroke-width="9"/><path d="M-44 -50 C-40 -136 40 -136 44 -50" fill="none" stroke="#cf9a58" stroke-width="4.5"/>'
    g += '<path d="M-50 -46 L-40 -4 Q0 6 40 -4 L50 -46 Z" fill="#cf9a58" stroke-width="2.4"/>'
    g += ''.join(f'<path d="M{a} {-20 + abs(a) * -.06:.1f} v-7" stroke-width="2"/>' for a in range(-38, 39, 9))
    g += f'<path d="M-45.5 -25 Q0 -16 45.5 -25 L42 -11 Q0 0 -42 -11 Z" fill="{c}" stroke="{INK}" stroke-width="1.8"/>{pattern}'
    g += f'<ellipse cy="-50" rx="52" ry="27" fill="#e0b273" stroke-width="2.4"/><ellipse cy="-50" rx="45" ry="23.5" fill="#5e3a19" stroke-width="1.8"/><g transform="translate(0 -50)">{_lying(eggs, kind, .54)}</g>'
    return g + f'<g transform="translate(35 -93)" fill="{c}" stroke="{INK}" stroke-width="1.8"><path d="M0 0 L-16 -10 V9 Z M0 0 L16 -10 V9 Z"/><circle r="4.5"/></g></g>'


def hooks(s, x, y, eggs=(0,) * 6, k=1.0, gap=112, kind='plain'):
    """Up to six baskets on the rail at y. eggs has one number for each basket, from the left, and the ribbons always come in the order of RIBBONS.
    (x, y) is the middle of the rail; the baskets hang down to y + 136 k. Returns at(i) for the baskets 1 to 6: the middle of the place below the basket, for a label."""
    n = len(eggs)
    assert 1 <= n <= 6, 'the market has six baskets on hooks'
    at = lambda i: (x + (i - (n + 1) / 2) * gap * k, y + 158 * k)
    half = ((n - 1) / 2 * gap + 56) * k
    s.rect(x - half, y - 7 * k, 2 * half, 14 * k, WOOD, DARK, 2.2 * k, r=3)
    for i, (number, ribbon) in enumerate(zip(eggs, RIBBONS, strict=False), 1):
        a = at(i)[0]
        s.add(basket(round(a, 1), round(y + 134 * k, 1), ribbon, number, k, kind))
        s.path(f'M{a:.1f} {y} v{9 * k:.1f} q0 {12 * k:.1f} {-9 * k:.1f} {9 * k:.1f}', stroke=INK, width=round(4 * k, 1), opacity=0, extra='stroke-linecap="round"')
    return at


def label(s, x, y, words, size=22, width=None, string=False):
    """A label of paper with words or a number of the writer; (x, y) is its middle. string: a loop at the left end, for a basket or a tray."""
    w, h = width or max(size * 1.7, len(str(words)) * size * .6 + size), size * 1.6
    if string:
        s.path(f'M{x - w / 2 + 8} {y} q{-size} {-size * 1.5} {-size * .3} {-size * 1.8} q{size * .9} {size * .2} {size * .3} {size * 1.8}', stroke='#8d7434', width=2.4, opacity=0)
    s.rect(round(x - w / 2, 1), round(y - h / 2, 1), round(w, 1), round(h, 1), CREAM, DARK, 2.2, r=5)
    if words != '':
        s.text(round(x, 1), round(y + size * .36, 1), words, size=size, bold=True)


# ---- squares on paper and on felt
def squares(s, x, y, rows, columns, size=40, colour=FELT, cells=None, dots=False, words=None, line=None):
    """Equal squares with no gap between them: green FELT, or squared paper with colour=CREAM. The middle of the whole rectangle is at (x, y).
    cells: a set of (row, column) for an L or for another form; without it all are there. dots: a dot in each square. words: {(row, column): text}.
    It returns at(row, column)."""
    every = {(row, column) for row in range(1, rows + 1) for column in range(1, columns + 1)}
    cells = every if cells is None else set(cells)
    assert cells <= every
    at = lambda row, column: (x + (column - (columns + 1) / 2) * size, y + (row - (rows + 1) / 2) * size)
    for place in sorted(cells):
        a, b = at(*place)
        s.rect(round(a - size / 2, 1), round(b - size / 2, 1), size, size, colour, line or ('#3f6b43' if colour == FELT else '#5d7f99'), 2)
        if dots:
            s.dot(round(a, 1), round(b, 1), RUST, size * .14)
        if words and place in words:
            s.text(round(a, 1), round(b + size * .15, 1), words[place], size=max(15, round(size * .42)), bold=True)
    return at


# ---- the number line and the two bars
def chalk_line(s, x0, y, unit, last, each=1, labels=None, size=20, floor=True):
    """The chalk line on the floor from 0 to last. unit is the distance of 1, and there is a mark at 0, each, 2 * each and so on.
    labels: a set of numbers that one sees; without it each mark has its number. floor: a grey strip of stone, 90 high, under the line.
    It returns at(n), the x of the number n. Steps over the line: landing.jump(s, at(0), at(6), y - 12, 40, "#fff")."""
    assert last % each == 0
    at = lambda n: x0 + unit * n
    if floor:
        s.rect(0, y - 40, s.w, 90, '#6f7f86')
    s.path(f'M{x0 - 8} {y} H{at(last) + 14}', stroke='#fffdf7', width=5, opacity=0, extra='stroke-linecap="round"')
    for n in range(0, last + 1, each):
        s.path(f'M{at(n):.1f} {y - 10} v20', stroke='#fffdf7', width=4.5, opacity=0, extra='stroke-linecap="round"')
        if labels is None or n in labels:
            s.text(round(at(n), 1), y + 14 + size, str(n), colour='#fffdf7', size=size, bold=True)
    return at


def strip(s, x, y, parts, unit, h=46, words=None, colours=None, join='line', gap=12):
    """The strip of paper that is the bar of a story. Its left end is at x and its upper edge at y.
    parts: the numbers that lie behind each other, for example [8, 8, 8, 8] or [6, 3]. unit: the length of 1. So two strips with one unit can be compared.
    join: "line", "fold" (a crease, drawn as dashes) or "cut" (the pieces lie apart by gap). words: one text for each part, or None.
    It returns at(i) for the parts 1, 2, ...: (left end, middle, right end)."""
    assert parts and all(p > 0 for p in parts) and join in ('line', 'fold', 'cut')
    assert words is None or len(words) == len(parts)
    ends, left = [], x
    for p in parts:
        ends.append((left, left + p * unit))
        left += p * unit + (gap if join == 'cut' else 0)
    shades = colours or ['#f7dc8f'] * len(parts)
    for i, ((a, b), colour) in enumerate(zip(ends, shades, strict=True)):
        s.rect(round(a, 1), y, round(b - a, 1), h, colour, None if join == 'fold' else INK, 2.4)
        if join == 'fold' and i:
            s.line(round(a, 1), y + 3, round(a, 1), y + h - 3, INK, 2.6, '5 6')
        if words and words[i] != '':
            s.text(round((a + b) / 2, 1), y + h / 2 + 8, words[i], size=22, bold=True)
    if join == 'fold':
        s.rect(x, y, round(ends[-1][1] - x, 1), h, 'none', INK, 2.4)
    return lambda i: (ends[i - 1][0], sum(ends[i - 1]) / 2, ends[i - 1][1])


def brace(s, x1, x2, y, words='', below=False, size=22):
    """A curly line from x1 to x2 that says how long this is, with words in its middle. It is above the height y, or below it."""
    d, mid = (1 if below else -1), (x1 + x2) / 2
    s.path(f'M{x1} {y} q0 {9 * d} 9 {9 * d} H{mid - 9} q9 0 9 {9 * d} q0 {-9 * d} 9 {-9 * d} H{x2 - 9} q9 0 9 {-9 * d}', stroke=INK, width=2.6, opacity=0, extra='stroke-linecap="round"')
    if words != '':
        s.text(mid, y + (22 + size if below else -25), words, size=size, bold=True)


class Board:
    """The board by the door. Make it with board(...). at(i, value) is the place over the name i at the height of value."""

    def __init__(self, s, x, y, gap, step, top, width, between):
        self.s, self.x, self.y, self.gap, self.step, self.top, self.width, self.between = s, x, y, gap, step, top, width, between

    def at(self, i, value=0):
        """i counts the bars from 1."""
        return self.x + self.between + (i - 1) * (self.width + self.between) + self.width / 2, self.y - value * self.gap / self.step

    def bar(self, i, value, colour='#e59a4a', each=None, air=0):
        """One bar with the number value. each: it is made of paper squares, and each one stands for this number; without it the bar is one painted piece.
        air: the squares do not touch each other, which is the trouble of tale 10.1."""
        assert 0 <= value and self.at(i, value)[1] >= self.y - self.top - .01, 'the bar is higher than the scale'
        a, sizes = self.at(i)[0] - self.width / 2, [value]
        if each:
            sizes = [each] * (value // each) + ([value % each] if value % each else [])
        y = self.y
        for size in sizes if value else ():
            h = size * self.gap / self.step
            self.s.rect(round(a, 1), round(y - h, 1), self.width, round(h, 1), colour, INK, 2.2)
            y -= h + air


def board(s, x, y, bars, marks, gap=30, step=1, numbers=None, width=54, between=26, title='', names=(), lines=True, size=18):
    """The board by the door: cream paint in a wooden frame, a scale on the left, and room for some bars. It returns a Board with at and bar.
    (x, y) is the point 0: the lower end of the scale. marks: how many steps the scale has, gap: the height of a step, step: what it stands for.
    numbers: None for all, a set of the numbers that one sees (tale 10.3), or a dict mark: text for a scale that is wrong (tale 10.4).
    names: one word under each bar. title, names: the writer gives the words. The frame goes 62 to the left, 46 below (20 without names) and 24 above the top, or 56 with a title.
    With width = gap the pieces of a bar are squares."""
    assert not names or len(names) == bars
    wide, top, low, head = between + bars * (width + between), marks * gap, 46 if names else 20, 56 if title else 24
    s.rect(x - 62, y - top - head, wide + 76, top + head + low, '#fdf6e6', WOOD, 11, r=6)
    s.rect(x - 68, y - top - head - 6, wide + 88, top + head + low + 12, 'none', DARK, 2, r=9)
    for m in range(marks + 1):
        h = y - m * gap
        if lines and m:
            s.line(x, h, x + wide, h, '#d9cdb4', 1.8)
        s.line(x - 8, h, x, h, INK, 2.8)
        words = numbers.get(m, '') if isinstance(numbers, dict) else m * step if numbers is None or m * step in numbers else ''
        if words != '':
            s.text(x - 14, h + size * .36, words, at='end', size=size, bold=True)
    s.line(x, y + 1, x, y - top - 8, INK, 3.2)
    s.line(x, y, x + wide, y, INK, 3.2)
    b = Board(s, x, y, gap, step, top, width, between)
    for i, name in enumerate(names, 1):
        s.text(round(b.at(i)[0], 1), y + 27, name, size=size, bold=True)
    if title:
        s.text(x + wide / 2 - 10, y - top - 24, title, size=size + 2, bold=True)
    return b


# ---- the places
def hall(s, ground=300, posts=None, behind=True):
    """The long open hall: the red roof above, wooden posts, and a floor of boards on which people stand at y = ground.
    posts: the x of the posts. behind: between the posts one sees the yard and the hen house."""
    s.rect(0, 0, s.w, s.h, '#e4f1f2')
    low = ground - 46
    s.path(f'M0 {low - 30} Q{s.w * .3:.0f} {low - 62} {s.w * .6:.0f} {low - 34} T{s.w} {low - 40} V{ground} H0 Z', fill='#c6dbb2')
    s.path(f'M0 {low} Q{s.w * .4:.0f} {low - 20} {s.w} {low - 2} V{ground} H0 Z', fill='#b3cf99')
    if behind:
        s.add(hen_house(s.w * .5, low + 10, .8))
    s.rect(0, ground, s.w, s.h - ground, '#dcc098')
    s.line(0, ground, s.w, ground, DARK, 2.4)
    for i, y in enumerate(range(ground + 30, s.h, 36)):
        s.line(0, y, s.w, y, '#b9986a', 1.6)
        for x in range(60 + 90 * (i % 2), s.w, 180):
            s.line(x, y - 36 if i else ground + 1, x, y, '#b9986a', 1.6)
    for x in posts or (26, s.w - 26):
        s.rect(x - 9, 50, 18, ground - 50, WOOD, DARK, 2)
        s.path(f'M{x - 9} 92 L{x - 38} 62 M{x + 9} 92 L{x + 38} 62', stroke=DARK, width=8, opacity=0)
    _tiles(s, 0, 0, s.w, 46)
    s.rect(-4, 46, s.w + 8, 14, WOOD, DARK, 2)


def _tiles(s, x, y, w, h):
    s.rect(x, y, w, h, ROOF_RED)
    for row in range(int(h // 15)):
        for i in range(int(w // 30) + 1):
            a = x + 30 * i - 15 * (row % 2)
            s.path(f'M{max(a, x)} {y + 15 * row + 4} Q{a + 15} {y + 15 * row + 20} {min(a + 30, x + w)} {y + 15 * row + 4}', stroke='#93331f', width=1.8, opacity=0)


def hen_house(x, y, k=1.0):
    """The hen house on its legs, with a small door and a ladder for the hens, 200 x 150 times k. (x, y) is the middle of its base."""
    return (f'<g transform="translate({x:.1f} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-64 0 V-30 M64 0 V-30" stroke-width="8"/><rect x="-76" y="-96" width="152" height="70" fill="#d8ab72"/>'
            '<path d="M-76 -73 H76 M-76 -50 H76" stroke-width="1.3" opacity=".6"/><path d="M-94 -92 L-52 -146 H52 L94 -92 Z" fill="#c9503f"/><path d="M-40 -26 V-58 Q-40 -74 -24 -74 Q-8 -74 -8 -58 V-26 Z" fill="#4b3724"/>'
            f'<path d="M-36 -27 L-66 0 M-12 -27 L-42 0 M-40 -23 H-16 M-50 -14 H-26 M-60 -5 H-36" stroke-width="3.4"/><rect x="18" y="-76" width="38" height="28" fill="#fbdc86"/><path d="M37 -76 V-48 M18 -62 H56" stroke-width="2"/></g>')


def yard(s, ground=230, hall_at_left=True):
    """The yard behind the hall: sky, grass, sand for the carts, the end of the hall at the left and the hen house far away. Things stand below y = ground - 20."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(s.w * .47, 46), cloud(s.w * .88, 62, .7))
    s.path(f'M0 {ground - 60} Q{s.w * .3:.0f} {ground - 92} {s.w * .6:.0f} {ground - 62} T{s.w} {ground - 70} V{ground} H0 Z', fill='#bcd6a0')
    s.add(hen_house(s.w * .74, ground - 30, .7))
    s.path(f'M0 {ground - 30} Q{s.w * .5:.0f} {ground - 46} {s.w} {ground - 28} V{s.h} H0 Z', fill='#e6d2a5')
    for x, y in ((.3, 24), (.62, 60), (.16, 96), (.84, 110), (.5, 140)):
        if ground + y < s.h:
            s.path(f'M{s.w * x:.0f} {ground + y} h16 m10 5 h8', stroke='#c3a970', width=2.6, opacity=0, extra='stroke-linecap="round"')
    if hall_at_left:
        for x in (16, 150):
            s.rect(x, ground - 130, 13, 118, WOOD, DARK, 2)
        s.rect(0, ground - 78, 150, 8, WOOD, DARK, 1.6)
        s.path(f'M0 {ground - 186} H140 L186 {ground - 128} H0 Z', fill=ROOF_RED, stroke=DARK, width=2.4)
        for i in range(3):
            s.path(f'M0 {ground - 172 + 15 * i} H{150 + 11 * i}', stroke='#93331f', width=1.8, opacity=0)


def cloth(s, colour='#cfe2e3'):
    """A whole sheet as a table from above, with a cloth whose colour keeps trays, racks, paper and eggs clear."""
    s.rect(0, 0, s.w, s.h, colour)
    s.rect(9, 9, s.w - 18, s.h - 18, 'none', '#fff', 3, r=10)


def table(s, x, y, w, h=72, colour=WOOD):
    """A table from the side: its top is at y - h and its feet are at y. People who stand behind it come first."""
    for a in (x - w / 2 + 16, x + w / 2 - 28):
        s.rect(a, y - h + 8, 12, h - 8, DARK)
    s.rect(x - w / 2 + 10, y - h + 10, w - 20, 14, colour, DARK, 2)
    s.rect(x - w / 2, y - h, w, 13, colour, DARK, 2.4, r=3)


# ---- carts and animals
BED, ROOF = 54, 190


def cart(x, y, k=1.0, look=1, roof=False):
    """Quin's cart from the side, 190 x BED times k, and with a roof ROOF high. (x, y) is the place under its wheel, look = 1 has the shafts at the right.
    What it carries stands at y - BED * k and has 180 k of room; racks lie on the roof at y - ROOF * k. Draw the load after the cart.
    From the side one sees one of the two wheels. A donkey stands at x + 168 k."""
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
    if roof:
        g += f'<path d="M-86 -54 V-178 M86 -54 V-178" stroke-width="8"/><rect x="-140" y="{-ROOF}" width="280" height="13" rx="3" fill="{ROOF_RED}"/>'
    g += f'<path d="M84 -40 Q150 -34 200 -56" fill="none" stroke-width="7"/><rect x="-95" y="{-BED}" width="190" height="18" rx="3" fill="{WOOD}"/><path d="M-60 {-BED} v18 M-20 {-BED} v18 M20 {-BED} v18 M60 {-BED} v18" stroke-width="1.5"/>'
    g += f'<path d="M-78 -36 V-12" stroke-width="6"/><circle cy="-29" r="27" fill="{LIGHT}" stroke-width="6"/>' + ''.join(f'<path d="M0 -29 L{25 * cos(i * pi / 4):.1f} {-29 + 25 * sin(i * pi / 4):.1f}" stroke-width="3.6"/>' for i in range(8))
    return g + f'<circle cy="-29" r="6" fill="{GOLD}"/></g>'


def donkey(x, y, k=1.0, look=1, sit=False):
    """Quin's donkey: long ears, a pale nose, a red halter. It stands at (x, y) and is about 130 k high. sit: it has sat down and does not get up."""
    head = ('<path d="M44 -84 L62 -112 Q72 -124 86 -114 L106 -88 Q110 -74 98 -72 Q86 -72 80 -80 L70 -62 Z" fill="#9a9793"/><path d="M95 -99 L107 -87 Q111 -74 99 -72 Q89 -72 84 -79 Z" fill="#efe8dc"/>'
            '<path d="M66 -112 Q52 -136 58 -152 Q72 -144 75 -117 Z" fill="#9a9793"/><path d="M76 -116 Q74 -142 84 -154 Q94 -142 86 -113 Z" fill="#9a9793"/><path d="M80 -121 Q80 -138 84 -145" fill="none" stroke="#e7b9a6" stroke-width="4"/>'
            '<path d="M61 -112 Q46 -98 42 -82" fill="none" stroke="#4c4744" stroke-width="8"/><path d="M84 -115 L79 -80 M92 -106 L82 -84" fill="none" stroke="#c2410c" stroke-width="4"/>'
            f'<circle cx="82" cy="-102" r="2.9" fill="{INK}" stroke="none"/><path d="M101 -82 h.1" stroke-width="4"/>')
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">'
    if sit:
        return (g + '<path d="M-52 -14 Q-76 -10 -80 -2" fill="none" stroke="#4c4744" stroke-width="5"/><path d="M34 -44 L38 -3 M50 -46 L54 -3" fill="none" stroke="#7d7a76" stroke-width="11"/><path d="M33 -3 h10 M49 -3 h10" stroke-width="7"/>'
                '<path d="M52 -88 Q20 -84 -22 -50 Q-60 -34 -54 -8 Q-48 2 -20 0 Q16 -8 44 -34 Q66 -48 70 -66 Z" fill="#9a9793"/><path d="M-32 -24 Q-8 -40 2 -20 Q2 -8 -10 -6 H16" fill="none" stroke-width="3"/><path d="M-10 -5 H20" stroke="#7d7a76" stroke-width="10"/><path d="M20 -5 h6" stroke-width="8"/>' + head + '</g>')
    return (g + '<path d="M-50 -72 Q-66 -62 -64 -36" fill="none" stroke="#9a9793" stroke-width="5"/><path d="M-64 -38 l-2 10" stroke="#4c4744" stroke-width="9"/><path d="M-40 -40 V-4 M-26 -38 V-4 M34 -38 V-4 M48 -42 V-4" fill="none" stroke="#7d7a76" stroke-width="10"/>'
            '<path d="M-43 -3 h6 M-29 -3 h6 M31 -3 h6 M45 -3 h6" stroke-width="7"/><path d="M-48 -78 Q-4 -84 46 -84 L72 -66 Q62 -36 44 -34 Q0 -26 -38 -34 Q-60 -50 -48 -78 Z" fill="#9a9793"/><path d="M-20 -33 Q4 -28 34 -33" fill="none" stroke="#efe8dc" stroke-width="5"/>' + head + '</g>')


def market_goose(x, y, k=1.0, look=1, hiss=False, sit=False):
    """The goose of the market with the blue ribbon round her neck, about 104 k high. She stands at (x, y). hiss: her neck goes forward and her beak is open. sit: no legs, because she sits on something."""
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">'
    g += '<g transform="translate(0 14)">' if sit else '<path d="M-6 -16 V0 h9 M8 -16 V0 h9" fill="none" stroke="#e58a2e" stroke-width="4.4"/>'
    if hiss:
        g += ('<path d="M-36 -46 Q-16 -48 2 -50 Q20 -54 36 -68 Q44 -80 56 -76 Q68 -70 60 -60 Q42 -48 32 -38 Q24 -16 -2 -14 Q-26 -16 -36 -46 Z" fill="#fff"/><path d="M62 -72 L82 -72 L66 -66 L78 -56 L59 -60 Z" fill="#e58a2e"/>'
              f'<circle cx="55" cy="-69" r="2.6" fill="{INK}" stroke="none"/><path d="M27 -60 L40 -46" stroke="{LID}" stroke-width="8"/><path d="M28 -57 l-15 -7 l2 14 Z" fill="{LID}" stroke-width="1.6"/>')
    else:
        g += ('<path d="M-36 -46 Q-16 -48 0 -50 Q14 -56 14 -88 Q14 -104 28 -102 Q40 -98 34 -84 Q30 -74 30 -48 Q28 -16 -2 -14 Q-26 -16 -36 -46 Z" fill="#fff"/><path d="M36 -96 L52 -90 L36 -85 Z" fill="#e58a2e"/>'
              f'<circle cx="28" cy="-93" r="2.6" fill="{INK}" stroke="none"/><path d="M14 -70 L31 -68" stroke="{LID}" stroke-width="8"/><path d="M14 -69 l-15 -8 v15 Z" fill="{LID}" stroke-width="1.6"/>')
    return g + '<path d="M-20 -38 Q0 -24 16 -40" fill="none"/>' + ('</g>' if sit else '') + '</g>'


def gosling(x, y, k=1.0, look=1):
    """One of the four goslings of the market goose, yellow with a grey back, 52 k high. It stands at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M-5 -8 V0 h6 M6 -8 V0 h6" fill="none" stroke="#e58a2e" stroke-width="3.4"/>'
            '<path d="M-27 -24 Q-14 -30 2 -30 Q0 -50 15 -52 Q29 -50 25 -36 Q26 -8 2 -7 Q-20 -8 -27 -24 Z" fill="#f3d867"/><path d="M-24 -23 Q-10 -28 6 -25 Q2 -13 -8 -13 Q-18 -15 -24 -23 Z" fill="#b6a561" stroke="none"/>'
            f'<path d="M25 -45 L36 -41 L25 -37 Z" fill="#e58a2e"/><circle cx="18" cy="-43" r="2.2" fill="{INK}" stroke="none"/></g>')


HENS = dict(brown='#b8683a', white='#fbf6ea', grey='#8f979b')


def hen(x, y, k=1.0, look=1, colour='brown', asleep=False, sit=False):
    """A hen, about 76 k high and 88 k wide; she stands at (x, y). colour: a name of HENS. asleep: her head is under the wing, and one sees feathers and a bit of the comb.
    sit: no legs, for a hen in a nest or on a perch."""
    fill = HENS[colour]
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">'
    g += '<g transform="translate(0 11)">' if sit else '<path d="M-5 -13 V0 m-5 0 h12 M10 -13 V0 m-5 0 h12" fill="none" stroke="#e0a030" stroke-width="3.6"/>'
    if asleep:
        g += f'<path d="M-36 -50 Q-44 -64 -32 -66 Q-22 -60 -14 -50 Q12 -60 30 -42 Q40 -24 24 -14 Q4 -6 -16 -12 Q-36 -24 -36 -50 Z" fill="{fill}"/><path d="M4 -52 q0 -9 6 -6 q2 -7 7 -1 q6 -3 5 8 Z" fill="#d0342c"/><path d="M-22 -36 Q4 -54 28 -38 Q20 -18 0 -19 Q-16 -22 -22 -36 Z" fill="{fill}"/>'
        g += '<path d="M-8 -34 q5 7 11 2 M6 -33 q5 6 10 0 M-2 -26 q5 5 10 0" fill="none" stroke-width="1.8"/>'
    else:
        g += f'<path d="M20 -66 q-2 -12 5 -10 q2 -7 7 -1 q7 -3 5 10 Z" fill="#d0342c"/><path d="M-36 -50 Q-46 -66 -34 -70 Q-22 -62 -12 -48 Q6 -46 14 -58 Q18 -72 30 -70 Q42 -66 38 -50 Q38 -14 4 -11 Q-32 -12 -36 -50 Z" fill="{fill}"/><path d="M39 -62 L50 -57 L39 -53 Z" fill="#e0a030"/>'
        g += f'<path d="M37 -52 q5 6 1 11 q-6 -2 -5 -9 Z" fill="#d0342c" stroke-width="1.4"/><circle cx="31" cy="-60" r="2.5" fill="{INK}" stroke="none"/><path d="M-20 -38 Q0 -46 16 -36 Q8 -20 -6 -22 Q-16 -25 -20 -38 Z M-8 -32 q5 5 10 0" fill="none"/>'
    return g + ('</g>' if sit else '') + '</g>'


# ---- the guests. The feet stand at (x, y), as for kit.person, and they fit to Oliver and Alice with the same k
GUESTS = dict(
    pim=dict(h=128, hip=-50, coat='#f4ecd8', legs='#6b5a48', hair='#fbf9f2', skin=kit.SKIN),         # old: straw in his white hair, a green waistcoat
    nora=dict(h=130, hip=-46, coat='#e07f3a', legs='#3e5a78', hair='#2a2120', skin='#a86f4a'),      # the carpenter: a pencil behind each ear, one across and one up
    rufus=dict(h=140, hip=-58, coat='#7fb0cf', legs='#4a4a55', hair='#8a4a22', skin='#eabf98'),     # the porter: a red cap, sleeves rolled up
    mina=dict(h=110, hip=-16, coat='#8b3a68', legs='#3b3a36', hair='#b9b4ad', skin='#e6b68c'),      # small: a ring of keys and a hand bell
    quin=dict(h=138, hip=-54, coat='#5f7f86', legs='#57504a', hair='#a5522c', skin=kit.SKIN),       # the carter: a leather apron, tall boots
)


def hand(name, x, y, k=1.0, look=1, arm=-62):
    """Where the hand of this guest is, so that the guest can hold an egg or a label. arm as in guest."""
    a, shoulder = radians(arm), -GUESTS[name]['h'] + 42
    return x + k * look * (7 + 42 * cos(a)), y + k * (shoulder - 42 * sin(a))


def _pencil(x, y, turn):
    """One of Nora's pencils, 38 long, from its pink end at (x, y). turn is in degrees: 0 is to the right, 90 is up."""
    return (f'<g transform="translate({x} {y}) rotate({-turn})" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"><path d="M0 -3.2 H26 L38 0 L26 3.2 H0 Z" fill="{GOLD}"/><path d="M26 -3.2 L38 0 L26 3.2 Z" fill="#f6e0b8"/>'
            f'<path d="M34 -1.1 L38 0 L34 1.1 Z" fill="{INK}"/><path d="M0 -3.2 h4.5 v6.4 h-4.5 Z" fill="#e58f8f"/></g>')


def guest(name, x, y, k=1.0, look=1, arm=-62, holds=True):
    """Pim, Nora, Rufus, Mina or Quin, each with the thing that belongs to them. A guest looks the same in each chapter.
    look is 1 (right) or -1 (left); arm is the angle of the front arm in degrees, 0 = forward. holds False: Mina has no bell in her hand."""
    C = GUESTS[name]
    h, coat, skin, hair, hip = C['h'], C['coat'], C['skin'], C['hair'], C['hip']
    hy, sh, edge = -h + 17, -h + 36, 20 if name == 'mina' else 14
    a = radians(arm)
    ax, ay, ex, ey = 7 + 42 * cos(a), sh + 6 - 42 * sin(a), 7 + 21 * cos(a), sh + 6 - 21 * sin(a)
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke-linecap="round" stroke-linejoin="round">'
    for dx in (-7, 7):
        boots = f'<path d="M{dx} -36 V-4 h7" fill="none" stroke="#6e3d1c" stroke-width="12"/><path d="M{dx - 6} -37 h12" stroke="#b9763f" stroke-width="5"/>' if name == 'quin' else f'<path d="M{dx} -4 h7" stroke="{INK}" stroke-width="8"/>'
        g += f'<path d="M{dx} {hip - 4} V-5" stroke="{C["legs"]}" stroke-width="10"/>' + boots
    g += f'<path d="M-11 {sh} L11 {sh} L{edge} {hip} L-{edge} {hip} Z" fill="{coat}" stroke="{coat}" stroke-width="6"/>'
    if name == 'pim':
        g += f'<path d="M-13 {sh - 2} H-1 L6 {sh + 17} L11 {sh - 2} H13 L16 {hip + 1} H10 L6 {hip - 6} L2 {hip + 1} H-16 Z" fill="#4c8a4f" stroke="#2f5e36" stroke-width="2.4"/>' + ''.join(f'<circle cx="7" cy="{sh + d}" r="2.2" fill="{GOLD}"/>' for d in (22, 31, 40))
    if name == 'nora':
        g += f'<path d="M-8 {sh - 3} V{sh + 16} M9 {sh - 3} V{sh + 16}" stroke="{C["legs"]}" stroke-width="5"/><path d="M-12 {sh + 15} H13 L15 {hip + 2} H-15 Z" fill="{C["legs"]}" stroke="{C["legs"]}" stroke-width="4"/><rect x="-3" y="{sh + 20}" width="13" height="11" rx="2" fill="none" stroke="#9fb6cc" stroke-width="1.8"/>'
    if name == 'rufus':
        g += f'<path d="M-8 {sh - 2} L-10 {hip} M9 {sh - 2} L10 {hip}" stroke="#6e3d1c" stroke-width="4"/><path d="M-16 {hip + 1} H16" stroke="{C["legs"]}" stroke-width="7"/>'
    if name == 'mina':
        g += f'<path d="M-13 {sh - 3} Q0 {sh + 20} 13 {sh - 3} L15 {sh + 9} Q0 {sh + 32} -16 {sh + 9} Z" fill="#f0e0c0" stroke="#b9a176" stroke-width="1.6"/>'
    if name == 'quin':
        g += f'<path d="M-6 {sh - 2} L-3 {sh + 12} M10 {sh - 2} L9 {sh + 12}" stroke="#7a4520" stroke-width="3.4"/><path d="M-5 {sh + 11} H12 L17 {hip + 14} H-8 Z" fill="#b9763f" stroke="#7a4520" stroke-width="2.6"/><path d="M-13 {sh + 34} H14" stroke="#7a4520" stroke-width="3"/>'
    # the arm, over the clothes
    if name == 'rufus':
        g += f'<path d="M7 {sh + 6} L{ex:.1f} {ey:.1f} L{ax:.1f} {ay:.1f}" fill="none" stroke="{kit.PAPER}" stroke-width="13"/><path d="M{ex:.1f} {ey:.1f} L{ax:.1f} {ay:.1f}" stroke="{skin}" stroke-width="8"/><path d="M7 {sh + 6} L{ex:.1f} {ey:.1f}" stroke="{coat}" stroke-width="10.5"/><circle cx="{ex:.1f}" cy="{ey:.1f}" r="5.6" fill="#d9ebf5" stroke="#4f7f9e" stroke-width="1.6"/>'
    else:
        g += f'<path d="M7 {sh + 6} L{ax:.1f} {ay:.1f}" stroke="{"#8d8266" if name == "pim" else kit.PAPER}" stroke-width="11"/><path d="M7 {sh + 6} L{ax:.1f} {ay:.1f}" stroke="{coat}" stroke-width="8"/>'
    if name == 'mina' and holds:
        g += f'<g transform="translate({ax:.1f} {ay:.1f})"><path d="M0 2 V-14" stroke="#70451d" stroke-width="5.5"/><path d="M-6 5 Q-6 18 -13 24 H13 Q6 18 6 5 Q0 0 -6 5 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.9"/><circle cy="27" r="3.6" fill="{INK}"/></g>'
    g += f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="5" fill="{skin}"/>'
    if name == 'mina':
        g += f'<g transform="translate(-14 {sh + 32})" fill="none"><g stroke="{INK}" stroke-width="5"><circle cy="6" r="9"/><path d="M-5 14 L-10 31 h6 M1 15 V35 h6 M6 13 L13 28 l5 -3"/></g><g stroke="{GOLD}" stroke-width="2.6"><circle cy="6" r="9"/><path d="M-5 14 L-10 31 h6 M1 15 V35 h6 M6 13 L13 28 l5 -3"/></g></g>'
    # the head
    if name == 'mina':
        g += f'<circle cx="-9" cy="{hy - 17}" r="10" fill="{hair}" stroke="#7d7870" stroke-width="1.5"/>'
    if name == 'quin':
        g += f'<path d="M-13 {hy + 4} Q-25 {hy + 18} -17 {hy + 34}" fill="none" stroke="{hair}" stroke-width="9"/><path d="M-21 {hy + 28} h8" stroke="{CREAM}" stroke-width="4"/>'
    if name == 'nora':
        g += _pencil(11, hy - 4, 90)
    g += f'<circle cx="0" cy="{hy}" r="15.5" fill="{skin}"/>'
    if name == 'pim':
        g += f'<path d="M-14 {hy + 8} C-27 {hy + 6} -24 {hy - 10} -18 {hy - 12} C-18 {hy - 24} -4 {hy - 24} 0 {hy - 19} C8 {hy - 24} 16 {hy - 14} 13 {hy - 7} C4 {hy - 5} -8 {hy - 10} -14 {hy + 8} Z" fill="{hair}" stroke="#a9a394" stroke-width="1.6"/>'
        g += f'<path d="M-6 {hy - 13} Q-17 {hy - 17} -29 {hy - 15} M-15 {hy - 12} L-20 {hy - 30} M-9 {hy - 15} Q1 {hy - 24} 10 {hy - 30} M-12 {hy} Q-22 {hy - 1} -29 {hy + 7}" fill="none" stroke="#8d6f26" stroke-width="4"/><path d="M-6 {hy - 13} Q-17 {hy - 17} -29 {hy - 15} M-15 {hy - 12} L-20 {hy - 30} M-9 {hy - 15} Q1 {hy - 24} 10 {hy - 30} M-12 {hy} Q-22 {hy - 1} -29 {hy + 7}" fill="none" stroke="#f0ce62" stroke-width="2.1"/>'
        g += f'<path d="M7 {hy + 4} C1 {hy + 3} -2 {hy + 7} -3 {hy + 11} C3 {hy + 12} 7 {hy + 9} 9 {hy + 7} C12 {hy + 9} 16 {hy + 11} 20 {hy + 9} C17 {hy + 5} 12 {hy + 3} 7 {hy + 4} Z" fill="{hair}" stroke="#a9a394" stroke-width="1.3"/>'
    if name == 'nora':
        g += ''.join(f'<circle cx="{u}" cy="{hy + v}" r="{r}" fill="{hair}"/>' for u, v, r in ((-14, -2, 7), (-14, -11, 7.5), (-6, -17, 8), (4, -17, 7.5), (11, -12, 5.5), (-15, 6, 5.5)))
        g += _pencil(0, hy - 5, 180) + f'<ellipse cx="-6" cy="{hy}" rx="4" ry="5" fill="{skin}" stroke="#7d4a2c" stroke-width="1.3"/>'
    if name == 'rufus':
        g += f'<path d="M-15 {hy + 7} C-20 {hy} -17 {hy - 8} -10 {hy - 9} L-7 {hy} C-8 {hy + 5} -11 {hy + 8} -15 {hy + 7} Z" fill="{hair}"/><path d="M-17 {hy - 6} C-19 {hy - 25} 13 {hy - 27} 15 {hy - 7} Z" fill="#d23b2c" stroke="{INK}" stroke-width="1.8"/><path d="M4 {hy - 7} H25" stroke="{INK}" stroke-width="6.4"/><path d="M4 {hy - 7.4} H25" stroke="#a82a1e" stroke-width="3.4"/>'
        g += f'<path d="M-3 {hy + 11} Q7 {hy + 21} 14 {hy + 9} Q6 {hy + 11} -3 {hy + 8} Z" fill="{hair}"/>'
    if name == 'mina':
        g += f'<path d="M-15 {hy + 5} C-21 {hy - 19} 12 {hy - 25} 15 {hy - 6} C6 {hy - 6} -4 {hy - 9} -8 {hy - 4} C-9 {hy + 1} -11 {hy + 4} -15 {hy + 5} Z" fill="{hair}" stroke="#7d7870" stroke-width="1.5"/><circle cx="-10" cy="{hy + 8}" r="2.4" fill="{GOLD}"/>'
    if name == 'quin':
        g += f'<path d="M-16 {hy + 3} C-21 {hy - 20} 12 {hy - 26} 15.5 {hy - 6} C4 {hy - 7} -6 {hy - 8} -9 {hy + 3} Z" fill="{hair}"/><path d="M-16 {hy - 4} Q-16 {hy - 20} 0 {hy - 20} Q13 {hy - 19} 15 {hy - 9} Q0 {hy - 12} -16 {hy - 4} Z" fill="#f3e6c4" stroke="#8d6f26" stroke-width="1.6"/><path d="M-9 {hy - 11} h.1 M-1 {hy - 15} h.1 M7 {hy - 13} h.1" stroke="{RUST}" stroke-width="4"/>'
    for u in (4, 11):
        g += f'<circle cx="{u}" cy="{hy - 1}" r="1.9" fill="{INK}"/>'
    if name != 'pim':
        g += f'<path d="M4 {hy + 6} q4 {1 if name == "mina" else 3.5} 7 0" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    return g + '</g>'
