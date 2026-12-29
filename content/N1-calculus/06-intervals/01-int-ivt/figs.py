"""The pictures of N1 6.1: the slope with a cloud on it, the ladder and the path, the strip of Alice, and one or three crossings."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text
from sums import GAP, LONG, H, halving

SKY, SNOW, STONE, CLOUD = '#dce6ee', '#f6f8fa', '#b9b6ad', '#eef1f3'


def house(x, y, s=1.0, wall=WOOD):
    """A house in the snow; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-26" y="-34" width="52" height="34" fill="{wall}" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M-34 -32 L0 -60 L34 -32 Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.8"/><rect x="4" y="-26" width="14" height="12" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>'
            f'<rect x="-18" y="-24" width="13" height="24" fill="{INK}"/></g>')


def cloud(blobs):
    """One white cloud made of circles."""
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r+1.6}" fill="#a9b6c0"/>' for x, y, r in blobs)+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CLOUD}"/>' for x, y, r in blobs)


def smooth(points):
    """A round curve through the points."""
    d = f'M{points[0][0]:.1f} {points[0][1]:.1f}'
    for i in range(len(points)-1):
        p0, p1, p2, p3 = points[max(i-1, 0)], points[i], points[i+1], points[min(i+2, len(points)-1)]
        d += f' C{p1[0]+(p2[0]-p0[0])/6:.1f} {p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f} {p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d


# 1: the slope, with the cloud
W, HH = 640, 400
X, Y = lambda m: 84+m*478/LONG, lambda h: 356-(h-800)*.5
top = [(X(i*GAP), Y(h)) for i, h in enumerate(H)]
body = [f'<rect width="{W}" height="{HH}" fill="{SKY}"/>', f'<path d="M330 230 L520 26 L566 60 L640 18 V230 Z" fill="{STONE}" opacity=".55"/>']
body += [f'<path d="M0 {Y(800)} L'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in top)+f' L640 {Y(1300)} V{HH} H0 Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.6"/>']
body += [line(x, y+2, x, y-9, WOOD, 2.6) for x, y in top]
blobs = [(214, 290, 48), (262, 250, 58), (322, 236, 66), (386, 226, 64), (440, 196, 58), (300, 290, 56), (374, 280, 60), (448, 256, 50), (490, 206, 36), (244, 306, 44), (420, 300, 40), (178, 318, 26)]
body += [cloud(blobs)]
body += [line(96, Y(1000), 560, Y(1000), RED, 2.2, 'stroke-dasharray="7 6"'), text(328, Y(1000)-10, '1000 m ?', 24, RED)]
body += [house(36, Y(800)+1, .92), house(600, Y(1300)+1, .8), text(48, 386, '800 m', 19), text(594, 142, '1300 m', 19)]
body += [person('oliver', 104, Y(800)-4, .5, 1, 20), person('alice', 86, Y(800)+1, .5, 1), cat(126, Y(808)-2, .36)]
save('1-slope.svg', W, HH, body, 'A snowy slope from a house at 800 metres to a house at 1,300 metres. A cloud hides the middle, and the ends of the poles look out of the snow')

# 2: the ladder leaves one height out, the path does not
W, HH = 640, 330
y = lambda c: 292-c*1.72                                                       # noqa: E731   centimetres on the ladder
R = y(100)
body = [f'<rect x="20" y="{y(0)}" width="250" height="12" fill="{SOFT}"/>', line(96, y(-3), 96, y(158), WOOD, 8), line(186, y(-3), 186, y(158), WOOD, 8)]
body += [line(96, y(c), 186, y(c), WOOD, 8) for c in (30, 60, 90, 120, 150)]
body += [text(210, y(90)+8, '90', 21, INK, 'start'), text(210, y(120)+6, '120', 21, INK, 'start'), text(28, R-8, '100', 21, RED, 'start')]
body += [line(28, R, 250, R, RED, 2.6, 'stroke-dasharray="7 6"')]
pts = [(330, 272), (384, 226), (430, 196), (474, 176), (516, 92), (560, 72), (606, 36)]
body += [f'<path d="{smooth(pts)}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>', line(316, R, 624, R, RED, 2.6, 'stroke-dasharray="7 6"')]
body += [f'<circle cx="330" cy="272" r="7" fill="{BLUE}"/>', f'<circle cx="606" cy="36" r="7" fill="{BLUE}"/>', f'<circle cx="497.5" cy="{R}" r="9" fill="{PAPER}" stroke="{RED}" stroke-width="3"/>']
body += [text(330, 304, '800', 21), text(590, 28, '1300', 21, INK, 'end'), text(320, R-8, '1000', 21, RED, 'start')]
save('2-ladder.svg', W, HH, body, 'On the left a ladder with rungs at 90 and 120 and a dashed line at 100 between them. On the right a path that crosses the dashed line')

