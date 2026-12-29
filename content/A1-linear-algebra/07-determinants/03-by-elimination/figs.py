"""The pictures of A1 7.3. The barn has the edges (2, 1, 1), (2, 3, 1) and (2, 2, 4), as in sums.py."""
from random import Random

from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, arrow, line, person, save, text

GRASS, HILL, SKY, BRASS = '#cfe0b4', '#b9cf97', '#dfeaf2', '#c9a13b'
BOARD = ('#d9a066', '#bb7f49', '#efc896')
GWEN = ('nell', dict(coat='#5b6b8c', hair='#3a2a22'))
GREGORY = ('edmund', dict(coat='#7c6a45', hair='#cbb58b'))


def poly(points, fill, stroke=INK, w=1.6, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def plate(x, y, s, size=17, w=40):
    """A small brass plate with a number, held by two screws."""
    return f'<rect x="{x-w/2:.1f}" y="{y-13:.1f}" width="{w}" height="26" rx="4" fill="{BRASS}" stroke="{INK}"/><circle cx="{x-w/2+5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/><circle cx="{x+w/2-5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/>'+text(x, y+6, s, size, INK)


def goose(x, y, s=1.0, look=1):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})"><path d="M-3 0 v8 M5 0 v8" stroke="#d97706" stroke-width="2.4"/><path d="M-20 -14 C-14 4 14 6 18 -8 C20 -18 6 -20 -4 -17 C-10 -16 -14 -16 -20 -14 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="{INK}" stroke-width="8.4" stroke-linecap="round"/><path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="#fffdf7" stroke-width="5.8" stroke-linecap="round"/><path d="M20 -39 L30 -35 L20 -33 Z" fill="#d97706"/><circle cx="19" cy="-37.4" r="1.3" fill="{INK}"/></g>')


def crate(P, u, v, w, fills):
    """The three faces of the box with the edges u, v, w that one can see, and the three hidden edges."""
    add = lambda *ps: tuple(sum(c) for c in zip(*ps, strict=True))
    O = (0, 0, 0)
    g = [poly([P(*O), P(*u), P(*add(u, w)), P(*w)], fills[0]), poly([P(*u), P(*add(u, v)), P(*add(u, v, w)), P(*add(u, w))], fills[1]), poly([P(*w), P(*add(u, w)), P(*add(u, v, w)), P(*add(v, w))], fills[2])]
    return g+[line(*P(*v), *P(*q), INK, 1.2, 'stroke-dasharray="4 4"') for q in (O, add(u, v), add(v, w))]


def V(ox, oy, k=46):
    """East goes to the right, north goes back into the picture, up is up."""
    return lambda x, y, z: (ox+k*(x+.38*y), oy-k*(z+.42*y))


def rows(x, y, m, size=17, dx=26, dy=25, new=None):
    """A table in which each row is one edge; the row with the number new has a bar beside it."""
    n, k = len(m), len(m[0]); W, H = k*dx, n*dy
    g = f'<path d="M{x-W/2+6:.1f} {y-H/2:.1f} h-8 v{H} h8 M{x+W/2-6:.1f} {y-H/2:.1f} h8 v{H} h-8" fill="none" stroke="{INK}" stroke-width="2"/>'
    if new is not None: g += f'<rect x="{x-W/2+3:.1f}" y="{y+(new-(n-1)/2)*dy-dy/2+1:.1f}" width="{W-6}" height="{dy-2}" rx="4" fill="#f6e3b0"/>'
    return g+''.join(text(x+(j-(k-1)/2)*dx, y+(i-(n-1)/2)*dy+6, m[i][j], size, (BLUE, RED, GREEN)[i]) for i in range(n) for j in range(k))


def edges(P, m, w=4):
    return [arrow(*P(0, 0, 0), *P(*m[i]), (BLUE, RED, GREEN)[i], w, 10) for i in range(3)]


