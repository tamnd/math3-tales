"""The things of Chapter 3 that the shared file market.py does not have: the store with its long shelf,
bowls, the torch, paper suns, the prints of a hen with five toes, and the village coins.

Each function with s as its first parameter draws on that Sheet. The others return SVG for s.add(...).
"""
from math import cos, pi, radians, sin

from market import CREAM, DARK, GOLD, INK, LIGHT, WOOD, egg

NIGHT = '#4a4864'


def store(s, ground=310, shelf=None, night=False, posts=(120, 420)):
    """The inside of the store: a wall of boards, a floor, and the long shelf with its upper edge at y = shelf. It goes on at both sides of the picture."""
    wall, seam, floor = (NIGHT, '#3d3b55', '#383650') if night else ('#ecdcbd', '#d9c39a', '#cba97a')
    s.rect(0, 0, s.w, s.h, wall)
    for x in range(46, s.w, 62):
        s.line(x, 0, x, ground, seam, 2)
    s.rect(0, ground, s.w, s.h - ground, floor)
    s.line(0, ground, s.w, ground, '#2c2a3f' if night else DARK, 2.4)
    if shelf is not None:
        plank(s, shelf, posts, night)


def plank(s, y, posts=(120, 420), night=False):
    """One board of the long shelf with its brackets. Things stand on it at y."""
    fill, edge = ('#6a5a5c', '#2c2a3f') if night else (WOOD, DARK)
    for x in posts:
        s.path(f'M{x} {y + 12} v34 l30 -34', stroke=edge, width=6, opacity=0, extra='stroke-linejoin="round"')
    s.rect(-6, y, s.w + 12, 14, fill, edge, 2.4)


