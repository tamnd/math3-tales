"""The pictures of N1 2.7: the hill in the fog, the lamps from metre to metre, and three rows against one fog."""
from math import sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

LAMP, FOG, SNOW, STONE, SKY = '#f2b632', '#dfe6ea', '#f6f8fa', '#b9b6ad', '#c9d8e6'


def lamp(x, y, s=1.0):
    """A lamp on a post; (x, y) is the middle of its light."""
    return (''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*s:.1f}" fill="{LAMP}" opacity="{o}"/>' for r, o in ((26, .13), (17, .22)))
            + f'<rect x="{x-5*s:.1f}" y="{y-7*s:.1f}" width="{10*s:.1f}" height="{14*s:.1f}" rx="{3*s:.1f}" fill="{LAMP}" stroke="{INK}" stroke-width="{1.3*s:.1f}"/>'
            f'<path d="M{x-6*s:.1f} {y-7*s:.1f} L{x:.1f} {y-13*s:.1f} L{x+6*s:.1f} {y-7*s:.1f} Z" fill="{INK}"/>')


# 1: the hill beside the locks, all of it in the fog, and the crane that sticks out
W, H, B, U = 640, 420, 372, 30


def spot(n):
    return 176+15.5*n, B-U*sqrt(n)


pts = [spot(n) for n in range(1, 31)]
ground = 'L'.join(f'{x:.1f} {y+30:.1f}' for x, y in pts)
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect y="{B}" width="{W}" height="{H-B}" fill="{BLUE}" opacity=".55"/>']
body += [f'<path d="M172 {H} V{B+4} L{ground} L{W} {pts[-1][1]+29:.1f} V{H} Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.8"/>']
body += [f'<rect x="0" y="{B-6}" width="150" height="{H-B+6}" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>']
body += [line(58, B-6, 58, B-300, INK, 5), line(84, B-6, 84, B-300, INK, 5)]+[line(58, B-6-42*k, 84, B-48-42*k, INK, 2) for k in range(7)]
body += [line(40, B-300, 146, B-300, INK, 6), line(84, B-262, 122, B-300, INK, 3), line(136, B-300, 136, B-70, INK, 1.6), lamp(136, B-58, 1.0), f'<circle cx="136" cy="{B-58}" r="9" fill="{RED}" opacity=".75"/>']
body += [person(('sorrel', dict(coat='#5f7f3f')), 72, B-301, .5, 1, 40)]
body += [line(x, y+7, x, y+30, WOOD, 2.4)+lamp(x, y, .72) for x, y in pts]
body += [f'<rect y="{B-U*6+k*9}" width="{W}" height="{H-B+U*6-k*9}" fill="{FOG}" opacity=".17"/>' for k in range(4)]
body += [f'<path d="M0 {B-U*6} '+' '.join('q20 -13 40 0 t40 0' for _ in range(8))+f'" fill="none" stroke="{PAPER}" stroke-width="5" opacity=".9"/>']
for who, n, s in (('oliver', 13.2, .56), ('alice', 11.0, .54), ('abel', 8.3, .64)):
    x, y = spot(n)
    body.append(person(who, x, y+30, s))
x, y = spot(15.4)
body += [cat(x, y+30, .5)]
save('1-hill.svg', W, H, body, 'A snowy hill with a row of lamps that rises in smaller and smaller steps, all in fog, and a tall crane whose top is in the open air')

# 2: the lamps from metre to metre
W, H, B, U = 640, 400, 356, 53
body = []


def at(n):
    return 40+15.6*n, B-U*sqrt(n)


for m in range(1, 7):
    y = B-U*m
    body += [line(40, y, 622, y, '#a9b3bd', 1.3, 'stroke-dasharray="5 5"'), text(30, y+5, str(m), 16, INK, 'end')]
tint = (GOLD, SOFT)
for m in range(1, 6):
    a, b = at(m*m)[0], at((m+1)**2)[0]
    body.insert(0, f'<rect x="{a:.1f}" y="{B-U*(m+1)}" width="{b-a:.1f}" height="{U*(m+1)}" fill="{tint[m % 2]}" opacity=".28"/>')
    body.append(text((a+b)/2, B-14, str(2*m+1), 22, BLUE))
for n in range(1, 37):
    x, y = at(n)
    body.append(lamp(x, y, .78) if round(sqrt(n))**2 == n else f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{LAMP}" stroke="{INK}" stroke-width="1.2"/>')
body += [line(40, B, 622, B, INK, 2), line(40, B, 40, 24, INK, 2)]
body += [text(at(m*m)[0], B+22, str(m*m), 16) for m in range(1, 7)]
save('2-metres.svg', W, H, body, 'Thirty-six lamps over a line. The parts between the whole metres are 3, 5, 7, 9 and 11 lamps wide')


# 3: three rows and one fog
def panel(x0, w, row, first=None):
    """One row of heights over n = 1, 2, 3 ... with the fog at height 4; lamps from `first` on are gold."""
    base, u, d = 230, 32, w/(len(row)+1)
    out = [f'<rect x="{x0}" y="{base-4*u}" width="{w}" height="{4*u}" fill="{FOG}"/>', line(x0, base-4*u, x0+w, base-4*u, BLUE, 2.4)]
    for i, h in enumerate(row, 1):
        x, y = x0+i*d, base-u*h
        up = h > 4
        out += [line(x, base, x, y, '#a08f7a', 1.2)]
        out += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{(GREEN if first and i >= first else LAMP) if up else INK}" stroke="{INK}" stroke-width="1"/>']
    return ''.join([*out, line(x0, base, x0+w, base, INK, 2)])


W, H = 640, 262
body = [panel(14, 190, [sqrt(n) for n in range(1, 31)], 17), panel(226, 190, [n*.42 if n % 2 == 0 else 0 for n in range(1, 17)]), panel(438, 190, [3.4-3.4/n for n in range(1, 24)])]
body += [line(438, 230-32*3.4, 628, 230-32*3.4, RED, 1.6, 'stroke-dasharray="4 5"')]
body += [text(109, 254, '√n', 19), text(321, 254, '0, 2, 0, 4, 0, 6', 17), text(533, 254, '→ L', 19, RED)]
save('3-three.svg', W, H, body, 'Three rows of dots over a grey band. The first leaves the band for good, the second jumps out and falls back, the third stays inside')

# the still picture of the play
W, H, B, U = 420, 250, 214, 23
body = [f'<rect x="34" y="{B-6*U}" width="376" height="{6*U}" fill="{FOG}"/>', line(34, B-6*U, 410, B-6*U, BLUE, 2.4), text(26, B-6*U+5, '6', 16, BLUE, 'end')]
xs = [34+7.6*n for n in range(1, 49)]
body += [f'<rect x="{xs[36]-3.8:.1f}" y="18" width="{410-xs[36]+3.8:.1f}" height="{B-18}" fill="{GREEN}" opacity=".16"/>', line(xs[36], 18, xs[36], B, GREEN, 2, 'stroke-dasharray="6 4"'), text(xs[36], B+22, '37', 16, GREEN)]
body += [f'<circle cx="{x:.1f}" cy="{B-U*sqrt(n):.1f}" r="3.4" fill="{LAMP if n > 36 else INK}" stroke="{INK}" stroke-width=".9"/>' for n, x in enumerate(xs, 1)]
body += [line(34, B, 410, B, INK, 2)]
save('play-still.svg', W, H, body, 'A row of lamps that rises out of a grey fog, with a green line at lamp 37')
