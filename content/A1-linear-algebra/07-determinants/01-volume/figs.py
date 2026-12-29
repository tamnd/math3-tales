"""The pictures of A1 7.1. The field has the sides (3, 1) and (1, 2), as in sums.py."""
from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

GRASS, HILL, SKY, BRASS = '#cfe0b4', '#b9cf97', '#dfeaf2', '#c9a13b'
GWEN = ('nell', dict(coat='#5b6b8c', hair='#3a2a22'))
GREGORY = ('edmund', dict(coat='#7c6a45', hair='#cbb58b'))
QUEENIE = ('clara', dict(coat='#a8503a', hair='#e6dfd0'))


def poly(points, fill, stroke=INK, w=1.6, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def grid(P, x0, x1, y0, y1, c='#8aa071', w=1):
    """The lines of the squares between the corners (x0, y0) and (x1, y1)."""
    return [line(*P(x, y0), *P(x, y1), c, w) for x in range(x0, x1+1)]+[line(*P(x0, y), *P(x1, y), c, w) for y in range(y0, y1+1)]


def goose(x, y, s=1.0, look=1):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})"><path d="M-3 0 v8 M5 0 v8" stroke="#d97706" stroke-width="2.4"/><path d="M-20 -14 C-14 4 14 6 18 -8 C20 -18 6 -20 -4 -17 C-10 -16 -14 -16 -20 -14 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="{INK}" stroke-width="8.4" stroke-linecap="round"/><path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="#fffdf7" stroke-width="5.8" stroke-linecap="round"/><path d="M20 -39 L30 -35 L20 -33 Z" fill="#d97706"/><circle cx="19" cy="-37.4" r="1.3" fill="{INK}"/></g>')


def plate(x, y, s, size=17, w=40):
    """A small brass plate with a number, held by two screws."""
    return f'<rect x="{x-w/2:.1f}" y="{y-13:.1f}" width="{w}" height="26" rx="4" fill="{BRASS}" stroke="{INK}"/><circle cx="{x-w/2+5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/><circle cx="{x+w/2-5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/>'+text(x, y+6, s, size, INK)


def columns(x, y, m, colors, size=17, dx=26, dy=25):
    """Numbers in columns between two brackets; (x, y) is the middle."""
    n, k = len(m), len(m[0]); W, H = k*dx, n*dy
    g = f'<path d="M{x-W/2+6:.1f} {y-H/2:.1f} h-8 v{H} h8 M{x+W/2-6:.1f} {y-H/2:.1f} h8 v{H} h-8" fill="none" stroke="{INK}" stroke-width="2"/>'
    return g+''.join(text(x+(j-(k-1)/2)*dx, y+(i-(n-1)/2)*dy+6, m[i][j], size, colors[j]) for i in range(n) for j in range(k))


def sheet(x, y, m, colors, number, tilt=0):
    """One old drawing: four numbers, a small field and the brass number."""
    P = lambda a, b: (x-52+a*11, y+30-b*11)
    a, b = (m[0][0], m[1][0]), (m[0][1], m[1][1])
    g = f'<g transform="rotate({tilt} {x} {y})"><rect x="{x-70}" y="{y-48}" width="140" height="96" fill="#f3e6bf" stroke="{INK}"/>'+poly([P(0, 0), P(*a), P(a[0]+b[0], a[1]+b[1]), P(*b)], GRASS, INK, 1)
    return g+arrow(*P(0, 0), *P(*a), colors[0], 2.4, 6)+arrow(*P(0, 0), *P(*b), colors[1], 2.4, 6)+columns(x+34, y-14, m, colors, 14, 20, 19)+plate(x+38, y+30, number, 14, 34)+'</g>'


