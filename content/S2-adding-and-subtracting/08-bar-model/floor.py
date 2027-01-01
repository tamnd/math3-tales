# ruff: noqa: E501  (the drawings are long lines of SVG, as in the figs.py of each tale)
"""The sailmaker's room of S2 chapter 8: the floor with its paper, hands, buttons, thread, spoons and a story cloud.

A strip itself comes from lane.strips, so a number has one picture in the whole volume. Here are only the things that lie or stand beside it.
"""
from math import cos, pi, sin
from random import Random

from lane import BLUE, CREAM, DARK, GOLD, INK, STRIP, WOOD, room
from sheet import Sheet

SLEEVE = dict(oliver='#2f6f8f', alice='#d9a41c', abel='#6b5b8c', nell='#2f6b5e')
SKIN = '#f0cba8'
WHITE_BUTTON, BLUE_BUTTON, BROWN_BUTTON = ('#fffdf7', '#8b7d63'), ('#6fa3da', '#234f86'), ('#c08a52', '#5b3a1c')


def studio(high, horizon=130, window=None, sail=None, scraps=()):
    """A sheet with Nell's room. sail: the x of a sail that hangs at the wall. scraps: places of small pieces of paper on the floor."""
    s = Sheet(700, high)
    room(s, horizon, window=window)
    if sail is not None:
        s.path(f'M{sail - 78} 10 Q{sail} 22 {sail + 78} 10 L{sail + 62} {horizon - 18} Q{sail} {horizon - 34} {sail - 62} {horizon - 18} Z', CREAM, INK, 2)
        s.path(f'M{sail - 28} 16 L{sail - 22} {horizon - 27} M{sail + 28} 16 L{sail + 22} {horizon - 27}', stroke='#b9aa88', width=2, opacity=0, extra='stroke-dasharray="6 5"')
    for i, (x, y) in enumerate(scraps):
        scrap(s, x, y, i % 4, 23 * i % 50 - 25)
    return s


def paper_sheet(high, colour='#f6eedd'):
    """A quiet ground for a picture of strips alone."""
    s = Sheet(700, high)
    s.rect(0, 0, 700, high, colour)
    return s


def scrap(s, x, y, paper=0, turn=0):
    s.add(f'<g transform="translate({x} {y}) rotate({turn})"><path d="M-13 -5 L12 -6 L9 -1 L13 5 L-12 6 L-9 1 Z" fill="{STRIP[paper]}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/></g>')


def hand(s, x, y, who, turn=0, k=1.0):
    """A hand from above that holds something down; the tips of the fingers are at (x, y), and the arm comes from below. turn is in degrees, with the clock."""
    fingers = ''.join(f'<rect x="{a - 5}" y="{b}" width="10" height="{34 - b}" rx="5"/>' for a, b in ((-15, 7), (-5, 1), (5, 0), (15, 5)))
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M-17 62 L-21 130 H21 L17 62 Z" fill="{SLEEVE[who]}" stroke="{INK}" stroke-width="2"/>'
          f'<g fill="{SKIN}" stroke="{INK}" stroke-width="1.6"><rect x="-27" y="20" width="12" height="38" rx="6" transform="rotate(-34 -16 56)"/>{fingers}<path d="M-20.500 26 V46 Q-20 66 0 66 Q20 66 20.500 46 V26" stroke-linejoin="round"/></g><rect x="-19.400" y="22" width="38.800" height="12" fill="{SKIN}"/></g>')


def button(x, y, r=9, colours=WHITE_BUTTON):
    fill, edge = colours
    g = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="{max(1, r * .16):.1f}"/>'
    return g + ''.join(f'<circle cx="{x + a * r * .3:.1f}" cy="{y + b * r * .3:.1f}" r="{r * .14:.1f}" fill="{edge}"/>' for a in (-1, 1) for b in (-1, 1))


