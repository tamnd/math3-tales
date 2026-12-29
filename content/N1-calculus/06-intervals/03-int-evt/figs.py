"""The pictures of N1 6.3: three paths without a highest point, the crumbs, the fog, and a closed interval."""
from math import cos, pi, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, STONE, CLOUD = '#dce6ee', '#f6f8fa', '#b9b6ad', '#eef1f3'
GUIDE = ('bernard', dict(coat='#5d6b4a', hair='#cfcac0', h=138))


def flag(x, y, s=1.0, c=RED):
    """A flag on a pole; (x, y) is the foot."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M0 0 V-62" stroke="{WOOD}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M2 -61 q10 -6 19 0 t19 0 v22 q-10 6 -19 0 t-19 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/></g>')


# 1: the edge, the stone and the needle
W, H = 640, 330
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>']
body += [f'<path d="M10 270 L178 128 L172 160 L186 190 L176 {H} H10 Z" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/>', f'<circle cx="184" cy="123" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
body += [flag(60, 228, .5, '#e3a79b'), flag(112, 184, .5, '#e3a79b'), flag(148, 153, .5, '#e3a79b'), flag(168, 137, .66)]
body += [f'<path d="M226 270 L384 136 V182 H416 V{H} H226 Z" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/>', f'<circle cx="384" cy="130" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
body += [flag(280, 224, .5, '#e3a79b'), flag(330, 182, .5, '#e3a79b'), person(GUIDE, 407, 182, .4, -1)]
pts, left, h = [(446, 300)], 160.0, 300.0
for _ in range(9):
    left, h = left/2, h-32
    pts.append((606-left, h))
body += [f'<path d="M446 {H} L'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' L606 0 V{H} Z" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/>']
body += [flag(pts[1][0], pts[1][1], .5, '#e3a79b'), flag(pts[2][0], pts[2][1], .5, '#e3a79b'), flag(pts[3][0], pts[3][1], .5, '#e3a79b'), flag(pts[4][0], pts[4][1], .56)]
body += [line(206, 20, 206, 310, SOFT, 2), line(431, 20, 431, 310, SOFT, 2)]
save('1-three.svg', W, H, body, 'Three rocks with flags. At the first one the last stone is missing, at the second one the last stone has sunk, and the third one rises without an end')

# 2: the strip with the crumbs
W, H, L, R = 640, 400, 60, 580
at = lambda t: L+t*(R-L)                                                       # noqa: E731
c = .625
crumbs = [.12, .9, .33, .78, .47]+[c+(-1)**k*.21*.72**k for k in range(1, 15)]
body = [f'<rect width="{W}" height="{H}" fill="#e8dcc4"/>', f'<rect y="214" width="{W}" height="{H-214}" fill="{WOOD}"/>', line(0, 214, W, 214, INK, 2)]
body += [person(GUIDE, 150, 214, .98, 1, 26), person('oliver', 480, 214, .98, -1, 24), person('alice', 560, 214, .98, -1)]
body += [f'<rect x="0" y="206" width="{W}" height="16" fill="#8a6a45" stroke="{INK}" stroke-width="1.6"/>']
body += [f'<path d="M250 206 q0 -46 52 -46 q52 0 52 46 Z" fill="#d9a65a" stroke="{INK}" stroke-width="1.8"/>', line(282, 170, 290, 186, INK, 1.8), line(304, 166, 310, 184, INK, 1.8), line(326, 171, 330, 187, INK, 1.8)]
body += [f'<rect x="{L-22}" y="270" width="{R-L+44}" height="58" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', line(L, 270, L, 328, INK, 3), line(R, 270, R, 328, INK, 3), text(L, 356, '16', 22, PAPER), text(R, 356, '32', 22, PAPER)]
body += [f'<ellipse cx="{at(t):.1f}" cy="{299+(9 if k % 2 else -9)*(1 if k < 9 else .5):.1f}" rx="{max(3.4, 6-k*.18):.1f}" ry="{max(2.6, 4.6-k*.14):.1f}" fill="#b97f36" stroke="{INK}" stroke-width=".9"/>' for k, t in enumerate(crumbs)]
body += [arrow(at(c), 376, at(c), 334, RED, 5, 15)]
save('2-crumbs.svg', W, H, body, 'A table with a loaf. A strip of paper from 16 to 32 lies on it, with crumbs. The crumbs crowd at one place, and a red arrow points at it')

# 3: the lamp in the fog
W, H = 640, 360
f = lambda x: 250-46*sin(pi*(x-20)/600)-16*cos(2*pi*(x-90)/118)-(34 if 380 < x < 500 else 0)*sin(pi*(x-380)/120)          # noqa: E731
ground = [(x, f(x)) for x in range(0, W+1, 5)]
gx = max(range(150, 260), key=lambda x: -f(x))
body = [f'<rect width="{W}" height="{H}" fill="#cfd8de"/>', '<path d="M'+' L'.join(f'{x} {y:.1f}' for x, y in ground)+f' V{H} H0 Z" fill="#e3e9ed" stroke="#aab5bd" stroke-width="2"/>']
body += [f'<defs><clipPath id="lamp"><circle cx="{gx}" cy="{f(gx)-34:.1f}" r="112"/></clipPath></defs>', f'<circle cx="{gx}" cy="{f(gx)-34:.1f}" r="112" fill="#fdf3cf"/>']
body += ['<g clip-path="url(#lamp)"><path d="M'+' L'.join(f'{x} {y:.1f}' for x, y in ground)+f' V{H} H0 Z" fill="#ffffff" stroke="{INK}" stroke-width="2.4"/></g>']
body += [flag(gx, f(gx)+4, 1.25), person(GUIDE, gx-44, f(gx-44)+2, .52, 1, 26), person('oliver', gx+44, f(gx+44)+2, .52, -1, 20), person('alice', gx+70, f(gx+70)+2, .52, 1)]
best = max(range(380, 500), key=lambda x: -f(x))
assert f(best) < f(gx)-20
body += [text(best, f(best)-22, '?', 44, '#8b98a2')]+[text(x, f(x)-20, '?', 26, '#a3afb8') for x in (325, 562)]
save('3-fog.svg', W, H, body, 'Waves of snow in the fog. A lamp shows one wave with the flag and three people. A higher wave is outside the light')

# 4: the cubic on a closed interval
W, H = 640, 400
X, Y = lambda x: 350+x*108, lambda y: 200-y*78
curve = [(X(-2+k*.05), Y((-2+k*.05)**3-3*(-2+k*.05))) for k in range(81)]
body = [line(X(-2), Y(0), X(2), Y(0), INK, 2), line(X(-2), Y(2), X(2), Y(2), SOFT, 2, 'stroke-dasharray="7 6"'), line(X(-2), Y(-2), X(2), Y(-2), SOFT, 2, 'stroke-dasharray="7 6"')]
body += [f'<rect x="70" y="{Y(2)}" width="14" height="{Y(-2)-Y(2)}" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>', line(84, Y(2), X(-2), Y(2), GOLD, 2, 'stroke-dasharray="3 6"'), line(84, Y(-2), X(-2), Y(-2), GOLD, 2, 'stroke-dasharray="3 6"')]
body += [text(54, Y(2)+7, '2', 22, INK, 'end'), text(54, Y(-2)+7, '−2', 22, INK, 'end')]
body += ['<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in curve)+f'" fill="none" stroke="{BLUE}" stroke-width="5"/>']
for x, y, col in ((-1, 2, RED), (2, 2, RED), (1, -2, BLUE), (-2, -2, BLUE)):
    body += [f'<circle cx="{X(x)}" cy="{Y(y)}" r="9" fill="{col}" stroke="{INK}" stroke-width="1.6"/>']
body += [line(X(v), Y(0)-7, X(v), Y(0)+7, INK, 2) for v in (-2, -1, 1, 2)]+[text(X(v)+(16 if v > 0 else -4), Y(0)+(30 if v > 0 else -14), str(v).replace('-', '−'), 20) for v in (-2, -1, 1, 2)]
save('4-closed.svg', W, H, body, 'A curve between −2 and 2. It has its largest value 2 at −1 and at the right end, and its smallest value −2 at 1 and at the left end')

# the play on paper
W, H = 620, 230
body = [f'<rect width="{W}" height="{H}" fill="#dfe6ea"/>', line(50, 196, 570, 196, INK, 2)]
for x, y in ((90, 170), (170, 142), (260, 96), (470, 150)):
    body += [line(x, 196, x, y, SOFT, 3), f'<circle cx="{x}" cy="{y}" r="6" fill="{BLUE}"/>']
body += [line(340, 196, 340, 78, SOFT, 3), flag(340, 78, .9), text(410, 100, '?', 40, '#8b98a2'), text(215, 90, '?', 30, '#8b98a2'), text(530, 130, '?', 30, '#8b98a2'), cat(560, 196, .5)]
save('play-still.svg', W, H, body, 'Four measured places and a flag in the fog, with question marks between them')
