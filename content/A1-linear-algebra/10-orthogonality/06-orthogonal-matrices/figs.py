"""The pictures of A1 10.6. The slats, the piano and the squares are drawn from the two hands of the machine."""
from kit import BLUE, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

BAD, GOOD = ((.8, -.6), (1, .5)), ((.8, -.6), (.6, .8))
SAME = ((1, 0), (0, 1))
BRASS, BLACK = '#d9a92e', '#2f2e33'
NAIL = f'stroke="{INK}" stroke-width="2.5"'
RIM = [(0, 0), (1, 0), (1, .55), (.96, .78), (.76, 1), (.66, 1.3), (.52, 1.48), (.24, 1.54), (.03, 1.46), (0, 1.3)]
STRAIGHT = [((x, .24), (x, y)) for x, y in ((.44, 1.42), (.54, 1.36), (.63, 1.22), (.72, .98), (.82, .86), (.92, .74))]
DEEP = [((.06+.07*k, .24), (.42+.07*k, .96)) for k in range(5)]


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


class Machine:
    """Seen from above. The place o goes to (x, y) of the picture, and one metre is u wide."""

    def __init__(self, m, x, y, u, o=(0, 0)):
        self.m, self.x, self.y, self.u, self.o = m, x, y, u, o

    def at(self, p):
        (a, c), (b, d) = self.m
        s, t = p[0]-self.o[0], p[1]-self.o[1]
        return self.x+self.u*(a*s+b*t), self.y-self.u*(c*s+d*t)

    def seg(self, p, q, c, w=2, extra=''):
        return line(*self.at(p), *self.at(q), c, w, extra)

    def shape(self, pts, c, extra=''):
        return f'<polygon points="{" ".join("{:.1f},{:.1f}".format(*self.at(p)) for p in pts)}" fill="{c}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round" {extra}/>'

    def slats(self, x0, y0, x1, y1, n):
        h = (y1-y0)/n
        return [self.shape([(x0, y0+k*h), (x1, y0+k*h), (x1, y0+k*h+h), (x0, y0+k*h+h)], '#d9bd8a' if k % 2 else '#e6d0a4', 'style="stroke-width:1"') for k in range(n)]

    def piano(self, strings=True):
        out = [self.shape(RIM, BLACK), self.shape([(.04, .03), (.96, .03), (.96, .17), (.04, .17)], '#fbf8ef')]
        out += [self.seg((.04+.92*k/8, .03), (.04+.92*k/8, .17), INK, 1.2) for k in range(1, 8)]
        if strings:
            out += [self.seg(p, q, '#d8d4c8', 1.6) for p, q in STRAIGHT]+[self.seg(p, q, BRASS, 3) for p, q in DEEP]
        return out


# ---- 1: the piano on the floor of slats (a scene on the stage)
b = [rect(0, 0, 780, 440, '#efe3cf'), f'<path d="M0 0 H86 C66 90 70 170 42 246 H0 Z M780 0 H694 C714 90 710 170 738 246 H780 Z" fill="#9b2f3f" stroke="{INK}"/>']
b += [f'<path d="M0 246 H780 V440 H0 Z" fill="#d2b07c" stroke="{INK}"/>']
n = 9
for k in range(n):                        # the slats, from the back to the front
    y0, y1 = 262+k*10, 272+k*10
    s0, s1 = (y0-262)*.42, (y1-262)*.42
    b.append(f'<path d="M{236-s0:.1f} {y0} L{566+s0:.1f} {y0} L{566+s1:.1f} {y1} L{236-s1:.1f} {y1} Z" fill="{"#c9a15f" if k % 2 else "#e2c48c"}" stroke="{INK}" stroke-width="1.5"/>')
b += [f'<path d="M198.200 352 H603.800 V366 H198.200 Z" fill="#8c6a3a" stroke="{INK}" stroke-width="2"/>']
b += [line(x, 236, x, y, BLACK, 11) for x, y in ((300, 330), (512, 330), (420, 290))]
b += [f'<path d="M268 176 H536 C552 176 556 190 556 206 V240 H268 Z" fill="{BLACK}" stroke="{INK}" stroke-width="2"/>', f'<path d="M284 176 L330 62 C410 50 500 78 540 176 Z" fill="#46454c" stroke="{INK}" stroke-width="2.5"/>']
b += [rect(256, 206, 44, 12, '#fbf8ef', f'stroke="{INK}" stroke-width="1.5"')]
b += [rect(x, 232, 14, 26, BRASS, f'rx="3" stroke="{INK}" stroke-width="2"')+line(x+7, 258, x+7, 300, '#7c7a75', 4) for x in (352, 452, 532)]
b += [arrow(400, 384, 466, 423, INK, 13, 28), arrow(400, 384, 486, 350, INK, 13, 28), arrow(401, 384, 461, 420, BRASS, 7, 18), arrow(401, 384, 481, 352, BRASS, 7, 18), disc(400, 384, 9, BRASS, NAIL)]
b += [line(612, 360, 640, 306, INK, 7), disc(640, 304, 8, RED, NAIL), person('edmund', 692, 402, 1.0, -1, 30)]
b += [rect(60, 226, 96, 80, WOOD, f'stroke="{INK}" stroke-width="2.5"'), text(108, 283, '1', 50, '#fff'), person('oliver', 206, 424, .95, 1, 24), person('alice', 128, 416, .95, 1, 6), cat(108, 226, .75, INK, 1)]
save('1-slats.svg', 780, 440, b, 'A black grand piano stands on a low floor of narrow slats and is held by clamps. At the front are two brass hands. A trader holds a lever, two children look on, and on a crate is the number 1')

