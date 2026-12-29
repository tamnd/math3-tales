"""The pictures of A1 4.3. The boards show the sums of sums.py, and the maps are the clubs in a town with two lamps."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

A, B = (6, 0, 6, 6, 0, 6, 0, 6, 0), (0, 3, 0, 0, 9, 0, 0, 3, 0)
R, C = (5, 5, 5, 0, 0, 0, 5, 5, 5), (5, 0, 5, 5, 0, 5, 5, 0, 5)
G = (0, 6, 0, 6, 6, 6, 0, 6, 0)
MAYOR = ('dealer', dict(coat='#2b2b33', hair='#26211f'))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def board(x, y, levels, step=44):
    """Nine lamps in three rows; (x, y) is the top left corner. A number below nought is a ring with dashes."""
    w = 3*step+10
    g = rect(x, y, w, w, '#33405c', f'rx="9" stroke="{INK}" stroke-width="2"')
    for i, n in enumerate(levels):
        cx, cy, r = x+5+step*(i % 3+.5), y+5+step*(i//3+.5), step*.42
        g += disc(cx, cy, r, '#222c42', f'stroke="{PAPER}" stroke-width="1"' if n >= 0 else 'stroke="#ff9d7a" stroke-width="2" stroke-dasharray="4 3"')
        if n > 0: g += disc(cx, cy, r*(.4+.06*n), '#ffcf5a')
        if n: g += text(cx, cy+5, n if n > 0 else f'−{-n}', 14, INK if n > 0 else '#ffb9a0')
    return g


def tick(x, y): return f'<path d="M{x-14} {y} l9 11 l19 -24" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, r=11, w=6): return line(x-r, y-r, x+r, y+r, RED, w)+line(x-r, y+r, x+r, y-r, RED, w)


# ---- 1: the queue
b = [rect(0, 0, 760, 340, '#e6f1f5'), rect(0, 262, 760, 78, '#d9cba8')]
b += [rect(20, 70, 250, 192, '#efe0c0', f'stroke="{INK}"'), f'<path d="M6 70 L145 6 L284 70 Z" fill="#b8452e" stroke="{INK}"/>']
b += [rect(46, 110, 120, 112, '#26304a', f'stroke="{WOOD}" stroke-width="7"'), rect(50, 114, 112, 78, '#8a9a7a'), *(line(50, 126+13*i, 162, 126+13*i, '#6f7f60', 1) for i in range(5)), rect(50, 194, 112, 25, '#ffe9a8')]
b += [disc(88, 212, 9, '#26211f'), disc(116, 212, 9, '#8a5a2b'), rect(50, 217, 112, 3, WOOD)]
b += [rect(196, 142, 50, 120, '#7a4a2b', f'stroke="{INK}"'), disc(238, 204, 4, GOLD)]
b += [rect(668, 176, 26, 92, '#7d8a92', f'stroke="{INK}"'), f'<path d="M681 176 q0 -22 26 -14 l14 24" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>', line(668, 200, 648, 212, INK, 7), rect(622, 262, 60, 24, '#9fb4bd', f'stroke="{INK}"')]
folk = [(('oliver', dict(coat='#4d7c5a', hair='#26211f')), 300, 1), (('oliver', dict(coat='#4d7c5a', hair='#26211f')), 360, -1), (('nell', dict(coat='#c79a2b', hair='#8d8a86')), 420, -1),
        (('edmund', dict(coat='#8a3b5a', hair='#5a4632')), 482, -1), (('officer', dict(coat='#3f5f8a')), 540, -1), (('sorrel', dict(coat='#7a5a8a')), 596, -1)]
b += [person(w, x, 318, 1.0, d, (-60, 30, 48, -60, 20, -60)[i]) for i, (w, x, d) in enumerate(folk)]
b += [rect(x, y, 26, 18, '#fff', f'stroke="{INK}"') for x, y in ((388, 214), (374, 186), (490, 232))]
b += [person(MAYOR, 724, 322, 1.0, -1, 40), rect(676, 200, 22, 30, '#fff', f'stroke="{INK}"')]
save('1-queue.svg', 760, 340, b, 'A workshop with its blind nearly down and light under it, two heads at the window; in front of the door a queue with letters goes to a pump, and a man in a hat comes from the side with a paper')

# ---- 2: three clubs, three sums
b = []
rowset = ((A, B, '+', True), (G, tuple(-n for n in G), '−1 ×', False), (R, C, '+', False))
for k, (u, v, s, good) in enumerate(rowset):
    y = 14+158*k
    if k == 1: b += [text(120, y+82, s, 26), board(190, y, u), text(362, y+80, '=', 28), board(400, y, v)]
    else: b += [board(20, y, u), text(184, y+80, s, 28), board(210, y, v), text(374, y+80, '=', 28), board(400, y, tuple(p+q for p, q in zip(u, v, strict=True)))]
    b.append(tick(590, y+74) if good else cross(592, y+72))
save('2-clubs.svg', 640, 482, b, 'Three rows of boards with nine lamps: two mirror pictures and their mirror sum with a tick; a plus sign of sixes and its opposite with −6, crossed; stripes across and stripes down with their sum, a tablecloth, crossed')


# ---- 3: the maps for two lamps
def plane(x, y, u=17):
    """A map from −4 to 4 with its middle at (x, y)."""
    g = rect(x-4.5*u, y-4.5*u, 9*u, 9*u, '#fbf6e8', f'stroke="{SOFT}"')
    return g+line(x-4.5*u, y, x+4.5*u, y, '#b8ad94', 1.5)+line(x, y-4.5*u, x, y+4.5*u, '#b8ad94', 1.5)


b, u, y = [], 17, 88
for k in range(5):
    x = 84+166*k
    b.append(plane(x, y))
    def p(a, c, x=x): return x+u*a, y-u*c
    if k == 0: b += [line(*p(-4.4, -4.4), *p(4.4, 4.4), GREEN, 5), tick(x, 192)]
    if k == 1: b += [line(*p(2, -4.4), *p(2, 4.4), GREEN, 5), arrow(*p(0, 0), *p(2, 1), BLUE, 3, 9), arrow(*p(0, 0), *p(2, 2), BLUE, 3, 9), cross(*p(4, 3), 6, 4)]
    if k == 2: b += [rect(*p(0, 4.4), 4.4*u, 4.4*u, GREEN, 'opacity=".45"'), arrow(*p(0, 0), *p(3, 2), BLUE, 3, 9), arrow(*p(0, 0), *p(-2.7, -1.8), RED, 2.5, 8), cross(*p(-3, -2), 6, 4)]
    if k == 3: b += [line(*p(-4.4, 0), *p(4.4, 0), GREEN, 5), line(*p(0, -4.4), *p(0, 4.4), GREEN, 5), arrow(*p(0, 0), *p(3, 0), BLUE, 3, 9), arrow(*p(0, 0), *p(0, 2), BLUE, 3, 9), cross(*p(3, 2), 6, 4)]
    if k == 4: b += [line(*p(-4.4, -2.2), *p(4.4, 2.2), GREEN, 5), tick(x, 192)]
    if k in (1, 2, 3): b.append(cross(x, 190))
    b.append(disc(x, y, 5, INK if k != 1 else PAPER, f'stroke="{INK}" stroke-width="2"'))
save('3-map.svg', 832, 212, b, 'Five maps: a line through the middle with a tick; an upright line beside the middle, a quarter of the map and a cross of two lines, each with a sum or a multiple outside; a flatter line through the middle with a tick')


# ---- 4: the folds
def sheet(x, y, c, holes, dx=0, op=1):
    g = f'<g transform="translate({x+dx} {y})" opacity="{op}">'+rect(-70, -90, 140, 180, c, f'stroke="{INK}" stroke-width="1.5"')+line(0, -90, 0, 90, INK, 1.2, 'stroke-dasharray="5 5"')
    return g+''.join(f'<path d="{h}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>' for h in holes)+'</g>'


HEART = 'M0 50 C-60 0 -52 -48 -26 -48 C-10 -48 0 -36 0 -24 C0 -36 10 -48 26 -48 C52 -48 60 0 0 50 Z'
TREE = 'M0 -70 L30 -20 L16 -20 L44 30 L10 30 L10 62 L-10 62 L-10 30 L-44 30 L-16 -20 L-30 -20 Z'


def through(x, y, dx, i):
    """Only where both sheets have a hole does light come through."""
    return (f'<clipPath id="t{i}"><path d="{TREE}" transform="translate({dx} 0)"/></clipPath><g transform="translate({x} {y})">'+rect(-70, -90, 140, 180, '#8b8fa8', f'stroke="{INK}" stroke-width="1.5"')
            + (rect(-70+dx, -90, 140, 180, '#8b8fa8', f'stroke="{INK}" stroke-width="1.5" opacity=".6"') if dx else '')
            + f'<path d="{HEART}" fill="#6f7492"/><path d="{TREE}" transform="translate({dx} 0)" fill="#6f7492"/><path d="{HEART}" fill="#ffe08a" clip-path="url(#t{i})"/>'
            + line(0, -90, 0, 90, INK, 1.2, 'stroke-dasharray="5 5"')+(line(dx, -90, dx, 90, INK, 1.2, 'stroke-dasharray="5 5"') if dx else '')+'</g>')


b = [sheet(90, 110, '#b9cbe8', [HEART]), text(182, 118, '+', 28), sheet(274, 110, '#e8c0b0', [TREE]), text(366, 118, '=', 28), through(458, 110, 0, 1), tick(458, 226), through(640, 110, 26, 2), cross(652, 224)]
save('4-folds.svg', 756, 248, b, 'A folded sheet with a heart, a folded sheet with a tree, and both together in front of a window: fold on fold the light is the same on both sides, and with one sheet pushed aside it is not')

# ---- the play, standing still
b, X, Y, U = [rect(0, 0, 420, 250, '#fffdf7')], 210, 125, 26
b += [line(X-120, Y, X+120, Y, '#b8ad94', 2), line(X, 10, X, 240, '#b8ad94', 2), *(disc(X+U*i, Y-U*j, 3, SOFT) for i in range(-4, 5) for j in range(-4, 5))]
b += [*(disc(X+U*2, Y-U*j, 7, GREEN) for j in range(-4, 5)), arrow(X, Y, X+2*U, Y-U, BLUE, 4, 13), arrow(X, Y, X+2*U, Y-3*U, BLUE, 4, 13), text(X+4*U+16, Y-4*U+16, '?', 34, RED)]
save('play-still.svg', 420, 250, b, 'A map with green points on an upright line, two arrows to two of them, and a question mark')
