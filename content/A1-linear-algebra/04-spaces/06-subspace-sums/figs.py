"""The pictures of A1 4.6. The handles, the tablecloth and the square of the trick are those of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, arrow, line, person, save, text

GREY, CLOTH = '#6b655a', ((3, 0, 3), (2, 0, 2))
TALL, SHORT = ('nell', dict(coat='#3f5d4a', hair='#5a3b22', h=165)), ('edmund', dict(coat='#8a4a2f', hair='#4a4038', h=100))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def minus(n): return str(n).replace('-', '−')


def lamp(x, y, n, r=20, number=True):
    """A lamp with its number: the brighter, the larger the disc of light in it."""
    g = disc(x, y, r, '#222c42', f'stroke="{INK}" stroke-width="2"')
    if n: g += disc(x, y, r*(.45+.05*n), '#ffcf5a')
    return g+(text(x, y+6, minus(n), 17, INK if n else PAPER) if number else '')


def handle(x, y, n, c, r=16):
    return disc(x, y, r, PAPER, f'stroke="{c}" stroke-width="4"')+text(x, y+6, minus(n), 17, c)


def board(x, y, r, c, s=52, shut=False):
    """Three rows and three columns: her handles at the left (blue), his handles above (red)."""
    g = rect(x-s*.55, y-s*.55, 2*s+s*1.1, 2*s+s*1.1, '#e9dcc0', f'rx="8" stroke="{INK}" stroke-width="2"')
    for i, a in enumerate(r): g += line(x-s*1.1, y+s*i, x+2*s, y+s*i, BLUE, 3)+handle(x-s*1.1, y+s*i, a, BLUE)
    for j, b in enumerate(c): g += line(x+s*j, y-s*1.1, x+s*j, y+2*s, RED, 3, 'stroke-dasharray="6 4"')+handle(x+s*j, y-s*1.1, b, RED)
    g += ''.join(lamp(x+s*j, y+s*i, a+b) for i, a in enumerate(r) for j, b in enumerate(c))
    if shut: g += rect(x+2*s-13, y-s*1.1-46, 26, 20, GOLD, f'rx="3" stroke="{INK}" stroke-width="2"')+f'<path d="M{x+2*s-7} {y-s*1.1-46} v-6 a7 7 0 0 1 14 0 v6" fill="none" stroke="{INK}" stroke-width="3"/>'
    return g


# ---- 1: the two of them and the wires
b = [rect(0, 0, 720, 370, '#cfdcec'), rect(0, 300, 720, 70, '#c9a878')]
rows, cols, X, Y, S = (3, 0, 3, 1), (4, 1, 4, 1, 4, 1), 250, 48, 56
for i, a in enumerate(rows): b += [line(200, Y+S*i, X+S*5+20, Y+S*i, BLUE, 3), handle(196, Y+S*i, a, BLUE)]
for j, c in enumerate(cols): b += [line(X+S*j, Y-22, X+S*j, Y+S*3+50, RED, 3, 'stroke-dasharray="6 4"'), handle(X+S*j, Y+S*3+56, c, RED)]
b += [lamp(X+S*j, Y+S*i, a+c, 17, False) for i, a in enumerate(rows) for j, c in enumerate(cols)]
b += [person(TALL, 110, 352, 1.15, 1, 60), person(SHORT, 620, 352, 1.15, -1, 40)]
save('1-wires.svg', 720, 370, b, 'Over a square hang 24 lamps at the crossings of four blue wires from left to right and six broken red wires from front to back. A very tall person stands at the handles of the rows, and a very short one at the handles of the columns')

# ---- 2: across plus down is a tablecloth
b = []
for x, r, c in ((88, CLOTH[0], (0, 0, 0)), (338, (0, 0, 0), CLOTH[1]), (588, *CLOTH)): b.append(board(x, 84, r, c, 50))
b += [text(236, 144, '+', 34), text(486, 144, '=', 34)]
save('2-cloth.svg', 720, 226, b, 'Three boards of nine lamps. Bright stripes across, plus bright stripes down, is a tablecloth with the brightest lamps where two stripes meet')

# ---- 3: three ways to one tablecloth
b = [board(x, 126, r, c, 50, k == 2) for k, (x, r, c) in enumerate(((88, *CLOTH), (338, (4, 1, 4), (1, -1, 1)), (588, (5, 2, 5), (0, -2, 0))))]
save('3-ways.svg', 720, 268, b, 'The same tablecloth on three boards. The handles of the rows are 3, 0, 3, then 4, 1, 4, then 5, 2, 5. The handles of the columns are 2, 0, 2, then 1, −1, 1, then 0, −2, 0. On the third board a padlock hangs on the last column')

# ---- 4: the cross, and the whole map
U, b = 34, []
for k, x in enumerate((100, 420)):
    y = 150
    b.append(rect(x-2*U, y-4*U, 6*U, 6*U, '#fbf6e8', f'stroke="{SOFT}"'))
    if k: b.append(rect(x-2*U, y-4*U, 6*U, 6*U, GREEN, 'opacity=".25"'))
    b += [line(x-2*U, y-U*i, x+4*U, y-U*i, '#d9cfb8', 1) for i in range(-1, 4)]+[line(x+U*i, y-4*U, x+U*i, y+2*U, '#d9cfb8', 1) for i in range(-1, 4)]
    b += [line(x-2*U, y, x+4*U, y, BLUE, 7), line(x, y-4*U, x, y+2*U, RED, 7, 'stroke-dasharray="14 6"')]
    if k: b += [arrow(x, y, x+2*U, y, INK, 4, 12), arrow(x+2*U, y, x+2*U, y-3*U, INK, 4, 12), disc(x+2*U, y-3*U, 8, GOLD, f'stroke="{INK}" stroke-width="2"')]
    else: b += [disc(x+2*U, y-3*U, 8, PAPER, f'stroke="{INK}" stroke-width="2"'), text(x+2*U+22, y-3*U+7, '?', 24)]
save('4-cross.svg', 590, 232, b, 'Two maps. On the left a street and an alley form a cross, and a point beside it has a question mark. On the right the whole map is coloured, and two steps along and three steps up lead to the point')

# ---- 5: the trick
r, c, S, X, Y, b = (1, 4, 6), (2, 5, 8), 70, 130, 90, []
b.append(rect(X-S/2, Y-S/2, 3*S, 3*S, '#fffdf2', f'stroke="{INK}" stroke-width="3"'))
b += [line(X-S/2+S*i, Y-S/2, X-S/2+S*i, Y+S*2.5, INK, 2)+line(X-S/2, Y-S/2+S*i, X+S*2.5, Y-S/2+S*i, INK, 2) for i in (1, 2)]
b += [text(X-S*.95, Y+S*i+8, a, 24, '#a89f8c') for i, a in enumerate(r)]+[text(X+S*j, Y-S*.72, a, 24, '#a89f8c') for j, a in enumerate(c)]
ring = {(0, 1), (1, 2), (2, 0)}
for i, p in enumerate(r):
    for j, q in enumerate(c):
        x, y, on = X+S*j, Y+S*i, (i, j) in ring
        b.append(text(x, y+10, p+q, 28, INK if on else GREY))
        b.append(disc(x, y, 27, 'none', f'stroke="{RED}" stroke-width="5"') if on else line(x-20, y+20, x+20, y-20, GREY, 2))
b.append(text(440, Y+S+12, '6 + 12 + 8 = 26', 28))
save('5-trick.svg', 580, 290, b, 'A square with the numbers 3, 6, 9, then 6, 9, 12, then 8, 11, 14. The numbers 6, 12 and 8 have a ring, the others are crossed out, and beside it stands 6 plus 12 plus 8 is 26')

# ---- the play, standing still
b = [board(100, 94, (3, 0, 3), (0, 0, 0), 62)]
b += [text(100+62*j+27, 94+62*i-14, a+q, 15, RED) for i, a in enumerate(CLOTH[0]) for j, q in enumerate(CLOTH[1])]
b.append(text(330, 176, '?', 70, RED))
save('play-still.svg', 400, 264, b, 'A board of nine lamps with bright stripes across. Small red numbers beside the lamps show the tablecloth that is wanted')