# ---- 1: the pull
b = [f'<rect width="760" height="400" fill="{SKY}"/><path d="M0 238 C200 190 500 176 760 206 V400 H0 Z" fill="{HILL}"/><path d="M0 344 C240 322 520 346 760 326 V400 H0 Z" fill="#a9c284"/>']
P = V(116, 338, 37)
b += crate(P, (2, 1, 1), (2, 3, 1), (2, 2, 4), BOARD)[:3]
u, v, w = (2, 1, 1), (2, 3, 1), (2, 2, 4)
mix = lambda a, c, d: P(*(a*u[i]+c*v[i]+d*w[i] for i in range(3)))
b += [line(*mix(t/6, 0, 0), *mix(t/6, 0, 1), '#8a5a2c', 1.4) for t in range(1, 6)]+[line(*mix(1, t/6, 0), *mix(1, t/6, 1), '#7a4a22', 1.4) for t in range(1, 6)]
b += [poly([mix(.36, 0, 0), mix(.64, 0, 0), mix(.64, 0, .5), mix(.36, 0, .5)], '#6b3f1f'), f'<path d="M{mix(.4, 0, .02)[0]:.1f} {mix(.4, 0, .02)[1]:.1f} q-24 -8 -30 8 q20 10 40 2 Z" fill="#e6c757" stroke="#a88a2c"/>']
top = mix(1, 0, .97)
b += [line(top[0], top[1], 548, 272, '#8a6a48', 4), line(548, 272, 690, 286, '#8a6a48', 4), f'<circle cx="{top[0]:.1f}" cy="{top[1]:.1f}" r="5" fill="{BRASS}" stroke="{INK}"/>']
b += [person('boris', 566, 372, 1.02, -1, 4), person('magnus', 660, 376, 1.02, -1, 2), person('oliver', 470, 384, .98, -1, 48), person('alice', 70, 386, .98, 1, 30), person(GWEN, 724, 256, .62, -1, 10), goose(296, 372, .9, 1), goose(346, 388, .9, -1)]
save('1-pull.svg', 760, 400, b, 'A wooden barn on a hill that leans to one side, to the back and up the slope; two giants pull on a rope at its upper corner, Oliver gives the sign, Alice stands beside the barn with her hand raised')

# ---- 2: three pulls
steps = [([[2, 1, 1], [2, 3, 1], [2, 2, 4]], None), ([[2, 1, 1], [0, 2, 0], [2, 2, 4]], 1), ([[2, 1, 1], [0, 2, 0], [0, 1, 3]], 2), ([[2, 1, 1], [0, 2, 0], [0, 0, 3]], 2)]
b = [f'<rect width="760" height="360" fill="{PAPER}"/>']
for i, (m, new) in enumerate(steps):
    x0 = (18, 246, 424, 600)[i]
    P = V(x0, 250, 27)
    b += [*crate(P, *m, BOARD), *edges(P, m, 3.4), rows((92, 306, 474, 654)[i], 306, m, new=new)]
b += [arrow(x, 306, x+34, 306, SOFT, 3.4, 10) for x in (180, 372, 546)]
save('2-pulls.svg', 760, 360, b, 'Four boxes in a row, each with its table of three edges; with each step one edge becomes shorter and straighter, and the box in the end stands upright on a floor that still slopes')

# ---- 3: the drain
R = Random(7)
b = [f'<rect width="760" height="300" fill="{HILL}"/><path d="M0 0 H760 V70 C560 96 240 60 0 92 Z" fill="#a9c284"/>']
b += [f'<path d="M470 0 L760 0 V120 L520 96 Z" fill="{BOARD[0]}" stroke="{INK}"/>', *(line(500+i*42, 0, 536+i*38, 98+3.4*i, '#8a5a2c', 1.6) for i in range(6))]
b += ['<path d="M330 34 C360 150 300 200 190 300 H372 C452 210 470 130 440 34 Z" fill="#8d877b"/>', '<path d="M352 30 C382 150 322 206 224 300 H340 C416 206 440 128 416 30 Z" fill="#9cc7dc"/><ellipse cx="385" cy="34" rx="56" ry="30" fill="#2b2a28"/>']
for t in (0, 1, 2, 3, 4):
    b += [f'<ellipse cx="{328-t*30+6*(t%2)}" cy="{88+t*46}" rx="15" ry="10" fill="{("#b9b2a6", "#a8a196", "#c7c0b3")[t%3]}" stroke="#6b665c"/><ellipse cx="{452-t*21-3*(t%2)}" cy="{86+t*46}" rx="15" ry="10" fill="{("#a8a196", "#c7c0b3", "#b9b2a6")[t%3]}" stroke="#6b665c"/>']
