"""The pictures of A1 13.3: the funnel, the swallowed rod, the missing pieces, the two sticks that make an egg, and the way to the stairs."""
from math import cos, pi, radians, sin, sqrt

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

STONE, JOINT, WALL, BRASS, CLOAK, CLAY = '#f4f0e4', '#d9d2bf', '#e3dcc9', '#b98d3c', '#8d8c88', '#e9d3b4'
GATE = ((3, 4), (0, 5))


def go(p, m=GATE):
    return tuple(a*p[0]+b*p[1] for a, b in m)


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def nail(x, y, r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>'


def lantern(x, y):
    return f'<path d="M{x-7} {y+6} q7 -12 14 0" fill="none" stroke="{INK}" stroke-width="2"/><rect x="{x-9}" y="{y+6}" width="18" height="22" rx="3" fill="#ffd95e" stroke="{INK}" stroke-width="2"/><path d="M{x-11} {y+6} h22 M{x-11} {y+28} h22" stroke="{INK}" stroke-width="3"/>'


def keeper(x, y, s=1.0, look=1, glow=0):
    """The keeper of the hall: a grey cloak with a hood, and the lantern in one hand."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    g += f'<circle cx="46" cy="-74" r="{glow}" fill="#ffe9a8" opacity=".35"/><circle cx="46" cy="-74" r="{glow*.55:.0f}" fill="#ffe9a8" opacity=".45"/>' if glow else ''
    g += '<path d="M-7 -8 V-2 h7 M8 -8 V-2 h7" fill="none" stroke="#4a4a55" stroke-width="7" stroke-linecap="round"/>'
    g += f'<path d="M-13 -100 C-22 -70 -26 -30 -27 -9 H25 C24 -36 20 -72 13 -100 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/><path d="M3 -98 C5 -64 6 -34 6 -9" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".5"/>'
    g += f'<circle cx="1" cy="-118" r="15.5" fill="{SKIN}"/><path d="M9 -130 C2 -124 -4 -112 -8 -104 C-14 -108 -14 -128 -4 -133 Z" fill="#f2efe6"/>'
    g += f'<path d="M13 -132 C2 -146 -24 -140 -23 -112 C-22 -100 -18 -96 -14 -92 L12 -96 C4 -99 -8 -102 -9 -114 C-9 -126 2 -132 13 -132 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/>'
    g += f'<circle cx="6" cy="-119" r="1.7" fill="{INK}"/><circle cx="12.5" cy="-119" r="1.7" fill="{INK}"/><path d="M5 -110 h7" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    g += f'<path d="M8 -90 L40 -92" stroke="{INK}" stroke-width="11.5" stroke-linecap="round"/><path d="M8 -90 L40 -92" stroke="{CLOAK}" stroke-width="9" stroke-linecap="round"/><circle cx="45" cy="-92" r="4.6" fill="{SKIN}"/>'
    return g+lantern(46, -90)+'</g>'


def lastgate(x, y, s=1.0):
    """The last gate, 330 high at s = 1, with two lines that meet at a square corner, a gap under the door, writing and a black number."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-128 0 V-210 A128 128 0 0 1 128 -210 V0 H104 V-210 A104 104 0 0 0 -104 -210 V0 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>'
    g += f'<path d="M-104 -10 V-210 A104 104 0 0 1 104 -210 V-10 Z" fill="#cdbb8f" stroke="{INK}" stroke-width="1.6"/><rect x="-104" y="-10" width="208" height="10" fill="{INK}"/>'
    g += line(-104, -56, 94, -254, INK, 2.2)+line(104, -56, -94, -254, INK, 2.2)
    g += ''.join(f'<path d="M{116*cos(radians(a)):.1f} {-210-116*sin(radians(a)):.1f} l{7*sin(radians(a)):.1f} {7*cos(radians(a)):.1f}" stroke="{INK}" stroke-width="2.4"/>' for a in range(8, 176, 7))
    return g+'</g>'


CAT = ('<circle cx="0" cy="-.28" r=".3" fill="#6f7d8c"/><path d="M-.29 -.36 L-.27 -.76 L-.05 -.54 Z M.05 -.54 L.27 -.76 L.29 -.36 Z" fill="#6f7d8c"/><path d="M-.36 .62 C-.44 .16 -.2 -.02 0 -.02 C.2 -.02 .44 .16 .36 .62 Z" fill="#6f7d8c"/>'
       '<circle cx="-.11" cy="-.32" r=".05" fill="#fff"/><circle cx=".11" cy="-.32" r=".05" fill="#fff"/><path d="M-.12 -.17 q.06 .08 .12 0 q.06 .08 .12 0" fill="none" stroke="#fff" stroke-width=".04" stroke-linecap="round"/>')


def plate(x, y, k, m=((1, 0), (0, 1)), flat=1.0):
    """The round plate with the painted cat after the gate m; a hand is k wide. flat squeezes the picture for a floor that is seen from the side."""
    (a, b), (c, d) = m
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k} {k*flat:.2f}) matrix({a} {-c} {-b} {d} 0 0)">'
    return g+f'<circle r="1" fill="{CLAY}"/><circle r=".86" fill="none" stroke="#fff" stroke-width=".05"/>{CAT}<circle r="1" fill="none" stroke="{INK}" stroke-width="1.8" vector-effect="non-scaling-stroke"/></g>'


