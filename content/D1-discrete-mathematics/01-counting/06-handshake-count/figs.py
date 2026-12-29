"""The pictures of D1 1.6. The ropes are the fourteen handshakes of sums.py, and the ball is computed from its corners."""
from itertools import product
from math import atan2, cos, hypot, pi, sin, sqrt

from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

OIL, HEMP = '#8f9a3c', '#c9a66b'
WATER, LAND, EDGE = '#a9cfdd', '#d9e2bf', '#8ea06c'
ROOM = 'BKRCPAOWD'
SHAKES = ['BK', 'BM', 'BD', 'KR', 'KW', 'RC', 'RP', 'CP', 'CA', 'PA', 'AO', 'OW', 'OD', 'WD']
COAT = dict(B=OIL, K='#2b2a2e', R='#6b5b4a', C='#4a6a78', P='#6b5b8c', A='#d9a41c', O='#2f6f8f', W='#b8372e', D='#4a6a8a')


def brennisk(x, y, s=1.0, look=1, arm=None):
    """The bridge master in oilskins, with a rope as a belt, the hammer in it and the seal of the ropemaker at the end."""
    g = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), x, y, s, look, arm)
    hat = f'<path d="M-19 -100 C-22 -132 15 -130 16 -101 L25 -96 C10 -99 -14 -98 -27 -91 Z" fill="{OIL}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'
    coat = f'<path d="M-2 -62 L13 -62 L16 -16 L-7 -16 Z" fill="{OIL}"/><path d="M3 -74 L4 -17" stroke="{INK}" stroke-width="1.1"/>'
    hammer = '<path d="M-10 -52 L-14 -24" stroke="#8a6a48" stroke-width="4" stroke-linecap="round"/><rect x="-18" y="-58" width="17" height="8" rx="2" fill="#6b7280"/>'
    belt = f'<path d="M-14 -44 H15 M9 -44 C12 -36 9 -32 12 -26" stroke="{HEMP}" stroke-width="5" fill="none"/><path d="M-14 -44 H15" stroke="#8a6a3c" stroke-width="5" stroke-dasharray="1.5 4"/><circle cx="12" cy="-22" r="6" fill="{RED}" stroke="{INK}"/>'
    front = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), 0, 0, 1, 1, arm)
    a = front[front.index('<line x1="7" y1="-70.0"'):front.index('<circle cx="0"')]
    return g + f'<g transform="translate({x} {y}) scale({s*look} {s})">{coat}{hammer}{belt}{a}{hat}</g>'


def dallisk(x, y, s=1.0, look=1):
    """The ropemaker, standing, with a roll of ropes under her arm."""
    g = person(('clara', dict(h=134, coat='#4a6a8a', hair='#8d5a35')), 0, 0, 1.08, 1, -52)
    bulk = '<path d="M-19 -102 C-42 -86 -42 -44 -34 -16 H36 C42 -48 38 -86 19 -102 Z" fill="#4a6a8a"/>'
    roll = ''.join(f'<ellipse cx="{24+3*i}" cy="{-62+3*i}" rx="17" ry="11" fill="{HEMP}" stroke="#6d4f30" stroke-width="1.3"/>' for i in range(3)) + '<ellipse cx="30" cy="-56" rx="7" ry="4" fill="#5a4632"/>'
    front = g[g.index('<line x1="7"'):]
    front = front[:front.index('<circle cx="0"')]
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{bulk}{roll}<g transform="scale(1.08)">{front}</g></g>'


TALL = f'<g transform="translate(0 -119)"><path d="M-13 -8 L-15 -46 H15 L13 -8 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-13 -13 H13" stroke="#8c8794" stroke-width="4"/><path d="M-23 -7 H23" stroke="#2b2a2e" stroke-width="5" stroke-linecap="round"/></g>'


