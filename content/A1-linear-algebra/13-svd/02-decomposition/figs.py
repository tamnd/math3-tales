"""The pictures of A1 13.2: the washing on the racks, two cats, the cross in three machines, the leaning gate, and the small wheel."""
from math import atan2, cos, degrees, pi, radians, sin, sqrt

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


if __name__ == '__main__':
    ONE, V = ((1, 0), (0, 1)), turn(-degrees(atan2(3, 1)))
    S, U = ((3*sqrt(5), 0), (0, sqrt(5))), turn(45)

    # ---- 1: the washing
    W, H = 760, 400
    b = [rect(0, 0, W, H, WALL), rect(0, 316, W, 84, STONE), line(0, 316, W, 316, SOFT, 1.6)]+[line(x, 316, 380+(x-380)*1.5, H, JOINT, 1.2) for x in range(-60, 821, 80)]+[line(0, 350, W, 350, JOINT, 1.2)]
    b += [f'<path d="M0 44 Q190 78 380 50 T760 46" fill="none" stroke="{INK}" stroke-width="1.6"/>', cloth(40, 57, 60, 66, '#f3ecd9', 5), cloth(640, 40, 70, 58, '#dfe7ea', 3)]
    b += [rack(170, 340, 1.12), cloth(128, 158, 84, 92, '#f6efdf', 17), rack(396, 346, 1.12, 2)]
    b += [cloth(366, 172, 40, 34, '#eddcb8')]
    b += [arrow(502, 224, 530, 224, INK, 4, 14), cloth(540, 150, 142, 186, '#eddcb8', 0)]
    b += [keeper(716, 372, 1.25, -1, 50), person('alice', 274, 378, 1.3, 1, 42), cat(56, 372, 1.2, INK, 1)]
    b += [f'<path d="M{x} {y} c-5 8 -6 11 -6 14 a6 6 0 0 0 12 0 c0 -3 -1 -6 -6 -14 Z" fill="#8fc1dc" stroke="{BLUE}" stroke-width="1.2"/>' for x, y in ((330, 92), (510, 82), (108, 150))]
    save('1-washing.svg', W, H, b, 'Two brass racks with wheels. On the first one a cloth hangs askew. On the second one, which has two wheels, hangs a small duster, and to the right of it the keeper holds up a cloth with the same stripes that is several times as large. Alice points at the racks')

    # ---- 2: two cats, the same rim
    W, H = 760, 380
    b = [rect(0, 0, W, H, PAPER)]
    for x0, m in ((12, GATE), (388, mul(U, S))):
        b += [field(x0, 14, 360, 352, x0+180, 190, 30), plate(x0+180, 190, 30, m)]
        b += [line(x0+180-6.7*30*.707, 190+6.7*30*.707, x0+180+6.7*30*.707, 190-6.7*30*.707, INK, 1.4, 'stroke-dasharray="4 7" opacity=".55"')]
    save('2-two-cats.svg', W, H, b, 'Twice the same egg on squares of chalk. On the left the cat is long and thin and leans to the right. On the right the cat is broad and low and falls over backwards to the left')

    # ---- 3: the cross in three machines
    W, H = 760, 400
    b = [rect(0, 0, W, H, PAPER)]
    k, y = 17, 262
    cells = ((72, 118, ONE), (208, 118, V), (400, 236, mul(S, V)), (636, 222, GATE))
    for x, w, m in cells:
        b += [field(x-w/2, y-118, w, 236, x, y, k), plate(x, y, k, m).replace(CAT, ''), cross(x, y, k, m, 1 if m in (S, GATE) or w > 200 else 1.55)]
    for x, n in ((140, 1), (274, 2), (522, 1)):
        b += [rack(x, 124, .56, n, castors=False), arrow(x-26, 92, x+12, 92, INK, 3.4, 12)]
    save('3-three-steps.svg', W, H, b, 'A round plate with a square cross of a blue and a red spoke. After the first machine the blue spoke points to the right. After the second machine it is nearly seven hands long and the red one more than two. After the third machine both lie on the slanting axes of the egg')

    # ---- 4: the leaning gate from three machines
    W, H = 760, 330
    g, f = (1+sqrt(5))/2, degrees(atan2((1+sqrt(5))/2, 1))
    L1, LS, L3 = turn(-f), ((g, 0), (0, g-1)), turn(90-f)
    b = [rect(0, 0, W, H, PAPER)]
    k, y = 44, 222
    for x, m in ((92, ONE), (284, L1), (476, mul(LS, L1)), (668, mul(L3, mul(LS, L1)))):
        b += [field(x-82, y-90, 164, 180, x, y, k), plate(x, y, k, m).replace(CAT, '')]
        sq = [go(p, m) for p in ((-.7, -.7), (.7, -.7), (.7, .7), (-.7, .7))]
        b += [f'<polygon points="{" ".join(f"{x+k*p:.1f},{y-k*q:.1f}" for p, q in sq)}" fill="{BLUE}" fill-opacity=".16" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round"/>']
        p, q = go((-.35, .35), m)
        b += [f'<circle cx="{x+k*p:.1f}" cy="{y-k*q:.1f}" r="6" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>', nail(x, y, 4)]
    for x, n in ((188, 1), (380, 2), (572, 1)):
        b += [rack(x, 112, .5, n, castors=False), arrow(x-24, 84, x+10, 84, INK, 3.2, 11)]
    save('4-leaning.svg', W, H, b, 'A square with a red dot goes through three small machines: it is turned, then stretched to the right and pressed from above, then turned back. At the end stands a square that is only pushed to the side')

    # ---- 5: the small wheel at nought
    W, H = 760, 420
    b = [rect(0, 0, W, H, WALL), rect(0, 330, W, 90, STONE), line(0, 330, W, 330, SOFT, 1.6)]+[line(x, 330, 380+(x-380)*1.5, H, JOINT, 1.2) for x in range(-60, 821, 80)]+[line(0, 366, W, 366, JOINT, 1.2)]
    b += [lastgate(648, 330, .78), rack(330, 366, 1.55, 2, at=(90, 200), castors=False)]
    # the dial beside the small wheel
    X, Y = 330+62*1.55, 366-92*1.55
    b += [wheel(X, Y, 66, 90, 18, (4,))]
    b += [text(X+(92)*cos(radians(a)), Y-(92)*sin(radians(a))+7, str(n), 20, RED if n == 0 else INK) for n, a in ((0, 90), (1, 55), (2, 20), (3, -15), (4, -50))]
    b += [f'<g transform="translate(512 392) rotate(24)">{rect(-8, -11, 16, 22, BRASS, EDGE)}</g>', f'<path d="M{X+58} {Y+44} Q{X+100} {Y+90} 512 372" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 7"/>']
    b += [person('oliver', 166, 394, 1.4, 1, -20), person('alice', 92, 398, 1.36, 1, -50), cat(300, 404, 1.2, INK, 1)]
    save('5-broken.svg', W, H, b, 'The middle rack with its two wheels before the last gate. The wheel at the side stands with its red mark at 0. One tooth is missing and lies on the floor. Oliver, Alice and Euclid look at it')

    # ---- the play
    b = [rect(0, 0, 460, 290, PAPER), field(100, 8, 260, 230, 230, 122, 16)]
    m = mul(U, S)
    ring = ' '.join(f'{230+16*p:.1f},{122-16*q:.1f}' for p, q in (go((cos(t*pi/36), sin(t*pi/36))) for t in range(72)))
    b += [plate(230, 122, 16, m), f'<polygon points="{ring}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 6"/>']
    b += [arrow(230, 122, 230+16*4*.95, 122-16*5*.95, BLUE, 4, 13)]
    b += [line(24+x, 266, 104+x, 266, SOFT, 5)+f'<circle cx="{24+x+80*p:.0f}" cy="266" r="9" fill="{BRASS}" stroke="{INK}" stroke-width="1.4"/>' for x, p in ((0, .08), (110, .7), (220, .3), (330, .5))]
    save('play-still.svg', 460, 290, b, 'The egg of the last gate as a dashed line with a blue arrow, and in it a plate with a cat that lies the wrong way. Below are four sliders')
