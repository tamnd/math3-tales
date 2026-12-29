"""The pictures of G1 5.5: the hat cupboard, the view from the tower, the ball of glass with its lamp, a cut through the ball."""
from math import pi, sqrt, tan

from kit import *

SKY, FIELD, DUST, NIGHT, FLOOR = '#eef3ee', '#dfe6cf', '#e9dcc0', '#453f4c', '#8a7358'
LEATHER, LIGHT = '#8a4b2a', '#fff3c4'

def house(x, y, c, s=1.0, w=1.5):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})"><rect x="-13" y="-20" width="26" height="20" fill="#fff" stroke="{INK}" stroke-width="{w}"/>'
            f'<path d="M-17 -19 L0 -35 L17 -19 Z" fill="{c}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/><rect x="-4" y="-12" width="8" height="12" fill="{WOOD}"/></g>')
def mill(x, y, s=1.0):
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-11 0 L-7 -36 L7 -36 L11 0 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M-9 -35 L0 -47 L9 -35 Z" fill="{RED}" stroke="{INK}" stroke-width="1.4"/><rect x="-3.5" y="-11" width="7" height="11" fill="{WOOD}"/>'
    return g+''.join(f'<path d="M0 -36 L{24*cos(radians(a)):.1f} {-36-24*sin(radians(a)):.1f} L{24*cos(radians(a+17)):.1f} {-36-24*sin(radians(a+17)):.1f} Z" fill="{SOFT}" stroke="{INK}" stroke-width="1.2"/>' for a in (20, 110, 200, 290))+'</g>'
def case(x, y, w, h, c=LEATHER):
    """A closed suitcase from the front; (x, y) is the middle of its base."""
    g = f'<path d="M{x-w*.14} {y-h} C{x-w*.14} {y-h-13} {x+w*.14} {y-h-13} {x+w*.14} {y-h}" fill="none" stroke="{INK}" stroke-width="4"/><rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="5" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    return g+line(x-w/2, y-h*.64, x+w/2, y-h*.64, INK, 2)+''.join(f'<rect x="{x+k*w*.28-5}" y="{y-h*.64-5}" width="10" height="10" rx="2" fill="{GOLD}" stroke="{INK}"/>' for k in (-1, 1))
def hat(x, y, c, tall):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="18" ry="4.5" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M{x-10:.1f} {y-1:.1f} L{x-9:.1f} {y-tall:.1f} Q{x:.1f} {y-tall-5:.1f} {x+9:.1f} {y-tall:.1f} L{x+10:.1f} {y-1:.1f} Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
def trail(points, c, w, extra=''):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>' if len(points) > 1 else ''

# the ball: it is one step tall and stands on the ground at 0; the lamp is at (0, 0, 1)
def glass(x, y):
    n = 1+x*x+y*y
    return x/n, y/n, 1-1/n
class View:
    """The world from the front and a little from above, without perspective: straight lines stay straight, the ball stays round."""
    def __init__(self, x, y, step, up): self.x, self.y, self.step, self.s, self.c = x, y, step, sin(radians(up)), cos(radians(up))
    def at(self, x, y, z=0.0): return self.x+self.step*x, self.y-self.step*(y*self.s+z*self.c)
    def front(self, p): return -p[1]*self.c+(p[2]-.5)*self.s > 0    # on the half of the ball that we see
    def on(self, p, c, w, back=.25):
        """A curve on the glass; the part behind the ball is faint."""
        g, run = '', [p[0]]
        for a, b in zip(p, p[1:], strict=False):
            run.append(b)
            if self.front(a) != self.front(b) or b is p[-1]: g += trail([self.at(*q) for q in run], c, w, '' if self.front(a) else f'opacity="{back}"'); run = [b]
        return g
    def ball(self, turn, k, c, w, fill='#ffffff', dim=.25):
        X, Y = self.at(0, 0, .5)
        g = f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{self.step/2}" fill="{fill}"/>'
        for m in range(-9, 10):
            t = [tan(pi/2*(i/60)*.995) for i in range(-60, 61)]
            for flip in (0, 1): g += self.on([glass(*turned(*((m*k, u) if flip else (u, m*k)), turn)) for u in t], c, w, dim)
        return g+f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{self.step/2}" fill="none" stroke="{INK}" stroke-width="2"/>'
    def lamp(self, r=5.0):
        x, y = self.at(0, 0, 1)
        return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*k}" fill="#ffd45e" opacity="{o}"/>' for k, o in ((5, .18), (3, .3)))+f'<ellipse cx="{x:.1f}" cy="{y+1:.1f}" rx="{r*1.6}" ry="{r*.8}" fill="none" stroke="{GOLD}" stroke-width="{r*.5}"/><circle cx="{x:.1f}" cy="{y-1:.1f}" r="{r*.8}" fill="#fff" stroke="{GOLD}" stroke-width="1.4"/>'
