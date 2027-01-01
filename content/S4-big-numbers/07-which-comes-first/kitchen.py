"""The things of Tibor's kitchen that figs/lighthouse.py does not have: cups, glasses, trays, tables, hands round a sum, notes, pancakes, fruit, napkins and calculators.

(x, y) is the middle of the lower edge of a thing that stands, and k is a scale. Each thing looks the same in every tale of the chapter.
"""
# ruff: noqa: E501
from math import cos, pi, sin

import kit
from lighthouse import BRASS, CREAM, DARK, INK, RUST, WOOD, guest

SKIN, EDGE = kit.SKIN, '#8a5f3c'
TONES = ('#f0cba8', '#d9a273', '#b98058', '#f3d6bb')
COATS = ('#7c8f9b', '#a8685a', '#6f8f6a', '#b99a5b', '#8a7a9b', '#c98a57', '#5f7f8f', '#b5626f')
HAIRS = ('#5a4632', '#d9b25a', '#8d8a86', '#2f2320', '#a8492e', '#e9e6de')


def at(x, y, k, body, turn=0, line=1.8):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="{line}" stroke-linejoin="round" stroke-linecap="round">{body}</g>'


def cup(x, y, k=1.0, full=True):
    """A white cup with a blue line, 30 wide without its handle and 24 high."""
    return at(x, y, k, '<path d="M14 -19 q12 0 9 8 q-3 7 -12 6" fill="none" stroke-width="3.4"/>'
              f'<path d="M-15 -22 H15 Q15 -2 7 0 H-7 Q-15 -2 -15 -22 Z" fill="#fff"/><path d="M-14 -13 Q0 -10 14 -13" fill="none" stroke="#2f6f8f" stroke-width="2.6"/>'
              f'<ellipse cy="-22" rx="15" ry="3.6" fill="{"#9a5a2c" if full else "#e8e4da"}"/>')


def glass(x, y, k=1.0, full=True):
    """A tall glass of lemonade, 20 wide and 38 high, with a straw, so that nobody takes it for a cup."""
    return at(x, y, k, '<path d="M2 -6 L10 -50" stroke="#cf4a3c" stroke-width="3.4"/><path d="M-11 -38 H11 L8 0 H-8 Z" fill="#eef6f8"/>'
              + ('<path d="M-10 -29 H10 L7.6 -2 H-7.6 Z" fill="#f2cf4a" stroke="none"/>' if full else '') + '<path d="M-11 -38 H11 L8 0 H-8 Z" fill="none"/>')


def tray(x, y, cups=4, k=1.0, full=True, gap=38):
    """A wooden tray with cups in a row. It is gap * cups + 22 wide and 36 high."""
    w = gap * cups + 22
    return at(x, y, k, f'<path d="M{-w / 2 - 9} -15 q0 -7 9 -7 M{w / 2 + 9} -15 q0 -7 -9 -7" fill="none" stroke-width="4"/>') + ''.join(
        cup(x + (gap * (i - (cups - 1) / 2) - 3) * k, y - 9 * k, k, full) for i in range(cups)) + at(
        x, y, k, f'<path d="M{-w / 2 - 9} -15 L{-w / 2 + 2} 0 H{w / 2 - 2} L{w / 2 + 9} -15 L{w / 2 + 4} -8 H{-w / 2 - 4} Z" fill="{WOOD}"/>')


def bare_tray(x, y, places=6, k=1.0, gap=38):
    """The same tray without cups, as wide as if it had some."""
    w = gap * places + 22
    return at(x, y, k, f'<path d="M{-w / 2 - 9} -15 q0 -7 9 -7 M{w / 2 + 9} -15 q0 -7 -9 -7" fill="none" stroke-width="4"/>'
              f'<path d="M{-w / 2 - 9} -15 L{-w / 2 + 2} 0 H{w / 2 - 2} L{w / 2 + 9} -15 L{w / 2 + 4} -8 H{-w / 2 - 4} Z" fill="{WOOD}"/>')


