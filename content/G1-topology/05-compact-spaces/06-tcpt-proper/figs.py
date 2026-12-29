"""The pictures of G1 5.6: the rugs of line seven, the handle that is turned back, the button at three gates, the proper gate."""
from math import pi, sqrt

from kit import *

STONE, WALL, GRASS, ROOM = '#d9d2c3', '#efe7d6', '#dfe6cf', '#a9c4ee'

def gate(x, y, c, show='', s=1.0, lamp=None, turn=0):
    """A gate from the front, as high as a cupboard; (x, y) is the middle of its base. lamp is None, 0 or 1; turn draws the handle turned back."""
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-46" y="-150" width="92" height="150" rx="6" fill="{c}" stroke="{INK}" stroke-width="2.2"/><rect x="-36" y="-92" width="72" height="80" rx="4" fill="#fff" opacity=".22"/>'
    g += f'<rect x="-30" y="-60" width="60" height="11" rx="4" fill="#2b2a28"/><rect x="-32" y="-138" width="64" height="32" rx="4" fill="#fffdf2" stroke="{INK}" stroke-width="2"/>{text(0, -114.5, show, 23)}'
    g += line(46, -78, 60, -78, INK, 6)+line(60, -78, 60, -104 if turn else -54, INK, 5)+f'<circle cx="60" cy="{-104 if turn else -54}" r="6" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
    if lamp is not None:
        if lamp: g += ''.join(f'<circle cx="0" cy="-164" r="{r}" fill="#ffd45e" opacity="{o}"/>' for r, o in ((34, .22), (21, .4)))
        g += f'<rect x="-7" y="-156" width="14" height="7" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><circle cx="0" cy="-164" r="9" fill="{"#fff3a8" if lamp else "#cfcabd"}" stroke="{INK}" stroke-width="1.8"/>'
    return g+'</g>'
