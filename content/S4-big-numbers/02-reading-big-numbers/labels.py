"""The things of S4 Chapter 2 that lighthouse.py does not have: the board with seven fields, the button, the three drawers, digit cards, the crane, the cart, the big ship, the captains, the sleeping cat.

As in lighthouse.py, a function whose first parameter is s draws on that Sheet, and the others return SVG.
"""
# ruff: noqa: E501
import re

import kit
from lighthouse import BRASS, CREAM, DARK, GOLD, INK, RUST, WOOD, crate, guest, mint, roll, tag, tin

BOARD, FIELD, BROWN = '#c98f4e', '#f6ead0', '#8a4f2a'


def big(n):
    """The text of a number: from 10 000 on with a narrow space between the groups."""
    return str(n) if n < 10000 else f'{n:,}'.replace(',', '\u202f')


def groups(digits, size=3):
    """The groups of a string of digits, counted from the right: '3040500' gives ['3', '040', '500']."""
    first = len(digits) % size
    return ([digits[:first]] if first else []) + [digits[i:i + size] for i in range(first, len(digits), size)]


def wan(x, y, size, colour=INK):
    """The Chinese sign for ten thousand, drawn with its three strokes, because the fonts of the book do not have it. (x, y) is the middle of its foot on the line of the letters, and it is as wide as size."""
    k = size / 100
    return (f'<g transform="translate({x:.1f} {y + 8 * k:.1f}) scale({k:.3f})" fill="none" stroke="{colour}" stroke-width="10.5" stroke-linejoin="miter"><path d="M-44 -80 H44"/>'
            '<path d="M-10 -80 C-10 -42 -16 -16 -42 2"/><path d="M-12 -51 H31 C30 -26 28 -12 24 -5 Q21 0 12 -1 L0 -3"/></g>')


def with_wan(x, y, before, after, size, colour=INK):
    """A number with the sign behind its ten thousands, for example 1 and 2000. (x, y) is the middle of the line of the letters."""
    digit, sign = size * .556, size * .98
    left = x - (digit * (len(before) + len(after)) + sign) / 2 + digit * len(before)
    words = lambda u, at, t: f'<text x="{u:.1f}" y="{y}" font-size="{size}" font-weight="600" text-anchor="{at}" fill="{colour}">{t}</text>' if t else ''          # noqa: E731
    return words(left, 'end', before) + wan(left + sign / 2, y, size * .9, colour) + words(left + sign, 'start', after)


def button(x, y, r=26, turn=0, ghost=False):
    """The brown button of Ulla's sleeve with its two holes. ghost: only its outline, for a place where it was before."""
    if ghost:
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{BROWN}" stroke-width="2.4" stroke-dasharray="6 5"/>'
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({r / 26:.3f})" stroke="{DARK}"><circle r="25" fill="{BROWN}" stroke-width="2.6"/><circle r="17" fill="#a5683f" stroke-width="1.6"/>'
            f'<circle cx="-6" r="3.8" fill="{CREAM}" stroke-width="1.6"/><circle cx="6" r="3.8" fill="{CREAM}" stroke-width="1.6"/></g>')


def ulla(x, y, k=1.0, look=1, arm=None):
    """Ulla as in lighthouse.py, but the ink on her sleeve runs in two blots, so that nobody takes them for buttons."""
    g = guest('ulla', x, y, k, look, arm)
    spots = re.findall(r'<circle cx="([\d.-]+)" cy="([\d.-]+)" r="(?:2.8|1.9)" fill="#26365e" stroke="none"/>', g)
    assert len(spots) == 2
    blots = ''.join(f'<path d="M{float(a) - 4:.1f} {float(b) - 1:.1f} q2 -4 5 -2 q4 -1 3 2 q1 5 -2 4 q-2 5 -3 0 q-4 0 -3 -4 Z" fill="#26365e" stroke="none"/>' for a, b in spots)
    return re.sub(r'<circle [^>]* r="(?:2.8|1.9)" fill="#26365e" stroke="none"/>', '', g).replace('<circle cx="0" cy="-123"', blots + '<circle cx="0" cy="-123"', 1)


