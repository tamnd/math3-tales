"""The pictures of T1 2.3: the great ring of forty stones, and the two looks."""
from itertools import pairwise
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, INK, PAPER, SKIN, SOFT, WOOD, line, person, save, text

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
OLD = ('edmund', dict(coat='#8a7a55', hair='#cfcac0'))


CLOUD = '#6d7688'


def cloud(x, y, s=1.0, c=CLOUD):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 20 C-104 18 -100 -14 -72 -12 C-70 -42 -28 -46 -18 -26 C-4 -48 40 -44 42 -18 C74 -26 92 8 66 20 Z" fill="{c}"/></g>'


def kid(x, y, i, s=1.0, up=False):
    """A child on a stone; it sits, or it stands up and has both arms in the air."""
    c, h = COAT[i % 12], ['#5a4632', '#2f2320', '#a9742a', '#8a5a2b', '#c9a15a'][i*7 % 5]
    if up: body = f'<path d="M-3 -2 V-12 M3 -2 V-12" stroke="#4a4a55" stroke-width="3.4"/><path d="M-6 -24 L-13 -37 M6 -24 L13 -37" stroke="{c}" stroke-width="3.6" stroke-linecap="round"/><path d="M-7 -28 H7 L8 -10 H-8 Z" fill="{c}" stroke="{INK}" stroke-width=".8"/><circle cx="0" cy="-35" r="7" fill="{SKIN}" stroke="{INK}" stroke-width=".7"/><path d="M-7 -36 C-7 -45 7 -45 7 -36 C3 -39 -3 -39 -7 -36 Z" fill="{h}"/>'
    else: body = f'<path d="M-6 -4 L-9 3 M6 -4 L9 3" stroke="#4a4a55" stroke-width="3.6" stroke-linecap="round"/><path d="M-7 -18 H7 L9 -2 H-9 Z" fill="{c}" stroke="{INK}" stroke-width=".8"/><circle cx="0" cy="-25" r="7" fill="{SKIN}" stroke="{INK}" stroke-width=".7"/><path d="M-7 -26 C-7 -35 7 -35 7 -26 C3 -29 -3 -29 -7 -26 Z" fill="{h}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">{body}</g>'


