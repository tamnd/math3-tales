"""The pictures of F1 7.6."""
from itertools import product

from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, cat, line, person, save, text

ROCK, ROCK2, LIT, SKY, SNOW = '#6d6577', '#544d60', '#ffd36b', '#cfe3f1', '#f4f8fb'
# top, left and right face of a piece of ice, by the number of short sides
ICE = {0: ('#cdeaf6', '#93c9e2', '#6fb0cf'), 1: ('#d5ecc9', '#a5cf93', '#7fb26a'), 2: ('#fbe6ae', '#ecc566', '#cf9f35'), 3: ('#f7cdbc', '#e79a7e', '#cc7453')}


def cloud(x, y, s=1.0, c='#8d95a8', o=.95): return f'<path transform="translate({x} {y}) scale({s})" d="M-90 20 Q-112 -10 -74 -18 Q-66 -48 -30 -38 Q-8 -64 24 -40 Q62 -52 70 -20 Q106 -14 90 20 Z" fill="{c}" opacity="{o}"/>'


def clock(x, y, s=1.0, on=False, ice=False, num=None):
    """A lamp above the cloud; its foot is at (x, y). Under the glass hangs a letter, below it are the clockwork and the crank."""
    g = f'<circle cx="0" cy="-78" r="26" fill="{LIT}" opacity=".45"/>' if on else ''
    g += f'<path d="M0 0 V-60 M-9 0 H9" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M-9 -66 L-11 -88 H11 L9 -66 Z" fill="{LIT if on else "#8b8a86"}" stroke="{INK}" stroke-width="1.8"/><path d="M-14 -88 L0 -99 L14 -88 Z" fill="{INK}"/>'
    if on: g += '<path d="M0 -68 C-6 -73 -1 -77 0 -83 C2 -77 6 -73 0 -68 Z" fill="#e8762c"/>'
    g += f'<rect x="-13" y="-61" width="26" height="24" rx="2" fill="{PAPER}" stroke="{GOLD}" stroke-width="2.6"/>'
    g += text(0, -43, str(num), 17 if num < 100 else 13) if num is not None else ''.join(line(-8, v, 8 if v < -44 else 2, v, INK, 1.4) for v in (-54, -49, -44))
    g += f'<rect x="-10" y="-33" width="20" height="16" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M10 -25 H18 V-16 H24" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    if ice: g += '<path d="M-19 -66 Q-25 -48 -17 -33 Q0 -26 17 -32 Q26 -48 19 -65 Q0 -74 -19 -66 Z" fill="#a9d6ea" stroke="#4d8fb0" stroke-width="2" opacity=".93"/><path d="M-10 -58 l7 -5 M-12 -48 l14 -11 M4 -38 l8 -7" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def block(ox, oy, u, at, size, col, sw=1.6, more=''):
    """A box in oblique view. x goes to the right and down, y to the left and down, z up; (ox, oy) is the far bottom corner of the room."""
    (x, y, z), (dx, dy, dz) = at, size
    p = lambda a, b, c: f'{ox+(a-b)*.8*u:.1f} {oy+(a+b)*.42*u-c*u:.1f}'
    x1, y1, z1 = x+dx, y+dy, z+dz
    faces = ((col[0], (p(x, y, z1), p(x1, y, z1), p(x1, y1, z1), p(x, y1, z1))), (col[1], (p(x, y1, z), p(x1, y1, z), p(x1, y1, z1), p(x, y1, z1))), (col[2], (p(x1, y, z), p(x1, y1, z), p(x1, y1, z1), p(x1, y, z1))))
    return ''.join(f'<path d="M{" L".join(q)} Z" fill="{c}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {more}/>' for c, q in faces)


