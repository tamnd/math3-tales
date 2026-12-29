"""The pictures of A1 10.7. Every crease and every sound path comes from the numbers of the tale."""
from math import hypot

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

ELEANOR = ('nell', dict(coat='#2b3350', hair='#3a2a22', h=132))
ARTHUR = ('dealer', dict(coat='#80868f', hair='#5d5850', legs='#4a4a55'))
ROSAMUND = ('clara', dict(coat='#2f5fa8', hair='#f2f0ea', h=130))
BLACK, NAIL = '#2f2e33', f'stroke="{INK}" stroke-width="2.5"'
SHEET = [(-1.6, -2.2), (6.2, -2.2), (6.2, 5), (-1.6, 5)]


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def mirror(v, p):
    c = 2*(v[0]*p[0]+v[1]*p[1])/(v[0]**2+v[1]**2)
    return p[0]-c*v[0], p[1]-c*v[1]


def cut(pts, v, side):
    """The part of a sheet on one side of the crease through the origin that is square to v."""
    out, f = [], [side*(v[0]*x+v[1]*y) for x, y in pts]
    for k, p in enumerate(pts):
        q, a, b = pts[k-1], f[k-1], f[k]
        if a*b < 0:
            out.append((q[0]+(p[0]-q[0])*a/(a-b), q[1]+(p[1]-q[1])*a/(a-b)))
        if b >= 0:
            out.append(p)
    return out


class Plane:
    def __init__(self, x, y, u):
        self.x, self.y, self.u = x, y, u

    def at(self, p):
        return self.x+self.u*p[0], self.y-self.u*p[1]

    def seg(self, p, q, c, w=2, extra=''):
        return line(*self.at(p), *self.at(q), c, w, extra)

    def arrow(self, q, c, w=6, head=18):
        return arrow(*self.at((0, 0)), *self.at(q), c, w, head)

    def shape(self, pts, c, extra=''):
        return f'<polygon points="{" ".join("{:.1f},{:.1f}".format(*self.at(p)) for p in pts)}" fill="{c}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round" {extra}/>'


# ---- 1: the programme, open and folded
V = (-2, 4)
P, Q = Plane(100, 256, 37), Plane(452, 256, 37)
b = [rect(0, 0, 780, 440, '#efe3cf'), P.shape(SHEET, PAPER)]
b += [P.seg((k, -2.2), (k, 5), SOFT, 1) for k in range(-1, 7)]+[P.seg((-1.6, k), (6.2, k), SOFT, 1) for k in range(-2, 6)]
b += [P.seg((-1.6, -.8), (6.2, 3.1), INK, 3.5, 'stroke-dasharray="12 8"'), P.seg((3, 4), (5, 0), INK, 2, 'stroke-dasharray="3 6"')]
b += [P.arrow((3, 4), BLUE), P.arrow((5, 0), RED), disc(*P.at((0, 0)), 6, INK), disc(*P.at((4, 2)), 6, GOLD, NAIL)]
b += [text(P.at((1.2, 2.4))[0]-14, P.at((1.2, 2.4))[1], '5', 26, BLUE), text(*P.at((2.5, -.65)), '5', 26, RED)]
low, high = cut(SHEET, V, -1), [mirror(V, p) for p in cut(SHEET, V, 1)]
b += [Q.shape(low, PAPER), Q.shape(high, '#e9dfc6', 'opacity=".93"'), Q.arrow((5, 0), RED, 9, 24), Q.arrow((5, 0), BLUE, 4, 14)]
b += [Q.seg((-1.6, -.8), (6.2, 3.1), INK, 5), disc(*Q.at((0, 0)), 6, INK)]
save('1-fold.svg', 780, 440, b, 'On the left a sheet with squares, two arrows of length 5 from one point and a dashed crease between them. On the right the sheet is folded along the crease, and the one arrow lies on the other')

