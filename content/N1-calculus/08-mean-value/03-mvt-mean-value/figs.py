"""The pictures of N1 8.3: two gentlemen in one coat, two sledges at five instants, the distance between them, and the ruler that is pushed."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import drawn

GREY = '#8d8a86'


def sledge(x, y, s=1.0, seal=True, c='#8f3d2c', edge=INK, dash=''):
    """The sledge of the miller; (x, y) is the ground below its middle."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-62 -4 H44 C62 -4 66 -18 56 -26" fill="none" stroke="{edge}" stroke-width="5" stroke-linecap="round"/>'
    g += line(-44, -4, -44, -24, edge, 4)+line(28, -4, 28, -24, edge, 4)+f'<path d="M-62 -24 H46 L40 -46 H-58 Z" fill="{c}" stroke="{edge}" {dash} stroke-width="2"/><path d="M-58 -46 L-66 -72 L-52 -72 L-44 -46 Z" fill="{c}" stroke="{edge}" {dash} stroke-width="2"/>'
    if seal: g += f'<circle cx="-8" cy="-6" r="9" fill="{RED}" stroke="{INK}" stroke-width="1.4"/><circle cx="-8" cy="-6" r="4.6" fill="none" stroke="{PAPER}" stroke-width="1.4"/>'
    return g+'</g>'


def curve(f, a, b, X, Y, n=80):
    return 'M'+' L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1))