def cuff(x, y, k=1.0, closed=False):
    """The end of Ulla's left sleeve from near, with her hand at the left. closed: the button holds the cuff, else the cuff hangs open and a thread is left. (x, y) is the middle of the wrist."""
    cloth, line = '#cfc3a0', f'stroke="{DARK}" stroke-width="2.4"'
    blot = lambda u, v, w: f'<path d="M{u - 9 * w} {v} q-3 -9 7 -9 q6 -6 11 1 q9 1 5 9 q3 9 -6 8 q-4 9 -8 1 q-10 1 -9 -10 Z" fill="#26365e" stroke="none"/>'          # noqa: E731
    hand = f'<path d="M-4 -13 C-26 -17 -40 -14 -62 -9 Q-68 -4 -60 -1 C-70 2 -66 9 -57 8 C-58 14 -48 17 -40 15 L-4 14 Z" fill="{kit.SKIN}" {line}/><path d="M-60 -1 L-42 -1 M-57 8 L-42 7" {line} fill="none"/>'
    arm = f'<path d="M20 -24 H104 V28 H20 Z" fill="{cloth}" {line}/>'
    if closed:
        g = arm + f'<rect x="-6" y="-27" width="40" height="58" rx="4" fill="#e3dabd" {line}/><path d="M-6 4 H34" {line} stroke-dasharray="4 4"/>{button(14, 4, 11)}'
    else:
        g = arm + f'<path d="M34 -24 L-6 -40 L-12 -12 L34 4 Z" fill="#e3dabd" {line}/><path d="M34 8 L2 20 L10 54 L42 28 Z" fill="#e3dabd" {line}/><path d="M34 4 L34 8" {line}/><path d="M4 -18 L13 -14" stroke="{DARK}" stroke-width="5"/><path d="M4 -18 L13 -14" stroke="{CREAM}" stroke-width="2"/><path d="M18 31 q-10 8 -4 16 q8 8 2 18 M19 31 q8 10 4 20" fill="none" stroke="#a8402f" stroke-width="2.4"/>'
    return f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round">{hand}{g}{blot(56, -6, 1)}{blot(84, 12, .8)}</g>'