b += [f'<path d="M{372-14*t} {100+36*t} q14 -6 26 0" fill="none" stroke="#e7f3f8" stroke-width="2.4" stroke-linecap="round"/>' for t in range(5)]
for x, y in ((388, 82), (372, 118), (400, 140), (352, 168), (374, 196), (322, 214), (300, 252), (338, 262), (268, 284)):
    a = R.randint(0, 180)
    b.append(f'<path d="M0 0 C6 -9 17 -9 22 0 C16 7 6 7 0 0 Z" fill="{R.choice(["#3b5bdb", "#4c6ef5", "#5c7cfa"])}" stroke="#26365e" stroke-width=".9" transform="translate({x} {y}) rotate({a})"/>')
b += [person('alice', 130, 252, .95, 1, -36), person('oliver', 640, 268, .95, -1, -44), goose(560, 262, .9, -1)]
save('3-drain.svg', 760, 300, b, 'An old stone channel under the corner of the barn; clear water runs out of a dark hole in the hill, and blue petals swim on it; Alice and Oliver bend over it')

# ---- 4: two ways to lean
b = [f'<rect width="760" height="250" fill="{PAPER}"/>']
Q = lambda x0: (lambda x, y: (x0+x*17, 214-y*17))
P = Q(40); b += [poly([P(0, 0), P(6, 0), P(6, 10), P(0, 10)], '#f0d9b0', INK, 2.4), text(*P(3, 4.6), 60, 22)]
P = Q(250); s, c = 10*.5, 10*.866
b += [arrow(176, 90, 226, 60, SOFT, 3.4, 10), poly([P(0, 0), P(6, 0), P(6+s, c), P(s, c)], '#f0d9b0', INK, 2.4), text(*P(5.5, 3.9), 52, 22), line(*P(-1, 10), *P(12, 10), SOFT, 1.6, 'stroke-dasharray="5 5"')]
P = Q(520); b += [arrow(176, 150, 226, 170, 'none', 1, 1)]
for i in range(10): b.append(poly([P(i*.58, i), P(6+i*.58, i), P(6+i*.58, i+1), P(i*.58, i+1)], ('#d9843b', '#e39a55')[i % 2], '#8a4a1c', 1))
b += [f'<rect x="{P(5.6, 5)[0]-22:.1f}" y="{P(5.6, 5)[1]-15:.1f}" width="44" height="28" rx="6" fill="{PAPER}"/>', text(P(5.6, 5)[0], P(5.6, 5)[1]+7, 60, 22), line(*P(-1, 10), *P(13, 10), SOFT, 1.6, 'stroke-dasharray="5 5"'), line(486, 30, 486, 226, SOFT, 1.5)]
save('4-frames.svg', 760, 250, b, 'A frame of 6 by 10 holds 60; the same frame pushed over is lower and holds only 52; a pile of ten slices that has slid is as high as before and holds 60')

# ---- the still picture of the play
b = ['<rect width="460" height="290" rx="12" fill="#efe3cb"/>']
P = V(24, 262, 28); m = [[2, 1, 1], [2, 3, 1], [2, 2, 4]]
b += [*crate(P, *m, BOARD), *edges(P, m), rows(388, 90, m, 20, 30, 30), plate(388, 190, '?', 22, 58)]
save('play-still.svg', 460, 290, b, 'A leaning box with three coloured edges, a table with one row for each edge, and a brass plate with a question mark')
