"""The pictures of A1 4.7. The states of the square, the list of presses and the coins are those of sums.py."""
from random import Random

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

GREY, NIGHT, LIGHT = '#6b655a', '#222c42', '#ffcf5a'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" {extra}/>'


def icon(k, x, y):
    """1 the gate, 2 the baker with a loaf, 3 the library with a book, 4 the town hall with a flag."""
    pen = f'stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"'
    if k == 1: return f'<path d="M{x-11} {y+11} v-11 a11 11 0 0 1 22 0 v11 h-6 v-10 a5 5 0 0 0 -10 0 v10 z" fill="#b9ad98" {pen}/>'
    if k == 2: return f'<path d="M{x-13} {y+8} v-6 a13 10 0 0 1 26 0 v6 z M{x-5} {y-5} l4 7 M{x+3} {y-6} l4 7" fill="#d79a4e" {pen}/>'
    if k == 3: return f'<path d="M{x} {y+9} l-13 -4 v-14 l13 4 l13 -4 v14 z M{x} {y+9} v-14" fill="{PAPER}" {pen}/>'
    return line(x-8, y+12, x-8, y-12, INK, 3)+f'<path d="M{x-8} {y-12} l20 6 l-20 7 z" fill="{RED}" {pen}/>'


def sq(x, y, on, press=0, s=70):
    """The square from above, with its four sides light or dark; a red ring marks the switch that was pressed."""
    t = s*.42
    parts = {1: [(-s, -s), (s, -s), (t, -t), (-t, -t)], 2: [(s, -s), (s, s), (t, t), (t, -t)], 3: [(s, s), (-s, s), (-t, t), (t, t)], 4: [(-s, s), (-s, -s), (-t, -t), (-t, t)]}
    g = rect(x-t, y-t, 2*t, 2*t, '#c9a878')
    for k, p in parts.items(): g += poly([(x+a, y+b) for a, b in p], LIGHT if k in on else NIGHT, f'stroke="{INK}" stroke-width="2"')
    for k, (a, b) in {1: (0, -1), 2: (1, 0), 3: (0, 1), 4: (-1, 0)}.items():
        cx, cy, d = x+a*(s+24), y+b*(s+24), s*.71
        g += icon(k, cx, cy)
        if k in on: g += ''.join(disc(x+a*d+b*q, y+b*d+a*q, 4.5, '#fff', f'stroke="{GOLD}" stroke-width="2"') for q in (-s*.45, 0, s*.45))
        if k == press: g += disc(cx, cy, 21, 'none', f'stroke="{RED}" stroke-width="4"')
    return g


# ---- 1: the first three presses
b = []
for i, (on, k) in enumerate((((1, 2, 3), 2), ((2, 4), 4), ((3,), 3))):
    b.append(sq(120+280*i, 124, on, k))
    if i: b.append(arrow(120+280*i-156, 124, 120+280*i-124, 124, INK, 4, 11))
save('1-three.svg', 800, 248, b, 'The square from above, three times. After the switch of the baker the gate, the baker and the library are light. After the switch of the town hall only the baker and the town hall are light. After the switch of the library only the library is light')

