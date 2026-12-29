"""The pictures of A1 12.3: the numbers on the floor, the small dish, the steep way and the gentle way, the lath with two pegs, the cat."""
from kit import *

UMBER = ('clara', dict(coat='#a8492e', hair='#2f2320'))
FRED = ('bernard', dict(coat='#5f7480', hair='#8d8a86'))
CLAY, CLAY2, SOUP = '#d2a57c', '#b98a5e', '#5f9ea0'
W2 = 2 ** .5


def curve(pts, c=INK, w=2.0, extra='fill="none"'):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def rim(ox, oy, U, f=0.0, t=1.0, k=1.0):
    """The points of the egg from the part f to the part t of the way round, for y to the top."""
    out = []
    for i in range(round(160 * f), round(160 * t) + 1):
        a = i * 6.283185307 / 160
        u, v = round(sin(a), 9) * k, round(2 * cos(a), 9) * k
        out.append((ox + U * (u + v) / W2, oy - U * (u - v) / W2))
    return out


def handle(x, y, a, s=1.0):
    """A handle whose feet stand at (x, y) and which points away in the direction a, in degrees."""
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a}) scale({s})"><path d="M0 -17 C30 -20 30 20 0 17" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M0 -17 C30 -20 30 20 0 17" fill="none" stroke="{CLAY2}" stroke-width="9" stroke-linecap="round"/></g>'


def place(x, y, n, c, r=17):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="3"/>' + text(x, y + 6.5, n, 19, c)


# ---- 1. the floor with the cross
b = ['<rect width="760" height="450" fill="#e3cfa9"/>'] + [line(0, y, 760, y, '#d3bb8e', 1.5) for y in range(40, 450, 58)]
b += [f'<rect x="250" y="0" width="160" height="16" fill="#cfe3ea" stroke="{INK}" stroke-width="2"/>', line(330, 0, 330, 16, INK, 2)]
b += [f'<rect x="690" y="140" width="70" height="180" fill="#b5674a" stroke="{INK}" stroke-width="2.5"/><rect x="684" y="190" width="14" height="80" fill="#4a4a50" stroke="{INK}" stroke-width="1.6"/>']
ox, oy, U = 330, 236, 82
b += [arrow(ox - 236, oy, ox + 292, oy, '#fff', 5, 15), arrow(ox, oy + 142, ox, 26, '#fff', 5, 15), text(ox + 306, oy + 8, 'x', 28, INK, 'middle', 'font-style="italic"'), text(ox + 24, 44, 'y', 28, INK, 'middle', 'font-style="italic"')]
for x, y, n in ((0, 0, 0), (1, 0, 5), (-1, 0, 5), (0, 1, 5), (0, -1, 5), (2, 0, 20), (-2, 0, 20), (0, 2, 20)): b += [place(ox + U * x, oy - U * y, n, SOUP if n < 8 else RED)]
b += [person(UMBER, 610, 432, 1.05, -1, -10), line(584, 330, 552, 424, '#8d6b43', 5), '<path d="M560 408 L540 434 L570 434 Z" fill="#c79a2b"/>', person('oliver', 196, 432, 1.0, 1, 12), person('alice', 120, 436, 1.0, 1, -30), '<rect x="146" y="372" width="34" height="22" rx="2" fill="#fff" stroke="#8d8a86" transform="rotate(-8 163 383)"/>', cat(474, 420, .8, INK, -1)]
save('1-floor.svg', 760, 450, b, 'The floor of the workshop from above with a chalk cross. In the middle stands 0, one foot away in four directions stands 5, and two feet away stands 20. The line x goes to the kiln, the line y goes to the window. Oliver, Alice, a cat and Umber with her broom stand at the edge')

