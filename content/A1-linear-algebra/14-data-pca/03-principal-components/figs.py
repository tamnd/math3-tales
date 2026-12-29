"""The pictures of A1 14.3: a label, a pole and six pebbles, two neighbours, a sheet in lamplight, and a peanut."""
import runpy
from math import cos, radians, sin
from pathlib import Path

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
C = S['centred'](S['SEEDLINGS'])
GLASS, LAWN, LAWN2, BRICK, VIOLET, WATER = '#e4eee6', '#cfe0b8', '#c2d6a8', '#c98f6f', '#6a62b7', '#bcd3e6'


def margaret(x, y, s=1.0, look=1, arm=None):
    """The gardener: a green coat with pockets, grey hair, a straw hat and thick spectacles."""
    g = person(('clara', dict(coat='#4d7448', hair='#b9b4a8')), x, y, s, look, arm)
    g += f'<g transform="translate({x} {y}) scale({s*look} {s})"><ellipse cx="0" cy="-119" rx="27" ry="5.5" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -120 C-13 -137 13 -137 14 -120 Z" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -122 L14 -122" stroke="{RED}" stroke-width="3"/>'
    g += f'<circle cx="3.5" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="13" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="4" cy="-108" r="2.4" fill="{INK}"/><circle cx="13" cy="-108" r="2.4" fill="{INK}"/>'
    return g+'<rect x="-11" y="-52" width="10" height="11" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/><rect x="-12" y="-34" width="11" height="12" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/></g>'


def pot(x, y, s=1.0):
    return f'<path d="M{x-12*s} {y-20*s} L{x-8*s} {y} L{x+8*s} {y} L{x+12*s} {y-20*s} Z" fill="#c8703f" stroke="{INK}" stroke-width="1.3"/><rect x="{x-14*s}" y="{y-25*s}" width="{28*s}" height="{6*s}" rx="1.5" fill="#d98352" stroke="{INK}" stroke-width="1.3"/>'


def pump_top(x, y, r=9):
    return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="#fffdf7" stroke="{INK}" stroke-width="2"/><path d="M{x-r} {y-r} L{x+r} {y+r} M{x+r} {y-r} L{x-r} {y+r}" stroke="{WOOD}" stroke-width="2"/>'


def pebble(x, y, r=8, c='#8f8b80'):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r*.8:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'


def seedling(x, y, wide, tall, s=9.0):
    """A plant with its foot at (x, y): the stem is as wide and the plant as tall as the numbers say."""
    w, h = 1.1*wide+1.5, s*tall
    g = f'<path d="M{x-w} {y} L{x-w*.6} {y-h} L{x+w*.6} {y-h} L{x+w} {y} Z" fill="#7da35f" stroke="{INK}" stroke-width="1"/>'
    for k in range(int(tall/1.6)+1):
        d, t = (1 if k % 2 else -1), y-h+6+k*13
        if t < y-4: g += f'<path d="M{x} {t} q{d*13} -13 {d*25} -2 q{-d*12} 10 {-d*25} 2" fill="{GREEN}" stroke="{INK}" stroke-width=".7"/>'
    return g+f'<path d="M{x} {y-h} q-9 -9 -3 -17 q9 5 3 17 q2 -13 11 -13 q1 10 -11 13" fill="{GREEN}" stroke="{INK}" stroke-width=".7"/>'


def lawn(w, h, X, Y):
    """The lawn from above with the two mown paths."""
    b = [f'<rect width="{w}" height="{h}" fill="{LAWN}"/>']+[f'<rect x="{x}" width="38" height="{h}" fill="{LAWN2}"/>' for x in range(0, w, 76)]
    return b+[f'<rect x="0" y="{Y-9}" width="{w}" height="18" fill="#ecf1dc"/>', f'<rect x="{X-9}" y="0" width="18" height="{h}" fill="#ecf1dc"/>']


