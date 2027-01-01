"""The things of the ticket stall of the fair that the tales of S2 chapter 7 share: paper with torn edges, perches, a page with an answer that somebody wrote, notes, the soup.

A figs.py of the chapter takes them with runpy, because the folder is no package.
A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet.
"""
# ruff: noqa: E501  (the lines are long for the same reason as in figs.py: they hold SVG)
from math import cos, pi, sin

import kit
from lane import CREAM, DARK, INK, RED, WOOD, digits_of, kip, squares
from sheet import escape

TICKET, TICKET_EDGE, TEETH = '#f5cf7a', '#8a6420', (0, 9, -5, 8, -9, 4, 0)      # the same teeth on both sides of the tear


def piece(s, x1, x2, y, h=50, torn=(), label='', size=24, step=0, colour=TICKET):
    """A flat piece of the roll from x1 to x2. torn: 'left' and 'right' for the sides with teeth; two pieces that meet at the same x fit together. step: a line between two tickets after each step."""
    rows = [y + h * i / (len(TEETH) - 1) for i in range(len(TEETH))]
    right = [(x2 + (t if 'right' in torn else 0), a) for t, a in zip(TEETH, rows, strict=True)]
    left = [(x1 + (t if 'left' in torn else 0), a) for t, a in zip(TEETH, rows, strict=True)]
    s.poly(right + left[::-1], colour, TICKET_EDGE, 2.4)
    if step:
        a = x1 + step
        while a < x2 - 2:
            s.line(round(a, 1), y + 4, round(a, 1), y + h - 4, TICKET_EDGE, 1.8, '4 5')
            a += step
    if label != '':
        s.text((x1 + x2) / 2, y + h / 2 + size * .36, label, size=size, bold=True)


def roll(x, y, k=1.0):
    """The ticket roll from the side, 120 k wide and standing on (x, y). Its loose end hangs at the right side and has the teeth of the tear."""
    low = ' '.join(f'L{94 - 34 * i / 6:.1f} {-6 + t:.1f}' for i, t in enumerate(TEETH))
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{TICKET_EDGE}" stroke-width="2.6" stroke-linejoin="round"><path d="M0 -120 H40 Q94 -116 94 -60 {low} V-60 Z" fill="#f9dfa0"/>'
    g += f'<circle cy="-60" r="60" fill="{TICKET}"/>' + ''.join(f'<circle cy="-60" r="{r}" fill="none" stroke-width="1.5"/>' for r in (52, 44, 36, 28))
    return g + f'<circle cy="-60" r="19" fill="{CREAM}"/></g>'


def tag(x, y, words, k=1.0, wide=None):
    """A paper card with words, its middle at (x, y)."""
    wide = wide or 24 + 15 * len(str(words))
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><rect x="{-wide / 2:.1f}" y="-20" width="{wide}" height="40" rx="5" fill="{CREAM}" stroke="{DARK}" stroke-width="2.6"/>'
            f'<text y="9" font-size="26" font-weight="600" text-anchor="middle" fill="{INK}">{escape(str(words))}</text></g>')


def perch(x, y, k=1.0, big=False):
    """A perch on the wall: (x, y) is its foot. The foot of Kip is at y - 26 k, and at y - 40 k on a big one, which stands at the hundreds."""
    h = 40 if big else 26
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><rect x="{-4 if big else -3}" y="{-h}" width="{8 if big else 6}" height="{h}" fill="{WOOD}"/>'
            f'<rect x="{-24 if big else -17}" y="{-h - 3}" width="{48 if big else 34}" height="7" rx="3.5" fill="{RED if big else "#d9a860"}"/></g>')


def tilted(svg, x, y, turn):
    return f'<g transform="rotate({turn} {x:.1f} {y:.1f})">{svg}</g>'


def laughing(s, x, y, k=1.0, look=1, words='', turn=-12):
    """Kip laughs: he leans back with an open beak, and the words of his laugh stand in front of him."""
    s.add(tilted(kip(x, y, k, look, beak=True), x, y, turn * look))
    for i, (dx, dy) in enumerate(((52, -96), (88, -70), (66, -42))):
        if words:
            s.text(x + look * dx * k, y + dy * k, words, size=max(18, round((24 - 3 * i) * k)), bold=True, italic=True)


