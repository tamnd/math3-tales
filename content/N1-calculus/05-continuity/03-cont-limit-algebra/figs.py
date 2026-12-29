"""The pictures of N1 5.3: the two rooms, the shares of a finger, the loose tongue and the jump on Wednesday."""
from math import log2, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, STONE, WATER, WALL, COLD, BRASS = '#dce6ee', '#b9b6ad', '#8fb3cf', '#efe6d3', '#dfe8ee', '#c79a2b'
KEEPER = ('bernard', dict(coat='#4b6472', hair='#cfc8b8', h=138))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def drum(x, y, r, h, c, dy=.55, wire=.3):
    """An upright drum with a sheet; (x, y) is the middle of its foot."""
    e = r*.22
    g = [f'<path d="M{x-r} {y-h} V{y} A{r} {e:.1f} 0 0 0 {x+r} {y} V{y-h} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']
    g += [curve([(x-r+2*r*i/40, y-h*dy+e*(1-((i-20)/20)**2)**.5-5*i/40) for i in range(41)], c, 2.4)]
    wx, d = x+r*wire, e*(1-wire*wire)**.5
    return g+[line(wx, y-h+d, wx, y+d, BRASS, 2.4), f'<ellipse cx="{x}" cy="{y-h}" rx="{r}" ry="{e:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="{x-r*.7:.1f}" y="{y+e-2:.1f}" width="{r*1.4:.1f}" height="10" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>']


def pen(x, y):
    """A pen that points to the right; its tip is at (x, y)."""
    return f'<rect x="{x-34}" y="{y-6}" width="13" height="10" fill="{INK}"/><path d="M{x-21} {y-4} L{x} {y} L{x-21} {y+3} Z" fill="{INK}"/>'


def wheel(x, y, r=9):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/><circle cx="{x}" cy="{y}" r="2" fill="{INK}"/>'


# 1: the cold room with two pens, the warm one with the third
W, H = 640, 340
floor = 268
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect x="24" y="30" width="326" height="{floor-30}" fill="{COLD}" stroke="{INK}" stroke-width="2"/>', f'<rect x="350" y="30" width="266" height="{floor-30}" fill="{WALL}" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="0" y="{floor}" width="{W}" height="{H-floor}" fill="{STONE}"/>', f'<rect x="346" y="30" width="8" height="{floor-30}" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/>']
b += [f'<rect x="240" y="70" width="58" height="52" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', line(269, 70, 269, 122), line(240, 96, 298, 96)]
for wx in (60, 176):
    b += [f'<rect x="{wx-14}" y="{floor}" width="28" height="{H-floor}" fill="{WATER}" stroke="{INK}" stroke-width="1.4"/>', f'<ellipse cx="{wx}" cy="{floor+26}" rx="11" ry="5" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>', line(wx, floor+22, wx, 60, INK, 1.4)]
b += [curve([(60, 60), (60, 48), (340, 48)], INK, 1.4), curve([(176, 60), (176, 56), (340, 56)], INK, 1.4), curve([(340, 48), (398, 48), (398, 172)], INK, 1.4), line(340, 56, 390, 56, INK, 1.4)]
b += [wheel(60, 52), wheel(176, 60), wheel(330, 52), wheel(394, 52, 10)]
b += drum(118, 250, 30, 96, BLUE)+[line(60, 204, 72, 204, INK, 1.4), pen(90, 204)]+drum(228, 250, 30, 96, GREEN, .38)+[line(176, 220, 184, 220, INK, 1.4), pen(200, 220)]
b += drum(458, 250, 38, 112, RED, .68)+[pen(422, 180)]
b += [person(KEEPER, 316, floor, .82, -1, 30)]
b += [f'<rect x="540" y="184" width="54" height="{floor-184}" rx="4" fill="#55585c" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="550" y="210" width="34" height="22" fill="#e8a03a" stroke="{INK}"/>', '<rect x="560" y="32" width="13" height="152" fill="#55585c"/>', cat(520, floor, .56, INK, 1)]
save('1-rooms.svg', W, H, b, 'A cold room with two drums over two wells and a warm room with a third drum beside a stove. Cords run over wheels from the two pens to the third one')

# 2: the shares of a finger
W, H = 640, 304
b = []
sx, sy, mid = 5.4, 17, 146
for x0, f, near, c, s, name in ((116, lambda t: 3*t, 1, BLUE, '150', '1'), (320, lambda t: 5*t, 1, GREEN, '88', '1'), (524, lambda t: 8*t, 2, RED, '238', '2')):
    b += [f'<rect x="{x0-86}" y="66" width="172" height="184" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="{x0-86}" y="{160-near*sy*1.8:.1f}" width="172" height="{2*near*sy*1.8:.1f}" fill="{c}" opacity=".2"/>']
    b += [f'<rect x="{x0-12*3:.1f}" y="66" width="{24*3}" height="184" fill="{GOLD}" opacity=".25"/>']
    b += [curve([(x0+m*3, 160-f(m/60)*sy*1.8) for m in range(-28 if near == 1 else -20, 29 if near == 1 else 21)], c, 3.4), f'<circle cx="{x0}" cy="160" r="5" fill="{PAPER}" stroke="{c}" stroke-width="2.2"/>']
    b += [text(x0-80, 156-near*sy*1.8, f'{name} cm', 17, INK, 'start'), text(x0, 54, s, 20, c)]
    b += [arrow(x0, 268, x0-36, 268, INK, 1.8, 7), arrow(x0, 268, x0+36, 268, INK, 1.8, 7), text(x0, 287, '12 min', 16)]
