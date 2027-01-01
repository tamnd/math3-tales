"""The things of the loading place that the tales of S3 chapter 8 share: crates, the ship and its cook, the slate, a long tray from the side.

A figs.py of the chapter takes them with runpy, because the folder is no package.
A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet.
One rack is ten eggs in each picture, and a loose egg lies on straw.
"""
# ruff: noqa: E501  (the lines are long for the same reason as in market.py: they hold SVG)
import kit
from market import CREAM, DARK, GOLD, INK, LIGHT, WOOD, egg, rack_side

STRAW, SLATE, CHALK = '#e6c56c', '#3f4c50', '#fffdf7'
CRATE = 336                                                   # the width of an open crate with k = 1


def crate_height(racks, loose):
    return 46 * racks + (58 if loose else 12) + 12


def crate(x, y, k=1.0, racks=3, loose=0, loose_eggs=True, room=None):
    """An open crate from the front, CRATE * k wide. (x, y) is the middle of its base. The racks lie on each other, and the loose eggs lie on straw above them.
    loose_eggs False: the straw is there and the eggs are gone. room: the height of this many racks, for a crate that is not full."""
    assert 0 <= loose <= 9
    tall = crate_height(room or racks, loose)
    g = f'<g transform="translate({x} {y}) scale({k})"><rect x="{-CRATE / 2}" y="{-tall}" width="{CRATE}" height="{tall}" rx="4" fill="#6b4a2b" stroke="{DARK}" stroke-width="3"/>'
    for i in range(racks):
        g += rack_side(0, -10 - 46 * i, 1)
    if loose:
        top = -12 - 46 * racks
        g += f'<path d="M-158 {top} q10 -13 22 -7 q16 -10 30 -2 q20 -9 36 0 q18 -9 36 0 q18 -9 36 0 q18 -9 36 0 q16 -10 34 0 q18 -10 34 -2 q16 -6 34 11 Z" fill="{STRAW}" stroke="#8d6f26" stroke-width="2"/>'
        if loose_eggs:
            g += ''.join(egg((i - (loose - 1) / 2) * 33, top - 19, .86) for i in range(loose))
    for side in (-1, 1):
        g += f'<rect x="{side * (CRATE / 2 - 5) - 7}" y="{-tall - 4}" width="14" height="{tall + 4}" rx="2" fill="{WOOD}" stroke="{DARK}" stroke-width="2.4"/>'
    return g + f'<rect x="{-CRATE / 2 - 3}" y="-10" width="{CRATE + 6}" height="12" rx="2" fill="{WOOD}" stroke="{DARK}" stroke-width="2.4"/></g>'


def cushion(x, y, k=1.0, eggs=12):
    """The red cushion with its eggs in two rows, 300 x 96 times k. (x, y) is the middle of its base."""
    assert eggs in (0, 12)
    g = f'<g transform="translate({x} {y}) scale({k})"><path d="M-140 -6 Q-156 -50 -140 -86 Q0 -104 140 -86 Q156 -50 140 -6 Q0 8 -140 -6 Z" fill="#c9503f" stroke="#7c2419" stroke-width="3"/><path d="M-126 -18 Q-136 -50 -126 -76 Q0 -90 126 -76 Q136 -50 126 -18 Q0 -6 -126 -18 Z" fill="none" stroke="#f0b9a6" stroke-width="2.4" stroke-dasharray="7 6"/>'
    for a, b in ((-143, -6), (143, -6), (-143, -86), (143, -86)):
        g += f'<circle cx="{a}" cy="{b}" r="7" fill="{GOLD}" stroke="#7c2419" stroke-width="2"/>'
    return g + ''.join(egg(-95 + 38 * (i % 6), -68 + 40 * (i // 6), .9) for i in range(eggs)) + '</g>'


def cook(x, y, k=1.0, look=1, arm=-62):
    """The cook of the ship: a tall white hat, a moustache, a white apron over a blue shirt."""
    g = kit.person(('edmund', dict(coat='#3c6a94', hair='#26211f')), 0, 0, 1, 1, arm)
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})">{g}<path d="M-15 -124 C-32 -130 -26 -152 -12 -148 C-8 -162 12 -162 14 -148 C28 -152 32 -130 16 -124 Z" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
            f'<rect x="-16" y="-127" width="32" height="9" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.8"/></g>')


