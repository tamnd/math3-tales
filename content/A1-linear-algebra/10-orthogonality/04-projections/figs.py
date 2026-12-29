"""The pictures of A1 10.4. The roof, the beams and the ladder are the arrows of the tale, seen by a camera that stands beside the roof."""
from math import cos, pi, radians, sin

from kit import BLUE, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

WILLIAM = ('bernard', dict(coat='#b07a3c', hair='#6b4a2e'))
ROSAMUND = ('clara', dict(coat='#2f5fa8', hair='#f2f0ea', h=130))
ONE, TWO, END, NEAR, OLIVER, BELOW = (1, 1, 0), (0, 1, 1), (2, 2, 3), (1, 3, 2), (2, 4.5, 2.5), (2, 2, 0)
ROOF, STONE, RUNG, BEAM = '#d99a78', '#cfc8ba', '#8d6b45', '#6b3f22'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" {extra}/>'


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def add(*vs):
    return tuple(map(sum, zip(*vs, strict=True)))


def mul(a, v):
    return tuple(a*x for x in v)


def unit(v):
    return mul(dot(v, v)**-.5, v)


def cross(u, v):
    return u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]


N = unit((1, -1, 1))


class Cam:
    """The camera looks along the first beam, a little from above the roof. Up in the picture is up in the world."""

    def __init__(self, x, y, u, lift=32):
        d = add(mul(cos(radians(lift)), unit(ONE)), mul(sin(radians(lift)), N))
        up = unit(add((0, 0, 1), mul(-d[2], d)))
        self.x, self.y, self.u, self.right, self.up = x, y, u, cross(up, d), up

    def at(self, p):
        return self.x+self.u*dot(p, self.right), self.y-self.u*dot(p, self.up)

    def on(self, a, b, h=0):
        """The place with a steps along the first beam and b along the second, h above the roof."""
        return self.at(add(mul(a, ONE), mul(b, TWO), mul(h, N)))

    def seg(self, p, q, c, w=2, extra=''):
        return line(*self.at(p), *self.at(q), c, w, extra)

    def roof(self, a0, a1, b0, b1, c=ROOF):
        out = [poly([self.on(*p) for p in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))], c, f'stroke="{INK}" stroke-width="2"')]
        for k in range(round(2*b0)+1, round(2*b1)):
            out.append(line(*self.on(a0, k/2), *self.on(a1, k/2), '#b97c5c', 1.2))
        return out

    def beams(self, a, b):
        out = [arrow(*self.on(0, 0), *self.on(a, 0), BEAM, 6, 17), arrow(*self.on(0, 0), *self.on(0, b), BEAM, 6, 17)]
        out += [disc(*self.on(k, 0), 5, PAPER, f'stroke="{INK}" stroke-width="2"') for k in range(1, int(a)+1)]
        out += [disc(*self.on(0, k), 5, PAPER, f'stroke="{INK}" stroke-width="2"') for k in range(1, int(b)+1)]
        return [*out, disc(*self.on(0, 0), 7, INK)]

    def corner(self, p, u, v, s=.3):
        a, b = mul(s, unit(u)), mul(s, unit(v))
        q = [self.at(add(p, w)) for w in (a, add(a, b), b)]
        return f'<path d="M{q[0][0]:.1f} {q[0][1]:.1f} L{q[1][0]:.1f} {q[1][1]:.1f} L{q[2][0]:.1f} {q[2][1]:.1f}" fill="none" stroke="{INK}" stroke-width="2.5"/>'


def clock(x, y, r, hour, minute):
    m, h = 2*pi*minute/60, 2*pi*(hour+minute/60)/12
    return ''.join([disc(x, y, r, PAPER, f'stroke="{INK}" stroke-width="3"'), line(x, y, x+.78*r*sin(m), y-.78*r*cos(m), INK, 2.5), line(x, y, x+.5*r*sin(h), y-.5*r*cos(h), INK, 4.5)])


def ladder(x1, y1, x2, y2, w=9, n=7):
    d = ((x2-x1)**2+(y2-y1)**2)**.5
    ux, uy = (x2-x1)/d, (y2-y1)/d
    px, py = -uy*w, ux*w
    out = [line(x1+s*px, y1+s*py, x2+s*px, y2+s*py, c, t) for c, t in ((INK, 7), (RUNG, 4)) for s in (-1, 1)]
    for k in range(1, n+1):
        x, y = x1+(x2-x1)*k/(n+1), y1+(y2-y1)*k/(n+1)
        out.append(line(x-px, y-py, x+px, y+py, RUNG, 4))
    return ''.join(out)


