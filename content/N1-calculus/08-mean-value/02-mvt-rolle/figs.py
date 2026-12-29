"""The pictures of N1 8.2: the box on the rope, its height over the seconds, four rides of the judge, and a curve that is nought once."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import HAND, LAMP, SILL, TIME, height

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


def curve(f, a, b, X, Y, n=80):
    return 'M'+' L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1))


# 1: the rope at the gate, with Edmund's table
W, H = 640, 430
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 250 L90 150 L170 220 L250 120 L360 240 L640 90 V{H} H0 Z" fill="#c8d3da"/>', f'<path d="M0 372 C160 360 420 362 640 368 V{H} H0 Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.4"/>']
body += [f'<rect x="330" y="220" width="310" height="150" fill="{STONE}" stroke="{INK}" stroke-width="2"/>', gate(470, 372, 1.35)]
# the wheel under the lintel, the glove on the sill, the lamp on the wall
body += [f'<circle cx="452" cy="100" r="13" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><circle cx="452" cy="100" r="3" fill="{INK}"/>', line(439, 100, 408, 100, INK, 4), line(408, 100, 408, 296, INK, 1.8), line(465, 100, 474, 140, INK, 1.8)]
body += [f'<path d="M470 146 c-4 -14 10 -20 18 -12 l18 14 h-34 Z" fill="#8a2f2f" stroke="{INK}" stroke-width="1.6"/>', line(474, 134, 468, 126, '#f0d0b0', 4), line(480, 131, 476, 122, '#f0d0b0', 4)]
body += [line(408, 296, 392, 310, INK, 1.4), line(408, 296, 424, 310, INK, 1.4), tinbox(406, 324, 42, 14)]
body += [line(378, 214, 394, 206, INK, 3), f'<path d="M370 214 h16 l3 24 h-22 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', f'<path d="M352 196 q-14 -40 0 -76 m-6 10 l6 -11 l7 10" fill="none" stroke="{BLUE}" stroke-width="3.4"/>', f'<path d="M334 120 q14 40 0 76 m-6 -10 l6 11 l7 -10" fill="none" stroke="{BLUE}" stroke-width="3.4"/>']
body += [person('alice', 384, 398, .84, 1, 62), person('oliver', 292, 398, .84, 1, 20), person('abel', 226, 394, .8, 1, 8), cat(456, 404, .56, look=-1)]
body += [line(40, 392, 58, 336, INK, 4), line(140, 392, 122, 336, INK, 4), f'<rect x="28" y="326" width="124" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', f'<path d="M66 326 l6 -34 h42 l6 34 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', line(80, 303, 106, 303, INK, 2), line(79, 311, 108, 311, INK, 2), person('edmund', 30, 398, .84, 1, 40)]
save('1-rope.svg', W, H, body, 'A tin box hangs on a rope below the window of the gate, above the hands of Alice. A gloved hand rests on the sill. On the left Edmund stands at a folding table')

# 2: the hill of the box
W, H = 640, 360
X, Y = lambda t: 70+t*44, lambda h: 310-h*37                                   # noqa: E731
body = [line(70, 310, 616, 310, INK, 2), line(70, 310, 70, 24, INK, 2), line(70, Y(HAND), X(TIME), Y(HAND), SOFT, 1.8, 'stroke-dasharray="6 6"'), line(70, Y(LAMP), X(TIME), Y(LAMP), GOLD, 1.8, 'stroke-dasharray="6 6"')]
body += [line(X(3.4), Y(SILL), X(8.6), Y(SILL), WOOD, 9), f'<path d="{curve(height, 0, TIME, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4.6"/>', line(X(6), Y(SILL), X(6), 310, SOFT, 1.8, 'stroke-dasharray="6 6"')]
body += [f'<circle cx="{X(t)}" cy="{Y(height(t)):.1f}" r="7" fill="{c}" stroke="{PAPER}" stroke-width="1.8"/>' for t, c in ((0, INK), (12, INK), (3, GOLD), (9, GOLD), (6, RED))]
body += [text(X(t), 336, str(t), 20) for t in (0, 3, 6, 9, 12)]+[line(X(t), 306, X(t), 314) for t in range(13)]+[text(58, Y(h)+7, str(h), 20, INK, 'end') for h in (1, 7)]+[text(630, 336, 's', 20), text(52, 24, 'm', 20)]
save('2-hill.svg', W, H, body, 'The height of the box over twelve seconds: a round hill from one metre up to seven and back to one. A lath lies level on its top, at six seconds')


# 3: four rides
def smooth(p):
    """A curve through the points p, equally far apart, by cosine steps: level at each point."""
    from math import cos, pi

    def f(u):
        i = min(len(p)-2, int(u*(len(p)-1))); v = u*(len(p)-1)-i
        return p[i]+(p[i+1]-p[i])*(1-cos(pi*v))/2
    return f


W, H = 640, 236
body = []
rides = [('hill', None), ('turns', (0, 95, 60, 140, 104, 132)), ('swing', None), ('clack', None)]
for i, (kind, _) in enumerate(rides):
    x0 = 14+i*156; X, Y = lambda u, x0=x0: x0+12+u*120, lambda h: 172-h        # noqa: E731
    body += [f'<rect x="{x0}" y="14" width="144" height="206" rx="10" fill="none" stroke="{SOFT}" stroke-width="1.6"/>', line(x0+6, Y(0), x0+138, Y(0), SOFT, 1.6, 'stroke-dasharray="5 5"')]
    if kind == 'hill':                                                         # fast up, slow down: u(1-u)(5/4-u) has its top at one third and a bit
        f, tops = lambda u: 620*u*(1-u)*(1.25-u), ((4.5-(20.25-15)**.5)/6,)                        # noqa: E731
    elif kind == 'turns':                                                      # up in four steps, down again; the ends are cut off so that the box moves there
        q = smooth((-60, 78, 40, 134, 92, 122, -101.4)); f = lambda u, q=q: q(.0817+u*.8366)-q(.0817); tops = [(j/6-.0817)/.8366 for j in range(1, 6)]  # noqa: E731
    elif kind == 'swing':
        f = lambda u: 1100*u*(u-.3)*(1-u)*(1.1-.3*u) if u > .3 else 1100*u*(u-.3)*(1-u)*(1.1-.3*u); tops = []  # noqa: E731
        d = lambda u: f(u+1e-5)-f(u-1e-5)                                      # noqa: E731
        for j in range(1, 400):
            if d(j/400)*d((j+1)/400 if j < 399 else .9999) < 0: tops.append((j+.5)/400)
    else:
        f, tops = lambda u: 142*(1-abs(2*u-1)), ()                             # noqa: E731
        body += [f'<rect x="{x0+40}" y="16" width="64" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>']
    body += [line(X(c)-17, Y(f(c)), X(c)+17, Y(f(c)), WOOD, 7) for c in tops]
    body += [f'<path d="{curve(f, 0, 1, X, Y, 120)}" fill="none" stroke="{BLUE}" stroke-width="4.2" stroke-linejoin="round"/>', f'<circle cx="{X(0)}" cy="{Y(0)}" r="6" fill="{INK}"/><circle cx="{X(1)}" cy="{Y(0)}" r="6" fill="{INK}"/>']
    body += [f'<circle cx="{X(c):.1f}" cy="{Y(f(c)):.1f}" r="5" fill="{RED}" stroke="{PAPER}" stroke-width="1.4"/>' for c in tops]
save('3-rides.svg', W, H, body, 'Four curves that begin and end at the same height. The first has one level place, the second five, the third two, and the fourth has a corner at a beam and no level place')

# 4: nought twice, or once
W, H = 640, 250
body = []
for i, f in enumerate((lambda u: 1.7*(u+.8)*(u-.7), lambda u: .62*u**3+.55*u-.15)):
    X, Y = lambda u, i=i: 164+i*312+u*124, lambda v: 130-v*82                  # noqa: E731
    body += [line(24+i*312, 130, 304+i*312, 130, INK, 1.8), f'<path d="{curve(f, -1.1, 1.05, X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4.6"/>']
    roots = (-.8, .7) if i == 0 else (.2529,)
    if i == 0: body += [line(X(-.05)-46, Y(f(-.05)), X(-.05)+46, Y(f(-.05)), WOOD, 8), f'<circle cx="{X(-.05)}" cy="{Y(f(-.05)):.1f}" r="6.5" fill="{RED}" stroke="{PAPER}" stroke-width="1.6"/>']
    body += [f'<circle cx="{X(r):.1f}" cy="130" r="7" fill="{GREEN}" stroke="{PAPER}" stroke-width="1.8"/>'+text(X(r)+(20 if i else 0), 116, '0', 20, GREEN) for r in roots]
save('4-once.svg', W, H, body, 'On the left a hollow curve that is nought at two places and level between them. On the right a climbing curve that is nought at one place')

# the play without a program
W, H = 420, 236
X, Y = lambda t: 30+t*30, lambda h: 208-h*27                                   # noqa: E731
body = [line(30, 208, 400, 208, INK, 1.6), line(30, Y(1), 390, Y(1), SOFT, 1.6, 'stroke-dasharray="5 5"')]
body += [f'<circle cx="{X(t)}" cy="{Y(1)}" r="7" fill="{INK}"/>' for t in (0, 12)]
for t, h in ((2, 3), (4, 5), (6, 4), (8, 6), (10, 3)):
    body += [line(X(t), 30, X(t), 200, SOFT, 1.4), f'<circle cx="{X(t)}" cy="{Y(h)}" r="9" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>']
body += [text(210, 24, '?', 24, RED)]
save('play-still.svg', W, H, body, 'Five points on five upright lines between two points of the same height. The curve is not drawn')