def watch(x, y, s=1.0, look=1, arm=(24, -62)):
    """The night watch in the red coat and the tall hat."""
    c, (ax, ay) = COAT['W'], arm
    g = '<path d="M-7 -26 V-3 H0 M7 -26 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-10 -100 H10 L19 -22 H-19 Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M4 -98 L6 -24" stroke="#fff" stroke-width="1.4" opacity=".7"/>'
    g += ''.join(f'<circle cx="{9+d/40}" cy="{-90+d}" r="1.8" fill="{PAPER}"/>' for d in (0, 16, 32))
    g += f'<path d="M8 -92 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M8 -92 L{ax} {ay}" stroke="{c}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="-119" r="14" fill="{SKIN}"/><path d="M13 -121 l6 5 l-6 2 Z" fill="{SKIN}"/><path d="M-14 -120 C-14 -108 -10 -106 -7 -106 L-9 -122 Z" fill="#6f6a63"/>'
    g += f'<circle cx="4" cy="-120" r="1.7" fill="{INK}"/><circle cx="10" cy="-120" r="1.7" fill="{INK}"/><path d="M3 -111 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{TALL}</g>'


def clerk(kind, x, y, s=1.0, look=1, arm=(32, -66)):
    """A clerk of the town hall, standing: 'R' is broad, 'C' is tall, and 'K' signs for the mayor."""
    h, w = dict(R=(120, 21), C=(144, 12), K=(128, 13))[kind]
    c, top, (ax, ay) = COAT[kind], -h+17, arm
    g = f'<path d="M-7 -20 V-3 H0 M7 -20 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-{w*.75:.0f} {top+22} H{w*.75:.0f} L{w} -18 H-{w} Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>'
    if kind == 'K': g += f'<path d="M2 {top+17} L10 {top+17} L6 {top+34} Z" fill="#fff"/><path d="M-13 {top+26} L12 -34" stroke="{GOLD}" stroke-width="4"/>'
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{c}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/><circle cx="0" cy="{top}" r="15" fill="{SKIN}"/>'
    g += {'R': f'<path d="M-15 {top+4} C-20 {top-14} -8 {top-18} -3 {top-16} C-8 {top-6} -8 {top} -15 {top+4} Z" fill="#8d8a86"/><path d="M6 {top+7} q8 -4 14 2 q-8 3 -14 -2" fill="#8d8a86"/>',
          'C': f'<path d="M-15 {top+5} C-20 {top-18} 10 {top-24} 15 {top-5} C4 {top-8} -6 {top-8} -15 {top+5} Z" fill="#8d4a2a"/><circle cx="-11" cy="{top-13}" r="8" fill="#8d4a2a"/>',
          'K': f'<path d="M-15 {top+5} C-19 {top-4} -16 {top-10} -9 {top-10} C-8 {top-4} -9 {top+2} -15 {top+5} Z" fill="#b9a27a"/><path d="M-9 {top-12} q8 -5 16 -1" fill="none" stroke="#b9a27a" stroke-width="2"/>'}[kind]
    g += f'<circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    if kind != 'R': g += f'<path d="M4 {top+6} q4 {3 if kind == "C" else 1} 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def chair(x, y, s=1.0):
    """The chair of the mayor, seen from the front, with the cat on it."""
    g = f'<path d="M-40 0 V-168 M40 0 V-168" stroke="#6d4f30" stroke-width="9" stroke-linecap="round"/><path d="M-36 -62 V-158 C-20 -186 20 -186 36 -158 V-62 Z" fill="#9b2f3f" stroke="#6d4f30" stroke-width="6"/><circle cx="0" cy="-186" r="8" fill="{GOLD}" stroke="{INK}"/>'
    g += ''.join(f'<circle cx="{i}" cy="{j}" r="2.6" fill="{GOLD}"/>' for i, j in product((-20, 0, 20), (-146, -120))) + '<rect x="-46" y="-66" width="92" height="18" rx="6" fill="#9b2f3f" stroke="#6d4f30" stroke-width="4"/><path d="M-40 -48 H40 V-34 H-40 Z" fill="#6d4f30"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>' + cat(x, y-66*s, 1.15*s, look=-1)


