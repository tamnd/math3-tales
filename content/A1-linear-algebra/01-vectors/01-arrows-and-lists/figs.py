"""The pictures of A1 1.1. On the maps one metre is K pixels, east is right and north is up."""
from math import cos, sin

from kit import BLUE, GOLD, GREEN, HULL, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

RIVER, BANK, STONE, IRIS = '#cfe4ec', '#dfe8cf', '#c9c5ba', '#5b5bd6'


def iris(x, y, s=1.0):
    g = line(x, y, x, y-16*s, GREEN, 1.8*s)
    return g + ''.join(f'<ellipse cx="{x+dx*s:.1f}" cy="{y-18*s+dy*s:.1f}" rx="{2.6*s:.1f}" ry="{4*s:.1f}" fill="{IRIS}"/>' for dx, dy in ((-3, 1), (3, 1), (0, -3)))


def reeds(x, y, s=1.0, n=9):
    g = ''
    for i in range(n):
        u = x+(i-n/2)*6*s; h = (24+7*sin(i*2.3))*s; lean = 3*cos(i*1.7)*s
        g += line(u, y, u+lean, y-h, '#7d8f4e', 2*s)
        if i % 2: g += f'<ellipse cx="{u+lean:.1f}" cy="{y-h:.1f}" rx="{1.9*s:.1f}" ry="{5*s:.1f}" fill="#7a4a2b"/>'
    return g


def willow(x, y, s=1.0):
    g = f'<rect x="{x-3*s:.1f}" y="{y-34*s:.1f}" width="{6*s:.1f}" height="{34*s:.1f}" fill="{WOOD}"/>'
    for i in range(9):
        u = (i-4)*5.5*s
        g += f'<path d="M{x:.1f} {y-34*s:.1f} C{x+u*.6:.1f} {y-50*s:.1f} {x+u:.1f} {y-44*s:.1f} {x+u*1.15:.1f} {y-9*s:.1f}" fill="none" stroke="#86a061" stroke-width="{3.6*s:.1f}" stroke-linecap="round"/>'
    return g


def gate(x, y, w, h, n=5, c=INK, lw=2.0):
    """An iron gate with an arch; (x, y) is the middle of its foot."""
    g = f'<path d="M{x-w/2} {y} V{y-h*.7:.1f} Q{x-w/2} {y-h} {x} {y-h} Q{x+w/2} {y-h} {x+w/2} {y-h*.7:.1f} V{y}" fill="none" stroke="{c}" stroke-width="{lw*1.5}"/>'
    for i in range(1, n+1):
        u = -w/2+i*w/(n+1)
        g += line(x+u, y, x+u, y-h*(.72+.27*(1-(2*u/w)**2)), c, lw)
    return g + line(x-w/2, y-h*.38, x+w/2, y-h*.38, c, lw)


def skiff(x, y, s=1.0):
    """A rowing boat from the side, bow to the right."""
    return (f'<path d="M{x-62*s:.1f} {y-20*s:.1f} L{x+70*s:.1f} {y-24*s:.1f} C{x+60*s:.1f} {y-4*s:.1f} {x+48*s:.1f} {y+2*s:.1f} {x+34*s:.1f} {y+2*s:.1f} L{x-46*s:.1f} {y+2*s:.1f} Z" '
            f'fill="{HULL[0]}" stroke="{INK}" stroke-width="1.5"/>' + line(x-60*s, y-13*s, x+66*s, y-17*s, '#fff', 2))


def hull(x, y, s=1.0, c=HULL[0]):
    """The same boat from above; the bow points north."""
    return (f'<path d="M{x} {y-13*s:.1f} C{x+7*s:.1f} {y-5*s:.1f} {x+6*s:.1f} {y+6*s:.1f} {x+4*s:.1f} {y+10*s:.1f} L{x-4*s:.1f} {y+10*s:.1f} C{x-6*s:.1f} {y+6*s:.1f} {x-7*s:.1f} {y-5*s:.1f} {x} {y-13*s:.1f} Z" '
            f'fill="{c}" stroke="{INK}" stroke-width="1.2"/>' + line(x-10*s, y+3*s, x+10*s, y+3*s, INK, 1.4))


def core(x, y, s=1.0):
    g = f'<path d="M{x-5*s:.1f} {y-7*s:.1f} Q{x:.1f} {y-4*s:.1f} {x+5*s:.1f} {y-7*s:.1f} Q{x:.1f} {y:.1f} {x+5*s:.1f} {y+7*s:.1f} Q{x:.1f} {y+4*s:.1f} {x-5*s:.1f} {y+7*s:.1f} Q{x:.1f} {y:.1f} {x-5*s:.1f} {y-7*s:.1f} Z" fill="#f3e3b0" stroke="{INK}" stroke-width="1"/>'
    return g + line(x, y-6*s, x+2*s, y-11*s, INK, 1.4)


