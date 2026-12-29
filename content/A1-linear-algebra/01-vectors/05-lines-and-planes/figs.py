"""The pictures of A1 1.5. The roads start at two windows 45 metres above the river, 10 metres apart, and are computed from the numbers of the two tubes."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

NIGHT, HILL, STONE, ROOM, BRASS = '#1d2a44', '#101a2e', '#e9e2d2', '#cdbf9f', '#c9a045'
HENRY = ('abel', dict(coat='#3d5a66', hair='#4a3a2c', h=158))


def glow(x, y, r=3.5, c='#ffe9a8'):
    return f'<circle cx="{x}" cy="{y}" r="{r*4}" fill="{c}" opacity=".16"/><circle cx="{x}" cy="{y}" r="{r*2.2}" fill="{c}" opacity=".3"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fff8dc"/>'


def star(x, y, r=7):
    return f'<path d="M{x-r} {y} H{x+r} M{x} {y-r} V{y+r}" stroke="#ffe9a8" stroke-width="1.3" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="2.8" fill="#fff8dc"/>'


def window(x, y, w, h, inside, name):
    """A window with a round top; (x, y) is the middle of its sill."""
    p = f'M{x-w/2} {y} V{y-h+w/2} A{w/2} {w/2} 0 0 1 {x+w/2} {y-h+w/2} V{y} Z'
    g = f'<clipPath id="{name}"><path d="{p}"/></clipPath><g clip-path="url(#{name})"><rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" fill="{NIGHT}"/>{inside}</g>'
    return g+f'<path d="{p}" fill="none" stroke="{PAPER}" stroke-width="7"/><rect x="{x-w/2-9}" y="{y-2}" width="{w+18}" height="9" fill="{PAPER}"/>'


def tube(x1, y1, x2, y2):
    return line(x1, y1, x2, y2, INK, 13)+line(x1, y1, x2, y2, BRASS, 10)+f'<circle cx="{(x1+x2)/2}" cy="{(y1+y2)/2}" r="4" fill="{INK}"/>'


# ---- 1: two windows, two tubes and two lights
SILL = 268
b = [f'<rect width="760" height="430" fill="{ROOM}"/>', '<path d="M0 0 H760 V70 C560 6 200 6 0 70 Z" fill="#4f7266"/>', '<rect y="352" width="760" height="78" fill="#a98a62"/>', '<path d="M0 378 H760 M0 404 H760" stroke="#8d7150" stroke-width="1.4"/>']
low = f'<path d="M100 204 Q160 190 220 200 T320 196 V280 H100 Z" fill="{HILL}"/><path d="M120 250 q14 -12 28 0 q14 -12 28 0 q14 -12 28 0 q14 -12 28 0 V280 H120 Z" fill="#27402f"/>'+glow(206, 256)
high = f'<path d="M530 204 Q590 192 640 204 T760 200 V280 H530 Z" fill="{HILL}"/><path d="M548 256 q14 -12 28 0 q14 -12 28 0 q14 -12 28 0 q14 -12 28 0 V280 H548 Z" fill="#27402f"/>'+star(584, 172)
b += [window(180, SILL, 116, 170, low, 'a'), window(580, SILL, 116, 170, high, 'b')]
b += [line(350, 384, 380, 250, INK, 6), line(410, 384, 380, 250, INK, 6), line(380, 392, 380, 250, INK, 6), line(322, 300, 446, 158, INK, 34), line(322, 300, 446, 158, BRASS, 29), line(314, 309, 326, 296, INK, 18)]
b += [person(HENRY, 492, 404, 1, -1, 32), f'<rect x="447" y="298" width="7" height="24" fill="{PAPER}" stroke="{INK}"/>', glow(450.5, 292, 3)]
b += [f'<path d="M58 346 H142 V404 H58 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', line(58, 366, 142, 366, '#7c5d38'), line(58, 386, 142, 386, '#7c5d38')]
b += [person('alice', 98, 346, 1.12, 1, 24), tube(126, 240, 176, 252), person('oliver', 672, 404, 1.12, -1, 42), tube(632, 268, 596, 238)]
b += [person('clara', 268, 408, 1, 1, 24), f'<path d="M303 324 h18 l-3 15 h-12 Z" fill="{BLUE}" stroke="{INK}"/>']
save('1-windows.svg', 760, 430, b, 'A round room at night. Alice aims a brass tube out of the left window at a lamp low beside a hedge. Oliver aims out of the right window at a light above the far hills. Henry with a candle and Clara with her cup stand beside the telescope')

# ---- 2: the map. Forward is to the right, and the way to the right goes down the page, six times larger
LW, RW, AD, OD = (0, 0, 45), (10, 0, 45), (1, 10, -2), (1, 20, 1)


def on(p, d, t):
    return tuple(u+t*v for u, v in zip(p, d, strict=True))


def m(p):
    return 70+2.2*p[1], 58+7*p[0]


def dots(p, d, n, c, view, r=2.6):
    return ''.join(f'<circle cx="{view(on(p, d, t))[0]:.1f}" cy="{view(on(p, d, t))[1]:.1f}" r="{r}" fill="{c}"/>' for t in range(1, n))


X, Y = m((20, 200, 0))
b = ['<rect width="720" height="300" fill="#efe6d0"/>', '<path d="M0 0 H54 Q78 80 58 160 T64 300 H0 Z" fill="#c9cfa8"/>', '<path d="M150 0 Q176 90 152 170 T170 300 H236 Q222 210 240 140 T226 0 Z" fill="#bcd3dd"/>']
b += [f'<path d="M262 22 H700 V282 H262 Z" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>']
for p, d, n, c in ((LW, AD, 26, GOLD), (RW, OD, 13, BLUE)):
    b += [line(*m(p), *m(on(p, d, n)), c, 3), dots(p, d, n, c, m), f'<circle cx="{m(p)[0]}" cy="{m(p)[1]}" r="7" fill="{c}" stroke="{INK}" stroke-width="1.6"/>']
b += [line(X-13, Y-13, X+13, Y+13, RED, 5), line(X-13, Y+13, X+13, Y-13, RED, 5), text(X, Y+40, '(20, 200)', 17, RED), text(40, 62, '(0, 0)', 14), text(38, 146, '(10, 0)', 14), text(300, 98, '(1, 10)', 15, '#8d6a14'), text(300, 200, '(1, 20)', 15, BLUE)]
save('2-map.svg', 720, 300, b, 'The map from above. Two straight roads start at two windows, cross the river and the wall, and cross each other inside the white garden at the point (20, 200)')


# ---- 3: the same two roads in space, with their shadows on the map
def sp(p):
    return 60+2.35*p[1]+4.2*p[0], 330+4.2*p[0]-4.6*p[2]


b = ['<rect width="760" height="440" fill="#f3f5f8"/>', f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in map(sp, ((-5, -10, 0), (-5, 245, 0), (25, 245, 0), (25, -10, 0))))}" fill="#fffef9" stroke="#cfc8b6"/>']
for p, d, n in ((LW, AD, 22), (RW, OD, 11)):
    q, e = on(p, d, 0), on(p, d, n)
    b += [line(*sp((q[0], q[1], 0)), *sp((e[0], e[1], 0)), '#b9b3a6', 4), line(*sp((q[0], q[1], 0)), *sp(q), SOFT, 2, 'stroke-dasharray="4 5"')]
u, v, g = sp((20, 200, 5)), sp((20, 200, 55)), sp((20, 200, 0))
b += [line(*g, *v, RED, 2.4, 'stroke-dasharray="6 6"')]
for p, d, n, c in ((LW, AD, 22, GOLD), (RW, OD, 11, BLUE)):
    b += [line(*sp(p), *sp(on(p, d, n)), c, 4), dots(p, d, n, c, sp, 3.4), f'<circle cx="{sp(p)[0]}" cy="{sp(p)[1]}" r="7" fill="{c}" stroke="{INK}" stroke-width="1.6"/>']
b += [line(g[0]-9, g[1]-7, g[0]+9, g[1]+7, RED, 3.4), line(g[0]-12, g[1]+3, g[0]+12, g[1]-3, RED, 3.4), f'<circle cx="{u[0]}" cy="{u[1]}" r="7" fill="{GOLD}" stroke="{INK}"/><circle cx="{v[0]}" cy="{v[1]}" r="7" fill="{BLUE}" stroke="{INK}"/>']
b += [text(u[0]+14, u[1]-10, '5', 20, '#8d6a14', 'start'), text(v[0]+14, v[1]-12, '55', 20, BLUE, 'start'), text((u[0]+v[0])/2+12, (u[1]+v[1])/2+6, '50', 20, RED, 'start'), text(sp(LW)[0]-12, sp(LW)[1]-12, '45', 17)]
save('3-space.svg', 760, 440, b, 'The two roads in space. One falls from 45 metres to 5 and the other rises to 55. Straight below them their grey shadows cross on the map, and at the crossing the roads are 50 metres apart')

# ---- 4: the experiment with two pencils under a lamp
def pencil(x1, y1, x2, y2, c):
    return line(x1, y1, x2, y2, INK, 11)+line(x1, y1, x2, y2, c, 8)+arrow(x2-(x2-x1)*.02, y2-(y2-y1)*.02, x2+(x2-x1)*.07, y2+(y2-y1)*.07, INK, 3, 14)


b = ['<rect width="600" height="330" fill="#f6efe0"/>', '<path d="M60 236 L470 206 L570 300 L130 322 Z" fill="#fffef9" stroke="#cfc8b6" stroke-width="1.5"/>']
b += [line(190, 286, 440, 236, '#a49d90', 9), line(230, 234, 420, 296, '#a49d90', 9)]
b += ['<path d="M270 0 H350 L372 34 H248 Z" fill="#4d7c5a" stroke="#3b3a36" stroke-width="1.6"/>', f'<circle cx="310" cy="38" r="13" fill="#fff3b8" stroke="{GOLD}"/>', '<path d="M250 40 L150 330 H500 L370 40 Z" fill="#fff3b8" opacity=".22"/>']
b += [pencil(190, 214, 420, 168, GOLD), pencil(232, 90, 404, 146, BLUE)]
b += [line(317, 118, 317, 189, RED, 2, 'stroke-dasharray="5 5"'), line(317, 194, 317, 260, SOFT, 2, 'stroke-dasharray="5 5"')]
save('4-pencils.svg', 600, 330, b, 'Two pencils under a lamp, one a hand above the other. They do not touch, and their shadows on the paper cross')

# ---- 5: the cloud on the hill
b = [f'<rect width="760" height="380" fill="{NIGHT}"/>']+[star(x, y, 4) for x, y in ((60, 50), (150, 96), (262, 40), (610, 46), (700, 110), (520, 84))]
b += ['<path d="M0 380 V330 C160 320 240 190 380 176 C520 190 600 320 760 330 V380 Z" fill="#20342c"/>']
b += [f'<rect x="330" y="112" width="100" height="70" fill="{STONE}"/><path d="M324 114 A56 50 0 0 1 436 114 Z" fill="#4f7266"/><path d="M352 170 v-22 a9 9 0 0 1 18 0 v22 Z M390 170 v-22 a9 9 0 0 1 18 0 v22 Z" fill="#ffd97a"/>']
puff = ((250, 186, 62), (318, 208, 70), (400, 202, 74), (480, 204, 66), (546, 214, 52), (200, 222, 48), (360, 160, 42), (430, 158, 44), (290, 160, 40))
b += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c3c9d2" opacity=".93"/>' for x, y, r in puff]+['<rect x="160" y="212" width="432" height="58" rx="29" fill="#c3c9d2"/>', '<path d="M352 170 v-22 a9 9 0 0 1 18 0 v22 Z M390 170 v-22 a9 9 0 0 1 18 0 v22 Z" fill="#ffd97a" opacity=".35"/>']
save('5-cloud.svg', 760, 380, b, 'Night. A grey cloud sits on the hill like a hen, and only the cap of the observatory and two weak yellow windows can be seen')


# ---- the still picture of the play: the eye half way down
def pv(p, e=.7):
    return 26+1.62*p[1], 60*e+200*(1-e*e)**.5+6*p[0]*e-3.2*p[2]*(1-e*e)**.5


b = ['<rect width="460" height="300" fill="#f3f5f8"/>']
for p, d, n, c, k in ((LW, AD, 26, GOLD, 20), (RW, OD, 13, BLUE, 10)):
    b += [line(*pv(p), *pv(on(p, d, n)), c, 3.4), dots(p, d, n, c, pv, 2.4), f'<circle cx="{pv(p)[0]:.1f}" cy="{pv(p)[1]:.1f}" r="6" fill="{c}" stroke="{INK}"/>', glow(*[round(z, 1) for z in pv(on(p, d, k))], 4, c)]
b += [line(*pv(on(LW, AD, 20)), *pv(on(RW, OD, 10)), RED, 2, 'stroke-dasharray="5 5"')]
save('play-still.svg', 460, 300, b, 'Two roads seen half from above. A dashed red line joins the two lamps on them')
