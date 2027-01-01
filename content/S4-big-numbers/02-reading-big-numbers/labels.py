"""The things of S4 Chapter 2 that lighthouse.py does not have: the board with seven fields, the button, the three drawers, digit cards, the crane, the big ship, the captains.

As in lighthouse.py, a function whose first parameter is s draws on that Sheet, and the others return SVG.
"""
# ruff: noqa: E501
import kit
from lighthouse import BRASS, CREAM, DARK, GOLD, INK, WOOD

BOARD, FIELD, BROWN = '#c98f4e', '#f6ead0', '#8a4f2a'


def big(n):
    """The text of a number: from 10 000 on with a narrow space between the groups."""
    return str(n) if n < 10000 else f'{n:,}'.replace(',', '\u202f')


def groups(digits, size=3):
    """The groups of a string of digits, counted from the right: '3040500' gives ['3', '040', '500']."""
    first = len(digits) % size
    return ([digits[:first]] if first else []) + [digits[i:i + size] for i in range(first, len(digits), size)]


def button(x, y, r=26, turn=0, ghost=False):
    """The brown button of Ulla's sleeve with its two holes. ghost: only its outline, for a place where it was before."""
    if ghost:
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{BROWN}" stroke-width="2.4" stroke-dasharray="6 5"/>'
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({r / 26:.3f})" stroke="{DARK}"><circle r="25" fill="{BROWN}" stroke-width="2.6"/><circle r="17" fill="#a5683f" stroke-width="1.6"/>'
            f'<circle cx="-6" r="3.8" fill="{CREAM}" stroke-width="1.6"/><circle cx="6" r="3.8" fill="{CREAM}" stroke-width="1.6"/></g>')


