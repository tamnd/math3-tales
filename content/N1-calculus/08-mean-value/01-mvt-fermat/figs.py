"""The pictures of N1 8.1: the yard before the gate, three boxes from one sheet, the level place, and four tops."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import SIDE, box, slope

SKY, SNOW, STONE, TIN = '#dce6ee', '#f6f8fa', '#b9b6ad', '#c9d2d6'


def gate(x, y, s=1.0):
    """The gate of the town: a tower with an arch, oak doors, one window and an iron lamp; (x, y) is the middle of its base."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">'
    g += f'<path d="M-90 0 V-250 h18 v14 h22 v-14 h24 v14 h26 v-14 h24 v14 h24 v-14 h18 V0 Z" transform="translate(6 0)" fill="{STONE}" stroke="{INK}" stroke-width="2"/>'
    g += f'<path d="M-46 0 V-84 A46 46 0 0 1 46 -84 V0 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>'+line(0, 0, 0, -130, INK, 2)
    g += ''.join(line(a, 0, a, -122, '#8a6a42', 1.2) for a in (-30, -15, 15, 30))+f'<circle cx="-7" cy="-58" r="4" fill="{INK}"/><circle cx="7" cy="-58" r="4" fill="{INK}"/>'
    g += f'<rect x="-22" y="-212" width="44" height="46" fill="#4a4a55" stroke="{INK}" stroke-width="2"/><rect x="-28" y="-167" width="56" height="7" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>'
    return g+'</g>'


def tinbox(x, y, w=34, h=12):
    """The tin box, seen from the side; (x, y) is the middle of its bottom."""
    return (f'<path d="M{x-w/2} {y-h} L{x-w/2+5} {y-h-6} H{x+w/2+5} V{y-6} L{x+w/2} {y} Z" fill="#aab6bc" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" fill="{TIN}" stroke="{INK}" stroke-width="1.4"/>')