def turned(x, y, a): return x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)

# 1. the hat cupboard
b = ['<rect width="760" height="392" fill="#efe7d6"/>']+[line(0, y, 760, y, '#e0d5be', 1.4) for y in range(36, 330, 42)]
b += [f'<rect y="336" width="760" height="56" fill="{DUST}"/>', line(0, 336, 760, 336, INK, 1.8)]
x0, y0, L = 268, 306, 212
b += [f'<rect x="244" y="28" width="288" height="308" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', '<rect x="256" y="40" width="264" height="284" fill="#33292a"/>', '<clipPath id="inside"><rect x="256" y="40" width="264" height="284"/></clipPath>', f'<g clip-path="url(#inside)"><circle cx="520" cy="250" r="190" fill="{LIGHT}" opacity=".07"/><circle cx="520" cy="250" r="110" fill="{LIGHT}" opacity=".09"/></g>']
b += [f'<path d="M244 28 L140 10 L140 354 L244 336 Z" fill="#c49b67" stroke="{INK}" stroke-width="2"/><path d="M229 50 L155 38 L155 326 L229 314 Z" fill="none" stroke="{WOOD}" stroke-width="3"/>']
zig = [(168, 72), (214, 112), (170, 152), (214, 192), (170, 232)]            # the folding ruler on the door
b += [trail(zig, INK, 11), trail(zig, '#f2d675', 8)]+[line(p[0]+(q[0]-p[0])*i/8, p[1]+(q[1]-p[1])*i/8-3.6, p[0]+(q[0]-p[0])*i/8, p[1]+(q[1]-p[1])*i/8, INK, .9) for p, q in zip(zig, zig[1:], strict=False) for i in range(1, 8)]+[f'<circle cx="{x}" cy="{y}" r="2.6" fill="{INK}"/>' for x, y in zig]
for i in range(16): a = radians(5.5+5.3*i-2.6); b.append(line(x0, y0, x0+L*cos(a), y0-L*sin(a), '#8d7a68', 1.1, 'opacity=".55"'))
C = [RED, GREEN, BLUE, GOLD, '#7c3aed', RED, GREEN, BLUE, GOLD]
tips = [(x0+L*cos(radians(4+10.3*i)), y0-L*sin(radians(4+10.3*i))) for i in range(9)]
for (x, y), c in zip(tips, C, strict=True): b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15.5" fill="{c}" fill-opacity=".7" stroke="{c}" stroke-width="1.6"/>', line(x0, y0, x, y, '#d9b98c', 4), f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>']
b += [f'<circle cx="{x0}" cy="{y0}" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>', hat(tips[8][0]+3, tips[8][1]-4, '#2f2320', 24), hat(tips[5][0]+2, tips[5][1]-4, '#5b6f8a', 15), hat(tips[2][0]+2, tips[2][1]-4, '#8a4b5a', 19)]
b += [person('oliver', 92, 380, 1.24, 1, 32), person('alice', 588, 380, 1.24, -1, 28), person('bernard', 684, 380, 1.24, -1), case(646, 382, 62, 42)]
cx, cy = 588-1.24*(7+34*cos(radians(28))), 380+1.24*(-104+36+6-34*sin(radians(28)))
b += [f'<circle cx="{cx:.1f}" cy="{cy-28:.1f}" r="{r}" fill="#ffd45e" opacity="{o}"/>' for r, o in ((34, .16), (19, .3))]
b += [f'<rect x="{cx-4:.1f}" y="{cy-20:.1f}" width="8" height="20" fill="#fff" stroke="{INK}" stroke-width="1.2"/><path d="M{cx:.1f} {cy-38:.1f} C{cx+8:.1f} {cy-27:.1f} {cx+4:.1f} {cy-20:.1f} {cx:.1f} {cy-20:.1f} C{cx-4:.1f} {cy-20:.1f} {cx-8:.1f} {cy-27:.1f} {cx:.1f} {cy-38:.1f} Z" fill="#f59e0b"/>']
save('1-cupboard.svg', 760, 392, b, 'A dark cupboard in a wall. Many pegs of the same length come out of one corner, with a hook and a small round rug at the end of each and thinner pegs between them. A folding ruler is nailed to the door; a girl with a candle, a boy and a man with a suitcase look in')