# ---- 2: the square and what the two hands make of it
b = [rect(0, 0, 720, 440, PAPER)]
for m, x in ((SAME, 190), (BAD, 536)):
    M = Machine(m, x, 170, 190, (.5, .5))
    b += M.slats(0, 0, 1, 1, 10)+[M.shape([(0, 0), (1, 0), (1, 1), (0, 1)], 'none', 'style="stroke-width:4"')]
    b += [M.seg((0, 0), (1, 1), RED, 7), M.seg((0, 1), (1, 0), BLUE, 6, 'stroke-dasharray="13 9"')]
    (a, c), (d, e) = m
    one, two = ((a+d)**2+(c+e)**2)**.5*150, ((a-d)**2+(c-e)**2)**.5*150
    b += [line(x-140, 366, x-140+one, 366, RED, 9), line(x-140, 398, x-140+two, 398, BLUE, 9, 'stroke-dasharray="16 9"')]
b += [arrow(306, 170, 348, 170, INK, 4, 14), line(40, 334, 680, 334, INK, 1.5)]
save('2-square.svg', 720, 440, b, 'On the left a square of slats with two diagonals of the same length. On the right the square is pushed over and turned. One diagonal has become longer and the other shorter, as two bars below show')

# ---- 3: the stage from above
S = Machine(SAME, 230, 330, 54)
wall = [(-3.7, 5.4), (4.3, 5.4), (8.6, -2.9), (-3.7, -2.9)]
b = [rect(0, 0, 720, 510, '#cbb7a0'), S.shape(wall, '#ead6b2', 'style="stroke-width:5"')]
b += [f'<circle cx="230" cy="330" r="{5*54}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="4 9"/>']
for d, a in ((GOOD[0], 4.3), (GOOD[1], 4.8)):
    b += [S.seg((0, 0), (a*d[0], a*d[1]), INK, 12), S.seg((0, 0), (a*d[0], a*d[1]), BRASS, 9)]
    for k in range(1, 5):
        x, y = S.at((k*d[0], k*d[1]))
        b.append(line(x+d[1]*6, y+d[0]*6, x-d[1]*6, y-d[0]*6, INK, 2.5))
b += [S.seg((0, 0), (3, 0), INK, 3, 'stroke-dasharray="4 8"'), S.seg((3, 0), (3, 4), INK, 3, 'stroke-dasharray="4 8"'), S.seg((2.4, -1.8), (4.8, 1.4), INK, 3, 'stroke-dasharray="4 8"')]
for m, p, faint in ((SAME, (3, 4), .45), (GOOD, (4.8, 1.4), 1)):
    M = Machine(m, *S.at(p), 66, (.5, .75))
    b += [f'<g opacity="{faint}">', *M.slats(-.12, -.12, 1.12, 1.66, 9), *M.piano(), '</g>']
    x, y = S.at(p)
    b += [disc(x, y, 7, GREEN, f'stroke="{PAPER}" stroke-width="3"')]
b += [f'<path d="M{S.at((4.0, 3.9))[0]:.0f} {S.at((4.0, 3.9))[1]:.0f} C486 122 505 146 507 172 m-11 -13 l11 14 l9 -15" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>']
b += [disc(230, 330, 9, BRASS, NAIL)]
for p, s, dx, dy in (((1.5, 0), '3', 0, -8), ((3, 2), '4', 18, -10), ((1.2, -.9), '3', -18, 24), ((3.6, -.2), '4', 20, 18)):
    x, y = S.at(p)
    b += [text(x+dx, y+dy, s, 26, INK)]
b += [text(230, 80, '5', 28, BLUE)]
save('3-stage.svg', 720, 510, b, 'The stage from above with a nail and two brass strips. A pale piano stands in the corner, three to the right and four to the back. The same piano, turned, stands three along the one strip and four along the other. Both are on a circle of radius 5')

# ---- the still picture of the play
M = Machine(BAD, 330, 205, 150, (.5, .75))
b = [rect(0, 0, 640, 410, '#efe9dc')]+M.slats(-.12, -.12, 1.12, 1.66, 12)+M.piano(False)
b += [M.seg(p, q, RED, 3.5, 'stroke-dasharray="26 16"') for p, q in STRAIGHT+DEEP]
b += [disc(84, 330, 8, BRASS, NAIL), arrow(84, 330, 84+.8*90, 330+.6*90, BRASS, 7, 18), arrow(84, 330, 84+90, 330-.5*90, RED, 7, 18), text(560, 370, '1', 56, INK)]
save('play-still.svg', 640, 410, b, 'A piano on a floor of slats from above, pushed over, with broken red strings. Beside it are the two hands and the number 1')
