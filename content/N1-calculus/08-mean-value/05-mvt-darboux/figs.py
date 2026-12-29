"""The pictures of N1 8.5: the watchman's page, the distance to a grey sledge at twelve, level or pointed, and the trembling curve."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, line, person, save, text
from sums import BACK, FAST, LOW, STROKES, gap, wild

GREY = '#8d8a86'


def sledge(x, y, s=1.0, seal=True, c='#8f3d2c', edge=INK, dash=''):
    """The sledge of the miller; (x, y) is the ground below its middle."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-62 -4 H44 C62 -4 66 -18 56 -26" fill="none" stroke="{edge}" stroke-width="5" stroke-linecap="round"/>'
    g += line(-44, -4, -44, -24, edge, 4)+line(28, -4, 28, -24, edge, 4)+f'<path d="M-62 -24 H46 L40 -46 H-58 Z" fill="{c}" stroke="{edge}" {dash} stroke-width="2"/><path d="M-58 -46 L-66 -72 L-52 -72 L-44 -46 Z" fill="{c}" stroke="{edge}" {dash} stroke-width="2"/>'
    if seal: g += f'<circle cx="-8" cy="-6" r="9" fill="{RED}" stroke="{INK}" stroke-width="1.4"/><circle cx="-8" cy="-6" r="4.6" fill="none" stroke="{PAPER}" stroke-width="1.4"/>'
    return g+'</g>'


def curve(f, a, b, X, Y, n=80):
    return 'M'+' L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1))


