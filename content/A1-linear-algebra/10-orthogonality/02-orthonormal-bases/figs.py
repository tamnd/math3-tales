"""The pictures of A1 10.2. The strips, the steps and the shadows are drawn from the numbers of the tale."""
from math import cos, hypot, pi, sin

from kit import BLUE, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

WILLIAM = ('bernard', dict(coat='#b07a3c', hair='#6b4a2e'))
FAST, SLIPPED, MENDED = (.6, .8), (1, 0), (.8, -.6)
BRASS = '#d9a92e'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


class Plan:
    """The stage from above: the nail is at (x, y) of the picture, and one metre is u wide."""

    def __init__(self, x, y, u):
        self.x, self.y, self.u = x, y, u

    def at(self, p):
        return self.x+self.u*p[0], self.y-self.u*p[1]

    def seg(self, p, q, c, w=2, extra=''):
        return line(*self.at(p), *self.at(q), c, w, extra)

    def strip(self, d, a, b, c=BRASS):
        """A strip in the direction d from a to b metres, with a notch at each metre."""
        out = [self.seg((a*d[0], a*d[1]), (b*d[0], b*d[1]), INK, 13), self.seg((a*d[0], a*d[1]), (b*d[0], b*d[1]), c, 10)]
        for k in range(1, int(b)+1):
            x, y = self.at((k*d[0], k*d[1]))
            out.append(line(x+d[1]*6, y+d[0]*6, x-d[1]*6, y-d[0]*6, INK, 2.5))
        return out

    def dot(self, p, r, c, extra=''):
        return disc(*self.at(p), r, c, extra)

    def cross(self, p, c=RED, s=9):
        x, y = self.at(p)
        return line(x-s, y-s, x+s, y+s, c, 5)+line(x-s, y+s, x+s, y-s, c, 5)

    def label(self, p, s, dx=0, dy=0, size=22, c=INK):
        x, y = self.at(p)
        return text(x+dx, y+dy, s, size, c)


def mix(a, u, b, v):
    return a*u[0]+b*v[0], a*u[1]+b*v[1]


def boards(w, h, step=44):
    return [rect(0, 0, w, h, '#ead6b2')]+[line(0, y, w, y, '#d3b98c', 1.5) for y in range(step, h, step)]


NAIL = f'stroke="{INK}" stroke-width="2.5"'
STOOL = f'stroke="{PAPER}" stroke-width="3"'

# ---- 1: the cable is too short (a scene on the stage)
b = [rect(0, 0, 760, 390, '#efe3cf'), f'<path d="M0 0 H92 C70 90 74 170 46 236 H0 Z M760 0 H668 C690 90 686 170 714 236 H760 Z" fill="#9b2f3f" stroke="{INK}"/>']
b += [f'<path d="M0 236 H760 V390 H0 Z" fill="#d2b07c" stroke="{INK}"/>', *(line(380+(x-380)*.8, 236, x, 390, '#b38f5a', 1.5) for x in range(-60, 860, 92))]
nail = (150, 356)
f3 = (nail[0]+3*92, nail[1])
s4 = (f3[0]+4*40, f3[1]-4*25)
b += [line(*nail, 600, 356, INK, 12), line(*nail, 600, 356, BRASS, 9), line(*nail, nail[0]+4.4*40, nail[1]-4.4*25, INK, 11), line(*nail, nail[0]+4.4*40, nail[1]-4.4*25, BRASS, 8)]
b += [line(nail[0]+k*92, 350, nail[0]+k*92, 362, INK, 2.5) for k in range(1, 5)]+[line(nail[0]+k*40, nail[1]-k*25-6, nail[0]+k*40, nail[1]-k*25+6, INK, 2.5) for k in range(1, 5)]
b += [line(*f3, *s4, WOOD, 3, 'stroke-dasharray="3 8"'), line(s4[0]-11, s4[1]-7, s4[0]+11, s4[1]+7, '#fff', 6), line(s4[0]-11, s4[1]+7, s4[0]+11, s4[1]-7, '#fff', 6)]
end = (nail[0]+(s4[0]-nail[0])*.80, nail[1]+(s4[1]-nail[1])*.80-32)
b += [person('oliver', end[0]-34, 330, 1.0, 1, -4), f'<path d="M{nail[0]} {nail[1]} C220 300 380 330 {end[0]+9:.0f} 257" fill="none" stroke="{BLUE}" stroke-width="5"/>']
b += [disc(*nail, 9, BRASS, NAIL), person('alice', 330, 262, .8, 1, 8), person(WILLIAM, 650, 330, 1.0, -1, 20), person('clara', 88, 340, 1.0, 1, 14), cat(700, 262, .8, INK, -1)]
save('1-short.svg', 760, 390, b, 'A stage with two strips of brass that start at a nail. A chalk cross is on the boards. A boy holds the end of a blue cable, and it does not reach the cross')

