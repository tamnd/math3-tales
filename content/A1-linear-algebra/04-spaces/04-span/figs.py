"""The pictures of A1 4.4. The path, the garlands and the coins use the numbers of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

BROWN, RUST = '#9a6b3f', '#b8452e'
WILLIAM = ('bernard', dict(coat='#8a6a3a', hair='#6b4a2b'))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" {extra}/>'


def at(p, x): return sum(c*x**k for k, c in enumerate(p))


def minus(n): return str(n).replace('-', '−')


# ---- 1: the path. Forward is up, one foot is U
U, OX, OY = 46, 90, 318


def brick(a, b, kind, back=False):
    """A crooked brick from corner (a, b): flat (2, 1) or steep (1, 2); a brick laid backwards goes the other way."""
    (p, q), c = ((2, 1), '#d08a5b') if kind == 'flat' else ((1, 2), '#b9a06a')
    s = -1 if back else 1
    x0, y0, x1, y1 = OX+U*a, OY-U*b, OX+U*(a+s*p), OY-U*(b+s*q)
    w = (0, 13) if kind == 'flat' else (13, 0)
    pts = [(x0-w[0], y0-w[1]), (x1-w[0], y1-w[1]), (x1+w[0], y1+w[1]), (x0+w[0], y0+w[1])]
    return poly(pts, c, f'stroke="{INK}" stroke-width="1.8"'+(' stroke-dasharray="7 4"' if back else ''))+arrow(x0, y0, x1, y1, INK, 2.2, 9)


b = [rect(0, 0, 640, 360, '#e9dfc4')]
b += [line(OX+U*i, 20, OX+U*i, 340, '#cfc19c', 1) for i in range(-1, 8)]+[line(30, OY-U*j, 430, OY-U*j, '#cfc19c', 1) for j in range(7)]
b += [brick(0, 0, 'flat'), brick(2, 1, 'steep'), brick(3, 3, 'steep')]
b += [brick(2, 1, 'flat'), brick(4, 2, 'steep', True)]
px, py = OX+4*U, OY-5*U
b += [rect(px-11, py-34, 22, 46, '#7d8a92', f'stroke="{INK}"'), f'<path d="M{px} {py-34} q0 -18 22 -12 l8 14" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>', line(px-11, py-18, px-27, py-8, INK, 5)]
lx, ly = OX+3*U, OY
b += [line(lx+12, ly+4, lx+12, ly-52, INK, 5), disc(lx+12, ly-58, 11, '#ffcf5a', f'stroke="{INK}" stroke-width="2"')]
b += [disc(OX, OY, 7, RED), person(WILLIAM, 510, 336, 1.25, -1, 40), person('alice', 594, 338, 1.2, -1, -60)]
b += [poly([(438, 330), (478, 330), (490, 316), (450, 316)], '#d08a5b', f'stroke="{INK}" stroke-width="1.5"')]
save('1-path.svg', 640, 360, b, 'A yard with a net of lines. From a red point one flat brick and two steep bricks lead to a pump; two flat bricks and one steep brick laid backwards lead to a lamp post. The builder points at them, and Alice looks on')


# ---- the garland in its gate
def garland(x, y, p, w=200, h=150, c=GOLD, u=None, frame=True, r=7.5):
    """Nine lamps on strings from a beam; (x, y) is the point of the beam over the lamp in the middle, height 0 is y+h/2."""
    dx, u = w/2/2.35, u or h/2/6
    g = rect(x-w/2, y, w, h, '#eef4f6', f'stroke="{SOFT}"') if frame else ''
    g += line(x-w/2, y+h/2, x+w/2, y+h/2, SOFT, 1.5, 'stroke-dasharray="5 4"')
    pts = [(x+dx*i/2, y+h/2-u*at(p, i/2)) for i in range(-4, 5)]
    g += ''.join(line(a, y, a, d, '#9aa3ab', 1) for a, d in pts)
    g += '<polyline points="'+' '.join(f'{x+dx*i/10:.1f},{y+h/2-u*at(p, i/10):.1f}' for i in range(-20, 21))+f'" fill="none" stroke="{WOOD}" stroke-width="1.6"/>'
    g += ''.join(disc(a, d, r, c, f'stroke="{INK}" stroke-width="1.4"') for a, d in pts)
    return g+rect(x-w/2-6, y-9, w+12, 10, WOOD, f'stroke="{INK}"')


b = []
for i, (p, s) in enumerate((((1, 0, 0), '1'), ((0, 1, 0), 'x'), ((0, 0, 1), 'x²'))): b += [garland(118+228*i, 20, p), text(118+228*i, 200, s, 24)]
b += [text(150, 330, '3 · 1  +  2 · x  −  x²', 26), text(300, 330, '=', 30), garland(480, 226, (3, 2, -1), 300, 190, u=14)]
b += [text(480+300/4.7*k, 440, minus(k), 16, '#6b655a') for k in range(-2, 3)]
save('2-garlands.svg', 692, 452, b, 'Three gates with nine lamps each: level, sloping up to the right, and a bowl. Below them a sum of the three and a gate with an arch whose top is right of the middle')


# ---- 3: the two boards
def board(x, y, vals, names, c):
    g = rect(x, y, 230, 108, c, f'rx="10" stroke="{INK}" stroke-width="2"')
    for i, (v, n) in enumerate(zip(vals, names, strict=True)):
        cx = x+42+73*i
        g += disc(cx, y+42, 24, PAPER, f'stroke="{INK}" stroke-width="2"')+text(cx, y+50, minus(v), 22)+rect(cx-33, y+76, 66, 22, PAPER, 'rx="5"')+text(cx, y+92, n, 13)
    return g


b = [board(20, 26, (3, 2, -1), ('1', 'x', 'x²'), BROWN), board(20, 172, (1, 3, -1), ('1', '1+x', '1+x+x²'), RUST)]
b += [arrow(258, 84, 318, 122, INK, 3, 12), arrow(258, 222, 318, 184, INK, 3, 12), garland(462, 54, (3, 2, -1), 260, 200, u=15), person('alice', 640, 300, 1.15, -1, -40), cat(690, 300, .8, '#3a3a40')]
save('3-boards.svg', 730, 310, b, 'A brown board with the handles 3, 2, −1 and a red board with the handles 1, 3, −1; from both of them an arrow leads to the same garland, an arch right of the middle')


# ---- 4: twice, and three times
def plot(x, y, p, c, marks, w=280, u=17):
    g = rect(x-w/2, y-95, w, 190, '#fbf6e8', f'stroke="{SOFT}"')+line(x-w/2, y, x+w/2, y, INK, 2)
    pts = [(x+54*i/20, y-u*at(p, i/20)) for i in range(-52, 53)]
    g += '<polyline points="'+' '.join(f'{a:.1f},{d:.1f}' for a, d in pts if abs(d-y) < 95)+f'" fill="none" stroke="{c}" stroke-width="5"/>'
    return g+''.join(disc(x+54*m, y, 9, 'none', f'stroke="{RED}" stroke-width="3.5"') for m in marks)


b = [plot(158, 110, (4, 0, -1), GREEN, (-2, 2)), plot(478, 110, (0, -4, 0, 1), BLUE, (-2, 0, 2)), text(158, 234, '2', 24), text(478, 234, '3', 24)]
save('4-wave.svg', 636, 244, b, 'An arch that meets a level line at two places, and a wave that meets it at three places')


# ---- 5: the coins
def piles(x, y, hs, c):
    g, d, t = line(x-14, y, x+5*58-4, y, INK, 3), [b-a for a, b in zip(hs, hs[1:], strict=False)], lambda n: ('+' if n > 0 else '')+minus(n)
    for i, h in enumerate(hs):
        g += ''.join(rect(x+58*i, y-15*(k+1), 38, 13, GOLD, f'rx="4" stroke="{INK}" stroke-width="1.3"') for k in range(h))+text(x+58*i+19, y+22, h, 17)
    g += ''.join(text(x+58*i+48, y+50, t(n), 17, BLUE) for i, n in enumerate(d))
    return g+''.join(text(x+58*i+77, y+80, t(q-p), 19, c) for i, (p, q) in enumerate(zip(d, d[1:], strict=False)))


b = [piles(30, 130, (0, 3, 4, 3, 0), GREEN), piles(366, 130, (3, 6, 3, 0, 3), RED)]
b += [rect(76, 194, 178, 28, 'none', f'rx="8" stroke="{GREEN}" stroke-width="2"'), rect(412, 194, 178, 28, 'none', f'rx="8" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"')]
save('5-coins.svg', 676, 236, b, 'Five piles of 0, 3, 4, 3, 0 coins, below them the steps +3, +1, −1, −3 and the changes −2, −2, −2; and five piles of 3, 6, 3, 0, 3 coins with the steps +3, −3, −3, +3 and the changes −6, 0, +6')

# ---- the play, standing still
b = [garland(210, 16, (0, 1, 0), 340, 190, u=14, r=9), *(disc(210+340/4.7*i/2, 111-14*at((3, 2, -1), i/2), 13, 'none', f'stroke="{RED}" stroke-width="3" stroke-dasharray="5 3"') for i in range(-4, 5)), text(400, 112, '?', 34, RED)]
save('play-still.svg', 420, 220, b, 'Nine lamps on strings in a sloping line, nine rings in an arch, and a question mark')