def button(x, y, r=7):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#8f7bbd" stroke="{INK}" stroke-width="1.6"/>'+''.join(f'<circle cx="{x+dx*r*.3:.1f}" cy="{y+dy*r*.3:.1f}" r="{r*.15:.1f}" fill="{INK}"/>' for dx in (-1, 1) for dy in (-1, 1))
def house(x, y, c, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-13" y="-10" width="26" height="20" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M-17 -9 L0 -25 L17 -9 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><rect x="-4" y="-2" width="8" height="12" fill="{WOOD}"/></g>')
def trail(points, c, w, extra=''):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def knob(x, y, r=7): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>'

# 1. line seven: the edge of the crumpled sheet, and its heights on a string; a rug on the string and all that lands on it
folds = [(70, 205), (104, 118), (132, 168), (166, 62), (204, 190), (238, 96), (262, 138), (292, 80), (330, 226)]   # height is 240 - y
X = 640
rugs = [(238, 170, RED), (190, 118, GOLD), (138, 74, GREEN), (92, 50, BLUE)]                                         # lower end, upper end, as y of the picture
assert all(a[1] < b[0] for a, b in zip(rugs, rugs[1:], strict=False)) and rugs[0][0] > 226 and rugs[-1][1] < 62      # they overlap and cover the string
def part(lo, hi):
    """The pieces of the sheet whose height lies on one rug."""
    out = []
    for (x1, y1), (x2, y2) in zip(folds, folds[1:], strict=False):
        t = sorted((((lo-y1)/(y2-y1)), ((hi-y1)/(y2-y1)))); a, z = max(0, t[0]), min(1, t[1])
        if a < z: out.append([(x1+a*(x2-x1), y1+a*(y2-y1)), (x1+z*(x2-x1), y1+z*(y2-y1))])
    return out
b = [f'<rect y="252" width="760" height="48" fill="{STONE}"/>', line(0, 252, 760, 252, INK, 1.6)]
for i, (lo, hi, c) in enumerate(rugs):
    b += [trail(p, c, 15, 'opacity=".38"') for p in part(lo, hi)]
    b += [f'<rect x="{X-13+(i%2)*4}" y="{hi}" width="22" height="{lo-hi}" rx="9" fill="{c}" opacity=".42"/>']
b += [trail(folds, INK, 3.2)]
b += [line(166, 62, 390, 62, INK, 1.3, 'stroke-dasharray="4 5"'), arrow(562, 62, X-24, 62, INK, 1.6, 10), line(330, 226, 390, 226, INK, 1.3, 'stroke-dasharray="4 5"'), arrow(562, 226, X-24, 226, INK, 1.6, 10)]
b += [gate(462, 262, '#8fa3b5', '', 1.46), line(X, 62, X, 226, INK, 4), knob(X, 62), knob(X, 226)]
b += [person('alice', 32, 290, 1.0, 1, 20), person('oliver', 716, 290, 1.0, -1, 20)]
save('1-rugs.svg', 760, 300, b, 'On the left the edge of a crumpled sheet with four colours of rugs on it, each colour in several pieces. A gate in the middle. On the right an upright string with a knob at each end and four rugs of the same colours, each in one piece')

# 2. the handle is turned back: an endless strip of paper
b = [f'<rect width="760" height="380" fill="{WALL}"/>', f'<rect y="300" width="760" height="80" fill="{STONE}"/>', line(0, 300, 760, 300, INK, 2)]
b += [f'<rect x="42" y="36" width="112" height="140" fill="#cfe2ee" stroke="{INK}" stroke-width="2.4"/>', line(98, 36, 98, 176, INK, 2), line(42, 100, 154, 100, INK, 2), '<path d="M150 26 C176 80 158 130 182 196 L214 196 C206 130 204 80 208 26 Z" fill="#b9536a" opacity=".85"/>', line(28, 26, 220, 26, WOOD, 6)]
def paper(p, w=46):
    """The strip as a band that turns over at each fold."""
    g = ''
    for i, ((x1, y1), (x2, y2)) in enumerate(zip(p, p[1:], strict=False)):
        g += f'<path d="M{x1} {y1} L{x2} {y2} L{x2+w*.32:.0f} {y2+w*.42:.0f} L{x1+w*.32:.0f} {y1+w*.42:.0f} Z" fill="{"#ffffff" if i%2 else "#ece8de"}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
    return g
b += [paper([(196, 30), (150, 70), (204, 112), (146, 156), (206, 204), (126, 246), (232, 268)])]
b += [person('bernard', 262, 350, 1.28, 1, 35), person('officer', 694, 356, 1.28, -1, 12)]
b += [f'<rect x="616" y="268" width="138" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']+[line(x, 280, x, 354, WOOD, 8) for x in (626, 744)]
b += [f'<rect x="{x}" y="{y}" width="38" height="24" fill="#fff" stroke="{INK}" stroke-width="1.4" transform="rotate({r} {x+19} {y+12})"/><circle cx="{x+19}" cy="{y+13}" r="5.5" fill="{BLUE}"/>' for x, y, r in ((618, 245, 0), (622, 226, -7), (714, 246, 4), (618, 208, 6))]
heap = [(44, 352), (212, 322), (64, 306), (330, 330), (110, 288), (300, 306), (92, 270), (262, 284)]
b += [paper(heap, 54), paper([(196, 352), (356, 330), (226, 316), (378, 300)], 54), cat(150, 276, .95, INK, 1)]
b += [f'<path d="M412 278 C388 270 368 330 338 318 L330 344 C372 356 390 312 412 304 Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/>', gate(456, 350, '#8fa3b5', '', 1.25, turn=1)]
b += [f'<path d="M410 275 L374 262 L374 292 L410 290 Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/>', person('oliver', 570, 370, 1.2, -1, 30), text(456, 207, '0 1', 26)]
b += [f'<path d="M552 196 A34 34 0 0 0 498 190" fill="none" stroke="{RED}" stroke-width="4"/>', arrow(502, 187, 492, 199, RED, 4, 15)]
save('2-handle.svg', 760, 380, b, 'A hall. A boy turns the handle of a gate backwards, and an endless white strip of paper runs out of it, lies in a heap and climbs up a curtain. A bearded man stands in the paper, a black cat sits on top, and an officer in a green coat stands at a table with letters')

# 3. the button at three gates; below each of them, what comes back for a room
b = [f'<rect width="760" height="214" fill="{WALL}"/>', f'<rect y="188" width="760" height="40" fill="{STONE}"/>', line(0, 188, 760, 188, INK, 1.6)]
xs = (136, 380, 624)
b += [gate(xs[0], 212, '#8fa3b5', '', .98), gate(xs[1], 212, '#d39a8c', '0', .98), gate(xs[2], 212, '#9db98f', '', .98, 1)]
b += [text(xs[0]-17, 99, '0', 22), text(xs[0]+2, 101, '7', 22, '#8d8a80'), text(xs[0]+19, 98, '0', 22, '#bdb8aa')]
b += [f'<path d="M{xs[0]+s*(56+i*9)} {82-i*4} q{s*7} 12 0 24" fill="none" stroke="{RED}" stroke-width="2.6"/>' for s in (-1, 1) for i in (0, 1)]
b += [button(xs[0], 157, 8), person('officer', 40, 224, .92, 1, 8), person('oliver', 250, 224, .98, 1, 14), button(250+.98*41, 224-.98*89, 6), person('alice', 484, 224, .98, 1, 40), cat(724, 222, .8, INK, -1)]
b += [f'<path d="M76 {224-.92*92:.0f} L128 154 M76 {230-.92*92:.0f} L128 161" stroke="{INK}" stroke-width="2.4" fill="none"/>']
for i, x in enumerate(xs):
    y, r = 330, 88; clip = f'land{i}'
    b += [f'<clipPath id="{clip}"><rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" rx="8"/></clipPath><g clip-path="url(#{clip})"><rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="{GRASS if i != 1 else ROOM}"/>']
    if i == 0: b += [f'<rect x="{x}" y="{y-r}" width="30" height="{2*r}" fill="{ROOM}"/>', line(x, y-r, x, y+r, BLUE, 2.4), line(x+30, y-r, x+30, y+r, BLUE, 2.4)]
    if i: b += [f'<circle cx="{x}" cy="{y}" r="46" fill="{GRASS if i == 1 else ROOM}" stroke="{BLUE}" stroke-width="2.4"/>']
    b += ['</g>', f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" rx="8" fill="none" stroke="{INK}" stroke-width="2"/>', house(x, y, RED, .62)]
b += [arrow(xs[0]+15, 330-s*52, xs[0]+15, 330-s*100, BLUE, 4, 14) for s in (-1, 1)]
b += [arrow(xs[1]+54*cos(radians(a)), 330-54*sin(radians(a)), xs[1]+(116 if a % 90 else 100)*cos(radians(a)), 330-(116 if a % 90 else 100)*sin(radians(a)), BLUE, 4, 14) for a in range(0, 360, 45)]
save('3-button.svg', 760, 440, b, 'Three gates. At the first the numbers in the window shake and an officer reaches for a button with tongs. The second shows 0. Over the third a lamp shines. Below them three maps: an endless strip, everything outside a circle, and the inside of a circle')

# 4. the proper gate: a room of radius 9 on the far side, a fence of radius 3 on the near side
FAR = '#e9b6a0'
b = []
for k, (x, r) in enumerate(((168, 66), (592, 84))):
    b += [f'<rect x="{x-150}" y="16" width="300" height="288" rx="10" fill="{FAR}"/>', f'<circle cx="{x}" cy="166" r="{r}" fill="{ROOM}" stroke="{INK}" stroke-width="2.6"/>']
    n = 26 if k == 0 else 32
    b += [line(x+r*cos(2*pi*i/n), 166+r*sin(2*pi*i/n), x+r*cos(2*pi*i/n), 166+r*sin(2*pi*i/n)-9, INK, 2.2) for i in range(n)]
    b += [f'<circle cx="{x}" cy="42" r="{q}" fill="#ffd45e" opacity="{o}"/>' for q, o in ((24, .35), (15, .5))]+[button(x, 42, 9)]
    b += [arrow(x+(r+14)*cos(radians(a)), 166-(r+14)*sin(radians(a)), x+(r+(44 if k else 58))*cos(radians(a)), 166-(r+(44 if k else 58))*sin(radians(a)), RED, 3, 12) for a in (0, 45, 135, 180, 225, 270, 315)]
    u = r/3
    for (px, py), c in zip(((1.35, .85), (-.35, 2.0), (1.9, -1.1)), (GREEN, BLUE, GOLD), strict=True):
        if k == 0: b += [house(x+s*px*u, 166-s*py*u, c, .52) for s in (1, -1)]
        else: b += [house(x+(px*px-py*py)*r/9, 166-2*px*py*r/9, c, .6)]
    b += [f'<circle cx="{x}" cy="166" r="4" fill="{INK}"/>']
b += [gate(380, 254, '#9db98f', '', .9, 1), arrow(322, 280, 440, 280, RED, 4, 15), arrow(440, 298, 322, 298, BLUE, 4, 15)]
b += [text(168+66+15, 158, '3', 20), text(592+84+15, 158, '9', 20), line(168, 166, 168+66, 166, INK, 1.4, 'stroke-dasharray="3 4"'), line(592, 166, 592+84, 166, INK, 1.4, 'stroke-dasharray="3 4"')]
save('4-proper.svg', 760, 320, b, 'On the left a land with a fence of radius 3 and houses in pairs, on the right a land with a room of radius 9 and one house for each pair. Everything outside is red, with arrows that run to a purple button in a lamp. A gate with a lamp stands between them')
assert abs(sqrt((1.35**2-.85**2)**2+(2*1.35*.85)**2)-(1.35**2+.85**2)) < 1e-12

# the still picture of the play: the Small-Maker and a room with 0 in it
U, V, X0, Y0 = 50, 150, 270, 196
f = lambda x: 1/(1+x*x)
r = 2.0; top = f(r)
b = [f'<rect x="10" y="{Y0-V*top:.1f}" width="520" height="{V*top:.1f}" fill="{GOLD}" opacity=".25"/>', line(10, Y0-V*top, 530, Y0-V*top, GOLD, 2), line(10, Y0, 530, Y0, INK, 1.8), line(X0, 22, X0, Y0+6, INK, 1.2)]
b += [trail([(X0+U*i/20, Y0-V*f(i/20)) for i in range(-104, 105)], RED, 3.4)]+[arrow(X0+s*U*r, Y0, X0+s*262, Y0, BLUE, 7, 18) for s in (-1, 1)]
b += [line(X0+s*U*r, Y0, X0+s*U*r, Y0-V*top, BLUE, 1.6, 'stroke-dasharray="4 4"') for s in (-1, 1)]+[f'<circle cx="{X0+s*U*r}" cy="{Y0}" r="6" fill="{BLUE}"/>' for s in (-1, 1)]
b += [text(X0+U*x, Y0+22, str(x).replace('-', '−'), 15) for x in range(-4, 5)]+[text(X0+9, Y0-V-4, '1', 15, INK, 'start')]
save('play-still.svg', 540, 230, b, 'A curve like a hill over a line. A yellow band at the bottom is the room from 0 to one fifth. The blue part of the line below it goes away without end on both sides')