# ---- 1: the tower, the plank and the ladder that hangs in the air (cut square through the roof, one metre is 72)
M, EX, EY = 72, 330, 150
S = 2**.5                                        # the roof goes up by the root of two for each step to the left
rf = lambda x: EY+3*M-S*(EX-x)                    # three metres below the end of the plank
b = [rect(0, 0, 760, 470, '#dfeaf0')]
b += [poly([(200, rf(200)), (470, rf(470)), (470, 470), (60, 470), (60, 330)], '#efe3cf', f'stroke="{INK}" stroke-width="2"')]
b += [line(200, rf(200), 470, rf(470), INK, 15), line(200, rf(200), 470, rf(470), ROOF, 11)]
b += [line(200, rf(200)+2, 60, 330, INK, 15), line(200, rf(200)+2, 60, 330, ROOF, 11)]
b += [line(232, rf(232), 252, rf(252), '#2f2a26', 13)]
b += [rect(560, -5, 170, 480, STONE, f'stroke="{INK}" stroke-width="2.5"'), rect(552, 44, 96, 122, '#4a4a55', f'stroke="{INK}" stroke-width="2"')]
b += [person(ROSAMUND, 612, 160, .98, -1, 10), rect(330, 150, 306, 11, WOOD, f'stroke="{INK}" stroke-width="2"')]
b += [person(WILLIAM, 500, 150, .95, -1, -8), person('oliver', 392, 150, .9, -1, -24), cat(448, 150, .6, INK, -1)]
b += [line(EX, 154, EX, 166, '#9a8866', 3), ladder(EX, 162, EX, 162+1.8*M, 9, 6)]
b += [line(EX, 162+1.8*M+6, EX, rf(EX)-12, RED, 3, 'stroke-dasharray="7 6"')]
b = [f'<g transform="translate(760 0) scale(-1 1)">{"".join(b)}</g>', clock(66, 44, 34, 8, 0), text(760-EX-26, 345, '?', 30, RED)]
save('1-tower.svg', 760, 470, b, 'A steep roof with a hole near the top, and a tower beside it. A plank comes out of the window of the tower, and a boy and a man with a beard stand on it. A short ladder hangs straight down from the end of the plank and does not reach the roof')

# ---- 2: three places on the roof
C = Cam(170, 400, 92)
b = [rect(0, 0, 760, 560, '#dfeaf0'), *C.roof(-.5, 3.1, -.45, 3.35), *C.beams(2.6, 3)]
for p, c in ((BELOW, RED), (OLIVER, RED)):
    b += [C.seg(END, p, c, 3.5, 'stroke-dasharray="9 7"'), disc(*C.at(p), 9, c, f'stroke="{INK}" stroke-width="2"')]
b += [ladder(*C.at(END), *C.at(NEAR), 8, 6), C.corner(NEAR, N, ONE), C.corner(NEAR, N, mul(-1, TWO))]
b += [disc(*C.at(NEAR), 9, GREEN, f'stroke="{INK}" stroke-width="2"'), disc(*C.at(END), 9, INK)]
for p, s, dx, dy in ((BELOW, '1', 26, 4), (OLIVER, '2', 4, -18), (NEAR, '3', 6, 34)):
    b += [text(C.at(p)[0]+dx, C.at(p)[1]+dy, s, 26, INK)]
save('2-places.svg', 760, 560, b, 'A steep roof with two beams that start at one corner. From a point in the air go two dashed lines to the places 1 and 2, and a short ladder to the place 3. Only the ladder has right angles at its foot')

# ---- 3: the nails lose their shadows
b = [rect(0, 0, 780, 400, '#f6efdf')]
for x0, sun in ((90, (.1, -1, .2)), (480, (1, -1, 1))):
    C = Cam(x0, 300, 62)
    b += [*C.roof(-.4, 2.6, -.4, 3.2)]
    s = mul(-1/dot(sun, (1, -1, 1)), sun)                 # one unit of height throws this
    throw = lambda p, s=s: add(p, mul(dot(p, (1, -1, 1)), s))
    for i in range(3):
        for j in range(4):
            q = add(mul(i+.1, ONE), mul(j-.1, TWO))
            top = add(q, mul(.36, N))
            b += [C.seg(q, throw(top), '#4b2f22', 5), C.seg(q, top, '#5b6470', 4), disc(*C.at(top), 3.5, '#5b6470', f'stroke="{INK}"')]
    root = (3.3, 2, 3)
    b += [C.seg(throw(END), throw((2.75, 2, 3)), '#4b2f22', 11, 'opacity=".75"'), C.seg(END, root, INK, 11), C.seg(END, root, WOOD, 7)]
    b += [C.seg(END, throw(END), RED if sun[2] < 1 else GREEN, 3, 'stroke-dasharray="7 6"'), disc(*C.at(throw(END)), 8, RED if sun[2] < 1 else GREEN, f'stroke="{INK}" stroke-width="2"')]
b += [line(390, 20, 390, 385, INK, 1.5, 'stroke-dasharray="3 6"')]
b += [clock(44, 48, 28, 8, 0), clock(436, 48, 28, 9, 50)]
save('3-nails.svg', 780, 400, b, 'The same roof twice. On the left each nail throws a shadow, and the shadow of the end of the plank lies far away. On the right the nails have no shadow, and the shadow of the end of the plank lies at the nearest place')

# ---- the still picture of the play
C = Cam(130, 312, 82)
b = [rect(0, 0, 640, 440, '#dfeaf0'), *C.roof(-.4, 2.7, -.4, 3.2), *C.beams(2.3, 2.8)]
foot = add(mul(2, ONE), mul(1.5, TWO))
b += [C.seg(END, foot, RED, 3.5, 'stroke-dasharray="9 7"'), ladder(*C.at(END), *C.at(add(END, mul(1.8, unit(add(foot, mul(-1, END)))))), 8, 6)]
b += [disc(*C.at(foot), 10, RED, f'stroke="{INK}" stroke-width="2"'), disc(*C.at(END), 9, INK)]
x, y = C.at(foot)
b += [arrow(x-16, y-4, x-58, y-22, BLUE, 4, 13), arrow(x-4, y-16, x+18, y-54, BLUE, 4, 13)]
save('play-still.svg', 640, 440, b, 'A steep roof with two beams. A ladder hangs from a point in the air towards a red place on the roof and is too short. Two blue arrows show that the place can move')