# 1: two gentlemen in one coat
W, H = 640, 360
body = [f'<rect width="{W}" height="{H}" fill="#efe6d2"/>', f'<rect y="306" width="{W}" height="54" fill="#cdb48a"/>', line(0, 306, W, 306, INK, 1.6)]
body += [f'<rect x="286" y="60" width="92" height="104" fill="#dce6ee" stroke="{INK}" stroke-width="3"/>', line(332, 60, 332, 164, INK, 2), line(286, 112, 378, 112, INK, 2), line(278, 166, 386, 166, WOOD, 7)]
# the table with the sheets and the egg
body += [person('oliver', 84, 330, 1.0, 1, 4), f'<rect x="102" y="240" width="132" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', line(114, 252, 114, 326, INK, 4), line(222, 252, 222, 326, INK, 4), f'<path d="M126 239 l8 -9 h42 l-6 9 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>', f'<path d="M204 239 v-7 h14 v7 Z" fill="#9fb4c4" stroke="{INK}" stroke-width="1.4"/><ellipse cx="211" cy="226" rx="7" ry="9" fill="#f7efe0" stroke="{INK}" stroke-width="1.4"/>', cat(168, 338, .6)]
# the coat goes round both of them
body += [person(('dealer', dict(coat='#4f6b52', h=138, hair='#5a4632')), 424, 332, 1.06, -1, 24), person(('bernard', dict(coat='#4f6b52', h=138, hair='#6b4a2a')), 468, 332, 1.06, 1, 24)]
body += [f'<path d="M410 222 H482 L492 312 H400 Z" fill="#4f6b52" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>', line(446, 224, 446, 312, INK, 1.6)]+[f'<circle cx="452" cy="{y}" r="3" fill="{GOLD}"/>' for y in (240, 262, 284)]
body += [person('edmund', 584, 332, 1.02, -1, 36)]
for x, y, s in ((410, 134, '12'), (490, 134, '24')):
    body += [f'<rect x="{x-27}" y="{y-29}" width="54" height="40" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M{x-6} {y+11} l{6 if x < 440 else 4} 16 l8 -16" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text(x, y+1, s, 25, BLUE)]
save('1-coat.svg', W, H, body, 'A kitchen. Oliver sits at a table with sheets of paper. Two gentlemen share one coat, and over their heads stand the numbers twelve and twenty-four. Edmund stands beside them')

# 2: five instants of two sledges
W, H = 640, 400
X = lambda k: 116+k*51                                                         # noqa: E731
body = [line(X(k), 20, X(k), 366, SOFT, 1.3, 'stroke-dasharray="4 6"') for k in range(10)]
for i, t in enumerate((0, 10, 15, 20, 30)):
    y = 66+i*72; a, b = X(drawn(t)), X(.3*t)
    body += [line(96, y, 624, y, INK, 1.4), text(44, y-8, f'10.{t:02d}', 21)]
    if abs(a-b) > 5: body += [f'<path d="M{a:.1f} {y+9} V{y+16} H{b:.1f} V{y+9}" fill="none" stroke="{RED}" stroke-width="3"/>']
    body += [sledge(round(b, 1), y, .44, False, '#d8d5cc', GREY), sledge(round(a, 1), y, .44, False)]
body += [text(X(k), 390, str(k), 18) for k in (0, 3, 6, 9)]+[text(630, 390, 'km', 18, INK, 'end')]
save('2-two.svg', W, H, body, 'Five rows of a road, from ten to half past ten. A red sledge and a grey one start together. The red one is behind, then level, then ahead, and at the end they are together again')

# 3: the distance between them
W, H = 640, 300
X, Y = lambda t: 60+t*18, lambda d: 150-d*78                                   # noqa: E731
gap = lambda t: drawn(t)-.3*t                                                  # noqa: E731
body = [line(60, 20, 60, 270, INK, 1.8), line(60, 150, 616, 150, INK, 1.8)]
body += [line(X(t)-50, Y(gap(t)), X(t)+50, Y(gap(t)), WOOD, 8) for t in (7.5, 22.5)]+[f'<path d="{curve(gap, 0, 30, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4.6"/>']
body += [f'<circle cx="{X(t)}" cy="{Y(gap(t)):.1f}" r="7" fill="{c}" stroke="{PAPER}" stroke-width="1.8"/>' for t, c in ((0, INK), (30, INK), (7.5, RED), (22.5, RED))]
body += [text(X(0)+34, 142, '10.00', 19), text(X(30), 176, '10.30', 19), text(46, 157, '0', 20)]
body += [sledge(502, 118, .4, False), sledge(432, 118, .4, False, '#d8d5cc', GREY), sledge(160, 206, .4, False), sledge(232, 206, .4, False, '#d8d5cc', GREY)]
save('3-gap.svg', W, H, body, 'A wave that begins at nought, goes below the line, crosses it, goes above it and ends at nought. At its lowest and at its highest place a lath lies level')

# 4: the ruler is pushed
W, H = 640, 390
X, Y = lambda t: 70+t*18, lambda k: 340-k*33                                   # noqa: E731
body = [line(70, 340, 624, 340, INK, 2), line(70, 340, 70, 20, INK, 2)]
for t0, back, on in ((7.5, 2.7, 9), (22.5, 9, 4)):
    body += [line(X(t0-back), Y(drawn(t0)-.3*back), X(t0+on), Y(drawn(t0)+.3*on), WOOD, 8)]
body += [line(X(0), Y(0), X(30), Y(9), GREY, 4, 'stroke-dasharray="9 7"'), f'<path d="{curve(drawn, 0, 30, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4.6"/>']
for t0, sgn in ((7.5, -1), (22.5, 1)):
    x, y0, y1 = X(t0), Y(.3*t0)-sgn*6, Y(drawn(t0))+sgn*11
    body += [line(x, y0, x, y1, RED, 2.6), f'<path d="M{x-7} {y1+sgn*9} L{x} {y1} L{x+7} {y1+sgn*9}" fill="none" stroke="{RED}" stroke-width="2.6"/>', f'<circle cx="{x}" cy="{Y(drawn(t0)):.1f}" r="7" fill="{RED}" stroke="{PAPER}" stroke-width="1.8"/>']
body += [text(X(0), 366, '10.00', 19), text(X(30)-6, 366, '10.30', 19), text(58, Y(9)+7, '9', 20, INK, 'end'), text(58, 26, 'km', 19, INK, 'end'), line(64, Y(9), 76, Y(9))]
save('4-ruler.svg', W, H, body, 'The curve of a drive from ten to half past ten, and the straight dashed line between its ends. Two laths parallel to the line touch the curve at two places')

# the play without a program
W, H = 420, 236
X, Y = lambda t: 44+t*11.6, lambda v: 200-v*4.8                                # noqa: E731
body = [line(44, 200, 404, 200, INK, 1.6), line(44, 200, 44, 24, INK, 1.6), line(44, Y(18), 400, Y(18), RED, 2, 'stroke-dasharray="6 5"'), text(38, Y(18)+6, '18', 17, RED, 'end'), text(X(0), 224, '10.00', 15), text(X(30)-8, 224, '10.30', 15)]
body += [f'<circle cx="{X(t):.1f}" cy="{Y(v)}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>' for t, v in ((0, 5), (6, 14), (12, 14), (18, 24), (24, 30), (30, 24))]
body += [text(X(15), 44, '?', 24, RED)]
save('play-still.svg', W, H, body, 'Six points, some below and some above a red line at eighteen. The curve through them is not drawn')
