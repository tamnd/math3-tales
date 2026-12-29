"""The pictures of N2 2.6. On the maps x and y count lengths of a hundred metres from the post, to the east and to the north."""
from itertools import pairwise
from math import cos, hypot, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, GRASS, SNOW, FROST, FUR, WATER = '#e4ebee', '#b9cfa0', '#f7fafb', '#c3c8cc', '#8a7768', '#6fa8d6'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def sevlumma(x, y, s=1.0, look=1, arm=(30, -52)):
    """The mapmaker: small, frost in her hair, and a roll of paper on her back like a quiver."""
    back = f'<g transform="translate(-13 -48) rotate(-24)"><rect x="-7" y="-52" width="14" height="74" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.3"/><ellipse cx="0" cy="-52" rx="7" ry="3" fill="{SOFT}" stroke="{INK}"/></g>'
    hair = f'<path d="M-14 7 C-22 -8 -12 -20 0 -18 C10 -20 16 -12 14 -6 C6 -8 -4 -9 -9 -6 C-9 2 -10 6 -14 7 Z" fill="{FROST}"/><circle cx="-13" cy="-12" r="8" fill="{FROST}"/>'
    hair += ''.join(f'<circle cx="{a}" cy="{b}" r="1.5" fill="#fff"/>' for a, b in ((-15, -15), (-10, -9), (-3, -14), (4, -14), (9, -11), (-12, 1))) + f'<path d="M4 6 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    front = f'<path d="M-12 -70 H11" stroke="{RED}" stroke-width="7" stroke-linecap="round"/><path d="M-10 -68 L-14 -46" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return folk(x, y, s, look, 106, 13, '#2f6b63', arm, hair, back, front)


def barsev(x, y, s=1.0, look=1, arm=(32, -70)):
    """The mule driver: broad, with a felt hat and a short beard."""
    hair = '<path d="M-14 1 C-14 14 -4 20 5 18 C14 17 16 8 14 3 C8 7 0 7 -6 3 Z" fill="#7b5a3a"/><path d="M-14 -5 C-13 -24 12 -26 14 -6 Z" fill="#4d5a3a"/><path d="M-22 -5 H22" stroke="#4d5a3a" stroke-width="5" stroke-linecap="round"/>'
    front = f'<path d="M0 -100 V-20" stroke="{INK}" stroke-width="1.3"/><path d="M-17 -56 H17" stroke="#c9a66b" stroke-width="5"/>'
    return folk(x, y, s, look, 140, 19, '#8a5a3b', arm, hair, '', front)


