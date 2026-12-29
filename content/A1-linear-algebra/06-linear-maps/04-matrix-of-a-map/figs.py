"""The pictures of A1 6.4: the old page and the card, the garlands, the machine on four bolts, the pins and the baskets."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save, text

STONE, JOINT, WALL, BRASS, CLOAK = '#f4f0e4', '#d9d2bf', '#e3dcc9', '#b98d3c', '#8d8c88'


def path(pts, c, o=1.0, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" opacity="{o}" {extra}/>'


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


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" fill="{c}" {extra}/>'


def garland(cx, cy, p, x0, x1, kx, ky, n=11, c='#ffd95e'):
    """Lamps on the curve p[0] + p[1]x + p[2]x^2 on a dark wall. The zero is at (cx, cy)."""
    at = lambda x: (cx+kx*x, cy-ky*sum(q*x**i for i, q in enumerate(p)))
    pts = [at(x0+(x1-x0)*i/40) for i in range(41)]
    lamps = [at(x0+(x1-x0)*i/(n-1)) for i in range(n)]
    return '<path d="M'+' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)+f'" fill="none" stroke="{SOFT}" stroke-width="1.6"/>'+''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="9" fill="{c}" opacity=".25"/><circle cx="{a:.1f}" cy="{b:.1f}" r="4" fill="{c}"/>' for a, b in lamps)


def dark(x, y, w, h, cx, cy, kx, ky):
    """A piece of the dark wall with squares and its two axes."""
    g = rect(x, y, w, h, NIGHT, 'rx="6"')
    for i in range(-20, 21):
        if x < cx+kx*i < x+w:
            g += line(cx+kx*i, y, cx+kx*i, y+h, '#8f98b5' if i == 0 else '#4a5270', 1.1)
        if y < cy-ky*i < y+h:
            g += line(x, cy-ky*i, x+w, cy-ky*i, '#8f98b5' if i == 0 else '#4a5270', 1.1)
    return g


def frame(x, y, w=34, h=74):
    """A gate as narrow as a picture frame, with its foot at (x, y)."""
    return rect(x-w/2, y-h, w, h, '#e7cf97', f'rx="4" stroke="{BRASS}" stroke-width="7"')


def plate(x, y, rows, cw=30, ch=30, blank=False):
    """A brass plate with numbers. Its top left corner is at (x, y)."""
    w, h = cw*len(rows[0])+16, ch*len(rows)+14
    g = rect(x, y, w, h, '#e7cf97', f'rx="6" stroke="{BRASS}" stroke-width="3"')
    if not blank:
        g += ''.join(text(x+8+cw*(j+.5), y+7+ch*(i+.5)+7, str(v), 20, INK) for i, row in enumerate(rows) for j, v in enumerate(row))
    return g


def petal(x, y, s=1.0):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 0 C-14 -10 -12 -30 2 -36 C14 -28 14 -8 0 0 Z M0 0 C1 -12 2 -22 2 -32" fill="#b9826b" stroke="{INK}" stroke-width="1.2"/>'


NIGHT = '#262c45'
faint = lambda g: f'<g opacity=".55">{g}</g>'

if __name__ == '__main__':
    # ---- 1: the page and the card
    W, H, K = 760, 400, 25
    b = [rect(0, 0, W, H, WALL)]
    b += [f'<g transform="rotate(-2 190 200)">{rect(38+4*i, 26+3*i, 290, 340, PAPER, f"""stroke="{SOFT}" stroke-width="1" """)}</g>' for i in (4, 3, 2, 1, 0)]
    go = lambda x, y: (2*x+y, x+3*y)
    rods = [(1, 0), (3, 1), (0, 1), (2, 2), (4, 2), (5, 0), (1, 4), (3, 3), (2, 1), (0, 5), (6, 1)]
    col = {(1, 0): BLUE, (0, 1): RED, (4, 2): GREEN}
    for i, p in enumerate(rods):
        y = 62+27*i
        c = col.get(p, SOFT)
        b += [f'<g transform="rotate(-2 190 200)">{text(112, y, f"({p[0]}, {p[1]})", 17, c)}{arrow(150, y-5, 186, y-5, c, 2, 8)}{text(240, y, f"({go(*p)[0]}, {go(*p)[1]})", 17, c)}</g>']
    to = lambda x, y: (416+K*x, 340-K*y)
    b += [rect(388, 34, 340, 334, PAPER, f'rx="10" stroke="{BRASS}" stroke-width="4"')]
    b += [line(to(i, 0)[0], 60, to(i, 0)[0], 355, JOINT, 1.1) for i in range(12)]+[line(400, to(0, j)[1], 716, to(0, j)[1], JOINT, 1.1) for j in range(12)]
    b += [arrow(*to(0, 0), *to(10, 10), GREEN, 3.4, 12)]
    b += [faint(arrow(*to(2*i, i), *to(2*i+2, i+1), BLUE, 2.4, 10)) for i in range(1, 4)]+[arrow(*to(0, 0), *to(2, 1), BLUE, 4, 10)]
    b += [faint(arrow(*to(8+i, 4+3*i), *to(9+i, 7+3*i), RED, 2.4, 10)) for i in range(2)]+[arrow(*to(0, 0), *to(1, 3), RED, 4, 10)]
    b += [text(*to(2.1, .25), '(2, 1)', 16, BLUE, 'start'), text(*to(.5, 3.3), '(1, 3)', 16, RED), text(*to(9.6, 10.35), '(10, 10)', 16, GREEN, 'end'), plate(626, 268, ((2, 1), (1, 3))), nail(*to(0, 0))]
    save('1-two-rods.svg', W, H, b, 'On the left a thick heap of pages with many lines, for example (4, 2) becomes (10, 10). On the right one card with squared paper: the arrows (2, 1) and (1, 3), and four of the first with two of the second reach (10, 10). In the corner the plate 2 1 over 1 3')

    # ---- 2: the garlands
    W, H = 760, 470
    b = [rect(0, 0, W, H, PAPER)]
    keys = (((1, 0, 0), (0, 0)), ((0, 1, 0), (1, 0)), ((0, 0, 1), (0, 2)))
    for i, (p, q) in enumerate(keys):
        x = 14+250*i
        b += [dark(x, 34, 92, 150, x+46, 150, 20, 20), garland(x+46, 150, p, -1.6, 1.6, 20, 20, 9), frame(x+120, 148), dark(x+142, 34, 92, 150, x+188, 110, 20, 20), garland(x+188, 110, q, -2 if q[1] == 0 else -1.7, 2 if q[1] == 0 else 1.7, 20, 20, 9, '#9fd8ff')]
        b += [text(x+46, 24, ('1', 'x', 'x²')[i], 18, INK), text(x+188, 24, ('0', '1', '2x')[i], 18, INK)]
    b += [dark(110, 232, 200, 222, 210, 424, 60, 14), garland(210, 424, (5, 3, 4), -1.5, 1.1, 60, 14, 15), frame(380, 390, 48, 110), dark(450, 232, 200, 222, 550, 350, 60, 14), garland(550, 350, (3, 8), -1.25, .62, 60, 14, 13, '#9fd8ff')]
    b += [text(210, 222, '5 + 3x + 4x²', 18, INK), text(550, 222, '3 + 8x', 18, INK), arrow(318, 340, 344, 340, INK, 2.4, 9), arrow(414, 340, 442, 340, INK, 2.4, 9)]
    b += [text(120, 424-14*5+5, '5', 14, '#ffd95e', 'start'), text(460, 350-14*3+5, '3', 14, '#9fd8ff', 'start'), person('oliver', 56, 456, 1.2, 1, -10), person('alice', 704, 456, 1.2, -1, 20)]
    save('2-garlands.svg', W, H, b, 'Above, three garlands of lamps on dark walls go through a narrow gate: 1 becomes 0, x becomes 1, and x squared becomes 2x. Below, the garland 5 + 3x + 4x squared becomes the straight garland 3 + 8x')

    # ---- 3: the machine on four bolts
    W, H, K = 760, 400, 44
    b = [rect(0, 0, W, H, WALL), rect(0, 300, W, 100, STONE)]+[line(x, 300, 380+(x-380)*1.7, H, JOINT, 1.3) for x in range(-20, 800, 60)]
    b += [rect(290, 90, 180, 236, '#5f7f68', f'rx="8" stroke="{INK}" stroke-width="2"'), rect(306, 326, 148, 14, '#4a6552', f'stroke="{INK}" stroke-width="1.4"')]
    b += [rect(308, 214, 38, 70, INK, 'rx="4"'), rect(414, 214, 38, 70, INK, 'rx="4"'), plate(342, 116, ((2, 1), (1, 1)), 30, 30, True), line(352, 178, 370, 126, '#fff8dd', 6, 'opacity=".8"'), line(372, 178, 390, 126, '#fff8dd', 3, 'opacity=".8"')]
    b += [f'<circle cx="{x}" cy="{y}" r="7" fill="{SOFT}" stroke="{INK}" stroke-width="1.6"/>'+line(x-4, y, x+4, y, INK, 1.6) for x, y in ((280, 334), (480, 334), (268, 360), (492, 360))]+[f'<path d="M290 322 L262 366 H498 L470 322" fill="none" stroke="{INK}" stroke-width="2"/>']
    left, right = (lambda x, y: (92+K*x, 236-K*y)), (lambda x, y: (548+K*x, 236-K*y))
    for to, x0, x1, a, c in ((left, -1, 3, (1, 0), (0, 1)), (right, 0, 4, (2, 1), (1, 1))):
        b += [rect(to(x0, 0)[0]-12, 60, K*(x1-x0)+24, 208, PAPER, f'stroke="{SOFT}"')]+[line(to(i, 0)[0], 60, to(i, 0)[0], 268, JOINT, 1.2) for i in range(x0, x1+1)]+[line(to(x0, 0)[0]-12, to(0, j)[1], to(x1, 0)[0]+12, to(0, j)[1], JOINT, 1.2) for j in range(4)]
        b += [arrow(*to(0, 0), *to(*a), BLUE, 4.4, 13), arrow(*to(0, 0), *to(*c), RED, 4.4, 13), nail(*to(0, 0))]
    b += [text(*left(1.2, -.12), '(1, 0)', 16, BLUE, 'start'), text(*left(.15, 1.1), '(0, 1)', 16, RED, 'start'), text(*right(2.15, .9), '(2, 1)', 16, BLUE, 'start'), text(*right(.9, 1.3), '(1, 1)', 16, RED)]
    b += [person('oliver', 66, 390, 1.15, 1, 30), person('alice', 150, 392, 1.15, 1, -10), keeper(690, 392, 1.1, -1, 10, False), f'<g transform="translate(588 352)"><path d="M0 0 Q-20 -10 -42 -2 V-30 Q-20 -38 0 -28 Q20 -38 42 -30 V-2 Q20 -10 0 0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/><path d="M0 -28 V0" stroke="{SOFT}"/></g>', petal(592, 334, .95)]
    save('3-machine.svg', W, H, b, 'A green machine stands on the white stones, held by four bolts. The brass plate on its front is blank. The arrow (1, 0) becomes (2, 1) and the arrow (0, 1) becomes (1, 1). The keeper stands beside a thin open book with a dry petal in it')

    # ---- 4: the empty wall and the pins
    W, H, K = 760, 400, 52
    b = [rect(0, 0, W, H, '#cdc6b4'), rect(118, 20, 489, 252, '#fbf5df')]+[line(144+K*i, 20, 144+K*i, 272, JOINT, 1.4) for i in range(9)]+[line(118, 246-K*j, 607, 246-K*j, JOINT, 1.4) for j in range(5)]
    b += [rect(0, 272, W, 128, STONE), line(0, 272, W, 272, INK, 1.6)]+[line(x, 272, 380+(x-380)*1.9, H, JOINT, 1.3) for x in range(-20, 800, 60)]+[line(0, 316, W, 316, JOINT, 1.3)]
    for i in range(13):
        x = 250+22*i+(9 if i > 8 else 0)
        b += [line(x, 348, x+5, 372, '#6f6d66', 2.4), f'<circle cx="{x}" cy="346" r="4.6" fill="{RED if i % 3 else BLUE}" stroke="{INK}" stroke-width="1"/>']
    b += [person('oliver', 206, 390, 1.3, 1, -50), person('alice', 330, 300, 1.05, 1, 52), keeper(668, 372, 1.25, -1, 60, False)]
    save('4-pins.svg', W, H, b, 'The far wall with its squares is empty. Alice lays a hand on it. In front of it on the white stones lies a neat row of pins, and Oliver looks down at them. The keeper lifts the lantern')

    # ---- 5: the baskets
    W, H = 760, 290
    apple = lambda x, y: f'<circle cx="{x}" cy="{y}" r="15" fill="{RED}" stroke="{INK}" stroke-width="1.4"/><path d="M{x} {y-13} q2 -10 9 -11" fill="none" stroke="{INK}" stroke-width="2"/>'
    egg = lambda x, y: f'<path d="M{x-12} {y+3} C{x-12} {y-22} {x+12} {y-22} {x+12} {y+3} C{x+12} {y+18} {x-12} {y+18} {x-12} {y+3} Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
    bun = lambda x, y: f'<path d="M{x-20} {y+13} Q{x-24} {y-14} {x} {y-14} Q{x+24} {y-14} {x+20} {y+13} Z" fill="#d6a255" stroke="{INK}" stroke-width="1.4"/><path d="M{x-8} {y-6} l5 8 M{x+4} {y-7} l5 8" stroke="{INK}" stroke-width="1.4"/>'
    b = [rect(0, 0, W, H, PAPER), rect(0, 214, W, 76, STONE), line(0, 214, W, 214, SOFT, 2)]
    for x, (p, q) in ((110, (apple, egg)), (290, (egg, bun)), (470, (apple, bun))):
        b += [f'<path d="M{x-46} 160 Q{x} 40 {x+46} 160" fill="none" stroke="{WOOD}" stroke-width="7"/>', p(x-21, 144), q(x+20, 144), f'<path d="M{x-58} 154 H{x+58} L{x+44} 222 H{x-44} Z" fill="#c9a77a" stroke="{INK}" stroke-width="1.8"/>']
        b += [line(x-54+3*k, 171+17*k, x+54-3*k, 171+17*k, WOOD, 2) for k in range(3)]
        b += [rect(x-34, 236, 68, 34, '#fff', f'rx="4" stroke="{SOFT}" stroke-width="1.6"'), text(x-14, 260, '?', 20, BLUE), text(x+14, 260, '?', 20, GREEN)]
    b += [apple(596, 76), egg(642, 78), bun(692, 77), plate(570, 102, (('', '', ''), ('', '', '')), 48, 42, True)]+[rect(582+47*i, 113+42*j, 38, 34, '#fff8e4', f'rx="4" stroke="{BRASS}" stroke-width="1.4"') for i in range(3) for j in range(2)]
    save('5-baskets.svg', W, H, b, 'Three baskets with bills on which the price and the weight are missing: an apple and an egg, an egg and a bun, an apple and a bun. Beside them is an empty plate with a column for the apple, the egg and the bun and with two rows')

    # ---- the play
    b = [rect(0, 0, 460, 292, PAPER), dark(12, 20, 180, 190, 102, 116, 40, 9), garland(102, 116, (1, 1, 2), -2, 1.8, 40, 9, 13), frame(230, 160, 46, 100), dark(268, 20, 180, 190, 358, 116, 40, 9), garland(358, 116, (5, 1), -2, 2, 40, 9, 13, '#9fd8ff'), plate(174, 218, (('?', '?', '?'), ('?', '?', '?')), 32, 27), text(230, 116, '?', 30, INK)]
    save('play-still.svg', 460, 292, b, 'A bent garland of lamps on the left, a closed frame with a question mark in the middle, a straight garland on the right, and below a plate with six question marks')
