"""The pictures of A1 7.2. The wall is (3, 1), the old hedge (1, 2) and the new hedge (4, 3), as in sums.py."""
from random import Random

from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, arrow, line, person, save, text

GRASS, HILL, SKY, BRASS = '#cfe0b4', '#b9cf97', '#dfeaf2', '#c9a13b'
GWEN = ('nell', dict(coat='#5b6b8c', hair='#3a2a22'))
GREGORY = ('edmund', dict(coat='#7c6a45', hair='#cbb58b'))
QUEENIE = ('clara', dict(coat='#a8503a', hair='#e6dfd0'))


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


def hedge(p, q, r=9, seed=1, young=()):
    """A row of bushes from p to q; the bushes with the numbers in young are lighter."""
    R = Random(seed); n = round(((q[0]-p[0])**2+(q[1]-p[1])**2)**.5/(r*1.25)); g = ''
    for i in range(n+1):
        t = i/n; x, y = p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t
        g += f'<circle cx="{x+R.uniform(-2, 2):.1f}" cy="{y+R.uniform(-2, 2)-r*.5:.1f}" r="{r*R.uniform(.85, 1.15):.1f}" fill="{"#9cc56a" if i in young else "#4f7a3a"}" stroke="#35542a" stroke-width="1"/>'
    return g


def stones(p, q, seed=2):
    """A dry wall from p to q."""
    R = Random(seed); n = round(((q[0]-p[0])**2+(q[1]-p[1])**2)**.5/17); g = ''
    for i in range(n):
        for k in (0, 1):
            t = (i+.5+.35*k)/n; x, y = p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t
            g += f'<ellipse cx="{x:.1f}" cy="{y-10*k:.1f}" rx="{R.uniform(8, 10):.1f}" ry="{R.uniform(5.5, 7):.1f}" fill="{R.choice(["#b9b2a6", "#a8a196", "#c7c0b3"])}" stroke="#6b665c"/>'
    return g


# ---- 1: on the hill
b = [f'<rect width="760" height="400" fill="{SKY}"/><path d="M0 170 C160 110 420 70 760 96 V400 H0 Z" fill="{HILL}"/><path d="M0 330 C200 300 520 330 760 296 V400 H0 Z" fill="#a9c284"/>']
b += ['<g fill="#b7a48a" stroke="#6d5a44"><path d="M588 92 V58 h12 v-14 h10 v14 h16 V34 h14 v24 h12 v36 Z"/><path d="M604 34 V16 l8 -8 8 8 V44 H604 Z"/></g><rect x="610" y="66" width="9" height="28" fill="#6d5a44"/>']
A, B, C, D, E = (150, 316), (520, 268), (660, 132), (290, 180), (30, 212)
b += [poly([A, B, C, D], GRASS, '#7d9560', 1.4), stones(A, B), hedge(A, D, 10, 3, (3, 5, 6, 9, 11)), line(*A, 60, 196, '#6f8a4e', 3, 'stroke-dasharray="3 9"'), line(*D, 60, 196, '#6f8a4e', 2, 'stroke-dasharray="3 9"')]
b += [f'<circle cx="{A[0]}" cy="{A[1]}" r="12" fill="#8d877b" stroke="{INK}"/>', f'<path d="M560 176 l26 -44 34 6 -20 44 Z" fill="#a5764a" stroke="{INK}"/><path d="M586 132 l20 -16 36 8 -22 14 Z" fill="#8a4f35" stroke="{INK}"/>']
b += [person(GWEN, 330, 206, .8, -1, 20), person('oliver', 430, 372, 1, -1, 20), person('alice', 362, 378, 1, 1, 40), person(GREGORY, 600, 374, 1.05, -1, 10), person(QUEENIE, 216, 384, 1.05, -1, 70), goose(664, 366, 1, -1), goose(706, 374, 1, -1), goose(520, 212, .6, 1)]
b += [f'<path d="M296 184 q60 40 128 178" fill="none" stroke="{BRASS}" stroke-width="2.4" stroke-dasharray="5 3"/>', '<path d="M20 60 q18 -22 40 -8 q22 -18 40 4 q24 -2 22 16 H12 q-6 -10 8 -12 Z" fill="#fffdf7" opacity=".9"/>']
save('1-hill.svg', 760, 400, b, 'A field on a hill between a stone wall and a hedge; the hedge has young bushes in its gaps, and a dotted line shows where it stood once; Gwen holds a brass chain at the far end, Oliver holds the other end; the neighbours and the geese look on')

# ---- 2: the slide
b = [f'<rect width="760" height="330" fill="{PAPER}"/>']
for x0, k in ((30, 0), (318, 1)):
    P = lambda x, y, x0=x0: (x0+x*58, 280-y*58)
    n = 7 if k else 4
    b += [*grid(P, 0, n, 0, 4, '#c9c3b0')]
    v = (4, 3) if k else (1, 2)
    if k: b.append(poly([P(0, 0), P(3, 1), P(4, 3), P(1, 2)], 'none', '#8aa071', 1.6, 'stroke-dasharray="6 5"'))
    for i in range(8):
        s, t = i/8, (i+1)/8
        q = [(s*v[0], s*v[1]), (s*v[0]+3, s*v[1]+1), (t*v[0]+3, t*v[1]+1), (t*v[0], t*v[1])] if not k else [(s*1+3*s, s*2+s), (s+3*s+3, 2*s+s+1), (t+3*s+3, 2*t+s+1), (t+3*s, 2*t+s)]
        b.append(poly([P(*p) for p in q], GRASS if i % 2 else '#bcd49a', '#6f8a4e', .9))
    b += [arrow(*P(0, 0), *P(3, 1), BLUE, 4, 11), arrow(*P(0, 0), *P(*v), RED, 4, 11), f'<circle cx="{P(0, 0)[0]}" cy="{P(0, 0)[1]}" r="6" fill="{INK}"/>', plate(*P((3+v[0])/2+.35*k, (1+v[1])/2), 5, 20, 46)]
