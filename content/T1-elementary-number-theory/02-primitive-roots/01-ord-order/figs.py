"""The pictures of T1 2.1. The ways of the dancers are computed as in sums.py."""
from itertools import pairwise
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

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


def floor(cx, cy, r, ry, n=12, rs=17, size=17):
    """The dial in the yard, seen from the side: stones 1 to n in an ellipse; n stands at the top."""
    g = f'<ellipse cx="{cx}" cy="{cy}" rx="{r+rs*1.9:.1f}" ry="{ry+rs*1.25:.1f}" fill="#e3d6b8" stroke="{INK}" stroke-width="1.4"/><ellipse cx="{cx}" cy="{cy}" rx="{r-rs*1.8:.1f}" ry="{ry-rs*1.1:.1f}" fill="none" stroke="#c9b98f" stroke-width="1.2"/>'
    for i in range(1, n+1):
        x, y = spot(cx, cy, r, i, n, ry)
        g += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rs*1.25:.1f}" ry="{rs*.72:.1f}" fill="{STONE}" stroke="{INK}" stroke-width="1.3"/>'+text(x, y+size*.33, i, size, INK, 'middle', 'font-weight="700"')
    return g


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
# ---- 1: the yard of the dance school
b = ['<rect width="760" height="430" fill="#dbe7ea"/><path d="M0 150 C120 70 250 70 380 130 S640 70 760 140 V430 H0 Z" fill="#8fa888"/>', '<rect y="172" width="760" height="258" fill="#cdbf9c"/>']
b += [f'<rect y="118" width="760" height="62" fill="{WALL}" stroke="{INK}" stroke-width="1.4"/>'] + [line(x, 119+(r*20), x, 139+r*20, '#cbbd9f', 1.2) for r in range(3) for x in range(20+(r % 2)*30, 760, 60)] + [line(0, y, 760, y, '#cbbd9f', 1.2) for y in (139, 159)]
b += [organ(96, 258, 1.05), person(OLD, 172, 262, .82, -1, 6), floor(400, 290, 218, 82, rs=19)]
on = {1: (1, 0), 5: (5, 1), 9: (9, 0), 3: (3, 0), 7: (6, 0), 8: (8, 1), 11: (11, 0)}
for st, (k, up) in sorted(on.items(), key=lambda t: spot(400, 290, 218, t[0], 12, 82)[1]):
    x, y = spot(400, 290, 218, st, 12, 82)
    b.append(dancer(x, y+1, k, .92, up))
b += [lenn(404, 318, 1.0, 1, 62), person('oliver', 648, 122, .72, -1, -30), person('alice', 700, 122, .76, -1, 20), cat(596, 120, .62, look=-1), person('abel', 712, 404, .92, -1, -20)]
b += [f'<path d="M652 392 q-6 -40 0 -62 h34 q6 22 0 62 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/><ellipse cx="669" cy="331" rx="18" ry="5" fill="#7fb0c4" stroke="{INK}"/>', line(650, 350, 688, 350, INK, 2.5), line(650, 376, 688, 376, INK, 2.5)]
save('1-yard.svg', 760, 430, b, 'A yard on a hill with a dial of twelve numbered stones; dancers with numbers on their backs stand on some stones; Mistress Lennadom stands in the middle on tiptoe; a man at a barrel organ; Oliver, Alice and the cat on the wall; the professor next to a rain barrel')

# ---- 2: three ways home
b = [heads(BLUE, GREEN, RED)]
for i, (a, c) in enumerate(((5, BLUE), (3, GREEN), (12, RED))):
    cx, cy, r, w = 130+i*250, 142, 96, way(a, 13)
    b.append(ring(cx, cy, r, 12, w))
    if a == 12:
        (x1, y1), (x2, y2) = spot(cx, cy, r, 1), spot(cx, cy, r, 12)
        b += [f'<path d="M{x1-12:.1f} {y1-10:.1f} Q{(x1+x2)/2+8:.1f} {y1-42:.1f} {x2+8:.1f} {y2-15:.1f}" fill="none" stroke="{c}" stroke-width="2.6" marker-end="url(#h{c[1:]})"/>', f'<path d="M{x2+5:.1f} {y2+15:.1f} Q{(x1+x2)/2-4:.1f} {y1+30:.1f} {x1-10:.1f} {y1+13:.1f}" fill="none" stroke="{c}" stroke-width="2.6" marker-end="url(#h{c[1:]})"/>']
    else: b += [go(cx, cy, r, 12, p, q, c) for p, q in pairwise(w)]
    b += [text(cx, 188 if a == 3 else 148, f'× {a}', 24, c, 'middle', 'font-weight="700"'), text(cx, 284, ', '.join(map(str, w)), 18, INK)]
