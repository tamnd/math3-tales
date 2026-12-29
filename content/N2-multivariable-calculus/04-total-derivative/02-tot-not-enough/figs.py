"""The pictures of N2 4.2. The two models are those of sums.py."""
from math import cos, hypot, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, save, text

FROST = '#c3c8cc'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def sevlumma(x, y, s=1.0, look=1, arm=(30, -52)):
    """The mapmaker: small, frost in her hair, and a roll of paper on her back like a quiver."""
    back = f'<g transform="translate(-13 -48) rotate(-24)"><rect x="-7" y="-52" width="14" height="74" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.3"/><ellipse cx="0" cy="-52" rx="7" ry="3" fill="{SOFT}" stroke="{INK}"/></g>'
    hair = f'<path d="M-14 7 C-22 -8 -12 -20 0 -18 C10 -20 16 -12 14 -6 C6 -8 -4 -9 -9 -6 C-9 2 -10 6 -14 7 Z" fill="{FROST}"/><circle cx="-13" cy="-12" r="8" fill="{FROST}"/>'
    hair += ''.join(f'<circle cx="{a}" cy="{b}" r="1.5" fill="#fff"/>' for a, b in ((-15, -15), (-10, -9), (-3, -14), (4, -14), (9, -11), (-12, 1))) + f'<path d="M4 6 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    front = f'<path d="M-12 -70 H11" stroke="{RED}" stroke-width="7" stroke-linecap="round"/><path d="M-10 -68 L-14 -46" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return folk(x, y, s, look, 106, 13, '#2f6b63', arm, hair, back, front)