# ---- 1: the house of the surveyor
b = ['<rect width="760" height="400" fill="#efe3cb"/><rect y="322" width="760" height="78" fill="#cfae83"/>', *(line(0, y, 760, y, '#bd9a6d', 1.4) for y in (344, 370))]
b += [f'<rect x="560" y="64" width="150" height="120" fill="{SKY}" stroke="{WOOD}" stroke-width="8"/><path d="M564 160 C600 118 660 112 706 140 V180 H564 Z" fill="{HILL}"/>', line(635, 64, 635, 184, WOOD, 5), '<rect x="664" y="104" width="16" height="16" fill="#b7a48a" stroke="#6d5a44"/><path d="M664 104 v-6 h4 v6 M676 104 v-6 h4 v6" fill="#b7a48a" stroke="#6d5a44"/>']
b += [line(20, 46, 540, 40, '#8a6a48', 2)]
for i, x in enumerate((44, 142, 248, 352, 452)):
    h, c = (92, 78, 98, 74, 88)[i], ('#f0dfb0', '#eadba9', '#f3e6bf', '#e6d49c', '#f0dfb0')[i]
    b += [f'<rect x="{x}" y="{46-i}" width="76" height="{h}" fill="{c}" stroke="#a48c58"/><rect x="{x+12}" y="{40-i}" width="6" height="14" fill="{WOOD}"/><rect x="{x+58}" y="{40-i}" width="6" height="14" fill="{WOOD}"/>']
    q = [(x+12, 46-i+h-16), (x+12+(30, 22, 40, 26, 18)[i], 46-i+h-16-(6, 14, 4, 18, 22)[i])]; r = ((10, 34, 8, 30, 36)[i], (34, 12, 40, 10, 16)[i])
    b += [poly([q[0], q[1], (q[1][0]+r[0], q[1][1]-r[1]), (q[0][0]+r[0], q[0][1]-r[1])], HILL, '#6f8a4e', 1.2), f'<rect x="{x+56}" y="{46-i+h-14}" width="14" height="8" rx="2" fill="{BRASS}"/>']
b += [person(GREGORY, 86, 366, 1.12, 1, 6), person(QUEENIE, 690, 366, 1.12, -1, 10), person(GWEN, 376, 330, 1.14, -1, -30)]
b += [f'<path d="M190 330 L176 398 M560 330 L574 398" stroke="#6d4f30" stroke-width="9"/><path d="M196 262 H548 L590 334 H154 Z" fill="{WOOD}" stroke="{INK}"/>']
b += ['<g transform="translate(262 300) scale(1 .62)">'+sheet(0, 0, ((3, 1), (1, 2)), (BLUE, RED), '5', -6)+'</g>', '<g transform="translate(470 300) scale(1 .62)">'+sheet(0, 0, ((1, 3), (2, 1)), (RED, BLUE), '−5', 5)+'</g>']
b += [f'<rect x="318" y="322" width="112" height="7" rx="2" fill="{BRASS}" stroke="{INK}" transform="rotate(-2 370 324)"/>', person('oliver', 150, 384, 1.1, 1, 16), person('alice', 612, 390, 1.12, -1, 12)]
save('1-house.svg', 760, 400, b, 'The room of a surveyor with old drawings of fields hanging on a line; on the table lie two drawings of the same field, one with a 5 in brass and one with a minus 5; a goose keeper and an old woman point at them, Oliver and Alice look on')

# ---- 2: from the book to the hill
b = [f'<rect width="760" height="350" fill="{PAPER}"/>', f'<rect x="24" y="96" width="196" height="196" rx="6" fill="#fffdf7" stroke="{INK}"/><path d="M24 96 q98 12 196 0" fill="none" stroke="{SOFT}"/>']
P = lambda x, y: (62+x*96, 256-y*96)
b += [poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)], GRASS), arrow(*P(0, 0), *P(1, 0), BLUE, 4, 11), arrow(*P(0, 0), *P(0, 1), RED, 4, 11), f'<circle cx="{P(0, 0)[0]}" cy="{P(0, 0)[1]}" r="6" fill="{INK}"/>', goose(P(.5, .5)[0], P(.5, .5)[1]+14, .95)]
b += [f'<path d="M262 300 V170 C262 96 392 96 392 170 V300 H372 V176 C372 122 282 122 282 176 V300 Z" fill="#b98b5a" stroke="{INK}" stroke-width="1.8"/><rect x="284" y="176" width="86" height="124" fill="#f6efe0"/>', columns(327, 216, ((3, 1), (1, 2)), (BLUE, RED), 21, 32, 32), arrow(228, 274, 254, 274, SOFT, 3, 9), arrow(400, 274, 426, 274, SOFT, 3, 9)]
P = lambda x, y: (452+x*66, 292-y*66)
b += [f'<rect x="{P(0, 4)[0]-14}" y="{P(0, 4)[1]-14+14}" width="{4*66+28}" height="{4*66+14}" rx="6" fill="{HILL}"/>', *grid(P, 0, 4, 0, 4, '#9ab278'), poly([P(0, 0), P(3, 1), P(4, 3), P(1, 2)], GRASS, INK, 2)]
b += [arrow(*P(0, 0), *P(3, 1), BLUE, 4, 11), arrow(*P(0, 0), *P(1, 2), RED, 4, 11), f'<circle cx="{P(0, 0)[0]}" cy="{P(0, 0)[1]}" r="6" fill="{INK}"/>']
save('2-gate.svg', 760, 350, b, 'On the left a square in a book with a goose on it and two arrows from one corner, in the middle a gate with the numbers 3 and 1 in the first column and 1 and 2 in the second, on the right the leaning field that comes out, on a grid of squares')

