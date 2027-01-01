"""The things of the Penny Bridge in S6: the bridge, its planks and grooves, the copper money, the square board, the counting table, the water and the guests.

A number has one picture in the whole volume (see the plan of S6), so each tale takes the picture from here.
A function whose first parameter is s draws on that Sheet. The others return SVG for s.add(...).

Where (x, y) is: for a coin, for the square board and for a ticket it is the middle. For a house, a person or an animal it is the middle of the base, as for kit.person.
For the bridge, for a row of planks and for one plank it is the left end, at the height where the feet stand. For the counting table it is the upper left corner.

The decimal sign is a point in English and a comma in Vietnamese. So nothing here writes a decimal: the writer gives each text from TEXT or from num(...).

    bridge         any number of humps with their stone piers and lamp posts; at(2.47) is the exact place on it. One hump alone is bridge(s, x, y, 600, first=0, last=1)
    trail          a coloured line on the bridge from one place to another
    planks         a row of planks from near, with their numbers and the lamps behind them; at(34.7) is the exact place
    plank          one plank with its ten grooves; at(7) is the seventh groove
    closer         the pale beam from a small part of one picture to the whole of the next one
    shell, dime, penny, chip, purse, box      one shell, a tenth, a hundredth, a thousandth (no coin, only a chip of wood), ten shells, a hundred shells
    pay            shells, dimes and pennies that lie free, so that a child can count them
    board          the square board of 10 by 10 with coins, colours or glass on it
    table          the counting table with its trays of nine grooves and the brass nail
    ticket         a ticket with the text of the writer
    view           sky, hills and water behind the bridge
    under          the gap under the bridge at a water level in cm, with the water pole; WATER is Henry's table
    mast_boat      a small boat whose mast has an exact height in cm
    house, toll_house      a little house with a number over its door, and the house of Gunda with its bar
    guest, hand    Gunda, Ivo, Thomas, Hilda, Jette, Arthur, Lotta, Kasper and Henry, and the place of the hand
    angler         Professor Abel, who sits on a box with his fishing rod and an empty bucket

From other files come lighthouse.tag (a label with a tip at a place), landing.jump (a coin that goes over the nail, a step from lamp to lamp), market.brace,
market.label, market.cloth (a table from above), lane.room (the toll house inside), lane.euclid_asleep, landing.goose, landing.duck and kit.person for Oliver, Alice, Abel and Sorrel.
"""
from math import cos, floor, pi, radians, sin
from types import SimpleNamespace

import kit
import lane
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, bucket, cloud, waves

LIGHT = '#d9b27c'                                                 # every second plank
STONE, STONE_EDGE = '#cfc8b8', '#6b6257'
COPPER, COPPER_EDGE, PALE_COPPER = '#c8743a', '#6b3414', '#e39a63'  # the dime, the edge of both coins, the penny
BRASS = '#d9a63a'
WATER_BLUE, SAND = '#9dcbd8', '#e6d3a3'
WATER = dict(zip(range(6, 19), (40, 50, 80, 115, 155, 185, 200, 195, 170, 130, 90, 60, 40), strict=True))     # the full hour and the depth at pier 1 in cm
BEAM = 350                                                       # the lowest beam of the bridge is so many cm above the ground
HUMP = 2000                                                      # one hump in cm


# ---- the bridge
def rise(place):
    """How high the deck is at a place, as a part of the highest point: 0 on a pier, 1 at lamp 5."""
    u = place - floor(place)
    return 4 * u * (1 - u)


class Bridge:
    """Make it with bridge(...). at(place) is where the feet stand, pier(n) the middle of the number of a pier, lamp(place) the middle of a lamp,
    level(cm) the height y of a water level. hump, high and post are the sizes on the sheet."""

    def __init__(self, x, y, hump, high, first, last, post, deep):
        self.x, self.y, self.hump, self.high, self.first, self.last, self.post, self.deep = x, y, hump, high, first, last, post, deep
        self.thick = max(4, hump * .022)

    def at(self, place, up=0):
        place = float(place)
        assert self.first <= place <= self.last, 'this place is not on the part of the bridge that you see'
        return self.x + (place - self.first) * self.hump, self.y - self.high * rise(place) - up

    def lamp(self, place):
        return self.at(place, self.post)

    def pier(self, n):
        return self.at(n)[0], self.y + max(.085 * self.hump, 19)

    def level(self, cm):
        """Heights are true to the length of a hump, times deep."""
        return self.y + 2 * self.thick + (BEAM - cm) * self.hump / HUMP * self.deep