def asleep(x, y, k=1.0, look=1):
    """Kip with closed eyes."""
    return kip(x, y, k, look) + (f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})"><circle cx="10" cy="-61" r="7" fill="#5bb04f"/><path d="M5 -61 q5 5 10 0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/></g>')


def page(s, x, y, a, b, sign, answer, way, size=48):
    """A page of the squared book with the answer that somebody wrote, right or wrong, and without small digits. The places of the signs are those of lane.columns."""
    at = squares(s, x, y, 4, 3, size)
    big, drop = round(size * .66), size * .24
    for row, n in ((1, a), (2, b), (3, answer)):
        for place, d in enumerate(digits_of(n)):
            px, py = at(row, place)
            s.text(px, py + drop + (size * .1 if row == 2 else 0), str(d), size=big, bold=True)
    px, py = at(2, 3)
    s.text(px, (py + drop + size * .1) if way == 'en' else py - size * .5 + drop, sign, size=big, bold=True)
    s.line(x + size * .12, y + 3 * size, x + size * 4 - 3, y + 3 * size, INK, 4)
    return at


def note(x, y, words, k=1.0, turn=0, folded=False):
    """A slip of paper, 150 x 84 times k, with its middle at (x, y). folded: the same slip folded three times, seen as layers of paper."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round">'
    if folded:
        return g + '<path d="M-20 -22 L26 -26 L30 18 L-16 22 Z" fill="#e6dcc4"/><path d="M-25 -21 H25 V21 H-25 Z" fill="#fffaf0"/></g>'
    return (g + '<path d="M-75 -42 H75 V42 H-75 Z" fill="#fffaf0"/><path d="M-25 -42 V42 M25 -42 V42 M-75 0 H75" stroke="#c9bfa8" stroke-width="1.4"/>'
            + f'<text y="17" font-size="48" font-weight="600" text-anchor="middle" fill="{INK}" stroke="none">{words}</text></g>')


def stall(s, x, y, k=1.0, board=''):
    """The ticket stall: a counter under a striped roof, 300 k wide and 250 k high. (x, y) is the middle of the ground under it; the counter is at y - 92 k and the ridge at y - 250 k."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><rect x="-132" y="-200" width="10" height="200" fill="{WOOD}"/><rect x="122" y="-200" width="10" height="200" fill="{WOOD}"/>'
    g += f'<rect x="-140" y="-92" width="280" height="92" fill="#d9a860"/><path d="M-70 -92 V0 M0 -92 V0 M70 -92 V0" stroke-width="2"/><rect x="-150" y="-100" width="300" height="12" rx="4" fill="{WOOD}"/>'
    for i in range(6):
        a, b = -150 + 50 * i, -126 + 42 * i
        g += f'<path d="M{b} -250 H{b + 42} L{a + 50} -192 q-25 20 -50 0 Z" fill="{RED if i % 2 == 0 else CREAM}"/>'
    s.add(g + '</g>')
    if board:
        s.add(tag(x, y - 46 * k, board, k * 1.1))