# ---- 3: the box around the field
P = lambda x, y: (56+x*92, 316-y*92)
b = [f'<rect width="760" height="350" fill="{PAPER}"/>', poly([P(0, 0), P(4, 0), P(4, 3), P(0, 3)], '#fffdf7')]
for pts, c in (([(3, 0), (4, 0), (4, 1), (3, 1)], '#e9c46a'), ([(0, 2), (1, 2), (1, 3), (0, 3)], '#e9c46a'), ([(0, 0), (3, 0), (3, 1)], '#a9c4e8'), ([(4, 3), (1, 3), (1, 2)], '#a9c4e8'), ([(0, 0), (1, 2), (0, 2)], '#efb3a3'), ([(4, 3), (3, 1), (4, 1)], '#efb3a3')): b.append(poly([P(*p) for p in pts], c))
b += [poly([P(0, 0), P(3, 1), P(4, 3), P(1, 2)], GRASS, INK, 2.6), *grid(P, 0, 4, 0, 3, '#6b7a55', 1)]
b += [text(*P(3.5, .43), 1, 22), text(*P(.5, 2.43), 1, 22), text(*P(2.18, .26), '3/2', 18), text(*P(1.82, 2.64), '3/2', 18), text(*P(.27, 1.27), 1, 20), text(*P(3.73, 1.62), 1, 20), goose(P(1.45, 1.5)[0], P(1.45, 1.5)[1]+12, .95), goose(P(2.45, 1.5)[0], P(2.45, 1.5)[1]+12, .95)]
for i, (c, n, s) in enumerate((('#fffdf7', '', '4 · 3 = 12'), ('#e9c46a', '2 ·', '1 = 2'), ('#a9c4e8', '2 ·', '3/2 = 3'), ('#efb3a3', '2 ·', '1 = 2'))):
    y = 84+i*46
    b += [f'<rect x="478" y="{y-20}" width="30" height="28" fill="{c}" stroke="{INK}"/>', text(530, y, ('' if i == 0 else '− ')+(n+' '+s).strip(), 22, INK, 'start')]
b += [line(478, 246, 710, 246, INK, 2), poly([(480, 288), (506, 280), (512, 262), (486, 270)], GRASS), text(530, 286, '= 5', 26, INK, 'start')]
save('3-box.svg', 760, 350, b, 'The leaning field inside a box of 4 by 3 squares; around it lie two small squares, two flat triangles and two steep triangles; 12 minus 2 minus 3 minus 2 is 5; two geese stand on the two whole squares in the field')

# ---- 4: the two walks
b = [f'<rect width="760" height="330" fill="{PAPER}"/>']
for x0, who, look, first, order, num in ((50, GREGORY, 1, BLUE, ((3, 1), (4, 3), (1, 2)), '5'), (430, QUEENIE, 1, RED, ((1, 2), (4, 3), (3, 1)), '−5')):
    P = lambda x, y, x0=x0: (x0+x*68, 276-y*68)
    b += [*grid(P, 0, 4, 0, 3, '#c9c3b0'), poly([P(0, 0), P(3, 1), P(4, 3), P(1, 2)], GRASS, SOFT, 1.4)]
    cx, cy = P(2, 1.5); walk = [(0, 0), *order]
    pts = [(cx+(P(*p)[0]-cx)*1.13, cy+(P(*p)[1]-cy)*1.13) for p in walk]
    pairs = [*zip(pts, pts[1:]+pts[:1], strict=True)]
    for i, (p, q) in enumerate(pairs):
        s, t = .04, .95
        b.append(arrow(p[0]+(q[0]-p[0])*s, p[1]+(q[1]-p[1])*s, p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, first if i == 0 else (RED if first == BLUE else BLUE) if i == 1 else SOFT, 4 if i < 2 else 2.4, 11 if i < 2 else 8))
    b += [f'<circle cx="{P(0, 0)[0]}" cy="{P(0, 0)[1]}" r="6" fill="{INK}"/>', plate(cx+4, cy, num, 22, 58), person(who, P(1.85, .1)[0] if who == GREGORY else P(.28, 1.3)[0], P(1.85, .02)[1]+6 if who == GREGORY else P(.28, 1.3)[1], .56, look, -40)]