def drum(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 -34 V-6 C-20 4 20 4 20 -6 V-34 Z" fill="#a8452f" stroke="{INK}" stroke-width="1.4"/><path d="M-20 -30 L-10 -1 L0 -27 L10 -1 L20 -30" fill="none" stroke="{GOLD}" stroke-width="2"/><ellipse cx="0" cy="-34" rx="20" ry="6.5" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/></g>'


# ---- 1: the meadow
b = ['<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8b93a3"/><stop offset=".45" stop-color="#c9d3d6"/><stop offset="1" stop-color="#e6ead9"/></linearGradient></defs><rect width="760" height="180" fill="url(#sky)"/>', cloud(96, 52, 1.15), cloud(226, 34, .8, '#838b9b'), cloud(20, 90, .8, '#5f6879')]
b += [f'<path d="M0 142 C160 100 330 128 470 118 S690 96 760 122 V200 H0 Z" fill="{HILL2}"/><path d="M0 166 C200 138 560 138 760 162 V440 H0 Z" fill="{HILL}"/>']
b += [f'<path d="M{x} {y} q7 -7 13 0 q7 -7 13 0" fill="none" stroke="{INK}" stroke-width="2.2"/>' for x, y in ((420, 78), (470, 96), (382, 104), (528, 72))]
b.append('<ellipse cx="380" cy="292" rx="340" ry="112" fill="none" stroke="#e3d6b8" stroke-width="26"/><ellipse cx="380" cy="292" rx="340" ry="112" fill="none" stroke="#c9b98f" stroke-width="1.2" stroke-dasharray="3 8"/>')
P = {i: spot(380, 292, 340, i, 40, 112) for i in range(1, 41)}
back = [i for i in P if P[i][1] < 292]
front = [i for i in P if i not in back]


def places(which, up=()):
    g = ''
    for i in sorted(which, key=lambda i: P[i][1]):
        x, y = P[i]
        k = .74+.42*(y-180)/224
        g += f'<ellipse cx="{x:.1f}" cy="{y+2:.1f}" rx="{17*k:.1f}" ry="{9*k:.1f}" fill="{STONE}" stroke="{INK}" stroke-width="1"/>'+kid(x, y, i, k, i in up)
    return g


b += [places(back, (1,)), person(OLD, 392, 292, .86, -1, 28), drum(360, 298, .95)]
b += [f'<rect x="196" y="272" width="66" height="34" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><path d="M196 272 C200 250 258 250 262 272 Z" fill="#8a5a2b" stroke="{INK}" stroke-width="1.4"/><path d="M206 274 q10 -14 22 -2 q12 -12 24 2" fill="{GOLD}" stroke="{INK}" stroke-width="1"/>', lenn(172, 312, .86, 1, 30), person('alice', 508, 314, .86, -1, 32), person('oliver', 566, 308, .86, -1, 4), places(front)]
save('1-meadow.svg', 760, 440, b, 'A wide meadow with a ring of forty stones; on each stone sits a child; in the middle a man with a drum, Mistress Lennadom beside a chest, Alice and Oliver; dark clouds come from the left and the swallows fly low')

# ---- 2 and 5: the ways of the 2 and of the 6


def big(a, c, r=196):
    w = way(a, 41)
    return [heads(c), ring(220, 222, r, 40, w, 13.5, 13.5)]+[go(220, 222, r, 41-1, p, q, c, 13.5, 1.7) for p, q in pairwise(w)]


save('2-half.svg', 440, 444, big(2, BLUE), 'A dial with forty stones; the way of the 2 is 1, 2, 4, 8, 16, 32, 23, 5, 10, 20, 40, 39, 37, 33, 25, 9, 18, 36, 31, 21 and 1; twenty stones stay white, among them 3, 6 and 7')

# ---- 3: the divisors of 40
Q = {40: (330, 40), 20: (210, 120), 8: (450, 120), 10: (90, 200), 4: (330, 200), 5: (90, 280), 2: (330, 280), 1: (210, 350)}
E = [(40, 20), (40, 8), (20, 10), (20, 4), (8, 4), (10, 5), (10, 2), (4, 2), (5, 1), (2, 1)]
b = [line(*Q[p], *Q[q], SOFT, 3) for p, q in E]
for k, (x, y) in Q.items():
    fill = GOLD if k in (8, 20) else '#fff' if k < 40 else '#ead7b6'
    b.append(f'<circle cx="{x}" cy="{y}" r="{26 if k in (8, 20, 40) else 21}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'+text(x, y+8, k, 23, INK, 'middle', 'font-weight="700"'))
b += [text(262, 72, ': 2', 19, BLUE, 'end', 'font-weight="700"'), text(400, 72, ': 5', 19, BLUE, 'start', 'font-weight="700"')]
# the apple in two halves, the apple in five slices
b += [f'<g transform="translate(570 {y})"><ellipse cx="60" cy="22" rx="78" ry="13" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>' + ''.join(f'<path d="M{60+(i-(n-1)/2)*d-w} 14 A{w} {w} 0 0 1 {60+(i-(n-1)/2)*d+w} 14 Z" fill="#f7f0d8" stroke="#b9402c" stroke-width="3.4"/>' for i in range(n))+'</g>' for y, n, d, w in ((104, 2, 56, 22), (204, 5, 27, 11))]
save('3-divisors.svg', 720, 384, b, 'The divisors of 40 in a net: 40 at the top, under it 20 and 8 in gold, then 10, 4, 5, 2 and 1; every number under 40 hangs under 20 or under 8; beside it a board with an apple in two halves and a board with an apple in five slices')

# ---- 4: five rows of forty beats
b = []
for t in (8, 20):
    x = 66+t*16
    b.append(f'<rect x="{x-8}" y="40" width="16" height="262" fill="#f3e7c8"/><path d="M{x} 300 V14 L{x+26} 22 L{x} 31" fill="#c2410c" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round" fill-opacity=".9"/>'+text(x, 322, t, 19, INK, 'middle', 'font-weight="700"'))
b.append(text(66+40*16, 322, 40, 19, '#8c8779', 'middle', 'font-weight="700"'))
for r, a in enumerate((2, 3, 4, 5, 6)):
    y, o = 66+r*52, len(way(a, 41))-1
    b += [dancer(34, y+22, a, .62), line(76, y, 712, y, SOFT, 1.4)]
    b += [f'<circle cx="{66+t*16}" cy="{y}" r="{8.5 if t % o == 0 else 3.6}" fill="{GOLD if t % o == 0 else "#b9b2a2"}" stroke="{INK if t % o == 0 else "none"}" stroke-width="1.4"/>' for t in range(1, 41)]
save('4-flags.svg', 730, 336, b, 'Five rows for the dancers 2, 3, 4, 5 and 6 with forty beats; the 2 is home at 20 and 40, the 3 at each eighth beat, the 4 at each tenth, the 5 at 20 and 40, the 6 only at 40; flags stand at beat 8 and at beat 20')

# ---- 5: the star of the 6 in the rain
b = ['<rect width="440" height="444" fill="#e6ebee"/>']+[f'<path d="M{(i*83) % 452} {(i*137) % 440} l-5 15" stroke="#a9bccb" stroke-width="1.8" stroke-linecap="round"/>' for i in range(90)]
save('5-star.svg', 440, 444, b+big(6, '#c2410c'), 'A dial with forty stones in the rain; the way of the 6 is a star that touches every stone once and ends at 1')

# ---- the still picture of the play
w = way(2, 17)
b = [heads(BLUE), ring(180, 150, 124, 16, w, 15, 15)]+[go(180, 150, 124, 16, p, q, BLUE, 15, 2.2) for p, q in pairwise(w)]+[dancer(180, 178, 2, .9)]
save('play-still.svg', 360, 300, b, 'A dial with sixteen stones, counted by seventeen; the way of the 2 is 1, 2, 4, 8, 16, 15, 13, 9 and 1, and it is home after eight beats')