def steam(x, y, k=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" fill="none" stroke="#9aa3a8" stroke-width="4" stroke-linecap="round">' + ''.join(f'<path d="M{a} 0 q-9 -12 0 -24 t0 -24"/>' for a in (-16, 0, 16)) + '</g>'


def bowl(x, y, k=1.0, hot=False, full=True):
    """A bowl of soup, 64 k wide, standing on (x, y)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"><path d="M-32 -28 Q-28 0 -12 0 H12 Q28 0 32 -28 Z" fill="#a9cbe9"/><ellipse cy="-28" rx="32" ry="8" fill="{"#e58f3a" if full else CREAM}"/></g>'
    return g + (steam(x, y - 42 * k, .7 * k) if hot else '')


def pot(x, y, k=1.0, hot=True):
    """The soup pot of the fair, 120 k wide, standing on (x, y)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="3" stroke-linejoin="round"><path d="M-60 -76 V-14 Q-60 0 -44 0 H44 Q60 0 60 -14 V-76 Z" fill="#7d8a92"/><ellipse cy="-76" rx="60" ry="14" fill="#e58f3a"/><path d="M-60 -56 h-14 v18 h14 M60 -56 h14 v18 h-14" fill="none" stroke-width="6"/></g>'
    return g + (steam(x, y - 96 * k, k) if hot else '')


def cook(x, y, k=1.0, look=1, arm=None):
    """The cook of the fair: grey hair, a white coat and a tall white hat."""
    g = kit.person(('clara', dict(coat='#f4f0e6', hair='#8d8a86')), x, y, k, look, arm)
    return g + (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-15 -116 V-130 Q-29 -134 -23 -147 Q-14 -159 0 -153 Q15 -160 22 -148 Q28 -135 15 -130 V-116 Z" fill="#fff"/></g>')


COATS = ('#3f78b5', '#4d7c5a', '#a0522d', '#8161ab', '#c79a2b', '#c0605a')


def crowd(x, y, columns, rows, k=1.0):
    """Heads of guests in rows, for a crowd that nobody counts. (x, y) is the lower left corner."""
    g = ''
    for r in range(rows - 1, -1, -1):
        for c in range(columns):
            a, b = x + (30 * c + (15 if r % 2 else 0) + 14) * k, y - (22 * r) * k
            i = (c * 2 + r * 3) % 6
            g += f'<g transform="translate({a:.1f} {b:.1f}) scale({k})" stroke="{INK}" stroke-width="1.6"><path d="M-13 0 Q-13 -20 0 -20 Q13 -20 13 0 Z" fill="{COATS[i]}"/><circle cy="-27" r="9" fill="{kit.SKIN}"/><path d="M-9.5 -28 Q-8 -40 0 -39 Q9 -40 9.5 -28 Q0 -34 -9.5 -28 Z" fill="{("#3a2a20", "#8a5a2b", "#d9b25a", "#a9a39a")[(c + r) % 4]}"/></g>'
    return g


def bubble(s, x, y, w, h, words, tip, size=26):
    """A speech bubble with its middle at (x, y). tip is the place of the mouth."""
    tx, ty = tip
    s.poly([(x - 16, y), (tx, ty), (x + 16, y)], '#fff', INK, 2.4)
    s.rect(x - w / 2, y - h / 2, w, h, '#fff', INK, 2.4, r=16)
    s.poly([(x - 13, y + (h / 2 - 5) * (1 if ty > y else -1)), (x + 13, y + (h / 2 - 5) * (1 if ty > y else -1)), (x, y)], '#fff')
    s.text(x, y + size * .36, words, size=size, bold=True)


def dizzy(x, y, k=1.0):
    """The turning line over a head that is dizzy."""
    points = ' '.join(f'L{(4 + 1.9 * t) * cos(t):.1f} {(4 + 1.9 * t) * .5 * sin(t):.1f}' for t in (i * pi / 10 for i in range(1, 52)))
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({k})" d="M4 0 {points}" fill="none" stroke="{INK}" stroke-width="2.6"/>'


def grass(s, y):
    s.rect(0, y, s.w, s.h - y, '#b7cf96')
    for i, x in enumerate(range(24, int(s.w), 46)):
        b = y + 14 + (i * 37) % max(12, int(s.h - y - 14))
        s.path(f'M{x} {b} l-5 -11 M{x} {b} v-13 M{x} {b} l5 -11', stroke='#7b9a4a', width=2.2, opacity=0)


def toffee_apple(x, y, k=1.0):
    """A toffee apple, 56 k wide, on a stick that stands in a small block on (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-3 -6 V-40 H3 V-6 Z" fill="#e8cf9a"/><rect x="-20" y="-12" width="40" height="12" rx="2" fill="{WOOD}"/>'
            f'<path d="M0 -76 C-8 -88 -29 -84 -28 -60 C-27 -42 -14 -30 -6 -32 Q0 -34 6 -32 C14 -30 27 -42 28 -60 C29 -84 8 -88 0 -76 Z" fill="{RED}"/><path d="M0 -76 Q0 -86 4 -92" fill="none" stroke-width="3.6" stroke-linecap="round"/>'
            f'<path d="M3 -86 Q10 -99 25 -94 Q17 -83 3 -86 Z" fill="#5f9e4a"/><path d="M-19 -62 q1 -10 8 -12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>')


def nut(x, y, k=1.0):
    """A hazelnut, 22 k wide, with its middle at (x, y)."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><path d="M0 12 Q-12 6 -11 -4 H11 Q12 6 0 12 Z" fill="#b9773a"/><path d="M-12 -3 Q-10 -12 0 -12 Q10 -12 12 -3 Z" fill="#e3c08a"/></g>'