save('2-ways.svg', 760, 300, b, 'Three dials with the stones 1 to 12; the ways 1, 5, 12, 8, 1 and 1, 3, 9, 1 and 1, 12, 1')

# ---- 3: the tadpole and its neck
b = [heads(INK, RED, BLUE)]
P = [(50, 190), (130, 150), (212, 172)]+[(300+0, 150), (372, 88), (462, 96), (500, 164), (454, 226), (362, 218)]
name = ['1']+['']*8
seq = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 3)]
for i, j in seq:
    (x1, y1), (x2, y2) = P[i], P[j]
    d = ((x2-x1)**2+(y2-y1)**2)**.5
    ux, uy, c = (x2-x1)/d, (y2-y1)/d, RED if (i, j) == (2, 3) else BLUE if (i, j) == (8, 3) else INK
    b.append(f'<path d="M{x1+ux*17:.1f} {y1+uy*17:.1f} L{x2-ux*20:.1f} {y2-uy*20:.1f}" stroke="{c}" stroke-width="3" marker-end="url(#h{c[1:]})"/>')
b += [f'<circle cx="{x}" cy="{y}" r="16" fill="{GOLD if i == 0 else "#ead7b6" if i == 3 else "#fff"}" stroke="{INK}" stroke-width="1.8"/>'+text(x, y+6, name[i], 17, INK, 'middle', 'font-weight="700"') for i, (x, y) in enumerate(P)]
b += [f'<circle cx="300" cy="150" r="27" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="6 5"/>', person('alice', 590, 262, 1.02, -1, 34), line(20, 282, 680, 282, SOFT, 1.5)]
# from near
b += [f'<circle cx="350" cy="372" r="30" fill="#ead7b6" stroke="{INK}" stroke-width="2"/>', text(350, 380, '?', 26, RED, 'middle', 'font-weight="700"')]
for x, y, c in ((180, 330, RED), (180, 416, BLUE)):
    b += [f'<circle cx="{x}" cy="{y}" r="22" fill="#fff" stroke="{INK}" stroke-width="2"/>', f'<path d="M{x+26} {y+(372-y)*.12:.1f} L316 {372+(y-372)*.32:.1f}" stroke="{c}" stroke-width="3.4" marker-end="url(#h{c[1:]})"/>', text(256, y+(-6 if y < 372 else 22), '× 5', 20, c, 'middle', 'font-weight="700"')]
b += [person('oliver', 470, 432, 1.0, -1, 12)]
save('3-tadpole.svg', 700, 446, b, 'Alice shows a road that starts at 1 and runs into a ring; below, two arrows, one from the road and one from the ring, both times five, arrive at the same stone, and Oliver points at it')

# ---- 4: after six beats
b = ['<rect width="720" height="380" fill="#cdbf9c"/>', floor(330, 232, 262, 104, rs=22, size=20)]
x1, y1 = spot(330, 232, 262, 1, 12, 104)
x0, y0 = spot(330, 232, 262, 12, 12, 104)
b += [dancer(x1+4+dx, y1+dy, k, .82) for k, dx, dy in ((9, 0, -24), (3, 40, -20), (8, 80, -14), (1, -10, 4), (12, 26, 6), (5, 62, 10), (4, 98, 16), (10, 134, 22))]
b += [dancer(x0+dx, y0+dy, k, .82 if k != 2 else .62) for k, dx, dy in ((6, -66, -8), (7, -34, -2), (11, -2, 2), (2, -96, 4))]
b += [lenn(318, 306, 1.08, -1, 118), cat(560, 330, .8, look=-1)]
save('4-four.svg', 720, 380, b, 'The dial after six beats; eight dancers stand together at stone 1; next to them, on stone 12, stand the dancers 2, 6, 7 and 11; Mistress Lennadom raises her arm')

# ---- the still picture of the play
w = way(5, 13)
b = [heads(BLUE), ring(180, 116, 86, 12, w, 13, 14)]+[go(180, 116, 86, 12, p, q, BLUE, 13) for p, q in pairwise(w)]+[text(180, 123, '× 5', 22, BLUE, 'middle', 'font-weight="700"')]
save('play-still.svg', 360, 232, b, 'A dial with twelve stones and the way of dancer 5: 1, 5, 12, 8, 1')