# 2. from the top of the tower
def fenced(x, y, r, c, what):
    posts = [(x+r*cos(radians(a)), y-3+r*.36*sin(radians(a))) for a in range(0, 360, 20)]
    ring = f'<ellipse cx="{x}" cy="{y-3}" rx="{r}" ry="{r*.36:.1f}" fill="{c}" fill-opacity=".28" stroke="{c}" stroke-width="{max(1.4, r/20):.1f}"/>'
    h = max(3, r*.13)
    return ring+''.join(line(px, py, px, py-h, INK, max(.8, r/36)) for px, py in posts if py < y-3)+what+''.join(line(px, py, px, py-h, INK, max(.8, r/36)) for px, py in posts if py >= y-3)
b = ['<rect width="760" height="400" fill="#dcebf2"/>', '<path d="M0 128 C90 84 160 92 230 116 C320 74 420 80 500 112 C590 78 690 84 760 110 L760 180 L0 180 Z" fill="#9db7cf"/>']
b += ['<path d="M0 158 C120 112 210 128 300 152 C400 118 520 122 610 150 C670 134 720 134 760 142 L760 220 L0 220 Z" fill="#a9c08a"/>', f'<rect y="180" width="760" height="150" fill="{FIELD}"/>']
b += [f'<path d="M330 330 C380 270 470 250 430 216 C400 194 372 186 386 166 C392 156 384 150 380 143 L385 143 C392 150 402 156 396 167 C386 186 420 192 452 212 C500 248 440 280 420 330 Z" fill="{DUST}" stroke="#b9a77f" stroke-width="1.4"/>']
b += [fenced(516, 141, 17, BLUE, house(516, 141, INK, .3, 2.4)), fenced(170, 146, 19, RED, house(170, 146, GREEN, .34, 2.4)), fenced(296, 184, 26, GREEN, house(296, 184, BLUE, .5, 2)), fenced(628, 188, 28, GOLD, house(628, 188, RED, .54, 2))]
b += [fenced(212, 236, 50, BLUE, mill(212, 238, .95)), fenced(552, 262, 58, RED, house(552, 264, GREEN, 1.06)+f'<rect x="558" y="226" width="7" height="13" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>')]
wall, edge = '#cbbfa6', f'stroke="{INK}" stroke-width="2"'
b += [f'<path d="M0 0 H760 V400 H0 Z M64 318 H696 V120 C696 20 560 26 380 26 C200 26 64 20 64 120 Z" fill="{wall}" fill-rule="evenodd" {edge}/>', f'<rect x="46" y="314" width="668" height="16" fill="#efe7d6" {edge}/>']
b += [line(x, y, x+34, y, '#b3a688', 2) for x, y in ((10, 60), (22, 120), (8, 200), (20, 270), (712, 80), (722, 160), (708, 230), (300, 350), (430, 372), (560, 352), (90, 366))]
b += [person('oliver', 118, 396, 1.36, 1, 42), person('alice', 652, 396, 1.36, -1, -10), '<ellipse cx="188" cy="196" rx="16" ry="11" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="4 4"/>', cat(700, 316, .8, INK, -1)]
save('2-tower.svg', 760, 400, b, 'A view from a high window over fields, a road, a mill, houses, green hills and blue hills. Each house has a round fence with a coloured garden. A boy draws a ring in the air; a girl and a black cat look on')

