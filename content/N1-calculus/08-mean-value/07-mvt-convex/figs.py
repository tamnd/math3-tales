"""The pictures of N1 8.7: the yard with the rope of lamps, Oliver's bar and the true bar, the rope with its string, and a curve that sags."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import DOWN, UP, rope

STONE, LAMP, NIGHT = '#c9c2b2', '#f6d66b', '#3c4a68'


def gate(x, y, s=1.0):
    """The gate of the town: a tower with an arch, oak doors, one window and an iron lamp; (x, y) is the middle of its base."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">'
    g += f'<path d="M-90 0 V-250 h18 v14 h22 v-14 h24 v14 h26 v-14 h24 v14 h24 v-14 h18 V0 Z" transform="translate(6 0)" fill="{STONE}" stroke="{INK}" stroke-width="2"/>'
    g += f'<path d="M-46 0 V-84 A46 46 0 0 1 46 -84 V0 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>'+line(0, 0, 0, -130, INK, 2)
    g += ''.join(line(a, 0, a, -122, '#8a6a42', 1.2) for a in (-30, -15, 15, 30))+f'<circle cx="-7" cy="-58" r="4" fill="{INK}"/><circle cx="7" cy="-58" r="4" fill="{INK}"/>'
    g += f'<rect x="-22" y="-212" width="44" height="46" fill="{LAMP}" stroke="{INK}" stroke-width="2"/><rect x="-28" y="-167" width="56" height="7" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>'
    return g+'</g>'


def curve(f, a, b, X, Y, n=80):
    return 'M'+' L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1))


def lamp(x, y, r):
    return f'<circle cx="{x:.1f}" cy="{y+r+3:.1f}" r="{r*2.1:.1f}" fill="{LAMP}" fill-opacity=".28"/>'+line(x, y, x, y+4, INK, 1.6)+f'<circle cx="{x:.1f}" cy="{y+r+3:.1f}" r="{r}" fill="{LAMP}" stroke="{INK}" stroke-width="1.6"/>'


# 1: the yard at dusk
W, H = 640, 380
X, Y = lambda v: 60+(v-UP)*76, lambda m: 338-m*46                              # noqa: E731
body = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', '<path d="M0 0 H640 V150 H0 Z" fill="#54638a"/>', '<circle cx="236" cy="172" r="26" fill="#e58b3a"/>']
body += ['<path d="M0 206 Q120 132 250 168 T640 150 V380 H0 Z" fill="#8794ad"/>', '<path d="M0 262 Q200 228 420 254 T640 262 V380 H0 Z" fill="#dfe5ec"/>', '<path d="M118 262 Q60 224 140 206 Q214 192 176 170" fill="none" stroke="#dfe5ec" stroke-width="6"/>', '<circle cx="150" cy="203" r="10" fill="#f6d66b" fill-opacity=".4"/>', f'<circle cx="150" cy="203" r="4" fill="{LAMP}"/>']
body += [gate(546, 312, .92), line(X(UP), 344, X(UP), Y(6)-4, WOOD, 8), line(X(DOWN), 344, X(DOWN), Y(4)-4, WOOD, 8), line(X(UP), Y(6), X(DOWN), Y(4), PAPER, 1.6, 'stroke-dasharray="5 5"')]
body += [f'<path d="{curve(rope, UP, DOWN, X, Y)}" fill="none" stroke="{INK}" stroke-width="3"/>']+[lamp(X(v), Y(rope(v)), 11 if v == 12.5 else 6) for v in (10.8, 11.6, 12.5, 13.4, 14.2)]
body += [person(('bernard', dict(coat='#26365e', hair='#8d8a86', h=128)), 126, 366, .86, 1, 60), person('alice', 220, 368, .86, -1), person('abel', 306, 368, .86, -1), person(('bernard', dict(coat='#f1efe8', hair='#fffdf7')), 392, 368, .86, -1), cat(476, 366, .72, look=-1)]
save('1-yard.svg', W, H, body, 'A yard in the snow at dusk before a town gate. A rope with five lamps hangs from a high pole to a low one, a little below a straight string. Far off on the hill road there is one small light')

# 2: the two bars
W, H = 640, 270
X = lambda m: 34+m*6.3                                                         # noqa: E731
body = []
for y, parts, c in ((58, (43.2, 43.2), GOLD), (158, (36, 54), None)):
    a = 0
    for m, k in zip(parts, (BLUE, RED), strict=True):
        body += [f'<rect x="{X(a):.1f}" y="{y}" width="{m*6.3:.1f}" height="46" fill="{c or k}" fill-opacity=".75" stroke="{INK}" stroke-width="1.6"/>']
        a += m