# ---- 1: noon in the hall
b = ['<rect width="800" height="430" fill="#efe3cd"/><rect y="300" width="800" height="130" fill="#b9966b"/>', *(line(0, y, 800, y, '#dfcfb2', 1.5) for y in range(50, 300, 50))]
for x in (70, 250, 430, 610):
    b += [f'<path d="M{x} 118 V52 C{x} 14 {x+84} 14 {x+84} 52 V118 Z" fill="#cfe3ee" stroke="{WOOD}" stroke-width="7"/><path d="M{x+42} 24 V118 M{x} 70 H{x+84}" stroke="{WOOD}" stroke-width="4"/>']
b += [chair(738, 330, 1.1)]
b += [watch(44, 326, 1.05, 1, (30, -70)), dallisk(118, 326, 1.02, -1), clerk('R', 200, 326, 1.05, 1, (36, -72)), clerk('C', 276, 326, 1.05, -1, (36, -72))]
b += [person('abel', 352, 326, 1.02, 1, -50), person('alice', 420, 326, 1.08, 1, -4), person('oliver', 490, 326, 1.05, -1, -4)]
b += [brennisk(572, 326, 1.08, 1, 2), clerk('K', 652, 326, 1.05, -1, (34, -78))]
b += ['<path d="M598 236 l30 -5 l3 19 l-30 5 Z" fill="#4d7c5a" stroke="#3b3a36" stroke-width="1.6"/>']
b += ['<path d="M20 330 H770 L796 392 H-6 Z" fill="#c79a63" stroke="#6d4f30" stroke-width="2"/><path d="M-6 392 H796 V410 H-6 Z" fill="#a5774a" stroke="#6d4f30" stroke-width="2"/>']
for i in range(10):
    x = 48+76*i+6*(i == 9)
    b += [f'<ellipse cx="{x}" cy="361" rx="25" ry="11" fill="#fff" stroke="{SOFT}" stroke-width="2"/><ellipse cx="{x}" cy="360" rx="15" ry="6" fill="#eef2f4"/><path d="M{x+33} 370 l-3 -13" stroke="#7a828a" stroke-width="2.6"/><ellipse cx="{x+29.4}" cy="354" rx="3.4" ry="5" fill="#7a828a"/>']
save('6-room.svg', 800, 430, b, 'A hall with a long table and ten plates. Behind it stand nine people, and some of them shake hands. At the right end stands a big red chair, and a black cat sits on it')


