"""The things of S4 Chapter 8 that figs/lighthouse.py does not have: the camera, the lamp seen near, the dancers of tin, seconds on a line, a cat that walks."""
# ruff: noqa: E501
import re
from math import cos, radians, sin

import kit
from lighthouse import BRASS, CREAM, DARK, FLASH, GOLD, INK, NIGHT, RED, RUST, WOOD, _at, _words

DIM, TINPLATE = '#3c4f70', '#dfe7ea'


def top_room(s, floor=300):
    """The room of glass on step 1000 at night: panes, stars, a floor of boards."""
    s.rect(0, 0, s.w, s.h, NIGHT)
    for i in range(34):
        s.dot((i * i * 37 + i * 211 + 30) % s.w, (i * i * 23 + i * 61 + 40) % (floor - 70), '#fdf3d0', 1.5 + (i % 3) * .5)
    for x in range(10, s.w + 1, 170):
        s.line(x, 0, x, floor, '#55688a', 6)
    s.line(0, 24, s.w, 24, '#55688a', 6)
    s.rect(0, floor, s.w, s.h - floor, '#8d7a5e')
    s.line(0, floor, s.w, floor, DARK, 2.4)
    for y in range(floor + 22, s.h, 22):
        s.line(0, y, s.w, y, '#75654d', 1.6)


def lamp(x, y, k=1.0, on=False):
    """The big lamp seen near, on a brass foot, 170 k high. (x, y) is the middle of the foot."""
    g = f'<path d="M-30 0 H30 L20 -14 H-20 Z" fill="{DARK}"/><path d="M0 -14 V-58" stroke-width="12"/><path d="M-36 -58 H36 L44 -76 H-44 Z" fill="{BRASS}"/><ellipse cy="-118" rx="40" ry="46" fill="{FLASH if on else "#8796a0"}"/>'
    g += f'<path d="M-35 -140 H35 M-39 -124 H39 M-39 -108 H39 M-34 -92 H34" fill="none" stroke="{RUST if on else "#5f6d77"}" stroke-width="2.4"/><path d="M-16 -162 Q0 -176 16 -162 Z" fill="{BRASS}"/>'
    return _at(x, y, k, g)


def sheet_on_wall(s, x, y, w, h, lit=False):
    s.line(x - 12, y, x + w + 12, y, '#b0a58c', 5)
    s.rect(x, y, w, h, '#fff7d6' if lit else '#aeb9cc', DARK, 2.2)
    for i in range(4):
        s.rect(x + 14 + i * (w - 40) / 3, y - 9, 9, 20, '#e0c48c', DARK, 1.4, r=2)


def shadow(x, y, k=1.0, colour='#4b4a55'):
    """The shadow of the cat that sits: a cat without an eye."""
    return kit.cat(x, y, k, colour) + f'<circle cx="{x + 6 * k:.1f}" cy="{y - 44 * k:.1f}" r="{2.6 * k:.1f}" fill="{colour}"/>'


def silhouette(svg, colour='#4b4a55'):
    """The same drawing in one colour: the shadow of a thing or of a person."""
    return re.sub(r'(fill|stroke)="(#[0-9a-fA-F]+)"', rf'\1="{colour}"', svg)


def stool(x, y, k=1.0):
    """60 k high; something sits on it at y - 60 k."""
    return _at(x, y, k, f'<path d="M-20 -54 L-30 0 M20 -54 L30 0 M-25 -24 H25" fill="none" stroke="{DARK}" stroke-width="9"/><path d="M-20 -54 L-30 0 M20 -54 L30 0 M-25 -24 H25" fill="none" stroke="{WOOD}" stroke-width="5"/><rect x="-36" y="-62" width="72" height="11" rx="4" fill="{WOOD}"/>')