# ---- 2: the hall from the side
u, x0, y0 = 42, 170, 298
hit = (x0+3*u, y0-4*u)
b = [rect(0, 0, 880, 460, '#cbb7a0'), f'<path d="M40 60 L400 34 H850 V400 H40 Z" fill="#f1e4c9" stroke="{INK}" stroke-width="4"/>']
b += [rect(40, 366, 380, 34, '#c9a15f', NAIL), rect(22, 58, 20, 342, '#8f8a82', NAIL)]
floor = [(420+k*62, 400-k*22) for k in range(7)]
b += ['<path d="M420 400 '+' '.join(f'V{y} H{x+62}' for x, y in floor)+f' V430 H420 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2.5"/>']
b += [line(96, 366, 96, 74, INK, 9), line(96, 104, hit[0]-60, hit[1]+20, INK, 6)]
b += [line(hit[0]-84, hit[1]+42, hit[0]+84, hit[1]-42, INK, 15), line(hit[0]-82, hit[1]+41, hit[0]+82, hit[1]-41, '#c98f4a', 9)]
b += [line(x, 336, x, 366, BLACK, 8) for x in (128, 268)]
b += [f'<path d="M106 312 H284 C294 312 298 320 298 330 V344 H106 Z" fill="{BLACK}" stroke="{INK}" stroke-width="2"/>', rect(94, 326, 26, 8, '#fbf8ef', f'stroke="{INK}"')]
for k, (x, y) in enumerate(floor[1:6]):
    b += [disc(x+30, y-60, 11, ('#8a6a4a', '#4a4038', '#b08a5a', '#6b4a2e', '#7c7a75')[k], f'stroke="{INK}" stroke-width="2"')]
    b += [f'<path d="M{x+16} {y} V{y-34} Q{x+30} {y-56} {x+44} {y-34} V{y} Z" fill="{(BLUE, "#a8553a", "#5f7a52", "#7a5a86", "#4f6d7a")[k]}" stroke="{INK}" stroke-width="2"/>']
xr, yr = floor[6][0]+30, floor[6][1]
b += [person(ROSAMUND, xr, yr, .9, -1, 60), line(799, 160, 786, 108, INK, 4), disc(786, 107, 5, RED, NAIL)]
b += [arrow(x0, y0, *hit, BLUE, 7, 20), arrow(hit[0]+6, hit[1], 766, hit[1], RED, 7, 20)]
b += [text(x0+1.5*u-20, y0-2*u, '5', 26, BLUE), text(hit[0]+2.5*u+40, hit[1]+32, '5', 26, RED)]
b += [line(x0, y0, x0+3*u, y0, INK, 2.5, 'stroke-dasharray="4 7"'), line(x0+3*u, y0, *hit, INK, 2.5, 'stroke-dasharray="4 7"'), text(hit[0]+16, y0-2*u+12, '4', 24, INK), text(x0+2.1*u, y0-8, '3', 24, INK)]
save('2-hall.svg', 880, 460, b, 'The hall from the side. The sound goes from the piano three forward and four up to a tilted board, and from there level to a woman in the last row')

# ---- 3: too close, and the far mirror
P = Plane(64, 210, 58)
b = [rect(0, 0, 820, 400, PAPER), line(400, 30, 400, 370, INK, 1.5)]
b += [P.arrow((5, .2), BLUE, 4, 14), P.arrow((5, 0), RED, 4, 14)]
for ex, ey in ((.1, 0), (0, 0), (-.09, -.02)):
    v = (5-hypot(5, .2)+ex, .2+ey)
    n = hypot(*v)
    d = (v[1]/n, -v[0]/n)
    b.append(P.seg((-.6*d[0], -.6*d[1]), (5.4*d[0], 5.4*d[1]), INK, 3, 'stroke-dasharray="12 8"'))
b += [disc(*P.at((0, 0)), 6, INK)]
F = Plane(610, 210, 33)
v, n = (10.004, .2), hypot(10.004, .2)
d = (-v[1]/n, v[0]/n)
b += [F.seg((-5, 0), (5, .2), INK, 2.5, 'stroke-dasharray="3 6"'), F.arrow((5, .2), BLUE), F.arrow((-5, 0), RED), F.seg((-4.8*d[0], -4.8*d[1]), (4.8*d[0], 4.8*d[1]), INK, 4, 'stroke-dasharray="12 8"'), disc(*F.at((0, 0)), 6, INK)]
save('3-close.svg', 820, 400, b, 'On the left two arrows that are almost the same, and three different creases between them. On the right one arrow goes to the right and the other to the left, with one upright crease')