# ---- 2. the small dish
b = ['<rect width="620" height="420" fill="#c9a877"/>'] + [line(0, y, 620, y, '#b99663', 1.6) for y in (84, 170, 254, 338)]
ox, oy, U = 310, 210, 104
r = U / W2
b += [handle(ox + r * .97, oy - r * .97, -45), handle(ox - r * .97, oy + r * .97, 135), curve(rim(ox, oy, U), INK, 2.5, f'fill="{CLAY}"'), curve(rim(ox, oy, U * .87), CLAY2, 2)]
b += [line(ox - 178, oy + 178, ox + 178, oy - 178, RED, 2.6, 'stroke-dasharray="8 7"'), line(ox - 190, oy - 190, ox + 190, oy + 190, BLUE, 2.6, 'stroke-dasharray="8 7"')]
b += [f'<circle cx="{ox}" cy="{oy}" r="5" fill="{INK}"/>', place(ox + U, oy - U, 16, RED, 19), place(ox + U, oy + U, 4, BLUE, 19)]
b += [person('oliver', 520, 402, 1.0, -1, 20), person(UMBER, 86, 402, 1.0, 1, -10)]
save('2-handles.svg', 620, 420, b, 'A small dish like an egg lies on a table, on the slant. Its two handles are in the middle of the long sides. One place on the red line with the handles has the number 16. One place on the blue long line has the number 4')

# ---- 3. the steep way and the gentle way
b = []
H, S, base = 22, 88, 252
for x0, n, c, half, who in ((150, 8, RED, 1, 'oliver'), (478, 2, BLUE, 2, 'alice')):
    top = base - 8 * H
    pts = [(x0 + S * half * i / 40, base - H * n * (half * i / 40) ** 2) for i in range(-40, 41)]
    b += [curve(pts, 'none', 0, 'fill="#cfe3e3"'), ]
    b += [line(x0, base, x0, top, SOFT, 1.6), curve(pts, c, 5), arrow(x0 + 2, base + 26, x0 + S * half, base + 26, c, 3, 11), line(x0 + S * half, top, x0 + S * half, base + 36, SOFT, 1.4), line(x0, base, x0, base + 36, SOFT, 1.4), text(x0 + S * half / 2, base + 54, str(half), 25, c), text(x0 - 26 if n == 8 else x0 - 30, base + 34, f'{n}', 25, c)]
    b += [person(who, x0 + S * half + 15, top + 1, .52, -1)]
b += [line(36, base - 8 * H, 706, base - 8 * H, INK, 1.6, 'stroke-dasharray="6 6"'), text(20, base - 8 * H + 7, '8', 24)]
save('3-steep.svg', 720, 322, b, 'Two valleys that are cut at the same height, eight. The red one has the number 8 and is steep. Oliver stands on its rim, one foot from the middle. The blue one has the number 2 and is gentle. Alice stands on its rim, two feet from the middle')

# ---- 4. the lath with the two pegs
b = ['<rect width="760" height="470" fill="#e3cfa9"/>'] + [line(0, y, 760, y, '#d3bb8e', 1.5) for y in range(40, 470, 58)]
ox, oy, U = 350, 226, 110
b += [line(ox - 280, oy, ox + 280, oy, '#eee2c6', 6, 'opacity="0.7"'), line(ox, oy - 200, ox, oy + 200, '#eee2c6', 6, 'opacity="0.7"')]
b += [curve(rim(ox, oy, U), 'none', 0, f'fill="{CLAY}"'), curve(rim(ox, oy, U), '#a98563', 2, 'fill="none" stroke-dasharray="3 7"'), curve(rim(ox, oy, U, 0, .84), INK, 4.5)]
e = 2 * U / W2
b += [handle(ox + e, oy + e, 45, 1.15), handle(ox - e, oy - e, 225, 1.15)]
for a, m in ((45, 128), (-45, 128)):
    b += [f'<g transform="translate({ox} {oy}) rotate({a})"><rect x="{-m}" y="-13" width="{2*m}" height="26" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="2"/></g>']