def mule(x, y, s=1.0, look=1, sit=False, load=True):
    """Perhaps, the lead mule. (x, y) is on the ground under her middle. She stands, or she sits like a dog."""
    leg = lambda a, b, c, d: f'<path d="M{a} {b} L{c} {d}" stroke="{FUR}" stroke-width="8" stroke-linecap="round"/><path d="M{c} {d-3} V{d}" stroke="{INK}" stroke-width="8" stroke-linecap="butt"/>'  # noqa: E731
    if sit:
        g = f'<path d="M-46 -8 C-62 -6 -66 -18 -60 -26" stroke="{FUR}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-46 0 C-58 -26 -34 -44 -12 -58 C8 -70 30 -72 34 -58 C38 -42 22 -30 10 -14 C2 -2 -10 0 -46 0 Z" fill="{FUR}"/>'
        g += leg(24, -46, 27, 0) + leg(14, -44, 15, 0) + f'<path d="M-34 -4 H-6" stroke="{FUR}" stroke-width="10" stroke-linecap="round"/><path d="M-6 -4 H2" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
        hx, hy = 24, -62
    else:
        g = f'<path d="M-46 -58 C-58 -50 -56 -36 -54 -28" stroke="{FUR}" stroke-width="5" fill="none" stroke-linecap="round"/>' + leg(-36, -40, -40, 0) + leg(-26, -40, -24, 0) + leg(24, -40, 22, 0) + leg(34, -40, 38, 0)
        g += f'<path d="M-48 -52 C-46 -72 34 -72 42 -58 C46 -40 30 -34 0 -34 C-30 -32 -48 -34 -48 -52 Z" fill="{FUR}"/>'
        hx, hy = 34, -60
    g += f'<path d="M{hx-10} {hy+4} L{hx+14} {hy-40} L{hx+30} {hy-34} L{hx+10} {hy+16} Z" fill="{FUR}" stroke="{FUR}" stroke-width="4" stroke-linejoin="round"/><path d="M{hx+12} {hy-46} C{hx+30} {hy-52} {hx+44} {hy-36} {hx+54} {hy-24} C{hx+52} {hy-14} {hx+40} {hy-16} {hx+18} {hy-28} Z" fill="{FUR}"/>'
    g += f'<path d="M{hx+45} {hy-31} L{hx+54} {hy-23} C{hx+52} {hy-15} {hx+46} {hy-15} {hx+40} {hy-17} Z" fill="#e6d9cc"/><circle cx="{hx+29}" cy="{hy-38}" r="2" fill="{INK}"/>'
    g += ''.join(f'<path d="M{hx+a} {hy-44} C{hx+a-8} {hy-60} {hx+a-4} {hy-74} {hx+a+2} {hy-78} C{hx+a+10} {hy-66} {hx+a+9} {hy-54} {hx+a+8} {hy-46} Z" fill="{FUR}" stroke="{INK}" stroke-width=".8"/>' for a in (9, 19))
    if load: g += (f'<g transform="translate(-4 -62) rotate({-32 if sit else 0})">' + f'<rect x="-24" y="-26" width="44" height="28" rx="4" fill="#d9b878" stroke="{INK}"/><path d="M-24 -12 H20 M-10 -26 V2 M8 -26 V2" stroke="#8a6a48" stroke-width="2.4"/><rect x="-17" y="0" width="30" height="22" rx="5" fill="{RED}" stroke="{INK}"/></g>')
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def hut(x, y, c=INK, s=1.0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-20 9 L0 -9 L20 9 Z" fill="#fff" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/><rect x="-5" y="-17" width="10" height="16" fill="#a5533a" stroke="{INK}"/></g>'
def bale(x, y, s=1.0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-22" y="-26" width="44" height="26" rx="4" fill="#e3b84c" stroke="{INK}" stroke-width="1.6"/><path d="M-10 -26 V0 M10 -26 V0" stroke="{RED}" stroke-width="2.4"/><path d="M-20 -8 l7 -5 M-6 -8 l9 -6 M13 -6 l7 -6 M-4 -20 l8 3 M-19 -20 l6 3" stroke="#9a6b12" stroke-width="1.4"/></g>'
def bold(x, y, s, size, c, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def dot(x, y, c, r=6): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{PAPER}" stroke-width="1.5"/>'


def sheep(x, y, s=1.0, look=1, bell=False, face='#4b423b'):
    """A sheep; (x, y) is on the ground under her middle."""
    g = ''.join(f'<path d="M{a} -16 V-2" stroke="{face}" stroke-width="5" stroke-linecap="round"/>' for a in (-15, -8, 9, 16))
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#f4efe2" stroke="#b9ad93" stroke-width="1.6"/>' for a, b, r in ((-17, -24, 10), (-9, -34, 11), (4, -36, 11), (15, -30, 10), (16, -20, 9), (2, -18, 10), (-9, -18, 9)))
    g += '<ellipse cx="0" cy="-26" rx="19" ry="12" fill="#f4efe2"/>'
    g += f'<path d="M20 -42 C28 -48 38 -40 40 -30 C40 -24 34 -23 30 -26 L20 -31 Z" fill="{face}"/><path d="M22 -42 L12 -44 L20 -36 Z" fill="{face}"/><circle cx="30" cy="-37" r="1.8" fill="#fff"/>'
    if bell: g += '<path d="M21 -30 l8 4 l-2 9 h-9 z" fill="#d6a531" stroke="#3b3a36" stroke-width="1"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def fence(xs, y, h=62, c='#7d6a52', wires=(20, 44)):
    """Posts on the ground at y and wires between them."""
    g = [f'<path d="M{x:.0f} {y} V{y-h}" stroke="{c}" stroke-width="9" stroke-linecap="round"/>' for x in xs]
    return ''.join([f'<path d="M{xs[0]:.0f} {y-h+w} H{xs[-1]:.0f}" stroke="#5d6b75" stroke-width="2.2"/>' for w in wires]+g)


def mist(x, y, w, h, o=.75):
    """A soft band of fog."""
    return ''.join(f'<ellipse cx="{x+a*w:.0f}" cy="{y+b*h:.0f}" rx="{w*r:.0f}" ry="{h*r:.0f}" fill="#fff" opacity="{o}"/>' for a, b, r in ((.2, .5, .3), (.45, .35, .34), (.72, .5, .32), (.5, .7, .4)))


GRASSY = '#c9dbb4'


def raindrop(x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 -8 Q-34 -24 -14 -24 Q-6 -40 10 -28 Q30 -32 26 -12 Q38 2 18 10 Q8 26 -8 14 Q-30 16 -26 -8 Z" fill="#a8324a" opacity=".88"/><path d="M-14 -12 q8 -8 16 -4" stroke="#e79aa8" stroke-width="4" fill="none" stroke-linecap="round"/></g>'  # noqa: E302


# ---- 1: the big map with the jam on it
X, Y, S = 338, 290, 86
P = lambda x, y: (X+S*x, Y-S*y)  # noqa: E731
low = -(8**.5)
b = [f'<rect width="760" height="580" fill="{SNOW}"/>', f'<circle cx="{X}" cy="{Y}" r="{3*S}" fill="{GRASSY}" stroke="#5d6b75" stroke-width="4"/>']
b += [f'<circle cx="{X+3*S*cos(a*pi/18):.1f}" cy="{Y+3*S*sin(a*pi/18):.1f}" r="4.5" fill="#7d6a52"/>' for a in range(36)]
b += [line(*P(1, low), *P(1, 2.0), WATER, 13), raindrop(P(1, 2.42)[0], P(1, 2.42)[1], 1.35)]
b += [dot(X, Y, WOOD, 7), text(X+12, Y+24, 'the post', 17, INK, 'start')]
b += [bale(*P(2, -1), .9), f'<rect x="{P(-3, 0)[0]-12:.0f}" y="{P(-3, 0)[1]-22:.0f}" width="24" height="44" fill="{PAPER}" stroke="{RED}" stroke-width="5"/>', hut(P(-3, 0)[0]-38, P(-3, 0)[1]+8, INK, 1.1)]
b += [sheep(P(-.55-.42*k, -.8+.05*k)[0], P(-.55-.42*k, -.8+.05*k)[1], .34, -1) for k in range(4)] + [sheep(P(x, y)[0], P(x, y)[1], .34, -1) for x, y in ((1.35, -.6), (1.75, -.45), (2.15, -.5))]
b += [bold(*P(-1.2, -1.45), '23', 38, INK), bold(*P(1.75, -.05), '17', 38, INK)]
b += [bold(P(1, 0)[0], 572, '1', 26, WATER), bold(P(2, 0)[0], 572, '2', 26, INK), bold(P(-3, 0)[0], 572, '\u22123', 26, INK), bold(P(0, 0)[0], 572, '0', 26, INK)]
b += [bold(690, 212, 'north', 18, INK), arrow(690, 190, 690, 146, INK, 4, 14), bold(P(1, 2.42)[0]+66, 60, '?', 40, RED)]
save('6-map.svg', 760, 580, b, 'A round meadow from above. A blue line runs from the south to a red stain of jam in the north. Twenty-three sheep stand on the left, seventeen on the right')

# ---- 2: the gap between the stone and the fence
b = [f'<rect width="800" height="440" fill="{SKY}"/><path d="M0 170 Q400 118 800 170 V440 H0 Z" fill="{GRASS}"/>', mist(-40, 40, 880, 130, .8)]
b += [fence([30, 150, 270, 390, 510, 630, 770], 172, 74, wires=(16, 38))]
b += ['<path d="M392 176 Q398 236 404 300 L448 300 Q428 236 420 176 Z" fill="#8fae7a"/>', f'<path d="M398 326 Q360 380 330 440 H560 Q500 380 452 326 Z" fill="{WATER}"/><path d="M420 346 q8 22 -6 46 M446 360 q14 26 20 58 M400 380 q-8 20 -18 44" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>']
b += ['<path d="M800 322 Q640 250 420 232 Q200 226 0 282" stroke="#a48f68" stroke-width="22" fill="none" opacity=".75"/>']
b += [f'<path d="M386 338 L392 282 L402 270 H452 L462 282 L466 338 Z" fill="#8f979b" stroke="{INK}" stroke-width="2.4"/><path d="M392 282 H462" stroke="{INK}" stroke-width="1.6"/>', bold(427, 324, '2', 34, INK)]
b += [mule(270, 252, .92, -1), cat(284, 196, .5)]
b += [sheep(x, y, .54, -1) for x, y in ((398, 240), (474, 245), (550, 256), (626, 272), (702, 292), (776, 314))]
b += [person('oliver', 560, 428, 1.0, -1), person('alice', 630, 430, 1.0, -1), sevlumma(120, 424, 1.1, 1)]
b += [bold(462, 214, '21 m', 24, RED), arrow(426, 214, 426, 180, RED, 3.5, 11), arrow(426, 214, 426, 262, RED, 3.5, 11)]
save('6-gap.svg', 800, 440, b, 'A mule with a cat on her back walks between a stone with a two on it and a fence. Sheep follow her. Below the stone water runs away')

# ---- 3: three sets
b = [f'<rect width="760" height="270" fill="{PAPER}"/>']
b += [f'<circle cx="130" cy="120" r="78" fill="none" stroke="{GREEN}" stroke-width="56" opacity=".55"/><path d="M60 104 A72 72 0 0 1 200 104" stroke="{RED}" stroke-width="4.5" fill="none"/>', dot(60, 104, RED, 7), dot(200, 104, RED, 7)]
b += [f'<rect x="274" y="16" width="78" height="208" fill="{GREEN}" opacity=".55"/><rect x="408" y="16" width="78" height="208" fill="{BLUE}" opacity=".5"/>', dot(314, 104, RED, 7), dot(448, 104, RED, 7), line(326, 104, 352, 104, RED, 4.5), bold(380, 114, '?', 30, RED)]
b += [f'<rect x="{x}" y="{y}" width="98" height="98" fill="{c}" opacity=".5"/>' for x, y, c in ((526, 16, GREEN), (638, 16, BLUE), (526, 126, GOLD), (638, 126, RED))]
b += [bold(x, 258, n, 28, INK) for x, n in ((130, '1'), (380, '2'), (631, '4'))]
save('6-sets.svg', 760, 270, b, 'A ring with a curved way in it, two half planes with a strip between them, and a square cut into four by a cross')

# ---- 4: the zigzag
b = ['<rect width="800" height="460" fill="#f3dfd2"/><path d="M60 460 L330 120 L400 60 L452 30 L520 86 L610 150 L800 380 V460 Z" fill="#dfe7ee"/><path d="M400 60 L452 30 L520 86 L486 120 L456 92 L424 116 Z" fill="#f2b9b0"/>']
zig = [(330, 392), (590, 330), (330, 268), (540, 214), (384, 166), (478, 122)]
b += [f'<path d="M{" L".join(f"{x} {y}" for x, y in zig)}" stroke="#fff" stroke-width="16" fill="none" stroke-linejoin="round"/>']
for (x0, y0), (x1, y1) in pairwise(zig):
    n = int(hypot(x1-x0, y1-y0)/13)
    b += [f'<ellipse cx="{x0+(x1-x0)*k/n:.1f}" cy="{y0+(y1-y0)*k/n+(3 if k%2 else -3):.1f}" rx="3" ry="2.2" fill="#6d5f55"/>' for k in range(n+1)]
b += [mist(-60, 40, 260, 260, .85), mist(620, 60, 260, 240, .85), f'<path d="M0 398 Q400 370 800 398 V460 H0 Z" fill="{GRASS}"/>', fence([20, 130, 240, 350, 460, 570, 680, 790], 404, 40, wires=(10, 24))]
b += [person('alice', 120, 456, .9, 1), person('oliver', 176, 456, .9, 1), barsev(690, 458, .95, -1), sheep(560, 448, .5, -1), sheep(500, 452, .5, 1), cat(236, 454, .6)]
save('6-zigzag.svg', 800, 460, b, 'A hole in the fog. Behind the fence a path with hoof prints goes up a mountain in a zigzag to a pink summit')

# ---- the still picture of the play
C = 38
rows = ('...........', '......#....', '......#....', '.G....#....', '......#..M.', '......#....', '......#....')
near = {(i, j) for i in range(7, 11) for j in range(2, 7)} | {(6, j) for j in range(2, 5)}
b = ['<rect width="418" height="266" fill="#e4e9ea"/>']
b += [f'<rect x="{C*i+1}" y="{C*j+1}" width="{C-2}" height="{C-2}" rx="5" fill="{WATER if rows[j][i] == "#" else GRASSY}"/>' for i, j in sorted(near)]
b += [mule(C*9+18, C*5-4, .34, -1), f'<path d="M45 146 V122 M69 146 V122 M45 128 H69 M45 137 H69" stroke="{RED}" stroke-width="3.5" fill="none"/>', bold(180, 146, '?', 44, RED)]
save('play-still.svg', 418, 266, b, 'A field of squares in the fog. The mule stands on the right, there is water in front of her, and the gate is far on the left')
