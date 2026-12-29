"""The pictures of A1 10.3. The boards and the mast are the arrows of the tale, drawn in a slanted view."""
from math import atan2, cos, degrees, hypot, sin

from kit import BLUE, GREEN, INK, RED, WOOD, arrow, cat, line, person, save, text

WILLIAM = ('bernard', dict(coat='#b07a3c', hair='#6b4a2e'))
ELEANOR = ('nell', dict(coat='#2b3350', hair='#3a2a22', h=132))
RIGHT, BACK, MAST = (8, 0, 1), (0, 4, 1), (-1, -2, 8)
SPRUCE, FLOOR, IRON = '#d8b071', '#efdcb8', '#5b6470'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" {extra}/>'


def bar(x1, y1, x2, y2, c, w):
    return line(x1, y1, x2, y2, INK, w+3)+line(x1, y1, x2, y2, c, w)


def add(*vs):
    return tuple(map(sum, zip(*vs, strict=True)))


def mul(a, v):
    return tuple(a*x for x in v)


class View:
    """To the right is to the right, to the back is up and to the right, and up is up."""

    def __init__(self, x, y, u):
        self.x, self.y, self.u = x, y, u

    def at(self, p):
        return self.x+self.u*(p[0]+.62*p[1]), self.y-self.u*(p[2]+.42*p[1])

    def seg(self, p, q, c, w=2, extra=''):
        return line(*self.at(p), *self.at(q), c, w, extra)

    def floor(self, a0, a1, b0, b1):
        out = [poly([self.at(add(mul(a, RIGHT), mul(b, BACK))) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))], FLOOR, f'stroke="{INK}" stroke-width="1.5"')]
        k = b0+.5
        while k < b1:
            out.append(self.seg(add(mul(a0, RIGHT), mul(k, BACK)), add(mul(a1, RIGHT), mul(k, BACK)), '#d9c08f', 1.5))
            k += .5
        return out

    def board(self, v, c, w=9):
        return bar(*self.at((0, 0, 0)), *self.at(v), c, w)

    def corner(self, u, v, s=1.1):
        """The iron square: the small corner between two arrows."""
        a, b = (mul(s/sum(t*t for t in w)**.5, w) for w in (u, v))
        (x1, y1), (x2, y2), (x3, y3) = self.at(a), self.at(add(a, b)), self.at(b)
        return f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} L{x3:.1f} {y3:.1f}" fill="none" stroke="{IRON}" stroke-width="4"/>'

    def label(self, p, s, dx=0, dy=0, c=INK):
        x, y = self.at(p)
        return text(x+dx, y+dy, s, 24, c)


# ---- 1: straight for the string, askew for the floor (the stage from the side, the hall on the left)
K, FX, FY = -.25, 420, 300                  # the floor goes up by one in four


def fl(x):
    return FY+K*(x-FX)


b = [rect(0, 0, 760, 430, '#efe3cf')]
b += [poly([(210, fl(210)), (760, fl(760)), (760, 430), (210, 430)], '#d2b07c', f'stroke="{INK}" stroke-width="2"'), rect(0, 404, 212, 26, '#8d6b45', f'stroke="{INK}"')]
b += [rect(60, 330, 10, 74, '#7c2b3a', f'stroke="{INK}"'), rect(60, 362, 60, 12, '#7c2b3a', f'stroke="{INK}"'), rect(110, 370, 8, 34, '#7c2b3a', f'stroke="{INK}"'), person('oliver', 92, 396, .95, 1, 10)]
b += [line(FX, 40, 250, fl(250), '#9a8866', 2.5), line(FX, 40, 700, fl(700), '#9a8866', 2.5), bar(FX, 26, FX, FY, SPRUCE, 14)]
n = (-.25/hypot(1, .25), -1/hypot(1, .25))
b += [line(FX, FY, FX+270*n[0], FY+270*n[1], RED, 3, 'stroke-dasharray="8 7"')]
b += [line(FX+34, 50, FX+34, fl(FX+34)-30, BLUE, 2.5), poly([(FX+27, fl(FX+34)-34), (FX+41, fl(FX+34)-34), (FX+34, fl(FX+34)-14)], BLUE, f'stroke="{INK}"')]
t = (cos(atan2(.25, 1)), sin(atan2(.25, 1)))
c0 = (FX-10, fl(FX-10)-3)
b += [f'<path d="M{c0[0]-92*t[0]:.1f} {c0[1]+92*t[1]:.1f} L{c0[0]:.1f} {c0[1]:.1f} L{c0[0]-92*t[1]:.1f} {c0[1]-92*t[0]:.1f}" fill="none" stroke="{IRON}" stroke-width="8" stroke-linejoin="round"/>']
b += [person(WILLIAM, 276, fl(276), 1, 1, 24), cat(352, fl(352), .7, INK, 1)]
b += [rect(FX+72, fl(FX+92)-44, 44, 44, WOOD, f'stroke="{INK}"'), person('alice', FX+92, fl(FX+92)-44, 1, -1, -16)]
b += [person(ELEANOR, 660, fl(660)-6, .9, -1, 14), rect(636, fl(660)-36, 48, 40, '#7c2b3a', f'stroke="{INK}"')]
save('1-plumb.svg', 760, 430, b, 'The stage from the side. The floor goes up towards the back. A mast hangs exactly like the plumb line beside it. An iron square lies on the floor, and its other arm leans away from the mast')