save('4-walks.svg', 760, 330, b, 'The same field twice: on the left Gregory walks along the wall first and has the field on his left hand, number 5; on the right Queenie walks along the hedge first and has it on her right hand, number minus 5')

# ---- 5: a crate that leans
def V(ox, oy, k=46):
    return lambda x, y, z: (ox+k*(x+.45*y), oy-k*(z+.34*y))


def crate(P, u, v, w, fills):
    """The three faces of the box with the edges u, v, w that one can see, and the three hidden edges."""
    add = lambda *ps: tuple(sum(c) for c in zip(*ps, strict=True))
    O = (0, 0, 0)
    g = [poly([P(*O), P(*u), P(*add(u, w)), P(*w)], fills[0]), poly([P(*u), P(*add(u, v)), P(*add(u, v, w)), P(*add(u, w))], fills[1]), poly([P(*w), P(*add(u, w)), P(*add(u, v, w)), P(*add(v, w))], fills[2])]
    return g+[line(*P(*v), *P(*q), INK, 1.2, 'stroke-dasharray="4 4"') for q in (O, add(u, v), add(v, w))]


b = [f'<rect width="760" height="280" fill="{PAPER}"/>', *crate(V(70, 236, 62), (2, 0, 0), (0, 3, 0), (0, 0, 2), ('#e3c08c', '#c99f66', '#f0d9b0'))]
P = V(410, 236, 56)
b += [arrow(316, 150, 392, 150, SOFT, 4, 12), *crate(P, (2, 0, 0), (1, 3, 0), (1, 1, 2), ('#e3c08c', '#c99f66', '#f0d9b0')), arrow(*P(0, 0, 0), *P(2, 0, 0), BLUE, 4, 11), arrow(*P(0, 0, 0), *P(1, 3, 0), RED, 4, 11), arrow(*P(0, 0, 0), *P(1, 1, 2), GREEN, 4, 11)]
save('5-crate.svg', 760, 280, b, 'A box that stands straight, and the same box pushed over; three arrows from one corner are the edges of the leaning box')

# ---- the still picture of the play
P = lambda x, y: (230+x*42, 190-y*42)
b = [f'<rect width="460" height="330" rx="12" fill="{HILL}"/>', *grid(P, -5, 5, -3, 4, '#a3ba82'), line(*P(-5, 0), *P(5, 0), '#7d9560', 2), line(*P(0, -3), *P(0, 4), '#7d9560', 2), poly([P(0, 0), P(3, 1), P(4, 3), P(1, 2)], GRASS, INK, 2)]
b += [arrow(*P(0, 0), *P(3, 1), BLUE, 4, 11), arrow(*P(0, 0), *P(1, 2), RED, 4, 11), f'<circle cx="{P(0, 0)[0]}" cy="{P(0, 0)[1]}" r="6" fill="{INK}"/>', plate(60, 40, '?', 22, 58), goose(P(-2.6, -1.8)[0], P(-2.6, -1.8)[1], 1, 1), goose(P(-4, -2.2)[0], P(-4, -2.2)[1], .8, 1)]
b += [text(P(3.3, .7)[0], P(3.3, .7)[1], '(3, 1)', 15, BLUE), text(P(.4, 2.3)[0], P(.4, 2.3)[1], '(1, 2)', 15, RED)]
save('play-still.svg', 460, 330, b, 'A field with the sides (3, 1) and (1, 2) on a grid, a brass plate with a question mark, and two geese who wait')