# 3. the lamp
V = View(330, 318, 116, 27); turn = radians(24); clip = '<clipPath id="floor"><rect y="236" width="760" height="164"/></clipPath>'
b = [clip, f'<rect width="760" height="240" fill="{NIGHT}"/>', f'<rect y="236" width="760" height="164" fill="{FLOOR}"/>', line(0, 236, 760, 236, INK, 2)]
b += [f'<rect x="452" y="46" width="112" height="122" fill="#dcebf2" stroke="{INK}" stroke-width="3"/><path d="M452 128 C480 108 530 112 564 124 L564 168 L452 168 Z" fill="#a9c08a"/><path d="M500 168 C512 146 498 134 506 118 L511 118 C506 134 524 146 522 168 Z" fill="{LIGHT}"/>']
b += [f'<path d="M498 46 L452 46 L452 168 L498 168 Z" fill="#6f5a45" stroke="{INK}" stroke-width="2"/><path d="M564 46 L604 34 L604 180 L564 168 Z" fill="#8a7055" stroke="{INK}" stroke-width="2"/>']+[line(456, y, 494, y, INK, 1.2) for y in range(58, 168, 12)]+[line(568, y, 600, y-3, INK, 1.2) for y in range(58, 168, 12)]
cx, cy = V.at(0, 0)
b += ['<g clip-path="url(#floor)">']+[f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.46}" fill="{LIGHT}" opacity="{o}"/>' for r, o in ((420, .16), (300, .22), (200, .3))]
for m in range(-14, 15):
    for flip in (0, 1):
        p = [turned(*((m/2, u) if flip else (u, m/2)), turn) for u in (-9, 9)]
        b.append(line(*V.at(*p[0]), *V.at(*p[1]), BLUE, 1.2, 'opacity=".6"'))
way = [turned(.10*sin(u*3), u, 1.76) for u in [i/20 for i in range(181)]]
b += [trail([V.at(*p) for p in way], RED, 4), '</g>']
homes = [((1.02, -.28), RED), ((-.93, .32), GREEN), ((1.62, .36), BLUE), ((-1.55, -.42), GOLD), ((2.35, -.32), GREEN), ((-2.3, .3), RED), ((.42, -.62), BLUE), ((-.62, -.58), RED), ((3.05, .3), GOLD)]
lampx, lampy = V.at(0, 0, 1)
b += [line(lampx, lampy, *V.at(*p), '#ffd45e', 1.6, 'opacity=".75"') for p, _ in homes]
b += [house(*V.at(*p), c, .46, 2) for p, c in homes]
b += [V.ball(turn, .5, BLUE, 1.0, '#fffbe9', .22), V.on([glass(*p) for p in way], RED, 3, .3)]
for p, c in homes:
    q = glass(*p); n = 1+p[0]**2+p[1]**2
    b.append(f'<g opacity="{1 if V.front(q) else .3}">{house(*V.at(*q), c, .46/n**.7, 2)}</g>')
b.append(V.lamp(5))
b += [person('alice', 218, 356, 1.24, 1, 0), person('abel', 606, 330, 1.1, -1), person('bernard', 680, 340, 1.1, -1), cat(560, 344, .8, INK, -1)]
b += ['<g transform="translate(392 366) rotate(84)">', person('oliver', 0, 0, 1.05, 1, 40), '</g>']
save('3-lamp.svg', 760, 400, b, 'A dark room with a ball of painted glass and a tiny lamp on its top. The curved net on the glass throws a straight net with small houses and a red road on the floor. A girl has a finger on the glass, a boy lies on the floor, two old men and a black cat look on, and one shutter is open')

