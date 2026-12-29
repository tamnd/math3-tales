"""The pictures of A1 2.4: three witnesses at the stall, the line of answers with its copy through nought, and the three fates."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text


def bun(x, y, s=1.0):
    """A bun of milk dough whose lower middle is (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-17 -3 C-18 -20 18 -20 17 -3 C12 2 -12 2 -17 -3 Z" fill="#d99a4e" stroke="{INK}" stroke-width="1.4"/><path d="M-9 -11 C-4 -15 4 -15 9 -11" fill="none" stroke="#f6d9a5" stroke-width="3" stroke-linecap="round"/></g>'


def tart(x, y, s=1.0):
    """A tart with jam whose lower middle is (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-17 -11 L-12 0 H12 L17 -11 Z" fill="#e3bd7c" stroke="{INK}" stroke-width="1.4"/><ellipse cx="0" cy="-11" rx="17" ry="5" fill="#a8324a" stroke="{INK}" stroke-width="1.4"/></g>'


def bubble(x, y, p, q, tip, down=92):
    """What a witness says: the price of a bun and the price of a tart. The tip shows down to the mouth."""
    g = f'<path d="M{x-46} {y} h92 a10 10 0 0 1 10 10 v52 a10 10 0 0 1 -10 10 h-34 L{tip} {y+down} L{x-8} {y+72} h-38 a10 10 0 0 1 -10 -10 v-52 a10 10 0 0 1 10 -10 Z" fill="#fffdf4" stroke="{INK}" stroke-width="1.6"/>'
    return g+bun(x-28, y+30, .9)+text(x+22, y+30, p, 22)+tart(x-28, y+62, .9)+text(x+22, y+62, q, 22)


# ---- 1: the stall
b = ['<rect width="760" height="400" fill="#d6e4ea"/>', '<rect y="322" width="760" height="78" fill="#c9bfa9"/>', *(line(0, y, 760, y, '#b3a88f', 1.5) for y in (344, 370))]
b += [f'<rect x="{x}" y="{y}" width="{w}" height="{322-y}" fill="{c}" stroke="#a79c86"/>' for x, y, w, c in ((-6, 60, 140, '#e6d6b8'), (134, 20, 170, '#dcc7a2'), (586, 40, 180, '#e6d6b8'))]
b += [f'<rect x="{x}" y="{y}" width="30" height="40" fill="#9db7c4" stroke="#a79c86" stroke-width="2"/>' for x, y in ((628, 78), (698, 78))]
b += [line(344, 130, 344, 322, WOOD, 8), line(556, 130, 556, 322, WOOD, 8), f'<rect x="380" y="24" width="140" height="62" fill="#fdfdfb" stroke="{WOOD}" stroke-width="6"/>', line(400, 86, 400, 104, WOOD, 5), line(500, 86, 500, 104, WOOD, 5)]
b += [person(('clara', dict(coat='#b05f6d', hair='#8a5a2b')), 450, 372, 1.18, -1, 20)]
b += [f'<path d="M{326+i*31} 104 h31 l{0} 36 a15.5 11 0 0 1 -31 0 Z" fill="{RED if i % 2 == 0 else "#fdf6e6"}" stroke="{INK}" stroke-width="1.2"/>' for i in range(8)]
b += [f'<rect x="326" y="284" width="248" height="14" fill="#8a5a34" stroke="{INK}"/><rect x="336" y="298" width="228" height="86" fill="{WOOD}" stroke="{INK}"/>', *(line(x, 298, x, 384, '#8a5a34', 2) for x in (393, 450, 507))]
b += [bun(350, 284, .85), bun(380, 284, .85), bun(365, 271, .85), tart(520, 284, .85), tart(550, 284, .85), tart(535, 271, .85)]
b += [f'<g transform="rotate({a} {x} 280)"><rect x="{x-15}" y="{270}" width="30" height="13" fill="#fffdf4" stroke="{INK}"/></g>' for x, a in ((436, -5), (474, 6))]
b += [person(('edmund', dict(coat='#8a6a3f', hair='#5a4632')), 52, 392, 1.05, 1, 25), person(('nell', dict(coat='#8a3b52', hair='#3b2a26')), 162, 392, 1.02, 1, -20), person(('officer', dict(coat='#2f5a8c', hair='#8d8a86')), 268, 392, 1.05, 1, 35)]
b += [bubble(66, 142, 5, 5, 62), bubble(172, 40, 7, 3, 166, 196), bubble(270, 152, 6, 4, 276)]
b += [person('alice', 610, 392, 1.03, -1, 30), person('oliver', 664, 392, 1.05, -1, 10), person(('dealer', dict(coat='#6b7280', hair='#4b5563', h=146)), 722, 392, 1.02, -1, 40)]
save('1-stall.svg', 760, 400, b, 'A stall with buns, tarts, two receipts and an empty board above it. On the left three people each say two prices, five and five, seven and three, six and four; on the right stand Alice, Oliver and Percy')

# ---- 2: the line of answers and the line of changes that cost nought
ox, oy, k = 122, 306, 25
X, Y = (lambda x: ox+k*x), (lambda y: oy-k*y)
b = [line(X(i), Y(-4), X(i), Y(11), '#eee6d4', 1) for i in range(-4, 12)]+[line(X(-4), Y(i), X(11), Y(i), '#eee6d4', 1) for i in range(-4, 12)]
b += [arrow(X(-4), Y(0), X(11.6), Y(0), INK, 2), arrow(X(0), Y(-4), X(0), Y(11.6), INK, 2)]
b += [text(X(i), Y(0)+20, i, 14) for i in (4, 6, 8, 10)]+[text(X(0)-9, Y(i)+5, i, 14, INK, 'end') for i in (2, 4, 6, 8, 10)]
b += [line(X(-3.6), Y(3.6), X(3.6), Y(-3.6), GOLD, 4), line(X(-.8), Y(10.8), X(10.8), Y(-.8), BLUE, 4)]
b += [arrow(X(0), Y(0), X(6)-6, Y(4)+4, GREEN, 4, 13), arrow(X(0), Y(0), X(1), Y(-1), INK, 3.5, 11), arrow(X(6), Y(4), X(7), Y(3), INK, 3.5, 11)]
b += [f'<circle cx="{X(x)}" cy="{Y(y)}" r="7" fill="{GREEN if x == 6 else PAPER}" stroke="{INK}" stroke-width="2"/>' for x, y in ((5, 5), (6, 4), (7, 3))]+[f'<circle cx="{X(0)}" cy="{Y(0)}" r="5" fill="{INK}"/>']
b += [text(X(x)+12, Y(y)-8, s, 17, c, 'start') for x, y, s, c in ((5, 5, '5, 5', INK), (6, 4, '6, 4', GREEN), (7, 3, '7, 3', INK))]
b += [text(X(1.2), Y(9.6), 'x + y = 10', 17, BLUE, 'start'), text(X(-3.4), Y(-3)+4, 'x + y = 0', 17, '#8f6b12', 'start')]
save('2-line.svg', 440, 426, b, 'Two parallel lines on squared paper, x plus y equals nought through the origin and x plus y equals ten above it; a green arrow leads from the origin to six, four, and a small arrow one to the right and one down is drawn on both lines')

# ---- 3: the three fates
b = [f'<rect width="760" height="318" fill="{PAPER}"/>']
for f, (rows, sign, c) in enumerate((((('1', '0', '6'), ('0', '1', '4')), '1', GREEN), ((('1', '1', '0'), ('0', '0', '1')), '0', RED), ((('1', '1', '10'), ('0', '0', '0')), '∞', '#8f6b12'))):
    x0 = 20+f*250; X, Y = (lambda x, x0=x0: x0+16+14*x), (lambda y: 206-14*y)
    b += [f'<rect x="{x0}" y="14" width="220" height="292" rx="12" fill="#f6efdf"/>', f'<rect x="{x0+16}" y="38" width="188" height="168" fill="#fffdf4"/>', arrow(X(0), Y(0), X(13.4), Y(0), INK, 2), arrow(X(0), Y(0), X(0), Y(12.6), INK, 2)]
    if f == 2: b.append(line(X(0), Y(10), X(10), Y(0), GOLD, 11, 'opacity=".75"'))
    b.append(line(X(0), Y(10), X(10), Y(0), BLUE, 4))
    if f == 0: b += [line(X(2.5), Y(11), X(8), Y(0), RED, 4), f'<circle cx="{X(6)}" cy="{Y(4)}" r="8" fill="{GREEN}" stroke="{PAPER}" stroke-width="2"/>']
    if f == 1: b.append(line(X(0), Y(11.8), X(11.8), Y(0), RED, 4))
    if f == 2: b += [f'<circle cx="{X(i)}" cy="{Y(10-i)}" r="4.5" fill="{GREEN}"/>' for i in range(1, 10)]
    for i, r in enumerate(rows): b += [text(x0+36+j*32+(8 if j == 2 else 0), 246+i*32, v, 20) for j, v in enumerate(r)]
    b += [line(x0+88, 226, x0+88, 286, INK, 2), text(x0+172, 272, sign, 46, c)]
save('3-fates.svg', 760, 318, b, 'Three small charts with two lines each: the lines cross in one point, they are parallel, they lie on each other. Below each chart is the last table and the number of solutions: one, nought, infinitely many')

# ---- the play, standing still
b = [f'<rect width="420" height="300" fill="{PAPER}"/>']
X, Y = (lambda x: 34+15*x), (lambda y: 224-15*y)
b += [line(X(i), Y(0), X(i), Y(13), '#eee6d4', 1) for i in range(14)]+[line(X(0), Y(i), X(13), Y(i), '#eee6d4', 1) for i in range(14)]
b += [line(X(0), Y(0), X(13), Y(0), INK, 2), line(X(0), Y(0), X(0), Y(13), INK, 2), line(X(0), Y(10), X(10), Y(0), GOLD, 10, 'opacity=".6"'), line(X(0), Y(10), X(10), Y(0), BLUE, 3.5)]
b += [f'<circle cx="{X(i)}" cy="{Y(10-i)}" r="5" fill="{GREEN}"/>' for i in (2, 3, 4, 5, 6)]+[f'<circle cx="{X(7)}" cy="{Y(3)}" r="9" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<rect x="258" y="{y}" width="146" height="{h}" fill="#fffdf4" stroke="{c}" stroke-width="3"/>' for y, h, c in ((40, 56, BLUE), (120, 80, GOLD))]
b += [bun(284, 76), tart(330, 76), text(380, 77, 10, 22), bun(284, 156), tart(330, 156), bun(284, 186), tart(330, 186), text(380, 172, 20, 22)]
b += [line(50, 268, 370, 268, SOFT, 6), f'<circle cx="262" cy="268" r="11" fill="{BLUE}" stroke="{INK}"/>']
save('play-still.svg', 420, 300, b, 'On the left a line on squared paper with a row of green dots and one red point; on the right two receipts, one with a bun and a tart for ten coins and one with two of each for twenty; below is a slider')
