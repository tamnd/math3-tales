"""The pictures of P1 2.4: the house with the green door, the stairs with and without a bend, the evening of Corlod, and the play."""
from kit import GOLD, GREEN, INK, RED, WOOD, cat, line, person, save, text

GREY, LAMP, YELLOW, FELT, VIOLET = '#8b8f98', '#f5cf5b', '#f2c230', '#4d7c5a', '#7c3aed'


def corlod(x, y, s=1.0, look=1, arm=None):
    return person(('sorrel', dict(coat='#b3563c', hair='#6a4a2c')), x, y, s, look, arm) + f'<path d="M-14 -88 Q0 -78 13 -88 L14 -78 Q0 -70 -4 -72 L-8 -40 H-18 L-14 -76 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="1.4" transform="translate({x} {y}) scale({s*look} {s})"/>'


def pile(x, y, n, dy=5):
    return ''.join(f'<ellipse cx="{x}" cy="{y-dy*i}" rx="12" ry="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.3"/>' for i in range(n))


def coin(x, y, heads, r=17):
    """A coin: a crown for heads, a wave for tails."""
    m = f'<path d="M-8 5 L-9 -6 L-4 -1 L0 -8 L4 -1 L9 -6 L8 5 Z" fill="{INK}"/>' if heads else f'<path d="M-10 -2 q5 -6 10 0 t10 0 M-10 5 q5 -6 10 0 t10 0" fill="none" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y})"><circle r="{r}" fill="{GOLD if heads else "#c9ccd2"}" stroke="{INK}" stroke-width="2"/>{m}</g>'


def lantern(x, y, s=1.0):
    """The lamp that has to be paid."""
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="24" fill="{LAMP}" opacity=".35"/><circle r="13" fill="{LAMP}" stroke="{INK}" stroke-width="2"/><path d="M-8 -13 H8 L4 -20 H-4 Z M-7 13 H7 V18 H-7 Z" fill="{INK}"/></g>'


