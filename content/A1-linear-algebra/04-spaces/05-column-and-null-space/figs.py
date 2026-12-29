"""The pictures of A1 4.5. The handles, the lights and the beads are those of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

BROWN, GREY = '#9a6b3f', '#6b655a'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" {extra}/>'


def minus(n): return str(n).replace('-', '−')
def tick(x, y): return f'<path d="M{x-14} {y} l9 11 l19 -24" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y, r=9, w=5): return line(x-r, y-r, x+r, y+r, RED, w)+line(x-r, y+r, x+r, y-r, RED, w)


def lamp(x, y, n, r=22):
    """A lamp with its number: the brighter, the larger the disc of light in it."""
    g = disc(x, y, r, '#222c42', f'stroke="{INK}" stroke-width="2"')
    if n: g += disc(x, y, r*(.45+.05*n), '#ffcf5a')
    return g+text(x, y+6, minus(n), 18, INK if n else PAPER)


def board(x, y, vals, w=210, h=70):
    g, s = rect(x, y, w, h, BROWN, f'rx="10" stroke="{INK}" stroke-width="2"'), w/len(vals)
    for i, v in enumerate(vals): g += disc(x+s*(i+.5), y+h/2, 23, PAPER, f'stroke="{INK}" stroke-width="2"')+text(x+s*(i+.5), y+h/2+8, minus(v), 22)
    return g


# ---- 1: the morning
b = [rect(0, 0, 720, 340, '#efe2c4'), rect(0, 268, 720, 72, '#c9a878')]
b += [rect(22, 40, 128, 228, '#7a4a2b', f'stroke="{INK}" stroke-width="2"'), disc(136, 160, 5, GOLD), text(62, 112, '3', 40, '#fff'), text(108, 112, '2', 40, '#fff'), line(42, 124, 128, 124, '#fff', 2)]
b += [rect(588, 40, 104, 96, '#bfe0ee', f'stroke="{WOOD}" stroke-width="7"'), line(640, 40, 640, 136, WOOD, 4), rect(576, 138, 128, 10, WOOD, f'stroke="{INK}"'), cat(640, 138, .85, '#3a3a40')]
for x, n in ((250, 3), (490, 2)):
    b += [line(x, 0, x, 150, INK, 2), *(disc(x, 34+36*i, 15, '#222c42', f'stroke="{INK}"')+disc(x, 34+36*i, 13*(.45+.05*n)+2, '#ffcf5a') for i in range(4)), text(x+(30 if x < 400 else -30), 100, n, 26)]
b += [rect(250, 226, 240, 14, WOOD, f'stroke="{INK}" stroke-width="2"'), line(264, 240, 264, 300, WOOD, 9), line(476, 240, 476, 300, WOOD, 9), board(262, 154, (1, 0, 2), 216, 70)]
b += [line(343, 214, 352, 206, '#3a3a40', 2), line(349, 218, 356, 208, '#3a3a40', 2)]
b += [person('clara', 190, 326, 1.15, 1, 20), person('oliver', 540, 326, 1.15, -1, 45), person('alice', 620, 328, 1.15, -1, -60)]
save('1-morning.svg', 720, 340, b, 'A workshop. On the door the chalk numbers 3 and 2, two chains of lamps with 3 and 2, and between them a board with the handles 1, 0, 2. A dark cat sits at the window with its back to everybody')

# ---- 2: morning less evening
b = []
for k, (v, p, q) in enumerate((((1, 0, 2), 3, 2), ((3, 2, 0), 3, 2), ((-2, -2, 2), 0, 0))):
    y = 18+100*k
    b += [text(30, y+44, ('', '−', '=')[k], 30), board(60, y, v), arrow(290, y+35, 346, y+35, INK, 3, 11), lamp(384, y+35, p, 26), lamp(450, y+35, q, 26)]
b.append(line(20, 208, 490, 208, GREY, 2))
save('2-difference.svg', 510, 308, b, 'Three boards one below the other: the handles 1, 0, 2 with the lamps 3 and 2; less the handles 3, 2, 0 with the lamps 3 and 2; is the handles −2, −2, 2 with two dark lamps')


# ---- 3: the lights of both boards
def plane(x, y, u=17, n=7):
    g = rect(x-u, y-n*u, (n+1)*u, (n+1)*u, '#fbf6e8', f'stroke="{SOFT}"')
    return g+line(x-u, y, x+n*u, y, INK, 2)+line(x, y-n*u, x, y+u, INK, 2)


u, b = 26, []
for k, (x, cols) in enumerate(((80, ((1, 0), (0, 1), (1, 1))), (400, ((1, 2), (2, 4))))):
    y = 220
    b.append(plane(x, y, u))
    if k == 0: b += [rect(x-u, y-7*u, 8*u, 8*u, GREEN, 'opacity=".28"'), disc(x+3*u, y-2*u, 8, GOLD, f'stroke="{INK}" stroke-width="2"')]
    else: b += [line(x-.5*u, y+u, x+3.5*u, y-7*u, GREEN, 9, 'opacity=".5"'), disc(x+3*u, y-3*u, 13, 'none', f'stroke="{RED}" stroke-width="3" stroke-dasharray="5 3"'), cross(x+3*u, y-3*u, 6, 4), disc(x+3*u, y-6*u, 8, GOLD, f'stroke="{INK}" stroke-width="2"')]
    b += [arrow(x, y, x+u*p, y-u*q, BLUE, 4, 12) for p, q in reversed(cols)]
    b += [text(x+u*i, y+17, i, 13, GREY) for i in (3, 6)]+[text(x-12, y-u*i+5, i, 13, GREY) for i in (3, 6)]
save('3-lights.svg', 620, 264, b, 'Two maps of lights. On the left three arrows and the whole map is coloured. On the right two arrows on one line, only this line is coloured, and the point three and three lies beside it with a cross')

# ---- 4: beads on a ray
S, UP = 44, 74


def at(a, c, h): return 130+S*a+20*c, 390-26*c-UP*h


g = [rect(0, 0, 620, 430, '#eef5f8'), poly([at(-1, -.6, 0), at(7.5, -.6, 0), at(7.5, 4.6, 0), at(-1, 4.6, 0)], '#fffdf2', f'stroke="{INK}" stroke-width="1.5"')]
g += [line(*at(i, -.6, 0), *at(i, 4.6, 0), '#c5d3dc', 1) for i in range(8)]+[line(*at(-1, i, 0), *at(7.5, i, 0), '#c5d3dc', 1) for i in range(5)]
beads = [(4-c, 3-c, c) for c in (1, 2, 3)]
sx, sy = at(4, 3, 0)
ex, ey = at(4-4.6, 3-4.6, 4.6)
g += [line(sx, sy, ex, ey, '#e0a92b', 4, 'stroke-dasharray="10 6"')]
g += [line(*at(a, c, 0), *at(a, c, h), GREY, 3)+disc(*at(a, c, 0), 3.5, GREY)+line(*at(a, c, 0), sx, sy, '#8a94a0', 2, 'stroke-dasharray="3 5"') for a, c, h in beads]
g += [disc(*at(a, c, h), 11, col, f'stroke="{INK}" stroke-width="2"') for (a, c, h), col in zip(beads, (RED, BLUE, GREEN), strict=True)]
g += [cross(sx, sy, 8, 5), disc(ex, ey, 26, '#ffcf5a', f'stroke="{GOLD}" stroke-width="3"')]
g += [text(at(a, c, h)[0]+22, at(a, c, h)[1]-8, h, 20) for a, c, h in beads]
save('4-shadow.svg', 620, 430, g, 'A sheet of squared paper, a sun and one ray. Three beads on sticks with the heights 1, 2 and 3 sit on the ray, and the shadows of all three fall on the same cross')

# ---- the play, standing still
b = [board(20, 30, (1, 0, 2), 260, 80), lamp(330, 70, 3, 28), lamp(394, 70, 2, 28), f'<path d="M236 24 q-8 -8 0 -16 M248 24 q-8 -8 0 -16" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>']
b += [text(63, 150, '?', 34, RED), text(150, 150, '?', 34, RED), arrow(237, 122, 237, 158, RED, 5, 14)]
save('play-still.svg', 440, 176, b, 'A board with the handles 1, 0 and a hot 2, two lamps with 3 and 2, a downward arrow under the hot handle and question marks under the other two')