def sledge(x, y, s=1.0, seal=True):
    """The sledge of the miller; (x, y) is the ground below its middle."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-62 -4 H44 C62 -4 66 -18 56 -26" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    g += line(-44, -4, -44, -24, INK, 4)+line(28, -4, 28, -24, INK, 4)+f'<path d="M-62 -24 H46 L40 -46 H-58 Z" fill="#8f3d2c" stroke="{INK}" stroke-width="2"/><path d="M-58 -46 L-66 -72 L-52 -72 L-44 -46 Z" fill="#8f3d2c" stroke="{INK}" stroke-width="2"/>'
    if seal: g += f'<circle cx="-8" cy="-6" r="9" fill="{RED}" stroke="{INK}" stroke-width="1.4"/><circle cx="-8" cy="-6" r="4.6" fill="none" stroke="{PAPER}" stroke-width="1.4"/>'
    return g+'</g>'


def curve(f, a, b, X, Y, n=80):
    return 'M'+' L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1))


# 1: the yard
W, H = 640, 380
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 214 L96 120 L170 190 L258 84 L360 200 L640 60 V{H} H0 Z" fill="#c8d3da"/>', f'<path d="M0 316 C160 300 420 306 640 312 V{H} H0 Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.4"/>']
body += [f'<rect x="400" y="210" width="240" height="106" fill="{STONE}" stroke="{INK}" stroke-width="2"/>', gate(470, 316, 1.1)]
body += [f'<rect x="18" y="196" width="150" height="120" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', f'<path d="M4 200 L93 136 L182 200 Z" fill="{SNOW}" stroke="{INK}" stroke-width="2"/>', f'<rect x="34" y="228" width="40" height="34" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>', line(54, 228, 54, 262, INK, 1.4), f'<rect x="106" y="236" width="40" height="80" fill="#5a4632" stroke="{INK}" stroke-width="1.8"/>']
body += [line(500, 132, 500, 214, INK, 1.6), line(500, 132, 484, 116, INK, 1.6), line(500, 214, 486, 226, INK, 1.2), line(500, 214, 514, 226, INK, 1.2), tinbox(498, 240)]
body += [sledge(258, 336, .95), person('oliver', 344, 342, .78, 1, 24), person('alice', 398, 346, .78, 1, 66), cat(312, 350, .5), person(('bernard', dict(coat='#26365e', hair='#8d8a86', h=128)), 196, 330, .74, 1, 8)]
save('1-yard.svg', W, H, body, 'A snowy yard with a post house on the left, a sledge with a red seal, and a stone gate on the right. A tin box hangs on a rope below the window of the gate')


# 2: three boxes from one sheet
def cut(x, y, c, k):
    """The sheet with its corners cut off, k picture units for a centimetre; (x, y) is the top left corner."""
    s = SIDE*k; q = c*k
    g = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 4"/>'
    g += f'<path d="M{x+q:.1f} {y} H{x+s-q:.1f} V{y+q:.1f} H{x+s} V{y+s-q:.1f} H{x+s-q:.1f} V{y+s} H{x+q:.1f} V{y+s-q:.1f} H{x} V{y+q:.1f} H{x+q:.1f} Z" fill="{TIN}" stroke="{INK}" stroke-width="1.8"/>'
    return g+f'<rect x="{x+q:.1f}" y="{y+q:.1f}" width="{s-2*q:.1f}" height="{s-2*q:.1f}" fill="#e9c88a" stroke="{INK}" stroke-width="1" stroke-dasharray="3 3"/>'


def stand(x, y, c, k):
    """The folded box, drawn aslant; (x, y) is the front left corner of its bottom."""
    a, h, d = (SIDE-2*c)*k, c*k, (SIDE-2*c)*k*.36
    g = f'<path d="M{x} {y-h:.1f} l{d:.1f} {-d:.1f} h{a:.1f} l{-d:.1f} {d:.1f} Z" fill="#e9c88a" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    return g+f'<path d="M{x+a:.1f} {y-h:.1f} l{d:.1f} {-d:.1f} v{h:.1f} l{-d:.1f} {d:.1f} Z" fill="#aab6bc" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><rect x="{x}" y="{y-h:.1f}" width="{a:.1f}" height="{h:.1f}" fill="{TIN}" stroke="{INK}" stroke-width="1.8"/>'


W, H = 640, 350
body = []
for i, (c, col) in enumerate(((1, INK), (5, RED), (13, INK))):
    x0 = 30+i*212
    body += [cut(x0, 20, c, 5.2), stand(x0+(6 if c < 6 else 58), 288, c, 4.1), text(x0+78, 318, f'{c} cm', 20, col), text(x0+78, 341, f'{box(c)} cm³', 20, col)]
save('2-boxes.svg', W, H, body, 'Three square sheets with corners cut off, and the three boxes that one folds from them: a plate, a box and a narrow chimney')

# 3: the soup over the cut, with the lath at 3, 5 and 15
W, H = 640, 390
X, Y = lambda c: 66+c*35.5, lambda v: 330-v*.128                               # noqa: E731
body = [line(66, 330, 618, 330, INK, 2), line(66, 330, 66, 40, INK, 2), f'<path d="{curve(box, 0, 15, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4.4" stroke-linejoin="round"/>']
body += [text(X(c), 354, str(c), 19) for c in (0, 3, 5, 10, 15)]+[line(X(c), 326, X(c), 334) for c in range(16)]
body += [text(58, Y(v)+6, t, 19, INK, 'end') for v, t in ((1000, '1 l'), (2000, '2 l'))]+[line(61, Y(v), 71, Y(v)) for v in (1000, 2000)]
for c, half, col in ((3, 1.35, INK), (5, 2.3, RED), (15, 1.1, RED)):
    v, m = box(c), slope(c)
    body += [line(X(c-half), Y(v-m*half), X(min(15.4, c+half)), Y(v+m*(min(15.4, c+half)-c)), WOOD, 8), line(X(c), Y(v), X(c), 330, SOFT, 1.6, 'stroke-dasharray="5 5"') if v else '', f'<circle cx="{X(c)}" cy="{Y(v)}" r="6.5" fill="{col}" stroke="{PAPER}" stroke-width="1.6"/>']
body += [text(604, 380, 'cm', 19)]
save('3-level.svg', W, H, body, 'A curve that rises to a top at five, falls and ends at fifteen. A lath lies on it steeply at three, level at five and level at fifteen')

# 4: four places
W, H = 640, 210
body = []
shapes = [(lambda u: 1.5-1.4*u*u, 0, True, -1, 1), (lambda u: .2+.75*(u+1), 1, False, -1, 1), (lambda u: 1.55-1.5*abs(u), 0, False, -1, 1), (lambda u: .8+.8*u**3, 0, True, -1, 1)]
for i, (f, c, level, a, b) in enumerate(shapes):
    X, Y = lambda u, i=i: 84+i*158+u*56, lambda v: 160-v*70                    # noqa: E731
    body += [f'<rect x="{16+i*158}" y="14" width="136" height="180" rx="10" fill="none" stroke="{SOFT}" stroke-width="1.6"/>', f'<path d="{curve(f, a, b, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>']
    if level: body += [line(X(c)-36, Y(f(c)), X(c)+36, Y(f(c)), WOOD, 5)]
    if i == 1: body += [line(X(1)+4, 34, X(1)+4, 180, INK, 2, 'stroke-dasharray="5 5"')]
    body += [f'<circle cx="{X(c):.1f}" cy="{Y(f(c)):.1f}" r="7" fill="{GREEN if i < 3 else RED}" stroke="{PAPER}" stroke-width="1.6"/>']
save('4-tops.svg', W, H, body, 'Four small curves: a round top, a top at the end of the way, a top with a corner, and a flat place in the middle of a rise')

# the play without a program
W, H = 420, 236
X, Y = lambda c: 40+c*24, lambda v: 206-v*.088                                 # noqa: E731
body = [line(40, 206, 410, 206, INK, 1.6), line(40, 206, 40, 16, INK, 1.6)]+[text(X(c), 226, str(c), 15) for c in (0, 5, 10, 15)]
body += [f'<circle cx="{X(c)}" cy="{Y(box(c)):.1f}" r="5" fill="{BLUE}"/>' for c in (1, 2, 4, 8, 11)]+[line(X(c)-14, Y(box(c)-slope(c)*14/24), X(c)+14, Y(box(c)+slope(c)*14/24), WOOD, 4) for c in (1, 2, 4, 8, 11)]
body += [text(X(5.6), 24, '?', 24, RED)]
save('play-still.svg', W, H, body, 'Five dots with short laths on them. The place of the top is not drawn')