def waves(points):
    return [f'<path d="M{x} {y} q7 -5 14 0 t14 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in points]


# ---- 1: the view from the village side
b = ['<rect width="760" height="400" fill="#eaf3f5"/>', '<path d="M0 118 C120 84 230 104 380 90 C520 78 640 104 760 86 V150 H0 Z" fill="#cbdab9"/>']
b += ['<rect x="341" y="84" width="78" height="86" fill="#e4ecd2"/>', '<path d="M372 170 C372 150 392 140 384 116 L390 116 C402 142 392 152 398 170 Z" fill="#fff"/>']
b += [iris(x, y, s) for x, y, s in ((348, 168, .9), (357, 160, .8), (364, 169, 1), (405, 168, 1), (412, 160, .8), (400, 154, .7), (354, 148, .6), (410, 146, .6))]
for x0, x1 in ((0, 341), (419, 760)):
    b.append(f'<rect x="{x0}" y="100" width="{x1-x0}" height="74" fill="{STONE}"/>')
    b.append(line(x0, 100, x1, 100, '#8f8b80', 5))
    for r in range(4):
        y = 102+18*r
        b.append(line(x0, y+18, x1, y+18, '#b3aea0', 1))
        b += [line(x, y, x, y+18, '#b3aea0', 1) for x in range(x0+(20 if r % 2 else 42), x1, 46)]
b += [gate(380, 172, 76, 92, 6), f'<circle cx="380" cy="137" r="6" fill="{GOLD}" stroke="{INK}"/><circle cx="380" cy="137" r="1.8" fill="{INK}"/>']
b += ['<rect y="172" width="760" height="170" fill="#a9cfdd"/>', '<rect y="172" width="760" height="7" fill="#8fbccc"/>']
b += [reeds(640, 184, 1.15, 14)]
b += waves(((40, 214), (180, 200), (300, 222), (480, 206), (690, 230), (90, 270), (250, 262), (700, 290), (560, 236)))
b += [arrow(70, 238, 132, 238, '#fff', 4, 13)]
b += ['<path d="M0 342 C90 326 180 334 250 336 L250 400 L0 400 Z" fill="#d9cfae"/>', '<path d="M0 342 C90 326 180 334 250 336 C400 340 600 350 760 338 V400 H0 Z" fill="#d9cfae"/>']
b += [f'<rect x="190" y="318" width="200" height="16" fill="{WOOD}" stroke="{INK}"/>'] + [line(x, 318, x, 334, '#7a5c36', 1) for x in range(215, 390, 25)]
b += [f'<rect x="{x}" y="334" width="9" height="26" fill="#7a5c36"/>' for x in (200, 290, 372)]
b += [line(248, 246, 160, 172, INK, 2.2), line(160, 172, 160, 236, INK, 1), '<circle cx="160" cy="238" r="4" fill="#c2410c"/>']
b += [person('abel', 268, 318, .78, -1, 26), person('alice', 356, 318, .84, 1, 34)]
b += ['<path d="M300 296 L326 296 L322 318 L304 318 Z" fill="#9aa6ad" stroke="#3b3a36"/>', '<path d="M301 296 C304 280 322 280 325 296" fill="none" stroke="#3b3a36" stroke-width="1.5"/>']
b += [core(414, 262, .9), '<path d="M402 278 q12 -7 24 0" fill="none" stroke="#fff" stroke-width="2"/>']
b += [line(520, 262, 470, 318, WOOD, 4), person('oliver', 512, 314, .8, -1, -20), cat(588, 290, .62), skiff(530, 314, 1.12), line(516, 276, 566, 322, WOOD, 4)]
save('1-gate.svg', 760, 400, b, 'A river between a village landing and a long grey wall with one gate; irises behind the gate; Oliver sits in a rowing boat and the black cat sits in the bow; reeds stand down the river')

# ---- the map
K = 2.7


def chart(ox, oy, w, x0, x1):
    top = oy-100*K
    g = [f'<rect x="{x0}" y="{top-34:.1f}" width="{x1-x0}" height="{100*K+76:.1f}" fill="{BANK}"/>', f'<rect x="{x0}" y="{top:.1f}" width="{x1-x0}" height="{100*K:.1f}" fill="{RIVER}"/>']
    g += [f'<rect x="{x0}" y="{top-9:.1f}" width="{x1-x0}" height="9" fill="{STONE}" stroke="#8f8b80"/>', f'<rect x="{ox-9}" y="{top-11:.1f}" width="18" height="13" fill="{PAPER}"/>', gate(ox, top+2, 18, 26, 3, INK, 1.4)]
    g += [iris(ox-22, top-12, .75), iris(ox-30, top-14, .6), iris(ox+22, top-12, .75), iris(ox+31, top-14, .6), reeds(ox+50*K+7, top+4, .8, 8)]
    g += [f'<rect x="{ox-10}" y="{oy-3}" width="20" height="16" fill="{WOOD}" stroke="{INK}"/>']
    return g


ox, oy = 210, 312
b = chart(ox, oy, 560, 0, 560)
b += waves(((30, 100), (90, 190), (40, 270), (440, 130), (480, 240), (420, 290))) + [arrow(420, 180, 490, 180, '#fff', 5, 15)]
b += [line(ox, oy, ox+50*K, oy-100*K, BLUE, 2, 'stroke-dasharray="2 6"')]
for t in range(0, 51, 10):
    x, y = ox+t*K, oy-2*t*K
    if t: b += [line(x, y+12, x, oy-18, INK, 1, 'stroke-dasharray="3 5"')]
    b += [core(x, oy-6, .85)]
    if t: b += [text(x, oy+22, f'{t} s' if t == 50 else f'{t}', 13)]
    b += [hull(x, y-(6 if t == 0 else 0), .95 if t in (0, 50) else .8, HULL[0] if t in (0, 50) else '#e79b7c')]
save('2-seconds.svg', 560, 354, b, 'A map of the river: the boat and the apple core after 0, 10, 20, 30, 40 and 50 seconds; the boat is always straight across from the core')

b = chart(ox, oy, 560, 0, 560) + [willow(ox-50*K, oy+30, 1.0)]
b += [arrow(420, 180, 490, 180, '#fff', 5, 15)]
b += [arrow(ox, oy, ox+50*K, oy-100*K, '#93b4f5', 5, 16), arrow(ox-50*K, oy, ox, oy-100*K, BLUE, 5.5, 17)]
for f in (.25, .5, .75):
    x, y = ox+50*K*f, oy-100*K*f
    b.append(arrow(x-8, y, x-50*K+16, y, INK, 1.4, 9))
b += [text(ox+50*K*.62+14, oy-100*K*.62+16, '(50, 100)', 15, '#4a74d8', 'start'), text(ox-50*K*.62-16, oy-100*K*.38-8, '(50, 100)', 15, BLUE, 'end')]
b += [text(ox, oy+30, '0', 13), text(ox-50*K+30, oy+30, '−50', 13)]
save('3-slide.svg', 560, 354, b, 'The arrow (50, 100) from the landing to the reeds, and the same arrow moved fifty metres to the west: now it goes from the willow to the gate')

# ---- 4: through the bars
b = [f'<rect width="620" height="400" fill="{STONE}"/>']
for r in range(10):
    b.append(line(0, 34*r, 620, 34*r, '#aaa596', 1.4)); b += [line(x, 34*r, x, 34*r+34, '#aaa596', 1.4) for x in range(28 if r % 2 else 66, 620, 78)]
arch = 'M180 330 V120 Q180 34 310 34 Q440 34 440 120 V330 Z'
b += [f'<path d="{arch}" fill="#dfeccb"/>', '<path d="M181 120 Q181 35 310 35 Q439 35 439 120 V150 H181 Z" fill="#dff0f5"/>', '<path d="M182 160 C220 126 262 140 300 132 C350 122 400 140 438 128 V210 H182 Z" fill="#8fae78"/>']
b += ['<path d="M262 330 C276 270 350 236 326 196 C318 184 344 178 366 176 L374 188 C352 190 350 194 356 206 C378 254 330 282 344 330 Z" fill="#fff"/>']
b += [iris(x, y, s) for x, y, s in ((196, 326, 1.9), (214, 312, 1.6), (236, 328, 1.8), (204, 280, 1.3), (232, 288, 1.4), (252, 270, 1.1), (276, 250, 1), (222, 254, 1), (256, 238, .9), (290, 226, .8), (366, 326, 1.9), (390, 312, 1.7),
      (416, 328, 1.8), (424, 290, 1.4), (398, 280, 1.3), (374, 288, 1.4), (384, 250, 1.1), (412, 256, 1.1), (380, 226, .9), (420, 226, .9), (300, 208, .7), (274, 212, .7))]
# the cat from behind, with its tail in the air
b += [f'<g transform="translate(318 292) scale(.98)" fill="{INK}"><path d="M-11 0 C-16 -22 -10 -34 0 -35 C10 -34 16 -22 11 0 Z"/><circle cx="0" cy="-37" r="9.5"/><path d="M-9 -41 L-8 -53 L-1 -46 Z M9 -41 L8 -53 L1 -46 Z"/>',
      f'<path d="M0 -16 C8 -34 -6 -52 4 -72" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M0 -14 C8 -34 -6 -52 4 -70" fill="none" stroke="#77736a" stroke-width="1"/>',
      f'<path d="M-7 -2 V7 M7 -2 V7" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>']
RUST = '#8a4a2f'
b += [f'<path d="{arch}" fill="none" stroke="{RUST}" stroke-width="9"/>', line(181, 236, 439, 236, RUST, 7)]
b += [line(x, 330, x, 34+h, RUST, 6) for x, h in ((212, 24), (246, 9), (278, 3), (358, 4), (390, 13), (416, 30))]
b += [f'<circle cx="416" cy="236" r="17" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="416" cy="233" r="4" fill="{INK}"/>', line(416, 234, 416, 244, INK, 3.4)]
b += ['<rect y="330" width="620" height="14" fill="#aba695"/>', '<rect y="344" width="620" height="56" fill="#a9cfdd"/>'] + waves(((40, 370), (550, 366), (470, 388), (130, 390)))
b += [person('oliver', 112, 372, 1.1, 1, 16), person('alice', 520, 372, 1.1, -1, 24)]
b += [f'<path d="M50 352 L594 346 C582 380 560 398 520 400 L96 400 C70 394 56 376 50 352 Z" fill="{HULL[0]}" stroke="{INK}" stroke-width="2"/>', line(56, 366, 588, 361, '#fff', 3)]
save('4-inside.svg', 620, 400, b, 'Oliver and Alice stand in the boat before a locked iron gate; behind the bars the black cat walks up a white path between the irises with its tail in the air')

# ---- 5: the paper river
b = []
for x0, done in ((20, 0), (330, 1)):
    s = 62*done
    b += [f'<rect x="{x0+30-s*.45:.1f}" y="60" width="236" height="130" fill="#fff" stroke="{SOFT}" stroke-width="2"/>']
    X = x0+178
    if done: b += [line(X-s, 184, X, 66, BLUE, 3)]
    b += [f'<rect x="{X}" y="26" width="30" height="198" fill="#ecd9a8" stroke="{WOOD}"/>'] + [line(X, 36+13*i, X+(12 if i % 5 == 0 else 7), 36+13*i, INK, 1) for i in range(15)]
    y = 66 if done else 184
    b += [f'<g transform="translate({X} {y}) rotate(38)"><path d="M0 0 L-5 -13 L5 -13 Z" fill="#f0cba8"/><path d="M0 0 L-2 -5 L2 -5 Z" fill="{BLUE}"/><rect x="-5" y="-62" width="10" height="49" fill="{RED}"/></g>']
b += [arrow(438, 212, 368, 212, INK, 2.5, 12), arrow(286, 125, 312, 125, INK, 2.5, 11)]
save('5-paper.svg', 620, 240, b, 'A pencil goes straight up along a ruler while the paper is pulled to the left; the line on the paper leans to the right')

k = 1.5; ox, oy = 210, 196
b = [f'<rect width="420" height="240" fill="{BANK}"/>', f'<rect y="{oy-100*k}" width="420" height="{100*k}" fill="{RIVER}"/>', f'<rect y="{oy-100*k-8}" width="420" height="8" fill="{STONE}" stroke="#8f8b80"/>',
     f'<rect x="{ox-9}" y="{oy-100*k-10}" width="18" height="12" fill="{PAPER}"/>', gate(ox, oy-100*k+2, 18, 24, 3, INK, 1.4), reeds(ox+50*k+6, oy-100*k+4, .7, 7), willow(ox-50*k, oy+22, .7)]
b += [f'<rect x="{ox-8}" y="{oy-2}" width="16" height="13" fill="{WOOD}" stroke="{INK}"/>', arrow(320, 120, 370, 120, '#fff', 4, 13), hull(ox, oy-8, 1), core(ox+16, oy-6, .8)]
b += [line(ox, oy-26, ox, oy-100*k+30, INK, 1.4, 'stroke-dasharray="4 5"')]
save('play-still.svg', 420, 240, b, 'The boat waits at the landing with its bow straight across the river; the gate is opposite')