def bowl(x, y, k=1.0, eggs=0, cat=False):
    """A blue bowl from the side, 140 x 84 times k. One looks into it and counts 0 to 8 eggs.

    (x, y) is the middle of its base. cat: the black cat lies in it."""
    assert 0 <= eggs <= 8 and not (eggs and cat)
    rows = [(eggs, 0)] if eggs <= 3 else [(eggs // 2, -11.5), (eggs - eggs // 2, 11.5)]
    lying = ''.join(egg((i - (m - 1) / 2) * 24, -58 + d, .62) for m, d in rows for i in range(m))
    back = ('<path d="M-52 -58 Q-56 -94 -22 -96 Q20 -100 42 -84 Q58 -72 54 -58 Z" fill="#26241f"/>'
            '<path d="M-46 -80 L-50 -108 L-33 -95 L-18 -109 L-15 -84 Z" fill="#26241f"/>'
            '<path d="M-42 -80 q4 4 8 0 M-29 -80 q4 4 8 0" fill="none" stroke="#f7f4ea" stroke-width="1.8" stroke-linecap="round"/>'
            '<path d="M50 -66 Q74 -66 66 -40" fill="none" stroke="#26241f" stroke-width="8" stroke-linecap="round"/>') if cat else ''
    front = f'<path d="M-68 -54 Q0 -14 68 -54 Q60 0 24 0 H-24 Q-60 0 -68 -54 Z" fill="#5b93bd" stroke="{INK}" stroke-width="2.4"/>' if cat else ''
    return (f'<g transform="translate({x} {y}) scale({k})" stroke-linejoin="round">'
            f'<path d="M-70 -58 Q-62 0 -24 0 H24 Q62 0 70 -58 Z" fill="#5b93bd" stroke="{INK}" stroke-width="2.4"/>'
            f'<ellipse cy="-58" rx="70" ry="28" fill="#7fb0d3" stroke="{INK}" stroke-width="2.4"/>'
            f'<ellipse cy="-57" rx="61" ry="23" fill="#3f6f94" stroke="{INK}" stroke-width="1.2"/>{lying}{back}{front}'
            '<path d="M-50 -22 Q0 -4 50 -22" fill="none" stroke="#fff" stroke-width="3.4" stroke-dasharray="1 9" stroke-linecap="round"/></g>')


def bowl_top(s, x, y, r):
    """The same bowl from above."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7fb0d3" stroke="{INK}" stroke-width="2.6"/>'
          f'<circle cx="{x}" cy="{y}" r="{r - 11}" fill="#3f6f94" stroke="{INK}" stroke-width="1.4"/>')


def torch(x, y, k=1.0, turn=0, on=True):
    """An electric torch, 74 k long, from its end at (x, y). turn is in degrees: 0 shines to the right, 90 up."""
    beam = '<path d="M74 -12 L150 -34 V34 L74 12 Z" fill="#ffe9a8" stroke="none" opacity=".5"/>' if on else ''
    return (f'<g transform="translate({x} {y}) rotate({-turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round">{beam}'
            f'<rect x="0" y="-8" width="50" height="16" rx="4" fill="#c9503f"/>'
            '<path d="M48 -8 L62 -14 H74 V14 H62 L48 8 Z" fill="#b9bcbb"/>'
            f'<rect x="71" y="-13" width="6" height="26" rx="2" fill="{"#fff3c4" if on else "#8a8d8c"}"/>'
            f'<rect x="18" y="-11" width="12" height="5" rx="2" fill="{CREAM}"/></g>')


def shining(x, y, k=1.0, yolks=2, glow=True):
    """An egg with a light behind it: one sees its yolks through the shell. Its size is that of market.egg. glow: the light goes round it too."""
    at = {1: (0,), 2: (-5.6, 5.6)}[yolks]
    halo = ''.join(f'<circle r="{r}" fill="#ffe08a" opacity="{o}"/>' for r, o in ((40, .18), (32, .25), (25, .35))) if glow else ''
    yolk = ''.join(f'<circle cx="{a}" cy="{4 - a * .35:.1f}" r="5" fill="#ee7d12"/>'
                   f'<circle cx="{a - 1.2}" cy="{2.6 - a * .35:.1f}" r="1.7" fill="#ffc46b"/>' for a in at)
    return (f'<g transform="translate({x} {y}) scale({k})">{halo}'
            f'<path d="M0 -17.5 C8 -17.5 13.5 -4 13.5 4 C13.5 12 8 17.5 0 17.5 C-8 17.5 -13.5 12 -13.5 4 C-13.5 -4 -8 -17.5 0 -17.5 Z" '
            'fill="#ffd58c" stroke="#d08a2e" stroke-width="1.4"/>'
            f'<path d="M0 -14 C6 -14 10 -3 10 4 C10 10 6 14 0 14 C-6 14 -10 10 -10 4 C-10 -3 -6 -14 0 -14 Z" fill="#ffe7b4"/>{yolk}</g>')


def sun(x, y, r=12.0, turn=0):
    """A sun of yellow paper with ten points; r is its outer radius."""
    points = ' '.join(f'{(r if i % 2 == 0 else r * .74) * sin(pi * i / 10):.1f},{-(r if i % 2 == 0 else r * .74) * cos(pi * i / 10):.1f}' for i in range(20))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn})">'
            f'<polygon points="{points}" fill="#f9c62f" stroke="#a8700f" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<circle r="{r * .42:.1f}" fill="#ffe27a"/></g>')


# ---- the prints: three toes forward and two back, as the Dorking has them
TOES = ((-38, 40), (0, 47), (38, 40), (170, 24), (232, 27))         # the direction of each toe of a right foot, 0 = forward, and its length. The fifth toe is on the inner side
assert len(TOES) == 5


def toes(x, y, k=1.0, turn=0, side=1):
    """The tips of the five toes of a print with its middle at (x, y). turn is in degrees to the right, and side = -1 is the left foot."""
    return [(x + k * n * sin(radians(side * a + turn)), y - k * n * cos(radians(side * a + turn))) for a, n in TOES]


def footprint(x, y, k=1.0, turn=0, side=1, colour='#8f6a35'):
    """The print of one foot with five toes, about 64 x 76 times k, pressed into sand."""
    g = f'<g stroke-linecap="round" stroke="{colour}">'
    for a, b in toes(x, y, k, turn, side):
        g += (f'<path d="M{x:.1f} {y:.1f} L{a:.1f} {b:.1f}" stroke-width="{7.5 * k:.1f}"/>'
              f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{3.2 * k:.1f}" stroke-width="{4 * k:.1f}" fill="{colour}"/>')
    return g + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5 * k:.1f}" fill="{colour}"/></g>'


def sand(s, x=0, y=0, w=None, h=None):
    """Wet sand from above."""
    w, h = w or s.w, h or s.h
    s.rect(x, y, w, h, '#e0c68f')
    for i in range(w * h // 3600):
        a, b = x + (i * 97 + 31) % w, y + (i * 61 + 17) % h
        s.path(f'M{a} {b} h{4 + i % 5}', stroke='#c9aa6c', width=2.4, opacity=0, extra='stroke-linecap="round"')


# ---- the money of the village: 1 is the largest, 10 is the smallest
SIZE = {1: 30, 2: 26, 5: 25, 10: 14}


def coin(x, y, value, k=1.0, felt=False):
    """One coin: 2 has a hole, 5 has a wavy edge, 10 is tiny and golden. felt: only its outline, as fingers feel it in the dark."""
    r = SIZE[value]
    fill, edge = {1: ('#a8683c', '#6b3d1c'), 2: ('#d8cfa8', '#7d7248'), 5: ('#cfd6da', '#66737a'), 10: (GOLD, '#8a6210')}[value]
    if felt:
        fill, edge = '#5d5a7c', '#f3e6c4'
    if value == 5:
        rim = [(r + 2.6 * cos(10 * t), t) for t in (2 * pi * i / 120 for i in range(120))]
        points = ' '.join(f'{d * sin(t):.1f},{-d * cos(t):.1f}' for d, t in rim)
        body = (f'<polygon points="{points}" fill="{fill}" stroke="{edge}" stroke-width="2.4" stroke-linejoin="round"/>'
                f'<circle r="{r - 7}" fill="none" stroke="{edge}" stroke-width="1.3"/>')
    elif value == 2:
        body = (f'<path d="M{-r} 0 A{r} {r} 0 1 0 {r} 0 A{r} {r} 0 1 0 {-r} 0 Z M-8 0 A8 8 0 1 1 8 0 A8 8 0 1 1 -8 0 Z" '
                f'fill="{fill}" fill-rule="evenodd" stroke="{edge}" stroke-width="2.4"/>'
                f'<circle r="{r - 6}" fill="none" stroke="{edge}" stroke-width="1.3"/>')
    else:
        body = f'<circle r="{r}" fill="{fill}" stroke="{edge}" stroke-width="2.4"/><circle r="{r - 4.5}" fill="none" stroke="{edge}" stroke-width="1.3"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{body}</g>'


def big_hand(x, y, k=1.0, turn=0, skin='#f0cba8', sleeve='#2f6f8f'):
    """A hand with a pointing finger from above, and its sleeve. The tip of the finger is at (x, y); turn 0 points up, 90 to the right."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round">'
            f'<path d="M-22 84 L-26 150 H30 L26 84 Z" fill="{sleeve}"/>'
            f'<path d="M-6 6 Q0 -4 7 6 L9 40 Q16 32 22 40 Q30 44 28 58 L26 84 Q0 94 -20 84 Q-28 66 -24 54 Q-20 46 -8 50 Z" fill="{skin}"/>'
            '<path d="M9 40 V56 M19 42 V58" fill="none"/></g>')


def open_hand(x, y, k=1.0, turn=0, side=1, skin='#f0cba8', sleeve='#2f6f8f'):
    """An open hand that lies on the table, from above, 104 x 170 times k with its sleeve. One counts five fingers, the thumb too.

    (x, y) is the middle of the palm.
    side = 1 is a right hand with its back up: the thumb is at the left. turn 0: the fingers point up, and it turns to the right."""
    fingers = [(-20, -24, -28, -66), (-7, -28, -9, -78), (8, -27, 11, -74), (22, -22, 30, -60), (-22, 8, -50, -18)]
    assert len(fingers) == 5
    g = (f'<g transform="translate({x} {y}) rotate({turn}) scale({k * side} {k})" stroke-linecap="round" stroke-linejoin="round">'
         f'<path d="M-20 34 L-24 84 H24 L20 34 Z" fill="{sleeve}" stroke="{INK}" stroke-width="2.2"/>')
    for width, colour in ((18.5, INK), (14.5, skin)):
        g += ''.join(f'<path d="M{a} {b} L{c} {d}" stroke="{colour}" stroke-width="{width}"/>' for a, b, c, d in fingers)
        g += f'<rect x="-24" y="-30" width="48" height="66" rx="18" fill="{skin}" stroke="{colour}" stroke-width="{2.2 if colour == INK else 0}"/>'
    return g + '</g>'


def ladder(x1, y1, x2, y2, w=44, steps=8):
    """A ladder that leans from its foot (x1, y1) to its top (x2, y2)."""
    g = f'<g stroke="{DARK}" stroke-linecap="round">'
    for i in range(1, steps + 1):
        t = i / (steps + 1)
        a, b = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        g += f'<path d="M{a - w / 2:.1f} {b:.1f} h{w}" stroke-width="8"/><path d="M{a - w / 2:.1f} {b:.1f} h{w}" stroke-width="4" stroke="{LIGHT}"/>'
    for d in (-w / 2, w / 2):
        g += f'<path d="M{x1 + d} {y1} L{x2 + d} {y2}" stroke-width="11"/><path d="M{x1 + d} {y1} L{x2 + d} {y2}" stroke-width="6.5" stroke="{WOOD}"/>'
    return g + '</g>'
