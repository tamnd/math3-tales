"""The pictures of A1 13.6: the back room of the post office, the card and its pieces, three spokes and two wheels, and what a mixture does."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

STONE, BRASS, RIVER = '#f4f0e4', '#b98d3c', '#a9cfdd'
EDGE = f'stroke="{INK}" stroke-width="1.6"'
THOMAS = ('officer', dict(coat='#2f4f7f', hair='#a9764a'))
W = (20, 10, 4, 2, 1)
P = ((1,)*8, (1, 1, 1, 1, -1, -1, -1, -1), (1, 1, -1, -1, -1, -1, 1, 1), (1, 1, -1, -1, 1, 1, -1, -1), (1, -1, -1, 1, 1, -1, -1, 1))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def flat(w, u):
    return [[w*a*b for b in u] for a in u]


def plus(*ms):
    return [[sum(m[i][j] for m in ms) for j in range(8)] for i in range(8)]


def mix(t):
    """The second and the third piece as one flat piece, turned by t degrees, with the best weight."""
    c, s = cos(radians(t)), sin(radians(t))
    return flat(10*c*c+4*s*s, [c*a+s*b for a, b in zip(P[1], P[2], strict=True)])


def grey(v):
    """0 is coal, 40 is chalk, 20 is the bare board."""
    q = max(0, min(1, v/40))
    return '#'+''.join(f'{round(a+(b-a)*q):02x}' for a, b in ((38, 252), (37, 249), (44, 240)))


def tiles(m, x, y, k, lift=0, gain=1):
    """A table as a square of dots; lift is added to each number, so that 0 can be the grey of the bare board."""
    return ''.join(rect(x+j*k, y+i*k, k+.3, k+.3, grey(lift+gain*m[i][j])) for i in range(8) for j in range(8))+rect(x, y, 8*k, 8*k, 'none', EDGE)


PIECES = [flat(w, p) for w, p in zip(W, P, strict=True)]
CARD = plus(*PIECES)


def minus(a, b):
    return [[p-q for p, q in zip(r, s, strict=True)] for r, s in zip(a, b, strict=True)]


def wheel(x, y, r):
    g = ''.join(f'<rect x="{-r*.09:.1f}" y="{-r*1.16:.1f}" width="{r*.18:.1f}" height="{r*.24:.1f}" fill="{BRASS}" stroke="{INK}" stroke-width="1.2" transform="rotate({360/16*i:.1f})"/>' for i in range(16))
    g += f'<circle r="{r}" fill="#e3c877" stroke="{INK}" stroke-width="1.8"/><circle r="{r*.72:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>'
    g += ''.join(f'<path d="M0 0 L{r*.72*cos(radians(a)):.1f} {-r*.72*sin(radians(a)):.1f}" stroke="{BRASS}" stroke-width="{r*.11:.1f}"/>' for a in range(30, 390, 60))
    return f'<g transform="translate({x} {y})">{g}<circle r="{r*.17:.1f}" fill="{BRASS}" stroke="{INK}" stroke-width="1.2"/></g>'


def board(x, y, w, h):
    """The grey board with an arm for chalk (above) and an arm for coal (at the right)."""
    g = rect(x-10, y-10, w+20, h+20, WOOD, f'rx="4" {EDGE}')+rect(x, y, w, h, grey(20))
    a, b = (x+w*.40, y+h*.42), (x+w*.72, y+h*.66)
    g += f'<path d="M{x+w*.2} {y-20} L{x+w*.14} {y+h*.16} L{a[0]} {a[1]}" fill="none" stroke="{BRASS}" stroke-width="5" stroke-linejoin="round"/>'
    g += f'<path d="M{x+w+20} {y+h*.3} L{x+w*.94} {y+h*.42} L{b[0]} {b[1]}" fill="none" stroke="{BRASS}" stroke-width="5" stroke-linejoin="round"/>'
    g += ''.join(f'<circle cx="{u}" cy="{v}" r="6" fill="{BRASS}" {EDGE}/>' for u, v in ((x+w*.2, y-20), (x+w*.14, y+h*.16), (x+w+20, y+h*.3), (x+w*.94, y+h*.42)))
    g += f'<path d="M{x+14} {y+h*.58} q20 -18 44 -6 t{w*.4:.0f} 0" fill="none" stroke="#fcf9f0" stroke-width="5"/><path d="M{b[0]} {b[1]} q-26 22 -60 14" fill="none" stroke="#26252c" stroke-width="5"/>'
    return g+f'<path d="M{a[0]} {a[1]} l10 10" stroke="#fcf9f0" stroke-width="10" stroke-linecap="round"/><path d="M{b[0]} {b[1]} l-9 9" stroke="#26252c" stroke-width="10" stroke-linecap="round"/>'


if __name__ == '__main__':
    # ---- 1: the back room of the post office
    Wd, H = 760, 420
    b = [rect(0, 0, Wd, H, '#e9d9bd'), rect(0, 336, Wd, 84, '#b9976b')]
    b += [rect(26, 48, 108, 96, '#2b3350', f'stroke="{WOOD}" stroke-width="8"'), line(80, 48, 80, 144, WOOD, 5), '<circle cx="106" cy="76" r="9" fill="#ffe9a8"/>']
    b += [board(424, 60, 216, 190)]
    b += [f'<path d="M322 282 C322 200 392 226 392 160 S398 20 440 0" fill="none" stroke="{INK}" stroke-width="5"/>']
    b += [person(THOMAS, 214, 420, 1.36, 1, 6), rect(160, 398, 250, 22, '#b9976b')]
    b += [rect(172, 310, 224, 88, '#9c7446', EDGE), rect(160, 296, 246, 14, WOOD, EDGE), line(284, 312, 284, 396, INK, 1.4)]
    b += [rect(262, 284, 74, 12, '#8a5a35', EDGE), f'<path d="M272 270 H322 M300 284 V270" stroke="{BRASS}" stroke-width="6" stroke-linecap="round"/><circle cx="272" cy="270" r="7" fill="{INK}"/>']
    b += [f'<circle cx="374" cy="278" r="18" fill="#fffdf7" {EDGE}/><circle cx="374" cy="278" r="5" fill="{BRASS}"/><path d="M380 294 C420 300 404 340 420 352 S400 392 430 398" fill="none" stroke="{INK}" stroke-width="11"/><path d="M380 294 C420 300 404 340 420 352 S400 392 430 398" fill="none" stroke="#fffdf7" stroke-width="8"/>']
    b += [person('oliver', 468, 402, 1.4, -1, 50), person('alice', 534, 404, 1.38, -1, -20), person('nell', 622, 402, 1.32, -1, -30), person('abel', 706, 404, 1.34, -1, -40)]
    save('1-office.svg', Wd, H, b, 'A room at night. A postman sits behind a desk at a small telegraph with a strip of paper. On the wall hangs a grey board with one arm that draws a light line and one that draws a dark line. Oliver, Alice, Eleanor and the professor stand in front of it')

    # ---- 2: the card and its five pieces
    Wd, H = 760, 400
    b = [rect(0, 0, Wd, H, PAPER), tiles(CARD, 30, 56, 30)]
    b += [text(306, 186, '=', 40, INK)]
    at = ((350, 20), (490, 20), (630, 20), (420, 208), (560, 208))
    for i, (m, (x, y)) in enumerate(zip(PIECES, at, strict=True)):
        b += [tiles(m, x, y, 13.5, 20 if i else 0), text(x+54, y+142, str(W[i]), 28, INK)]
        b += [text(x-16, y+64, '+', 28, INK)] if i else []
    save('2-pieces.svg', Wd, H, b, 'On the left a square of eight by eight dark and light tiles. On the right its five pieces with the numbers 20, 10, 4, 2 and 1. The first is one even grey, the others have two shades and become paler')

    # ---- 3: three spokes, two wheels
    Wd, H = 760, 380
    b = [rect(0, 0, Wd, H, PAPER), rect(20, 20, 720, 340, STONE, f'rx="8" stroke="{SOFT}" stroke-width="1.4"')]
    ys = (84, 166, 248)
    for y, c, w, t in zip(ys, (RED, BLUE, GOLD), (11, 8, 5), ('20', '10', '4'), strict=True):
        b += [arrow(116, y, 262, y, c, w, 20+w/2), text(76, y+10, t, 30, INK)]
    b += [wheel(368, 108, 44), wheel(368, 224, 44), line(426, 108, 520, 108, SOFT, 4), line(426, 224, 520, 224, SOFT, 4)]
    b += [f'<path d="M278 {y} C304 {y} 286 316 330 330" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="7 6"/>' for y, c in zip(ys, (RED, BLUE, GOLD), strict=True)]
    b += [f'<ellipse cx="368" cy="332" rx="52" ry="12" fill="{INK}"/>']
    b += [rect(532, 62, 178, 208, '#e7cf97', f'rx="6" stroke="{BRASS}" stroke-width="7"'), text(621, 188, '0', 74, INK)]
    save('3-falls.svg', Wd, H, b, 'On the left three arrows with the numbers 20, 10 and 4. In the middle only two wheels. A dashed line from each of the three arrows runs together and falls into a dark hole. On the right is a frame with a 0')

    # ---- 4: the card, two pieces, the mixture, and the mistakes
    Wd, H = 760, 420
    b = [rect(0, 0, Wd, H, PAPER), tiles(CARD, 24, 24, 27)]
    for x, m, t in ((272, plus(PIECES[0], PIECES[1]), '21'), (520, plus(PIECES[0], mix(45)), '72')):
        b += [tiles(m, x, 24, 27), tiles(minus(CARD, m), x, 268, 16, 20), text(x+172, 344, t, 40, INK)]
    save('4-compare.svg', Wd, H, b, 'Above, three squares: the card, four large quarters in two shades, and a blurred cross pattern. Below the second and the third a small square shows the mistakes, with the numbers 21 and 72')

    # ---- 5: the cable along the quay
    Wd, H = 760, 400
    b = [rect(0, 0, Wd, H, '#2b3350'), '<circle cx="664" cy="58" r="20" fill="#ffe9a8"/>']
    b += [rect(0, 290, Wd, 40, '#8f887a', EDGE), rect(0, 330, Wd, 70, '#3f6377')]
    b += [f'<path d="M{u} {v} q10 -8 20 0 t20 0" fill="none" stroke="#7fa6b6" stroke-width="2.4"/>' for u, v in ((40, 356), (180, 380), (330, 354), (470, 382), (640, 360))]
    for x, w, h, c in ((26, 150, 150, '#d8c4a0'), (206, 120, 124, '#b9c2b0'), (356, 120, 134, '#cdb3a0'), (520, 210, 170, '#d9cfae')):
        y = 290-h
        b += [rect(x, y, w, h, c, EDGE), f'<path d="M{x-10} {y} L{x+w/2} {y-58} L{x+w+10} {y} Z" fill="#a8432c" {EDGE}/>']
        b += [rect(x+w*f, y+26, 24, 30, '#ffe08a', EDGE) for f in (.18, .62)]
    b += [rect(48, 226, 30, 64, WOOD, EDGE), rect(600, 220, 62, 70, WOOD, EDGE), rect(540, 262, 40, 22, INK, f'stroke="{GOLD}" stroke-width="4"')]
    w = 'M126 104 V74 C160 128 220 142 266 128 C310 146 372 136 416 116 C450 124 482 160 494 206 C500 244 520 273 558 273'
    b += [f'<path d="{w}" fill="none" stroke="{c}" stroke-width="{t}" stroke-linecap="round"/>' for c, t in (('#c9cfe2', 11), ('#0f1015', 7))]
    b += [rect(82, 206, 38, 24, '#fffdf7', EDGE), f'<path d="M82 206 L101 220 L120 206" fill="none" {EDGE}/>']
    b += [person('alice', 238, 326, 1.0, 1, -40), person('oliver', 312, 326, 1.04, 1, 44), person(THOMAS, 432, 326, 1.0, -1, -40)]
    save('5-cable.svg', Wd, H, b, 'A quay at night. A thick black cable comes from the roof of the post office, runs from house to house and goes in at the cellar window of a shop. Oliver, Alice and the postman stand on the quay, and Oliver points along the cable')

    # ---- the play
    b = [rect(0, 0, 460, 270, PAPER)]
    b += [tiles(plus(PIECES[0], PIECES[1]), 163, 14, 16.5), tiles(CARD, 14, 14, 16.5), tiles(minus(CARD, plus(PIECES[0], PIECES[1])), 312, 14, 16.5, 20)]
    b += [rect(14+88*i, 164, 80, 38, '#e3c877' if i < 2 else '#fffdf7', f'rx="8" {EDGE}')+text(54+88*i, 191, str(w), 22, INK) for i, w in enumerate(W)]
    b += [line(110, 238, 350, 238, SOFT, 5), f'<circle cx="120" cy="238" r="10" fill="{BRASS}" {EDGE}/>']
    save('play-still.svg', 460, 270, b, 'Three squares of dots in a row: the card, what arrives, and the mistakes. Below are five buttons with the numbers 20, 10, 4, 2, 1, two of them pressed, and a slider')