# ---- 2: the cable is the judge
P = Plan(330, 300, 48)
b = boards(660, 480)
b += [f'<circle cx="330" cy="300" r="{5*48}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="4 9"/>']
pts = []
for k in range(41):
    a = -k/40*pi
    d = (cos(a*.2048), sin(a*.2048))      # from 0 to −36.87 degrees
    pts.append(P.at(mix(3, d, 4, FAST)))
b += [f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 7"/>']
b += P.strip(FAST, 0, 4.5)
b += [f'<g opacity=".4">{"".join(P.strip(SLIPPED, 0, 3.4))}</g>', *P.strip(MENDED, 0, 3.4), f'<g opacity=".4">{"".join(P.strip((-.8, .6), 0, 3.4))}</g>']
q, p, r = mix(3, MENDED, 4, FAST), mix(3, SLIPPED, 4, FAST), mix(3, (-.8, .6), 4, FAST)
b += [P.seg((2.4, -1.8), q, INK, 2.5, 'stroke-dasharray="3 7"'), P.seg((0, 0), q, BLUE, 5), P.cross(p, '#a08c6c'), P.cross(q), P.cross(r, '#a08c6c')]
b += [P.dot((0, 0), 9, BRASS, NAIL), P.label((1.2, -.9), '3', -20, 26, 26), P.label((3.6, -.2), '4', 22, 20, 26), P.label((2.4, .7), '5', -14, -10, 28, BLUE)]
b += [f'<path d="M{330+48*.45*.6+0:.1f} {300-48*.45*.8:.1f} l{48*.45*.8:.1f} {48*.45*.6:.1f} l{-48*.45*.6:.1f} {48*.45*.8:.1f}" fill="none" stroke="{INK}" stroke-width="2.5"/>']
save('2-swing.svg', 660, 480, b, 'The stage from above. A loose strip turns about a nail, and a chalk cross moves with it along a dashed curve. A circle of radius 5 goes round the nail. The cross meets the circle where the strips are square')

# ---- 3: the shadows of the stool
b = boards(760, 430)
for x0, d, steps in ((70, SLIPPED, (2, 2)), (430, MENDED, (1, 2))):
    P = Plan(x0+(0 if d == SLIPPED else 6), 270, 92)
    s = (2, 1)
    b += P.strip(FAST, 0, 2.55)+P.strip(d, 0, 2.7 if d == SLIPPED else 1.6)
    for e, n, dx, dy in ((d, steps[0], 0, 34), (FAST, steps[1], -30, -4)):
        t = (n*e[0], n*e[1])
        b += [P.seg(s, t, INK, 2.5, 'stroke-dasharray="3 7"'), P.dot(t, 6, INK), P.label(t, str(n), dx if d == SLIPPED or e is FAST else -26, dy if d == SLIPPED or e is FAST else 26, 26)]
    m = (steps[0]*d[0], steps[0]*d[1])
    z = mix(steps[0], d, steps[1], FAST)
    b += [arrow(*P.at((0, 0)), *P.at(m), RED, 4, 14), arrow(*P.at(m), *P.at(z), RED, 4, 14)]
    b += [P.dot(s, 13, GREEN, STOOL), P.dot((0, 0), 9, BRASS, NAIL)]
    if d == SLIPPED:
        b += [P.cross(z, RED, 8)]
b += [line(396, 20, 396, 410, INK, 2)]
save('3-stool.svg', 760, 430, b, 'Twice the same green stool. On strips that lean, the shadows are 2 and 2, and two steps and two steps lead past the stool. On square strips the shadows are 1 and 2, and these steps lead to the stool')

# ---- the still picture of the play
P = Plan(230, 250, 44)
b = boards(640, 400)+[f'<circle cx="230" cy="250" r="{5*44}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="4 9"/>']
b += P.strip(FAST, 0, 5)+P.strip(SLIPPED, 0, 6)
z = mix(3, SLIPPED, 4, FAST)
u = (z[0]/hypot(*z)*5, z[1]/hypot(*z)*5)
b += [P.seg((3, 0), z, INK, 2.5, 'stroke-dasharray="3 7"'), P.seg((0, 0), u, BLUE, 5), P.cross(z), P.dot((0, 0), 9, BRASS, NAIL), P.label((1.5, 0), '3', 0, 34, 26), P.label((4.2, 1.6), '4', 30, 14, 26), P.label(u, '5', -34, 6, 26, BLUE), P.label(z, '?', 34, 10, 34)]
b += [f'<path d="M{230+5.4*44:.0f} 285 a60 60 0 0 1 -24 50 m2 -16 l-3 16 l16 2" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>']
save('play-still.svg', 640, 400, b, 'The stage from above with two strips. The blue cable ends before the cross, and a red arrow shows that the loose strip can turn')
