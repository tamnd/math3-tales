"""The pictures of A1 13.4: gate eighty-eight, the mistakes of all spokes, the beam, the way through the hall, and the keeper before the gate."""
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


WILLIAM = ('bernard', dict(coat='#b07a3c', hair='#6b4a2e'))
RIVER, BANK = '#a9cfdd', '#e6d9b8'
LEGS = [(900, 14), (-820, 10), (860, 12), (-900, 13), (840, 9), (-860, 12), (880, 14), (-900, 11), (850, 12), (-830, 13), (860, 9), (-860, 11), (-20, 0)]


def sitting(x, y, s=1.0):
    """The keeper on the floor, with the lantern beside them."""
    g = f'<g transform="translate({x} {y}) scale({s})"><circle cx="58" cy="-20" r="62" fill="#ffe9a8" opacity=".35"/>'
    g += f'<path d="M-13 -66 C-26 -44 -34 -16 -40 0 H46 C40 -22 26 -46 13 -66 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/><path d="M0 -62 C4 -40 6 -20 6 0" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".5"/>'
    g += f'<circle cx="1" cy="-83" r="15.5" fill="{SKIN}"/><path d="M-9 -88 C-9 -74 -6 -64 0 -62 C6 -64 10 -74 10 -88 Z" fill="{SKIN}"/>'
    g += f'<path d="M0 -106 C-22 -106 -25 -82 -16 -62 C-14 -66 -13 -74 -12 -84 C-11 -92 -6 -96 1 -96 C8 -96 12 -92 13 -84 C14 -74 15 -66 17 -62 C26 -82 23 -106 0 -106 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/>'
    g += f'<circle cx="-5" cy="-83" r="1.7" fill="{INK}"/><circle cx="6" cy="-83" r="1.7" fill="{INK}"/><path d="M-4 -73 h9" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return g+lantern(58, -28)+'</g>'