def rows(s, x, y, n, step=34, r=12, colours=BROWN_BUTTON):
    """n buttons in rows of ten, the first one with its middle at (x, y)."""
    for i in range(n):
        s.add(button(x + step * (i % 10), y + step * (i // 10), r, colours))


def cupboard(s, x, y, k=1.0):
    """A cupboard on high feet, 150 wide and 190 high times k; (x, y) is the left foot."""
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.2"><path d="M4 0 H146 V-28 H4 Z" fill="#4a3322" stroke="none"/><path d="M4 0 V-28 H16 V0 Z M134 0 V-28 H146 V0 Z" fill="{DARK}"/><rect x="0" y="-190" width="150" height="164" rx="3" fill="{WOOD}"/>'
          f'<rect x="9" y="-180" width="62" height="144" fill="#d0a46c"/><rect x="79" y="-180" width="62" height="144" fill="#d0a46c"/><circle cx="62" cy="-106" r="4" fill="{GOLD}"/><circle cx="88" cy="-106" r="4" fill="{GOLD}"/></g>')


def jar(s, x, y, full, colours, w=116, h=140, r=8.2, seed=1):
    """A glass jar that stands at (x, y) and is filled with buttons; full: from 0 to 1."""
    s.path(f'M{x - w / 2} {y - h} V{y - 12} q0 12 12 12 H{x + w / 2 - 12} q12 0 12 -12 V{y - h} Z', '#eaf4f6', None, opacity=.92)
    rnd, row, top = Random(seed), 0, y - 11 - full * (h - 30)
    while (yy := y - 11 - row * r * 1.55) > top:
        for i in range(int((w - 14) / (r * 1.9))):
            s.add(button(x - w / 2 + 14 + i * r * 1.9 + (row % 2) * r * .9 + rnd.uniform(-1, 1), yy + rnd.uniform(-1, 1), r, colours))
        row += 1
    s.path(f'M{x - w / 2} {y - h} V{y - 12} q0 12 12 12 H{x + w / 2 - 12} q12 0 12 -12 V{y - h}', stroke=INK, width=2.6, opacity=0)
    s.rect(x - w / 2 - 6, y - h - 6, w + 12, 11, '#d7e7ea', INK, 2.2, r=5)


def spool(x, y, k=1.0, colour=BLUE):
    """A spool with thread, 60 wide and 74 high times k; (x, y) is the middle of its base."""
    turns = ''.join(f'<path d="M-21 {-16 - 6 * i} Q0 {-9 - 6 * i} 21 {-16 - 6 * i}"/>' for i in range(8))
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2"><rect x="-22" y="-62" width="44" height="50" fill="{colour}"/><g fill="none" stroke="{CREAM}" stroke-width="1.6" stroke-opacity=".7">{turns}</g>'
            f'<rect x="-30" y="-12" width="60" height="12" rx="4" fill="{WOOD}"/><rect x="-30" y="-74" width="60" height="12" rx="4" fill="{WOOD}"/></g>')


def kite(x, y, k=1.0, turn=0):
    """A red and yellow kite, 64 wide and 84 high times k, with its middle at (x, y) and a tail with three bows."""
    bows = ''.join(f'<path d="M{a} {b} l-9 -6 v12 Z M{a} {b} l9 -6 v12 Z" fill="{c}"/>' for a, b, c in ((-9, 66, BLUE), (7, 88, GOLD), (-7, 110, BLUE)))
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M0 46 Q-16 62 -4 74 T-2 104 T-6 124" fill="none"/>{bows}'
            f'<path d="M0 -38 L32 -6 L0 46 L-32 -6 Z" fill="#cf4a3c"/><path d="M0 -38 L32 -6 H0 Z M0 46 L-32 -6 H0 Z" fill="{GOLD}"/><path d="M0 -38 V46 M-32 -6 H32" fill="none"/></g>')


def biscuit(x, y, r=13):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9a35c" stroke="{DARK}" stroke-width="2"/>' + ''.join(f'<circle cx="{x + a * r / 13:.1f}" cy="{y + b * r / 13:.1f}" r="1.8" fill="{DARK}"/>' for a, b in ((-5, -3), (4, -5), (0, 3), (6, 4), (-5, 6)))