# ---- 2: twenty-seven ends
def head(x, y, k, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{COAT[k]}" stroke="{INK}" stroke-width="2"/>'


b = []
for i, k in enumerate(ROOM):
    x = 52+82*i
    b += [line(x, 40, x+d, 94, HEMP, 6) for d in (-20, 0, 20)] + [f'<circle cx="{x+d}" cy="96" r="5" fill="{RED}"/>' for d in (-20, 0, 20)] + [head(x, 36, k, 19)]
b += [text(380, 142, '9 · 3 = 27', 27)]
for i in range(14):
    x, y = 42+104*(i % 7), 186+52*(i//7)
    if i < 13: b += [line(x-26, y, x+26, y, HEMP, 7), *(f'<circle cx="{x+d}" cy="{y}" r="6" fill="{RED}"/>' for d in (-28, 28))]
    else: b += [f'<path d="M{x-26} {y} h20" stroke="{HEMP}" stroke-width="7"/><path d="M{x-4} {y} h26" stroke="{SOFT}" stroke-width="3" stroke-dasharray="5 5"/><circle cx="{x-28}" cy="{y}" r="6" fill="{RED}"/><circle cx="{x-28}" cy="{y}" r="13" fill="none" stroke="{RED}" stroke-width="2.4"/>']
save('6-ends.svg', 760, 266, b, 'Nine people with three rope ends each. Below them the ends are joined in pairs. There are thirteen whole ropes, and one end is left alone')

# ---- 3: the ropes on the floor
ORDER = 'MBKRCPAOWD'
AT = {k: (380+318*sin(2*pi*i/10), 292-176*cos(2*pi*i/10)) for i, k in enumerate(ORDER)}
b = ['<rect width="760" height="564" fill="#efe3cd"/>', '<ellipse cx="380" cy="314" rx="352" ry="226" fill="#d9b8a0" stroke="#a5774a" stroke-width="3"/>', '<ellipse cx="380" cy="314" rx="334" ry="210" fill="none" stroke="#a5774a" stroke-width="1.5"/>']


SIZE = dict(B=.8, K=.78, R=.78, C=.76, P=.76, A=.84, O=.8, W=.74, D=.78)
LOW = 'CAP'


def feet(k): return AT[k][0], AT[k][1]+(80 if k in LOW else 16)


def hold(k):
    """The point where the ropes of a person end: the hand, or the paws of the cat."""
    x, y = feet(k)
    if k == 'M': return x+3, y-42
    if k == 'D': return x+44*SIZE[k], y-62*SIZE[k]
    return x+(28 if k in 'POAW' else -28)*SIZE[k], y-62*SIZE[k]


ropes = []
for p, q in SHAKES:
    (x1, y1), (x2, y2) = hold(p), hold(q)
    c = RED if 'M' in p+q else HEMP
    mx, my = (x1+x2)/2+(380-(x1+x2)/2)*.2, (y1+y2)/2+(314-(y1+y2)/2)*.2
    for colour, w in (('#6d4f30', 7.5), (c, 5)): ropes += [f'<path d="M{x1:.1f} {y1:.1f} Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round"/>']
def stand(k):
    (x, y), z = (round(t, 1) for t in feet(k)), SIZE.get(k)
    d = 1 if k in 'POAWD' else -1
    if k == 'M': return chair(x, y, .6)
    if k in 'KRC': return clerk(k, x, y, z, d, (28, -62))
    if k in 'BD': return (brennisk if k == 'B' else dallisk)(x, y, z, d)
    return watch(x, y, z, d, (28, -62)) if k == 'W' else person(dict(P='abel', A='alice', O='oliver')[k], x, y, z, d, -28 if k != 'P' else -62)


b += [stand(k) for k in 'MBDKWRO'] + ropes + [stand(k) for k in LOW]
b += [f'<circle cx="{hold(k)[0]:.1f}" cy="{hold(k)[1]:.1f}" r="6" fill="{RED if k == "M" else INK}"/>' for k in ORDER]
save('6-ropes.svg', 760, 564, b, 'Nine people and the big chair stand in a ring on a carpet. Ropes run from one to the other. Three ropes end at each person, and a red one runs from the bridge master to the chair, where the cat sits')

# ---- 4: the ends of the bridges
SPOTS = {'mu1': (140, 72, 140, 140), 'mu2': (270, 72, 270, 140), 'ml1': (140, 220, 140, 288), 'ml2': (270, 220, 270, 288),
         'mg': (322, 180, 412, 180), 'ug': (486, 72, 486, 140), 'lg': (486, 220, 486, 288)}


def deck(x1, y1, x2, y2):
    """A wooden bridge with planks and two rails."""
    g = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{WOOD}" stroke-width="22"/>'
    n = 8
    for i in range(n+1):
        x, y = x1+(x2-x1)*i/n, y1+(y2-y1)*i/n
        dx, dy = (11, 0) if x1 == x2 else (0, 11)
        g += line(x-dx, y-dy, x+dx, y+dy, '#8a6a48', 1.2)
    for d in (-11, 11):
        dx, dy = (d, 0) if x1 == x2 else (0, d)
        g += line(x1+dx, y1+dy, x2+dx, y2+dy, '#6d4f30', 2.6)
    return g


def house(x, y, s=1.0, wall='#fff'):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-12" y="-16" width="24" height="16" fill="{wall}" stroke="{INK}"/><path d="M-15 -16 L0 -29 L15 -16 Z" fill="{RED}" stroke="{INK}"/><rect x="-3" y="-9" width="6" height="9" fill="{WOOD}"/></g>'


def tree(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-2" y="-8" width="4" height="8" fill="#7a5a3a"/><circle cy="-16" r="10" fill="{GREEN}"/></g>'


def town(houses=True):
    b = [f'<rect width="620" height="360" fill="{WATER}"/>', f'<path d="M0 0 H620 V66 C540 88 420 70 330 80 C220 90 90 70 0 84 Z" fill="{LAND}" stroke="{EDGE}" stroke-width="2"/>']
    b += [f'<path d="M0 360 H620 V292 C520 276 420 292 320 280 C210 270 100 292 0 276 Z" fill="{LAND}" stroke="{EDGE}" stroke-width="2"/>']
    b += [f'<path d="M70 180 C66 138 120 128 200 130 C290 130 334 146 336 180 C334 216 280 230 200 230 C120 232 74 222 70 180 Z" fill="{LAND}" stroke="{EDGE}" stroke-width="2"/>']
    b += [f'<path d="M398 180 C398 146 440 130 486 130 C536 130 568 150 568 180 C568 212 532 230 486 230 C438 230 398 214 398 180 Z" fill="{LAND}" stroke="{EDGE}" stroke-width="2"/>']
    b += [deck(*p) for p in SPOTS.values()]
    if houses:
        b += [house(x, y, s) for x, y, s in ((60, 50, 1), (100, 40, 1.1), (196, 48, 1.2), (236, 38, .9), (330, 46, 1), (380, 40, 1.2), (560, 48, 1), (60, 336, 1.1), (190, 330, 1), (222, 342, 1.2), (340, 334, 1), (400, 342, 1.1), (556, 336, 1), (176, 196, 1.1), (206, 184, 1.5), (238, 198, 1.1))]
        b += [tree(x, y, s) for x, y, s in ((440, 60, .8), (300, 330, .9), (430, 176, 1), (452, 200, 1.1), (520, 172, 1.2), (540, 198, .9), (506, 204, .8), (112, 184, .8))]
    b += [f'<path d="M{x} {y} q6 -5 12 0 t12 0" fill="none" stroke="#fff" stroke-width="1.8"/>' for x, y in ((20, 130), (30, 230), (352, 110), (356, 250), (584, 120), (586, 240), (194, 108), (190, 254))]
    return b


b = town(False)
for x1, y1, x2, y2 in SPOTS.values():
    for x, y in ((x1, y1), (x2, y2)): b += [f'<circle cx="{x}" cy="{y}" r="8" fill="{RED}" stroke="#fff" stroke-width="2"/>']
for x, y, n in ((205, 184, 5), (485, 184, 3), (380, 38, 3), (380, 326, 3)): b += [f'<circle cx="{x}" cy="{y}" r="24" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text(x, y+11, n, 32)]
save('6-town.svg', 620, 360, b, 'The old town with its seven bridges. Both ends of each bridge have a red dot. There are 5 dots on the Market Isle and 3 on each of the other three parts')

# ---- 5: one more handshake
SIX = [(94*cos(pi*i/3), 78*sin(pi*i/3)) for i in range(6)]
OLD = [(0, 1), (1, 2), (3, 4)]
b = []
for n, new in enumerate(((1, 5), (0, 3), (1, 4))):
    x0 = 130+250*n
    for row, pairs in ((0, OLD), (1, OLD+[new])):
        y0 = 112+238*row
        for p, q in pairs:
            fresh = row and (p, q) == new
            b += [line(x0+SIX[p][0], y0+SIX[p][1], x0+SIX[q][0], y0+SIX[q][1], GOLD if fresh else HEMP, 8 if fresh else 5)]
        for i, (x, y) in enumerate(SIX):
            d = sum(i in p for p in pairs)
            b += [f'<circle cx="{x0+x:.1f}" cy="{y0+y:.1f}" r="19" fill="{RED if d % 2 else "#fff"}" stroke="{INK}" stroke-width="2"/>', text(x0+x, y0+y+8, d, 24, '#fff' if d % 2 else INK)]
    b += [f'<path d="M{x0} 214 V244 M{x0-9} 235 L{x0} 246 L{x0+9} 235" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>']
b += [line(x, 26, x, 436, SOFT, 2) for x in (255, 505)]
save('6-steps.svg', 760, 462, b, 'Three times six people with the numbers of their handshakes, before and after one more handshake. The odd numbers are red')

# ---- 6: the ball
G = (1+sqrt(5))/2
ICO = [p for a, c in product((-1, 1), repeat=2) for p in ((0, a, c*G), (a, c*G, 0), (c*G, 0, a))]
NEAR = {i: [j for j in range(12) if j != i and abs(sum((u-v)**2 for u, v in zip(ICO[i], ICO[j], strict=True))-4) < 1e-9] for i in range(12)}


def cut(i, j): return tuple((2*u+v)/3 for u, v in zip(ICO[i], ICO[j], strict=True))


FACES = [[cut(i, j) for j in NEAR[i]] for i in range(12)]
FACES += [[cut(*e) for e in ((i, j), (j, i), (j, k), (k, j), (k, i), (i, k))] for i in range(12) for j in NEAR[i] for k in NEAR[i] if i < j < k and k in NEAR[j]]
assert sorted(map(len, FACES)) == [5]*12+[6]*20 and len({tuple(round(t, 6) for t in p) for f in FACES for p in f}) == 60


def turn(p, a=.42, c=.33):
    x, y, z = p
    x, z = x*cos(a)+z*sin(a), z*cos(a)-x*sin(a)
    return x, y*cos(c)-z*sin(c), y*sin(c)+z*cos(c)


def shell(f):
    """The outline of a face on the ball: the corners in order, with points between them, all pushed out to the sphere."""
    q = [turn(p) for p in f]
    m = [sum(t)/len(q) for t in zip(*q, strict=True)]
    u = [a-c for a, c in zip(q[0], m, strict=True)]
    v = [m[1]*u[2]-m[2]*u[1], m[2]*u[0]-m[0]*u[2], m[0]*u[1]-m[1]*u[0]]
    k = sqrt(sum(t*t for t in v)/sum(t*t for t in u))
    q.sort(key=lambda p: atan2(sum((a-c)*t for a, c, t in zip(p, m, v, strict=True))/k, sum((a-c)*t for a, c, t in zip(p, m, u, strict=True))))
    out = []
    for p, n in zip(q, q[1:]+q[:1], strict=True):
        for h in range(6):
            x, y, z = (a+(c-a)*h/6 for a, c in zip(p, n, strict=True))
            r = sqrt(x*x+y*y+z*z) if z > 0 else hypot(x, y)
            out += [(190+157*x/r, 186+157*y/r)]
    return m[2], out


b = ['<ellipse cx="190" cy="352" rx="128" ry="14" fill="#d8d2c2"/><circle cx="190" cy="186" r="157" fill="#fff" stroke="#3b3a36" stroke-width="3"/>']
for f in FACES:
    depth, pts = shell(f)
    if depth > -.25: b += [f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in pts)}" fill="{"#2b2a2e" if len(f) == 5 else "#fff"}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>']
b += ['<circle cx="190" cy="186" r="157" fill="none" stroke="#3b3a36" stroke-width="4"/>']
b += [person('oliver', 420, 356, 1.5, -1, 22), cat(560, 356, 1.3, look=-1)]
save('6-ball.svg', 640, 380, b, 'A football of black pentagons and white hexagons. Oliver points at it, and the cat looks at it')


# ---- the still picture of the play
def lamp(x, y, on):
    g = f'<circle cx="{x:.1f}" cy="{y+3:.1f}" r="27" fill="{GOLD}" opacity=".3"/>' if on else ''
    return g+f'<path d="M{x-6:.1f} {y-11:.1f} q6 -10 12 0" fill="none" stroke="{INK}" stroke-width="2.4"/><rect x="{x-10:.1f}" y="{y-11:.1f}" width="20" height="27" rx="4" fill="{"#ffdf6b" if on else "#8b9096"}" stroke="{INK}" stroke-width="2.4"/>'


SEVEN = [(150+112*sin(2*pi*i/7), 148-104*cos(2*pi*i/7)) for i in range(7)]
b = [line(*SEVEN[0], *SEVEN[2], HEMP, 7), line(*SEVEN[2], *SEVEN[5], HEMP, 7)]
for i, (x, y) in enumerate(SEVEN):
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="25" fill="{PAPER}" stroke="{WOOD}" stroke-width="3"/>', lamp(x, y, i in (1, 3, 4))]
b += [person('alice', 352, 276, 1.15, -1, 34)]
save('play-still.svg', 418, 292, b, 'Seven lamps in a ring. Three of them burn, and two ropes run between some of them. Alice points at them')
