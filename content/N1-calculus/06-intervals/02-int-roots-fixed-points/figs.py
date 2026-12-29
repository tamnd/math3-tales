"""The pictures of N1 6.2: the glass on two days, the stairs, the two days in one picture, and the strip on the snow."""
import runpy
from math import cos, radians, sin
from pathlib import Path

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

nums = runpy.run_path(str(Path(__file__).parent/'sums.py'))
SKY, SNOW, STONE = '#dce6ee', '#f6f8fa', '#b9b6ad'
GUIDE = ('bernard', dict(coat='#5d6b4a', hair='#cfcac0', h=138))


def dial(x, y, r, h):
    """The height glass with a scale from 800 to 1,500 metres and the needle at h."""
    a = lambda v: radians(210-(v-800)/700*240)                                # noqa: E731
    g = [line(x, y-r-26, x-20, y-r+4, INK, 2), line(x, y-r-26, x+20, y-r+4, INK, 2), f'<circle cx="{x}" cy="{y-r-28}" r="5" fill="{INK}"/>']
    g += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', f'<circle cx="{x}" cy="{y}" r="{r-9}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>']
    for v in range(800, 1501, 50):
        big = v % 100 == 0
        c, s = cos(a(v)), -sin(a(v))
        g.append(line(x+c*(r-14), y+s*(r-14), x+c*(r-(26 if big else 21)), y+s*(r-(26 if big else 21)), INK, 2.2 if big else 1.2))
        if big and v % 200 == 0 or v == 1300 != h:
            g.append(text(x+c*(r-43), y+s*(r-43)+6, str(v), 16))
    g += [arrow(x, y, x+cos(a(h))*(r-30), y-sin(a(h))*(r-30), RED, 4, 13), f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>']
    return g


# 1: the glass on two days
W, H = 640, 340
body = [f'<rect width="{W}" height="{H}" fill="#e8dcc4"/>']+[line(x, 0, x, H, '#d8c9aa', 2) for x in range(40, W, 80)]
body += [f'<g>{"".join(dial(168, 176, 106, 1300))}</g>', f'<g>{"".join(dial(472, 176, 106, 1352))}</g>']
body += [text(168, 324, '1300', 26), text(472, 324, '1352', 26, RED)]
# the evening and the storm in two small windows
body += [f'<rect x="290" y="30" width="60" height="52" fill="#33475a" stroke="{INK}" stroke-width="3"/>', f'<circle cx="332" cy="48" r="8" fill="{GOLD}"/>']
body += [f'<rect x="290" y="96" width="60" height="52" fill="{SKY}" stroke="{INK}" stroke-width="3"/>']+[line(296+dx, 104+dy, 308+dx, 108+dy, PAPER, 4) for dx, dy in ((0, 0), (20, 4), (38, -2), (6, 16), (28, 18), (2, 32), (18, 30), (36, 32))]
body += [arrow(286, 56, 268, 56+30, INK, 1.8), arrow(354, 122, 372, 128, INK, 1.8)]
save('1-glass.svg', W, H, body, 'The same round glass twice. In the evening the needle stands at 1300, in the morning, with a storm behind the window, at 1352')

# 2: the stairs
W, H, n, sx, sy = 640, 420, 12, 40, 25
x0, y0 = 90, 384
body = [f'<rect width="{W}" height="{H}" fill="#e8dcc4"/>', f'<rect y="{y0}" width="{W}" height="{H-y0}" fill="{WOOD}"/>']
top = [(x0+i*sx, y0-i*sy) for i in range(n+1)]
d = f'M{x0} {y0} '+' '.join(f'V{y0-(i+1)*sy} H{x0+(i+1)*sx}' for i in range(n))+f' H{W} V{y0} Z'
body += [f'<path d="{d}" fill="{STONE}" stroke="{INK}" stroke-width="2"/>']
at = lambda i: (x0+(i-.5)*sx, y0-i*sy)                                         # noqa: E731   the middle of step i
gx, gy = at(5)
ox, oy = at(7)
body += [person(GUIDE, gx-2, gy, .86, 1, 12), person('oliver', ox, oy, .82, -1, 10)]
bx, by = gx+40, gy-83
body += [f'<path d="M{bx-20} {by-8} h40 l-6 22 h-28 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', f'<ellipse cx="{bx-7}" cy="{by-11}" rx="11" ry="7" fill="#d9a65a" stroke="{INK}" stroke-width="1.2"/><ellipse cx="{bx+8}" cy="{by-12}" rx="10" ry="7" fill="#d9a65a" stroke="{INK}" stroke-width="1.2"/>']
body += [f'<path d="M{ox+10} {oy-62} l22 4 l2 34 l-26 2 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M{ox+12} {oy-61} l9 13 l11 -9" fill="none" stroke="{INK}" stroke-width="1.3"/>']
body += [arrow(110, 296, 178, 253, BLUE, 5, 16), arrow(470, 40, 402, 82, RED, 5, 16)]
cx, cy = at(1)
body += [cat(cx-62, y0, .8)]
save('2-stairs.svg', W, H, body, 'On a narrow stair an old man with a bread basket goes up and a boy with a bag of letters comes down. They stand in front of each other in the middle')

# 3: two days in one picture
W, H = 640, 440
X, Y = lambda t: 74+(t-480)*536/480, lambda p: 384-p*5.4
body = [f'<rect x="{X(620):.1f}" y="{Y(32):.1f}" width="{X(685)-X(620):.1f}" height="{Y(16)-Y(32):.1f}" fill="{GOLD}" opacity=".5" stroke="{INK}" stroke-width="1.6"/>']
body += [line(74, Y(p), 610, Y(p), SOFT, 1.4) for p in nums['POLES']]+[text(56, Y(p)+6, str(p), 19, INK, 'end') for p in nums['POLES']]
body += [line(X(t), Y(0), X(t), Y(0)+7, INK, 1.6) for t in range(480, 961, 60)]+[text(X(t), Y(0)+28, str(t//60), 19) for t in range(480, 961, 120)]
for times, c in ((nums['UP'], BLUE), (nums['DOWN'], RED)):
    pts = [(X(t), Y(p)) for t, p in zip(times, nums['POLES'], strict=True)]
    body += ['<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f'" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>']+[f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{c}"/>' for x, y in pts]
body += [arrow(X(486), Y(9), X(520), Y(15), BLUE, 3), arrow(X(500), Y(66)+4, X(530), Y(58)-8, RED, 3), line(74, Y(0), 74, Y(66), INK, 2), line(74, Y(0), 616, Y(0), INK, 2)]
save('3-days.svg', W, H, body, 'A picture with the hours from 8 to 16 and the poles from 0 to 64. A blue line goes up, a red line goes down, and they cross in a yellow box between pole 16 and pole 32')

# 4: the strip beside the path
W, H, L, U = 640, 250, 40, 560/64
a, b = 14, 40                                                                 # the strip lies from pole 14 to pole 40, so mark p lies at a+p*(b-a)/64
fix = a/(1-(b-a)/64)
assert abs(a+fix*(b-a)/64-fix) < 1e-9
body = [f'<rect width="{W}" height="{H}" fill="{SNOW}"/>', line(L, 186, L+64*U, 186, INK, 3)]
body += [line(L+p*U, 186, L+p*U, 168 if p % 16 == 0 else 176, WOOD, 4) for p in range(0, 65, 4)]+[text(L+p*U, 216, str(p), 19) for p in (0, 16, 32, 48, 64)]
xa, xb = L+a*U, L+b*U
body += [f'<rect x="{xa}" y="84" width="{xb-xa}" height="46" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>']
for p in range(0, 65, 16):
    x = xa+p*(xb-xa)/64
    body += [line(x, 130, x, 118, INK, 2), text(x+(9 if p == 0 else -9 if p == 64 else 0), 110, str(p), 16)]
    body += [line(x, 134, L+p*U, 164, SOFT, 2)]
xf = L+fix*U
body += [line(xf, 60, xf, 186, RED, 3), f'<circle cx="{xf:.1f}" cy="186" r="7" fill="{RED}"/>', f'<circle cx="{xf:.1f}" cy="124" r="5" fill="{RED}"/>', arrow(xf, 30, xf, 56, RED, 3, 12)]
save('4-strip.svg', W, H, body, 'A small strip with marks from 0 to 64 lies beside a long path with the same marks. At one place, drawn in red, both have the same mark')

# the play on paper: a square with two lines
W, H = 620, 260
body = [f'<rect x="190" y="24" width="240" height="212" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
body += [f'<path d="M190 236 C250 220 240 120 300 130 S350 170 430 60" fill="none" stroke="{BLUE}" stroke-width="4"/>', f'<path d="M190 24 C230 40 236 90 290 100 S330 200 400 236" fill="none" stroke="{RED}" stroke-width="4"/>']
body += [text(160, 238, '1', 24, BLUE), text(160, 42, '2', 24, RED), text(464, 140, '?', 40, GOLD), f'<circle cx="190" cy="236" r="6" fill="{BLUE}"/>', f'<circle cx="190" cy="24" r="6" fill="{RED}"/>']
save('play-still.svg', W, H, body, 'A square. One line starts at the bottom left and one at the top left, and they cross')
