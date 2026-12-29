"""The pictures of T1 2.2. The ways and the rows of hooks are computed as in sums.py."""
from itertools import pairwise
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, SKIN, SOFT, WOOD, cat, line, person, save, text

HILL, HILL2, WALL, STONE = '#7f9a76', '#8fa888', '#efe6d2', '#d9d2c3'
COAT = ['#8a7a55', '#c2410c', '#4d7c5a', '#8f86ad', '#2f6f8f', '#b57f9a', '#7a4a2b', '#6f9bb0', '#94a05f', '#7c3aed', '#b08d57', '#a9736a']


def lenn(x, y, s=1.0, look=1, arm=60):
    """Mistress Lennadom: long, straight, a dark red dress, a small grey knot of hair, on the points of her shoes."""
    a = radians(arm)
    ax, ay = 6+44*cos(a), -108-44*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-5 -26 L-4 0 M5 -26 L6 0" stroke="{PAPER}" stroke-width="5"/><path d="M-5 -26 L-4 -9 M5 -26 L6 -9" stroke="#e8d9c8" stroke-width="4"/><path d="M-7 -10 L-3 1 L0 -10 Z M3 -10 L7 1 L10 -10 Z" fill="{INK}"/>'
    g += f'<path d="M-6 -116 C-9 -90 -7 -76 -16 -24 L17 -24 C8 -76 9 -92 7 -116 Z" fill="#7b2d3b" stroke="{INK}" stroke-width="1.3"/><rect x="-3" y="-128" width="7" height="14" fill="{SKIN}"/>'
    g += f'<line x1="4" y1="-110" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#7b2d3b" stroke-width="7" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="{SKIN}"/><path d="M-4 -110 L-15 -88 L-5 -76" fill="none" stroke="#7b2d3b" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<ellipse cx="1" cy="-140" rx="11" ry="13.5" fill="{SKIN}"/><path d="M-10 -136 C-14 -158 10 -160 12 -146 C4 -150 -4 -148 -10 -136 Z" fill="#8d8a86"/><circle cx="-7" cy="-157" r="6.5" fill="#8d8a86"/><circle cx="4" cy="-141" r="1.5" fill="{INK}"/><circle cx="9" cy="-141" r="1.5" fill="{INK}"/><path d="M4 -133 h6" stroke="{INK}" stroke-width="1.4"/></g>'
    return g


def dancer(x, y, k, s=1.0, up=False, c=None):
    """A dancer from behind, on tiptoe, with a number on the back; (x, y) is the point between the feet."""
    c = c or COAT[(k-1) % 12]
    arm = 'M-9 -44 L-22 -62 M9 -44 L22 -62' if up else 'M-10 -44 L-15 -22 M10 -44 L15 -22'
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-5 -18 L-4 0 M5 -18 L4 0" stroke="#4a4a55" stroke-width="5" stroke-linecap="round"/><path d="{arm}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
    g += f'<path d="M-11 -48 L11 -48 L14 -16 L-14 -16 Z" fill="{c}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/><circle cx="0" cy="-59" r="10.5" fill="{["#5a4632", "#2f2320", "#a9742a", "#8a5a2b"][k % 4]}" stroke="{INK}" stroke-width=".8"/>'
    return g+text(0, -24, k, 22, PAPER, 'middle', 'font-weight="700"')+'</g>'


def spot(cx, cy, r, i, n=12, ry=None):
    a = 2*pi*i/n
    return cx+r*sin(a), cy-(ry or r)*cos(a)


def heads(*cs):
    return '<defs>'+''.join(f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in cs)+'</defs>'