def camera(x, y, k=1.0, second='', legs=True):
    """The camera that clicks alone: a box on three legs, with its dial on the side. (x, y) is the foot, 150 k high. It looks to the right."""
    g = f'<path d="M-4 -72 L-30 0 M4 -72 L30 0 M0 -72 V-4" fill="none" stroke="{WOOD}" stroke-width="6"/>' if legs else ''
    g += f'<path d="M36 -126 L58 -134 V-90 L36 -98 Z" fill="{DARK}"/><rect x="-40" y="-146" width="78" height="68" rx="6" fill="#8a4b2f"/><circle cx="-2" cy="-112" r="27" fill="{CREAM}"/>'
    g += ''.join(f'<path d="M{-2 + 22 * cos(radians(a)):.1f} {-112 + 22 * sin(radians(a)):.1f} L{-2 + 26 * cos(radians(a)):.1f} {-112 + 26 * sin(radians(a)):.1f}" stroke-width="1.6"/>' for a in range(0, 360, 30))
    return _at(x, y, k, g + (_words(-2, -103, second, 27) if second else ''))


def photo(s, x, y, a, inside=None):
    """A picture from the camera, a x a with a white edge. inside(x0, y0, b) draws on the b x b field; without it the field is black."""
    e = a * .07
    s.rect(x + 4, y + 5, a, a * 1.1, '#00000030', r=3)
    s.rect(x, y, a, a * 1.1, '#fff', DARK, 2.2, r=3)
    b = a - 2 * e
    s.rect(x + e, y + e, b, b, '#15181f', DARK, 1.6)
    if inside:
        inside(x + e, y + e, b)


def spark(x, y, r=13):
    """A flash on a line of seconds."""
    g = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{FLASH}" stroke="{RUST}" stroke-width="2"/>'
    return g + ''.join(f'<path d="M{x + (r + 4) * cos(t):.1f} {y + (r + 4) * sin(t):.1f} L{x + (r + 10) * cos(t):.1f} {y + (r + 10) * sin(t):.1f}" stroke="{RUST}" stroke-width="3" stroke-linecap="round"/>' for t in (radians(22.5 + 45 * i) for i in range(8)))


def card(s, x, y, words='', w=54, h=40, fill='#fff', size=22, edge=INK):
    """A small card with its middle at (x, y)."""
    s.rect(round(x - w / 2, 1), round(y - h / 2, 1), w, h, fill, edge, 2, r=6)
    if words != '':
        s.text(x, y + size * .36, words, size=size, bold=True)


COLOURS = ('#cf4a3c', '#2f6f8f', '#4d7c5a', '#a06a1e', '#8a8f96', '#7a4a72')


def dancer(x, y, number, colour=0, k=1.0, left=-40, right=-40, faint=False, turned=False):
    """A dancer of tin, 108 k high, with a number on the skirt. left, right: the angle of the arms, 0 = to the side, 90 = up. The hands are 40 k from the middle line.
    turned: seen in a mirror, so the key at the side is at the other side and the number is left out by the writer."""
    c = COLOURS[colour % len(COLOURS)]
    hand = lambda a, side: (side * (11 + 30 * cos(radians(a))), -68 - 30 * sin(radians(a)))     # noqa: E731
    g = '<path d="M-9 -16 V-3 h-5 M9 -16 V-3 h5" fill="none" stroke-width="5"/>'
    for a, side in ((left, -1), (right, 1)):
        u, v = hand(a, side)
        g += f'<path d="M{side * 9} -68 L{u:.1f} {v:.1f}" fill="none" stroke="{DARK}" stroke-width="9"/><path d="M{side * 9} -68 L{u:.1f} {v:.1f}" fill="none" stroke="{c}" stroke-width="5"/><circle cx="{u:.1f}" cy="{v:.1f}" r="4.6" fill="{TINPLATE}"/>'
    g += f'<path d="M-10 -72 H10 L31 -18 Q0 -8 -31 -18 Z" fill="{c}"/><circle cy="-86" r="15" fill="{TINPLATE}"/><path d="M-9 -98 Q0 -112 9 -98 Z" fill="{c}"/><circle cx="-5" cy="-87" r="1.8" fill="{INK}" stroke="none"/><circle cx="5" cy="-87" r="1.8" fill="{INK}" stroke="none"/><path d="M-3 -80 h6" stroke-width="1.6"/>'
    if number != '':
        g += f'<rect x="{-20 if len(str(number)) > 1 else -14}" y="-50" width="{40 if len(str(number)) > 1 else 28}" height="31" rx="6" fill="#fff" stroke-width="1.8"/>' + _words(0, -25, number, 27)
    return ('<g opacity=".55">' if faint else '<g>') + _at(x, y, k, g) + '</g>'