for a, m in ((45, 120), (-45, 120)): b += [f'<g transform="translate({ox} {oy}) rotate({a})"><rect x="{-m}" y="-5" width="{2*m}" height="10" fill="#6f5434"/></g>']
t = .84 * 6.283185307
u, v = round(sin(t), 9), round(2 * cos(t), 9)
P = lambda u, v: (ox + U * (u + v) / W2, oy - U * (u - v) / W2)
N, A, B = P(u, v), P(0, v / 2), P(-u, 0)
b += [line(*B, *N, INK, 17), line(*B, *N, '#e8cf9a', 13), f'<circle cx="{A[0]:.1f}" cy="{A[1]:.1f}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="{B[0]:.1f}" cy="{B[1]:.1f}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="{N[0]:.1f}" cy="{N[1]:.1f}" r="5" fill="{INK}"/>']
b += [line(ox + 96, oy - 96, ox + 182, oy - 182, RED, 3), text(ox + 200, oy - 178, 'u', 28, RED, 'middle', 'font-style="italic"'), line(ox + e + 34, oy + e + 34, ox + e + 62, oy + e + 62, BLUE, 3), text(ox + e + 80, oy + e + 66, 'v', 28, BLUE, 'middle', 'font-style="italic"')]
b += [person(FRED, 716, 452, 1.1, -1), person(UMBER, 646, 456, 1.0, -1, 20), person('oliver', 200, 452, 1.0, 1, 30), person('alice', 120, 456, 1.0, 1, -40)]
save('4-lath.svg', 760, 470, b, 'The big dish from above, on the slant. A wooden cross lies on it, with one arm along the short way, u, and one arm along the long way, v. A lath with two pegs in the grooves of the cross draws the rim. The handles are at the long ends. Frederick, Umber, Oliver and Alice stand round it')

# ---- 5. the cat gets a bed
b = ['<rect width="640" height="300" fill="#dcebf0"/>', '<rect y="236" width="640" height="64" fill="#b9c79a"/>', '<circle cx="566" cy="52" r="26" fill="#f2cf63"/>']
b += [person('oliver', 214, 272, 1.15, 1, -6), person(UMBER, 430, 276, 1.15, -1, -4)]
b += [f'<g transform="translate(322 208)"><path d="M-84 -8 q-26 -12 -24 6 q4 12 32 10" fill="none" stroke="{CLAY2}" stroke-width="9"/><path d="M84 -8 q26 -12 24 6 q-4 12 -32 10" fill="none" stroke="{CLAY2}" stroke-width="9"/>',
      f'<path d="M-62 -10 C-58 -52 -8 -56 22 -44 C46 -40 56 -22 58 -8 Z" fill="{INK}"/><circle cx="48" cy="-34" r="16" fill="{INK}"/><path d="M36 -42 L36 -60 L46 -50 Z M51 -50 L61 -60 L61 -42 Z" fill="{INK}"/><path d="M50 -33 q4 4 8 0" fill="none" stroke="{PAPER}" stroke-width="1.8" stroke-linecap="round"/>',
      f'<path d="M-60 -14 C-78 -26 -70 -46 -52 -42" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>',
      f'<path d="M-88 -14 L88 -14 C84 14 56 24 0 24 C-56 24 -84 14 -88 -14 Z" fill="{CLAY}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/></g>']
save('5-bed.svg', 640, 300, b, 'Oliver and Umber carry the small dish between them into the sun, each by one handle. A black cat lies asleep in it')

# ---- the still picture of the play
b = []
ox, oy, U = 170, 170, 46
b += [f'<rect x="14" y="14" width="312" height="312" rx="6" fill="#efe7d6" stroke="{SOFT}" stroke-width="3"/>'] + [line(20, y, 320, y, '#e3d9c3', 5) for y in range(34, 320, 22)]
b += [f'<circle cx="{ox+U*x}" cy="{oy-U*y}" r="3.5" fill="#a59c88"/>' for x in range(-3, 4) for y in range(-3, 4)]
b += [line(ox - 142, oy - 142, ox + 142, oy + 142, GOLD, 3, 'stroke-dasharray="8 7"')]
b += [place(ox + U, oy, 5, SOUP, 15), place(ox + U, oy - U, 16, RED, 15), place(ox, oy - 2 * U, 20, RED, 15), place(ox, oy, 0, SOUP, 15), text(ox + U + 22, oy + U - 2, '?', 28, INK)]
b += [text(464, 96, '&lt; 8', 26, SOUP), text(464, 176, '= 8', 26, INK), text(464, 256, '&gt; 8', 26, RED), f'<path d="M374 86 a22 14 0 0 0 44 0 Z" fill="{CLAY}" stroke="{INK}" stroke-width="2"/><path d="M374 86 h44" stroke="{SOUP}" stroke-width="5"/>', handle(396, 170, 0, .8), line(376, 248, 416, 248, '#b99663', 6)]
save('play-still.svg', 540, 340, b, 'A cloth with a grid of places. The middle has the number 0, one step to the right has 5, one step up and to the right has 16, two steps up has 20. Less than eight is inside the dish, eight is the rim, more than eight is outside')
