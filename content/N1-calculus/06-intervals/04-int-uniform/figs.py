"""The pictures of N1 6.4: the look along the water, the Ice Wall, the crowd of the crumbs, and the sixty-four numbers."""
import runpy
from math import sin
from pathlib import Path

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

nums = runpy.run_path(str(Path(__file__).parent/'sums.py'))
SKY, SNOW, STONE = '#dce6ee', '#f6f8fa', '#b9b6ad'


def flag(x, y, s=1.0):
    """A red flag on a pole; (x, y) is the foot."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M0 0 V-62" stroke="{WOOD}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M2 -61 q10 -6 19 0 t19 0 v22 q-10 6 -19 0 t-19 0 Z" fill="{RED}" stroke="{INK}" stroke-width="1.4"/></g>')


# 1: the look along the water; 14 metres down for 32 metres, as from pole 64 to pole 63
W, H, U = 640, 380, 15
x0, y0 = 104, 96
at = lambda m: (x0+m*U, y0+m*14/32*U)                                          # noqa: E731
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 {y0} H{x0} L{W} {y0+(W-x0)*14/32:.1f} V{H} H0 Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.8"/>']
body += [line(x0, y0-12, 632, y0-12, BLUE, 2.4, 'stroke-dasharray="9 6"')]
for m, c in ((8, RED), (16, '#d58d7d'), (32, '#d58d7d')):
    x, y = at(m)
    body += [f'<rect x="{x-5}" y="{y-4*U}" width="10" height="{4*U}" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']+[line(x-5, y-k*U/2, x+(5 if k % 2 == 0 else 1), y-k*U/2, c, 2) for k in range(1, 8)]
    body += [text(x, y+30, str(m), 22, RED if m == 8 else INK)]
body += [line(x0, y0-3, *[v-3 for v in at(8)], RED, 3)]
body += [f'<path d="M{x0-22} {y0-12} h34 q-4 12 -17 12 t-17 -12 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', f'<ellipse cx="{x0-5}" cy="{y0-12}" rx="17" ry="3.6" fill="#8fb4d8" stroke="{INK}" stroke-width="1.2"/>']
body += [f'<g transform="rotate(-84 {x0-116} {y0-4}) translate({x0-116} {y0-4})">{person("oliver", 0, 0, .74, 1)}</g>'.replace('rotate(-84', 'rotate(84')]
ax, ay = at(8)
body += [person('alice', ax+30, ay+13, .5, -1, 14)]
gx, gy = at(32)
body += [arrow(gx, gy-4*U-4, gx, y0-8, INK, 2, 10), arrow(gx, y0+20, gx, y0-8, INK, 2, 10), text(gx-22, (gy-4*U+y0-12)/2+8, '10 m', 21, INK, 'end')]
hx, hy = at(16)
body += [arrow(hx, hy-4*U-2, hx, y0-9, INK, 2, 9), text(hx+12, (hy-4*U+y0-12)/2+8, '3 m', 21, INK, 'start')]
save('1-staff.svg', W, H, body, 'A boy looks along the water of a saucer. The level line meets a staff eight metres away and goes by above the staffs at sixteen and thirty-two metres')

# 2: the Ice Wall
W, H = 640, 420
X, Y = lambda m: 70+m*560, lambda h: 400-h*46
curve = [(k/200, 200/k) for k in range(23, 206)]
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', '<path d="M'+' L'.join(f'{X(m):.1f} {Y(h):.1f}' for m, h in curve)+f' V{H} H70 V0 H{X(curve[0][0]):.1f} Z" fill="{SNOW}" stroke="none"/>']
body += ['<path d="M'+' L'.join(f'{X(m):.1f} {Y(h):.1f}' for m, h in curve)+f'" fill="none" stroke="{INK}" stroke-width="3"/>']
body += [f'<rect x="0" y="0" width="70" height="{H}" fill="#a9cbe0" stroke="{INK}" stroke-width="2.4"/>', line(16, 40, 44, 90, PAPER, 5), line(30, 170, 54, 214, PAPER, 5), line(12, 290, 36, 336, PAPER, 5)]
for a in (.85, .5, .3):
    d = float(nums['wall'](nums['F'](round(a*100), 100)))
    body += [line(X(a), Y(1/a), X(a-d), Y(1/a), RED, 5), line(X(a-d), Y(1/a), X(a-d), Y(1/a)-23, WOOD, 5), text(X(a-d/2), Y(1/a)+24, str(round(d*100)), 22, RED), line(X(a), Y(1/a), X(a), 374, SOFT, 1.8, 'stroke-dasharray="4 5"'), text(X(a), 396, str(round(a*100)), 21)]
body += [person(('bernard', dict(coat='#7b5a4a', hair='#e9e5dc', h=138)), 596, Y(1/.94), .62, -1, 20)]
save('2-wall.svg', W, H, body, 'A slope rises along a wall of ice and gets steeper and steeper. The red ropes at 85, 50 and 30 centimetres from the wall are 25, 10 and 4 centimetres long')

# 3: the crowd of the crumbs
W, H = 640, 380
f = lambda x: 176-60*sin((x-320)/118)-.05*(x-320)                              # noqa: E731
c, half = 320, 92
lo, hi = f(c+half), f(c-half)
R = max(hi-f(c), f(c)-lo)+4
body = [f'<rect x="{c-half}" y="{f(c)-R:.1f}" width="{2*half}" height="{2*R:.1f}" fill="{GOLD}" opacity=".45"/>', line(c-half, f(c), c+half+66, f(c), INK, 1.6, 'stroke-dasharray="5 5"')]
body += ['<path d="M'+' L'.join(f'{x} {f(x):.1f}' for x in range(30, 611, 4))+f'" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>', f'<circle cx="{c}" cy="{f(c):.1f}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
for s in (-1, 1):
    body += [arrow(c+half+24, f(c), c+half+24, f(c)+s*R, INK, 2, 10), text(c+half+38, f(c)+s*R/2+8, '2 m', 21, INK, 'start')]
body += [line(30, 316, 610, 316, INK, 2.4), line(30, 306, 30, 326, INK, 3), line(610, 306, 610, 326, INK, 3)]
crumbs = [90, 540, 190, 455]+[c+(-1)**k*88*.72**k for k in range(14)]
body += [f'<ellipse cx="{x:.1f}" cy="{308-(k % 3)*5}" rx="{max(3.2, 6-.2*k):.1f}" ry="{max(2.6, 4.6-.15*k):.1f}" fill="#b97f36" stroke="{INK}" stroke-width=".9"/>' for k, x in enumerate(crumbs)]
a, b = c+14, c+50
body += [line(a, f(a), b, f(b), RED, 6), f'<circle cx="{a}" cy="{f(a):.1f}" r="5" fill="{RED}"/>', f'<circle cx="{b}" cy="{f(b):.1f}" r="5" fill="{RED}"/>', arrow(c, 366, c, 326, RED, 4, 13)]
save('3-crowd.svg', W, H, body, 'A curve with a gold box round one place. The crumbs on the line below crowd at this place. A short red rope lies inside of the box with both its ends')

# 4: the sixty-four numbers
W, H = 640, 300
log = nums['LOG']
body = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
for k, d in enumerate(log):
    x, h = 36+k*8.9, float(abs(d))*38
    body += [f'<rect x="{x:.1f}" y="{150-h if d > 0 else 150:.1f}" width="6.6" height="{h:.1f}" fill="{BLUE if d > 0 else RED}"/>']
xf = 36+24*8.9-1.2
body += [line(30, 150, 612, 150, INK, 2), flag(xf, 150, 1.5), text(140, 40, '+33', 28, BLUE), text(430, 284, '−74', 28, RED), text(36, 180, '32', 21, INK, 'start'), text(xf-6, 180, '26', 21, INK, 'end'), text(606, 134, '16', 21, INK, 'end')]
save('4-bars.svg', W, H, body, 'Sixty-four bars. The first twenty-four go up, together 33, the other forty go down, together 74. A flag stands at the change')

# the play on paper
W, H = 620, 230
g = lambda x: 118-58*sin((x-60)/64)*(1-.0008*(x-60))                           # noqa: E731
body = ['<path d="M'+' L'.join(f'{x} {g(x):.1f}' for x in range(50, 571, 4))+f'" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>', line(50, 20, 50, 210, INK, 2), line(570, 20, 570, 210, INK, 2)]
for x, w in ((90, 120), (280, 60), (452, 30)):
    y = (g(x)+g(x+w))/2
    body += [f'<rect x="{x}" y="{y-30:.1f}" width="{w}" height="60" fill="{GOLD}" opacity=".35" stroke="{INK}" stroke-width="1.2"/>', line(x, g(x), x+w, g(x+w), RED, 4)]
body += [cat(596, 212, .4)]
save('play-still.svg', W, H, body, 'A curve between two edges. A red thread of three lengths is laid on it, and each time a strip of the same height lies over it')