def label(x, y, s, n, tilt=0):
    """A zinc label with one number, centre at (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})"><path d="M-30 -14 L22 -14 L32 0 L22 14 L-30 14 Z" fill="#c9ced1" stroke="{INK}" stroke-width="1.4"/><circle cx="23" cy="0" r="2.6" fill="{PAPER}" stroke="{INK}"/>{text(-4, 8, n, 22, INK)}</g>'


def snail(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 0 q4 -7 14 -6 l20 0 q8 -2 9 -13 q5 -3 7 2 q1 14 -8 17 Z" fill="#c9b08a" stroke="{INK}" stroke-width="1.2"/><path d="M25 -13 l-1 -9 M29 -13 l5 -8" stroke="{INK}" stroke-width="1.4"/><circle cx="2" cy="-12" r="12" fill="#8f8b80" stroke="{INK}" stroke-width="1.5"/><path d="M2 -12 q4 -4 5 1 q-1 7 -8 4 q-7 -6 0 -12 q9 -4 13 5" fill="none" stroke="{INK}" stroke-width="1.5"/></g>'


# ---- 1: the row and the label
b = [f'<rect width="760" height="380" fill="{GLASS}"/>']+[line(x, 0, x, 250, '#fff', 5) for x in range(40, 760, 97)]+[line(0, 60, 760, 60, '#fff', 5)]
b += [f'<rect y="250" width="760" height="10" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>', '<rect y="260" width="760" height="120" fill="#cdb78f"/>']
b += [f'<rect x="14" y="150" width="62" height="100" rx="6" fill="#4b4a47" stroke="{INK}" stroke-width="1.6"/><rect x="26" y="186" width="38" height="34" rx="4" fill="#e98b3a" stroke="{INK}"/><path d="M45 150 L45 0" stroke="#4b4a47" stroke-width="13"/>']
sizes = [(2, 3), (5, 8), (3, 3), (7, 6), (1, 2), (4, 6), (6, 7), (3, 5), (2, 4), (5, 5), (7, 8), (4, 3), (1, 3)]
for k, (w, t) in enumerate(sizes):
    b += [seedling(106+44*k, 229, w, t, 8), pot(106+44*k, 250, .95)]
b += [f'<rect x="686" y="70" width="66" height="180" fill="#6d8fa6" stroke="{INK}" stroke-width="1.6"/><path d="M686 70 L666 84 L666 262 L686 250 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>']+[f'<path d="M{700} {y} q14 -8 26 0 t22 0" fill="none" stroke="#fff" stroke-width="2"/>' for y in (110, 150, 196)]
b += [margaret(610, 372, 1.15, -1, 20), person('oliver', 180, 372, 1.05, 1, 10), person('alice', 258, 374, 1, 1, 14), label(420, 318, 2.2, '?', -4)]
save('1-label.svg', 760, 380, b, 'A long row of potted seedlings of all sizes, in no order, between a stove on the left and an open door on the right. Below, Oliver, Alice and Margaret, and between them a large zinc label with a question mark')

# ---- 2: the pole
U, X, Y = 47, 300, 226
MX, MY = X+U*1, Y+U*(5-25/6)
b = lawn(760, 480, X, Y)
b += [arrow(610, Y, 740, Y, '#7a8a62', 2.4, 12), arrow(X, 70, X, 12, '#7a8a62', 2.4, 12)]
for t in range(0, 180, 10):
    b.append(line(MX-330*cos(radians(t)), MY+330*sin(radians(t)), MX+330*cos(radians(t)), MY-330*sin(radians(t)), WOOD, 1.1, 'opacity=".45"'))
c, s = cos(radians(-30)), sin(radians(-30))
b.append(line(MX-300*c, MY+300*s, MX+390*c, MY-390*s, WOOD, 7))
for k, ((x, y), z) in enumerate(zip(S['SIX'], S['scores'](S['SIX'], -30), strict=True)):
    px, py = X+U*(x-4), Y-U*(y-5)
    fx, fy = MX+U*z*c, MY-U*z*s
    b += [line(px, py, fx, fy, RED, 2.2, 'stroke-dasharray="6 5"'), f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="5" fill="{RED}"/>']
    if k == 5: b += [snail(px, py+9, .85), text(px-30, py+5, '6', 18)]
    elif k != 2: b += [pebble(px, py, 11), text(px-19, py+5, f'{k+1}', 18)]
b += [pump_top(X, Y, 14), pebble(X, Y, 8), text(X-24, Y-14, '3', 18)]
b += [f'<circle cx="{MX:.1f}" cy="{MY:.1f}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', person('oliver', 560, 170, 1, -1, 30)]
save('2-pole.svg', 760, 480, b, 'The lawn from above with six pebbles. Many thin lines show the places of the pole, and the thick pole points down to the right, thirty degrees from the river path. From each pebble a dashed line goes straight to the pole. The sixth pebble lies far out at the bottom right, and it has a spiral on its back and two horns')

# ---- 3: two neighbours
b = ['<rect width="760" height="360" fill="#dfe4d3"/>', f'<rect y="268" width="760" height="10" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>', '<rect y="278" width="760" height="82" fill="#cdb78f"/>']
b += [f'<rect x="16" y="120" width="92" height="148" rx="8" fill="#4b4a47" stroke="{INK}" stroke-width="1.6"/><rect x="34" y="176" width="56" height="50" rx="5" fill="#e98b3a" stroke="{INK}"/><path d="M62 120 L62 0" stroke="#4b4a47" stroke-width="18"/>']
for x, w, t, n in ((190, 1, 2, '−2'), (310, 5, 8, '−2'), (424, 3, 4, '−2'), (524, 4, 5, '−1')):
    b += [seedling(x, 232, w, t, 21), pot(x, 268, 1.55), label(x, 304, 1.05, n)]
b += [margaret(660, 352, 1.5, -1, 36)]
save('3-labels.svg', 760, 360, b, 'Pots on a shelf beside a stove. The first holds a tiny seedling, the second the tallest one, and both have the label −2. The next two have −2 and −1. Margaret bends towards them')

# ---- 4: the sheet, twice
b = ['<rect width="760" height="430" fill="#33415c"/>', line(380, 14, 380, 416, '#7f8aa3', 1.4)]


def night(ox, oy, u, deg):
    """The five sticks from above, the lamp on one side and the sheet on the other, at the angle deg."""
    w, n = (cos(radians(deg)), sin(radians(deg))), (-sin(radians(deg)), cos(radians(deg)))
    P = lambda a, d: (ox+u*(a*w[0]+d*n[0]), oy-u*(a*w[1]+d*n[1]))
    g = []
    q = [P(-4.6, 3.1), P(4.6, 3.1), P(4.6, -3.9), P(-4.6, -3.9)]
    g.append('<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in q)+' Z" fill="#ffd27a" opacity=".3"/>')
    lx, ly = P(0, -5.3)
    g.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="15" fill="#ffd27a" opacity=".45"/><circle cx="{lx:.1f}" cy="{ly:.1f}" r="8" fill="#ffe9a8" stroke="{INK}" stroke-width="1.4"/>')
    (x1, y1), (x2, y2) = P(-4.9, 3.2), P(4.9, 3.2)
    g.append(line(x1, y1, x2, y2, '#fffdf7', 9))
    for (a, d) in C:
        z, h = a*w[0]+d*w[1], a*n[0]+d*n[1]
        (x3, y3), (x4, y4) = P(z, h), P(z, 3.2)
        g += [line(x3, y3, x4, y4, '#1b2438', 3), f'<circle cx="{x4:.1f}" cy="{y4:.1f}" r="7" fill="#1b2438"/>']
    for (a, d) in C:
        z, h = a*w[0]+d*w[1], a*n[0]+d*n[1]
        x3, y3 = P(z, h)
        g.append(f'<circle cx="{x3:.1f}" cy="{y3:.1f}" r="6.5" fill="{WOOD}" stroke="#fffdf7" stroke-width="1.6"/>')
    for a in (-2.5, 0, 2.5):
        (x5, y5), (x6, y6) = P(a, -3.7), P(a, -2.7)
        g.append(arrow(x5, y5, x6, y6, GOLD, 3, 11))
    return g


b += night(176, 218, 29.5, 135)+night(562, 200, 29.5, 45)
b += [text(330, 396, '1', 32, '#fffdf7'), text(430, 396, '9', 32, '#fffdf7')]
save('4-sheet.svg', 760, 430, b, 'Two views of the lawn at night from above. On the left the sheet stands so that three of the five sticks are one behind the other, and the shadows lie close together. Below it the number 1. On the right the sheet has turned by a quarter turn, and the shadows are spread over nearly its whole length. Below it the number 9')

# ---- 5: the peanut and the curve
b = [f'<rect width="760" height="370" fill="{PAPER}"/>']
X, Y, u = 190, 186, 17
V = lambda t: 5+4*sin(radians(2*t))
b += [line(20, Y, 360, Y, SOFT, 1.4), line(X, 20, X, 352, SOFT, 1.4)]
b.append('<path d="M'+' L'.join(f'{X+u*V(t)*cos(radians(t)):.1f} {Y-u*V(t)*sin(radians(t)):.1f}' for t in range(0, 360, 3))+f' Z" fill="{GREEN}" fill-opacity=".22" stroke="{GREEN}" stroke-width="3"/>')
r = u*9/2**.5
b += [line(X-r, Y+r, X+r, Y-r, RED, 3.4), line(X-u*2.4, Y-u*2.4, X+u*2.4, Y+u*2.4, BLUE, 3.4), text(X+r+16, Y-r+2, '9', 24, RED), text(X-u*2.4-13, Y-u*2.4+2, '1', 24, BLUE)]
b += [text(X+u*5+15, Y-8, '5', 20, INK), text(X+14, Y-u*5-8, '5', 20, INK)]
GX, GY, gu = 440, 316, 27
b += [line(GX, GY, GX+288, GY, INK, 1.6), line(GX, GY, GX, 40, INK, 1.6)]
for t in (0, 45, 90, 135, 180): b += [line(GX+1.55*t, GY, GX+1.55*t, GY+7, INK, 1.4), text(GX+1.55*t, GY+26, f'{t}°', 16)]
for v in (1, 5, 9): b += [line(GX, GY-gu*v, GX+280, GY-gu*v, '#cfc6b2', 1.2, 'stroke-dasharray="4 5"'), text(GX-10, GY-gu*v+6, f'{v}', 17, INK, 'end')]
b.append('<path d="M'+' L'.join(f'{GX+1.55*t:.1f} {GY-gu*V(t):.1f}' for t in range(0, 181, 3))+f'" fill="none" stroke="{GREEN}" stroke-width="3.4"/>')
b += [f'<circle cx="{GX+1.55*45:.1f}" cy="{GY-gu*9}" r="7" fill="{RED}"/>', f'<circle cx="{GX+1.55*135:.1f}" cy="{GY-gu}" r="7" fill="{BLUE}"/>']
save('5-peanut.svg', 760, 370, b, 'On the left a curve like a peanut around the pump. It reaches 9 along the slanting line, 5 along both paths and only 1 at a right angle to the slanting line. On the right the same numbers over the angle: 5 at 0 degrees, 9 at 45, 5 at 90, 1 at 135 and 5 at 180')

# ---- the play
b = ['<rect width="460" height="270" fill="#33415c"/>']+night(230, 118, 23, 20)
save('play-still.svg', 460, 270, b, 'Five sticks on a dark lawn. The light throws their shadows straight onto a sheet')