def ring(cx, cy, r, n, hit=(), rs=14, size=15, first=1):
    """A flat dial with the numbers first to n."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{SOFT}" stroke-width="1.5"/>'
    for i in range(first, n+1):
        x, y = spot(cx, cy, r, i, n)
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rs}" fill="{GOLD if i == 1 and 1 in hit else "#ead7b6" if i in hit else "#fff"}" stroke="{INK if i in hit else SOFT}" stroke-width="1.7"/>'+text(x, y+size*.35, i, size, INK if i in hit else '#9a9484', 'middle', 'font-weight="700"')
    return g


def go(cx, cy, r, n, i, j, c=BLUE, rs=14, w=2.6):
    """An arrow from place i to place j."""
    (x1, y1), (x2, y2) = spot(cx, cy, r, i, n), spot(cx, cy, r, j, n)
    d = ((x2-x1)**2+(y2-y1)**2)**.5
    ux, uy = (x2-x1)/d, (y2-y1)/d
    return f'<path d="M{x1+ux*(rs+1):.1f} {y1+uy*(rs+1):.1f} L{x2-ux*(rs+3):.1f} {y2-uy*(rs+3):.1f}" stroke="{c}" stroke-width="{w}" fill="none" marker-end="url(#h{c[1:]})"/>'


def way(a, n):
    w = [1]
    while (x := w[-1]*a % n) not in w: w.append(x)
    return w+[x]


def organ(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><circle cx="-26" cy="-9" r="9" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="26" cy="-9" r="9" fill="none" stroke="{INK}" stroke-width="3"/><rect x="-40" y="-66" width="80" height="50" rx="4" fill="#8f4331" stroke="{INK}" stroke-width="1.6"/>'
    g += ''.join(f'<rect x="{-33+i*6}" y="{-60-abs(5.5-i)*1.5:.1f}" width="4" height="{34+abs(5.5-i)*1.5:.1f}" rx="1.5" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/>' for i in range(12))
    return g+f'<path d="M40 -42 h10 v12 h8" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/></g>'
OLD = ('edmund', dict(coat='#8a7a55', hair='#cfcac0'))


KIND = {1: '#3b3a36', 2: '#c2410c', 3: '#4d7c5a', 4: '#1d4ed8', 6: '#8a5fa8', 12: '#c79a2b'}
ROWS = {1: 1, 2: 1, 3: 2, 4: 2, 6: 2, 12: 4}


def slippers(x, y, s=1.0, c='#c98a94'):
    one = f'<path d="M0 0 C-7 6 -9 22 -5 34 C-2 41 6 41 8 33 C11 21 7 6 0 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M-3 13 C0 17 4 17 6 13" fill="none" stroke="{INK}" stroke-width="1"/>'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -4 L-7 8 M0 -4 L9 8" stroke="{INK}" stroke-width="1.2"/><g transform="translate(-8 6) rotate(8)">{one}</g><g transform="translate(9 8) rotate(-8)">{one}</g></g>'


def hook(x, y, c=INK):
    return f'<path d="M{x} {y-7} v7 q0 8 8 8 q7 0 7 -7" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/><circle cx="{x}" cy="{y-8}" r="3.6" fill="{c}"/>'


def turnip(x, y, k, s=1.0, hit=False):
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-3 -13 C-14 -26 -20 -24 -22 -20 C-14 -20 -8 -14 -2 -12 M1 -13 C-3 -30 4 -34 6 -34 C6 -26 5 -18 3 -12 M4 -12 C12 -24 20 -23 22 -18 C14 -19 9 -14 5 -11" fill="{GREEN}" stroke="#35573f" stroke-width="1"/>'
    return g+f'<ellipse cx="0" cy="0" rx="21" ry="14" fill="{GOLD if hit else "#f4ecdf"}" stroke="{INK}" stroke-width="1.4"/><path d="M-20 -4 C-12 -17 12 -17 20 -4 C8 -9 -8 -9 -20 -4 Z" fill="#9c5f8c"/>'+text(0, 9, k, 15, INK, 'middle', 'font-weight="700"')+'</g>'


# ---- 1: the cloakroom
b = ['<rect width="720" height="430" fill="#e9dfc8"/><rect y="372" width="720" height="58" fill="#b99b70"/>', line(0, 372, 720, 372, INK, 1.6)]
for i, n in enumerate(ROWS.values()):
    y = 44+i*46
    b += [f'<rect x="206" y="{y-14}" width="{92+n*54}" height="24" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/>', f'<rect x="214" y="{y-10}" width="44" height="16" rx="3" fill="#d6d2c6" stroke="{INK}" stroke-width="1.2"/><path d="M219 {y-4} q8 5 15 0 t18 2 M222 {y+2} q12 -5 26 0" fill="none" stroke="#8c8779" stroke-width="4" opacity=".75"/>']
    b += [hook(288+j*54, y+2) for j in range(n)]
b += [slippers(296+j*54, 292, .86 if j < 3 else .5) for j in range(4)]
b += [f'<rect x="596" y="40" width="94" height="112" fill="#cfe0e4" stroke="{INK}" stroke-width="2"/><path d="M596 112 C620 96 660 98 690 110 V152 H596 Z" fill="#8fa888"/>', line(643, 40, 643, 152, INK, 2), line(596, 96, 690, 96, INK, 2)]
b += [lenn(108, 402, 1.42, 1, 24), person('alice', 556, 408, 1.2, -1, 28), person('oliver', 640, 408, 1.2, -1, 4), cat(382, 410, .85, look=1)]
save('1-hooks.svg', 720, 430, b, 'A cloakroom with six rows of hooks, one, one, two, two, two and four hooks; the plates of the rows are too dirty to read; four pairs of slippers hang in the lowest row, one of them very small; Mistress Lennadom, Alice, Oliver and the cat')


# ---- 2: the chairs at beat four and at beat six
def chair(x, y, k, late, s=1.0):
    c = GOLD if late else '#ece5d5'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-15 0 V34 M15 0 V34 M-15 -2 V-42 M15 -2 V-42" stroke="{WOOD}" stroke-width="4.5" stroke-linecap="round"/><rect x="-16" y="-42" width="32" height="28" rx="4" fill="{c}" stroke="{INK}" stroke-width="1.4"/><rect x="-18" y="-3" width="36" height="8" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>'+text(0, -21, k, 19, INK if late else '#8c8779', 'middle', 'font-weight="700"')+'</g>'


b = [heads(BLUE, GREEN)]
for a, d, cx, c in ((5, 4, 175, BLUE), (4, 6, 545, GREEN)):
    w = way(a, 13)
    b += [ring(cx, 128, 100, 12, w)]+[go(cx, 128, 100, 12, p, q, c) for p, q in pairwise(w)]
    b += [text(cx+(0 if a == 5 else 6), 134 if a == 5 else 92, f'× {a}', 24, c, 'middle', 'font-weight="700"')]
    b += [chair(cx+(j-(d-1)/2)*50, 316, k, pow(k, 2, 13) != 1 and pow(k, 3, 13) != 1) for j, k in enumerate(w[:-1])]
b.append(line(360, 30, 360, 340, SOFT, 1.5))
save('2-chairs.svg', 720, 364, b, 'Left the way 1, 5, 12, 8 and four chairs with these numbers, 5 and 8 in gold; right the way 1, 4, 3, 12, 9, 10 and six chairs, 4 and 10 in gold')

# ---- 3: the watch and the rows of hooks
b = [f'<rect x="164" y="18" width="32" height="30" rx="6" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="180" cy="196" r="154" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="180" cy="196" r="138" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>']


def low(k):
    d = next(d for d in ROWS if k*d % 12 == 0)
    return k*d//12, d


def frac(x, y, j, d, c, size=17):
    if d == 1: return text(x, y+size*.4, 1, size*1.35, c, 'middle', 'font-weight="700"')
    return text(x, y-4, j, size, c, 'middle', 'font-weight="700"')+line(x-size*.55, y, x+size*.55, y, c, 1.8)+text(x, y+size*.88, d, size, c, 'middle', 'font-weight="700"')


for k in range(1, 13):
    (x, y), (j, d) = spot(180, 196, 108, k), low(k)
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="#fff" stroke="{KIND[d]}" stroke-width="3"/>', frac(x, y, j, d, KIND[d])]
b += [line(180, 196, 180, 250, INK, 5), line(180, 196, 218, 186, INK, 6), f'<circle cx="180" cy="196" r="7" fill="{INK}"/>']
for i, (d, n) in enumerate(ROWS.items()):
    y = 36+i*62
    b += [f'<rect x="390" y="{y-16}" width="{76+n*56}" height="25" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/><rect x="397" y="{y-13}" width="38" height="19" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>', text(416, y+3, d, 17, INK, 'middle', 'font-weight="700"')]
    for m, k in enumerate(k for k in range(1, 13) if low(k)[1] == d):
        x = 472+m*56
        b += [hook(x-7, y+1), f'<circle cx="{x}" cy="{y+25}" r="16" fill="#fff" stroke="{KIND[d]}" stroke-width="2.6"/>', frac(x, y+25, *low(k), KIND[d], 13)]
save('3-watch.svg', 720, 400, b, 'A watch whose twelve marks carry the shortest names 1/12, 1/6, 1/4, 1/3, 5/12, 1/2, 7/12, 2/3, 3/4, 5/6, 11/12 and 1; next to it six rows of hooks for the denominators 1, 2, 3, 4, 6, 12 with one, one, two, two, two and four of them')

# ---- 4: the turnip field
b = [f'<defs><linearGradient id="eve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8d86ad"/><stop offset=".7" stop-color="#e9b48a"/><stop offset="1" stop-color="#f3d3a0"/></linearGradient></defs><rect width="760" height="190" fill="url(#eve)"/><circle cx="600" cy="132" r="26" fill="#f6e3a8"/><path d="M0 150 C150 92 300 120 420 142 S660 120 760 150 V200 H0 Z" fill="{HILL}"/><rect y="176" width="760" height="264" fill="#8a7450"/>']
b += [f'<path d="M0 {y} C220 {y-9} 520 {y+9} 760 {y}" fill="none" stroke="#776240" stroke-width="3"/>' for y in range(200, 440, 22)]
b += [f'<path d="M84 160 V96 L140 60 L196 96 V160 Z" fill="{WALL}" stroke="{INK}" stroke-width="1.4"/><path d="M74 100 L140 56 L206 100" fill="none" stroke="#8f4331" stroke-width="9"/><rect x="128" y="118" width="24" height="42" fill="{WOOD}" stroke="{INK}"/><rect x="94" y="108" width="20" height="18" fill="{GOLD}" stroke="{INK}"/>']
b += [line(x, 158, x, 194, WOOD, 5) for x in range(12, 760, 62)]+[line(0, 168, 760, 168, WOOD, 4), line(0, 182, 760, 182, WOOD, 4)]
b += [organ(664, 226, .95), person(OLD, 736, 232, .8, -1, 6), person(('clara', dict(coat='#5d6b4a', hair='#d9d5cc')), 250, 228, .84, 1, -60), lenn(330, 232, .8, 1, -20), person('alice', 494, 228, .8, -1, 12), person('oliver', 550, 228, .8, -1, 34)]
P = {i: spot(372, 326, 236, i, 12, 76) for i in range(1, 13)}
b.append('<ellipse cx="372" cy="326" rx="236" ry="76" fill="none" stroke="#d9c79c" stroke-width="2" stroke-dasharray="3 9"/>')
b += [turnip(*P[i], i, 1.0, i == 7) for i in sorted(P, key=lambda i: P[i][1])]
b += [dancer(P[7][0], P[7][1]-9, 2, .98, True), cat(690, 420, .8, look=-1)]
save('4-turnips.svg', 760, 440, b, 'Evening over a field; twelve numbered turnips lie in a circle, and the small dancer with the 2 stands on turnip 7 with her arms up; behind the circle the old woman of the farm, Mistress Lennadom, Alice, Oliver and the organ man')

# ---- 5: the way of the Two in two songs
w = way(2, 13)
b = [heads(BLUE, GREEN), line(360, 20, 360, 300, SOFT, 1.5)]
for cx, part, c in ((180, w[:7], BLUE), (540, w[6:], GREEN)):
    b += [ring(cx, 144, 114, 12, part[1:], 16, 17)]+[go(cx, 144, 114, 12, p, q, c, 16, 2.8) for p, q in pairwise(part)]+[text(cx, 304, ', '.join(map(str, part)), 19, c, 'middle', 'font-weight="700"')]
save('5-way.svg', 720, 322, b, 'Two dials; in the first song the way 1, 2, 4, 8, 3, 6, 12, in the second song the way 12, 11, 9, 5, 10, 7, 1')

# ---- the still picture of the play
b = []
for i, (d, v) in enumerate({1: [1], 2: [10], 5: [3, 4, 5, 9], 10: [2, 6, 7, 8]}.items()):
    y = 34+i*52
    b += [f'<rect x="22" y="{y-14}" width="{70+len(v)*52}" height="24" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/><rect x="28" y="{y-11}" width="34" height="18" rx="3" fill="{PAPER}" stroke="{INK}"/>', text(45, y+4, d, 16, INK, 'middle', 'font-weight="700"')]
    b += [hook(88+j*52, y+1)+f'<circle cx="{96+j*52}" cy="{y+22}" r="13" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>'+text(96+j*52, y+27, k, 15, INK, 'middle', 'font-weight="700"') for j, k in enumerate(v)]
save('play-still.svg', 360, 232, b, 'Four rows of hooks for the dial that is counted by eleven: 1; 10; 3, 4, 5, 9; and 2, 6, 7, 8')