if __name__ == '__main__':
    # ---- 1: gate eighty-eight
    W, H = 760, 350
    k = 96
    b = [rect(0, 0, W, H, PAPER), field(14, 60, 262, 250, 48, 260, k)]
    b += [arrow(48, 260, 48+2*k, 260, BLUE, 6, 16), arrow(48, 260, 48+k, 260-k, RED, 4, 15), nail(48, 260)]
    b += [line(48+2*k-6, 260-10, 48+k+8, 260-k+6, INK, 1.6, 'stroke-dasharray="4 5"')]
    b += [f'<path d="M306 310 V120 A46 46 0 0 1 398 120 V310" fill="#cdbb8f" stroke="{BRASS}" stroke-width="11"/>', rect(316, 196, 72, 40, '#e3c877', EDGE), text(352, 225, '88', 27, INK)]
    b += [f'<path d="M292 262 Q352 292 412 262" fill="none" stroke="{WOOD}" stroke-width="4"/><path d="M345 277 l14 0 l3 26 l-10 -7 l-9 7 Z" fill="{RED}" {EDGE}/>']
    x, y = 456, 284
    b += [field(428, 44, 318, 266, x, y, k), arrow(x, y, x+2*k, y-2*k, BLUE, 7, 18), arrow(x, y, x+2*k, y-2.01*k, RED, 2.6, 13), nail(x, y)]
    b += [f'<circle cx="{x+2*k}" cy="{y-2*k}" r="30" fill="none" stroke="{INK}" stroke-width="5"/>', line(x+2*k+22, y-2*k+21, x+2*k+58, y-2*k+58, WOOD, 11)]
    save('1-eighty-eight.svg', W, H, b, 'On the left two rods, a blue one and a red one, whose tips are far apart. In the middle a gate with the number 88 and a rope. On the right both rods lie on top of each other under a magnifying glass')

    # ---- 2: the mistakes of all the spokes
    W, H, k = 760, 400, 21
    b = [rect(0, 0, W, H, PAPER)]
    for x, m, c in ((190, ((6, 0), (0, 6)), BLUE), (570, ((4, 4), (4, 4)), RED)):
        y = 200
        b += [field(x-180, 14, 360, 372, x, y, k), f'<circle cx="{x}" cy="{y}" r="{7*k}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="8 7"/>']
        for i in range(0, 360, 15):
            p = go((cos(radians(i)), sin(radians(i))), m)
            b += [line(x, y, x+k*p[0], y-k*p[1], c, 1.6, 'opacity=".55"'), f'<circle cx="{x+k*p[0]:.1f}" cy="{y-k*p[1]:.1f}" r="4" fill="{c}"/>']
        b += [nail(x, y)]
    b += [f'<circle cx="190" cy="200" r="{6*k}" fill="none" stroke="{BLUE}" stroke-width="4"/>', line(570-8*k/sqrt(2), 200+8*k/sqrt(2), 570+8*k/sqrt(2), 200-8*k/sqrt(2), RED, 6)]
    b += [f'<circle cx="190" cy="{200-4.3*k:.1f}" r="15" fill="{STONE}"/>', text(190, 200-4.3*k+8, '6', 23, BLUE), text(190+7*k*.72+14, 200-7*k*.72-4, '7', 22, INK), text(570-7*k*.72-14, 200-7*k*.72-4, '7', 22, INK), text(570+8*k*.707+17, 200-8*k*.707+4, '8', 24, RED)]
    save('2-mistakes.svg', W, H, b, 'Two dashed circles of the size 7. In the left one lies a blue circle of the size 6. In the right one lies a red stick on the rising line, and both its ends stand out over the dashed circle as far as 8')

    # ---- 3: the door of the workshop
    W, H = 760, 400
    b = [rect(0, 0, W, H, '#e8dcc4'), rect(0, 344, W, 56, STONE), line(0, 344, W, 344, SOFT, 1.6)]
    b += [line(0, v, W, v, '#d3c4a4', 1.4) for v in range(38, 340, 38)]+[line(u+(38 if r % 2 else 0), 38*r, u+(38 if r % 2 else 0), 38*r+38, '#d3c4a4', 1.4) for r in range(9) for u in range(0, W+1, 76)]
    top = ((210, 60), (430, 84), (520, 196), (560, 202))
    b += [f'<path d="M210 344 L{" L".join(f"{u} {v}" for u, v in top)} L560 344 Z" fill="#4b443a" {EDGE}/>', f'<path d="M196 48 L436 72 L528 186 L576 192 L576 212 L516 208 L424 96 L196 72 Z" fill="{WOOD}" {EDGE}/>']
    area = sum((q[0]-p[0])*(344-(p[1]+q[1])/2) for p, q in zip(top, top[1:], strict=False))
    mean = 344-area/350
    b += [line(210, mean, 560, mean, '#ffd95e', 3, 'stroke-dasharray="10 8"')]
    b += [person('oliver', 536, 382, 1.5, -1, -20), person(WILLIAM, 274, 376, 1.4, 1, 10), person('alice', 666, 384, 1.42, -1, 24), cat(388, 380, 1.1, INK, 1)]
    b += [f'<path d="M{536+30*cos(radians(a)):.1f} {206-26*sin(radians(a)):.1f} L{536+46*cos(radians(a)):.1f} {206-42*sin(radians(a)):.1f}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>' for a in (-10, 25, 155, 190)]
    print('average height', mean, 'top of Oliver', 382-118*1.5)
    save('3-beam.svg', W, H, b, 'A door that is high on the left, with a beam that comes down on the right. William stands at the high side. Oliver stands at the low side with his head against the beam, and the dashed line of the average is far above him')

    # ---- 4: the way through the hall
    W, H, k = 760, 310, .74
    x, y = 40, 222
    b = [rect(0, 0, W, H, RIVER), rect(0, 198, W, 112, BANK), rect(0, 0, W, 68, '#c9d8b0'), rect(0, 68, W, 22, '#a7a399', EDGE), line(0, 198, W, 198, WOOD, 5)]
    b += [f'<path d="M{u} {v} q9 -7 18 0 t18 0" fill="none" stroke="#fff" stroke-width="2.4"/>' for u, v in ((130, 108), (300, 104), (470, 110), (640, 106))]
    b += [rect(16, 236, 48, 44, '#f4e8d0', EDGE), f'<path d="M8 236 L40 208 L72 236 Z" fill="{RED}" {EDGE}/>', rect(33, 256, 13, 24, INK)]
    p = (x, y)
    for d in LEGS:
        q = (p[0]+k*d[0], p[1]-k*d[1])
        b += [arrow(*p, *q, INK, 2, 9)]
        p = q
    b += [arrow(x, y, *p, RED, 6, 18), f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="26" fill="none" stroke="{RED}" stroke-width="2.6" stroke-dasharray="6 6"/>']
    save('4-ribbon.svg', W, H, b, 'A map with the quay below, the river in the middle and a wall above. From the shop a way goes to and fro in twelve long arrows. A short red arrow goes straight from its start to its end, near the wall in the river')

    # ---- 5: nobody pushes
    W, H = 760, 430
    b = hall(W, H, 338)+[lastgate(380, 338, .97)]
    b += [sitting(380, 356, 1.2)]
    b += [person('oliver', 236, 398, 1.4, 1, 6), person('alice', 160, 404, 1.36, 1, -30), person('abel', 74, 398, 1.3, 1, -50), person(WILLIAM, 578, 396, 1.42, -1, 60), cat(478, 398, 1.15, INK, -1)]
    b += [f'<path d="M{u} {v} c-7 11 -8 17 0 19 c8 -2 7 -8 0 -19 Z" fill="{BLUE}" stroke="{INK}" stroke-width="1"/>' for u, v in ((306, 168), (668, 96), (60, 60))]
    save('5-nobody-pushes.svg', W, H, b, 'The keeper sits on the floor before the last gate with the lantern. Oliver holds out a hand, and Alice, the professor, William and the cat stand round. Three drops fall')

    # ---- the play
    b = [rect(0, 0, 460, 270, PAPER), field(10, 10, 210, 210, 115, 115, 21), field(240, 10, 210, 210, 345, 115, 11)]
    a = radians(28)
    q = go((cos(a), sin(a)), ((3, 1), (6, 3)))
    b += [f'<circle cx="345" cy="115" r="77" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 6"/>', arrow(115, 115, 115+84*cos(a), 115-84*sin(a), BLUE, 5, 14), arrow(345, 115, 345+11*q[0], 115-11*q[1], RED, 5, 13), nail(115, 115), nail(345, 115)]
    b += [line(120, 246, 340, 246, SOFT, 5), f'<circle cx="170" cy="246" r="10" fill="{BRASS}" stroke="{INK}" stroke-width="1.4"/>']
    save('play-still.svg', 460, 270, b, 'On the left a blue spoke. On the right its mistake as a red arrow, whose tip has just passed a dashed circle. Below is one slider')
