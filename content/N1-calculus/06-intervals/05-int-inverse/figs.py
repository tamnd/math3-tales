"""The pictures of N1 6.5: the light in front of the hump, the folded page, the path on its side, and the hut below the snow."""
import runpy
from pathlib import Path

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

nums = runpy.run_path(str(Path(__file__).parent/'sums.py'))
Hs, GAP, height, back = nums['H'], nums['GAP'], nums['height'], nums['back']
SKY, SNOW = '#dce6ee', '#f6f8fa'


def flag(x, y, s=1.0):
    """A red flag on a pole; (x, y) is the foot."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M0 0 V-62" stroke="{WOOD}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M2 -61 q10 -6 19 0 t19 0 v22 q-10 6 -19 0 t-19 0 Z" fill="{RED}" stroke="{INK}" stroke-width="1.4"/></g>')


def lamp(x, y, r, c=GOLD):
    """A lamp with a round glow."""
    return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*k}" fill="{c}" opacity="{o}"/>' for k, o in ((2.6, .18), (1.7, .3), (1, 1)))


# 1: the light must be in front of the hump
W, H = 640, 350
X, Y = lambda m: 58+m*.505, lambda h: 318-(h-800)*1.12
pts = [(X(i*GAP), Y(float(Hs[i]))) for i in range(37)]
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 {Y(800)} L'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' L{W} {pts[-1][1]:.1f} V{H} H0 Z" fill="{SNOW}" stroke="{INK}" stroke-width="2"/>']
ex, ey = 44, Y(800)-22
hx, hy = X(676), Y(1000)-9
gx, gy = X(992), Y(1000)-9
t = .74
body += [line(ex, ey, hx, hy, RED, 2.6), line(ex, ey, ex+(gx-ex)*t, ey+(gy-ey)*t, INK, 1.8, 'stroke-dasharray="6 6"')]
body += [f'<rect x="8" y="{Y(800)-34}" width="46" height="34" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M0 {Y(800)-32} L31 {Y(800)-58} L62 {Y(800)-32} Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.8"/>', f'<rect x="38" y="{ey-6}" width="12" height="12" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>']
body += [lamp(hx, hy, 8), f'<circle cx="{gx}" cy="{gy}" r="8" fill="#8f9aa2" stroke="{INK}" stroke-width="1.4"/>', flag(X(832), Y(1026), .9)]
body += [text(gx+16, gy-10, '?', 30, INK, 'start'), text(hx-14, hy-26, '1000', 21, RED, 'end'), text(gx+4, gy+48, '1000', 21)]
save('1-behind.svg', W, H, body, 'A line goes from the window of the house to a lamp on the near side of the hump. Another line, to a place behind the hump, ends in the snow')

# 2: the page, folded at the flag
W, H = 640, 330
X, Y = lambda m: 40+(m-512)*1.09, lambda h: 270-(h-945)*2.55
near = [(X(i*GAP), Y(float(Hs[i]))) for i in range(16, 27)]
far = [(X(i*GAP), Y(float(Hs[i]))) for i in range(26, 33)]
xf, y7 = X(832), Y(1007)
poly = lambda p, c: f'<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in p)+f'" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'   # noqa: E731, F541
body = [f'<rect x="20" y="16" width="{xf-20:.1f}" height="266" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M{xf:.1f} 16 L614 34 V264 L{xf:.1f} 282 Z" fill="#e4e2da" stroke="{INK}" stroke-width="1.6"/>']
body += [line(30, y7, 604, y7, RED, 2.4, 'stroke-dasharray="7 6"'), poly(near, BLUE), poly(far, '#7d8890'), line(xf, 10, xf, 290, INK, 2.2, 'stroke-dasharray="3 5"'), flag(xf, Y(1026), .55)]
for m, c in ((704, GOLD), (960, '#cfcac0')):
    body += [line(X(m), y7, X(m), 282 if m == 704 else 268, INK, 1.6, 'stroke-dasharray="4 5"'), f'<circle cx="{X(m):.1f}" cy="{y7:.1f}" r="9" fill="{c}" stroke="{INK}" stroke-width="2"/>', text(X(m), 312, str(m), 22)]
body += [text(30, y7-10, '1007', 22, RED, 'start')]
save('2-fold.svg', W, H, body, 'The hump on a page that is folded at the flag. The dashed line at 1007 meets the front half at 704 and the back half at 960')

# 3: the path, and the path on its side
W, H, S = 640, 340, 236
u = lambda m: (m-512)/320*S                                                    # noqa: E731
v = lambda h: (float(h)-945)/85*S                                              # noqa: E731
L1, L2, B = 62, 384, 282
body = [f'<rect x="{x}" y="{B-S}" width="{S}" height="{S}" fill="{PAPER}" stroke="{SOFT}" stroke-width="1.6"/>' for x in (L1, L2)]
path = [(i*GAP, Hs[i]) for i in range(16, 27)]
body += [poly([(L1+u(m), B-v(h)) for m, h in path], BLUE), poly([(L2+v(h), B-u(m)) for m, h in path], GREEN)]
p, q = (L1+u(676), B-v(1000)), (L2+v(1000), B-u(676))
body += [arrow(p[0], B, p[0], p[1]+8, RED, 3, 11), arrow(p[0], p[1], L1+4, p[1], RED, 3, 11), arrow(q[0], B, q[0], q[1]+8, RED, 3, 11), arrow(q[0], q[1], L2+4, q[1], RED, 3, 11)]
body += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>' for x, y in (p, q)]
body += [text(p[0], B+30, '676', 23), text(L1-6, p[1]+8, '1000', 23, RED, 'end'), text(q[0], B+30, '1000', 23, RED), text(L2-6, q[1]+8, '676', 23, INK, 'end')]
save('3-mirror.svg', W, H, body, 'On the left an arrow goes from 676 up to the path and then to the height 1000. On the right the path lies on its side, and an arrow goes from 1000 to the place 676')

# 4: the hut below the snow
W, H, T = 640, 440, 170
NIGHT, BLUESNOW = '#26344a', '#8fa3bb'
cx = 408
body = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>']+[f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}"/>' for x, y, r in ((60, 40, 1.8), (150, 22, 1.4), (250, 58, 1.8), (330, 26, 1.4), (470, 44, 1.8), (560, 22, 1.4), (600, 76, 1.8), (110, 86, 1.4))]
body += [f'<path d="M0 {T+8} C120 {T-6} 260 {T+4} 380 {T} S560 {T-8} 640 {T+4} V{H} H0 Z" fill="{BLUESNOW}" stroke="{INK}" stroke-width="1.6"/>']
body += [f'<path d="M{cx-26-k*15} {T+1} L{cx-88-k*7} 286 H{cx+88+k*7} L{cx+26+k*15} {T+1} Z" fill="#f2cf6b" opacity="{o}"/>' for k, o in ((3, .22), (1.6, .3), (0, .45))]
body += [f'<path d="M{cx-118} 292 L{cx} 226 L{cx+118} 292 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', f'<rect x="{cx-100}" y="290" width="200" height="126" fill="#f7e3a8" stroke="{INK}" stroke-width="2.4"/>', f'<rect x="{cx-9}" y="226" width="18" height="66" fill="#f7e3a8" opacity=".85"/>']
body += [line(0, 416, W, 416, INK, 2), f'<rect x="{cx-6}" y="372" width="84" height="7" fill="{WOOD}" stroke="{INK}"/>', line(cx+4, 379, cx+4, 416, WOOD, 5), line(cx+68, 379, cx+68, 416, WOOD, 5), lamp(cx+36, 354, 13), f'<rect x="{cx+27}" y="364" width="18" height="8" fill="{INK}"/>']
body += [person(('nell', dict(coat='#a5533f', hair='#d9d5cb', h=112)), cx-46, 415, .78, 1, 150)]
body += [f'<ellipse cx="{cx}" cy="{T+27}" rx="6" ry="9" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>', line(cx, T+36, cx, 300, WOOD, 4.5)]
body += [cat(cx, T+3, .62, '#15181d'), person('oliver', 206, T+3, .6, 1, 20), person('alice', 254, T+2, .6, 1, 20), person('abel', 150, T+4, .6, 1), person(('bernard', dict(coat='#5d6b4a', hair='#cfcac0', h=138)), 92, T+6, .6, 1)]
save('4-glow.svg', W, H, body, 'Night. A cat sits on the snow, and the snow under it shines yellow. Below it stands a hut with a lamp, and a woman pushes a wooden spoon up through the snow')

# the play on paper
W, H, S = 620, 230, 180
body = [f'<rect x="{x}" y="20" width="{S}" height="{S}" fill="{PAPER}" stroke="{SOFT}" stroke-width="1.6"/>' for x in (60, 360)]
g = [(i/64*S, (float(Hs[i])-790)/520*S) for i in range(65)]
body += [poly([(60+x, 200-y) for x, y in g], BLUE), poly([(360+y, 200-x) for x, y in g], RED), arrow(258, 110, 342, 110, INK, 3, 12)]
xx = 360+(1000-790)/520*S
body += [line(xx, 14, xx, 206, INK, 2, 'stroke-dasharray="5 5"')]+[f'<circle cx="{xx:.1f}" cy="{200-m/2048*S:.1f}" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>' for m in (676, 992, 1356)]
body += [cat(588, 212, .4)]
save('play-still.svg', W, H, body, 'A path from left to right, and the same path on its side. An upright ruler touches the second one three times')