# 3: the strip, one row for each piece
row = halving(0, LONG, 1000)
W, HH, L, U = 640, 396, 60, 520/LONG
a, b, body = 0, LONG, []
for i in range(7):
    top_ = 26+48*i
    m, h = row[i]
    xa, xb, xm = L+a*U, L+b*U, L+float(m)*U
    body += [f'<rect x="{L}" y="{top_}" width="520" height="26" fill="{PAPER}" stroke="{SOFT}" stroke-width="1.4"/>', f'<rect x="{xa:.1f}" y="{top_}" width="{xb-xa:.1f}" height="26" fill="{GOLD}" opacity=".75"/>']
    body += [text(xa-10, top_+21, '−', 25, BLUE), text(xb+11, top_+21, '+', 25, RED), text(18, top_+20, str(i+1), 18)]
    body += [f'<circle cx="{xm:.1f}" cy="{top_+13}" r="{6 if i < 5 else 4}" fill="{BLUE if h < 1000 else RED}"/>']
    a, b = (m, b) if h < 1000 else (a, m)
body += [text(L, 376, '0', 18), text(L+260, 376, '1024 m', 18), text(L+520, 376, '2048 m', 18), line(L, 350, L, 358), line(L+260, 350, L+260, 358), line(L+520, 350, L+520, 358)]
save('3-strip.svg', W, HH, body, 'Seven rows with a yellow piece that gets half as long from row to row. Each piece has a minus at its left end and a plus at its right end')

# 4: once or three times
W, HH, R = 640, 300, 150
body = []
for x0, pts, hits in ((20, [(0, 250), (60, 226), (120, 190), (170, 118), (230, 84), (278, 40)], [148.5]),
                      (342, [(0, 250), (50, 196), (92, 104), (124, 96), (160, 186), (184, 196), (214, 140), (240, 84), (278, 40)], None)):
    q = [(x0+u, v) for u, v in pts]
    body += [f'<path d="{smooth(q)}" fill="none" stroke="{INK}" stroke-width="4.6" stroke-linecap="round"/>', line(x0-6, R, x0+286, R, RED, 2.4, 'stroke-dasharray="7 6"')]
    # the crossings, found on the curve itself
    found = []
    for i in range(len(q)-1):
        p0, p1, p2, p3 = q[max(i-1, 0)], q[i], q[i+1], q[min(i+2, len(q)-1)]
        c1, c2 = (p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6), (p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6)
        bez = [tuple((1-t)**3*p1[k]+3*t*(1-t)**2*c1[k]+3*t*t*(1-t)*c2[k]+t**3*p2[k] for k in (0, 1)) for t in (j/200 for j in range(201))]
        found += [u for u, v in zip(bez, bez[1:], strict=False) if (u[1]-R)*(v[1]-R) <= 0 and u[1] != v[1]]
    assert len(found) == (1 if hits else 3)
    body += [f'<circle cx="{u:.1f}" cy="{R}" r="9" fill="{GOLD if hits or k == 2 else PAPER}" stroke="{RED}" stroke-width="3"/>' for k, (u, _) in enumerate(found)]
    body += [text(x0+4, 280, '−', 28, BLUE), text(x0+258, 40, '+', 28, RED)]
u = found[2][0]
body += [f'<path d="M{u-13:.0f} 206 h34 M{u-9:.0f} 206 v12 M{u+17:.0f} 206 v12 M{u-13:.0f} 194 h34" stroke="{GREEN}" stroke-width="5" fill="none" stroke-linecap="round"/>', arrow(u+3, 188, u+1, 164, GREEN, 2)]
save('4-three.svg', W, HH, body, 'Two paths from under a dashed line to over it. The first crosses the line once, the second three times. The bench stands at the third crossing')

# the play on paper: a covered line, and one place that is named
W, HH = 620, 220
pts = [(40, 190), (120, 160), (190, 66), (250, 92), (330, 150), (400, 128), (470, 60), (580, 26)]
body = [f'<path d="{smooth(pts)}" fill="none" stroke="{BLUE}" stroke-width="4"/>', f'<rect x="96" y="12" width="420" height="196" fill="{CLOUD}" stroke="{INK}" stroke-width="1.6"/>', line(30, 110, 590, 110, RED, 2.4, 'stroke-dasharray="7 6"')]
body += [line(306, 92, 306, 208, INK, 1.6, 'stroke-dasharray="3 5"'), text(306, 80, '− / + ?', 30), text(44, 170, '−', 28, BLUE), text(556, 66, '+', 28, RED), arrow(306, 178, 306, 116, GOLD, 4, 12)]
save('play-still.svg', W, HH, body, 'A line from the bottom left to the top right is covered in the middle, and somebody asks if it is under or over at one place')
