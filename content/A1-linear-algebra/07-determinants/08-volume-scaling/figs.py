"""The pictures of A1 7.8. The ring has its middle at (0.7, 0.3) of the page and holds one fifth of it, as in sums.py."""
from math import cos, pi, sin, sqrt

from kit import BLUE, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

GRASS, HILL, SKY, BRASS, WATER = '#cfe0b4', '#b9cf97', '#dfeaf2', '#c9a13b', '#8fc1dc'
GWEN = ('nell', dict(coat='#5b6b8c', hair='#3a2a22'))
GREGORY = ('edmund', dict(coat='#7c6a45', hair='#cbb58b'))
QUEENIE = ('clara', dict(coat='#a8503a', hair='#e6dfd0'))
CLERK = ('abel', dict(coat='#4a4458', hair='#d8d2c4'))
R, CX, CY = sqrt(.2/pi), .7, .3
RING = [(CX+R*cos(t*pi/36), CY+R*sin(t*pi/36)) for t in range(72)]


def poly(points, fill, stroke=INK, w=1.6, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def grid(P, x0, x1, y0, y1, c='#8aa071', w=1):
    """The lines of the squares between the corners (x0, y0) and (x1, y1)."""
    return [line(*P(x, y0), *P(x, y1), c, w) for x in range(x0, x1+1)]+[line(*P(x0, y), *P(x1, y), c, w) for y in range(y0, y1+1)]


def plate(x, y, s, size=17, w=40):
    """A small brass plate with a number, held by two screws."""
    return f'<rect x="{x-w/2:.1f}" y="{y-13:.1f}" width="{w}" height="26" rx="4" fill="{BRASS}" stroke="{INK}"/><circle cx="{x-w/2+5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/><circle cx="{x+w/2-5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/>'+text(x, y+6, s, size, INK)


def goose(x, y, s=1.0, look=1):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})"><path d="M-3 0 v8 M5 0 v8" stroke="#d97706" stroke-width="2.4"/><path d="M-20 -14 C-14 4 14 6 18 -8 C20 -18 6 -20 -4 -17 C-10 -16 -14 -16 -20 -14 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="{INK}" stroke-width="8.4" stroke-linecap="round"/><path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="#fffdf7" stroke-width="5.8" stroke-linecap="round"/><path d="M20 -39 L30 -35 L20 -33 Z" fill="#d97706"/><circle cx="19" cy="-37.4" r="1.3" fill="{INK}"/></g>')


def lay(x, y):
    """The gate with the columns (3, 1) and (1, 2)."""
    return (3*x+y, x+2*y)


def cells(n):
    """The small squares of the page, each with True if it lies in the ring and None if the ring cuts it."""
    for a in range(n):
        for b in range(n):
            q = [(a/n, b/n), ((a+1)/n, b/n), ((a+1)/n, (b+1)/n), (a/n, (b+1)/n)]
            near = [0 if lo < c*n < lo+1 else min(abs(lo/n-c), abs((lo+1)/n-c)) for lo, c in ((a, CX), (b, CY))]
            if near[0]**2+near[1]**2 < R*R:
                yield q, all((x-CX)**2+(y-CY)**2 <= R*R for x, y in q)


def house(x, y, s, roof=RED, wall='#f3ead6'):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" stroke="{INK}" stroke-width="1.4"><rect x="-14" y="-22" width="28" height="22" fill="{wall}"/><path d="M-18 -21 L0 -39 L18 -21 Z" fill="{roof}"/>'
            f'<rect x="-4" y="-11" width="8" height="11" fill="{WOOD}"/></g>')