b += [text(218, 58, '+', 30), text(422, 57, '=', 30)]
save('2-shares.svg', W, H, b, 'Three panels. In the first two a line stays in a strip of one centimetre for twelve minutes, and in the third the sum stays in a strip of two centimetres')

# 3: the loose tongue
W, H = 640, 340


def saw(m):
    return 9*sin(2*pi*1.5*log2(m/60))


b = []
for y0, sign, c, s in ((66, 1, BLUE, '140'), (170, -1, GREEN, '100'), (274, 0, RED, '240')):
    b += [f'<rect x="60" y="{y0-44}" width="556" height="88" fill="#fff" stroke="{INK}" stroke-width="1.5"/>', line(60, y0, 616, y0, SOFT, 1.4), text(50, y0+6, s, 18, c, 'end')]
    for d in (-1, 1):
        pts = [(338+d*m*4.5, y0-sign*3.6*saw(m)) for m in [60*.985**i for i in range(280)] if m > 1.3]
        b += [curve(pts, c, 2.4 if sign else 3.4)]
    if sign: b += [f'<rect x="331" y="{y0-32.4:.1f}" width="14" height="64.8" fill="{c}" opacity=".75"/>']
b += [line(338, 12, 338, 326, BRASS, 3), text(24, 124, '+', 26), text(24, 228, '=', 26)]
save('3-tongue.svg', W, H, b, 'Three sheets. On the first two the lines swing faster and faster towards noon, and one is the mirror of the other. On the third one the line is straight at 240')

# 4: Wednesday
W, H = 640, 300


def X(m):
    return 330+m*4.4


b = []
for y0, h0, f, c, s in ((56, 140, lambda t: 140+2*t, BLUE, '140'), (136, 96, lambda t: 96+t, GREEN, '96')):
    b += [f'<rect x="58" y="{y0-30}" width="548" height="60" fill="#fff" stroke="{INK}" stroke-width="1.5"/>', text(49, y0+6, s, 18, c, 'end')]
    b += [curve([(X(m), y0-(f(m/60)-h0)*5) for m in r], c, 3.2) for r in (range(-61, -1), range(2, 62))]
b += [f'<rect x="58" y="182" width="548" height="92" fill="#fff" stroke="{INK}" stroke-width="1.5"/>']


def Y(h):
    return 250-(h-236)*6


b += [text(49, Y(236)+6, '236', 18, RED, 'end'), text(49, Y(244)+6, '244', 18, RED, 'end'), curve([(X(m), Y(236+3*m/60)) for m in range(-61, 62)], INK, 1.2, 'stroke-dasharray="2 5"')]
b += [curve([(X(m), Y(236+3*m/60)) for m in range(-61, -1)], RED, 3.4), curve([(X(m), Y(244+3*m/60)) for m in range(2, 41)]+[(X(m), Y(236+3*m/60)) for m in range(40, 62)], RED, 3.4)]
b += [line(X(0), 12, X(0), 280, BRASS, 3), arrow(X(-12), Y(237), X(-12), Y(243.6), INK, 2.2), text(X(-17), Y(240)+7, '8', 20), text(X(0), 296, '12', 17), text(X(40), 296, '12:40', 17), line(X(40), Y(236)+4, X(40), 276, SOFT, 1.6)]
save('4-jump.svg', W, H, b, 'The two arms run through noon without a step. The third line jumps up by eight at noon and falls back at twenty to one')

# the play on paper: two pencils end to end, and the third player looks
W, H = 620, 210
b = [f'<rect x="20" y="150" width="580" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>']
for x, c in ((110, BLUE), (282, GREEN)):
    b += [f'<rect x="{x}" y="132" width="150" height="16" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M{x+150} 132 L{x+172} 140 L{x+150} 148 Z" fill="#f0d9b5" stroke="{INK}" stroke-width="1.4"/><path d="M{x+165} 137.500 L{x+172} 140 L{x+165} 142.500 Z" fill="{INK}"/>']
b += [f'<rect x="424" y="118" width="60" height="32" fill="{GOLD}" opacity=".35" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 4"/>', arrow(178, 112, 208, 112, BLUE, 2.6), arrow(178, 112, 148, 112, BLUE, 2.6), arrow(352, 112, 382, 112, GREEN, 2.6), arrow(352, 112, 322, 112, GREEN, 2.6), arrow(454, 100, 498, 100, RED, 2.6), arrow(454, 100, 410, 100, RED, 2.6)]
b += [text(178, 98, '1', 22, BLUE), text(352, 98, '1', 22, GREEN), text(454, 86, '2', 22, RED), person('alice', 60, 150, .9, 1, 5), person('oliver', 560, 150, .92, -1, -6), cat(526, 208, .5, INK, -1), line(20, 209, 600, 209, SOFT, 2)]
save('play-still.svg', W, H, b, 'Two pencils lie end to end on a table. Each one may move by one, and the end of the second one moves by two at most')