def pie(x, y, k=1.0):
    """A small cherry pie seen from above, 25 wide times k: a wavy crust, a red middle and a lattice of dough."""
    crust = ''.join(f'<circle cx="{9.4 * cos(i * pi / 5):.1f}" cy="{9.4 * sin(i * pi / 5):.1f}" r="3.2"/>' for i in range(10))
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><g fill="{DARK}" stroke="{DARK}" stroke-width="2">{crust}</g><g fill="#e0a858">{crust}<circle r="9"/></g><circle r="7.4" fill="#b5392c"/>'
            f'<path d="M-2.700 -6.600 V6.600 M2.700 -6.600 V6.600 M-6.600 -2.700 H6.600 M-6.600 2.700 H6.600" stroke="#f0cd8c" stroke-width="2"/></g>')


def swallow(x, y, k=1.0, turn=0, fly=True):
    """A swallow with a forked tail. It flies to the right, or it sits and looks to the right; (x, y) is its middle, or its feet."""
    if fly:
        return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M18 0 Q12 -6 5 -4 Q-2 -22 -18 -26 Q-10 -14 -8 -3 L-26 -8 L-16 0 L-26 8 L-8 3 Q-10 14 -18 26 Q-2 22 5 4 Q12 6 18 0 Z" fill="#2b3a55"/><circle cx="10" cy="0" r="2.6" fill="#c65a3a"/></g>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M-3 0 V-6 M2 0 V-6" stroke="{INK}" stroke-width="1.6"/><path d="M15 -23 L9 -26 Q2 -28 0 -20 L-22 2 L-14 -2 L-16 5 Q2 -2 7 -10 Q10 -16 9 -21 Z" fill="#2b3a55"/><path d="M9 -20 Q10 -12 4 -6 Q-1 -3 -5 -3 Q4 -10 4 -19 Z" fill="#fffdf7"/><circle cx="6" cy="-22" r="1.3" fill="#fff"/></g>')


def sheep(x, y, k=1.0):
    """A sheep that stands on (x, y) and looks to the right, 50 wide times k."""
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="{r}"/>' for a, b, r in ((-14, -20, 9), (-5, -27, 9), (6, -26, 9), (13, -18, 8), (-10, -13, 8), (4, -12, 9)))
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-11 0 V-10 M-5 0 V-10 M6 0 V-10 M12 0 V-10" stroke="{INK}" stroke-width="3"/><g fill="{INK}" stroke="{INK}" stroke-width="3">{wool}</g><g fill="#fffdf7">{wool}</g>'
            f'<path d="M14 -30 Q26 -34 27 -22 Q26 -15 20 -16 Q13 -19 14 -30 Z" fill="#4a4239"/><circle cx="21" cy="-25" r="1.6" fill="#fff"/></g>')