body += [text(X(18), 188, '36', 22, PAPER), text(X(63), 188, '54', 22, PAPER), text(X(21.6), 88, '9 km', 20), text(X(64.8), 88, '9 km', 20)]
body += [line(X(87), 34, X(87), 222, INK, 3.4, 'stroke-dasharray="8 5"'), text(X(87)-6, 26, '17.27', 20), text(34, 240, '16.00', 20, INK, 'start'), text(X(90), 240, '17.30', 20, RED)]
save('2-bars.svg', W, H, body, 'Two long bars over the time from four o clock. The upper one has two equal halves and ends just before a dashed line at 17.27. The lower one has a short part of 36 minutes and a long one of 54, and it ends behind the line')

# 3: the rope and the string
W, H = 640, 360
X, Y = lambda v: 90+(v-UP)*94, lambda m: 312-(m-3)*88                          # noqa: E731
mid = (UP+DOWN)/2
body = [line(40, 312, 610, 312, INK, 1.8), line(X(UP), 312, X(UP), Y(6)-8, WOOD, 9), line(X(DOWN), 312, X(DOWN), Y(4)-8, WOOD, 9), line(X(UP), Y(6), X(DOWN), Y(4), GOLD, 4)]
body += [f'<path d="{curve(rope, UP, DOWN, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="5"/>', line(X(mid), 312, X(mid), Y(rope(mid)), SOFT, 2, 'stroke-dasharray="5 5"'), line(X(mid), Y(rope(mid)), X(mid), Y(5), RED, 6)]
body += [f'<circle cx="{X(mid)}" cy="{Y(5)}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', f'<circle cx="{X(mid)}" cy="{Y(rope(mid)):.1f}" r="9" fill="{LAMP}" stroke="{INK}" stroke-width="2"/>']
body += [text(X(UP), 338, '10', 21), text(X(DOWN), 338, '15', 21), text(X(UP)-24, Y(6)+8, '6', 24), text(X(DOWN)+24, Y(4)+8, '4', 24), text(X(mid)+14, Y(5)-10, '5', 24, INK, 'start'), text(X(mid)-14, Y(rope(mid))+32, '12 s', 20, RED, 'end')]
body += [person('oliver', X(mid)+70, 312, .82, -1, 60)]
save('3-rope.svg', W, H, body, 'A blue rope hangs from a pole of height six over the speed ten to a pole of height four over the speed fifteen. A straight golden string runs above it, and a short red piece joins them in the middle')

# 4: strings above and laths below
W, H = 640, 330
f = lambda x: x*x/2                                                            # noqa: E731
X, Y = lambda x: 310+x*105, lambda y: 270-y*62                                 # noqa: E731
body = []
for a, b in ((-2.5, .6), (-1.2, 2.3), (.4, 2.6)): body += [line(X(a), Y(f(a)), X(b), Y(f(b)), GOLD, 3.4)]
for a in (-1.8, 0, 1.6): body += [line(X(a-.75), Y(f(a)-.75*a), X(a+.75), Y(f(a)+.75*a), WOOD, 8)]
body += [f'<path d="{curve(f, -2.72, 2.72, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="5"/>']
body += [f'<circle cx="{X(a):.1f}" cy="{Y(f(a)):.1f}" r="6.5" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>' for a in (-2.5, .6, -1.2, 2.3, .4, 2.6)]
save('4-between.svg', W, H, body, 'A blue curve like a hanging rope. Three golden strings between points of the curve lie above it, and three wooden laths touch it from below')

# the play without a program
W, H = 420, 240
X, Y = lambda v: 60+(v-8)*36, lambda m: 200-(m-3)*40                           # noqa: E731
body = [line(30, 200, 400, 200, INK, 2), f'<path d="{curve(rope, 8, 17, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4.5"/>', line(X(10), Y(6), X(15), Y(4), GOLD, 4)]
body += [f'<circle cx="{X(v)}" cy="{Y(rope(v))}" r="9" fill="{c}" stroke="{INK}" stroke-width="2"/>' for v, c in ((10, RED), (15, GREEN))]+[lamp(X(mid), Y(rope(mid)), 8)]
body += [text(X(10), 224, '10', 17), text(X(15), 224, '15', 17), text(330, 60, '17.27 ?', 24)]
save('play-still.svg', W, H, body, 'A curve that falls and sags, with two points on it, a string between them and a lamp in the middle of the curve')