def table(s, x, y, w, h=70, cloth=None):
    """A table from the side. (x, y) is the middle of the edge on which things stand, and h is its height."""
    for side in (-1, 1):
        s.rect(x + side * (w / 2 - 26) - 7, y + 8, 14, h - 8, WOOD, DARK, 2)
    s.rect(x - w / 2, y, w, 13, WOOD, DARK, 2.2, r=3)
    if cloth:
        s.path(f'M{x - w / 2 + 14} {y} H{x + w / 2 - 14} V{y + 26} ' + ' '.join(f'q{-(w - 28) / 16:.2f} 12 {-(w - 28) / 8:.2f} 0' for _ in range(8)) + ' Z', fill=cloth, stroke=DARK, width=1.8)


def hand(x, y, k=1.0, side=-1, coat='#d9a41c'):
    """One hand that lies on paper and is bent round something, 150 k high. side -1: the left one, like (, and 1: the right one, like ). (x, y) is the middle of the hollow."""
    finger = lambda d, w, c: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'  # noqa: E731
    fingers = ['M-34 26 C-44 -10 -36 -46 -6 -66', 'M-28 24 C-34 -6 -26 -38 2 -56', 'M-22 24 C-25 0 -17 -28 9 -44', 'M-16 26 C-18 8 -10 -14 12 -30']
    g = f'<path d="M-46 96 L-40 52 L-4 52 L2 96 Z" fill="{coat}"/>' + f'<path d="M-42 30 Q-38 62 -22 62 Q-2 62 -6 34 L-10 18 H-40 Z" fill="{SKIN}" stroke="{EDGE}"/>'
    for d in fingers:
        g += finger(d, 15, EDGE) + finger(d, 11.5, SKIN)
    thumb = 'M-12 48 C4 46 10 40 16 30'
    g += finger(thumb, 15, EDGE) + finger(thumb, 11.5, SKIN) + f'<path d="M-38 30 Q-34 56 -22 57 Q-10 56 -11 42 L-12 26 H-36 Z" fill="{SKIN}" stroke="none"/>'
    return f'<g transform="translate({x} {y}) scale({-side * k} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{g}</g>'


def note(s, x, y, w, h, words='', size=40, turn=0, colour='#fffdf6'):
    """A sheet of paper with one line of writing in its middle. (x, y) is its middle."""
    s.add(f'<g transform="rotate({turn} {x} {y})">')
    s.rect(x - w / 2 + 4, y - h / 2 + 5, w, h, '#00000022', r=3)
    s.rect(x - w / 2, y - h / 2, w, h, colour, DARK, 1.8, r=3)
    if words:
        s.text(x, y + size * .35, words, size=size, bold=True)
    s.add('</g>')


def slate(s, x, y, w, h, lines=(), size=30, colour='#fff'):
    """Tibor's slate with a wooden frame. (x, y) is its upper left corner. The lines stand under each other."""
    s.rect(x - 9, y - 9, w + 18, h + 18, WOOD, DARK, 2.2, r=6)
    s.rect(x, y, w, h, '#3d4a4d', DARK, 1.6)
    step = h / (len(lines) or 1)
    for i, words in enumerate(lines):
        s.text(x + w / 2, y + step * (i + .5) + size * .35, words, colour, size=size, bold=True)