def bridge(s, x, y, hump=124, first=0, last=5, high=None, lamps=True, numbers=None, piers=True, water=None, deep=1.6, size=18):
    """The bridge from pier first to pier last. (x, y) is the top of the left pier, and each hump is so many units wide. It returns a Bridge with at(place).
    From 380 units on, one sees each of the 100 planks. lamps: True, False, or the lamps that one sees, such as (0.3, 0.4) in the fog. numbers: on the lamps, as a rule from 240 units on.
    piers=False leaves out the numbers of the piers. high: how high a hump is. water: the depth in cm, or None, then the writer draws what is below; deep stretches the room under the bridge.
    When pier first is not 0, or pier last is not 5, a pale piece of the next hump shows that the bridge goes on."""
    assert 0 <= first < last <= 5 and first == int(first) and last == int(last), 'the bridge has five humps, from pier to pier'
    high = hump * .2 if high is None else high
    b = Bridge(x, y, hump, high, first, last, max(hump * .15, 18), deep)
    numbers = hump >= 240 if numbers is None else numbers
    lamps = lamps or ()
    assert not numbers or hump >= 240, 'there is no room for the numbers of the lamps'
    t, foot = b.thick, b.level(0)
    near = hump >= 380
    if water is not None:
        s.rect(0, foot, s.w, max(0, s.h - foot), SAND)
        s.rect(0, b.level(water), s.w, foot - b.level(water), WATER_BLUE)
        waves(s, [(x + hump * (i + .3 + .28 * j), b.level(water) + 9) for i in range(last - first) for j in range(2)], 2)
    for px, side, more in ((x, -1, first > 0), (x + hump * (last - first), 1, last < 5)):
        if more:
            over = [(px + side * hump * u, y - high * rise(u)) for u in (0, .03, .06, .09)]
            s.poly([*over, *[(u, v + t) for u, v in reversed(over)]], LIGHT, DARK, 1.6, opacity=.6)
            s.rect(min(px, px + side * hump * .09), y + t, hump * .09, t, DARK, opacity=.5)
    for n in range(first, last):
        s.rect(b.at(n)[0], y + t, hump, t, DARK)                                           # the lowest beam
        for i in range(1, 10):
            px, py = b.at(n + i / 10)
            s.line(px, py + t, px, y + 1.4 * t, DARK, max(1.6, hump * .007))
        if near:
            for i in range(100):
                a, c = b.at(n + i / 100), b.at(n + (i + 1) / 100)
                s.poly([a, c, (c[0], c[1] + t), (a[0], a[1] + t)], LIGHT if i % 2 else WOOD, INK, .9)
        else:
            over = [b.at(n + i / 40) for i in range(41)]
            s.poly([*over, *[(px, py + t) for px, py in reversed(over)]], LIGHT, DARK, 1.6)
    for n in range(first, last + 1):
        px = b.at(n)[0]
        w = max(hump * .055, 13)
        s.poly([(px - w, y), (px + w, y), (px + w * 1.35, foot), (px - w * 1.35, foot)], STONE, STONE_EDGE, max(1.8, hump * .005))
        if near:
            for i in range(1, 4):
                yy = y + (foot - y) * i / 4
                s.line(px - w * (1 + .0875 * i), yy, px + w * (1 + .0875 * i), yy, STONE_EDGE, 1.6)
    if water is not None:
        s.rect(0, b.level(water), s.w, foot - b.level(water), WATER_BLUE, opacity=.5)
    for n in range(first, last):
        for i in range(1, 10):
            if lamps is True or any(abs(n + i / 10 - q) < 1e-6 for q in lamps):
                _lamp(s, *b.at(n + i / 10), b.post, hump * .026 if near else max(3.4, hump * .024), i if numbers else '', size)
    for n in range(first, last + 1):
        if lamps is True or any(abs(n - q) < 1e-6 for q in lamps):
            _stone_lamp(s, b.at(n)[0], y, b.post, max(hump * .02, 5))
        if piers:
            r = max(size * .68, 11)
            s.add(f'<circle cx="{b.pier(n)[0]:.1f}" cy="{b.pier(n)[1]:.1f}" r="{r:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
            s.text(b.pier(n)[0], b.pier(n)[1] + size * .36, n, size=size, bold=True)
    return b


def _lamp(s, x, y, post, r, number='', size=18):
    """A lamp post of wood with its foot at (x, y). Its number stands on a plate under the light."""
    s.line(x, y, x, y - post, INK, max(1.8, r * .32))
    s.add(f'<circle cx="{x:.2f}" cy="{y - post:.2f}" r="{r:.1f}" fill="{GOLD}" stroke="{INK}" stroke-width="{max(1.3, r * .16):.1f}"/>')
    if number != '':
        w = size * (.56 * len(str(number)) + .5)
        s.rect(x - w / 2, y - post + r + 1, w, size * 1.16, CREAM, INK, 1.8, r=3)
        s.text(x, y - post + r + 1 + size * .94, number, size=size, bold=True)


def _stone_lamp(s, x, y, post, w, number='', size=18):
    """The lamp that hangs on the stone of a pier: a broad post of stone and a square lantern, so that nobody takes it for a lamp post."""
    s.rect(x - w / 2, y - post, w, post, STONE, STONE_EDGE, max(1.4, w * .14))
    s.poly([(x - w * .95, y - post + w * .2), (x + w * .95, y - post + w * .2), (x + w * .75, y - post - w * 1.5), (x - w * .75, y - post - w * 1.5)], GOLD, INK, max(1.5, w * .16))
    s.poly([(x - w * 1.15, y - post - w * 1.4), (x + w * 1.15, y - post - w * 1.4), (x, y - post - w * 2.4)], INK)
    if number != '':
        cy = y - post + w * .2 + size * .8
        s.add(f'<circle cx="{x:.1f}" cy="{cy:.1f}" r="{size * .72:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        s.text(x, cy + size * .36, number, size=size, bold=True)


def trail(s, b, start, end, colour=RUST, width=6, up=0):
    """A coloured line on the deck of a Bridge b from the place start to the place end, with a dot at each end. up lifts it over the deck."""
    steps = max(2, int(abs(end - start) * 50) + 1)
    points = [b.at(start + (end - start) * i / steps, up) for i in range(steps + 1)]
    s.curve(points, '#fff', width + 3)
    s.curve(points, colour, width)
    for px, py in (points[0], points[-1]):
        s.add(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="{width * .95:.1f}" fill="{colour}" stroke="#fff" stroke-width="2"/>')


# ---- from near: ten planks, and one plank
def planks(s, x, y, plank=56, first=30, count=10, numbers='hump', lamps=True, grooves=False, mark=(), deep=84, post=104, size=20, more=.5):
    """A row of planks from near. (x, y) is the left joint at the front edge; each plank is so many units wide. first: how many planks lie before this row, counted from pier 0. 230 is lamp 3 of the third hump.
    numbers: 'hump' counts from the last pier (31 to 40), 'lamp' from the last lamp (1 to 10), None writes nothing. The number stands on the front of its plank, so nobody stands on it.
    lamps: the lamp posts behind the row; at a pier it is the stone lamp. grooves=True shows the ten grooves of each plank. mark: the numbers of golden planks, as n of on(n). more: how much of the next plank one sees at each end.
    It returns at(n, back=.35), the place after n planks from pier 0, also at(234.7) for a groove, and on(n, back=.35), the middle of plank n. back is 0 at the front edge and 1 at the far edge."""
    assert count >= 1 and first >= 0 and first + count <= 500, 'the bridge has 500 planks'
    face, last = size * 1.5, first + count

    def at(n, back=.35):
        n = float(n)
        assert first <= n <= last, 'this place is not on these planks'
        return x + (n - first) * plank, y - deep * back

    def one(a, b, fill, opacity=1):
        s.rect(a, y - deep, b - a, deep, fill, INK, 2, opacity=opacity)
        s.rect(a, y, b - a, face, fill, INK, 2, opacity=opacity)
        if opacity == 1:
            s.rect(a + 1, y + 1, b - a - 2, face - 2, '#000000', opacity=.1)

    for n, a, b in ((first, x - more * plank, x), (last, x + count * plank, x + (count + more) * plank)):
        if more:
            if n % 100 == 0:
                s.rect(a, y - deep, b - a, deep + face, STONE, STONE_EDGE, 2)
            else:
                for j in range(2):                                                # the next plank goes on, and its end is open
                    s.rect(a, (y - deep, y)[j], b - a, (deep, face)[j], LIGHT if (n if n == first else n + 1) % 2 else WOOD, opacity=.5)
    for n in range(first + 1, last + 1):
        a = x + (n - 1 - first) * plank
        one(a, a + plank, GOLD if n in mark else LIGHT if n % 2 else WOOD)
        if grooves:
            for i in range(1, 10):
                s.line(a + plank * i / 10, y - deep + 5, a + plank * i / 10, y - 5, DARK, max(1.2, plank * .02))
        if numbers:
            word = (n - 1) % 100 + 1 if numbers == 'hump' else (n - 1) % 10 + 1
            assert len(str(word)) * size * .58 < plank - 4, 'the number is wider than its plank'
            s.text(a + plank / 2, y + size * 1.1, word, size=size, bold=True)
    for n in range(first, last + 1):
        if n % 100 == 0:                                            # the stone of a pier comes up between two planks
            s.rect(x + (n - first) * plank - 4, y - deep, 8, deep + face, STONE, STONE_EDGE, 2)
    if lamps:
        for n in range(first, last + 1):
            px = x + (n - first) * plank
            if n % 100 == 0:
                _stone_lamp(s, px, y - deep, post, 15, n // 100, size)
            elif n % 10 == 0:
                _lamp(s, px, y - deep, post, 13, n // 10 % 10, size)
    return SimpleNamespace(at=at, on=lambda n, back=.35: at(n - .5, back), width=count * plank, bottom=y + face, top=y - deep)


def plank(s, x, y, width=560, number=None, names=True, upto=0, deep=110, size=20):
    """One plank with its ten grooves. (x, y) is its left joint at the front edge. Groove n is at n tenths of the plank, and the tenth one is the joint to the next plank.
    names: the numbers 1 to 10 of the grooves on the front; or a list of ten texts. number: the number of the plank, at its upper left corner. upto: so many grooves are marked, from the left.
    It returns at(n, back=.35), the exact place of groove n, also between two grooves."""
    assert 0 <= upto <= 10
    face = size * 1.6

    def at(n, back=.35):
        assert 0 <= n <= 10, 'a plank has ten grooves'
        return x + width * n / 10, y - deep * back

    for a, w, fill, o in ((x - 24, 24, WOOD, .5), (x + width, 24, WOOD, .5), (x, width, LIGHT, 1)):
        s.rect(a, y - deep, w, deep, fill, INK if o == 1 else None, 2.4, opacity=o)
        s.rect(a, y, w, face, '#c69a68', opacity=o)
    s.line(x, y + face, x + width, y + face, INK, 2.4)
    s.line(x, y, x, y + face, INK, 2.4)
    if upto:
        s.rect(x + 1.5, y - deep + 1.5, width * upto / 10 - 1.5, deep - 3, GOLD, opacity=.75)
    for n in range(1, 11):
        gx = x + width * n / 10
        s.line(gx, y - deep + 9, gx, y - 7, '#5d3f20', 7)
        s.line(gx + 1.6, y - deep + 10, gx + 1.6, y - 8, '#a57c4b', 2)
        if names:
            s.line(gx, y + 1, gx, y + 7, INK, 2.4)
            s.text(gx, y + 7 + size * .95, n if names is True else names[n - 1], size=size, bold=True)
    if number is not None:
        w = size * (.58 * len(str(number)) + .8)
        s.rect(x - 4, y - deep - size * 1.5 - 4, w, size * 1.5, CREAM, INK, 2, r=4)
        s.text(x - 4 + w / 2, y - deep - size * .42 - 4, number, size=size, bold=True)
    return SimpleNamespace(at=at, width=width, top=y - deep, bottom=y + face)


def closer(s, x1, x2, y1, x3, x4, y2, colour='#fff3c4'):
    """One goes closer: a pale beam from the small piece x1 to x2 at the height y1 to the large picture x3 to x4 at the height y2. Draw it before the large picture."""
    s.poly([(x1, y1), (x2, y1), (x4, y2), (x3, y2)], fill=colour, opacity=.8)
    for a, b in ((x1, x3), (x2, x4)):
        s.line(a, y1, b, y2, RUST, 2.2, '7 6')


# ---- the money. A penny is a square, a dime is as long as ten pennies, and ten dimes side by side are a square
PENNY = 16


def _coin(x, y, k, turn, g):
    return f'<g transform="translate({x:.2f} {y:.2f}) rotate({turn}) scale({k:.3f})" stroke-linejoin="round" stroke-linecap="round">{g}</g>'


def _ghost(w, h, r=2):
    return f'<rect x="{-w / 2 + 1}" y="{-h / 2 + 1}" width="{w - 2}" height="{h - 2}" rx="{r}" fill="#fff" fill-opacity=".35" stroke="{COPPER_EDGE}" stroke-width="2" stroke-dasharray="4 3.5"/>'


def shell(x, y, k=1.0, ghost=False):
    """One shell, the whole: 48 x 46 times k."""
    return _coin(x, y, k, 0, _ghost(46, 44, 14)) if ghost else lane.shell(x, y, 1.6 * k)


def dime(x, y, k=1.0, turn=0, ghost=False):
    """A dime, a tenth of a shell: a copper bar of 16 x 160 times k. It stands upright as in a column of the board; turn=90 lays it down."""
    w, h = PENNY, 10 * PENNY
    if ghost:
        return _coin(x, y, k, turn, _ghost(w, h))
    return _coin(x, y, k, turn, f'<rect x="{-w / 2 + .9}" y="{-h / 2 + .9}" width="{w - 1.8}" height="{h - 1.8}" rx="2.5" fill="{COPPER}" stroke="{COPPER_EDGE}" stroke-width="1.8"/>'
                 f'<path d="M-3.6 {-h / 2 + 8} V{h / 2 - 8}" stroke="#eab083" stroke-width="2.4"/><path d="M2.6 -9 V9" stroke="{COPPER_EDGE}" stroke-width="2"/>')


def penny(x, y, k=1.0, turn=0, ghost=False):
    """A penny, a hundredth of a shell: a square copper plate of 16 x 16 times k with a dot in it."""
    if ghost:
        return _coin(x, y, k, turn, _ghost(PENNY, PENNY))
    return _coin(x, y, k, turn, f'<rect x="-7.1" y="-7.1" width="14.2" height="14.2" rx="2" fill="{PALE_COPPER}" stroke="{COPPER_EDGE}" stroke-width="1.8"/><circle r="2.3" fill="{COPPER_EDGE}"/>')


def chip(x, y, k=1.0, turn=0, ghost=False):
    """A thousandth has no coin. This is only a small chip of pale wood, 6 x 20 times k."""
    look = 'fill="#fff" fill-opacity=".35" stroke-dasharray="3 3"' if ghost else 'fill="#f8e7bd"'
    return _coin(x, y, k, turn, f'<rect x="-3" y="-10" width="6" height="20" rx="1.5" {look} stroke="{DARK}" stroke-width="1.5"/>')


def purse(x, y, k=1.0, ghost=False):
    """Ten shells: a bag with a red cord and the sign of the shell, 48 x 52 times k."""
    if ghost:
        return _coin(x, y, k, 0, _ghost(46, 50, 14))
    return _coin(x, y, k, 0, f'<path d="M-7 -15 L-14 -25 Q-6 -21 0 -25 Q6 -21 14 -25 L7 -15 Q24 -2 22 14 Q20 25 0 25 Q-20 25 -22 14 Q-24 -2 -7 -15 Z" fill="#e7cf9c" stroke="{DARK}" stroke-width="2.4"/>'
                 f'<path d="M-9 -14.5 H9" stroke="#cf4a3c" stroke-width="5"/><path d="M8 -13 l7 8" stroke="#cf4a3c" stroke-width="3"/>') + lane.shell(x, y + 7 * k, .72 * k)


def box(x, y, k=1.0, ghost=False):
    """A hundred shells: a box with blue bands and the sign of the shell, 54 x 46 times k."""
    if ghost:
        return _coin(x, y, k, 0, _ghost(52, 46, 4))
    return _coin(x, y, k, 0, f'<rect x="-26" y="-22" width="52" height="44" rx="4" fill="{WOOD}" stroke="{DARK}" stroke-width="2.4"/><path d="M-18 -21 V21 M18 -21 V21" stroke="#2f66ad" stroke-width="6"/><path d="M-26 -10 H26" stroke="{DARK}" stroke-width="2"/>') + lane.shell(x, y + 5 * k, .8 * k)


def pay(s, x, y, shells=0, dimes=0, pennies=0, k=1.0, per=(5, 10, 5), gone=(0, 0, 0), gap=30):
    """Shells, dimes and pennies that lie free beside each other, each kind in rows with so many things as per says. (x, y) is the left end of the first row, at the middle height of the whole.
    gone: how many of each kind are only an outline, counted from the end. It returns the lists shells, dimes and pennies with the place of each coin, and width."""
    found, at = dict(shells=[], dimes=[], pennies=[]), x
    for (name, n), row, away, (w, h), draw in zip(dict(shells=shells, dimes=dimes, pennies=pennies).items(), per, gone, ((58, 56), (26, 176), (27, 27)), (shell, dime, penny), strict=True):
        assert 0 <= away <= n
        rows = -(-n // row)
        for i in range(n):
            px, py = at + k * w * (i % row + .5), y + k * h * (i // row - (rows - 1) / 2)
            s.add(draw(px, py, k, ghost=i >= n - away))
            found[name].append((px, py))
        at += k * (w * min(n, row) + gap) if n else 0
    return SimpleNamespace(**found, width=max(0, at - x - k * gap))


def ticket(s, x, y, words, size=24, turn=0):
    """A ticket of the bridge with the number that the writer gives; (x, y) is its middle. It has a hump and a round bite at each end."""
    w, h = (len(str(words)) * .58 + 2.2) * size, size * 2.1
    r = h * .16
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn})"><path d="M{-w / 2:.1f} {-h / 2:.1f} H{w / 2:.1f} V{-r:.1f} a{r:.1f} {r:.1f} 0 0 0 0 {2 * r:.1f} V{h / 2:.1f} H{-w / 2:.1f} V{r:.1f} a{r:.1f} {r:.1f} 0 0 0 0 {-2 * r:.1f} Z" fill="{CREAM}" stroke="{COPPER_EDGE}" stroke-width="2.4" stroke-linejoin="round"/>'
          f'<path d="M{-w / 2 + size * .7:.1f} {h / 2 - size * .3:.1f} q{w / 2 - size * .7:.1f} {-size * .5:.1f} {w - size * 1.4:.1f} 0" fill="none" stroke="{COPPER}" stroke-width="{size * .16:.1f}"/></g>')
    s.add(f'<g transform="rotate({turn} {x:.1f} {y:.1f})">')
    s.text(x, y + size * .2, words, size=size, bold=True)
    s.add('</g>')


# ---- the square board
PAINT = dict(blue='#5b8fce', red='#d9614f', yellow='#f3cd4e', white='#ffffff', copper=COPPER, green='#7fb069', grey='#c9c6bd')


def board(s, x, y, cell=24, pennies=0, loose=False, parts=(), glass=None, mark=None, gone=0):
    """The square board with 10 columns and 10 rows; (x, y) is its middle, and with its frame it is 10 cells + 20 wide. One fills it from the left, and a column from below.
    pennies: from 0 to 100. Each ten of them are a dime in its column, and loose=True lays all as pennies. gone: so many of the cells at the end are only an outline.
    parts: coloured cells, as ((35, 'blue'), (25, 'red')), in the same order; a thick line stands between two parts. glass=(3, 7): blue glass over 3 columns and yellow glass over 7 rows from above; where both lie it is green.
    mark: a golden frame round 'all', round a column from 1 to 10, or round (first column, last column).
    It returns at(n) for the middle of cell n in the order of filling, cell(column, row) with row 1 below, column(c) for the place over a column, row(r) for the place at the left of a row, and left, top, side."""
    assert 0 <= pennies <= 100 and sum(n for n, _ in parts) <= 100, 'a full board is one shell: take a second board'
    assert sum(map(bool, (pennies, parts, glass))) <= 1, 'coins, colours or glass'
    side, k = 10 * cell, cell / PENNY
    left, top = x - side / 2, y - side / 2

    def place(column, row):
        assert 1 <= column <= 10 and 1 <= row <= 10
        return left + cell * (column - .5), top + cell * (10.5 - row)

    def at(n):
        return place((n - 1) // 10 + 1, (n - 1) % 10 + 1)

    s.rect(left - 10, top - 10, side + 20, side + 20, '#ecd2a4', DARK, 3, r=8)
    s.rect(left, top, side, side, '#fffdf6')
    n = 0
    for many, colour in parts:
        for i in range(n + 1, n + many + 1):
            px, py = at(i)
            s.rect(px - cell / 2, py - cell / 2, cell, cell, PAINT.get(colour, colour))
        n += many
    if glass:
        across, down = glass
        assert 0 <= across <= 10 and 0 <= down <= 10
        s.rect(left, top, across * cell, side, '#5b9be0', opacity=.75)
        s.rect(left, top, side, down * cell, '#ffd83a', opacity=.7)
        s.rect(left, top, across * cell, down * cell, '#57a84f')
    for i in range(11):
        w = 2.4 if i in (0, 5, 10) else 1.3
        s.line(left + i * cell, top, left + i * cell, top + side, '#7d7466', w)
        s.line(left, top + i * cell, left + side, top + i * cell, '#7d7466', w)
    n = 0
    for many, _ in parts:
        n += many
        c, r = divmod(n, 10)
        line = [(left + (c + 1) * cell, top)] * (r > 0) + [(left + (c + 1) * cell, top + side - r * cell), (left + c * cell, top + side - r * cell)] * (r > 0) + [(left + c * cell, top)] * (r == 0) + [(left + c * cell, top + side)]
        s.poly(line, stroke=INK, width=3.4, closed=False)
    if glass:
        s.rect(left, top, across * cell, side, 'none', '#1f4f8f', 3.4)
        s.rect(left, top, side, down * cell, 'none', '#8a6a00', 3.4)
    for c in range(10):
        here = min(10, max(0, pennies - 10 * c))
        if here == 10 and not loose:
            s.add(dime(left + cell * (c + .5), y, k * .95, ghost=pennies - gone < 10 * c + 10))
        else:
            for i in range(here):
                s.add(penny(*place(c + 1, i + 1), k * .9, ghost=10 * c + i + 1 > pennies - gone))
    if mark is not None:
        a, b = (1, 10) if mark == 'all' else mark if isinstance(mark, tuple) else (mark, mark)
        for colour, w in ((INK, 8), (GOLD, 4.6)):
            s.rect(left + (a - 1) * cell - 3, top - 4, (b - a + 1) * cell + 6, side + 8, 'none', colour, w, r=5)
    return SimpleNamespace(at=at, cell=place, column=lambda c: (left + cell * (c - .5), top - 18), row=lambda r: (left - 18, place(1, r)[1]), left=left, top=top, side=side, right=left + side, bottom=top + side)


# ---- the counting table
TRAYS = ('hundreds', 'tens', 'shells', 'dimes', 'pennies', 'thousandths')     # from left to right, as the digits
TRAY = dict(hundreds=('#5b8fce', '#2c5688', '#d3e3f5'), tens=('#dd7466', '#8f2d22', '#f8d6cf'), shells=('#e3cb9a', '#8a6238', '#f7ecd2'),       # the three colours of S2
            dimes=('#86bfae', '#2f6b5c', '#d6ebe4'), pennies=('#b7a2d3', '#5b4380', '#e6dcf1'), thousandths=('#c4cbcf', '#56626a', '#e9edef'))
THING = dict(hundreds=(box, 1, 60, 50), tens=(purse, .96, 56, 54), shells=(shell, 1, 56, 52), dimes=(dime, 1, 20, 166), pennies=(penny, 1, 24, 24), thousandths=(chip, 1, 15, 30))     # thing, its scale, its groove
TRAY_W, TRAY_H, RIM, GAP, NAIL_GAP, GROOVES = 216, 226, 42, 12, 46, 9


def table_width(trays=TRAYS[2:5], k=1.0):
    return k * (len(trays) * (TRAY_W + GAP) + GAP + (NAIL_GAP - GAP) * ('dimes' in trays and 'shells' in trays))


def table(s, x, y, k=1.0, trays=TRAYS[2:5], coins=None, gone=None, names=None, digits=None, point='', mark=None, room=0, legs=30, size=None):
    """The counting table with its upper left corner at (x, y). With three trays it is 730 k wide, with four 958 k, with five 1186 k. The table is 250 k deep, or 306 k with digits, then room, a front board and the legs.
    trays: which ones are there, in the order hundreds, tens, shells, dimes, pennies, thousandths. The tray for thousandths lies on the leaf that folds out at the right.
    coins: dict(shells=2, pennies=5), at most nine in a tray. An empty tray stays empty. gone: how many of them are only an outline. names: dict(shells='m', dimes='dm') writes on the edge of a tray, at size.
    digits: True for cards with the number of coins under the trays, or a dict of texts. point: the decimal sign of the language, which then stands between the cards. mark: the name of a tray with a golden frame.
    room: more free wood in front, in units of k, for coins that find no groove; lay them with pay(...).
    It returns groove(tray, i) for i from 1 to 9, edge(tray), digit(tray), front(tray), nail, width and bottom. landing.jump(s, edge, edge, ...) takes a coin over the nail."""
    coins, gone, names = dict(coins or {}), dict(gone or {}), dict(names or {})
    assert list(trays) == [t for t in TRAYS if t in trays], 'the trays lie in the order of the digits'
    assert all(t in trays for t in (*coins, *gone, *names)), 'this tray is not on the table'
    assert all(0 <= n <= GROOVES for n in coins.values()), 'a tray has nine grooves: change ten coins, or lay them in front'
    assert all(0 <= n <= coins.get(t, 0) for t, n in gone.items()), 'more is gone than was there'
    left, a = {}, x + k * GAP
    for t in trays:
        a += k * (NAIL_GAP - GAP) * (t == 'dimes' and 'shells' in trays)
        left[t] = a
        a += k * (TRAY_W + GAP)
    wide, y0 = a - x, y + k * GAP
    low = y0 + k * (TRAY_H + GAP)                                   # here the cards begin
    deep = k * (TRAY_H + 2 * GAP + (56 if digits else 0) + room)

    def groove(t, i):
        assert 1 <= i <= GROOVES, 'a tray has nine grooves'
        if t == 'dimes':
            return left[t] + k * (TRAY_W / 2 + 23 * (i - 5)), y0 + k * (RIM + 88)
        row, column = divmod(i - 1, 3)
        return left[t] + k * (TRAY_W / 2 + 68 * (column - 1)), y0 + k * (RIM + 88 + 58 * (row - 1))

    def edge(t):
        return left[t] + k * TRAY_W / 2, y0 + k * 4

    def digit(t):
        return left[t] + k * TRAY_W / 2, low + k * 34

    def front(t):
        return left[t] + k * TRAY_W / 2, y + deep - k * (room / 2 + 4)

    nail = (left['dimes'] - k * NAIL_GAP / 2, y0 + k * (TRAY_H - 22)) if 'dimes' in left and 'shells' in left else None
    for a in (x + 20 * k, x + wide - 40 * k):
        s.rect(a, y + deep, 20 * k, k * (40 + legs), DARK)
    leaf = left['thousandths'] - k * GAP / 2 if 'thousandths' in left and len(trays) > 1 else None
    s.rect(x, y, wide, deep, '#c69a68', DARK, 3 * k, r=7 * k)
    s.rect(x, y + deep - 3 * k, wide, 40 * k, WOOD, DARK, 3 * k, r=5 * k)
    if leaf is not None:
        s.rect(leaf, y, x + wide - leaf, deep, '#d8b283', DARK, 3 * k, r=7 * k)
        s.rect(leaf, y + deep - 3 * k, x + wide - leaf, 24 * k, '#cba06c', DARK, 3 * k, r=5 * k)
    for t in trays:
        fill, dark, _ = TRAY[t]
        a, (draw, scale, gw, gh) = left[t], THING[t]
        if t == mark:
            s.rect(a - 6 * k, y0 - 6 * k, k * (TRAY_W + 12), k * (TRAY_H + 12), GOLD, INK, 2 * k, r=12 * k)
        s.rect(a, y0, k * TRAY_W, k * TRAY_H, fill, dark, 3.2 * k, r=9 * k)
        s.rect(a + 5 * k, y0 + 5 * k, k * (TRAY_W - 10), k * (RIM - 12), '#ffffff', r=6 * k, opacity=.38)
        for i in range(1, GROOVES + 1):
            gx, gy = groove(t, i)
            s.rect(gx - k * gw / 2, gy - k * gh / 2, k * gw, k * gh, dark, r=k * (14 if t in ('tens', 'shells') else 4), opacity=.62)
        for i in range(coins.get(t, 0)):
            s.add(draw(*groove(t, i + 1), scale * k, ghost=i >= coins[t] - gone.get(t, 0)))
        if t in names:
            s.text(a + k * TRAY_W / 2, y0 + 28 * k, names[t], size=size or round(25 * k, 1), bold=True)
    if leaf is not None:
        for yy in (y0 + 34 * k, y0 + k * (TRAY_H - 46)):
            s.rect(leaf - 5 * k, yy, 10 * k, 30 * k, BRASS, INK, 1.6 * k, r=2 * k)
    if nail:
        nx, ny = nail
        s.add(f'<g transform="translate({nx:.1f} {ny:.1f}) scale({k:.3f})"><ellipse cx="7" cy="17" rx="17" ry="5" fill="{INK}" opacity=".3"/><path d="M-4.5 -20 H4.5 L3 17 H-3 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>'
              f'<ellipse cy="-22" rx="15" ry="9.5" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/><ellipse cx="-4" cy="-24.5" rx="5" ry="2.4" fill="#fff" opacity=".75"/></g>')
    if digits:
        words = {t: coins.get(t, 0) - gone.get(t, 0) for t in trays} if digits is True else digits
        for t, word in words.items():
            dx, dy = digit(t)
            s.rect(dx - 23 * k, dy - 31 * k, 46 * k, 42 * k, TRAY[t][2], TRAY[t][1], 3 * k, r=5 * k)
            s.text(dx, dy + 2 * k, word, size=round(34 * k, 1), bold=True)
    if point != '':
        assert nail and digits, 'the sign stands between two cards'
        s.text(nail[0], digit('dimes')[1] + 2 * k, point, size=round(54 * k, 1), bold=True)
    return SimpleNamespace(groove=groove, edge=edge, digit=digit, front=front, nail=nail, width=wide, bottom=y + deep + k * (40 + legs))


# ---- the water
def view(s, horizon=150, bottom=None, sky='#dff0f4'):
    """Sky, clouds, the hills of Heron Island and water down to bottom. The bridge, or planks, come in front."""
    s.rect(0, 0, s.w, horizon + 2, sky)
    s.add(cloud(s.w * .22, 46, .9), cloud(s.w * .72, 34, .65))
    s.path(f'M{s.w * .42:.0f} {horizon + 2} Q{s.w * .6:.0f} {horizon - 34} {s.w * .74:.0f} {horizon - 14} T{s.w} {horizon - 24} V{horizon + 2} Z', fill='#c6d9c0')
    bottom = s.h if bottom is None else bottom
    s.rect(0, horizon, s.w, bottom - horizon, WATER_BLUE)
    waves(s, [(u, horizon + 16 + (u // 110 % 3) * 15) for u in range(40, int(s.w) - 40, 110) if horizon + 50 < bottom])


def under(s, x, y, unit=.7, water=150, width=620, labels=None, every=50, size=18, pole=True, second=True, sky=True):
    """The gap under the bridge from near. (x, y) is the ground at the foot of pier 1, one cm is so many units, and water is the depth in cm. The lowest beam is 350 cm above the ground.
    labels: a function that gives the text for a height in cm on the water pole, such as lambda cm: num(cm / 100, 1); None writes none. every: from text to text in cm. second=False: no second pier at the right, and the beam has an open end.
    It returns level(cm) for the height y over the ground, top for the water, beam for the lower edge of the beam, gap in cm, and left and right for the free room."""
    assert 0 <= water < BEAM, 'the water is not higher than the beam'

    def level(cm):
        return y - cm * unit

    half, beam, top = 40, level(BEAM), level(water)
    right = x + width
    if sky:
        s.rect(0, 0, s.w, y, '#dff0f4')
        s.path(f'M0 {top:.1f} V{beam + 60:.1f} Q{s.w * .25:.0f} {beam + 30:.1f} {s.w * .5:.0f} {beam + 56:.1f} T{s.w} {beam + 50:.1f} V{top:.1f} Z', fill='#c6d9c0')
    s.rect(0, top, s.w, y - top, WATER_BLUE)
    s.rect(0, y, s.w, s.h - y, SAND)
    for px in (x, right)[:1 + second]:
        s.poly([(px - half, beam - 26), (px + half, beam - 26), (px + half + 8, y + 6), (px - half - 8, y + 6)], STONE, STONE_EDGE, 2.6)
        for i in range(1, 6):
            s.line(px - half - i, beam + (y - beam) * i / 6, px + half + i, beam + (y - beam) * i / 6, STONE_EDGE, 1.5)
    s.rect(x - half - 30, top, width + 2 * half + 60, y - top, WATER_BLUE, opacity=.45)
    s.line(0, top, s.w, top, '#4f8ea0', 3)
    end = right + half + 24 if second else s.w
    s.rect(x - half - 24, beam - 20, end - x + half + 24, 20, WOOD, INK, 2.6)                       # its lower edge is exactly at 350 cm
    step = 26
    for i in range(int((end - x + half + 24) / step)):
        s.rect(x - half - 24 + i * step, beam - 34, step, 14, LIGHT if i % 2 else WOOD, INK, 1.6)
    if pole:
        p = x - 20
        s.rect(p - 9, beam + 6, 18, y - beam - 6, '#fff', INK, 2)
        for cm in range(0, BEAM - 9, 10):
            if (cm // 10) % 2 == 0:
                s.rect(p - 8, level(cm + 10), 16, 10 * unit, RUST)
            if cm % every == 0:
                s.line(p - 9, level(cm), p + 18, level(cm), INK, 2.4)
                if labels and cm:
                    s.text(p + 22, level(cm) + size * .36, labels(cm), at='start', size=size, bold=True)
    return SimpleNamespace(level=level, top=top, beam=beam, gap=BEAM - water, left=x + half + 8, right=right - half - 8 if second else s.w)


def mast_boat(x, y, unit=.7, mast=108, pole=0, colour='#cf4a3c', lantern=None, look=1):
    """A small boat on the water line y. Its mast ends exactly mast cm above the water, and a pole for a lantern adds pole cm. unit is the same as in under. The hull is 190 cm long."""
    lantern = bool(pole) if lantern is None else lantern
    u, top, high = unit, mast * unit, (mast + pole) * unit
    g = f'<path d="M0 0 V{-top:.2f}" stroke="{DARK}" stroke-width="7"/><path d="M5 {-top + 3:.1f} L{34 + top * .1:.1f} {-top + 13:.1f} L5 {-top + 23:.1f} Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>' if not pole else f'<path d="M0 0 V{-top:.2f}" stroke="{DARK}" stroke-width="7"/>'
    if pole:
        g += f'<path d="M0 {-top:.2f} V{-high:.2f}" stroke="{RUST}" stroke-width="4.4"/><path d="M-8 {-top:.2f} H8" stroke="{INK}" stroke-width="3"/>'
    if lantern:
        g += f'<path d="M0 {-high + 1:.2f} H13 v6" fill="none" stroke="{INK}" stroke-width="2.2"/><rect x="7" y="{-high + 7:.2f}" width="12" height="15" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>'
    g += f'<path d="M{-95 * u:.1f} {-24 * u:.1f} Q0 {-8 * u:.1f} {98 * u:.1f} {-28 * u:.1f} Q{88 * u:.1f} {18 * u:.1f} {60 * u:.1f} {22 * u:.1f} H{-62 * u:.1f} Q{-88 * u:.1f} {18 * u:.1f} {-95 * u:.1f} {-24 * u:.1f} Z" fill="{colour}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
    g += f'<path d="M{-91 * u:.1f} {-10 * u:.1f} Q0 {6 * u:.1f} {93 * u:.1f} {-13 * u:.1f}" fill="none" stroke="#fff" stroke-width="2.6" opacity=".7"/>'
    return f'<g transform="translate({x:.1f} {y:.2f}) scale({look} 1)">{g}</g>'


# ---- the houses on the bridge
def house(x, y, k=1.0, door='#4f8a5b', number='', wall='#fdf6e6', roof='#cf4a3c', size=22):
    """One of the little houses, narrow and high, 92 x 150 times k. number: the text over the door, such as num(2.3). The middle of the door is at (x, y)."""
    g = (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="2.8" stroke-linejoin="round"><rect x="20" y="-148" width="14" height="34" fill="#b98f7a"/><rect x="-40" y="-104" width="80" height="104" fill="{wall}"/>'
         f'<path d="M-50 -100 L0 -146 L50 -100 Z" fill="{roof}"/><rect x="-17" y="-56" width="34" height="56" rx="3" fill="{door}"/><circle cx="10" cy="-27" r="2.6" fill="{GOLD}" stroke-width="1.4"/><circle cy="-116" r="8" fill="#cfe8f1"/></g>')
    if number != '':
        w = (len(str(number)) * .58 + .6) * size
        g += f'<rect x="{x - w / 2:.1f}" y="{y - 82 * k - size * .68:.1f}" width="{w:.1f}" height="{size * 1.36:.1f}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/><text x="{x:.1f}" y="{y - 82 * k + size * .36:.1f}" font-size="{size}" font-weight="600" text-anchor="middle" fill="{INK}">{number}</text>'
    return g


def toll_house(x, y, k=1.0, bar='down'):
    """Gunda's house at pier 0: a blue roof, a counter window with the sign of the shell, and a striped bar at the right. 150 x 150 times k, and the bar goes 96 k farther. bar: 'down', 'up' or None."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="2.8" stroke-linejoin="round">'
    if bar:
        g += f'<g transform="translate(74 -46) rotate({0 if bar == "down" else -66})"><rect x="0" y="-5" width="98" height="10" rx="4" fill="#fff" stroke="{INK}"/>' + ''.join(f'<path d="M{a} -5 h13 l-6 10 h-13 Z" fill="{RUST}" stroke="none"/>' for a in (16, 42, 68)) + f'</g><rect x="68" y="-56" width="12" height="56" fill="{STONE}" stroke="{STONE_EDGE}"/>'
    g += (f'<rect x="-62" y="-92" width="124" height="92" fill="#f3e4c8"/><path d="M-76 -88 L-44 -138 H44 L76 -88 Z" fill="#3f78b5"/><rect x="-50" y="-62" width="30" height="62" rx="3" fill="{WOOD}"/><circle cx="-26" cy="-30" r="2.4" fill="{GOLD}" stroke-width="1.2"/>'
          f'<rect x="-8" y="-66" width="60" height="38" fill="#5a4632"/><rect x="-14" y="-29" width="72" height="8" rx="2" fill="{WOOD}"/><path d="M-10 -66 H54 L60 -54 H-16 Z" fill="{CREAM}"/><path d="M6 -66 L3 -54 M22 -66 V-54 M38 -66 L41 -54" stroke="{COPPER}" stroke-width="5"/></g>')
    return g + f'<circle cx="{x:.1f}" cy="{y - 112 * k:.1f}" r="{19 * k:.1f}" fill="{CREAM}" stroke="{DARK}" stroke-width="{2.4 * k:.1f}"/>' + lane.shell(x, y - 111 * k, .86 * k)


# ---- the guests. The feet stand at (x, y), as for kit.person
GUESTS = dict(
    gunda=dict(h=132, hip=-30, wide=(18, 23), coat='#4c7f86', legs='#3b3a46', hair='#a9a7a3', skin='#f0c6a2'),       # broad: a grey plait, a blue cap, a money bag, green fingertips
    ivo=dict(h=152, hip=-66, wide=(7, 9), coat='#efe3c6', legs='#6a5a48', hair='#8b7355', skin=kit.SKIN),           # thin and long: sawdust in his eyebrows, a folding rule in his boot
    thomas=dict(h=138, hip=-44, wide=(11, 15), coat='#b8442f', legs='#3b3a46', hair='#8d8a86', skin='#a86f4a'),     # the postman: a red coat, a black cap, a bag with a letter
    hilda=dict(h=106, hip=-14, wide=(10, 20), coat='#4f7f57', legs='#3b3a36', hair='#5a3a22', skin='#eabf98'),       # small: a red headscarf, an apron and a ladle
    jette=dict(h=162, hip=-52, wide=(9, 12), coat='#f0a93c', legs='#3f6ea5', hair='#e2bd62', skin=kit.SKIN),        # tall: a plaster on each thumb, a piece of blue glass
    arthur=dict(h=134, hip=-50, wide=(11, 14), coat='#8b6bb0', legs='#57504a', hair='#6b3f22', skin=kit.SKIN),      # the wanderer: a wide hat with a feather, and a coin in the air
    lotta=dict(h=128, hip=-16, wide=(17, 20), coat='#c9567c', legs='#3b3a36', hair='#fbf9f2', skin='#d9a27a'),       # old and strong: white hair, bare arms, and she sings
    kasper=dict(h=136, hip=-46, wide=(13, 19), coat='#fbf7ec', legs='#4a4a55', hair='#26211f', skin='#eab08c'),      # the trader: a green waistcoat, a bowler hat and an open mouth
    henry=dict(h=146, hip=-20, wide=(11, 17), coat='#2b3566', legs='#3b3a36', hair='#f1efe8', skin=kit.SKIN),       # the astronomer: stars on his coat, and a telescope
)
ARMS = dict(gunda=-30, hilda=24, arthur=52, lotta=8, kasper=-28, henry=28)      # the angle of the front arm, if the writer gives none


def hand(name, x, y, k=1.0, look=1, arm=None):
    """Where the hand of this guest is, so that the guest can hold a coin, a ticket or a label. arm as in guest."""
    a, shoulder = radians(ARMS.get(name, -62) if arm is None else arm), -GUESTS[name]['h'] + 42
    if name == 'jette' and arm is None:
        return x + k * look * 27, y + k * (shoulder - 13)
    return x + k * look * (7 + 42 * cos(a)), y + k * (shoulder - 42 * sin(a))


def guest(name, x, y, k=1.0, look=1, arm=None, holds=True):
    """One of the nine guests, each with the thing that belongs to this person. A guest looks the same in each chapter. Sorrel is kit.person('sorrel', ...).
    look is 1 (right) or -1 (left); arm is the angle of the front arm in degrees, 0 = forward. holds=False: the hand is empty, so Hilda has no ladle, Jette no glass, Arthur no coin and Henry no telescope, and Lotta does not sing."""
    C = GUESTS[name]
    h, coat, skin, hair, hip, (top, low) = C['h'], C['coat'], C['skin'], C['hair'], C['hip'], C['wide']
    hy, sh = -h + 17, -h + 36
    a = radians(ARMS.get(name, -62) if arm is None else arm)
    ax, ay = hand(name, 0, 0, 1, 1, arm)
    bent = name == 'jette' and arm is None
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})" stroke-linecap="round" stroke-linejoin="round">'
    # legs and coat
    if name == 'thomas':                                            # the strap and the bag at his back
        g += f'<path d="M-30 {sh + 36} H-8 V{sh + 74} H-30 Q-38 {sh + 74} -38 {sh + 66} V{sh + 42} Q-38 {sh + 36} -30 {sh + 36} Z" fill="#8a5a2b" stroke="{INK}" stroke-width="2"/>'
        g += f'<path d="M-35 {sh + 42} L-33 {sh + 22} L-10 {sh + 26} L-12 {sh + 42} Z" fill="#fff" stroke="{INK}" stroke-width="1.8"/><path d="M-33 {sh + 22} L-23 {sh + 35} L-10 {sh + 26}" fill="none" stroke="{INK}" stroke-width="1.6"/><path d="M-39 {sh + 40} H-7 V{sh + 54} Q-23 {sh + 62} -39 {sh + 54} Z" fill="#a8713a" stroke="{INK}" stroke-width="2"/><circle cx="-23" cy="{sh + 56}" r="2.8" fill="{GOLD}"/>'
    spread = 9 if name in ('gunda', 'kasper', 'lotta') else 6 if name == 'ivo' else 7
    for dx in (-spread, spread):
        g += f'<path d="M{dx} {hip - 4} V-5" stroke="{C["legs"]}" stroke-width="{8 if name == "ivo" else 10}"/><path d="M{dx} -4 h7" stroke="{INK}" stroke-width="8"/>'
        if name == 'ivo':
            g += f'<path d="M{dx} -30 V-5" stroke="#5f4330" stroke-width="10"/><path d="M{dx} -4 h8" stroke="#3a2a1e" stroke-width="9"/>'
    if name == 'ivo':                                               # the folding rule in the boot, half open
        g += f'<path d="M12 -30 L18 -56 L32 -44" fill="none" stroke="{INK}" stroke-width="8"/><path d="M12 -30 L18 -56 L32 -44" fill="none" stroke="{GOLD}" stroke-width="5"/><path d="M13 -37 l4 1 M14.5 -44 l4 1 M22 -54 l-2.4 3.4 M27 -50 l-2.4 3.4" stroke="{INK}" stroke-width="1.4"/><path d="M-1 -31 H12" stroke="#7a5a3c" stroke-width="5"/>'
    g += f'<path d="M{-top} {sh} L{top} {sh} L{low} {hip} L{-low} {hip} Z" fill="{coat}" stroke="{coat}" stroke-width="6"/>'
    if name == 'gunda':
        g += f'<path d="M3 {sh - 2} V{hip + 2}" stroke="#2f5359" stroke-width="2"/>' + ''.join(f'<circle cx="9" cy="{sh + d}" r="2.4" fill="{GOLD}"/>' for d in (10, 22, 34))
        g += f'<path d="M-17 {sh} L14 {sh + 43}" stroke="#7a4a2b" stroke-width="4.4"/><rect x="2" y="{sh + 40}" width="25" height="21" rx="5" fill="#a8713a" stroke="{INK}" stroke-width="2"/><path d="M2 {sh + 47} H27" stroke="{INK}" stroke-width="1.8"/>'
    elif name == 'ivo':
        g += f'<path d="M-7 {sh + 12} H9 L10 {hip + 16} H-10 Z" fill="#9a6b3d" stroke="#6b4423" stroke-width="2.2"/><path d="M-6 {sh + 12} L-7 {sh - 2} M8 {sh + 12} L7 {sh - 2}" stroke="#6b4423" stroke-width="3"/><g fill="{GOLD}"><circle cx="-2" cy="{sh + 24}" r="1.5"/><circle cx="4" cy="{sh + 31}" r="1.5"/><circle cx="0" cy="{sh + 40}" r="1.5"/></g>'
    elif name == 'thomas':
        g += f'<path d="M2 {sh - 2} V{hip + 2}" stroke="#7d2a1b" stroke-width="2"/>' + ''.join(f'<circle cx="8" cy="{sh + d}" r="2.2" fill="{GOLD}"/>' for d in (10, 22, 34, 46)) + f'<path d="M11 {sh - 1} L-16 {sh + 38}" stroke="#6b4423" stroke-width="4.6"/>'
    elif name == 'hilda':
        g += f'<path d="M-6 {sh + 12} H12 L21 {hip + 2} H-10 Z" fill="#fff8e8" stroke="#b9ab8a" stroke-width="1.8"/><path d="M-5 {sh + 12} L-7 {sh - 2} M11 {sh + 12} L9 {sh - 2}" stroke="#fff8e8" stroke-width="3.4"/><path d="M0 {sh + 33} h12 v8 q-6 5 -12 0 Z" fill="none" stroke="#b9ab8a" stroke-width="1.8"/>'
    elif name == 'jette':
        g += f'<path d="M-8 {sh + 18} H10 L13 {hip + 2} H-13 Z" fill="{C["legs"]}" stroke="{C["legs"]}" stroke-width="4"/><path d="M-7 {sh + 18} V{sh - 2} M9 {sh + 18} V{sh - 2}" stroke="{C["legs"]}" stroke-width="4"/><circle cx="-7" cy="{sh + 18}" r="2" fill="{GOLD}"/><circle cx="9" cy="{sh + 18}" r="2" fill="{GOLD}"/><rect x="-3" y="{sh + 25}" width="12" height="10" rx="2" fill="none" stroke="#bcd2ea" stroke-width="1.8"/>'
    elif name == 'arthur':
        g += f'<path d="M-14 {hip - 12} H15" stroke="{DARK}" stroke-width="5"/><rect x="-10" y="{hip + 1 - 32}" width="10" height="10" fill="{GOLD}" stroke="{INK}" stroke-width="1.4" transform="rotate(8 -5 {hip - 26})"/><path d="M-13 {sh - 3} Q0 {sh + 12} 13 {sh - 3} L14 {sh + 7} Q0 {sh + 20} -14 {sh + 7} Z" fill="#e0703a" stroke="#8f3d17" stroke-width="1.8"/>'
    elif name == 'lotta':
        g += f'<path d="M-20 {sh + 40} H20 L22 {hip + 2} H-22 Z" fill="#3a5f8f" stroke="#3a5f8f" stroke-width="5"/><path d="M-20 {sh + 38} H20" stroke="{GOLD}" stroke-width="5"/>'
    elif name == 'kasper':
        g += f'<path d="M-15 {sh - 2} H-1 L6 {sh + 17} L12 {sh - 2} H15 L21 {hip + 2} H10 L6 {hip - 5} L2 {hip + 2} H-21 Z" fill="#2f8f4e" stroke="#1d5b30" stroke-width="2.4"/>' + ''.join(f'<circle cx="7" cy="{sh + d}" r="2.4" fill="{GOLD}"/>' for d in (22, 32, 42)) + f'<path d="M5 {sh - 1} l-7 -5 v11 Z M5 {sh - 1} l7 -5 v11 Z" fill="{RUST}" stroke="{INK}" stroke-width="1.4"/>'
    elif name == 'henry':
        g += ''.join(_star(u, sh + v, r) for u, v, r in ((-6, 16, 5.4), (6, 34, 4.4), (-9, 50, 4.4), (8, 62, 5.4), (-4, 76, 4)))
    # the arm
    if name == 'lotta':
        g += f'<path d="M10 {sh + 6} L{ax:.1f} {ay:.1f}" stroke="{kit.PAPER}" stroke-width="17"/><path d="M10 {sh + 6} L{ax:.1f} {ay:.1f}" stroke="{skin}" stroke-width="13"/><circle cx="{7 + 15 * cos(a) - 3 * sin(a):.1f}" cy="{sh + 6 - 15 * sin(a) - 3 * cos(a):.1f}" r="8.6" fill="{skin}"/><path d="M9 {sh + 5} l{5 * cos(a):.1f} {-5 * sin(a):.1f}" stroke="{coat}" stroke-width="17"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="7" fill="{skin}"/>'
    else:
        d = f'M7 {sh + 6} L30 {sh + 22} L{ax:.1f} {ay:.1f}' if bent else f'M7 {sh + 6} L{ax:.1f} {ay:.1f}'
        rim = '#a89b7c' if name in ('kasper', 'ivo') else kit.PAPER
        g += f'<path d="{d}" fill="none" stroke="{rim}" stroke-width="{13 if name == "gunda" else 11}"/><path d="{d}" fill="none" stroke="{coat}" stroke-width="{10 if name == "gunda" else 8}"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="{6 if name == "gunda" else 5}" fill="{skin}"/>'
    turn = 90 if bent else a * 180 / pi
    fist = f'<g transform="translate({ax:.1f} {ay:.1f}) rotate({-turn:.1f})">'
    if name == 'gunda':                                             # copper has made her fingertips green
        g += fist + ''.join(f'<path d="M4 {d} L{11 - abs(e)} {d + e}" stroke="{skin}" stroke-width="4.4"/><path d="M{11 - abs(e)} {d + e} l3.4 {e * .4:.1f}" stroke="#2f8a55" stroke-width="5"/>' for d, e in ((-4, -3), (0, 0), (4, 3))) + '</g>'
    elif name == 'hilda' and holds:
        g += f'<path d="M{ax:.1f} {ay + 7:.1f} V{ay - 40:.1f} q0 -7 7 -7" fill="none" stroke="{INK}" stroke-width="6"/><path d="M{ax:.1f} {ay + 7:.1f} V{ay - 40:.1f} q0 -7 7 -7" fill="none" stroke="#c3d0d6" stroke-width="3"/><path d="M{ax - 12:.1f} {ay + 7:.1f} h24 q-1 15 -12 15 q-11 0 -12 -15 Z" fill="#c3d0d6" stroke="{INK}" stroke-width="2.2"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5" fill="{skin}"/>'
    elif name == 'arthur' and holds:
        g += f'<path d="M{ax - 9:.1f} {ay - 12:.1f} v-11 M{ax + 9:.1f} {ay - 12:.1f} v-11" stroke="{INK}" stroke-width="2.2"/><ellipse cx="{ax:.1f}" cy="{ay - 37:.1f}" rx="11" ry="11" fill="{GOLD}" stroke="{INK}" stroke-width="2.2"/>' + _star(ax, ay - 37, 7).replace(GOLD, '#a9782a')
    elif name == 'henry' and holds:
        g += fist + f'<path d="M-14 -5 H10 V5 H-14 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2"/><path d="M10 -7 H38 V7 H10 Z" fill="#8a4f2a" stroke="{INK}" stroke-width="2"/><path d="M38 -9 h6 v18 h-6 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2"/><path d="M-2 5 v4" stroke="{skin}" stroke-width="7"/></g>'
    # the head
    if name == 'gunda':
        g += f'<path d="M-13 {hy + 4} Q-27 {hy + 22} -22 {hy + 58}" fill="none" stroke="#6f6c68" stroke-width="12"/><path d="M-13 {hy + 4} Q-27 {hy + 22} -22 {hy + 58}" fill="none" stroke="{hair}" stroke-width="9"/><path d="M-22 {hy + 17} l8 4 M-27 {hy + 28} l9 3 M-28 {hy + 39} l9 2" stroke="#6f6c68" stroke-width="2"/><path d="M-27 {hy + 50} h10" stroke="#2f66ad" stroke-width="5"/>'
    elif name == 'jette':
        g += f'<circle cx="-7" cy="{hy - 19}" r="9" fill="{hair}" stroke="#a5822f" stroke-width="1.6"/>'
    elif name == 'hilda':
        g += f'<path d="M-12 {hy + 8} L-25 {hy + 18} L-22 {hy + 4} Z M-12 {hy + 8} L-15 {hy + 24} L-6 {hy + 12} Z" fill="#cf3a2c" stroke="#86271c" stroke-width="1.6"/>'
    g += f'<circle cx="0" cy="{hy}" r="15.5" fill="{skin}"/>'
    eyes, smile = True, name not in ('kasper', 'lotta', 'thomas', 'arthur')
    if name == 'gunda':
        g += f'<path d="M-15.5 {hy + 5} Q-19 {hy - 8} -12 {hy - 10} L-4 {hy - 8} Q-9 {hy} -10 {hy + 6} Z" fill="{hair}"/><path d="M-17 {hy - 7} C-19 {hy - 25} 15 {hy - 26} 15 {hy - 8} Z" fill="#2f66ad" stroke="{INK}" stroke-width="1.6"/><path d="M-14 {hy - 8} H24" stroke="#173a68" stroke-width="5"/><circle cx="5" cy="{hy - 15}" r="3.6" fill="{COPPER}" stroke="{INK}" stroke-width="1"/>'
    elif name == 'ivo':
        g += f'<path d="M-15.5 {hy + 5} C-20 {hy - 10} -14 {hy - 15} -7 {hy - 15} C-4 {hy - 21} 6 {hy - 20} 9 {hy - 13} C0 {hy - 12} -7 {hy - 9} -9 {hy + 2} Z" fill="{hair}"/><path d="M0 {hy - 6} l7 -2.4 M10 {hy - 7.6} l7 1.4" stroke="#9a7320" stroke-width="7"/><path d="M0 {hy - 6} l7 -2.4 M10 {hy - 7.6} l7 1.4" stroke="#f6dd8e" stroke-width="4.6"/><g fill="#f6dd8e" stroke="#9a7320" stroke-width=".8"><circle cx="-8" cy="{hy - 14}" r="2"/><circle cx="0" cy="{hy - 17}" r="1.8"/><circle cx="-13" cy="{hy - 6}" r="1.8"/></g><path d="M15 {hy + 1} l4 4 l-4 1" fill="{skin}" stroke="#b98a68" stroke-width="1.4"/>'
    elif name == 'thomas':
        g += f'<path d="M-15.5 {hy + 5} Q-19 {hy - 8} -12 {hy - 10} L-5 {hy - 8} Q-9 {hy} -10 {hy + 5} Z" fill="{hair}"/><path d="M-17 {hy - 7} L-18 {hy - 20} Q0 {hy - 27} 16 {hy - 20} L15 {hy - 7} Z" fill="#2b2b33" stroke="{INK}" stroke-width="1.4"/><path d="M-16 {hy - 10} H15" stroke="{GOLD}" stroke-width="3.4"/><path d="M2 {hy - 7} H24" stroke="#2b2b33" stroke-width="5"/><path d="M1 {hy - 17} a4 4 0 1 0 5 3 l6 -4 v6 l-5 -2" fill="{GOLD}"/>'
        g += f'<path d="M7 {hy + 4} C2 {hy + 3} -2 {hy + 6} -4 {hy + 11} C2 {hy + 12} 6 {hy + 10} 8 {hy + 7} C11 {hy + 10} 15 {hy + 12} 20 {hy + 10} C18 {hy + 5} 12 {hy + 3} 7 {hy + 4} Z" fill="#dcd9d2" stroke="#7d7870" stroke-width="1.3"/>'
    elif name == 'hilda':
        g += f'<path d="M-15 {hy + 9} C-23 {hy - 20} 8 {hy - 26} 16 {hy - 7} C6 {hy - 9} -4 {hy - 4} -6 {hy + 9} C-8 {hy + 14} -13 {hy + 14} -15 {hy + 9} Z" fill="#cf3a2c" stroke="#86271c" stroke-width="1.6"/><path d="M2 {hy - 8} q7 -2 12 2" stroke="{hair}" stroke-width="3.4" fill="none"/><circle cx="13" cy="{hy + 5}" r="2.6" fill="#e58f7a" opacity=".8"/>'
    elif name == 'jette':
        g += f'<path d="M-15.5 {hy + 4} C-20 {hy - 18} 8 {hy - 24} 15 {hy - 6} C6 {hy - 7} -4 {hy - 9} -9 {hy + 2} Z" fill="{hair}" stroke="#a5822f" stroke-width="1.2"/><path d="M-13 {hy - 13} Q-4 {hy - 20} 7 {hy - 15}" fill="none" stroke="#c2410c" stroke-width="3.4"/>'
    elif name == 'arthur':
        g += f'<path d="M-15 {hy + 5} Q-19 {hy - 6} -12 {hy - 8} H-5 Q-9 {hy} -9 {hy + 4} L2 {hy + 10} Q9 {hy + 5} 14 {hy + 7} Q12 {hy + 21} 5 {hy + 25} Q-8 {hy + 18} -15 {hy + 5} Z" fill="{hair}"/><path d="M5 {hy + 11} q4 2 7 0" fill="none" stroke="#fff" stroke-width="2"/>'
        g += f'<path d="M-9 {hy - 18} Q-30 {hy - 34} -30 {hy - 20} Q-22 {hy - 14} -9 {hy - 12} Z" fill="#4f9a6a" stroke="#256b40" stroke-width="1.6"/><path d="M-13 {hy - 8} L-9 {hy - 26} Q0 {hy - 31} 9 {hy - 25} L13 {hy - 8} Z" fill="#a8713a" stroke="{INK}" stroke-width="1.6"/><path d="M-12 {hy - 12} H12" stroke="#4f9a6a" stroke-width="4"/><path d="M-25 {hy - 5} Q0 {hy - 13} 26 {hy - 6}" fill="none" stroke="{INK}" stroke-width="6.6"/><path d="M-25 {hy - 5} Q0 {hy - 13} 26 {hy - 6}" fill="none" stroke="#a8713a" stroke-width="4"/>'
    elif name == 'lotta':
        g += f'<path d="M-15 {hy + 9} C-26 {hy + 4} -23 {hy - 11} -15 {hy - 12} C-13 {hy - 24} 6 {hy - 25} 13 {hy - 10} C4 {hy - 8} -5 {hy - 8} -8 {hy + 3} Z" fill="{hair}" stroke="#a9a394" stroke-width="1.7"/><circle cx="-9" cy="{hy + 7}" r="3.4" fill="none" stroke="{GOLD}" stroke-width="2.4"/><path d="M14 {hy + 3} h.1" stroke="#e58f7a" stroke-width="5"/>'
        g += f'<ellipse cx="8" cy="{hy + 8}" rx="3.8" ry="4.4" fill="#7d2a1b"/>' if holds else f'<path d="M4 {hy + 6} q4 3.5 7 0" fill="none" stroke="{INK}" stroke-width="1.6"/>'
        if holds:
            g += ''.join(f'<g transform="translate({u} {hy + v}) scale({r * look} {r})" stroke="{INK}" fill="{INK}"><ellipse rx="4.4" ry="3.3" transform="rotate(-20)"/><path d="M4 -1 V-17 q7 2 7 9" fill="none" stroke-width="2.4"/></g>' for u, v, r in ((29, 2, 1), (46, -15, 1.15)))
    elif name == 'kasper':
        g += f'<path d="M-15.5 {hy + 5} Q-19 {hy - 8} -12 {hy - 10} L-5 {hy - 8} Q-9 {hy} -10 {hy + 7} Z" fill="{hair}"/><ellipse cx="9" cy="{hy + 9}" rx="5" ry="5.4" fill="#7d2a1b" stroke="{INK}" stroke-width="1.2"/><path d="M5.6 {hy + 6.4} h7" stroke="#fff" stroke-width="2"/><path d="M8 {hy + 2.4} C3 {hy + 1} 0 {hy + 5} -4 {hy + 2} M8 {hy + 2.4} C13 {hy + 1} 16 {hy + 5} 21 {hy + 1}" fill="none" stroke="{hair}" stroke-width="3.4"/>'
        g += f'<path d="M-14 {hy - 8} C-15 {hy - 30} 14 {hy - 31} 14 {hy - 8} Z" fill="#4a4148" stroke="{INK}" stroke-width="1.5"/><path d="M-13 {hy - 11} H13" stroke="{RUST}" stroke-width="4"/><path d="M-20 {hy - 7} H21" stroke="#4a4148" stroke-width="5"/><path d="M24 {hy + 5} l9 -4 M25 {hy + 10} h10 M24 {hy + 15} l9 4" stroke="{RUST}" stroke-width="2.8"/>'
    elif name == 'henry':
        g += f'<path d="M-12 {hy + 9} C-27 {hy + 7} -25 {hy - 9} -15 {hy - 9} C-14 {hy - 2} -9 {hy + 2} -12 {hy + 9} Z" fill="{hair}" stroke="#a9a394" stroke-width="1.5"/><path d="M-11 {hy + 6} Q-2 {hy + 10} 5 {hy + 7} Q11 {hy + 9} 14 {hy + 6} Q14 {hy + 30} 3 {hy + 40} Q-9 {hy + 26} -11 {hy + 6} Z" fill="{hair}" stroke="#a9a394" stroke-width="1.5"/><path d="M6 {hy + 12} q3 2 5 0" stroke="{INK}" stroke-width="1.5" fill="none"/><path d="M-6 {hy - 12} q4 -2 8 -1" stroke="#fff" stroke-width="2.4" fill="none" opacity=".7"/>'
        smile = False
    if eyes:
        g += f'<circle cx="4" cy="{hy - 1}" r="1.8" fill="{INK}"/><circle cx="11" cy="{hy - 1}" r="1.8" fill="{INK}"/>'
    if smile:
        g += f'<path d="M4 {hy + 6} q4 3.5 7 0" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    if name == 'jette':                                             # the plaster on her thumb, and the glass before her eye
        if holds:
            g += f'<path d="M{ax - 14:.1f} {ay - 20:.1f} L{ax + 7:.1f} {ay - 24:.1f} L{ax + 11:.1f} {ay - 4:.1f} L{ax - 9:.1f} {ay:.1f} Z" fill="#4f8fe0" fill-opacity=".55" stroke="#1f4f8f" stroke-width="2.2"/><path d="M{ax - 8:.1f} {ay - 15:.1f} l6 -2" stroke="#fff" stroke-width="2.4"/>'
        g += fist + f'<circle r="5.4" fill="{skin}"/><path d="M1 -4 L9 -9" stroke="{skin}" stroke-width="5.6"/><path d="M4 -5.8 L7.4 -8" stroke="{INK}" stroke-width="8.4" stroke-linecap="butt"/><path d="M3.6 -5.6 L7.8 -8.2" stroke="#fff" stroke-width="6" stroke-linecap="butt"/></g>'
    return g + '</g>'


def _star(x, y, r):
    points = ' '.join(f'{x + (r if i % 2 == 0 else r * .42) * sin(i * pi / 5):.1f},{y - (r if i % 2 == 0 else r * .42) * cos(i * pi / 5):.1f}' for i in range(10))
    return f'<polygon points="{points}" fill="{GOLD}"/>'


def angler(x, y, k=1.0, look=1, line=120, with_bucket=True):
    """Professor Abel on a box, with his rod and the bucket, which never has a fish in it. The line goes down to y + line, past the edge of the bridge. Its float is at (x + 124 k look, y + line)."""
    a = -12
    hx, hy_ = 7 + 42 * cos(radians(a)), -146 + 42 - 42 * sin(radians(a))
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})" stroke-linecap="round" stroke-linejoin="round"><path d="M{hx - 14:.1f} {hy_ + 8:.1f} L124 {hy_ - 44:.1f}" stroke="{INK}" stroke-width="5.4"/><path d="M{hx - 14:.1f} {hy_ + 8:.1f} L124 {hy_ - 44:.1f}" stroke="#c99a4e" stroke-width="3"/>'
    g += f'<path d="M124 {hy_ - 44:.1f} V{line / k:.1f}" stroke="{INK}" stroke-width="1.5"/><circle cx="124" cy="{line / k:.1f}" r="6" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M118 {line / k:.1f} a6 6 0 0 1 12 0 Z" fill="{RUST}" stroke="{INK}" stroke-width="1.6"/>'
    g += kit.person('abel', 0, 0, 1, 1, a)
    g += f'<rect x="-25" y="-27" width="46" height="27" rx="2" fill="{WOOD}" stroke="{DARK}" stroke-width="2.4"/><path d="M-25 -14 H21" stroke="{DARK}" stroke-width="2"/><path d="M-14 -30 H30 Q36 -30 36 -24 V-4 h8" fill="none" stroke="{INK}" stroke-width="10"/><path d="M-15 -32 H26" stroke="#6b5b8c" stroke-width="12"/></g>'
    return (bucket(x - 48 * k * look, y, .8 * k) if with_bucket else '') + g