# ---- 4: the concert and the pencil row
b = [rect(0, 0, 820, 520, '#efe3cf'), f'<path d="M0 0 H96 C72 90 78 190 40 284 H0 Z M820 0 H724 C748 90 742 190 780 284 H820 Z" fill="#9b2f3f" stroke="{INK}"/>', f'<path d="M0 270 H820 V306 H0 Z" fill="#d2b07c" stroke="{INK}"/>']
b += [line(260, 88, 560, 30, INK, 15), line(263, 87, 557, 31, '#c98f4a', 9), person(ELEANOR, 232, 282, .95, 1, 44), rect(196, 232, 52, 10, '#7a2f2f', NAIL), line(204, 242, 200, 284, INK, 5), line(240, 242, 244, 284, INK, 5)]
b += [line(x, 236, x, 284, BLACK, 10) for x in (300, 500)]
b += [f'<path d="M272 186 H510 C526 186 530 198 530 212 V240 H272 Z" fill="{BLACK}" stroke="{INK}" stroke-width="2"/>', f'<path d="M290 186 L330 96 C400 84 480 108 514 186 Z" fill="#46454c" stroke="{INK}" stroke-width="2.5"/>', rect(258, 212, 44, 11, '#fbf8ef', f'stroke="{INK}" stroke-width="1.5"')]
b += [person(ARTHUR, 612, 284, .95, -1, 8), person(ROSAMUND, 684, 284, .9, -1, 50)]
b += [rect(0, 306, 820, 214, PAPER), line(0, 306, 820, 306, INK, 3)]
rows = (((2, 2, -2, -2), BLUE, 'W', 110), ((3, -3, 3, -3), RED, 'M', 290), ((7, -7, -7, 7), GOLD, 'S', 470), ((12, -8, -6, 2), INK, '', 680))
for vals, c, s, x in rows:
    b.append(line(x-72, 420, x+72, 420, INK, 2))
    for k, a in enumerate(vals):
        h = 6.2*abs(a)
        b.append(rect(x-62+k*32, 420-h if a > 0 else 420, 26, h, c, f'stroke="{INK}" stroke-width="2"'))
    if s:
        b.append(text(x, 506, s, 28, INK))
    else:
        b += [text(x-49+k*32, 506, str(a).replace('-', '\u2212'), 21, INK) for k, a in enumerate(vals)]
b += [text(200, 430, '+', 34, INK), text(380, 430, '+', 34, INK), text(574, 430, '=', 34, INK)]
save('4-concert.svg', 820, 520, b, 'A pianist at a grand piano under a tilted board. Below, bars for four beats: two times W, three times M and seven times S together make the row 12, minus 8, minus 6, 2')

# ---- the still picture of the play
P = Plane(320, 270, 44)
b = [rect(0, 0, 640, 420, PAPER)]+[line(k, 0, k, 420, SOFT, 1) for k in range(12, 640, 44)]+[line(0, k, 640, k, SOFT, 1) for k in range(6, 420, 44)]
b += [P.seg((6*-.9, 6*-.3), (6*.9, 6*.3), INK, 4, 'stroke-dasharray="14 9"'), P.arrow((3, 4), BLUE, 7, 20), P.arrow(mirror((-.3, .9), (3, 4)), RED, 7, 20)]
b += [disc(*P.at((5, 0)), 14, 'none', f'stroke="{RED}" stroke-width="4"'), disc(*P.at((-5, 0)), 14, 'none', f'stroke="{RED}" stroke-width="3" stroke-dasharray="5 5"'), disc(*P.at((0, 0)), 7, INK)]
save('play-still.svg', 640, 420, b, 'Squared paper with a blue arrow, a dashed crease and the red image of the arrow. Two rings mark the places where it can land')
