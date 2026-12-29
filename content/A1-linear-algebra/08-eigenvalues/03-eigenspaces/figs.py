"""The pictures of A1 8.3: the two seams, the drum with three ropes, the wall of beads seen from two places."""
from math import cos, radians, sin

from kit import *


def poly(p, fill, c=INK, w=2, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'

# ---- 1. the seams before and after the board, in one scale
A = lambda x, y: (4*x + y, 2*x + 3*y)
u = 25; b = []
for ox, oy, i0, i1, j0, j1, f in ((52, 214, -1, 3, -3, 2, lambda *v: v), (250, 176, -1, 7, -5, 6, A)):
    X, Y = (lambda x, ox=ox: ox+u*x), (lambda y, oy=oy: oy-u*y)
    b += [f'<rect x="{X(i0)}" y="{Y(j1)}" width="{u*(i1-i0)}" height="{u*(j1-j0)}" fill="#fff" stroke="{SOFT}"/>']
    b += [line(X(i), Y(j0), X(i), Y(j1), '#ece6d6', 1) for i in range(i0+1, i1)] + [line(X(i0), Y(j), X(i1), Y(j), '#ece6d6', 1) for j in range(j0+1, j1)]
    p, q = f(1, 1), f(1, -2)
    b += [poly([(X(0), Y(0)), (X(p[0]), Y(p[1])), (X(q[0]), Y(q[1]))], '#f3ecd9', '#cdbb95', 1.5)]
    b += [arrow(X(0), Y(0), X(p[0]), Y(p[1]), BLUE, 3.2, 11), arrow(X(0), Y(0), X(q[0]), Y(q[1]), RED, 3.2, 11), f'<circle cx="{X(0)}" cy="{Y(0)}" r="4" fill="{INK}"/>']
b += [arrow(146, 176, 208, 176, SOFT, 5, 16)]
b += [text(250+u*2.2, 176-u*3.3, '× 5', 19, BLUE), text(250+u*.35, 176+u*3.1, '× 2', 19, RED)]
b += [person('nell', 494, 312, 1.25, -1, 8), line(441, 200, 424, 188, INK, 3), line(441, 204, 422, 200, INK, 3), f'<circle cx="446" cy="198" r="5" fill="none" stroke="{INK}" stroke-width="2.5"/><circle cx="446" cy="208" r="5" fill="none" stroke="{INK}" stroke-width="2.5"/>']
save('1-seams.svg', 560, 326, b, 'Left: two seams, the arrows (1, 1) and (1, -2). Right: what the board makes of them, (5, 5) and (2, -4), on the same two roads')

# ---- 2. the drum: ropes from the hands up to the drum, and from the drum to the corners of the sail
b = ['<rect y="372" width="760" height="38" fill="#e9dcc0"/>', '<path d="M0 66 L380 10 L760 66" fill="none" stroke="#cdbb95" stroke-width="10"/>', line(60, 82, 700, 82, '#cdbb95', 9)]
cols = [BLUE, RED, GREEN]; hands = []
for who, x in (('alice', 74), ('oliver', 168), ('nell', 266)):
    h = dict(alice=104, oliver=118, nell=136)[who]; s = 1.22; a = radians(72); L = 42 if who == 'nell' else 34
    hands.append((x+s*(7+L*cos(a)), 394+s*(-h+42-L*sin(a))))
corners = [(452, 176), (694, 150), (590, 344)]
dx = [352, 368, 384]
b += [poly(corners, '#fffaf0', '#cdbb95', 2)]
for t in (.2, .4, .6, .8):
    (x1, y1), (x2, y2), (x3, y3) = corners
    b += [line(x1+(x3-x1)*t, y1+(y3-y1)*t, x2+(x3-x2)*t, y2+(y3-y2)*t, '#e2a48a', 9)]
b += [poly(corners, 'none', '#cdbb95', 2.5)]
for (hx, hy), c, d in zip(hands, cols, dx, strict=True):
    b += [f'<path d="M{hx:.1f} {hy:.1f} L{d} 112" fill="none" stroke="{c}" stroke-width="3"/>', f'<path d="M{hx:.1f} {hy:.1f} C{hx+4:.1f} {hy+60:.1f} {hx-10:.1f} {hy+90:.1f} {hx+12:.1f} 392" fill="none" stroke="{c}" stroke-width="2.5" opacity=".6"/>']
for (cx, cy), c, d in zip(corners, cols, dx, strict=True):
    b += [f'<path d="M{d} 112 L{cx} {cy}" fill="none" stroke="{c}" stroke-width="3"/>', f'<circle cx="{cx}" cy="{cy}" r="6" fill="{c}"/>']
b += [f'<rect x="336" y="90" width="64" height="44" rx="6" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
b += [line(d, 92, d, 132, c, 7) for d, c in zip(dx, cols, strict=True)]
b += [f'<circle cx="326" cy="112" r="11" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/><circle cx="326" cy="112" r="3.5" fill="{INK}"/>']
b += [f'<path d="M412 88 a30 30 0 0 1 0 48" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>', f'<polygon points="402,136 418,128 420,143" fill="{GOLD}"/>']
b += [person('alice', 74, 394, 1.22, 1, 72), person('oliver', 168, 394, 1.22, 1, 72), person('nell', 266, 394, 1.22, 1, 72)]
b += [line(392, 384, 424, 390, '#7a7a80', 7), '<circle cx="391" cy="384" r="6" fill="#7a7a80"/>', cat(468, 396, 1.0, look=-1)]
save('2-drum.svg', 760, 410, b, 'Alice, Oliver and Nell each hold a rope; the three ropes run round one drum under the roof to the three corners of a striped sail; the iron pin of the drum lies on the floor beside the cat')

# ---- 3. the beads in the room
E = radians(20)
def view(a, ox, oy, u):
    a = radians(a)
    return lambda x, y, z: (ox+u*(-x*sin(a)+y*cos(a)), oy-u*(z*cos(E)-(x*cos(a)+y*sin(a))*sin(E)))
BEADS = [(1, -1, 0), (0, -1, 1), (1, -2, 1), (3, -5, 2), (2, -4, 2), (1, -3, 2), (3, -1, -2), (4, -1, -3), (2, 1, -3)]
WALL = [(5, -5, 0), (5, 0, -5), (0, 5, -5), (-5, 5, 0), (-5, 0, 5), (0, -5, 5)]
def room(P, wall):
    c = [line(*P(*[-5*e for e in d]), *P(*[5*e for e in d]), '#cfc8b6', 1.6) for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    c += [text(P(*q)[0], P(*q)[1]+4, n, 14, k) for q, n, k in (((6, 0, 0), 'Alice', BLUE), ((0, 6, 0), 'Oliver', RED), ((0, 0, 5.7), 'Nell', GREEN))]
    if wall: c.append(poly([P(*w) for w in WALL], '#f0d9b5', '#d9b98a', 1.5, 'fill-opacity=".55"'))
    c += [line(*P(-2.6, -2.6, -2.6), *P(2.6, 2.6, 2.6), GREEN, 3, 'stroke-dasharray="7 6"')]
    for p in BEADS:
        c += [f'<circle cx="{P(*p)[0]:.1f}" cy="{P(*p)[1]:.1f}" r="7" fill="{RED}" stroke="#fff" stroke-width="1.5"/>']
    return c + [f'<circle cx="{P(0, 0, 0)[0]:.1f}" cy="{P(0, 0, 0)[1]:.1f}" r="6" fill="{INK}"/>']
b = [f'<rect x="8" y="8" width="296" height="284" rx="8" fill="#fff" stroke="{SOFT}"/><rect x="316" y="8" width="296" height="284" rx="8" fill="#fff" stroke="{SOFT}"/>']
b += room(view(35, 156, 150, 19), False) + room(view(149.9, 464, 150, 19), True)
save('3-wall.svg', 620, 300, b, 'Left: nine beads like a swarm round a knot. Right: from another place the nine beads and the knot stand in one line, the edge of a wall, and the line of the equal pulls crosses it')

# ---- the still picture of the play: Alice 2, Oliver -3, Nell 1
b = []
for k, (p, c) in enumerate(zip((2, -3, 1), cols, strict=True)):
    x = 40+62*k
    b += [line(x-18, 120, x+34, 120, INK, 1.4), f'<rect x="{x-12}" y="{120-22*max(p, 0)}" width="18" height="{22*abs(p)}" fill="{c}" opacity=".45"/>', f'<rect x="{x+10}" y="{120-22*max(p, 0)}" width="18" height="{22*abs(p)}" fill="{c}"/>', text(x+8, 212, f'{p}'.replace('-', '−'), 17, c)]
P = view(35, 330, 122, 19)
b += [poly([P(*[.6*e for e in w]) for w in WALL], '#f0d9b5', '#d9b98a', 1.5, 'fill-opacity=".45"')]
b += [line(*P(*[-4*e for e in d]), *P(*[4*e for e in d]), '#cfc8b6', 1.6) for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
b += [f'<circle cx="{P(*p)[0]:.1f}" cy="{P(*p)[1]:.1f}" r="7" fill="{RED}" stroke="#fff" stroke-width="1.5"/>' for p in ((1, -1, 0), (0, -1, 1), (2, -3, 1))] + [f'<circle cx="{P(0, 0, 0)[0]:.1f}" cy="{P(0, 0, 0)[1]:.1f}" r="5" fill="{INK}"/>']
save('play-still.svg', 440, 240, b, 'The pulls 2, minus 3 and 1 add up to nothing, so each corner moves as its hand moved; in the room their beads lie on a wall')
