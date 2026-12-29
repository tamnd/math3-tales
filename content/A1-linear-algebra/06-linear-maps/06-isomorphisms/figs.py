"""The pictures of A1 6.6: the pair face to face, the two rooms, the way through the frame, one step, and the game of fifteen."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save, text

STONE, JOINT, WALL, BRASS, SHADE, CLOAK = '#f4f0e4', '#d9d2bf', '#e3dcc9', '#b98d3c', '#55524b', '#8d8c88'


def path(pts, c, o=1.0, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" opacity="{o}" {extra}/>'


def body(n=20):
    """The shadow of Oliver as flat pieces, in steps: feet at (0, 0), head up to (0, 3), the raised hand at (1, 2)."""
    head = [(.34*cos(2*pi*k/n), 2.64+.36*sin(2*pi*k/n)) for k in range(n)]
    return [head, [(-.09, 2.05), (.09, 2.05), (.09, 2.4), (-.09, 2.4)], [(-.36, 2.12), (.36, 2.12), (.3, .95), (-.3, .95)],
            [(-.29, 1.0), (-.03, 1.0), (-.06, 0), (-.27, 0)], [(.03, 1.0), (.29, 1.0), (.27, 0), (.06, 0)],
            [(.25, 2.12), (.3, 1.88), (1.0, 1.92), (1.0, 2.08)], [(-.36, 2.12), (-.2, 2.0), (-.44, 1.1), (-.58, 1.14)]]


def shade(to, f=lambda x, y: (x, y), c=SHADE, o=.8, extra=''):
    """The shadow after the gate f, drawn with the view to, which takes steps to places in the picture."""
    d = ' '.join('M'+' L'.join('{:.1f} {:.1f}'.format(*to(*f(*p))) for p in part)+' Z' for part in body())
    return f'<path d="{d}" fill="{c}" opacity="{o}" {extra}/>'


def arch(x, y, s=1.0, c=BRASS, inner='#fbf8ee'):
    """A gate that stands at (x, y). At s = 1 it is 170 high."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-58 0 V-112 A58 58 0 0 1 58 -112 V0 H44 V-112 A44 44 0 0 0 -44 -112 V0 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M-44 0 V-112 A44 44 0 0 1 44 -112 V0 Z" fill="{inner}" opacity=".75"/><rect x="-64" y="-8" width="26" height="9" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.4"/><rect x="38" y="-8" width="26" height="9" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
    return g+''.join(f'<path d="M{-30+20*k} -150 q5 -7 0 -14 q-5 -7 0 -14" fill="none" stroke="{c}" stroke-width="2"/>' for k in range(4))+'</g>'


def lantern(x, y):
    return f'<path d="M{x-7} {y+6} q7 -12 14 0" fill="none" stroke="{INK}" stroke-width="2"/><rect x="{x-9}" y="{y+6}" width="18" height="22" rx="3" fill="#ffd95e" stroke="{INK}" stroke-width="2"/><path d="M{x-11} {y+6} h22 M{x-11} {y+28} h22" stroke="{INK}" stroke-width="3"/>'