def field(x, y, w, h, cx, cy, k):
    """A piece of the floor with squares of chalk and the nail at (cx, cy)."""
    g = rect(x, y, w, h, STONE, f'rx="6" stroke="{SOFT}" stroke-width="1.4"')
    n = int(max(w, h)/k)+2
    for i in range(-n, n+1):
        if x < cx+k*i < x+w: g += line(cx+k*i, y, cx+k*i, y+h, '#b9b19c' if i == 0 else JOINT, 1.1)
        if y < cy-k*i < y+h: g += line(x, cy-k*i, x+w, cy-k*i, '#b9b19c' if i == 0 else JOINT, 1.1)
    return g


def turn(f):
    c, s = cos(radians(f)), sin(radians(f))
    return ((c, -s), (s, c))


def mul(m, n):
    return tuple(tuple(sum(m[i][k]*n[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def wheel(x, y, r, at=0.0, teeth=16, gone=()):
    """A brass wheel with teeth, spokes and a red mark on the rim; at is the angle of the mark, gone are the teeth that are missing."""
    g = ''.join(f'<rect x="{-r*.09:.1f}" y="{-r*1.16:.1f}" width="{r*.18:.1f}" height="{r*.24:.1f}" fill="{BRASS}" stroke="{INK}" stroke-width="1.2" transform="rotate({360/teeth*i:.1f})"/>' for i in range(teeth) if i not in gone)
    g += f'<circle r="{r}" fill="#e3c877" stroke="{INK}" stroke-width="1.8"/><circle r="{r*.72:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>'
    g += ''.join(f'<path d="M0 0 L{r*.72*cos(radians(a)):.1f} {-r*.72*sin(radians(a)):.1f}" stroke="{BRASS}" stroke-width="{r*.11:.1f}"/>' for a in range(30, 390, 60))
    g += f'<circle r="{r*.17:.1f}" fill="{BRASS}" stroke="{INK}" stroke-width="1.2"/><circle cx="{r*.86*cos(radians(at)):.1f}" cy="{-r*.86*sin(radians(at)):.1f}" r="{r*.1:.1f}" fill="{RED}" stroke="{INK}" stroke-width="1"/>'
    return f'<g transform="translate({x:.1f} {y:.1f})">{g}</g>'


def rack(x, y, s=1.0, wheels=1, at=(60, 30), gone=(), castors=True):
    """One of the three clothes horses, 180 high at s = 1: a frame of brass that one can walk through, with one wheel or with two."""
    g = f'<path d="M-62 0 V-172 H62 V0" fill="none" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/><path d="M-62 0 V-172 H62 V0" fill="none" stroke="{BRASS}" stroke-width="9.5" stroke-linejoin="round"/>'
    if castors: g += ''.join(f'<path d="M{u-20} -6 H{u+20}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><circle cx="{u-16}" cy="1" r="6" fill="{INK}"/><circle cx="{u+16}" cy="1" r="6" fill="{INK}"/>' for u in (-62, 62))
    g += wheel(62, -92, 27, at[0], gone=gone)+(wheel(0, -172, 27, at[1]) if wheels == 2 else '')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def cloth(x, y, w, h, c, rot=0):
    """A cloth that hangs, with two stripes and two pegs."""
    g = f'<path d="M0 0 H{w} V{h} q{-w/8:.1f} -5 {-w/4:.1f} 0 t{-w/4:.1f} 0 t{-w/4:.1f} 0 t{-w/4:.1f} 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
    g += f'<path d="M0 {h*.72:.1f} H{w} M0 {h*.82:.1f} H{w}" stroke="{BLUE}" stroke-width="{max(1.4, h*.03):.1f}" opacity=".6"/>'+''.join(rect(u-2.5, -7, 5, 14, WOOD, f'stroke="{INK}" stroke-width="1"') for u in (w*.15, w*.85))
    return f'<g transform="translate({x} {y}) rotate({rot})">{g}</g>'


EDGE = f'stroke="{INK}" stroke-width="1.6"'
SPOKES = ((1/sqrt(10), 3/sqrt(10)), (-3/sqrt(10), 1/sqrt(10)))


def cross(x, y, k, m, scale=1.0):
    """The two square spokes after the machine m; one hand is k wide."""
    g = ''
    for p, c, w in ((SPOKES[0], BLUE, 5), (SPOKES[1], RED, 3)):
        q = go(p, m)
        g += line(x, y, x-k*q[0], y+k*q[1], c, w*.5, 'opacity=".45"')+arrow(x, y, x+k*q[0]*scale, y-k*q[1]*scale, c, w, 12)
    return g+nail(x, y, 4)


STRONG, WEAK = ((1.5, 4.5), (1.5, 4.5)), ((1.5, -.5), (-1.5, .5))


def hall(W, H, y):
    """The wall of the hall and its floor from y down."""
    b = [rect(0, 0, W, H, WALL), rect(0, y, W, H-y, STONE), line(0, y, W, y, SOFT, 1.6)]
    return b+[line(x, y, W/2+(x-W/2)*1.5, H, JOINT, 1.2) for x in range(-60, W+61, 80)]+[line(0, y+36, W, y+36, JOINT, 1.2)]


def stick(x, y, k, m, w=17):
    """What a flat gate makes of a round plate: the shadow of a cat on one line."""
    pts = [go((cos(t*pi/90), sin(t*pi/90)), m) for t in range(180)]
    p, q = max(pts, key=lambda v: v[1])
    g = line(x-k*p, y+k*q, x+k*p, y-k*q, INK, w+3.4)+line(x-k*p, y+k*q, x+k*p, y-k*q, CLAY, w)
    return g+line(x-k*p*.6, y+k*q*.6, x+k*p*.7, y-k*q*.7, '#6f7d8c', w*.45)


if __name__ == '__main__':
    # ---- 1: the funnel
    W, H = 760, 420
    b = hall(W, H, 330)+[lastgate(664, 330, .72)]
    s = 1.62
    b += [rack(400, 372, s, 2, at=(90, 200), gone=(4,), castors=False)]
    b += [person('oliver', 206, 392, 1.62, 1, 38)]
    b += [f'<g transform="translate(233 228) rotate(-4)"><path d="M0 -4 H34 L62 -24 V24 L34 4 H0 Z" fill="#c9d2d6" {EDGE}/></g>']
    b += [person('alice', 92, 398, 1.36, 1, 20), cat(520, 402, 1.25, INK, -1), keeper(716, 398, 1.18, -1, 46)]
    b += [text(400+62*s+52, 372-92*s-40, '0', 24, RED)]
    b += [f'<g transform="translate(160 408)">{line(0, 0, 60, -6, BLUE, 6)}{line(6, 8, 62, 6, RED, 4)}</g>']
    save('1-funnel.svg', W, H, b, 'Oliver holds a funnel to his ear and to the large wheel of the middle rack. The wheel at the side stands at 0 and has lost a tooth. Alice, the keeper with the lantern and the cat keep still')

    # ---- 2: one rod is swallowed, three come out as one
    W, H = 760, 400
    b = [rect(0, 0, W, H, PAPER), field(10, 30, 340, 340, 150, 300, 34), field(440, 30, 310, 340, 478, 336, 17.4)]
    x, y, k = 150, 300, 34
    for p, c, w, n in (((-3, 1), RED, 4, 'd'), ((-2, 4), GOLD, 5, 'a'), ((1, 3), BLUE, 6, 'b'), ((4, 2), '#3f7d4e', 5, 'c')):
        b += [arrow(x, y, x+k*p[0], y-k*p[1], c, w, 14)]
        d = 1+.55/sqrt(p[0]**2+p[1]**2)
        b += [text(x+k*p[0]*d, y-k*p[1]*d+7, n, 21, INK)]
    b += [nail(x, y), rack(384, 230, .5, 2, castors=False), arrow(358, 300, 426, 300, INK, 4, 14)]
    x, y, k = 478, 336, 17.4
    b += [line(x-20, y+20, x+262, y-262, SOFT, 2, 'stroke-dasharray="5 7"')]
    b += [line(x+o, y+o, x+15*k-8+o, y-15*k+8+o, c, 5) for o, c in ((-5, GOLD), (5, '#3f7d4e'))]
    b += [arrow(x, y, x+15*k, y-15*k, BLUE, 5, 18), nail(x, y)]
    b += [text(664, 96, 'a b c', 21, INK), f'<circle cx="{x}" cy="{y}" r="13" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="4 4"/>', text(x+28, y+22, 'd', 21, INK)]
    save('2-swallowed.svg', W, H, b, 'On the left four rods a, b, c and d start at one nail. On the right, after the rack, the rods a, b and c lie on top of each other on one rising line. Of rod d only a small empty circle at the nail is left')

    # ---- 3: the two missing pieces
    W, H = 760, 390
    b = [rect(0, 0, W, H, PAPER)]
    for x0, x, y, k, full, half in ((12, 92, 196, 76, (3, 0), (1.5, 1.5)), (388, 462, 330, 54, (4, 5), (4.5, 4.5))):
        b += [field(x0, 14, 360, 362, x, y, k)]
        px, py, qx, qy = x+k*full[0], y-k*full[1], x+k*half[0], y-k*half[1]
        b += [arrow(x, y, px, py, INK, 4, 14), arrow(x, y, qx, qy, BLUE, 5, 15), arrow(qx, qy, px, py, RED, 5, 13)]
        mx, my = full[0]-half[0], full[1]-half[1]
        b += [line(x, y, x+k*mx, y-k*my, RED, 3, 'stroke-dasharray="7 6"')+f'<circle cx="{x+k*mx:.1f}" cy="{y-k*my:.1f}" r="5" fill="{RED}"/>', nail(x, y)]
    save('3-missing.svg', W, H, b, 'Two drawings on squares of chalk. In each a blue arrow goes up along the rising line, a red arrow goes on from its tip, and the two together arrive at the tip of the black arrow. The red pieces, drawn again as dashed lines from the nail, both lie on the falling line')

    # ---- 4: two sticks are an egg
    W, H = 760, 270
    b = [rect(0, 0, W, H, PAPER)]
    k = 17
    for x, w in ((124, 224), (356, 140), (616, 264)):
        b += [field(x-w/2, 14, w, 242, x, 135, k)]
    b += [stick(124, 135, k, STRONG), stick(356, 135, k, WEAK), plate(616, 135, k, GATE)]
    b += [line(616-4.74*k, 135+4.74*k, 616+4.74*k, 135-4.74*k, BLUE, 2.4, 'stroke-dasharray="6 6"'), line(616-1.58*k, 135-1.58*k, 616+1.58*k, 135+1.58*k, RED, 2.4, 'stroke-dasharray="6 6"')]
    b += [text(261, 147, '+', 36, INK), text(455, 147, '=', 36, INK)]+[nail(x, 135, 4) for x in (124, 356, 616)]
    save('4-sum.svg', W, H, b, 'A long stick that lies on the rising line, plus a short stick that lies on the falling line, is the egg of the last gate with the long thin cat')

    # ---- 5: the way to the stairs
    W, H = 760, 380
    b = hall(W, H, 296)
    for x in (70, 250, 430, 610):
        b += [f'<path d="M{x-46} 296 V150 A46 46 0 0 1 {x+46} 150 V296 Z" fill="#cdbb8f" stroke="{BRASS}" stroke-width="9"/><path d="M{x-46} 296 V150 A46 46 0 0 1 {x+46} 150 V296" fill="none" stroke="{INK}" stroke-width="1.4"/>', line(x-26, 214, x+26, 214, INK, 5)]
    b += [f'<g transform="rotate(-4 330 352)">{rack(330, 346, 1.2, 2, at=(90, 200), gone=(4,))}{rect(262, 334, 136, 9, WOOD, EDGE)}</g>', cat(324, 339, 1.1, INK, 1)]
    b += [person('oliver', 196, 362, 1.42, 1, 8), person('alice', 126, 366, 1.36, 1, 20), keeper(560, 364, 1.22, 1, 60)]
    b += [f'<path d="M{u} {v} q7 -7 0 -14 M{u-9} {v+3} q11 -11 0 -21" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>' for u, v in ((250, 372),)]
    save('5-rolling.svg', W, H, b, 'Oliver pushes the middle rack along a row of flat gates, and Alice walks behind him. The cat sits in the frame. The keeper goes before them with the lantern')

    # ---- the play
    b = [rect(0, 0, 460, 270, PAPER), field(10, 10, 210, 210, 115, 115, 26), field(240, 10, 210, 210, 345, 115, 12)]
    a = radians(152)
    p = (3.1*cos(a), 3.1*sin(a))
    q = go(p, STRONG)
    b += [line(345-100, 115+100, 345+100, 115-100, SOFT, 2, 'stroke-dasharray="5 6"'), arrow(115, 115, 115+26*p[0], 115-26*p[1], BLUE, 5, 14), arrow(345, 115, 345+12*q[0], 115-12*q[1], BLUE, 5, 12), nail(115, 115), nail(345, 115)]
    b += [line(120, 246, 340, 246, SOFT, 5), f'<circle cx="306" cy="246" r="10" fill="{BRASS}" stroke="{INK}" stroke-width="1.4"/>']
    save('play-still.svg', 460, 270, b, 'On the left a blue rod on a nail. On the right only a short rod is left of it, on a dashed line that rises. Below is one slider')