def pieces(ox, oy, u, gap):
    """The block of ten after three cuts at six, pulled apart by `gap` spans. The largest piece is in front, at the bottom."""
    out = []
    for w in product('ab', repeat=3):
        # along x and y the long side is near (4 to 10), along z it is below (0 to 6)
        at = [(4+gap if c == 'a' else 0) for c in w[:2]]+[0 if w[2] == 'a' else 6+gap]
        size = [6 if c == 'a' else 4 for c in w]
        out.append((sum(at), at, size, ICE[w.count('b')]))
    return ''.join(block(ox, oy, u, at, size, col) for _, at, size, col in sorted(out, key=lambda t: t[0]))


def cutter(x, y, s=1.0, look=1, arm=None):
    """The ice cutter: old and broad, a white shawl, a grey coat, thick gloves."""
    g = person(('clara', dict(h=112, coat='#5f6f7d', hair='#e4e1d8')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-18 -72 Q0 -58 18 -72 L22 -58 Q0 -44 -22 -58 Z" fill="#c2410c" stroke="{INK}" stroke-width="1"/></g>'


def saw(x, y, w, turn=0):
    teeth = ''.join('l5 8 l5 -8 ' for _ in range(int(w/10)))
    return f'<g transform="translate({x} {y}) rotate({turn})"><path d="M0 0 {teeth} L{int(w/10)*10} -13 Q{w/2} -21 0 -13 Z" fill="#c9d1d6" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><path d="M0 -15 v-15 M{int(w/10)*10} -15 v-15" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/></g>'


# ---- 1: the block and the two chests
W, H = 760, 430
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', cloud(90, 96, 1.0, '#ffffff', .9), cloud(650, 70, 1.1, '#ffffff', .9), f'<path d="M0 300 H{W} V{H} H0 Z" fill="{SNOW}"/><path d="M0 300 H{W}" stroke="#b9cbd8" stroke-width="2"/>']
b += [clock(40, 330, 1.0, True), block(330, 280, 17, (0, 0, 0), (10, 10, 10), ICE[0], 2)]
b += [person('oliver', 176, 396, .95, 1, 70), person('alice', 120, 404, .95, 1), person('abel', 72, 412, .98, 1)]
b += [f'<path d="M500 398 H742 M508 398 Q486 396 490 372 M548 398 V380 M700 398 V380" stroke="{WOOD}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M506 380 H738" stroke="#8a6238" stroke-width="10" stroke-linecap="round"/>']
b += [f'<rect x="516" y="274" width="102" height="102" fill="#a87446" stroke="{INK}" stroke-width="2.4"/><rect x="525" y="283" width="84" height="84" fill="#5b3f25" stroke="{INK}" stroke-width="1.6"/><rect x="636" y="308" width="68" height="68" fill="#a87446" stroke="{INK}" stroke-width="2.4"/><rect x="643" y="315" width="54" height="54" fill="#5b3f25" stroke="{INK}" stroke-width="1.6"/>']
b += [text(567, 338, '6', 34, '#fff'), text(670, 352, '4', 26, '#fff'), text(330, 74, '10', 34, INK), cutter(478, 424, 1.0, -1, 40), saw(420, 384, 130, -62)]
save('1-block.svg', W, H, b, 'A snowy landing: a cube of ice, higher than the people, with the number 10 above it; Oliver measures it with his hand, Alice and Professor Abel look on; on the right the ice cutter with a long saw and a sledge with two open chests, marked 6 and 4')

# ---- 2: what came out
W, H, u = 760, 430, 13
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>', pieces(196, 214, u, 3.2), line(400, 30, 400, 400, '#d8d2c2', 2)]
rows = ((0, (6, 6, 6), 1, 118), (1, (6, 6, 4), 3, 206), (2, (6, 4, 4), 3, 296), (3, (4, 4, 4), 1, 372))
for k, size, n, y in rows:
    for j in range(n): b += [block(508+j*86, y-(24 if k else 34), 8.4 if k else 9, (0, 0, 0), size, ICE[k])]
    b += [text(420, y-18, f'{n}', 38, RED, 'start')]
save('2-pieces.svg', W, H, b, 'On the left the block of ice pulled apart into eight pieces; on the right the pieces in four rows: 1 large cube, 3 plates, 3 bars, 1 small cube')

# ---- 3: the floor
W, H = 760, 420
b = [f'<rect width="{W}" height="{H}" fill="{ROCK}"/>', f'<path d="M0 0 H{W} V34 Q560 52 380 38 Q180 26 0 46 Z" fill="{SNOW}"/><path d="M0 {H} H{W} V396 Q560 380 380 392 Q180 402 0 386 Z" fill="{SNOW}"/>']
b += [line(66, 30, 40, 400, '#4a4353', 9), line(690, 30, 716, 400, '#4a4353', 9)]
for n, row in enumerate(((1,), (1, 1), (1, 2, 1), (1, 3, 3, 1), (0,)*5)):
    for k, v in enumerate(row):
        x, y = 380+(k-n/2)*92, 92+n*62
        b += [f'<ellipse cx="{x}" cy="{y}" rx="32" ry="24" fill="{ROCK2}" stroke="{INK}" stroke-width="1.8"/>'+(text(x, y+11, str(v), 32, '#fff') if v else f'<path d="M{x-24} {y+3} q24 14 48 0" stroke="#7d7488" stroke-width="3" fill="none"/>')]
b += [person('oliver', 132, 372, 1.0, 1, 10), person('alice', 640, 366, 1.0, -1)]
save('3-floor.svg', W, H, b, 'The stone floor of the landing with rows of numbers cut into it: 1, then 1 1, then 1 2 1, then 1 3 3 1, and below them five hollows without numbers; Oliver and Alice stand beside it')

# ---- 4: from row three to row four
W, H = 760, 470
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>']
three = {k: [''.join(w) for w in product('ab', repeat=3) if w.count('b') == k] for k in range(4)}
four = {k: sorted((''.join(w) for w in product('ab', repeat=4) if w.count('b') == k), key=lambda w: w[-1]) for k in range(5)}
X3, X4 = [152+k*152 for k in range(4)], [76+k*152 for k in range(5)]
for k in range(4):
    b += [line(X3[k], 160, X4[k]+8, 224, BLUE, 3), line(X3[k], 160, X4[k+1]-8, 224, RED, 3), f'<rect x="{X3[k]-48}" y="54" width="96" height="104" rx="8" fill="{ICE[k][0]}" stroke="{INK}" stroke-width="1.8"/>', text(X3[k], 40, str(len(three[k])), 30, INK)]
    b += [text(X3[k], 112-(len(three[k])-1)*14+j*28, w, 24, INK) for j, w in enumerate(three[k])]
for k in range(5):
    b += [f'<rect x="{X4[k]-52}" y="226" width="104" height="186" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(X4[k], 446, str(len(four[k])), 32, INK)]
    b += [text(X4[k], 326-(len(four[k])-1)*14+j*28, f'{w[:-1]}<tspan fill="{BLUE if w[-1] == "a" else RED}" font-weight="700">{w[-1]}</tspan>', 24, INK) for j, w in enumerate(four[k])]
save('4-next-row.svg', W, H, b, 'Above, four boxes with the words of three letters: 1, 3, 3, 1. From each box a blue line goes down to the left, where an a is added, and a red line to the right, where a b is added. Below, five boxes with the words of four letters: 1, 4, 6, 4, 1')

# ---- the play, standing still
b = ['<rect width="420" height="260" fill="#fffdf7"/>']
for k, c in enumerate('abba'):
    x = 66+k*96
    b += [f'<rect x="{x-38}" y="46" width="76" height="112" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/><rect x="{x-32}" y="{54 if c == "a" else 104}" width="64" height="46" rx="6" fill="{"#93c9e2" if c == "a" else "#e79a7e"}"/>', text(x, 88, 'a', 32, INK), text(x, 138, 'b', 32, INK)]
b += [text(210, 226, 'abba', 40, INK), cat(372, 246, .8, '#1f2024', -1)]
save('play-still.svg', 420, 260, b, 'Four brackets, each with a switch between a and b; they stand at a, b, b, a, and below them is the word abba')