GRID = {1: [(0, 0)], 2: [(-1, 0), (1, 0)], 3: [(-1, .9), (1, .9), (0, -.9)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
        6: [(-1, -2), (1, -2), (-1, 0), (1, 0), (-1, 2), (1, 2)], 7: [(-1, -3), (1, -3), (-1, -1), (1, -1), (-1, 1), (1, 1), (0, 3)]}


def fields(s, x, y, counts=(0,) * 7, w=86, h=92, values=(), mark=None, r=26, digits=''):
    """The wooden board with its fields, the upper left corner at (x, y). counts: buttons in each field from the left. values: one text under each field. digits: one digit for each field, or a space.
    Returns at(i), the middle of the field with the place i, 0 at the right."""
    n = len(counts)
    s.rect(x, y, n * w + 20, h + 20, BOARD, DARK, 3, r=8)
    at = lambda i: (x + 10 + w * (n - 1 - i) + w / 2, y + 10 + h / 2)          # noqa: E731
    for i, count in enumerate(reversed(counts)):
        cx, cy = at(i)
        s.rect(cx - w / 2 + 3, cy - h / 2, w - 6, h, GOLD if i == mark else FIELD, DARK, 2, r=5)
        small = r if count == 1 else min(r, 15) if count == 2 else 14 if count <= 5 else 11.5
        for u, v in GRID.get(count, ()):
            s.add(button(round(cx + u * small * 1.16, 1), round(cy + v * small * (1.16 if count < 6 else 1.0), 1), small))
    for i, d in enumerate(reversed(digits)):
        if d != ' ':
            s.add(digit_card(*at(i), d, 1.2))
    for i, t in enumerate(reversed(values)):
        if t:
            s.text(at(i)[0], y + h + 46, t, size=18, bold=True)
    return at


def digit_card(x, y, digit, k=1.0, turn=0):
    """A small card with one digit, 54 x 62 times k. (x, y) is its middle."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><rect x="-27" y="-31" width="54" height="62" rx="6" fill="#fffdf7" stroke="{INK}" stroke-width="2.4"/>'
            f'<text y="16" font-size="44" font-weight="600" text-anchor="middle" fill="{INK}">{digit}</text></g>')


def packed(s, x, y, counts, k=.8):
    """A number as peppermints that lie free: crates, tins, rolls, singles. A crate is one and a half times as wide as in packs(), so that one sees that ten tins go in. (x, y): the lower left corner."""
    for kind, count, size, row, dx, dy, gap in ((crate, counts[0], 1.6, 2, 184, 148, 32), (tin, counts[1], 1, 3, 84, 70, 32), (roll, counts[2], 1, 1, 92, 36, 30), (mint, counts[3], 1.15, 2, 36, 36, 0)):
        for i in range(count):
            s.add(kind(round(x + k * (dx * (i % row) + dx / 2), 1), round(y - k * dy * (i // row), 1), k * size))
        x += k * (dx * min(row, count) + gap)
    return x


def even_strip(s, x, y, groups, size=74, signs=(), names=18):
    """A folded strip on which each digit has a field of the same width, wherever the folds are. So two strips under each other have all their digits under each other. x: the right end, y: the upper edge.
    groups: as in strip(). signs: one word for each fold, on a card above it, and 'wan' draws the sign. Returns at(i), the middle of the field with the place i, 0 at the right."""
    field, high, tilt, places, right = size * .84, size * 1.45, size * .16, [], x
    for i, group in enumerate(reversed(groups)):
        left = right - field * len(group)
        y0, y1 = (y + tilt, y) if i % 2 == 0 else (y, y + tilt)
        s.poly([(round(left, 1), y0), (round(right, 1), y1), (round(right, 1), y1 + high), (round(left, 1), y0 + high)], fill=CREAM if i % 2 == 0 else '#eadfc6', stroke=DARK, width=2.6)
        for j, digit in enumerate(reversed(group)):
            px = right - field * (j + .5)
            top = y0 + (y1 - y0) * (px - left) / (right - left)
            places.append((round(px, 1), round(top + high / 2, 1)))
            if digit == ' ':
                s.add(f'<rect x="{px - field / 2 + 5:.1f}" y="{top + size * .22:.1f}" width="{field - 10:.1f}" height="{high - size * .44:.1f}" rx="4" fill="#fff" stroke="{RUST}" stroke-width="2.2" stroke-dasharray="5 4"/>')
            else:
                s.text(round(px, 1), round(top + size * 1.07, 1), digit, size=size, bold=True)
        right = left
    for i, word in enumerate(reversed(signs), 1):
        px = x - field * sum(len(g) for g in list(groups)[-i:])
        fold = y + tilt if i % 2 else y
        tag(s, round(px, 1), round(fold + 4, 1), ' ' if word == 'wan' else word, dx=0, dy=-46, size=names)
        if word == 'wan':
            s.add(wan(round(px, 1), round(fold - 42 + names * .36, 1), names))
    return lambda i: places[i]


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


def sleeper(x, y, k=1.0):
    """The cat Euclid asleep, seen from the front side: 210 k long, its head at the left. (x, y) is the middle of its belly."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><path d="M66 -12 C116 -16 112 40 62 40 H4 Z" fill="{INK}" stroke="{INK}" stroke-width="15"/>'
            f'<path d="M-64 38 C-84 -18 -30 -52 24 -48 C78 -44 96 2 78 38 Z" fill="{INK}"/><path d="M-100 -12 L-97 -44 L-72 -26 Z M-62 -27 L-40 -45 L-34 -10 Z" fill="{INK}"/><ellipse cx="-66" cy="4" rx="37" ry="33" fill="{INK}"/>'
            f'<path d="M-88 4 q7 7 14 0 M-62 4 q7 7 14 0 M-72 15 l4 4 l4 -4" fill="none" stroke="{CREAM}" stroke-width="2.6"/><path d="M78 -6 C98 -4 92 30 62 31 H6" fill="none" stroke="#6b6862" stroke-width="2.4"/><path d="M-56 38 H-22" stroke="{INK}" stroke-width="16"/></g>')


def cart(s, x, y, w=230):
    """A flat cart with two wheels and a handle. (x, y) is the middle between its wheels on the ground. Returns the height of its floor."""
    s.line(x + w / 2, y - 50, x + w / 2 + 66, y - 84, DARK, 9)
    s.rect(x - w / 2, y - 58, w, 18, WOOD, DARK, 2.8, r=3)
    for u in (x - w * .3, x + w * .3):
        s.add(f'<circle cx="{u}" cy="{y - 24}" r="24" fill="#c98f4e" stroke="{DARK}" stroke-width="5"/><path d="M{u - 24} {y - 24} h48 M{u} {y - 48} v48 M{u - 17} {y - 41} l34 34 M{u - 17} {y - 7} l34 -34" stroke="{DARK}" stroke-width="2.6"/><circle cx="{u}" cy="{y - 24}" r="5" fill="{BRASS}" stroke="{DARK}" stroke-width="2"/>')
    return y - 58
