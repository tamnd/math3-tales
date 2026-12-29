"""The pictures of N1 1.1. On the rope one length is 100 metres, and the landing is at the square root of two."""
from math import gcd, sin, sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

RIVER, BANK, SNOW, IRON, TIN = '#cfe4ec', '#dfe8cf', '#f4f6f4', '#55606a', '#9aa6ad'
FENOTH = ('officer', dict(coat='#2b4a8a', hair='#b9b4aa', h=126))
R2 = sqrt(2)


def reeds(x, y, s=1.0, n=9):
    g = ''
    for i in range(n):
        u = x+(i-n/2)*6*s; h = (24+7*sin(i*2.3))*s; lean = 3*sin(i*1.7+1)*s
        g += line(u, y, u+lean, y-h, '#a08f55', 2*s)
        if i % 2: g += f'<ellipse cx="{u+lean:.1f}" cy="{y-h:.1f}" rx="{1.9*s:.1f}" ry="{5*s:.1f}" fill="#7a4a2b"/>'
    return g


def post(x, y, s=1.0):
    """A white post of the First Surveyors; (x, y) is its foot."""
    return f'<rect x="{x-5*s:.1f}" y="{y-38*s:.1f}" width="{10*s:.1f}" height="{38*s:.1f}" rx="{2*s:.1f}" fill="#fff" stroke="{INK}" stroke-width="{1.4*s:.1f}"/>'


