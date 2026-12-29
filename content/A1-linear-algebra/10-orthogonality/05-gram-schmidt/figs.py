"""The pictures of A1 10.5. The arms are the arrows of the tale, seen by a camera that stands in front of the ball."""
from math import cos, radians, sin

from kit import BLUE, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

WILLIAM = ('bernard', dict(coat='#b07a3c', hair='#6b4a2e'))
ELEANOR = ('nell', dict(coat='#2b3350', hair='#3a2a22', h=132))
ARTHUR = ('dealer', dict(coat='#80868f', hair='#5d5850', legs='#4a4a55'))
OLD = [(1, 1, 0), (1, 0, 1), (0, 1, 1)]
IRON, FLOOR, WALL, GHOST = '#5b6470', '#d9ccb4', '#efe3cf', '#a9a39a'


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


NEW = [unit(v) for v in ((1, 1, 0), (1, -1, 2), (-1, 1, 1))]


class Cam:
    """az turns the camera to the right, el lifts it. Up in the picture is up in the smithy."""

    def __init__(self, x, y, u, az=10, el=15):
        a, e = radians(az), radians(el)
        self.x, self.y, self.u = x, y, u
        self.right, self.up = (cos(a), sin(a), 0), (-sin(a)*sin(e), cos(a)*sin(e), cos(e))

    def at(self, p):
        return self.x+self.u*dot(p, self.right), self.y-self.u*dot(p, self.up)

    def seg(self, p, q, c, w=2, extra=''):
        return line(*self.at(p), *self.at(q), c, w, extra)

    def bar(self, v, c=IRON, w=12):
        return self.seg((0, 0, 0), v, INK, w+3.5)+self.seg((0, 0, 0), v, c, w)

    def ball(self, r=17):
        return disc(self.x, self.y, r, IRON, f'stroke="{INK}" stroke-width="2.5"')

    def face(self, pts, c, extra=''):
        return poly([self.at(p) for p in pts], c, extra)

    def corner(self, u, v, s=.3, o=(0, 0, 0)):
        a, b = mul(s, unit(u)), mul(s, unit(v))
        q = [self.at(add(o, p)) for p in (a, add(a, b), b)]
        return f'<path d="M{q[0][0]:.1f} {q[0][1]:.1f} L{q[1][0]:.1f} {q[1][1]:.1f} L{q[2][0]:.1f} {q[2][1]:.1f}" fill="none" stroke="{INK}" stroke-width="3"/>'

    def num(self, p, s, dx=0, dy=0, c=INK, size=26):
        x, y = self.at(p)
        return text(x+dx, y+dy, s, size, c)


# ---- 1: the smithy in the morning
b = [rect(0, 0, 780, 460, WALL), rect(0, 350, 780, 110, FLOOR), line(0, 350, 780, 350, INK, 2)]
for k in range(-6, 7):
    b.append(line(410+62*k, 352, 410+105*k, 460, PAPER, 2))
for y in (362, 382, 412):
    b.append(line(0, y, 780, y, PAPER, 2))
b += [poly([(24, 0), (120, 0), (142, 170), (2, 170)], '#8d8478', f'stroke="{INK}" stroke-width="2"'), rect(0, 262, 152, 106, '#8a5a4a', f'stroke="{INK}" stroke-width="2"')]
b += [f'<path d="M22 262 Q30 214 48 232 Q56 184 74 220 Q92 180 100 226 Q124 206 128 262 Z" fill="#e8772e" stroke="{RED}" stroke-width="2"/>', '<path d="M50 262 Q58 226 74 244 Q90 220 104 262 Z" fill="#f6c945"/>']
b += [poly([(152, 292), (178, 296), (232, 268), (232, 330), (178, 304), (152, 306)], '#8a5a2b', f'stroke="{INK}" stroke-width="2"'), line(232, 280, 262, 268, WOOD, 6), person(ARTHUR, 284, 388, 1.05, -1, -4)]
C = Cam(408, 246, 118)
b += [rect(396, 262, 24, 140, '#6b5b4a', f'stroke="{INK}" stroke-width="2"'), rect(376, 398, 64, 12, '#6b5b4a', f'stroke="{INK}" stroke-width="2"'), rect(388, 254, 40, 18, '#4a4a55', f'stroke="{INK}" stroke-width="2"')]
b += [C.bar(v) for v in reversed(OLD)]+[C.ball()]
b += [C.num(OLD[0], '1', 24, 12), C.num(OLD[1], '2', 20, -4), C.num(OLD[2], '3', 2, -16)]
b += [person(WILLIAM, 345, 420, 1.05, 1, 20), rect(626, 116, 8, 300, WOOD, f'stroke="{INK}" stroke-width="1.5"')]
b += [line(622, y, 638, y, INK, 2.5) for y in (140, 199, 258, 317, 376)]
b += [person('edmund', 594, 418, 1.02, 1, 12), person('alice', 500, 432, 1.02, -1, 40), cat(462, 446, .7, INK, 1)]
b += [rect(676, 372, 84, 44, '#4a4038', f'stroke="{INK}" stroke-width="2"'), person(ELEANOR, 716, 410, .95, -1, 10)]
b += [poly([(664, 282), (706, 290), (706, 362), (664, 354)], PAPER, f'stroke="{INK}" stroke-width="2"'), poly([(706, 290), (744, 282), (744, 354), (706, 362)], PAPER, f'stroke="{INK}" stroke-width="2"')]
b += [line(670, y, 700, y+6, GHOST, 2.5) for y in (296, 306, 316, 326, 336)]+[line(712, y+6, 738, y, GHOST, 2.5) for y in (296, 306, 316, 326, 336)]
save('1-smithy.svg', 780, 460, b, 'A smithy with a fire. In the middle an iron ball in a vice, and from it three iron arms with the numbers 1, 2 and 3 stick out close together. A man works the bellows, and a woman reads a large newspaper')