GRID = {1: [(0, 0)], 2: [(-1, 0), (1, 0)], 3: [(-1, .9), (1, .9), (0, -.9)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
        6: [(-1, -2), (1, -2), (-1, 0), (1, 0), (-1, 2), (1, 2)], 7: [(-1, -3), (1, -3), (-1, -1), (1, -1), (-1, 1), (1, 1), (0, 3)]}


def fields(s, x, y, counts=(0,) * 7, w=86, h=92, values=(), mark=None, r=26):
    """The wooden board with its fields, the upper left corner at (x, y). counts: buttons in each field from the left. values: one text under each field.
    Returns at(i), the middle of the field with the place i, 0 at the right."""
    n = len(counts)
    s.rect(x, y, n * w + 20, h + 20, BOARD, DARK, 3, r=8)
    at = lambda i: (x + 10 + w * (n - 1 - i) + w / 2, y + 10 + h / 2)          # noqa: E731
    for i, count in enumerate(reversed(counts)):
        cx, cy = at(i)
        s.rect(cx - w / 2 + 3, cy - h / 2, w - 6, h, GOLD if i == mark else FIELD, DARK, 2, r=5)
        small = r if count == 1 else min(r, 18) if count == 2 else 14 if count <= 5 else 11.5
        for u, v in GRID.get(count, ()):
            s.add(button(round(cx + u * small * 1.16, 1), round(cy + v * small * (1.16 if count < 6 else 1.0), 1), small))
    for i, t in enumerate(reversed(values)):
        if t:
            s.text(at(i)[0], y + h + 46, t, size=18, bold=True)
    return at


def digit_card(x, y, digit, k=1.0, turn=0):
    """A small card with one digit, 54 x 62 times k. (x, y) is its middle."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><rect x="-27" y="-31" width="54" height="62" rx="6" fill="#fffdf7" stroke="{INK}" stroke-width="2.4"/>'
            f'<text y="16" font-size="44" font-weight="600" text-anchor="middle" fill="{INK}">{digit}</text></g>')


def drawers(s, x, y, names, inside=('   ', '   ', '   '), pulled=(True, True, True), w=70):
    """Ulla's three drawers in a row, 3 w + 16 wide each, from above, with three compartments each. names: on their fronts. inside: a digit for a card, a space for an empty compartment.
    A drawer that is not pulled out shows only its front. Returns at(place), the middle of a compartment, 0 at the right."""
    wide, gap, places = 3 * w + 12, 4, []
    s.rect(x - 10, y - 22, 3 * wide + 2 * gap + 20, 30, WOOD, DARK, 3, r=4)
    for i, (name, digits, out) in enumerate(zip(names, inside, pulled, strict=True)):
        left, high = x + i * (wide + gap), w + 16 if out else 0
        if out:
            s.rect(left, y + 6, wide, high, '#dcbb8c', DARK, 2.6)
        for j in range(3):
            cx, cy = left + 6 + w * (j + .5), y + 14 + w / 2
            places.append((cx, cy))
            if out:
                s.rect(cx - w / 2 + 3, cy - w / 2 + 1, w - 6, w - 2, FIELD, DARK, 1.8)
                if digits[j] != ' ':
                    s.add(digit_card(cx, cy, digits[j], .94))
        s.rect(left - 1, y + 4 + high, wide + 2, 62, WOOD, DARK, 2.8, r=5)
        s.rect(left + 34, y + 12 + high, wide - 68, 30, CREAM, DARK, 1.8, r=4)
        s.text(left + wide / 2, y + 34 + high, name, size=22, bold=True)
        s.add(f'<circle cx="{left + wide / 2}" cy="{y + 54 + high}" r="6.5" fill="{BRASS}" stroke="{DARK}" stroke-width="2"/>')
    places.reverse()
    return lambda i: places[i]


def crane(s, x, y, high=230, reach=170, drop=90):
    """A crane on the quay: (x, y) is the foot of its post, the arm goes to the right (reach < 0: to the left). Returns the point under the hook."""
    top, tip = y - high, x + reach
    side = 1 if reach > 0 else -1
    s.path(f'M{x - 34} {y} L{x - 9} {y - 40} V{top} H{x + 9} V{y - 40} L{x + 34} {y} Z', fill=WOOD, stroke=DARK, width=2.6)
    s.line(x, top + 70, x + side * 92, top + 10, DARK, 11)
    s.line(x, top + 70, x + side * 92, top + 10, WOOD, 6)
    s.path(f'M{x - side * 30} {top - 8} H{tip} V{top + 8} H{x - side * 30} Z', fill=WOOD, stroke=DARK, width=2.6)
    s.path(f'M{x - side * 20} {y - 76} L{x - side * 20} {top} H{tip - side * 8}', stroke='#6b6255', width=3, opacity=0)
    s.add(f'<circle cx="{x - side * 20}" cy="{y - 76}" r="21" fill="{BRASS}" stroke="{DARK}" stroke-width="3"/><path d="M{x - side * 20} {y - 76} l{-side * 16} -15 h{-side * 13}" fill="none" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/>')
    s.add(f'<circle cx="{tip - side * 8}" cy="{top}" r="9" fill="{BRASS}" stroke="{DARK}" stroke-width="2.6"/>')
    s.line(tip, top + 4, tip, top + drop, '#6b6255', 3)
    s.path(f'M{tip} {top + drop} v8 q0 12 9 9 q8 -4 3 -12', stroke=INK, width=4.5, opacity=0)
    return tip, top + drop + 14


def ship(x, y, k=1.0, colour='#3a6f74', look=1):
    """A large ship from far away with two masts and an open deck. y is its water line; the deck between the masts is at y - 46 k, from x - 120 k to x + 90 k."""
    sail = lambda u, h, w: f'<path d="M{u} {-52} V{-h}" stroke="{DARK}" stroke-width="6"/>' + ''.join(f'<path d="M{u - w + 6 * i} {-h + 16 + 34 * i} Q{u} {-h + 6 + 34 * i} {u + w - 4 * i} {-h + 16 + 34 * i} V{-h + 44 + 34 * i} Q{u} {-h + 36 + 34 * i} {u - w + 6 * i} {-h + 44 + 34 * i} Z" fill="#e9c27a" stroke="{DARK}" stroke-width="2"/>' for i in range(3))  # noqa: E731
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke-linejoin="round" stroke-linecap="round">{sail(-150, 210, 44)}{sail(128, 226, 50)}'
            f'<path d="M-214 -74 L-150 -66 V-46 H100 V-66 L206 -92 Q196 -10 150 26 H-160 Q-206 -8 -214 -74 Z" fill="{colour}" stroke="{DARK}" stroke-width="3.4"/><path d="M-204 -36 Q-20 -18 196 -44" fill="none" stroke="{CREAM}" stroke-width="5"/></g>')


def box(x, y, a=30):
    """A small crate of paper fans, a wide and .8 a high. (x, y) is the middle of its lower edge."""
    h = a * .8
    return f'<rect x="{x - a / 2:.1f}" y="{y - h:.1f}" width="{a}" height="{h:.1f}" fill="#dcbb8c" stroke="{DARK}" stroke-width="1.8"/><path d="M{x - a * .32:.1f} {y - h:.1f} v{h:.1f} M{x + a * .32:.1f} {y - h:.1f} v{h:.1f}" stroke="{DARK}" stroke-width="1"/>'


def captain(which, x, y, k=1.0, look=1, arm=None):
    """The two captains of 2.5: 'red' has a red beard and a blue coat, 'green' is a woman in a green coat. Both wear a white cap."""
    who, head = (('bernard', dict(coat='#2c4a7c', hair='#a8492e')), -117) if which == 'red' else (('nell', dict(coat='#3f7a4f', hair='#3a2418')), -119)
    cap = (f'<g transform="translate({x} {y}) scale({k * look} {k}) translate(0 {head})"><path d="M-18 -8 C-24 -26 -12 -32 2 -31 C18 -31 24 -22 16 -8 Z" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
           f'<path d="M-17 -7 H16" stroke="{INK}" stroke-width="7"/><path d="M12 -5 L25 -1" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cx="3" cy="-9" r="3.2" fill="{GOLD}"/></g>')
    return kit.person(who, x, y, k, look, arm) + cap


def sailor(x, y, k=1.0, look=1, arm=None):
    """The woman from the ship in 2.4: a dark red coat, an apron and black hair."""
    return kit.person(('clara', dict(coat='#9b3b2f', hair='#211c1a')), x, y, k, look, arm)


def fan(x, y, k=1.0, turn=0, colour='#cf4a3c'):
    """An open paper fan. (x, y) is its handle."""
    ribs = ''.join(f'<path d="M0 0 L{u} {v}" stroke="{CREAM}" stroke-width="1.6"/>' for u, v in ((-24, -18), (-16, -26), (-5, -30), (5, -30), (16, -26), (24, -18)))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M0 0 L-28 -13 A31 31 0 0 1 28 -13 Z" fill="{colour}" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"/>{ribs}<circle r="3" fill="{GOLD}" stroke="{DARK}"/></g>'