# ---- 2: one board, and the mast swings like a door
V = View(300, 300, 26)
b = [rect(0, 0, 700, 430, '#f6efdf'), *V.floor(-1, 1.4, -1.2, 1.3)]
for y in (-7, -5.2, -3.6, 0, 1.8, 4):
    s = 8.3/hypot(1, y, 8)
    b += [f'<g opacity=".38">{V.board((-s, y*s, 8*s), SPRUCE, 8)}</g>']
b += [V.board((9.6, 0, 1.2), '#c98f4a'), V.board(MAST, SPRUCE, 11), V.corner(RIGHT, MAST, 1.7), disc(*V.at((0, 0, 0)), 9, IRON, f'stroke="{INK}" stroke-width="2"')]
x1, y1 = V.at((-1, -7, 8.6))
x2, y2 = V.at((-1, 4, 8.4))
b += [f'<path d="M{x1:.0f} {y1+20:.0f} Q {(x1+x2)/2-14:.0f} {y1-86:.0f} {x2+12:.0f} {y2+20:.0f}" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 6"/>', V.label((9.6, 0, 1.2), '1', 22, 8)]
save('2-door.svg', 700, 430, b, 'A sloping floor with one board. Seven masts start at the same foot, one strong and six pale, and all of them are square to the board')

# ---- 3: the jump of Euclid
V = View(190, 420, 30)
crumb, jump = add(RIGHT, BACK), (7, 2, 10)
b = [rect(0, 0, 700, 510, '#f6efdf'), *V.floor(-.45, 1.45, -.55, 1.55)]
b += [arrow(*V.at((0, 0, 0)), *V.at(RIGHT), WOOD, 3, 12), arrow(*V.at(RIGHT), *V.at(crumb), WOOD, 3, 12)]
b += [V.seg(MAST, jump, INK, 2, 'stroke-dasharray="4 7"'), V.seg(crumb, jump, INK, 2, 'stroke-dasharray="4 7"')]
b += [arrow(*V.at((0, 0, 0)), *V.at(MAST), SPRUCE, 9, 24), arrow(*V.at((0, 0, 0)), *V.at(crumb), GREEN, 6, 20), arrow(*V.at((0, 0, 0)), *V.at(jump), BLUE, 6, 20), V.corner(crumb, MAST, 1.3)]
x, y = V.at(crumb)
b += [disc(x+3, y+2, 6, '#b7791f', f'stroke="{INK}"'), disc(*V.at((0, 0, 0)), 8, IRON, f'stroke="{INK}" stroke-width="2"')]
x, y = V.at((5, .2, .7))
b += [f'<g transform="rotate(-8 {x:.0f} {y:.0f})"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="13" ry="8" fill="#6b3f1d" stroke="{INK}"/>{line(x, y-8, x, y+8, INK, 1.5)}{disc(x+14, y, 5, INK)}{"".join(line(x+k, y+7, x+k-3, y+15, INK, 2) for k in (-8, 0, 8))}</g>']
x, y = V.at(jump)
b += [cat(x+34, y-2, 1, INK, 1)]
save('3-jump.svg', 700, 510, b, 'A sloping floor with a mast. A green arrow lies in the floor and ends at a crumb, a beetle walks near it, and a blue arrow goes up to a cat. The blue arrow is the green one and the mast, put together')

# ---- the still picture of the play
V = View(270, 290, 25)
A, B, T = (8, 4, 2), (8, -4, 0), (-3, 4.5, .75)
b = [rect(0, 0, 640, 400, '#f6efdf'), *V.floor(-1, 1.25, -1.35, 1.4)]
for v, s, dx, dy in ((A, 'A', 20, 4), (B, 'B', 20, 10)):
    b += [V.board(v, '#c98f4a'), V.label(v, s, dx, dy)]
b += [f'<g opacity=".6">{V.board(T, GREEN, 8)}</g>', V.label(T, '?', -6, -14)]
tip = (2, 2.5, 8)
b += [V.seg(tip, p, '#9a8866', 2.5) for p in ((-7, -4, -1.9), (9, 3, 1.9), (-5, 5, .6))]
b += [V.board(tip, SPRUCE, 11), disc(*V.at((0, 0, 0)), 9, IRON, f'stroke="{INK}" stroke-width="2"')]
x, y = V.at(tip)
b += [f'<path d="M{x-16:.0f} {y-14:.0f} q -36 -16 -66 6 m4 -15 l-5 17 l17 1" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>']
save('play-still.svg', 640, 400, b, 'A sloping floor with the boards A and B, a third board with a question mark, and a mast on three ropes that leans too far to the right')
assert round(degrees(atan2(.25, 1))) == 14