def keeper(x, y, s=1.0, look=1, glow=0, book=True):
    """The keeper of the hall: a grey cloak with a hood, a book under one arm and the lantern in the other hand."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    g += f'<circle cx="46" cy="-74" r="{glow}" fill="#ffe9a8" opacity=".35"/><circle cx="46" cy="-74" r="{glow*.55:.0f}" fill="#ffe9a8" opacity=".45"/>' if glow else ''
    g += '<path d="M-7 -8 V-2 h7 M8 -8 V-2 h7" fill="none" stroke="#4a4a55" stroke-width="7" stroke-linecap="round"/>'
    g += f'<path d="M-13 -100 C-22 -70 -26 -30 -27 -9 H25 C24 -36 20 -72 13 -100 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/><path d="M3 -98 C5 -64 6 -34 6 -9" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".5"/>'
    g += f'<circle cx="1" cy="-118" r="15.5" fill="{SKIN}"/><path d="M9 -130 C2 -124 -4 -112 -8 -104 C-14 -108 -14 -128 -4 -133 Z" fill="#f2efe6"/>'
    g += f'<path d="M13 -132 C2 -146 -24 -140 -23 -112 C-22 -100 -18 -96 -14 -92 L12 -96 C4 -99 -8 -102 -9 -114 C-9 -126 2 -132 13 -132 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/>'
    g += f'<circle cx="6" cy="-119" r="1.7" fill="{INK}"/><circle cx="12.5" cy="-119" r="1.7" fill="{INK}"/><path d="M5 -110 h7" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    if book:
        g += f'<path d="M-24 -72 L4 -78 L9 -42 L-19 -36 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><path d="M-10 -92 C-20 -70 -14 -58 -4 -56" fill="none" stroke="{INK}" stroke-width="11.5" stroke-linecap="round"/><path d="M-10 -92 C-20 -70 -14 -58 -4 -56" fill="none" stroke="{CLOAK}" stroke-width="9" stroke-linecap="round"/>'
    g += f'<path d="M8 -90 L40 -92" stroke="{INK}" stroke-width="11.5" stroke-linecap="round"/><path d="M8 -90 L40 -92" stroke="{CLOAK}" stroke-width="9" stroke-linecap="round"/><circle cx="45" cy="-92" r="4.6" fill="{SKIN}"/>'
    return g+lantern(46, -90)+'</g>'


def nail(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>'


NIGHT = '#262c45'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" fill="{c}" {extra}/>'


def garland(cx, cy, p, x0, x1, kx, ky, n=7, c='#ffd95e'):
    """Lamps on the line p[0] + p[1]x on a dark wall. The zero is at (cx, cy)."""
    lamps = [(cx+kx*(x0+(x1-x0)*i/(n-1)), cy-ky*(p[0]+p[1]*(x0+(x1-x0)*i/(n-1)))) for i in range(n)]
    return line(*lamps[0], *lamps[-1], SOFT, 1.6)+''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="9" fill="{c}" opacity=".25"/><circle cx="{a:.1f}" cy="{b:.1f}" r="4.4" fill="{c}"/>' for a, b in lamps)


def dark(x, y, w, h, cx, cy, kx, ky):
    """A piece of the dark wall with squares and its two axes."""
    g = rect(x, y, w, h, NIGHT, 'rx="6"')
    for i in range(-20, 21):
        if x < cx+kx*i < x+w:
            g += line(cx+kx*i, y, cx+kx*i, y+h, '#8f98b5' if i == 0 else '#4a5270', 1.1)
        if y < cy-ky*i < y+h:
            g += line(x, cy-ky*i, x+w, cy-ky*i, '#8f98b5' if i == 0 else '#4a5270', 1.1)
    return g


def field(x, y, w, h, cx, cy, k):
    """A piece of the white floor with the nail at (cx, cy)."""
    g = rect(x, y, w, h, STONE, f'rx="6" stroke="{SOFT}" stroke-width="1.4"')
    for i in range(-20, 21):
        if x < cx+k*i < x+w:
            g += line(cx+k*i, y, cx+k*i, y+h, '#b9b19c' if i == 0 else JOINT, 1.3)
        if y < cy-k*i < y+h:
            g += line(x, cy-k*i, x+w, cy-k*i, '#b9b19c' if i == 0 else JOINT, 1.3)
    return g


def frame(x, y, w=34, h=74):
    """A gate as narrow as a picture frame, with its foot at (x, y)."""
    return rect(x-w/2, y-h, w, h, '#e7cf97', f'rx="4" stroke="{BRASS}" stroke-width="7"')


def label(x, y, s, c=INK, w=54):
    return rect(x-w/2, y-17, w, 25, '#fffdf7', f'rx="6" stroke="{c}" stroke-width="1.4"')+text(x, y+2, s, 17, c)


if __name__ == '__main__':
    # ---- 1: the pair face to face
    W, H = 760, 360
    b = [rect(0, 0, W, H, WALL), rect(0, 262, W, 98, STONE), line(0, 262, W, 262, SOFT, 1.6)]+[line(x, 262, 380+(x-380)*1.7, H, JOINT, 1.3) for x in range(-20, 800, 60)]
    b += [arch(190, 300, 1.5, '#e7cf97', '#fbf5df'), arch(500, 300, 1.5, '#e7cf97', '#fbf5df')]
    b += [arrow(270, 196, 420, 196, BLUE, 5, 15), arrow(420, 236, 270, 236, RED, 2.4, 12)]
    b += [line(286+26*i, 178, 296+26*i, 172, BLUE, 1.8) for i in range(4)]+[line(292+26*i, 254, 302+26*i, 260, RED, 1.6) for i in range(4)]
    b += [keeper(664, 340, 1.25, -1, True, False)]
    save('1-pair.svg', W, H, b, 'Two gates of brass stand face to face. A thick blue rod flies from the left one to the right one, and a thin red rod flies back. The keeper stands beside them with a lantern')

    # ---- 2: the dictionary
    W, H, K = 760, 400, 38
    F, D = (60, 330), (440, 330)
    b = [rect(0, 0, W, H, PAPER), field(20, 74, 330, 300, *F, K), dark(410, 74, 330, 300, *D, 38, 18)]
    f = lambda x, y: (F[0]+K*x, F[1]-K*y)
    b += [arrow(*f(0, 0), *f(2, 1), BLUE, 5, 13), arrow(*f(2, 1), *f(5, 4), RED, 5, 13), arrow(*f(0, 0), *f(5, 4), GREEN, 5, 13), nail(*F)]
    b += [garland(*D, p, 0, n, 38, 18, n+1, c) for p, n, c in (((2, 1), 7, '#7fa8ff'), ((3, 3), 3, '#ff9c86'), ((5, 4), 1, '#8fe0a0'))]
    b += [label(118, 330, '2, 1', BLUE), label(230, 262, '3, 3', RED), label(130, 210, '5, 4', GREEN)]
    b += [label(690, 226, '2, 1', BLUE), label(602, 122, '3, 3', RED), label(492, 142, '5, 4', GREEN)]
    b += [rect(20, 20, 720, 40, '#fffdf7', f'rx="8" stroke="{BRASS}" stroke-width="2"'), text(250, 47, '2, 1', 21, BLUE), text(315, 47, '+', 21, INK), text(380, 47, '3, 3', 21, RED), text(445, 47, '=', 21, INK), text(510, 47, '5, 4', 21, GREEN)]
    b += [arrow(356, 236, 404, 236, INK, 3, 11), arrow(404, 262, 356, 262, INK, 3, 11)]
    save('2-dictionary.svg', W, H, b, 'On the left the white floor with the arrow 2, 1 and at its tip the arrow 3, 3, and together they are the arrow 5, 4. On the right the dark wall with three garlands of the same numbers. Two arrows between the pictures lead there and back')

    # ---- 3: across, through the frame, and back
    W, H, K = 760, 440, 22
    b = [rect(0, 0, W, H, PAPER)]
    A1, A2, C1, C2 = (50, 160), (560, 160), (60, 396), (570, 396)
    col = (INK, BLUE, RED)
    b += [field(20, 20, 200, 164, *A1, K), field(530, 20, 200, 164, *A2, K), dark(20, 256, 200, 164, *C1, 34, 13), dark(530, 256, 200, 164, *C2, 34, 13)]
    pts, res = ((2, 1), (5, 4), (6, 4)), ((1, 0), (1, 3), (2, 2))
    at = lambda o: lambda x, y: (o[0]+K*x, o[1]-K*y)
    b += [shade(at(A1), lambda x, y: (2*(x+1)+y, x+1+y), SHADE, .45), shade(at(A2), lambda x, y: (x+1, y), SHADE, .45), nail(*A1), nail(*A2)]
    b += [f'<circle cx="{at(o)(*p)[0]}" cy="{at(o)(*p)[1]}" r="6" fill="{c}" stroke="#fff" stroke-width="1.6"/>' for o, ps in ((A1, pts), (A2, res)) for p, c in zip(ps, col, strict=True)]
    lamp = ('#ffd95e', '#7fa8ff', '#ff9c86')
    b += [garland(*o, p, 0, n, 34, 13, n+1, c) for o, ps, ns in ((C1, pts, (4, 1, 1)), (C2, res, (4, 2, 3))) for p, n, c in zip(ps, ns, lamp, strict=True)]
    b += [arrow(120, 190, 120, 250, INK, 3.4, 13), arrow(630, 250, 630, 190, INK, 3.4, 13), arrow(228, 338, 330, 338, INK, 3.4, 13), arrow(420, 338, 522, 338, INK, 3.4, 13), frame(375, 388, 46, 100)]
    b += [f'<g opacity=".5">{line(228, 102, 340, 102, SOFT, 3, "stroke-dasharray=\"8 7\"")}{line(410, 102, 522, 102, SOFT, 3, "stroke-dasharray=\"8 7\"")}</g>', f'<path d="M358 85 l34 34 M392 85 l-34 34" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>']
    save('3-frame.svg', W, H, b, 'Above on the left the long slanted shadow on the white floor, above on the right the straight one. The direct way between them is crossed out. The way leads down to three garlands on the dark wall, through a narrow frame to three other garlands, and up again')

    # ---- 4: one step
    W, H, K = 760, 380, 62
    b = [rect(0, 0, W, H, WALL), rect(0, 176, W, 204, STONE), line(0, 176, W, 176, SOFT, 1.6)]
    g = lambda x, y: (290+(x*80)*(1-.09*y), 350-48*y)
    b += [line(*g(i, -1), *g(i, 3.625), JOINT, 1.4) for i in range(-6, 9)]+[line(0, 350-48*j, W, 350-48*j, JOINT, 1.4) for j in range(0, 4)]
    b += [rect(40, 60, 92, 130, '#ece5d3', f'rx="40" stroke="{JOINT}" stroke-width="2"'), f'<path d="M86 66 q10 26 2 50" fill="none" stroke="{WOOD}" stroke-width="2"/>', f'<path d="M78 116 l22 -4 l4 14 l-22 5 Z" fill="#c9a877" stroke="{INK}" stroke-width="1"/>']
    b += [shade(g, lambda x, y: (x+1, y), SHADE, .8), nail(*g(0, 0))]
    b += [arrow(g(0, 0)[0]+6, 366, g(1, 0)[0]-2, 366, RED, 4, 12)]
    b += [person('oliver', 282, 350, 1.5, 1, 40), person('alice', 575, 340, 1.4, -1, 16), keeper(700, 336, 1.25, -1, True, False)]
    save('4-one-step.svg', W, H, b, 'Oliver stands on the brass nail and looks down. His shadow lies on the white floor, straight and whole, but it begins one square to the right of him. Alice and the keeper look on. At the back is a light patch on the wall with a string, where a gate has stood')

    # ---- 5: the game of fifteen
    W, H = 760, 290
    b = [rect(0, 0, W, H, PAPER)]
    card = lambda x, y, n, c='#fffdf7': rect(x-22, y-30, 44, 60, c, f'rx="6" stroke="{INK}" stroke-width="1.6"')+text(x, y+10, str(n), 28, INK)
    b += [f'<g transform="rotate({(-4, 3, -2, 5, -3, 2, -5, 4, -2)[i]} {52+50*(i % 5)+25*(i//5)} {96+92*(i//5)})">{card(52+50*(i % 5)+25*(i//5), 96+92*(i//5), i+1)}</g>' for i in range(9)]
    b += [arrow(302, 144, 372, 144, INK, 3, 12)]
    S = ((2, 7, 6), (9, 5, 1), (4, 3, 8))
    b += [rect(446+78*j, 26+78*i, 78, 78, '#fffdf7', f'stroke="{INK}" stroke-width="2"')+text(485+78*j, 76+78*i, str(S[i][j]), 32, INK) for i in range(3) for j in range(3)]
    b += [f'<circle cx="{485+78*j}" cy="{65+78*i}" r="30" fill="none" stroke="{BLUE}" stroke-width="4.5"/>' for i, j in ((0, 0), (1, 1), (2, 2))]+[f'<path d="M{459+78*j} {39+78*i} l52 52 M{511+78*j} {39+78*i} l-52 52" stroke="{RED}" stroke-width="3.6" opacity=".6"/>' for i, j in ((0, 2), (1, 0))]
    save('5-fifteen.svg', W, H, b, 'On the left nine cards with the numbers 1 to 9 on a table. On the right the same numbers in a square: 2 7 6, then 9 5 1, then 4 3 8. The cards 2, 5 and 8 on the slant have rings, and 6 and 9 have crosses')

    # ---- the play
    b = [rect(0, 0, 460, 292, PAPER), field(14, 20, 200, 200, 74, 160, 26), dark(246, 20, 200, 200, 306, 160, 26, 26)]
    b += [arrow(74, 160, 126, 134, BLUE, 4, 12), nail(74, 160), garland(306, 160, (2, 1), -2, 3, 26, 26, 6, '#7fa8ff')]
    b += [frame(110+60*i, 284, 26, 46)+text(110+60*i, 268, '?', 20, INK) for i in range(5)]
    save('play-still.svg', 460, 292, b, 'On the left an arrow on the white floor, on the right the garland with the same two numbers on the dark wall, and below them five frames with question marks')