def ferry(x, y, s=1.0, inside=''):
    """The raft with the tin roof and the bars; (x, y) is the middle of its deck. The iron door is on the right."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<path d="M-74 0 H74 L66 15 H-66 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>' + line(-69, 7, 69, 7, '#7a5c36', 1.2)
    g += inside + ''.join(line(u, 0, u, -84, IRON, 1.7) for u in range(-66, 50, 13))
    g += f'<rect x="48" y="-84" width="20" height="84" fill="{IRON}" fill-opacity=".35" stroke="{IRON}" stroke-width="3"/>' + line(58, -84, 58, 0, IRON, 2)
    g += f'<circle cx="72" cy="-40" r="5" fill="none" stroke="{GOLD}" stroke-width="3"/>'
    g += line(-66, -38, 48, -38, IRON, 2)
    g += f'<path d="M-82 -84 L-60 -104 H60 L82 -84 Z" fill="{TIN}" stroke="{INK}" stroke-width="1.5"/>' + ''.join(line(u*1.32, -85, u, -103, '#77838b', 1.2) for u in range(-50, 60, 20))
    return g + '</g>'


def steam(points):
    return [f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.32:.1f}" fill="#fff" opacity="{o}"/>' for x, y, r, o in points]


def waves(points, c='#fff'):
    return [f'<path d="M{x} {y} q7 -5 14 0 t14 0" fill="none" stroke="{c}" stroke-width="2"/>' for x, y in points]


# ---- 1: the ferry at sunrise
b = ['<rect width="760" height="400" fill="#f6e3cf"/>', '<rect y="70" width="760" height="70" fill="#f9d9b4"/>', '<circle cx="560" cy="118" r="30" fill="#f3a45c"/>']
b += [f'<path d="M0 128 C120 96 240 118 380 106 C520 96 650 122 760 108 V160 H0 Z" fill="{SNOW}"/>', '<rect y="150" width="760" height="190" fill="#a9cfdd"/>', '<rect y="150" width="760" height="6" fill="#86b4c4"/>']
b += waves(((40, 190), (210, 178), (330, 226), (470, 190), (60, 262), (520, 268), (690, 214), (640, 300), (430, 318)))
b += [arrow(250, 316, 320, 316, '#fff', 4, 13)]
b += [post(196, 152, .7), post(646, 152, .7), reeds(735, 156, .8, 9)]
b += [f'<rect x="604" y="142" width="62" height="10" fill="{WOOD}" stroke="{INK}"/>', line(620, 142, 620, 96, INK, 2), f'<rect x="614" y="84" width="12" height="15" fill="#f8e08a" stroke="{INK}"/>',
      f'<circle cx="608" cy="134" r="4" fill="none" stroke="{GOLD}" stroke-width="2.4"/>']
b += [line(126, 306, 646, 122, INK, 4.5), line(126, 306, 646, 122, '#d9c49a', 2.6)] + [line(126+520*t/24, 306-184*t/24-4, 126+520*t/24, 306-184*t/24+4, RED, 1.6) for t in range(1, 24)]
b += [ferry(402, 246, .78, person('oliver', 20, 0, .5, 1, 30)+person(FENOTH, -30, 0, .52, 1, 10)+person('alice', -4, 0, .5, 1, 20))]
b += steam(((300, 268, 90, .55), (470, 262, 100, .6), (150, 196, 100, .55), (330, 182, 90, .6), (560, 216, 110, .5), (700, 186, 80, .5), (230, 236, 80, .4), (650, 262, 90, .4)))
b += [f'<path d="M0 334 C90 318 180 326 250 330 C400 336 600 344 760 332 V400 H0 Z" fill="{SNOW}"/>', f'<rect x="20" y="318" width="188" height="13" fill="{WOOD}" stroke="{INK}"/>'] + [line(x, 318, x, 331, '#7a5c36', 1) for x in range(46, 206, 24)]
b += [f'<rect x="{x}" y="331" width="8" height="24" fill="#7a5c36"/>' for x in (36, 110, 190)] + [post(126, 318, 1.15), person('abel', 74, 318, .74, 1, 10), cat(170, 318, .56), post(676, 366, 1.15)]
b += [f'<path d="M560 372 V308 L600 284 L640 308 V372 Z" fill="#c98f6b" stroke="{INK}" stroke-width="1.5"/>', f'<path d="M550 312 L600 280 L650 312" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round"/>',
      f'<rect x="574" y="322" width="20" height="18" fill="#f8e08a" stroke="{INK}"/>', f'<rect x="608" y="334" width="18" height="38" fill="{WOOD}" stroke="{INK}"/>']
save('1-ferry.svg', 760, 400, b, 'A steaming river at sunrise between two snowy banks. A thick rope with red marks goes slantwise from a white post on the near pier to a landing on the far bank. A raft with a tin roof and an iron door hangs on it. Two more white posts stand on the banks')

# ---- 2: the same place through a stronger and stronger glass
CALLS = [('1', 1, 'S'), ('3/2', 3/2, 'L'), ('7/5', 7/5, 'S'), ('17/12', 17/12, 'L'), ('41/29', 41/29, 'S'), ('99/70', 99/70, 'L'), ('239/169', 239/169, 'S')]
CX, old = 310, 1
b = []
for row, (px, show, bar, name) in enumerate(((5.8, (0, 1, 2), 10, '10 m'), (165, (2, 3), 1, '1 m'), (980, (3, 4), .1, '10 cm'), (30000, (5, 6), .001, '1 mm'))):
    y = 58+104*row; half = 282/px
    if row:
        w = half*old
        b.append(f'<path d="M{CX-max(w, 1.5):.1f} {y-96+13} L28 {y-22} H592 L{CX+max(w, 1.5):.1f} {y-96+13} Z" fill="{BLUE}" opacity=".08"/>')
    b += [line(28, y, 592, y, '#8a7348', 9), line(28, y, 592, y, '#d9c49a', 6)]
    for i in show:
        label, value, side = CALLS[i]; x = CX+(value-R2)*100*px; c = BLUE if side == 'S' else GREEN
        b += [line(x, y-11, x, y+11, c, 4), text(x, y-17, label, 15, c), text(x, y+29, side, 13, c)]
    b += [line(CX, y-19, CX, y+19, RED, 3), line(112, y+24, 112+bar*px, y+24, INK, 2), line(112, y+20, 112, y+28, INK, 2), line(112+bar*px, y+20, 112+bar*px, y+28, INK, 2), text(120+bar*px, y+28, name, 12, INK, 'start')]
    old = px
save('2-glass.svg', 620, 424, b, 'Four pieces of rope, each one a stronger enlargement of the one above. The calls lie to the left and to the right of a red line, nearer and nearer, and none lies on it')

# ---- 3: the square on the rope
K, ox, oy = 128, 170, 250


def at(u, v):
    return ox+K*u, oy-K*v


def shape(points, fill, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in (at(*p) for p in points))}" fill="{fill}" {extra}/>'


b = [f'<rect width="560" height="400" fill="{BANK}"/>', f'<rect y="{oy-K}" width="560" height="{K}" fill="{RIVER}"/>'] + waves(((30, 150), (90, 210), (480, 160), (500, 226)))
b += [arrow(40, 184, 108, 184, '#fff', 5, 15), shape(((0, 0), (1, 1), (2, 0), (1, -1)), GOLD, 'opacity=".32"'), shape(((0, 0), (1, 0), (1, 1)), GOLD, 'opacity=".35"')]
b += [shape(((0, 0), (1, 0), (1, 1), (0, 1)), 'none', f'stroke="{BLUE}" stroke-width="2.5"')]
b += [shape(((0, 0), (1, 1), (2, 0), (1, -1)), 'none', f'stroke="{INK}" stroke-width="2" stroke-dasharray="7 5"'), line(*at(1, 0), *at(2, 0), INK, 1.6, 'stroke-dasharray="4 5"'), line(*at(1, 0), *at(1, -1), INK, 1.6, 'stroke-dasharray="4 5"')]
b += [line(*at(0, 0), *at(1, 1), RED, 5)]
b += [text(*at(u, v), '½', 20) for u, v in ((.7, .28), (1.3, .28), (.7, -.4), (1.3, -.4))] + [text(at(-.1, 0)[0], at(0, .46)[1], '1', 18, BLUE), text(at(.5, 0)[0], at(0, 1.08)[1], '1', 18, BLUE)]
b += [post(at(u, 0)[0], at(0, v)[1]+12, .72) for u, v in ((0, 0), (1, 0), (0, 1), (1, 1))]
save('3-two.svg', 560, 400, b, 'A map of the river with four white posts at the corners of a square with side 1. The rope is the diagonal, and the square on the rope is cut into four triangles with the area one half')

# ---- 4: the marks close to the landing
lo, hi, y = 1.352, 1.478, 250


def px(v):
    return 40+(v-lo)/(hi-lo)*680


b = [f'<rect x="30" y="{y}" width="700" height="26" fill="#d9c49a" stroke="#8a7348" stroke-width="1.5"/>'] + [line(x, y+24, x+16, y+2, '#c0a873', 1.4) for x in range(34, 712, 18)]
for q in range(1, 141):
    for p in range(int(lo*q), int(hi*q)+2):
        if gcd(p, q) == 1 and lo < p/q < hi:
            b.append(line(px(p/q), y, px(p/q), y-max(3, 330/(q+1)**.72), BLUE if p*p < 2*q*q else GREEN, 1.1 if q > 30 else 2))
for p, q in ((7, 5), (17, 12), (10, 7), (11, 8), (16, 11), (18, 13), (13, 9)):
    b.append(text(px(p/q)+(8 if q == 12 else 0), y-330/(q+1)**.72-7, f'{p}/{q}', 14, BLUE if p*p < 2*q*q else GREEN))
b += [line(px(R2), 66, px(R2), y+50, RED, 3), text(px(R2), y+70, '?', 22, RED)]
save('4-gap.svg', 760, 340, b, 'A piece of the rope with hundreds of marks of different height. They crowd from both sides against a red line, and no mark stands on the line')

# ---- 5: the fold in the sheet
S = .84; W, H = 210*S, 297*S
sheet = f'<path d="M0 0 L{W:.1f} {W:.1f} V{H:.1f} H0 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M0 0 V{W:.1f} H{W:.1f} Z" fill="#e9eef6" stroke="{INK}" stroke-width="1.2"/>' + line(0, 0, W, W, RED, 4)
b = [f'<rect x="60" y="50" width="{W:.1f}" height="{H:.1f}" fill="none" stroke="{SOFT}" stroke-width="2" stroke-dasharray="6 5"/>', f'<g transform="translate(60 50)">{sheet}</g>']
b += [f'<path d="M{60+W-14:.1f} 74 C{60+W-50:.1f} 90 {60+W*.5:.1f} 130 {60+W*.4-8:.1f} {50+W*.78:.1f}" fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="5 5"/>', text(60+W/2, 40, '210', 15), text(46, 50+H/2, '297', 15)]
b += [f'<rect x="440" y="50" width="{W:.1f}" height="{H:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', f'<g transform="translate(440 50) rotate(45)">{sheet}</g>', text(440+W+18, 50+H/2, '297', 15), text(440+W/2, 40, '210', 15)]
save('5-a4.svg', 660, 366, b, 'Left, a sheet of paper with its short side folded onto its long side, and the fold is red. Right, the red fold lies against the long side of a second sheet, and they are equally long')

# ---- the still picture of the play
b = ['<rect width="420" height="240" fill="#cfe4ec"/>'] + waves(((20, 210), (120, 226), (250, 216), (360, 228)))
b += [line(0, 176, 420, 92, INK, 4.5), line(0, 176, 420, 92, '#d9c49a', 2.6)] + [line(x, 176-x*.2-4, x, 176-x*.2+4, RED, 1.6) for x in range(14, 420, 22)]
b += [ferry(140, 206, .9), f'<circle cx="318" cy="112" r="74" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>', line(370, 166, 404, 204, WOOD, 11)]
b += [line(250, 112, 386, 112, '#8a7348', 10), line(250, 112, 386, 112, '#d9c49a', 7), line(326, 84, 326, 140, RED, 4), line(296, 94, 296, 130, BLUE, 5), arrow(299, 150, 324, 150, INK, 2, 8), text(296, 82, '7/5', 17, BLUE)]
save('play-still.svg', 420, 240, b, 'The ferry on its rope, and a magnifying glass over the landing: the mark 7/5 is a little too short')