P = lambda x, y: (318+x*58, 280-y*58)
b += [arrow(*P(1.15, 2.4), *P(3.7, 3.25), GREEN, 3, 10)]
save('2-slide.svg', 760, 330, b, 'On the left the old field, cut into eight strips along the wall; on the right each strip has slid along the wall, the higher the farther, and the hedge is now the long arrow (4, 3); the plate says 5 both times')

# ---- 3: the three laws
b = [f'<rect width="760" height="300" fill="{PAPER}"/>', *(f'<rect x="{x}" y="12" width="{w}" height="276" rx="10" fill="#fffdf7" stroke="{SOFT}" stroke-width="2"/>' for x, w in ((12, 366), (390, 176), (578, 170)))]
P = lambda x, y: (40+x*33, 238-y*33)
b += [poly([P(0, 0), P(3, 1), P(4, 3), P(1, 2)], GRASS), poly([P(1, 2), P(4, 3), P(3.6, 5), P(.6, 4)], '#f4dc9c'), arrow(*P(0, 0), *P(3, 1), BLUE, 3.4, 10), arrow(*P(0, 0), *P(1, 2), RED, 3.4, 10), arrow(*P(1, 2), *P(.6, 4), '#b45309', 3.4, 10)]
P = lambda x, y: (228+x*33, 238-y*33)
b += [text(206, 160, '=', 30), poly([P(0, 0), P(3, 1), P(3.6, 5), P(.6, 4)], '#e2dfa6'), poly([P(0, 0), P(.6, 4), P(1, 2)], 'none', '#8a8f6a', 1.2, 'stroke-dasharray="4 4"'), arrow(*P(0, 0), *P(3, 1), BLUE, 3.4, 10), arrow(*P(0, 0), *P(.6, 4), RED, 3.4, 10)]
b += [arrow(424, 206, 536, 150, BLUE, 7, 15), arrow(424, 206, 536, 150, RED, 2.6, 9), plate(478, 244, 0, 20, 46)]
b += [poly([(618, 206), (708, 206), (708, 116), (618, 116)], GRASS), arrow(618, 206, 708, 206, BLUE, 4, 11), arrow(618, 206, 618, 116, RED, 4, 11), plate(663, 244, 1, 20, 46)]
b += [text(40, 44, 1, 20, SOFT), text(414, 44, 2, 20, SOFT), text(602, 44, 3, 20, SOFT)]
save('3-laws.svg', 760, 300, b, 'Three panels: two fields on one wall are together as big as one field whose hedge goes from the start to the end; two sides that lie on each other give nought; the square of the book is one')

# ---- 4: the quince cheese
b = ['<rect width="760" height="270" fill="#efe3cb"/><rect y="196" width="760" height="74" fill="#b98b5a"/>', line(0, 196, 760, 196, INK, 1.4)]
for x0, k in ((70, 0), (400, 1)):
    b.append(f'<rect x="{x0-20}" y="206" width="290" height="10" rx="4" fill="#f6efe0" stroke="{INK}"/>')
    for i in range(12):
        y, x = 206-10*(i+1), x0+k*i*9.5
        b.append(f'<path d="M{x:.1f} {y} h130 l22 -9 v10 l-22 9 h-130 Z" fill="{("#d9843b", "#e39a55")[i % 2]}" stroke="#8a4a1c" stroke-width=".9"/>')
    y, x = 86, x0+k*11*9.5
    b += [f'<path d="M{x:.1f} {y} l22 -9 h130 l-22 9 Z" fill="#f0b476" stroke="#8a4a1c" stroke-width=".9"/>', line(x0-6, 206, x-6, 88, RED, 3)]
b += [arrow(286, 140, 372, 140, SOFT, 4, 12)]
save('4-cheese.svg', 760, 270, b, 'A straight loaf of orange quince cheese, cut into twelve slices, and the same loaf with each slice pushed a little farther than the one under it; the slanting edge is longer, the slices are the same')

# ---- the still picture of the play
b = [f'<rect width="460" height="280" rx="12" fill="{HILL}"/>', line(230, 14, 230, 220, PAPER, 3)]
for x0, v in ((26, (1, 2)), (244, (4, 3))):
    P = lambda x, y, x0=x0: (x0+x*28, 200-y*28)
    b += [*grid(P, 0, 7, 0, 6, '#a3ba82'), poly([P(0, 0), P(3, 1), P(3+v[0], 1+v[1]), P(*v)], '#e4efcf', INK, 1.8), arrow(*P(0, 0), *P(3, 1), BLUE, 3.4, 10), arrow(*P(0, 0), *P(*v), RED, 3.4, 10), plate(x0+98, 244, '?', 20, 50)]
save('play-still.svg', 460, 280, b, 'Two leaning fields side by side, each with a brass plate on which there is a question mark')
