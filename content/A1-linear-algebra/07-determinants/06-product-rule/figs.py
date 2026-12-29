"""The pictures of A1 7.6. The board is the square of the book, and the gates are A = (2 0; 0 3) and B = (1 1; 0 2) as in sums.py."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, arrow, line, person, save, text

BRASS, STONE, WATER = '#c9a13b', '#cfc8ba', '#9cc3d1'
GWEN = ('nell', dict(coat='#5b6b8c', hair='#3a2a22'))
CLERK = ('abel', dict(coat='#4a4458', hair='#d8d2c4'))
A, B, ONE, FLAT = ((2, 0), (0, 3)), ((1, 1), (0, 2)), ((1, 0), (0, 1)), ((1, 1), (1, 1))


def poly(points, fill, stroke=INK, w=1.6, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def plate(x, y, s, size=17, w=40):
    """A small brass plate with a number, held by two screws."""
    return f'<rect x="{x-w/2:.1f}" y="{y-13:.1f}" width="{w}" height="26" rx="4" fill="{BRASS}" stroke="{INK}"/><circle cx="{x-w/2+5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/><circle cx="{x+w/2-5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/>'+text(x, y+6, s, size, INK)


def candle(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-34" rx="26" ry="26" fill="#ffe9a8" opacity=".55"/><rect x="-4" y="-22" width="8" height="22" fill="{PAPER}" stroke="{INK}"/><path d="M0 -40 C7 -32 5 -24 0 -23 C-5 -24 -7 -32 0 -40 Z" fill="{GOLD}"/><path d="M-12 0 h24 l-3 5 h-18 Z" fill="{BRASS}" stroke="{INK}"/></g>'


def mul(p, q):
    return tuple(tuple(sum(p[i][t]*q[t][j] for t in (0, 1)) for j in (0, 1)) for i in (0, 1))


def board(ox, oy, k, m, w=2.2, back=WATER, bird='#fffdf7'):
    """The painted square of the book after the table m. The corner stone lies at (ox, oy)."""
    q = [(ox+k*(m[0][0]*x+m[0][1]*y), oy-k*(m[1][0]*x+m[1][1]*y)) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
    goose = (f'<path d="M.40 .30 V.12 H.36 V.08 H.48 V.12 H.44 V.30 Z M.54 .30 V.12 H.50 V.08 H.62 V.12 H.58 V.30 Z" fill="#d9843b"/><ellipse cx=".45" cy=".4" rx=".28" ry=".17" fill="{bird}"/>'
             f'<path d="M.24 .5 L.06 .62 L.2 .34 Z M.56 .4 L.61 .8 L.75 .8 L.73 .4 Z" fill="{bird}"/><circle cx=".68" cy=".8" r=".09" fill="{bird}"/><path d="M.75 .85 L.93 .78 L.75 .74 Z" fill="#d9843b"/><circle cx=".7" cy=".82" r=".018" fill="{INK}"/>')
    t = ' '.join(f'{v:.3f}' for v in (k*m[0][0], -k*m[1][0], k*m[0][1], -k*m[1][1], ox, oy))
    return poly(q, back, INK, w)+f'<g transform="matrix({t})">{goose}</g>'


def seams(ox, oy, k, m, nx, ny, c=INK):
    """The lines that cut the board into nx times ny pieces, after the table m."""
    f = lambda x, y: (ox+k*(m[0][0]*x+m[0][1]*y), oy-k*(m[1][0]*x+m[1][1]*y))
    return ''.join(line(*f(i/nx, 0), *f(i/nx, 1), c, 1.6, 'stroke-dasharray="5 4"') for i in range(1, nx))+''.join(line(*f(0, j/ny), *f(1, j/ny), c, 1.6, 'stroke-dasharray="5 4"') for j in range(1, ny))


def gate(x, y, s, number=None):
    """A wooden gate with its brass plate; y is the ground."""
    g = f'<path d="M{x-38*s} {y} V{y-92*s} a{38*s} {30*s} 0 0 1 {76*s} 0 V{y} h{-10*s} V{y-90*s} a{28*s} {22*s} 0 0 0 {-56*s} 0 V{y} Z" fill="#8a5a34" stroke="{INK}" stroke-width="{1.6*s:.1f}"/>'
    return g+(plate(x, y-140*s, number, 17*s, 40*s) if number is not None else '')


# ---- 1: the cellar with the ten springs
b = ['<rect width="760" height="380" fill="#57505f"/><rect y="300" width="760" height="80" fill="#3d3745"/>']
b += [f'<path d="M{x} 300 V120 a{58} {70} 0 0 1 116 0 V300 Z" fill="#6b6373"/>' for x in range(20, 700, 122)]
b += ['<circle cx="196" cy="214" r="118" fill="#f6dc92" opacity=".22"/>']
for i, n in enumerate((1, 1, 2, 1, -1, 1, 1, '½', 3, 1)):
    b.append(gate(352+i*42, 318-i*3, .52-.008*i, n))
b += [board(24, 326, 74, ONE), person(CLERK, 238, 326, 1.05, 1, 24), candle(284, 262, 1.0), person('alice', 302, 352, .86, 1, 24), person('oliver', 134, 336, .92, 1, -20), person(GWEN, 184, 342, .95, 1, 10)]
save('1-cellar.svg', 760, 380, b, 'A long cellar with ten wooden gates in a row, each with a brass number above it, the clerk with a candle, the children, Gwen, and a square board with a painted goose')

# ---- 2: one square, six squares, twelve
b = [f'<rect width="760" height="400" fill="{PAPER}"/>']
k = 56
b += [board(26, 372, k, ONE), plate(26+k/2, 296, 1, 20, 46), arrow(98, 344, 164, 344, SOFT, 4, 12), plate(131, 314, 6, 18, 42)]
b += [board(196, 372, k, A), seams(196, 372, k, A, 2, 3), plate(196+k, 180, 6, 20, 46), arrow(330, 344, 396, 344, SOFT, 4, 12), plate(363, 314, 2, 18, 42)]
b += [board(430, 372, k, mul(B, A)), seams(430, 372, k, mul(B, A), 2, 3), plate(430+2.5*k+62, 344, 12, 20, 52)]
for x0, m in ((196, A), (430, mul(B, A))):
    f = lambda x, y, x0=x0, m=m: (x0+k*(m[0][0]*x+m[0][1]*y), 372-k*(m[1][0]*x+m[1][1]*y))
    b.append(poly([f(0, 0), f(.5, 0), f(.5, 1/3), f(0, 1/3)], '#f3cf6b', RED, 3, 'fill-opacity=".55"'))
save('2-twelve.svg', 760, 400, b, 'The goose board as one square, then two wide and three high in six squares, then leaning and twice as high in six leaning pieces; one of the six pieces is marked, and it has become two squares big')

# ---- 3: the two gates in both orders
b = [f'<rect width="760" height="340" fill="{PAPER}"/>', line(380, 20, 380, 320, SOFT, 2)]
k = 44
for x0, m, p, q in ((150, mul(B, A), 6, 2), (530, mul(A, B), 2, 6)):
    b += [board(x0, 310, k, m), gate(x0-104, 310, .66, p), gate(x0-46, 310, .66, q), plate(x0+190 if x0 > 400 else x0+186, 290, 12, 20, 52)]
save('3-orders.svg', 760, 340, b, 'On the left the goose after the gates six and two, on the right after the gates two and six; the two leaning boards have different shapes, and both have the number twelve')

# ---- 4: the gate with the chain
b = ['<rect width="760" height="300" fill="#efe5d0"/>']
k = 84
b += [board(60, 250, k, ONE), arrow(168, 210, 236, 210, SOFT, 4, 12), gate(310, 262, 1.15, 0)]
b += [f'<g fill="none" stroke="#6d6a66" stroke-width="4">{"".join(f"<ellipse cx={chr(34)}{276+i*11.5:.1f}{chr(34)} cy={chr(34)}{196+(3-abs(i-3))*5}{chr(34)} rx={chr(34)}7{chr(34)} ry={chr(34)}4.5{chr(34)}/>" for i in range(7))}</g>']
b += [arrow(384, 210, 452, 210, SOFT, 4, 12), line(500, 250, 500+2*k, 250-2*k, INK, 6), line(503, 247, 497+2*k, 253-2*k, WATER, 3)]
c = (500+k, 250-k)
b += [f'<circle cx="{c[0]}" cy="{c[1]}" r="8" fill="{RED}"/>', plate(690, 236, 0, 20, 46), f'<circle cx="{60+k}" cy="250" r="7" fill="{RED}"/><circle cx="60" cy="{250-k}" r="7" fill="{RED}"/>']
save('4-flat.svg', 760, 300, b, 'The goose board goes through a gate with a chain and the number nought and comes out as a thin slanting stroke; two red corners of the board have become one single red point')

# ---- 5: folding
b = [f'<rect width="760" height="260" fill="{PAPER}"/>']
b += [f'<rect x="30" y="40" width="240" height="180" fill="#fffdf7" stroke="{INK}" stroke-width="2"/>', line(150, 40, 150, 220, BLUE, 2.4, 'stroke-dasharray="8 6"'), arrow(290, 130, 340, 130, SOFT, 4, 12)]
b += [f'<rect x="{360+3*i}" y="{40-3*i}" width="120" height="180" fill="#fffdf7" stroke="{INK}" stroke-width="2"/>' for i in (1, 0)]
b += [line(360, 100, 480, 100, RED, 2.4, 'stroke-dasharray="8 6"'), line(360, 160, 480, 160, RED, 2.4, 'stroke-dasharray="8 6"'), arrow(500, 130, 550, 130, SOFT, 4, 12)]
b += [f'<rect x="{580+3*i}" y="{112-3*i}" width="120" height="60" fill="{"#fbf3df" if i % 2 else "#fffdf7"}" stroke="{INK}" stroke-width="1.6"/>' for i in range(5, -1, -1)]
b += [text(424, 244, 2, 20), text(640, 244, '2 · 3', 20), text(150, 244, 1, 20)]
save('5-fold.svg', 760, 260, b, 'A sheet of paper, the same sheet folded in two, and then folded in three; the packet at the end has six layers')

# ---- the still picture of the play
b = ['<rect width="460" height="280" rx="12" fill="#e9dfc9"/>', board(30, 230, 46, ONE), gate(130, 236, .9, 6), gate(214, 236, .9, 2), board(282, 236, 32, mul(B, A)), plate(420, 200, '?', 18, 40)]
save('play-still.svg', 460, 280, b, 'The goose board in front of two gates with the numbers six and two, and the large leaning board behind them with a question mark')
