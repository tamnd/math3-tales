"""The pictures of A1 3.3. The bridges, the flat drawings and the letters are computed with the plates."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, RED, SOFT, WOOD, arrow, line, person, save, text

BRASS, FLOOR = '#d2ad55', '#9b958a'
TURN, HALF, UNTURN, PRESS = (0, -1, 1, 0), (.5, 0, 0, 1), (0, 1, -1, 0), (1, 0, 0, 0)


def go(m, p):
    """Send the point p through the machine with the plate m."""
    return m[0]*p[0]+m[1]*p[1], m[2]*p[0]+m[3]*p[1]


def shape(pts, ox, oy, u, fill, stroke=INK, w=2, extra=''):
    p = ' '.join(f'{ox+u*x:.1f},{oy-u*y:.1f}' for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def paper(ox, oy, u, x0, x1, y0, y1):
    """Squared paper with its two axes."""
    b = [f'<rect x="{ox+u*x0:.1f}" y="{oy-u*y1:.1f}" width="{u*(x1-x0):.1f}" height="{u*(y1-y0):.1f}" fill="#fff" stroke="{SOFT}"/>']
    b += [line(ox+u*x, oy-u*y0, ox+u*x, oy-u*y1, '#ddd8cb', 1) for x in range(x0, x1+1)]
    b += [line(ox+u*x0, oy-u*y, ox+u*x1, oy-u*y, '#ddd8cb', 1) for y in range(y0, y1+1)]
    return [*b, line(ox+u*x0, oy, ox+u*x1, oy, '#9a958a', 1.6), line(ox, oy-u*y0, ox, oy-u*y1, '#9a958a', 1.6)]


def plate(x, y, nums, s=1.0, cs=(INK,)*4):
    """A brass plate; (x, y) is its middle."""
    b = [f'<rect x="{x-33*s:.1f}" y="{y-26*s:.1f}" width="{66*s:.1f}" height="{52*s:.1f}" rx="3" fill="{BRASS}" stroke="{INK}" stroke-width="1.6"/>']
    return ''.join([*b, *(text(x+(-15+30*(i % 2))*s, y+(-4+22*(i//2))*s, str(n).replace('0.5', '½').replace('-', '−'), 20*s, cs[i]) for i, n in enumerate(nums))])


BRIDGE = ((0, 0), (-8, 0), (-8, -.5), (0, -.5))   # it lies over the moat


def bridge(ms, ox, oy, u):
    """The bridge after the machines ms, with its brass pieces and its arrow."""
    def f(p):
        for m in ms: p = go(m, p)
        return p
    b = [shape([f(p) for p in BRIDGE], ox, oy, u, '#e2bd6b', INK, 1.8)]
    for k in (2, 4, 6):
        (x1, y1), (x2, y2) = f((-k, 0)), f((-k, -.5))
        b.append(line(ox+u*x1, oy-u*y1, ox+u*x2, oy-u*y2, '#8d6f2c', 1.6))
    x, y = f((-8, 0))
    return [*b, arrow(ox, oy, ox+u*x, oy-u*y, RED, 3.4, 11)]


def castle(x, y, u):
    """The gate on the right of the axis, five squares high."""
    b = [f'<rect x="{x+3}" y="{y-5*u}" width="{2.6*u}" height="{5*u}" fill="#c7d3a8" stroke="{INK}" stroke-width="1.6"/>', *(f'<rect x="{x+3+k*u}" y="{y-5.6*u}" width="{.6*u}" height="{.6*u}" fill="#c7d3a8" stroke="{INK}" stroke-width="1.6"/>' for k in (0, 1, 2))]
    return [*b, f'<path d="M{x+3+.7*u} {y} v{-2*u} q{.6*u} {-.9*u} {1.2*u} 0 v{2*u} Z" fill="#6b5a4a" stroke="{INK}" stroke-width="1.2"/>']


# ---- 1: up again
b, u = [], 16
for r, (first, second) in enumerate(((UNTURN, HALF), (HALF, UNTURN))):
    oy, top = (160, 9) if r == 0 else (326, 6)
    for k, (ox, ms, x0) in enumerate(((160, (), -9), (400 if r == 0 else 440, (first,), -2 if r == 0 else -5), (640, (first, second), -2))):
        b += [*paper(ox, oy, u, x0, 3, -2, top), *castle(ox, oy, u), *bridge(ms, ox, oy, u)]
        if k: b += [plate((284, 540)[k-1]+(0, 12)[r]*(2-k), oy-60, (first, second)[k-1], .95), arrow((250, 500)[k-1]+(0, 8)[r]*(2-k), oy-22, (320, 580)[k-1]+(0, 8)[r]*(2-k), oy-22, INK, 3, 10)]
b += [line(20, 206, 690, 206, SOFT, 1.5)]
save('1-order.svg', 710, 370, b, 'Upper row: the lying bridge is turned up first and stays eight squares high, far over the gate. Lower row: it is pushed together first and then turned up, four squares high')


def gear(x, y, r, n, c='#a8743a', sx=1.0, sy=1.0):
    pts = []
    for k in range(4*n):
        a, q = radians(90*k/n), r if k % 4 in (0, 1) else r*.8
        pts.append(f'{x+sx*q*cos(a):.1f},{y+sy*q*sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="2"/><ellipse cx="{x}" cy="{y}" rx="{r*.22*sx:.1f}" ry="{r*.22*sy:.1f}" fill="none" stroke="{c}" stroke-width="2"/>'


def clockwork(x, y, w, h):
    """The drawing of Delia on a sheet with w and h; (x, y) is the corner at the upper left."""
    s = w/120
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f8efd6" stroke="{INK}" stroke-width="1.6"/>', *(line(x+w*k/4, y, x+w*k/4, y+h, '#e2d3ab', 1.4) for k in (1, 2, 3)), *(line(x, y+h*k/3, x+w, y+h*k/3, '#e2d3ab', 1.4) for k in (1, 2))]
    b += [gear(x+34*s, y+34*s, 24*s, 10), gear(x+77*s, y+50*s, 21*s, 9), gear(x+42*s, y+76*s, 17*s, 8), line(x+77*s, y+50*s, x+104*s, y+18*s, '#a8743a', 2), line(x+42*s, y+76*s, x+100*s, y+82*s, '#a8743a', 2)]
    return b


# ---- 2: the press
b = ['<rect width="760" height="380" fill="#a9553f"/>']
for r in range(14):
    b.append(line(0, 20*r, 760, 20*r, '#8f4534', 1.4))
    b += [line(38*k+(19 if r % 2 else 0), 20*r, 38*k+(19 if r % 2 else 0), 20*r+20, '#8f4534', 1.4) for k in range(21)]
b += [f'<rect y="270" width="760" height="110" fill="{FLOOR}"/>', '<path d="M336 262 H424 L440 344 H320 Z" fill="#4b4f55"/>', f'<rect x="216" y="226" width="330" height="14" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', *(f'<rect x="{x}" y="240" width="12" height="96" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>' for x in (226, 524))]
b += [f'<rect x="326" y="118" width="108" height="148" rx="8" fill="#5f7f86" stroke="{INK}" stroke-width="2"/>', *(f'<circle cx="380" cy="{y}" r="27" fill="#d9d4c8" stroke="{INK}" stroke-width="2"/><circle cx="380" cy="{y}" r="6" fill="#4b4f55"/>' for y in (196, 251)), plate(380, 88, PRESS, 1.15)]
b += [line(380, 196, 404, 168, BRASS, 6), f'<circle cx="406" cy="166" r="6.5" fill="{RED}"/>']
b += ['<g transform="translate(224 118) skewY(6)">', *clockwork(0, 0, 100, 96), '</g>']
b += [f'<rect x="436" y="219" width="100" height="5" fill="#f8efd6" stroke="{INK}" stroke-width="1.4"/>']
b += [person('oliver', 172, 372, 1.3, 1, 22), person('alice', 620, 374, 1.3, -1, 24), person('abel', 716, 372, 1.2, -1, 40)]
save('2-press.svg', 760, 380, b, 'Oliver sends the drawing of the clockwork into the press with the plate 1 0 over 0 0; on the other side comes out only a line')

# ---- 3: three pictures, one line
b, u = [], 34
for k in range(3):
    ox = 34+222*k
    b += [*paper(ox, 214, u, 0, 4, 0, 5)]
    if k == 0:
        b += [shape(p, ox, 214, u, c) for p, c in ((((0, 0), (3, 0), (3, 2), (1.5, 3.2), (0, 2)), '#f1cf8a'), (((1.2, 0), (1.8, 0), (1.8, 1.2), (1.2, 1.2)), '#8a5a3a'))]
    if k == 1:
        b += [shape(p, ox, 214, u, c) for p, c in ((((.5, 0), (.75, 0), (.75, 2.6), (.5, 2.6)), '#efe6d6'), (((1.75, 0), (2, 0), (2, 2.6), (1.75, 2.6)), '#efe6d6'), (((.35, 2.4), (2.1, 2.4), (2.1, 3.9), (.35, 3.9)), '#fbf6ea'), (((.7, 3.0), (1.1, 2.9), (1.3, 3.4), (.9, 3.7)), '#4b4038'), (((1.5, 2.6), (1.9, 2.6), (1.8, 3.1)), '#4b4038'), (((2.0, 3.5), (3, 3.6), (3, 4.2), (2.1, 4.6)), '#fbf6ea'), (((2.75, 3.6), (3, 3.6), (3, 4.2), (2.75, 4.15)), '#e7b7a3'))]
        b += [f'<circle cx="{ox+2.45*u}" cy="{214-4.15*u}" r="2.6" fill="{INK}"/>', line(ox+2.15*u, 214-4.55*u, ox+2.0*u, 214-4.9*u, INK, 3), line(ox+2.35*u, 214-4.5*u, ox+2.4*u, 214-4.88*u, INK, 3), f'<path d="M{ox+.35*u} {214-3.8*u} Q {ox} {214-3.4*u} {ox+.05*u} {214-2.7*u}" fill="none" stroke="{INK}" stroke-width="2.5"/>']
    if k == 2: b += clockwork(ox, 214-3*u, 3*u, 3*u)
    b += [arrow(ox+51, 224, ox+51, 300, INK, 3, 10), line(ox, 322, ox+3*u, 322, '#8a5a2a', 4)]
    if k == 1: b.append(plate(ox+51, 262, PRESS, 1))
b.append('')
save('3-same-line.svg', 650, 344, b, 'A house, a very high cow and a drawing of wheels, each three squares wide, go through the press; three lines of the same length come out')

# ---- 4: the letter
KEY, OPEN = (2, 1, 1, 1), (1, -1, -1, 2)
b = [f'<rect x="{x}" y="40" width="{w}" height="120" rx="6" fill="{c}" stroke="{INK}" stroke-width="1.8"/>' for x, w, c in ((20, 150, '#fff'), (296, 150, '#efe2c0'), (572, 150, '#fff'))]
for x, pairs, word in ((20, ((13, 5), (15, 23)), 'MEOW'), (296, (go(KEY, (13, 5)), go(KEY, (15, 23))), None), (572, (go(OPEN, go(KEY, (13, 5))), go(OPEN, go(KEY, (15, 23)))), 'MEOW')):
    for r, pq in enumerate(pairs):
        for k, n in enumerate(pq):
            if word: b.append(text(x+44+64*k, 74+56*r, word[2*r+k], 25, BLUE if r == 0 else RED))
            b.append(text(x+44+64*k, (94 if word else 82)+56*r, n, 17 if word else 26, INK))
b += [plate(233, 74, KEY, 1), plate(509, 74, OPEN, 1), arrow(182, 122, 284, 122, INK, 3, 11), arrow(458, 122, 560, 122, INK, 3, 11)]
b += [f'<path d="M233 136 a8 8 0 0 1 8 8 v5 h-16 v-5 a8 8 0 0 1 8 -8" fill="none" stroke="{INK}" stroke-width="3"/><rect x="221" y="148" width="24" height="18" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M501 150 v-6 a8 8 0 0 1 16 0" fill="none" stroke="{INK}" stroke-width="3" transform="rotate(-24 517 150)"/><rect x="497" y="148" width="24" height="18" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>']
save('4-letters.svg', 742, 184, b, 'The letters M E O W are 13 5 and 15 23; the plate 2 1 over 1 1 makes 31 18 and 53 38 of them, and the plate 1 −1 over −1 2 brings the letters back')

# ---- the play, standing still
FLAG = ((0, 0), (2, 0), (2, 1), (1, 2), (0, 1))
b = [*paper(96, 116, 24, -3, 3, -3, 4), shape([go(TURN, p) for p in FLAG], 96, 116, 24, GOLD, INK, 2, 'fill-opacity=".5"'), arrow(190, 104, 226, 104, INK, 3, 10)]
b += [*paper(318, 116, 24, -3, 3, -3, 4), shape(FLAG, 318, 116, 24, 'none', INK, 2.4, 'stroke-dasharray="6 5"'), text(318-36, 80, '?', 34, RED)]
save('play-still.svg', 414, 208, b, 'Left a house that lies on its side, right the dashed outline of the house as it was, with a question mark')