def bell(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 C-10 -6 -11 -22 0 -26 C11 -22 10 -6 14 0 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="0" cy="4" r="4" fill="{INK}"/></g>'


def stamp(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 V-8 H-5 V-16 C-12 -24 -6 -34 0 -34 C6 -34 12 -24 5 -16 V-8 H14 V0 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/></g>'


# 1: the page
W, H = 640, 330
X = lambda t: 190+t*13.2                                                       # noqa: E731
body = [f'<path d="M136 40 H616 V214 H136 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M136 40 q-12 6 -12 18 V232 q0 -14 12 -18" fill="#e6d9b0" stroke="{INK}" stroke-width="2"/><path d="M124 232 H606 L616 214 H136 Z" fill="#7a4b2f" stroke="{INK}" stroke-width="2"/>']
body += [line(150, y, 604, y, '#d9d2bf', 1.4) for y in (70, 100, 160, 190)]+[line(158, 138, 604, 138, INK, 2.6), bell(166, 128), stamp(X(30)+8, 134)]
body += [line(X(t)+d, 116, X(t)+d, 138, GREY, 2.8) if t in BACK else line(X(t), 104, X(t), 138, BLUE, 5) for t in STROKES for d in (4 if t == BACK[-1] else -3,)]
body += [person(('bernard', dict(coat='#4f5b48', hair='#6b5a4a')), 66, 318, .98, 1, 40)]
body += [f'<path d="M{66-w} {y} q{w} {-h} {2*w} 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.8"/>' for w, y, h, c in ((23, 206, 30, '#5b6f8f'), (20, 193, 28, '#8f3d2c'), (16, 181, 28, '#6b8f5b'))]
save('1-book.svg', W, H, body, 'A page with one long line. On the left is a bell, on the right a stamp, and between them stand six strokes: one alone, then one, then two close together both of them thin, then one, and far away the last one')

# 2: the distance to the grey sledge
W, H = 640, 350
X, Y = lambda t: 60+t*70, lambda g: 74-g*250                                   # noqa: E731


body = [line(60, 74, 620, 74, GREY, 5), line(60, 20, 60, 320, INK, 2), sledge(560, 70, .5, False, '#d8d5cc', GREY)]
body += [line(X(LOW)-74, Y(gap(LOW)), X(LOW)+74, Y(gap(LOW)), WOOD, 10), f'<path d="{curve(gap, 0, FAST, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="5"/>', f'<circle cx="{X(LOW):.1f}" cy="{Y(gap(LOW)):.1f}" r="8" fill="{RED}" stroke="{PAPER}" stroke-width="2"/>', f'<circle cx="60" cy="74" r="7" fill="{INK}"/>']
body += [line(X(t), 80, X(t), Y(gap(t))-8, SOFT, 2, 'stroke-dasharray="5 5"') for t in (2, 4, LOW)]
body += [sledge(X(2.6)+22, Y(gap(2.6))-10, .44, False), text(X(1.5)-24, Y(gap(1.5))+44, '&lt; 12', 24, BLUE), text(X(LOW), Y(gap(LOW))+38, '12', 26, RED), text(X(FAST)-2, Y(gap(FAST))+44, '18', 24, BLUE)]
body += [f'<circle cx="{X(FAST):.1f}" cy="{Y(gap(FAST)):.1f}" r="7" fill="{BLUE}" stroke="{PAPER}" stroke-width="2"/>']
save('2-below.svg', W, H, body, 'A grey level line, and below it a curve that starts on the line, falls away, is level at its lowest place and climbs again. At the lowest place stands the number 12')

# 3: level or pointed
W, H = 640, 250
body = [line(320, 20, 320, 232, SOFT, 1.6, 'stroke-dasharray="4 7"')]
body += [line(92, 192, 232, 192, WOOD, 11), '<path d="M40 40 C70 160 110 186 162 186 C214 186 254 160 284 40" fill="none" stroke="'+BLUE+'" stroke-width="5"/>', f'<circle cx="162" cy="186" r="7" fill="{RED}" stroke="{PAPER}" stroke-width="2"/>']
body += [f'<g transform="rotate({a} 478 190)" opacity="{o}">{line(408, 196, 548, 196, WOOD, 11)}</g>' for a, o in ((-24, .4), (24, .4), (0, 1))]
body += ['<path d="M356 40 L478 188 L600 40" fill="none" stroke="'+BLUE+'" stroke-width="5" stroke-linejoin="round"/>', f'<circle cx="478" cy="187" r="7" fill="{PAPER}" stroke="{RED}" stroke-width="3"/>', text(478, 140, '?', 28, RED)]
save('3-corner.svg', W, H, body, 'On the left a curve with a round bottom, and a lath lies level under it. On the right two straight lines meet in a point, and a lath rocks there')

# 4: the trembling curve
W, H = 640, 340
R = .32
X, Y = lambda x: 320+x*290/R, lambda y: 170-y*150/R**2                         # noqa: E731
xs = sorted({s*R*(i/3000)**1.6 for i in range(3001) for s in (-1, 1)})
body = [line(20, 170, 620, 170, INK, 1.6), line(320, 14, 320, 326, INK, 1.6)]
body += [f'<path d="{curve(lambda x, s=s: s*x*x, -R, R, X, Y)}" fill="none" stroke="{GOLD}" stroke-width="2.6" stroke-dasharray="8 6"/>' for s in (-1, 1)]
body += ['<path d="M'+' L'.join(f'{X(x):.1f} {Y(wild(x)):.1f}' for x in xs)+f'" fill="none" stroke="{BLUE}" stroke-width="2.6"/>', f'<circle cx="320" cy="170" r="7" fill="{RED}" stroke="{PAPER}" stroke-width="2"/>', text(304, 200, '0', 22, RED)]
save('4-wild.svg', W, H, body, 'A curve that runs up and down between two bowls, faster and faster towards the middle, where the bowls touch')

# the play without a program
W, H = 420, 236
X, Y = lambda t: 34+t*12, lambda v: 150-v*4.4                                  # noqa: E731
body = [line(34, Y(0), 394, Y(0), INK, 1.6), line(34, Y(12), 394, Y(12), RED, 2, 'stroke-dasharray="6 5"'), text(26, Y(12)+5, '12', 16, RED, 'end'), text(26, Y(0)+5, '0', 16, INK, 'end')]
body += [f'<circle cx="{X(t)}" cy="{Y(v):.1f}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>' for t, v in ((5, 20), (10, 6), (15, 24), (20, 16), (25, 27))]+[f'<circle cx="{X(t)}" cy="{Y(0)}" r="6" fill="{INK}"/>' for t in (0, 30)]
body += [line(34, 214, 394, 214, INK, 2.4), text(214, 204, '? ? ?', 20, BLUE)]
save('play-still.svg', W, H, body, 'Seven points for the speed at different times, a dashed line at twelve, and an empty line of the book below')