AIR, STONE, WALL = '#f1e7d3', '#b7b0a2', '#d8cfbd'
def bold(x, y, s, size=18, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def note(x, y, s, size=16, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor)
def first(x, y): return 0 if x == y == 0 else 20*x*y/(x*x+y*y)
def second(x, y): return 0 if x == y == 0 else x*x*y/(x*x+y*y)


def mix(a, b, t):
    u, v = (tuple(int(c[i:i+2], 16) for i in (1, 3, 5)) for c in (a, b))
    return '#'+''.join(f'{round(p+(q-p)*t+1e-6):02x}' for p, q in zip(u, v, strict=True))


class Model:
    """A round model of the radius 50, seen from the south and from above: east is to the right, north to the back."""
    def __init__(self, f, cx, cy, s, tilt=.5, up=1.0, base=-24, light=1.0):
        self.f, self.cx, self.cy, self.s, self.tilt, self.up, self.base, self.light = f, cx, cy, s, tilt, up, base, light

    def P(self, x, y, z=None):
        z = self.f(x, y) if z is None else z
        return self.cx+self.s*(x+.22*y)+1e-6, self.cy-self.s*(self.tilt*y+self.up*z)+1e-6   # so that a tie is rounded in the same way on each computer

    def ray(self, d, r=50, z=None): return self.P(r*cos(d*pi/180), r*sin(d*pi/180), z)

    def poly(self, pts, fill, stroke=None, w=.7):
        return '<path d="M'+' L'.join('{:.1f} {:.1f}'.format(*p) for p in pts)+f' Z" fill="{fill}" stroke="{stroke or fill}" stroke-width="{w}" stroke-linejoin="round"/>'

    def draw(self, da=5, radii=(0, 2, 5, 10, 18, 28, 39, 50)):
        out = []
        for a in range(0, 360, da):
            for r0, r1 in zip(radii, radii[1:], strict=False):
                c = [(r*cos(d*pi/180), r*sin(d*pi/180)) for r, d in ((r0, a), (r1, a), (r1, a+da), (r0, a+da))]
                if r0 == 0: z = [self.f(*c[1]), self.f(*c[1]), self.f(*c[2]), self.f(*c[2])] if self.f is first else [0, self.f(*c[1]), self.f(*c[2]), 0]
                else: z = [self.f(*q) for q in c]
                m = (a+da/2)*pi/180; rm = (r0+r1)/2 or 1
                turn = (z[2]-z[1])/(r1*da*pi/180)                       # how fast it climbs across the way
                along = (z[1]-z[0])/(r1-r0)
                gx, gy = along*cos(m)-turn*sin(m), along*sin(m)+turn*cos(m)
                n = (.45*-gx+.35*gy+1)/hypot(gx, gy, 1)/1.15             # the light comes from the upper left
                t = min(1, max(0, 1-n)*self.light)
                out.append((round(-rm*sin(m), 6), self.poly([self.P(*q, h) for q, h in zip(c, z, strict=True)], mix('#ffffff', '#8f8878', t*.95))))
        for a in range(180, 360, da):                                   # the outer wall
            t = abs(a+da/2-250)/110
            out.append((60, self.poly([self.ray(a), self.ray(a+da), self.ray(a+da, 50, self.base), self.ray(a, 50, self.base)], mix('#e6dfcf', '#b5ac99', min(1, t)))))
        return ''.join(s for _, s in sorted(out, key=lambda p: p[0]))

    def way(self, d, c, w=4, r0=1.5, r1=50, extra=''): return '<path d="M'+' L'.join('{:.1f} {:.1f}'.format(*self.P(r*cos(d*pi/180), r*sin(d*pi/180))) for r in [r0+(r1-r0)*i/20 for i in range(21)])+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
    def edge(self, c=STONE, w=2): return self.poly([self.ray(d) for d in range(0, 360, 3)], 'none', c, w)


def hotel(x, y, s=1.0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-17" y="-22" width="34" height="22" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-22 -22 L0 -38 L22 -22 Z" fill="{RED}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/><rect x="8" y="-40" width="5" height="10" fill="{RED}" stroke="{INK}"/><rect x="-4" y="-12" width="8" height="12" fill="{WOOD}"/><rect x="-13" y="-16" width="6" height="6" fill="#cfe3ee"/><rect x="7" y="-16" width="6" height="6" fill="#cfe3ee"/></g>'
def wool(x, y, r): return ''.join(f'<circle cx="{x+r*a:.1f}" cy="{y+r*b:.1f}" r="{r*c:.1f}" fill="#fffdf4" stroke="#cfc6b2" stroke-width="1.6"/>' for a, b, c in ((-1.5, 0, .7), (1.5, 0, .7), (-.8, -.35, .8), (.8, -.35, .8), (0, -.5, .9), (-.4, .1, .7), (.5, .1, .7)))


# ---- 1: the way of the first guest
M = Model(first, 320, 236, 4.6, tilt=.52, up=1.75, base=-17)
b = [f'<rect width="800" height="500" fill="{AIR}"/>', f'<path d="M0 372 H800 V500 H0 Z" fill="{WALL}"/>', M.draw()]
b += [M.way(0, RED, 3.5), M.way(180, RED, 3.5), M.way(90, BLUE, 3.5), M.way(270, BLUE, 3.5)]
q = [M.P(r*cos(pi/4), r*sin(pi/4)) for r in (44, 5)]; u = [M.P(r*cos(-pi/4), r*sin(-pi/4)) for r in (5, 50)]
b += [''.join(line(*M.P(r*cos(pi/4), r*sin(pi/4)), *M.P((r-3)*cos(pi/4), (r-3)*sin(pi/4)), INK, 3) for r in range(40, 6, -6))]
b += [arrow(*q[1], *u[0], INK, 3, 12), ''.join(line(*M.P(r*cos(-pi/4), r*sin(-pi/4)), *M.P((r+3)*cos(-pi/4), (r+3)*sin(-pi/4)), INK, 3) for r in range(10, 48, 6))]
b += [cat(q[0][0]+12, q[0][1]+2, .95, look=-1)]
x, y = 670, 452
b += [wool(x, y-34, 40), f'<path d="M{x-14} {y-86} l-3 -20 l13 9 h12 l13 -9 l-3 20 Z" fill="{INK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>', hotel(x+2, y-52, 1.15)]
b += [f'<path d="M{x-80} {y-32} H{x+80} L{x+74} {y+36} H{x-74} Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', line(x-78, y-6, x+78, y-6, INK, 1.4), f'<path d="M{u[1][0]+10:.0f} {u[1][1]+4:.0f} Q{x-70} {y-150} {x-34} {y-96}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/>']
save('1-fall.svg', 800, 500, b, 'A round white model with two humps and two pits. A cat stands on the hump at the back right. A dashed way goes level to the middle, falls there, and leaves through the pit at the front right into a crate of wool, where two ears and a small hotel look out')

# ---- 2: the winding stair
S = Model(first, 170, 238, 9.6, tilt=.26, up=1.15, base=0)
b = [f'<rect width="760" height="470" fill="{PAPER}"/>']
pole = (170, 238)
b += [f'<rect x="{pole[0]-5}" y="60" width="10" height="356" rx="4" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><path d="M{pole[0]-5} 60 L{pole[0]} 40 L{pole[0]+5} 60 Z" fill="{SOFT}" stroke="{INK}"/>']
for d in range(45, -46, -15):
    a0, a1 = d+6, d-6; z = 10*sin(2*d*pi/180)
    p = [S.P(r*cos(a*pi/180), r*sin(a*pi/180), z) for r, a in ((.6, a0), (42, a0), (42, a1), (.6, a1))]
    col = RED if d == 0 else mix('#ffffff', '#cdbf9f', (45-d)/110+.15)
    b += [S.poly([p[3], p[2], (p[2][0], p[2][1]+11), (p[3][0], p[3][1]+11)], mix(col, INK, .25), INK, 1), S.poly(p, col, INK, 1.4)]
    v = f'{z:+.0f}'.replace('-', '−') if abs(z) > .1 else '0'
    e = S.P(42*cos(d*pi/180), 42*sin(d*pi/180), z)
    if d % 45 == 0 or abs(d) in (15,): b += [bold(e[0]+20, e[1]+8, v+' cm', 19, RED if d == 0 else INK, 'start')]
save('2-stair.svg', 760, 470, b, 'Seven level steps go out from one upright pencil, one above the other like a winding stair, from ten centimetres below to ten centimetres above. The step in the middle is red')

# ---- 3: what was measured
c, R = (240, 220), 168
b = [f'<rect width="760" height="440" fill="{PAPER}"/>', f'<circle cx="{c[0]}" cy="{c[1]}" r="{R}" fill="#efeae0"/>']
b += [line(*c, c[0]+R*cos(d*pi/180), c[1]-R*sin(d*pi/180), '#bdb5a5', 1.6, 'stroke-dasharray="4 6"') for d in range(0, 360, 15) if d % 90]
b += [f'<circle cx="{c[0]}" cy="{c[1]}" r="{R}" fill="none" stroke="{INK}" stroke-width="7"/>', line(c[0]-R, c[1], c[0]+R, c[1], RED, 7), line(c[0], c[1]-R, c[0], c[1]+R, BLUE, 7)]
for d, s in ((45, '+10'), (135, '−10'), (225, '+10'), (315, '−10')): b += [f'<circle cx="{c[0]+110*cos(d*pi/180):.0f}" cy="{c[1]-110*sin(d*pi/180):.0f}" r="27" fill="{PAPER}"/>', bold(c[0]+110*cos(d*pi/180), c[1]-110*sin(d*pi/180)+7, s, 21, GREEN if s[0] == '+' else RED)]
b += [bold(c[0]+R+16, c[1]+6, 'E', 18, INK, 'start'), bold(c[0], c[1]-R-12, 'N', 18), hotel(c[0], c[1]+14, .9)]
b += [line(480, 130, 540, 130, INK, 7), line(480, 160, 540, 160, RED, 7), line(480, 190, 540, 190, BLUE, 7), note(556, 166, 'measured', 19, INK, 'start'), line(480, 260, 540, 260, '#a59c8a', 2.4, 'stroke-dasharray="4 6"'), note(556, 266, 'filled in', 19, INK, 'start')]
save('3-measured.svg', 760, 440, b, 'The model from above. The edge and two crossing strings are drawn thick, because they were measured. All other ways to the middle are thin and dashed')

# ---- 4: the second model
M = Model(second, 330, 236, 5.2, tilt=.55, up=.95, base=-24, light=1.5)
b = [f'<rect width="800" height="500" fill="{AIR}"/>', M.draw(), M.edge()]
b += [M.way(0, RED, 5), M.way(180, RED, 5), M.way(90, BLUE, 5), M.way(270, BLUE, 5), M.way(45, GREEN, 6)]
x, y = M.ray(0); b += [bold(x+14, y+7, 'east  0', 20, RED, 'start')]
x, y = M.ray(90); b += [bold(x, y-16, 'north  0', 20, BLUE)]
x, y = M.ray(45); b += [bold(x+14, y+2, 'northeast  +0.35', 20, GREEN, 'start')]
b += [cat(*M.P(-27, 27), .8, look=1)]
save('4-second.svg', 800, 500, b, 'A smoother round model without a cliff. The red string to the east and the blue string to the north are level, and a green string to the northeast climbs')

# ---- the play
M = Model(first, 128, 118, 2.05, tilt=.55, up=1.6, base=-17)
b = [f'<rect width="418" height="230" fill="{AIR}"/>', M.draw(da=10, radii=(0, 3, 10, 24, 38, 50)), M.way(0, RED, 2.4), M.way(180, RED, 2.4), M.way(90, BLUE, 2.4), M.way(270, BLUE, 2.4), cat(*M.P(24, 24), .5, look=-1)]
b += [line(330, 40, 330, 200, GOLD, 7), line(300, 118, 392, 118, RED, 3), f'<rect x="336" y="64" width="50" height="8" fill="#fff" stroke="{INK}"/>', cat(362, 64, .5, look=-1), bold(300, 82, '?', 30)]
save('play-still.svg', 418, 230, b, 'A cat goes along the plaster model towards the middle, and beside it one sees how high the cat stands on a pencil')