def visitor(x, y, i=0, k=1.0, look=1):
    """One of the visitors from the waist up, 64 high, with a coat and hair of their own and no name."""
    c, hair, skin = COATS[i % 8], HAIRS[(i * 5 + i // 6) % 6], TONES[(i * 3) % 4]
    top = (f'<path d="M-15 -50 C-16 -70 15 -72 15 -51 Z" fill="{hair}"/>', f'<path d="M-16 -44 C-20 -72 16 -74 16 -50 C6 -52 -4 -54 -8 -40 Z" fill="{hair}"/>',
           f'<path d="M-15 -52 C-16 -68 15 -69 15 -52 Z" fill="{RUST if i % 2 else "#3f4a4d"}"/><path d="M-17 -52 H20" stroke-width="4.5"/>')[i % 3]
    return f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-21 0 Q-22 -32 0 -33 Q22 -32 21 0 Z" fill="{c}"/><circle cy="-48" r="14.5" fill="{skin}"/>{top}<path d="M3 -47 h.1 M10 -47 h.1" stroke-width="3.6"/><path d="M3 -40 q4 3 7 0" fill="none"/></g>'


def sitter(x, y, i=0, k=1.0, look=1):
    """The same visitor on a bench, seen from the front: y is the height of the seat, and the shoes stand 36 k below it. Draw the bench first."""
    legs = ''.join(f'<path d="M{u} -4 V30" stroke="{INK}" stroke-width="15"/><path d="M{u} -4 V30" stroke="#5a5f6b" stroke-width="12"/><path d="M{u - 8} 36 q0 -9 8 -9 q8 0 8 9 Z" fill="#4a3626"/>' for u in (-9, 9))
    return at(x, y, k, legs, line=1.6) + visitor(x, y, i, k, look)


def cook(x, y, k=1.0, look=1, arm=None):
    """Tibor of figs/lighthouse.py. Here his arm has a brown edge and only small spots of flour: all in white, his forearm looks like a loose rolling pin."""
    white, body = f'stroke="{kit.PAPER}" stroke-width="11"', guest('tibor', x, y, k, look, arm)
    assert white in body
    body = body.replace(white, f'stroke="{EDGE}" stroke-width="10.4"')
    for r in ('3.4', '3', '3.8'):
        body = body.replace(f'r="{r}" fill="#fff" stroke="none"', 'r="1.3" fill="#fff" stroke="none"')
    return body


def pancake(x, y, k=1.0, w=92):
    """One pancake from the side, 11 k high, for a stack."""
    return at(x, y, k, f'<path d="M{-w / 2} -5 q0 -6 7 -6 H{w / 2 - 7} q7 0 7 6 q0 5 -7 5 H{-w / 2 + 7} q-7 0 -7 -5 Z" fill="#e0a552"/><path d="M{-w / 2 + 8} -8.5 H{w / 2 - 8}" stroke="#a86424" stroke-width="2.4"/>', line=1.5)


def flat(x, y, k=1.0, gone=False):
    """One pancake from above, 44 k wide; gone: only the place where it lay."""
    if gone:
        return at(x, y, k, '<circle r="20" fill="#fff" fill-opacity=".55" stroke="#8a7a62" stroke-dasharray="5 5"/>')
    return at(x, y, k, '<circle r="21" fill="#e0a552"/><circle r="15" fill="#c98332" stroke="none"/><path d="M-8 -6 q4 -5 9 -3 M2 8 q5 0 8 -5" fill="none" stroke="#e9bf7c" stroke-width="3"/>')


def apple(x, y, k=1.0, red=True):
    """A red or a green apple, 30 wide and 30 high. The green ones have no leaf and a white shine, so the colour is not the only sign."""
    c = '#cf4a3c' if red else '#8fb84a'
    more = '<path d="M1 -27 q9 -8 13 -2 q-7 6 -13 2 Z" fill="#4f8a5b" stroke-width="1.2"/>' if red else '<path d="M-9 -16 q-1 6 2 9" fill="none" stroke="#fff" stroke-width="3"/>'
    return at(x, y, k, f'<path d="M0 -23 C-6 -28 -16 -25 -15 -14 C-14 -4 -7 2 0 -1 C7 2 14 -4 15 -14 C16 -25 6 -28 0 -23 Z" fill="{c}"/><path d="M0 -23 q0 -5 3 -9" fill="none" stroke-width="2.4"/>{more}')


def bowl(x, y, k=1.0, inside=()):
    """A blue bowl, 96 wide. inside: apples as True (red) or False (green); up to six of them lie free above the edge."""
    spots = [(-28, -28), (0, -28), (28, -28), (-15, -52), (14, -52), (0, -75)]
    assert len(inside) <= len(spots)
    return ''.join(apple(x + a * k, y + b * k + 4 * k, k * .92, red) for (a, b), red in zip(spots, inside, strict=False)) + at(
        x, y, k, '<path d="M-48 -34 H48 Q44 0 16 0 H-16 Q-44 0 -48 -34 Z" fill="#5b86a8"/><path d="M-44 -23 H44" stroke="#dff0f4" stroke-width="3.4"/>')


def napkin(x, y, k=1.0, colour='#fdfefe'):
    """A paper napkin, 32 x 32 k, with a wavy edge and a blue pattern. Its middle is at (x, y)."""
    edge = 'M-15 -15 ' + 'q3.75 -4 7.5 0 ' * 4 + 'q4 3.75 0 7.5 ' * 4 + 'q-3.75 4 -7.5 0 ' * 4 + 'q-4 -3.75 0 -7.5 ' * 4 + 'Z'
    return at(x, y, k, f'<path d="{edge}" fill="{colour}"/><path d="M0 -14 V14 M-14 0 H14" fill="none" stroke="#b9cfdc" stroke-width="1.4"/>'
              + ''.join(f'<circle cx="{u}" cy="{v}" r="2.6" fill="#5f9cc0" stroke="none"/>' for u in (-7.5, 7.5) for v in (-7.5, 7.5)), line=1.4)


def pot(x, y, k=1.0, sign='?'):
    """Tibor's red pot with a sign in chalk on it, 108 wide and 74 high."""
    return at(x, y, k, '<path d="M-52 -46 h-12 M52 -46 h12" stroke-width="7"/><path d="M-50 -60 H50 V-14 Q50 0 34 0 H-34 Q-50 0 -50 -14 Z" fill="#c2410c"/><path d="M-55 -60 H55" stroke-width="7"/>'
              f'<text y="-13" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="46" font-weight="700" fill="#fff" stroke="none">{sign}</text>')


KEYS = ('7', '8', '9', '÷', '4', '5', '6', '×', '1', '2', '3', '−', '0', 'C', '=', '+')


def calculator(s, x, y, show='', k=1.0, hasty=True, press=()):
    """A calculator seen from the front, and (x, y) is its upper left corner. The hasty one is small and red, 150 x 218. The one that waits is large and blue, 190 x 262.
    press: the keys that somebody presses now."""
    w, h, body, top = (150, 218, '#c9533f', 46) if hasty else (190, 262, '#3f6f95', 56)
    g = [f'<rect width="{w}" height="{h}" rx="{14 if hasty else 20}" fill="{body}" stroke-width="2.6"/><rect x="12" y="13" width="{w - 24}" height="{top}" rx="5" fill="#dfe9cf"/>'
         f'<text x="{w - 20}" y="{13 + top * .76:.1f}" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="{top * .74:.0f}" font-weight="700" fill="{INK}" stroke="none">{show}</text>']
    a, b, r = (w - 24) / 4, (h - top - 30) / 4, 14 if hasty else 17
    for i, key in enumerate(KEYS):
        cx, cy = 12 + a * (i % 4 + .5), top + 20 + b * (i // 4 + .5)
        lit = key in press
        g.append(f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" rx="6" fill="{"#ffd65c" if lit else CREAM if key.isdigit() else "#e6d3b4"}" stroke-width="{3 if lit else 1.5}"/>'
                 f'<text x="{cx}" y="{cy + 6.5}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="19" font-weight="700" fill="{INK}" stroke="none">{key}</text>')
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2">{"".join(g)}</g>')
    return w * k, h * k


def roll(x, y, k=1.0):
    """A bread roll, 40 x 24."""
    return at(x, y, k, '<path d="M-20 -6 C-20 -22 -10 -25 0 -25 C10 -25 20 -22 20 -6 Q20 0 12 0 H-12 Q-20 0 -20 -6 Z" fill="#d79a4e"/><path d="M-9 -21 q3 5 0 9 M1 -22 q3 5 0 9 M10 -20 q3 4 0 8" fill="none" stroke="#f3d6a2" stroke-width="2.4"/>')


def mouth(x, y, k, look, high, mood):
    """Another mouth for kit.person or for Tibor: 'oh' or 'flat'. high: how high this person is (118 Oliver, 104 Alice, 160 Tibor). Draw it after the person."""
    hy = -high + 17
    form = f'<path d="M4 {hy + 8} h7" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>' if mood == 'flat' else f'<ellipse cx="7.5" cy="{hy + 8}" rx="2.3" ry="3" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({k * look} {k})"><ellipse cx="7.5" cy="{hy + 7.5}" rx="5.4" ry="3.2" fill="{SKIN}"/>{form}</g>'


def steam(x, y, k=1.0):
    return ''.join(f'<path d="M{x + d * k} {y} q{-5 * k} {-7 * k} 0 {-14 * k} t0 {-14 * k}" fill="none" stroke="#9aa5a8" stroke-width="{2.4 * k}" stroke-linecap="round"/>' for d in (-9, 3, 14))


def star(x, y, r=10, colour=BRASS):
    pts = ' '.join(f'{x + (r if i % 2 == 0 else r * .45) * sin(pi * i / 5):.1f},{y - (r if i % 2 == 0 else r * .45) * cos(pi * i / 5):.1f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{colour}" stroke="{INK}" stroke-width="1.4"/>'
