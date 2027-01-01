"""The things of S2 Chapter 1 that figs/lane.py does not have: the pile that shows the end of each rod, the slate, number cards, the cat as a ring, Greta with free hands, woven tubs, plates and cotton buds."""
# ruff: noqa: E501
from lane import CREAM, CUT, DARK, INK, RED, RED_EDGE, TRAY, WILLOW, WILLOW_EDGE, WOOD, guest

SLATE, CHALK = '#3f4a4d', '#fffdf7'
STEP = (62, 92)                                           # one digit of a card: wide, high


def pile(x, y, rows, k=1.0):
    """A pile of rods that lie on each other, seen from the cut ends: rows, rows - 1, ..., 1. (x, y) is the middle of its base. It returns the SVG and the number of rods."""
    w, h = 8.4 * k, 7 * k
    half, high, back = rows * w / 2, rows * h, (64 * k, -20 * k)
    g = (f'<path d="M{x:.1f} {y - high - 2:.1f} L{x + back[0]:.1f} {y - high + back[1]:.1f} L{x + half + back[0]:.1f} {y + back[1]:.1f} L{x + half:.1f} {y:.1f} Z" fill="{WILLOW}" stroke="{WILLOW_EDGE}" stroke-width="2.4" stroke-linejoin="round"/>')
    for i in range(1, 12):
        a, b = x + half * i / 12, y - high * (1 - i / 12)
        g += f'<path d="M{a:.1f} {b:.1f} l{back[0]:.1f} {back[1]:.1f}" stroke="{WILLOW_EDGE}" stroke-width="1.3"/>'
    g += f'<path d="M{x - half:.1f} {y:.1f} L{x:.1f} {y - high - 2:.1f} L{x + half:.1f} {y:.1f} Z" fill="{WILLOW_EDGE}" stroke="{WILLOW_EDGE}" stroke-width="3" stroke-linejoin="round"/>'
    count = 0
    for row in range(rows):
        for i in range(rows - row):
            count += 1
            g += f'<circle cx="{x - half + w * (i + .5 + row / 2):.1f}" cy="{y - h * (row + .5):.1f}" r="{3.7 * k:.1f}" fill="{CUT}" stroke="{WILLOW_EDGE}" stroke-width="1.1"/>'
    assert count == rows * (rows + 1) // 2
    return g, count


def slate(x, y, words, k=1.0, wide=150, size=52):
    """A slate with chalk on it, standing on (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><rect x="{-wide / 2}" y="-92" width="{wide}" height="92" rx="8" fill="{WOOD}" stroke="{DARK}" stroke-width="3"/><rect x="{-wide / 2 + 9}" y="-83" width="{wide - 18}" height="74" rx="3" fill="{SLATE}"/>'
            f'<text y="{-46 + size * .36:.0f}" font-size="{size}" font-weight="600" text-anchor="middle" fill="{CHALK}">{words}</text></g>')


def slip(x, y, words, k=1.0, turn=0, wide=130):
    """A paper slip with its middle at (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><rect x="{-wide / 2}" y="-36" width="{wide}" height="72" rx="3" fill="{CREAM}" stroke="{DARK}" stroke-width="2.6"/>'
            f'<text y="18" font-size="52" font-weight="600" text-anchor="middle" fill="{INK}">{words}</text></g>')


def card(x, y, value, k=1.0, turn=0):
    """A number card of stiff paper: one field for each digit. (x, y) is its lower RIGHT corner, so cards with the same corner lie over each other."""
    digits = str(value)
    w, h = STEP
    wide = w * len(digits)
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M0 0 h8 v{-h} l-8 -6 h{-wide} z" fill="{DARK}"/><rect x="{-wide}" y="{-h}" width="{wide}" height="{h}" rx="5" fill="{CREAM}" stroke="{DARK}" stroke-width="3"/>'
    return g + ''.join(f'<text x="{-wide + w * (i + .5)}" y="-22" font-size="68" font-weight="600" text-anchor="middle" fill="{INK}">{d}</text>' for i, d in enumerate(digits)) + '</g>'


def label(x, y, number, k=1.0, pulled=(0, 0, 0)):
    """The cards of a number over each other, as 300, 50 and 8 are 358. pulled: how far each card is moved to the right, the hundreds first. A digit 0 has no card."""
    digits = str(number)
    parts = [int(d) * 10 ** (2 - i) for i, d in enumerate(digits)]
    assert len(parts) == 3 and sum(parts) == number
    return ''.join(card(x + k * (3.5 * i + away), y - k * 3.5 * i, part, k) for i, (part, away) in enumerate(zip(parts, pulled, strict=True)) if part)


def closed_label(x, y, number, k=1.0, turn=0):
    """The same label from some steps away: it looks like one card, and only its edge is thick. (x, y) is its lower right corner."""
    w, h = STEP
    wide = 3 * w
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round">'
    g += ''.join(f'<rect x="{a - wide}" y="{-h - b}" width="{wide}" height="{h}" rx="5" fill="#dccfae"/>' for a, b in ((18, 12), (12, 8), (6, 4))) + f'<rect x="{-wide}" y="{-h}" width="{wide}" height="{h}" rx="5" fill="{CREAM}"/></g>'
    return g + f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><text x="{-wide / 2}" y="-22" font-size="68" font-weight="600" text-anchor="middle" letter-spacing="14" dx="7" fill="{INK}">{number}</text></g>'