def goat(x, y, k=1.0):
    """A goat with horns and a beard that stands on (x, y) and looks to the right, 50 wide times k."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M-14 0 V-12 M-8 0 V-12 M6 0 V-12 M12 0 V-12" stroke-width="3.2"/><path d="M-19 -26 L-24 -32" stroke-width="3.2"/>'
            f'<path d="M14 -37 Q8 -48 0 -46 M18 -38 Q14 -50 5 -51" fill="none" stroke-width="2.6"/><path d="M-18 -26 Q-6 -29 6 -26 L12 -37 L20 -38 L29 -29 L26 -24 L19 -25 L14 -10 Q-4 -7 -17 -11 Z" fill="#a9937a"/><path d="M20 -24.500 Q18 -16 22 -10 Q26 -16 25.500 -24 Z" fill="#5f4e3b" stroke-width="1.2"/><circle cx="20" cy="-32" r="1.2" fill="{INK}"/></g>')


def spoon(x, y, k=1.0, turn=0, colour='#cfd8dc'):
    """A spoon that lies along the row, 100 long times k; (x, y) is the end of its handle."""
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" fill="{colour}" stroke="{INK}" stroke-width="2"><path d="M4 -4 L64 -3 V3 L4 4 Q0 0 4 -4 Z"/><ellipse cx="81" cy="0" rx="19" ry="11.500"/><ellipse cx="82" cy="1" rx="12" ry="6.500" fill="#e6ecee" stroke="none"/></g>'


def ink(x, y, r, seed=3):
    """A splash of ink."""
    rnd, points = Random(seed), []
    for i in range(14):
        q = r * (rnd.uniform(.95, 1.35) if i % 2 else rnd.uniform(.6, .8))
        points.append(f'{x + q * cos(i * pi / 7):.1f} {y + q * sin(i * pi / 7):.1f}')
    return f'<path d="M{" L".join(points)} Z" fill="#26324f" stroke="#26324f" stroke-width="2" stroke-linejoin="round"/>'


def quill(x, y, k=1.0, turn=0):
    """A pen of feather with its tip at (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"><path d="M14 -3 C40 -26 92 -24 116 -10 C96 12 46 16 14 3 Z" fill="#fff"/><path d="M0 0 Q50 -4 100 -8" fill="none" stroke-width="2.6"/></g>'


def ink_pot(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-22 0 Q-26 -26 -11 -31 V-40 H11 V-31 Q26 -26 22 0 Z" fill="#7fa0b8"/><path d="M-21 -2 Q-23 -16 -18 -20 H18 Q23 -16 21 -2 Z" fill="#26324f" stroke="none"/><rect x="-14" y="-44" width="28" height="7" rx="2" fill="#cfd8dc"/></g>'


def pencil(x, y, k=1.0, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="1.6"><path d="M0 0 L16 -6 H92 V6 H16 Z" fill="{GOLD}"/><path d="M0 0 L16 -6 V6 Z" fill="{CREAM}"/><path d="M0 0 L6 -2.200 V2.200 Z" fill="{INK}"/><rect x="92" y="-6" width="11" height="12" rx="3" fill="#cf4a3c"/></g>'


def needle(x, y, k=1.0):
    """The sign of Nell on a strip: a needle with a thread, 58 wide."""
    return f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M14 -3 C0 -18 -22 -12 -18 0 C-15 9 -28 12 -34 4" stroke="#2f6b5e" stroke-width="3"/><path d="M24 9 L8 -6 Q5 -12 11 -9 L24 9" stroke="{INK}" stroke-width="2.6" fill="#cfd8dc"/></g>'


def hammer(x, y, k=1.0):
    """The sign of William on a strip: a hammer, 44 wide."""
    return f'<g transform="translate({x} {y}) rotate(38) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><rect x="-3.500" y="-10" width="7" height="32" fill="{WOOD}"/><path d="M-13 -19 H9 L15 -10 H-13 Z" fill="#7d8790"/></g>'


def wall_and_table(high, edge=616, wall=70):
    """A table from above that stands with one side against a wall at the left and ends at the right; the strips start at x = wall."""
    s = table_top(high)
    s.rect(0, 0, wall, high, '#efe3cb')
    for i, y in enumerate(range(0, high, 30)):
        s.line(0, y, wall, y, '#c9b48d', 2)
        for x in ((24, 58) if i % 2 else (8, 42)):
            s.line(x, y, x, y + 30, '#c9b48d', 2)
    s.line(wall, 0, wall, high, INK, 3)
    s.rect(edge, 0, 700 - edge, high, '#a67c4e')
    s.rect(edge - 9, 0, 9, high, DARK)
    return s


def table_top(high):
    """The kitchen table at home, from above."""
    s = Sheet(700, high)
    s.rect(0, 0, 700, high, '#d9b27c')
    for y in range(44, high, 62):
        s.path(f'M0 {y} Q170 {y - 7} 350 {y} T700 {y}', stroke='#c0965c', width=2, opacity=0)
    s.rect(0, 0, 700, 9, DARK)
    return s