# ---- 2: the list, sorted
b = []
for k, n in enumerate((6, 8, 8, 7), 1):
    y = 40+58*(k-1)
    b.append(icon(k, 36, y))
    for i in range(n):
        x, left = 86+36*i+14*(i//2), i == n-1 and n % 2
        b.append(line(x, y-16, x, y+16, RED if left else GREY, 6 if left else 4))
        if i % 2: b.append(line(x-47, y+13, x+11, y-13, INK, 3))
        if left: b.append(disc(x, y, 25, 'none', f'stroke="{RED}" stroke-width="4"'))
    b.append(arrow(432, y, 464, y, GREY, 3, 10)+text(500, y+10, n % 2, 30, RED if n % 2 else GREY))
save('2-list.svg', 540, 254, b, 'Four rows of tally marks: six for the gate, eight for the baker, eight for the library and seven for the town hall. Each pair is crossed out. Only one mark of the town hall is left, with a ring around it')

# ---- 3: the last three presses
b = []
for i, (on, k) in enumerate((((1, 3, 4), 0), ((2, 3), 1), ((1,), 2), ((1, 2, 3, 4), 3))):
    b.append(sq(100+224*i, 106, on, k, 50))
    if i: b.append(arrow(100+224*i-126, 106, 100+224*i-100, 106, INK, 4, 10))
save('3-last.svg', 872, 212, b, 'The square four times. Three sides are light. After the switch of the gate two are light, after the switch of the baker only the gate is light, and after the switch of the library all four are light')

# ---- 4: the feast, from the landing
rng, R, C = Random(4), (3, 0, 5, 1), (4, 1, 4, 1, 4, 1, 4, 1, 4, 1)
b = [rect(0, 0, 720, 400, '#1c2540')]
b += [disc(rng.uniform(5, 715), rng.uniform(5, 120), rng.uniform(.8, 1.8), '#f4efe0') for _ in range(60)]
b += [poly([(500, 262), (560, 226), (640, 214), (720, 222), (720, 262)], '#141b2f'), poly([(0, 262), (0, 214), (70, 200), (440, 200), (490, 262)], '#2b2a35')]
for x, w, h, c in ((14, 62, 74, '#8a4a3a'), (84, 70, 96, '#7a5a48'), (362, 62, 84, '#6e5a6a'), (428, 42, 58, '#8a4a3a')):
    b += [rect(x, 204-h, w, h, c), poly([(x-6, 204-h), (x+w/2, 204-h-28), (x+w+6, 204-h)], '#b2432f'), rect(x+w*.25, 204-h*.6, 12, 15, LIGHT), rect(x+w*.6, 204-h*.6, 12, 15, LIGHT)]
b.append(poly([(160, 204), (356, 204), (372, 236), (144, 236)], '#c9a86a', 'opacity=".75"'))
for i, p in enumerate(R):
    y, e = 92+18*i, 6*i
    b.append(line(164-e, y, 352+e, y, '#59627c', 1.5))
    b += [disc(164-e+(188+2*e)*j/9, y, 2.6+.62*(p+q), LIGHT) for j, q in enumerate(C)]
b.append(rect(0, 262, 720, 138, '#26375c'))
b += [line(170+rng.uniform(0, 180), y, 176+rng.uniform(20, 200), y, LIGHT, 2, 'opacity=".45"') for y in range(272, 344, 9)]
b += [disc(612, 238, 5.5, LIGHT, f'stroke="{PAPER}" stroke-width="1.5"'), disc(612, 238, 12, 'none', f'stroke="{LIGHT}" stroke-width="1.5" opacity=".6"')]
b += [line(604+rng.uniform(-3, 3), y, 620+rng.uniform(-3, 3), y, LIGHT, 2, 'opacity=".5"') for y in (270, 279, 288, 297)]
b += [poly([(330, 372), (720, 372), (720, 400), (310, 400)], WOOD, f'stroke="{INK}" stroke-width="2"'), line(400, 372, 392, 400, INK, 1.5), line(500, 372, 496, 400, INK, 1.5), line(600, 372, 600, 400, INK, 1.5)]
b += [person('alice', 520, 386, .92, 1, 60), person('oliver', 450, 386, .92, 1, -20), person('abel', 670, 388, .92, -1, -20), cat(590, 380, .7, '#4a4a52')]
save('4-feast.svg', 720, 400, b, 'Night at the river. On the near bank stand houses, and over the square between them hang rows of bright lamps. On the far bank, low above the water, burns one single small lamp. Alice points at it, and Oliver, the professor and the cat stand on the landing')

# ---- 5: sixteen coins, one of them turned
G = [[1, 0, 1, 0], [0, 1, 1, 0], [1, 1, 0, 0], [0, 0, 0, 0]]
G[1][2] ^= 1
S, X, Y, b = 60, 70, 44, []
b.append(rect(X-32, Y-32, 3*S+4, 3*S+4, '#efe2c4', f'rx="8" stroke="{SOFT}" stroke-width="2"'))
for i, r in enumerate(G):
    for j, v in enumerate(r):
        x, y = X+S*j, Y+S*i
        b.append(disc(x, y, 23, GOLD if v else PAPER, f'stroke="{INK}" stroke-width="2.5"')+disc(x, y, 17, 'none', f'stroke="{INK}" stroke-width="1" opacity=".5"'))
        if v: b.append(disc(x, y-4, 5, INK)+f'<path d="M{x-8} {y+11} a8 8 0 0 1 16 0 z" fill="{INK}"/>')
    n = sum(r)
    b.append(text(X+4*S-8, Y+S*i+8, n, 24, RED if n % 2 else GREEN))
for j in range(4):
    n = sum(r[j] for r in G)
    b.append(text(X+S*j, Y+4*S-2, n, 24, RED if n % 2 else GREEN))
b += [disc(X+2*S, Y+S, 28, 'none', f'stroke="{RED}" stroke-width="4" stroke-dasharray="7 4"'), arrow(X+4*S+38, Y+S, X+4*S+10, Y+S, RED, 4, 11), arrow(X+2*S, Y+4*S+36, X+2*S, Y+4*S+8, RED, 4, 11)]
save('5-coins.svg', 370, 330, b, 'Four rows of four coins, heads or tails. Beside each row and under each column stands the number of heads. Only the second row and the third column have an odd number, and where they cross one coin has a broken ring')

# ---- the play, standing still
b = [sq(130, 128, (1, 3, 4)), text(290, 150, '?', 70, RED), arrow(326, 126, 372, 126, BLUE, 4, 12), text(420, 150, '4', 60, INK)]
save('play-still.svg', 480, 256, b, 'The square from above. The gate, the library and the town hall are light, the baker is dark. Beside it stand a question mark and the number 4')
