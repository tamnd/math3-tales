"""The pictures of A1 13.1: the egg under the door, the wrong rods, three crosses, the holes, and the shadow of a ring."""
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, arrow, cat, line, person, save, text

STONE, JOINT, WALL, BRASS, CLOAK, CLAY = '#f4f0e4', '#d9d2bf', '#e3dcc9', '#b98d3c', '#8d8c88', '#e9d3b4'
GATE = ((3, 0), (4, 5))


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
    c, k = (0, -160), 46
    g += g_lines(c, k)
    g += ''.join(f'<path d="M{116*cos(radians(a)):.1f} {-210-116*sin(radians(a)):.1f} l{7*sin(radians(a)):.1f} {7*cos(radians(a)):.1f}" stroke="{INK}" stroke-width="2.4"/>' for a in range(8, 176, 7))
    return g+'</g>'


def g_lines(c, k):
    """The steep line along (1, 3) and the flat line along (-3, 1), across the whole door."""
    return line(c[0]-k*1.05, c[1]+3.15*k, c[0]+k*1.05, c[1]-3.15*k, INK, 2.2)+line(c[0]+2.24*k, c[1]+2.24*k/3, c[0]-2.24*k, c[1]-2.24*k/3, INK, 2.2)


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


if __name__ == '__main__':
    # ---- 1: the gate lays an egg
    W, H = 760, 430
    b = [rect(0, 0, W, H, WALL), rect(0, 300, W, 130, STONE), line(0, 300, W, 300, SOFT, 1.6)]
    b += [line(380+(x-380)*1.0, 300, 380+(x-380)*1.9, H, JOINT, 1.2) for x in range(-40, 801, 60)]+[line(0, y, W, y, JOINT, 1.2) for y in (328, 366)]
    b += [lastgate(380, 300, .86)]
    b += [plate(312, 340, 17, flat=.5), nail(312, 340, 3.4)]
    b += [f'<path d="M300 322 q4 -8 0 -14 M313 320 q4 -8 0 -14 M326 322 q4 -8 0 -14" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>']
    b += [f'<clipPath id="under"><rect x="0" y="300" width="{W}" height="130"/></clipPath><g clip-path="url(#under)">{plate(468, 352, 17, GATE, .62)}</g>', nail(468, 352, 3.4)]
    b += [cat(250, 372, 1.25, INK, 1), f'<path d="M262 352 q18 -2 28 -8" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>']
    b += [person('alice', 178, 388, 1.3, 1, 20), person('oliver', 92, 384, 1.3, 1, 6), person('abel', 626, 384, 1.24, -1, 30), keeper(706, 378, 1.15, -1, 60)]
    save('1-egg.svg', W, H, b, 'The last gate with its two lines. Euclid has pushed a round plate with a painted cat under the left side of the door. From under the right side comes a long slanting plate with a stretched cat. Alice, Oliver, the professor and the keeper look on')

    # ---- 2: the wrong rods
    W, H = 760, 430
    b = [rect(0, 0, W, H, PAPER), field(20, 40, 300, 350, 170, 215, 22), field(400, 20, 340, 400, 590, 305, 14)]
    b += [plate(170, 215, 22, GATE).replace(CAT, ''), plate(590, 305, 14, GATE).replace(CAT, '')]
    for (x, y, k, f) in ((170, 215, 22, lambda p: p), (590, 305, 14, go)):
        for p, c, w in (((1, 3), BLUE, 6), ((-3, 1), RED, 3.6)):
            q = f(p)
            b += [arrow(x, y, x+k*q[0], y-k*q[1], c, w, 15)]
        b += [nail(x, y)]
    b += [text(262, 132, '1, 3', 21, BLUE), text(68, 184, '−3, 1', 21, RED), text(684, 50, '3, 19', 21, BLUE), text(446, 356, '−9, −7', 21, RED)]
    b += [arrow(336, 220, 384, 220, INK, 3.4, 13)]
    save('2-wrong-rods.svg', W, H, b, 'On the left the egg with two rods along its axes, 1, 3 and minus 3, 1, at a right angle. On the right the same egg and what the gate makes of the rods: 3, 19, which is far too steep, and minus 9, minus 7, which points down to the left')

    # ---- 3: three crosses
    W, H = 760, 480
    b = [rect(0, 0, W, H, PAPER)]
    for i, (f, lab) in enumerate(((0, '36.9°'), (45, '90°'), (90, '143.1°'))):
        x0 = 14+250*i
        b += [field(x0, 14, 232, 150, x0+116, 89, 40), field(x0, 212, 232, 254, x0+116, 339, 17.5)]
        b += [f'<circle cx="{x0+116}" cy="89" r="40" fill="{CLAY}" opacity=".7" stroke="{INK}" stroke-width="1.4"/>', plate(x0+116, 339, 17.5, GATE).replace(CAT, '')]
        u, v = (cos(radians(f)), sin(radians(f))), (-sin(radians(f)), cos(radians(f)))
        for p, c, w in ((u, BLUE, 5.5), (v, RED, 3.4)):
            q = go(p)
            b += [line(x0+116, 89, x0+116-40*p[0], 89+40*p[1], c, w*.55, 'opacity=".45"'), arrow(x0+116, 89, x0+116+58*p[0], 89-58*p[1], c, w, 13)]
            b += [line(x0+116, 339, x0+116-17.5*q[0], 339+17.5*q[1], c, w*.55, 'opacity=".45"'), arrow(x0+116, 339, x0+116+17.5*q[0], 339-17.5*q[1], c, w, 13)]
        b += [nail(x0+116, 89), nail(x0+116, 339), arrow(x0+116, 170, x0+116, 205, INK, 3, 12)]
        b += [rect(x0+148, 428, 76, 30, '#fffdf7', f'rx="6" stroke="{INK}" stroke-width="1.4"'), text(x0+186, 450, lab, 20)]
    save('3-three-crosses.svg', W, H, b, 'Three times a round plate with a cross above, and below it the egg with the cross that comes out. At first the corner between the blue and the red rod is 36.9 degrees, with the cross turned by 45 degrees it is 90 degrees and lies along the axes of the egg, and after a quarter turn it is 143.1 degrees')

    # ---- 4: three pairs of holes
    W, H = 760, 360
    b = [rect(0, 0, W, H, STONE)]
    P = lambda u, v: (400+(u*150+v*62), 316-v*76)
    b += [line(*P(u, -1), *P(u, 4.2), JOINT, 1.4) for u in range(-5, 6)]+[line(0, 316-76*v, W, 316-76*v, JOINT, 1.4) for v in range(5)]
    b += [rect(0, 0, W, 34, WALL), rect(330, 0, 420, 24, '#cdbb8f'), rect(330, 24, 420, 10, INK), line(0, 34, 330, 34, SOFT, 2)]
    b += [f'<ellipse cx="{P(0, 1)[0]+20}" cy="{P(0, 1)[1]+4}" rx="330" ry="140" fill="#ffe9a8" opacity=".5"/>']
    for v in (.25, 1.35, 2.45):
        for u in (-.5, .5):
            x, y = P(u, v)
            s = 1-.12*v
            b += [f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{24*s:.1f}" ry="{12*s:.1f}" fill="#3b3a36"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{24*s:.1f}" ry="{12*s:.1f}" fill="none" stroke="{BRASS}" stroke-width="3"/>']
    x, y = P(-.5, 1.35)
    b += [line(x, y+3, x+10, y-104, INK, 9), line(x, y+3, x+10, y-104, GOLD, 6), f'<path d="M{x-20:.1f} {y-34:.1f} l-12 -8 M{x+26:.1f} {y-38:.1f} l12 -8 M{x-26:.1f} {y-14:.1f} l-14 0" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>']
    b += [f'<g transform="translate(72 236) scale(1.7)">{lantern(0, 0)}</g>']
    b += [f'<g transform="translate({X} {Y}) rotate({r})"><ellipse rx="19" ry="12" fill="none" stroke="#a79f8a" stroke-width="1.4" stroke-dasharray="3 5"/></g>' for X, Y, r in ((180, 160, 20), (610, 300, -10), (640, 90, 0))]
    b += [f'<path d="M690 236 c-9 14 -11 20 -11 26 a11 11 0 0 0 22 0 c0 -6 -2 -12 -11 -26 Z" fill="#8fc1dc" stroke="{BLUE}" stroke-width="1.6"/>']
    save('4-holes.svg', W, H, b, 'The floor before the last gate in the light of the lantern. Three pairs of holes with rims of brass lie one behind the other, from the front to the door. In one hole stands a brass rod. A drop of water is falling')

    # ---- 5: the shadow of a ring in the sun
    W, H = 760, 360
    b = [rect(0, 0, W, H, '#eef4f7'), f'<path d="M40 330 L170 210 L740 210 L700 330 Z" fill="#fffdf7" stroke="{SOFT}" stroke-width="2"/>']
    b += [f'<circle cx="86" cy="62" r="32" fill="#ffd95e" stroke="{GOLD}" stroke-width="2"/>']+[line(86+42*cos(a*pi/6), 62+42*sin(a*pi/6), 86+56*cos(a*pi/6), 62+56*sin(a*pi/6), GOLD, 3) for a in range(12)]
    # the ring is seen at a slant; all rays of the sun go along (.75, .66)
    cx, cy = 300, 112
    A, B = (30, -46), (56, 22)
    ring = lambda t: (cx+A[0]*cos(t)+B[0]*sin(t), cy+A[1]*cos(t)+B[1]*sin(t))
    far = lambda t: 240+62*cos(t)+10*sin(t)  # how far the ray goes from this point of the ring to the paper
    shad = lambda t: (ring(t)[0]+.75*far(t), ring(t)[1]+.66*far(t))
    pt = lambda f: ' '.join(f'{u:.1f},{v:.1f}' for u, v in (f(i*pi/36) for i in range(72)))
    b += [line(*ring(t), *shad(t), '#e0b84a', 1.6, 'stroke-dasharray="7 7"') for t in (pi/2, 3*pi/2, 0, pi)]
    b += [f'<polygon points="{pt(shad)}" fill="#ddd8cc" stroke="{INK}" stroke-width="5" opacity=".75"/>', f'<polygon points="{pt(ring)}" fill="#fff" fill-opacity=".45" stroke="{BRASS}" stroke-width="7"/>']
    for t, c, w in ((.5, BLUE, 4.5), (.5+pi/2, RED, 2.8)):
        b += [line(*ring(t), *ring(t+pi), c, w), line(*shad(t), *shad(t+pi), c, w, 'opacity=".75"')]
    b += [f'<path d="M{cx+22} 40 q34 -2 46 26" fill="none" stroke="{INK}" stroke-width="2.4"/>', arrow(cx+66, 62, cx+70, 74, INK, 2.4, 11)]
    save('5-shadow.svg', W, H, b, 'The sun shines through a ring with two crossed threads that is held at a slant. On the paper below lies its shadow, a long ellipse, and the corner between the shadows of the threads is not square')

    # ---- the play
    b = [rect(0, 0, 460, 270, PAPER), field(12, 40, 170, 190, 97, 135, 52), field(204, 14, 244, 244, 326, 136, 17)]
    b += [f'<circle cx="97" cy="135" r="52" fill="{CLAY}" opacity=".7" stroke="{INK}" stroke-width="1.4"/>', plate(326, 136, 17, GATE).replace(CAT, '')]
    f = radians(22)
    for p, c, w in (((cos(f), sin(f)), BLUE, 5), ((-sin(f), cos(f)), RED, 3)):
        q = go(p)
        b += [arrow(97, 135, 97+52*p[0], 135-52*p[1], c, w, 13), arrow(326, 136, 326+17*q[0], 136-17*q[1], c, w, 13)]
    b += [nail(97, 135), nail(326, 136), text(400, 240, '46°', 20)]
    save('play-still.svg', 460, 270, b, 'On the left a round plate with a cross of a blue and a red rod, a little turned. On the right the egg with the two rods that come out, and the corner between them is 46 degrees')