# 4. a cut through the ball
S, X0, Y0, R = 140, 450, 236, 2
P = lambda t: (X0+S*t/(1+t*t), Y0-S*t*t/(1+t*t))
b = [line(X0-S*R, Y0, X0+S*R, Y0, BLUE, 6)]+[arrow(X0+s*S*R, Y0, X0+s*442, Y0, RED, 6, 17) for s in (-1, 1)]
b += [f'<circle cx="{X0}" cy="{Y0-S/2}" r="{S/2}" fill="#eef4f8"/>']+[line(X0, Y0-S, X0+S*t, Y0, GOLD, 2.2) for t in (1, 2, 3, -2)]
arc = lambda a, z, c, w: trail([P(tan(a+(z-a)*i/60)) for i in range(61)], c, w)
e = pi/2-1e-6; f = atan2(R, 1)
b += [arc(-f, f, BLUE, 6), arc(f, e, RED, 6), arc(-e, -f, RED, 6)]
for s in (-1, 1): b += [line(X0+s*S*R, Y0+13, X0+s*S*R, Y0-30, INK, 5), line(X0+s*S*R-9, Y0-20, X0+s*S*R+9, Y0-20, INK, 3)]
b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="#fff" stroke="{INK}" stroke-width="1.8"/>' for t in (0, 1, 2, 3, -2) for x, y in (P(t), (X0+S*t, Y0))]
b += [text(X0+S*t, Y0+36, str(t), 21) for t in (0, 1, 2, 3)]
for t, y, s in ((1, 190, '1/2'), (2, 108, '4/5'), (3, 64, '9/10')): px, py = P(t); b += [trail([(X0-84, y), (X0-S/2-2 if t == 1 else X0-52, py), (px, py)], '#8d8a80', 1.3, 'stroke-dasharray="4 4"'), text(X0-92, y+6, s, 19, INK, 'end')]
b += [f'<circle cx="{X0}" cy="{Y0-S}" r="{r}" fill="#ffd45e" opacity="{o}"/>' for r, o in ((26, .2), (15, .35))]+[f'<circle cx="{X0}" cy="{Y0-S}" r="6.5" fill="#fff" stroke="{GOLD}" stroke-width="3"/>', person('oliver', 118, Y0-2, .74, 1, 25), person('alice', 58, Y0-2, .74, 1, 10)]
save('4-cut.svg', 900, 290, b, 'A circle stands on a line at 0, with a lamp on its top. Rays from the lamp cross the circle at 1/2, 4/5 and 9/10 of its height and meet the line at 1, 2 and 3. A small red arc at the lamp belongs to the two endless red parts of the line outside a fence')

# the still picture of the play
V = View(136, 196, 170, 30); turn = radians(20); d = [turned(0, i/24, -2.15) for i in range(73)]
b = [V.ball(turn, .5, '#7d9cc0', 1.1), V.on([glass(*p) for p in d], RED, 3.6, .35), V.lamp(5)]
x, y = V.at(*glass(*d[-1])); b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{RED}" stroke="#fff" stroke-width="1.6"/>')
X0, Y0, u = 404, 116, 30
b += [f'<clipPath id="plan"><circle cx="{X0}" cy="{Y0}" r="98"/></clipPath><circle cx="{X0}" cy="{Y0}" r="98" fill="{FIELD}"/><g clip-path="url(#plan)">']
for m in range(-4, 5):
    for flip in (0, 1): p = [turned(*((m, w) if flip else (w, m)), turn) for w in (-5, 5)]; b.append(line(X0+u*p[0][0], Y0-u*p[0][1], X0+u*p[1][0], Y0-u*p[1][1], '#7d9cc0', 1.2))
b += ['</g>', f'<circle cx="{X0}" cy="{Y0}" r="98" fill="none" stroke="{INK}" stroke-width="2"/>', trail([(X0+u*p[0], Y0-u*p[1]) for p in d], RED, 3.6), f'<circle cx="{X0}" cy="{Y0}" r="4.5" fill="{INK}"/><circle cx="{X0+u*d[-1][0]:.1f}" cy="{Y0-u*d[-1][1]:.1f}" r="5.5" fill="{RED}" stroke="#fff" stroke-width="1.6"/>']
save('play-still.svg', 540, 220, b, 'On the left a ball of glass with a curved net and a lamp on its top, and a red path that climbs towards the lamp. On the right the ground from above with a straight net and the same path')
assert abs(hypot(*[a-c for a, c in zip(glass(3, 0), (0, 0, 1), strict=True)])-1/sqrt(10)) < 1e-12