# ---- 2: what each arm loses
b = [rect(0, 0, 780, 380, '#f6efdf'), line(372, 20, 372, 360, INK, 1.5, 'stroke-dasharray="3 6"')]
C = Cam(50, 300, 205)
half, own = (.5, .5, 0), (.5, -.5, 1)
b += [C.bar(OLD[0]), C.seg(OLD[1], half, INK, 2.5, 'stroke-dasharray="7 6"'), arrow(*C.at((0, 0, 0)), *C.at(half), RED, 6, 16), arrow(*C.at((0, 0, 0)), *C.at(OLD[1]), GHOST, 7, 18)]
b += [arrow(*C.at(half), *C.at(OLD[1]), GREEN, 3, 13), arrow(*C.at((0, 0, 0)), *C.at(own), GREEN, 7, 19), C.corner(ONE := OLD[0], own, .2), C.ball(13)]
b += [C.num(OLD[0], '1', 16, 22), C.num(OLD[1], '2', 20, 0), C.num(own, '2', -4, -14, GREEN)]
C = Cam(545, 310, 180)
two, six = (1, -1, 2), (1/6, -1/6, 1/3)
sh = add(half, six)
own = (-2/3, 2/3, 2/3)
b += [C.face([mul(-.25, add(ONE, own2 := unit(two))), add(mul(1.05, ONE), mul(-.25, own2)), add(mul(1.05, ONE), mul(.95, own2)), add(mul(-.25, ONE), mul(.95, own2))], '#d8dfe4', f'stroke="{GHOST}" stroke-width="1.5"')]
b += [C.bar(ONE), C.bar(mul(.42, two)), C.seg(OLD[2], sh, INK, 2.5, 'stroke-dasharray="7 6"')]
b += [arrow(*C.at((0, 0, 0)), *C.at(half), RED, 6, 16), arrow(*C.at(half), *C.at(sh), RED, 6, 14), arrow(*C.at((0, 0, 0)), *C.at(OLD[2]), GHOST, 7, 18)]
b += [arrow(*C.at((0, 0, 0)), *C.at(own), GREEN, 7, 19), C.corner(ONE, own, .2), C.corner(two, own, .2), C.ball(13)]
b += [C.num(ONE, '1', 16, 22), C.num(mul(.42, two), '2', 22, -4), C.num(OLD[2], '3', 6, -14), C.num(own, '3', -14, -10, GREEN)]
save('2-shadows.svg', 780, 380, b, 'Two drawings of the ball with its arms. On the left a grey arrow 2 has a red shadow on the arm 1, and a green arrow 2 is square to the arm 1. On the right a grey arrow 3 has a red shadow in the plane of the arms 1 and 2, and a green arrow 3 is square to both')

# ---- 3: ready
C = Cam(350, 345, 280)
b = [rect(0, 0, 760, 400, '#f6efdf')]
b += [C.seg((0, 0, 0), unit(v), GHOST, 5, 'stroke-dasharray="10 8"') for v in OLD[1:]]
for i, j, s, c in ((0, 2, .42, '#e6c98a'), (0, 1, .42, '#a9cbe0'), (1, 2, .42, '#b3d3a8')):
    b.append(C.face([(0, 0, 0), mul(s, NEW[i]), add(mul(s, NEW[i]), mul(s, NEW[j])), mul(s, NEW[j])], c, f'stroke="{INK}" stroke-width="2.5" opacity=".85"'))
b += [C.bar(v, IRON, 16) for v in NEW]+[C.ball(24)]
b += [C.num(NEW[0], '1', 26, 8, INK, 30), C.num(NEW[1], '2', 16, -16, INK, 30), C.num(NEW[2], '3', -16, -14, INK, 30)]
b += [person(WILLIAM, 690, 386, 1.15, -1, 24), person('alice', 80, 386, 1.15, 1, 48), cat(150, 388, .8, INK, 1)]
save('3-ready.svg', 760, 400, b, 'The iron ball with three straight arms. Between each two of them lies a small square. Dashed grey lines show where the second and the third arm had been')

# ---- the still picture of the play
C = Cam(250, 350, 290)
b = [rect(0, 0, 640, 420, '#f6efdf')]
b += [C.bar(NEW[0], '#7aa0b8', 13), C.bar(unit(OLD[2]), '#c9a13b', 13), C.bar(NEW[1], '#e8772e', 13)]
b += [C.seg((0, 0, 0), unit(OLD[1]), GHOST, 5, 'stroke-dasharray="10 8"'), C.corner(NEW[0], NEW[1], .2), C.ball(19)]
b += [C.num(NEW[0], '1', 22, 8), C.num(NEW[1], '2', 8, -16), C.num(unit(OLD[2]), '3', 6, -16)]
x, y = C.at(mul(.8, unit(OLD[1])))
b += [arrow(x-8, y+2, x-74, y-42, BLUE, 4, 14)]
save('play-still.svg', 640, 420, b, 'An iron ball with three arms. The second arm glows and has moved away from a dashed line, and now it is square to the first one')