def biscuit(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="14" fill="#e2b877" stroke="{INK}" stroke-width="1.8"/>' + ''.join(f'<circle cx="{u}" cy="{v}" r="1.7" fill="#fff"/>' for u, v in ((-6, -5), (3, -8), (7, 0), (-2, 1), (-8, 4), (2, 8))) + '</g>'


# ---- 1: in the house with the green door
b = ['<rect width="720" height="390" fill="#f1e2c6"/>', '<rect y="330" width="720" height="60" fill="#c9a77a"/>', line(0, 330, 720, 330, INK, 1.8)]
b += [f'<rect x="16" y="150" width="78" height="180" fill="{GREEN}" stroke="{INK}" stroke-width="2.4"/><rect x="28" y="164" width="54" height="66" fill="none" stroke="{INK}" stroke-width="1.6"/><circle cx="82" cy="250" r="4" fill="{GOLD}"/>']
b += [f'<rect x="132" y="82" width="96" height="84" fill="#d3d6dc" stroke="{WOOD}" stroke-width="6"/>', line(180, 82, 180, 166, WOOD, 4), line(132, 124, 228, 124, WOOD, 4)]
for i in range(10): b += [f'<rect x="{356+31*i}" y="{330-22*(i+1)}" width="{720-356-31*i}" height="22" fill="{WOOD if i % 2 else "#bd9a6c"}" stroke="{INK}" stroke-width="1.6"/>']
b += [line(635, 30, 720, 30, INK, 4), *[line(x, 30, x, 110, INK, 2) for x in (637, 660, 683, 706)], text(652, 132, '1', 20, '#fff'), text(362, 352, '0', 20, '#fff')]
b += [cat(468, 242, .6), person('alice', 383, 308, .86, 1), person('oliver', 322, 366, 1.02, 1, 30)]
b += [person(('nell', dict(coat='#4b5a78', hair='#b9b4a8')), 128, 352, 1.05, 1, 12), corlod(262, 356, 1.06, -1, 6)]
b += [f'<path d="M190 300 V366 M170 372 H210" stroke="{INK}" stroke-width="7"/><ellipse cx="190" cy="298" rx="58" ry="15" fill="{FELT}" stroke="{INK}" stroke-width="2.4"/>', pile(214, 296, 4), pile(156, 298, 9), pile(178, 301, 7), f'<circle cx="196" cy="232" r="9" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M182 246 q6 -4 8 -10 M208 246 q-6 -4 -6 -8" stroke="{INK}" stroke-width="1.3" fill="none"/>']
save('4-stairs.svg', 720, 390, b, 'A room with a green door, a round table with coins, and a staircase of ten steps; a black cat sits on the fourth step')

# ---- 2: stairs with a bend and stairs without one
b = ['<rect width="720" height="330" fill="#faf8f3"/>']
U, H, B = 28, 230, 280
bent = [0, .03, .06, .09, .12, .15, .18, .35, .55, .78, 1]
for X, h in ((44, bent), (382, [k / 10 for k in range(11)])):
    for k in range(11):
        c = '#e6d6b8' if k != 4 or X < 100 else GOLD
        y = B - H * h[k]
        b += [f'<rect x="{X+U*k-U/2+4:.1f}" y="{y:.1f}" width="{U-2}" height="{max(B-y,1.5):.1f}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>']
    b += [line(X - 16, B, X + U * 10 + 20, B, INK, 2), text(X + 3, B + 24, '0', 17), text(X + U * 10 + 3, B - H - 12, '1', 17)]
x, y1, y2, m = 44 + U * 6 + 3, B - H * .15, B - H * .35, B - H * .25
b += [line(x - U, y1, x + U, y2, RED, 2.6), f'<circle cx="{x-U}" cy="{y1:.1f}" r="4.5" fill="{RED}"/><circle cx="{x+U}" cy="{y2:.1f}" r="4.5" fill="{RED}"/><circle cx="{x}" cy="{m:.1f}" r="5" fill="#fff" stroke="{RED}" stroke-width="2.4"/>']
x = 382 + 3
b += [line(x, B, x + U * 10, B - H, RED, 2.6), cat(x + U * 4, B - H * .4 - 1, .42), text(x + U * 4, B + 24, '4', 18), text(x + U * 4 - 40, B - H * .4 - 28, '4/10', 18, RED)]
save('4-mean.svg', 720, 330, b, 'Two rows of ten columns; in the left one a step lies below the middle of its neighbours, in the right one all steps are equal and the cat is on the fourth')

# ---- 3: the evening of Corlod
b, X, D, B, V = ['<rect width="720" height="360" fill="#faf8f3"/>'], 74, 37, 300, 26
for k in range(11): b += [line(X, B - V * k, X + D * 16 + 8, B - V * k, INK if k in (0, 10) else '#dcd7cb', 2 if k in (0, 10) else 1)] + ([text(X - 14, B - V * k + 6, str(k), 16, INK, 'end')] if k in (0, 4, 8, 10) else [])
k, pts, marks = 4, [(X, B - V * 4)], []
for i, c in enumerate('HHTHHHTTTTTHTTTT'):
    k += 1 if c == 'H' else -1; pts.append((X + D * (i + 1), B - V * k))
    marks.append(coin(X + D * i + D / 2, B + 26, c == 'H', 13))
b += [f'<path d="M{" L".join(f"{x} {y}" for x, y in pts)}" fill="none" stroke="{RED}" stroke-width="3.2" stroke-linejoin="round"/>'] + [f'<circle cx="{x}" cy="{y}" r="4.4" fill="{YELLOW}" stroke="{INK}" stroke-width="1.4"/>' for x, y in pts] + marks
b += [lantern(X + D * 16 - 14, B - V * 10 + 34, 1), biscuit(X + D * 16 + 28, B - 22, 1.05), pile(X + D * 6 - 16, B - V * 8 - 6, 4), pile(X + D * 6 + 14, B - V * 8 - 6, 4)]
save('4-path.svg', 720, 360, b, 'A zigzag line that begins at four, climbs to eight and then falls to nought')

# ---- the still picture of the play
b = ['<rect width="640" height="290" fill="#faf8f3"/>']
for k in range(11):
    y = 250 - 20 * k
    b += [f'<rect x="{70+44*k}" y="{y}" width="42" height="{max(250-y, 2)}" fill="{GOLD if k == 4 else "#e6d6b8"}" stroke="{INK}" stroke-width="1.3"/>']
b += [line(50, 250, 575, 250, INK, 2), cat(267, 169, .6), lantern(531, 24, .7), biscuit(91, 232, .9), text(267, 276, '4', 18), text(200, 130, '4/10', 26, VIOLET)]
save('play-still.svg', 640, 290, b, 'Stairs of ten equal steps with a cat on the fourth, a lamp at the top and a biscuit at the bottom')