# ---- 1: the ring on the page, the egg on the hill
b = [f'<rect width="760" height="360" fill="{SKY}"/>', f'<path d="M290 360 V150 Q500 70 760 130 V360 Z" fill="{HILL}"/>', '<rect width="300" height="360" fill="#efe3cb"/>', f'<rect x="30" y="34" width="240" height="292" fill="{PAPER}" stroke="#b9ae97" stroke-width="2"/>']
P = lambda x, y: (62+x*176, 268-y*176)
b += [poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)], GRASS, '#6f8a4e'), arrow(*P(0, 0), *P(1, 0), BLUE, 4, 11), arrow(*P(0, 0), *P(0, 1), RED, 4, 11)]
c = P(CX, CY)
b += [f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{176*R:.1f}" fill="none" stroke="#8a5a34" stroke-width="5" opacity=".75"/>', f'<circle cx="{c[0]+1.5:.1f}" cy="{c[1]-1:.1f}" r="{176*R-4:.1f}" fill="none" stroke="#8a5a34" stroke-width="1.4" opacity=".6"/>', plate(238, 62, 5, 16, 32)]
Q = lambda x, y: (350+x*84, 326-y*72)
b += [poly([Q(0, 0), Q(3, 1), Q(4, 3), Q(1, 2)], GRASS, '#6f8a4e'), line(*Q(0, 0), *Q(3, 1), BLUE, 5), line(*Q(3, 1), *Q(4, 3), '#d98a7c', 3), line(*Q(0, 0), *Q(1, 2), RED, 5), line(*Q(1, 2), *Q(4, 3), '#9db4e6', 3)]
b += [poly([Q(*lay(*p)) for p in RING], WATER, '#5b8fae', 2.4)]
g = Q(2.25, 1.24)
b += [goose(g[0], g[1]+4, .9, 1), f'<ellipse cx="{g[0]:.1f}" cy="{g[1]+3:.1f}" rx="24" ry="7" fill="{WATER}"/>', person('alice', 372, 226, .85, 1, 40), person(QUEENIE, 704, 344, .95, -1, 40), person('oliver', 628, 350, .85, -1, 6)]
save('1-ring.svg', 760, 360, b, 'On the left a page of the book with a square field and a round brown ring on it, like the ring of a cup; on the right the leaning field on the hill with a long pond like an egg, and a goose swims on it')

# ---- 2: small squares
b = [f'<rect width="760" height="380" fill="{PAPER}"/>']
P, Q = lambda x, y: (24+x*230, 312-y*230), lambda x, y: (330+x*104, 358-y*104)
for f, lay_ in ((P, lambda x, y: (x, y)), (Q, lay)):
    b.append(poly([f(*lay_(*p)) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], '#eef4e0', '#6f8a4e', 2))
    for q, whole in cells(20):
        b.append(poly([f(*lay_(*p)) for p in q], '#8fc1dc' if whole else '#dcebf2', '#ffffff', .8))
    b.append(poly([f(*lay_(*p)) for p in RING], 'none', '#2f6d92', 3))
b += [arrow(*P(0, 0), *P(1, 0), BLUE, 4, 11), arrow(*P(0, 0), *P(0, 1), RED, 4, 11), arrow(*Q(0, 0), *Q(3, 1), BLUE, 4, 11), arrow(*Q(0, 0), *Q(1, 2), RED, 4, 11), arrow(272, 196, 330, 196, SOFT, 5, 14), plate(301, 164, 5, 18, 36)]
save('2-squares.svg', 760, 380, b, 'On the left a circle on a page of small squares, on the right the long egg on a leaning page of small leaning fields; the pieces inside are dark and the pieces at the rim are pale')

# ---- 3: the village on the table
def village(x, y, s):
    w = [house(x-52*s, y-10*s, .9*s, '#4f7f8c'), house(x-14*s, y-17*s, 1.05*s, '#a8503a'), house(x+30*s, y-12*s, .85*s, '#7c6a45'), f'<path d="M{x-52*s:.1f} {y+10*s:.1f} h{104*s:.1f} v{12*s:.1f} h{-104*s:.1f} Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>']
    top = f'<path d="M{x-70*s:.1f} {y+10*s:.1f} Q{x-60*s:.1f} {y-24*s:.1f} {x-6*s:.1f} {y-25*s:.1f} T{x+70*s:.1f} {y+10*s:.1f} Z" fill="{HILL}" stroke="#6f8a4e" stroke-width="1.4"/>'
    return [top]+w+[f'<ellipse cx="{x+8*s:.1f}" cy="{y+1*s:.1f}" rx="{30*s:.1f}" ry="{6*s:.1f}" fill="{WATER}" stroke="#5b8fae" stroke-width="1.6"/>', f'<path d="M{x-70*s:.1f} {y+10*s:.1f} h{140*s:.1f}" stroke="{INK}" stroke-width="{3*s:.1f}"/>']


b = ['<rect width="760" height="360" fill="#e9dfca"/>', '<rect y="306" width="760" height="54" fill="#c9b48d"/>']
b += [*village(120, 212, 1), *village(420, 200, 2), '<path d="M70 236 V318 M170 236 V318 M322 246 V324 M518 246 V324" stroke="#7a5a36" stroke-width="7"/>']
for x, y, t in ((120, 258, -120), (420, 266, 0)):
    b += [f'<circle cx="{x}" cy="{y}" r="17" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>', line(x, y, x+13*sin(t*pi/180), y-13*cos(t*pi/180), INK, 3), text(x+38, y+7, 1 if t else 2, 20, INK)]
jug = lambda x, y, c: f'<path d="M{x-9} {y} L{x-11} {y-16} Q{x-6} {y-22} {x-7} {y-28} H{x+8} Q{x+6} {y-22} {x+11} {y-16} L{x+9} {y} Z M{x+9} {y-22} q12 2 2 15" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
b += [jug(120, 346, WATER)]+[jug(340+i*25, 348, WATER) for i in range(8)]
b += [person('oliver', 618, 336, 1.15, -1, 6), jug(585, 300, WATER), person(CLERK, 698, 336, 1.1, -1, 30), person('alice', 244, 336, 1.1, 1, 50)]
save('3-village.svg', 760, 360, b, 'Two tables with the same small village; the knob of the first is at 1 and under it stands one jug, the knob of the second is at 2 and everything is twice as long, and under it stand eight jugs')

# ---- 4: the evening
b = ['<defs><linearGradient id="e8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f6b86"/><stop offset=".55" stop-color="#e2a878"/><stop offset="1" stop-color="#f3d3a0"/></linearGradient></defs>', '<rect width="760" height="370" fill="url(#e8)"/>', '<circle cx="176" cy="190" r="26" fill="#f7e2a6"/>', '<path d="M0 196 H760 V260 H0 Z" fill="#6f8ea6"/>']
b += [f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>' for x, y, w, h, c in ((520, 66, 170, 40, '#444d66'), (640, 44, 150, 44, '#39415a'), (420, 48, 120, 30, '#525c77'), (700, 96, 130, 30, '#444d66'), (300, 34, 90, 20, '#667089'))]
b += [f'<path d="M{x-13} {y} H{x+13} L{x+8} {y+8} H{x-8} Z" fill="#3a3f52"/>'+line(x, y, x, y-20, '#3a3f52', 2) for x, y in ((250, 214), (300, 208), (346, 218), (392, 210), (440, 220), (486, 212))]
b += ['<path d="M0 250 Q240 214 460 244 T760 232 V370 H0 Z" fill="#8fa872"/>', '<path d="M318 344 L346 286 M346 344 L318 286 M470 344 L498 286 M498 344 L470 286" stroke="#5e4426" stroke-width="6"/>', '<rect x="296" y="278" width="224" height="10" rx="3" fill="#a87c4c" stroke="#5e4426"/>', f'<path d="M340 277 L360 262 H470 L452 277 Z" fill="{PAPER}" stroke="#8d8063" stroke-width="1.6"/>', '<circle cx="446" cy="269" r="5" fill="#c2410c"/>', '<circle cx="432" cy="269" r="5" fill="#1d4ed8"/>']
b += [person(GREGORY, 206, 350, 1.05, 1, 10), person(QUEENIE, 272, 350, 1.05, 1, 36), person(CLERK, 548, 350, 1.05, -1, 36), person(GWEN, 616, 352, 1.05, -1, 8), person('oliver', 104, 356, 1, 1, 60), person('alice', 48, 356, 1, 1, 8), person('abel', 696, 352, 1.05, -1, 8), goose(400, 352, 1, -1)]
save('4-evening.svg', 760, 370, b, 'Evening on the field above the bay; the deed lies on the folding table, seven people and a goose stand round it, small boats lie on the water, and dark clouds come up')

# ---- 5: the fish for home
FISH = [(1, 2), (2, 3), (4, 3), (5, 2), (6, 3), (6, 1), (5, 2), (4, 1), (2, 1)]
b = [f'<rect width="760" height="230" fill="{PAPER}"/>']
P2 = lambda x, y: (24+x*27, 176-y*27)
Q2 = lambda x, y: (250+(2*x+y)*27, 176-y*27)
for f in (P2, Q2):
    b += [line(*f(i, 0), *f(i, 4), '#c9d8df', 1.4) for i in range(8)]+[line(*f(0, i), *f(7, i), '#c9d8df', 1.4) for i in range(5)]
    b += [poly([f(*p) for p in FISH], '#f0b27a', INK, 2), f'<circle cx="{f(2, 2.3)[0]:.1f}" cy="{f(2, 2.3)[1]:.1f}" r="3.4" fill="{INK}"/>']
b += [arrow(*P2(0, 0), *P2(1, 0), BLUE, 4, 9), arrow(*P2(0, 0), *P2(0, 1), RED, 4, 9), arrow(*Q2(0, 0), *Q2(1, 0), BLUE, 4, 9), arrow(*Q2(0, 0), *Q2(0, 1), RED, 4, 9), plate(256, 60, 2, 16, 32)]
save('5-fish.svg', 760, 230, b, 'A fish on squared paper, and the same fish on a page of leaning fields, where it is longer and leans to the right')

# ---- the still picture of the play
b = [f'<rect width="460" height="260" rx="12" fill="{HILL}"/>']
P, Q = lambda x, y: (18+x*140, 196-y*140), lambda x, y: (206+x*60, 226-y*60)
for f, lay_ in ((P, lambda x, y: (x, y)), (Q, lay)):
    b.append(poly([f(*lay_(*p)) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], '#eef4e0', INK, 1.4))
    b += [poly([f(*lay_(*p)) for p in q], '#8fc1dc' if whole else '#dcebf2', '#ffffff', .7) for q, whole in cells(10)]
    b.append(poly([f(*lay_(*p)) for p in RING], 'none', '#2f6d92', 2.4))
b += [arrow(*P(0, 0), *P(1, 0), BLUE, 4, 10), arrow(*P(0, 0), *P(0, 1), RED, 4, 10), arrow(*Q(0, 0), *Q(3, 1), BLUE, 4, 10), arrow(*Q(0, 0), *Q(1, 2), RED, 4, 10), plate(182, 126, 5, 16, 32)]
save('play-still.svg', 460, 260, b, 'A round pond on a page of squares, and the long pond that a gate makes of it')