def sailor(x, y, k=1.0, number=0):
    """The head of a sailor over the rail, with a round cap. The caps have two colours and the faces three, in turns."""
    skin = ('#f0cba8', '#b98058', '#dca77c')[number % 3]
    cap = ('#26365e', '#fff')[number % 2]
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-19 26 Q-18 8 0 8 Q18 8 19 26 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M-16 17 H16" stroke="#3c6a94" stroke-width="3"/>'
            f'<circle r="13" fill="{skin}" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -4 Q-14 -17 0 -17 Q14 -17 14 -4 Z" fill="{cap}" stroke="{INK}" stroke-width="1.6"/><circle cx="-4" cy="2" r="1.6" fill="{INK}"/><circle cx="5" cy="2" r="1.6" fill="{INK}"/><path d="M-3 8 h7" stroke="{INK}" stroke-width="1.5"/></g>')


def ship(s, x, y, k=1.0, flag=True):
    """The ship at the landing from the side: (x, y) is the middle of its water line. It is 560 wide and 300 high with k = 1."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
    for a, top in ((-130, -262), (40, -292), (190, -246)):
        g += f'<path d="M{a} -80 V{top}" stroke="{DARK}" stroke-width="7"/><path d="M{a - 64} {top + 30} Q{a} {top + 44} {a + 64} {top + 30} L{a + 56} {top + 108} Q{a} {top + 128} {a - 56} {top + 108} Z" fill="{CREAM}"/><path d="M{a - 70} {top + 28} H{a + 70}" stroke="{DARK}" stroke-width="5"/>'
        if flag:
            g += f'<path d="M{a} {top} q16 -10 32 0 v16 q-16 -10 -32 0 Z" fill="#c9503f"/>'
    g += '<path d="M-262 -92 H220 L286 -112 Q276 -30 214 4 H-214 Q-256 -30 -262 -92 Z" fill="#8f5b35"/><path d="M-258 -64 H262 M-246 -36 H246" stroke="#5d3a20" stroke-width="2"/><path d="M-262 -92 H220 L286 -112" fill="none" stroke="#f2c230" stroke-width="7"/>'
    g += ''.join(f'<circle cx="{a}" cy="-50" r="11" fill="#cfe7ee"/>' for a in range(-190, 191, 76))
    s.add(g + '</g>')


def slate(s, x, y, words, w=150, h=74, size=34):
    """A slate with chalk on it. (x, y) is its middle. words: one line, or a list of lines."""
    lines = [words] if isinstance(words, str) else words
    s.rect(x - w / 2, y - h / 2, w, h, SLATE, WOOD, 8, r=6)
    s.rect(x - w / 2 - 4, y - h / 2 - 4, w + 8, h + 8, 'none', DARK, 1.6, r=8)
    for i, line in enumerate(lines):
        s.text(x, y + size * .36 + (i - (len(lines) - 1) / 2) * size * 1.25, line, CHALK, size=size, bold=True)


def tray_side(x, y, k=1.0, columns=17, mark=None):
    """A long tray from the side, NEST * columns * k wide, so that one sees the first row of its eggs. mark: a line of pins behind this column."""
    w = 44 * columns + 32
    g = f'<g transform="translate({x} {y}) scale({k})">' + ''.join(egg((n - (columns - 1) / 2) * 44, -28, .95) for n in range(columns))
    g += f'<rect x="{-w / 2}" y="-24" width="{w}" height="24" rx="5" fill="{LIGHT}" stroke="{DARK}" stroke-width="3"/>'
    if mark:
        g += f'<path d="M{-w / 2 + 16 + 44 * mark} -24 V0" stroke="{DARK}" stroke-width="3"/>'
    return g + '</g>'


def sum_in_columns(s, x, y, upper, lower, product=None, carry=None, lang='en', size=46, hide=()):
    """A written multiplication, with the ones at x. The sign stands at the left between the two numbers.
    carry: the small digit; in English it stands above the tens, in Vietnamese at the side. hide: the places of the product that are still empty, 0 for the ones."""
    gap = size * .8
    for row, number in ((0, upper), (1, lower), (2, product)):
        if number is None:
            continue
        for place, digit in enumerate(reversed(str(number))):
            if row == 2 and place in hide:
                continue
            s.text(x - gap * place, y + row * size * 1.2 + (10 if row == 2 else 0), digit, size=size, bold=True)
    s.text(x - gap * 2.1, y + size * .66, '×', size=size * .8, bold=True)
    s.line(x - gap * 2.6, y + size * 1.5, x + gap * .6, y + size * 1.5, INK, 4)
    if carry is not None:
        a, b = (x - gap, y - size * .98) if lang == 'en' else (x + gap * 1.15, y - size * .1)
        s.text(a, b, str(carry), '#a5401c', size=size * .6, bold=True)
        return a, b - size * .2
    return None


def loose(x, y, n, k=1.0, each=10, gap=34):
    """Loose eggs in rows of each, the first one with its middle at (x, y)."""
    return ''.join(egg(x + gap * k * (i % each), y + gap * 1.24 * k * (i // each), .9 * k) for i in range(n))