def walking(x, y, k=1.0, look=1, c='#26241f', high=False):
    """Euclid walks. (x, y) is the ground below his middle; he is 100 k long with the head, and 62 k high. high: the tail stands up."""
    tail = 'M-34 -34 C-50 -40 -46 -62 -54 -70' if high else 'M-34 -34 C-52 -34 -54 -50 -66 -48'
    g = f'<path d="{tail}" fill="none" stroke="{c}" stroke-width="6"/><path d="M-36 -40 Q0 -48 26 -42 L28 -20 Q-4 -14 -36 -20 Z" fill="{c}"/><path d="M-30 -22 L-36 -1 M-20 -22 L-16 -1 M14 -22 L8 -1 M23 -22 L29 -1" stroke="{c}" stroke-width="7" fill="none"/>'
    g += f'<circle cx="38" cy="-46" r="12" fill="{c}"/><path d="M29 -52 L29 -66 L38 -57 Z M40 -57 L48 -64 L48 -50 Z" fill="{c}"/><circle cx="42" cy="-47" r="1.8" fill="{kit.PAPER}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look:.3f} {k:.3f})" stroke-linecap="round" stroke-linejoin="round">{g}</g>'


def crown(x, y, k=1.0):
    """A paper crown; (x, y) is the middle of its lower edge."""
    return _at(x, y, k, f'<path d="M-15 0 L-18 -19 L-8 -9 L0 -23 L8 -9 L18 -19 L15 0 Z" fill="{GOLD}"/><path d="M-14 -3 H14" stroke="{RED}" stroke-width="2"/>')


def loaf(x, y, k=1.0, c='#26241f'):
    """Euclid lies flat with his eyes shut. (x, y) is the ground below his middle; he covers 200 k to the sides and is 78 k high."""
    g = f'<path d="M-92 -12 C-118 -14 -112 10 -84 2" fill="none" stroke="{c}" stroke-width="12"/><path d="M-96 0 C-106 -50 -58 -66 -8 -60 C30 -58 74 -44 80 0 Z" fill="{c}"/>'
    g += f'<path d="M44 -52 L42 -80 L62 -66 Z M70 -66 L90 -78 L88 -48 Z" fill="{c}"/><ellipse cx="66" cy="-40" rx="28" ry="26" fill="{c}"/><path d="M54 -42 q5 5 10 0 M72 -42 q5 5 10 0" fill="none" stroke="{kit.PAPER}" stroke-width="2.4"/><path d="M52 -3 H96" stroke="{c}" stroke-width="13"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f})" stroke-linecap="round" stroke-linejoin="round">{g}</g>'


def glass(s, x, y, a=30):
    """A small square mirror; (x, y) is its upper left corner."""
    s.rect(x, y, a, a, '#d3e6ee', BRASS, 2.6, r=2)
    s.path(f'M{x + a * .2:.1f} {y + a * .55:.1f} l{a * .32:.1f} {-a * .32:.1f} M{x + a * .32:.1f} {y + a * .78:.1f} l{a * .42:.1f} {-a * .42:.1f}', stroke='#fff', width=2.4, opacity=0)


def box(x, y, k, number):
    """The music box with a handle and a dial, 130 k wide. (x, y) is the middle of its base."""
    g = f'<path d="M66 -52 H84 V-74" fill="none" stroke-width="7"/><circle cx="84" cy="-78" r="8" fill="{GOLD}"/><rect x="-66" y="-96" width="132" height="96" rx="6" fill="#8f2d3a"/><rect x="-72" y="-108" width="144" height="16" rx="5" fill="{BRASS}"/>'
    g += f'<rect x="-36" y="-74" width="72" height="50" rx="8" fill="{CREAM}"/><path d="M-56 -84 v60 M56 -84 v60" stroke="{GOLD}" stroke-width="3"/><text x="0" y="-36" font-size="34" font-weight="600" text-anchor="middle" fill="{INK}" stroke="none">{number}</text>'
    return _at(x, y, k, g)