def ring_cat(x, y, k=1.0):
    """Euclid from above, asleep in a ring with a hole in the middle, 76 x 96 times k: he looks like a 0. (x, y) is the middle of the hole."""
    grey = '#6b675e'
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><ellipse rx="25" ry="35" fill="#f8d6cf" stroke="{INK}" stroke-width="25"/>'
            f'<path d="M30 20 Q16 46 -6 40" fill="none" stroke="{grey}" stroke-width="2.4"/><path d="M-37 14 L-40 -5 L-25 6 Z M-20 6 L-6 -4 L-7 15 Z" fill="{INK}" stroke="{grey}" stroke-width="1.6"/>'
            f'<circle cx="-22" cy="20" r="16" fill="{INK}" stroke="{grey}" stroke-width="2"/><path d="M-32 19 q3.5 4 7 0 M-19 19 q3.5 4 7 0" fill="none" stroke="#fffdf7" stroke-width="2.2"/><path d="M-23.5 26 h3 l-1.5 2 Z" fill="#e9a9a0"/></g>')


def greta_undoes(x, y, k=1.0, look=1):
    """Greta without the small basket on her knees, so that her hands are free for another one. Her front hand is at (x + 44 k look, y - 101 k)."""
    g = guest('greta', x, y, k, look)
    first, last = g.index('<path d="M4 -98 L'), g.index('<path d="M2 -110 L16 -96"')
    return g[:first] + '<path d="M6 -108 L42 -101" stroke="#6a4b72" stroke-width="8"/>' + g[last:]


def tub(x, y, w, h, rows, k=1.0, inside=''):
    """A woven basket without a lid, w wide at the rim and h high; (x, y) is the middle of its base. inside: SVG of what sits in it, between the back of the rim and the front."""
    low, lip = w * .38, max(5, h * .09)
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-linejoin="round" stroke-linecap="round"><ellipse cy="{-h}" rx="{w / 2}" ry="{lip * 1.7:.1f}" fill="#8f6b3c" stroke-width="3"/></g>{inside}'
    g += f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-linejoin="round" stroke-linecap="round"><path d="M{-w / 2} {-h} Q{-w / 2} {-h * .3:.0f} {-low:.0f} 0 H{low:.0f} Q{w / 2} {-h * .3:.0f} {w / 2} {-h} A{w / 2} {lip * 1.7:.1f} 0 0 1 {-w / 2} {-h} Z" fill="#d8ae74" stroke-width="3.4"/>'
    for j in range(1, rows):
        t = j / rows
        half, dip = w / 2 - (w / 2 - low) * (1 - t) ** 2, lip * 1.7 * t
        b = -h * t
        n = max(4, round(half / 9))
        g += f'<path d="M{-half + 3:.1f} {b + dip * .3:.1f}' + ''.join(f' q{(half - 3) / n:.1f} {5 if i % 2 else -5} {2 * (half - 3) / n:.1f} 0' for i in range(n)) + '" fill="none" stroke="#a87b45" stroke-width="2.6"/>'
    return g + f'<path d="M{-w / 2} {-h} A{w / 2} {lip * 1.7:.1f} 0 0 0 {w / 2} {-h}" fill="none" stroke-width="{lip + 4:.1f}"/><path d="M{-w / 2} {-h} A{w / 2} {lip * 1.7:.1f} 0 0 0 {w / 2} {-h}" fill="none" stroke="#c99a5c" stroke-width="{lip:.1f}"/></g>'


def cloth(s, colour='#ecd2a8', y=None):
    """A kitchen table from above."""
    s.rect(0, 0, s.w, s.h, '#fbf3e2')
    s.rect(14, 14, s.w - 28, s.h - 28, colour, '#c99a5c', 3, r=18)


def plate(x, y, tray, k=1.0):
    """A plate from above, 170 k wide, on a napkin in the colour of its tray."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><rect x="-96" y="-96" width="192" height="192" rx="10" fill="{TRAY[tray][0]}" stroke="{TRAY[tray][1]}" stroke-width="3"/>'
            f'<circle r="85" fill="#fff" stroke="{INK}" stroke-width="2.4"/><circle r="62" fill="none" stroke="#c8ccd0" stroke-width="2.4"/></g>')


def bud(x, y, k=1.0, turn=0):
    """A cotton bud, 76 k long, with its middle at (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M0 -30 V30" stroke="{INK}" stroke-width="6.4"/><path d="M0 -30 V30" stroke="#bcd6e6" stroke-width="3.6"/>'
            + ''.join(f'<ellipse cy="{b}" rx="6" ry="10" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' for b in (-29, 29)) + '</g>')


def buds(x, y, k=1.0, turn=0):
    """Ten cotton buds in a red rubber band, 62 k wide: four at the back and six in front."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})">' + ''.join(bud(a, -9, 1, 0) for a in (-15, -5, 5, 15)) + ''.join(bud(a, 3, 1, 0) for a in (-25, -15, -5, 5, 15, 25))
    return g + f'<rect x="-32" y="-7" width="64" height="13" rx="5" fill="{RED}" stroke="{RED_EDGE}" stroke-width="2"/></g>'


def yard(s):
    """The place of the counting table: a strip of grass and the sand before Greta's house."""
    s.rect(0, 0, s.w, s.h, '#ecdcb4')
    s.path(f'M0 0 H{s.w} V30 Q{s.w / 2:.0f} 54 0 34 Z', fill='#b7cf96')
    for x, y in ((.06, 24), (.3, 8), (.52, 20), (.77, 12), (.95, 26)):
        s.add(f'<ellipse cx="{s.w * x:.0f}" cy="{s.h - y}" rx="9" ry="3.4" fill="#d3bd8b"/>')
