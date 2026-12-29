"""The pictures of A1 5.2. The keys, the floor and the swaps are drawn from the numbers of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

BRASS, STONE, RUST = '#d3a63c', '#cfc8b8', '#9a6b4b'
R, B, G, N, E, S = (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 1, 0), (1, 1, 1), (0, 1, 1)
NELL, ELEANOR, SORREL = '#0f766e', '#7c3aed', '#26365e'
COLOUR = {R: RED, B: BLUE, G: GREEN, N: NELL, E: ELEANOR, S: SORREL}


def key(x, y, teeth, c, u=9, w=13):
    """A short key with its bow on the left; (x, y) is the middle of the bow. A tooth is a number."""
    n = len(teeth); x1 = x+34+n*w+8
    p = [(x+13, y-5), (x1, y-5), (x1, y+5)]
    for i in reversed(range(n)):
        a, b, d = x+34+(i+1)*w, x+34+i*w, y+5+u*teeth[i]
        if teeth[i]: p += [(a-1.5, y+5), (a-1.5, d), (b+1.5, d), (b+1.5, y+5)]
    p.append((x+13, y+5))
    return (f'<circle cx="{x}" cy="{y}" r="12" fill="none" stroke="{c}" stroke-width="5.5"/>'
            f'<polygon points="{" ".join(f"{q:.1f},{r:.1f}" for q, r in p)}" fill="{c}" stroke="{c}" stroke-width="1.5" stroke-linejoin="round"/>')


def minus(s):
    return str(s).replace('-', '−')


# ---- 1: the bakery
b = ['<rect width="760" height="400" fill="#e4ecef"/><rect width="560" height="318" fill="#ecdcbd"/><path d="M0 0 H578 L560 30 H0 Z" fill="#a8492e"/>', '<rect y="318" width="760" height="82" fill="#b3ac9c"/>', *(line(0, y, 760, y, '#a19a8a', 2) for y in (340, 368))]
b += [f'<rect x="300" y="86" width="140" height="232" fill="#7a5a3c" stroke="{INK}" stroke-width="2.5"/>', *(line(300+28*i, 88, 300+28*i, 316, '#694c31', 2) for i in range(1, 5)), f'<circle cx="424" cy="236" r="7" fill="{INK}"/>']
b += [f'<rect x="318" y="118" width="104" height="82" rx="5" fill="#efe6d2" stroke="{WOOD}" stroke-width="5"/>']
for i in range(3):
    y = 137+22*i; at = (1, 1, 0)[i]
    b += [line(330, y, 412, y, STONE, 4), line(372, y-9, 372, y+9, RED, 3.5), f'<rect x="{338+25*at}" y="{y-6}" width="18" height="12" rx="2" fill="{BRASS}" stroke="{INK}"/>']
for x, y, s in ((330, 316, 1.0), (372, 318, 1.2), (414, 316, .9), (440, 200, .8)):
    b.append(f'<path d="M{x} {y} c{-26*s} -22 {24*s} -40 {-4*s} -70 c{-24*s} -28 {26*s} -44 {4*s} -84" fill="none" stroke="#8d979c" stroke-width="{13*s}" stroke-linecap="round" opacity=".45"/>')
b += [f'<rect x="60" y="120" width="170" height="110" fill="#5b4c3f" stroke="{WOOD}" stroke-width="9"/>']
b += [f'<ellipse cx="{84+30*i}" cy="{214-26*j}" rx="14" ry="9" fill="#23201e"/><path d="M{76+30*i} {210-26*j} l6 -4 M{84+30*i} {210-26*j} l6 -4" stroke="#6b5d52" stroke-width="2"/>' for i in range(5) for j in range(3)]
b += [person(('edmund', dict(coat='#d9d3c3', hair='#c98b3a')), 250, 384, 1.12, 1, 38), person('alice', 484, 384, 1.12, -1, 30), person('nell', 566, 380, 1.1, -1, -40), person('oliver', 660, 384, 1.12, -1, -58)]
save('1-loaves.svg', 760, 400, b, 'A bakery with black loaves in the window and smoke under the door; in the small window of the door two bolts stand at their marks and the third one does not; the baker, Alice, Nell and Oliver stand in front')

# ---- 2: the floor with and without the green key
b = []
k = 40


def at(x0, p):
    return x0+k*(.92*p[0]+.62*p[1]), 160-k*(-.12*p[0]+.42*p[1]+1.25*p[2])


def cell(x0, i, j):
    return ' '.join('{:.1f},{:.1f}'.format(*at(x0, (p, q, 0))) for p, q in ((i, j), (i+1, j), (i+1, j+1), (i, j+1)))


for x0, keys, ok in ((50, (R, B, N), False), (360, (R, N, G), True)):
    b += [f'<polygon points="{cell(x0, i, j)}" fill="#efe6d2" stroke="{SOFT}" stroke-width="1.4"/>' for i in range(4) for j in range(3)]
    dx, dy = at(x0, E); fx, fy = at(x0, (1, 1, 0))
    b += [line(fx, fy, dx, dy, '#a59c88', 2, 'stroke-dasharray="4 5"'), f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="3" fill="#a59c88"/>']
    for q in keys: b.append(arrow(*at(x0, (0, 0, 0)), *at(x0, q), COLOUR[q], 5.5, 16))
    b += [f'<rect x="{dx-13:.1f}" y="{dy-38:.1f}" width="26" height="38" rx="3" fill="{"#fff3cf" if ok else "#7a5a3c"}" stroke="{INK}" stroke-width="2"/><circle cx="{dx+7:.1f}" cy="{dy-18:.1f}" r="2.4" fill="{INK}"/>', text(dx+20, dy-14, '(1, 1, 1)', 16, INK, 'start')]
    for q, ex, ey, an in ((R, 2, 24, 'middle'), (B, -10, -4, 'end'), (N, 14, 10, 'start'), (G, -12, 4, 'end')):
        if q in keys: b.append(text(at(x0, q)[0]+ex, at(x0, q)[1]+ey, '({}, {}, {})'.format(*q), 14, COLOUR[q], an))
save('2-floor.svg', 640, 215, b, 'Two pictures of the same floor: on the left three arrows lie in the floor and a closed door hangs above it; on the right one arrow stands up from the floor and the door is open')

# ---- 3: the swaps
b = []
rows = ((R, B, G), (R, N, G), (E, N, G), (E, N, S))
for i, row in enumerate(rows):
    y = 48+76*i
    for j, q in enumerate(row):
        x = 100+176*j; new = i and rows[i-1][j] != q
        b += [f'<rect x="{x-30}" y="{y-28}" width="152" height="56" rx="10" fill="{"#fff3cf" if new else "#f1eadb"}" stroke="{GOLD if new else SOFT}" stroke-width="{3 if new else 1.5}"/>', key(x-6, y-4, q, COLOUR[q], 8), text(x+116, y+22, ', '.join(map(str, q)), 14, COLOUR[q], 'end')]
        if new: b.append(arrow(x+46, y-46, x+46, y-31, GOLD, 4, 11))
save('3-swaps.svg', 620, 330, b, 'Four rows with three keys each; from one row to the next exactly one key is another one: first (2, 1, 0) comes in the place of (0, 1, 0), then (1, 1, 1) in the place of (1, 0, 0), then (0, 1, 1) in the place of (0, 0, 1)')

# ---- 4: the knight on squared paper
b = []
u = 38
for x0, good in ((34, True), (346, False)):
    for i in range(6):
        for j in range(4): b.append(f'<rect x="{x0+u*i}" y="{150-u*j}" width="{u}" height="{u}" fill="{"#fff3cf" if good or i%2 == 0 else "#d9d3c5"}" stroke="{SOFT}" stroke-width="1.5"/>')
    px, py = x0+u/2, 150+u/2
    b.append(arrow(px, py, px+2*u, py-u, NELL, 5, 15))
    if good: b += [arrow(px+2*u, py-u-5, px+u+2, py-u-5, RED, 4, 12), arrow(px+u-2, py-u-5, px+3, py-u-5, RED, 4, 12)]
    else: b += [arrow(px, py, px, py-u+2, BLUE, 5, 14)]
    b.append(f'<circle cx="{px}" cy="{py}" r="8" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>')
save('4-knight.svg', 620, 205, b, 'Two sheets of squared paper: on the left a jump of two to the right and one up and two steps back, and all squares are bright; on the right the same jump and a step up, and every second column is grey')

# ---- the play, standing still
b = ['<rect width="420" height="250" fill="#e8d9bd"/>']
for i, (q, n) in enumerate(((R, 2), (B, 1), (G, 0))): b += [f'<rect x="16" y="{16+50*i}" width="250" height="42" rx="8" fill="#f8f2e4" stroke="{SOFT}"/>', key(42, 34+50*i, q, COLOUR[q], 9), text(238, 44+50*i, n, 22, COLOUR[q])]
b += [f'<rect x="16" y="190" width="250" height="46" rx="8" fill="#fff3cf" stroke="{GOLD}" stroke-width="3"/>', key(42, 208, N, NELL, 8), text(194, 220, '(2, 1, 0)', 18, NELL)]
for i, q in enumerate(((1, 1, 0), (1, 1, 1), (2, 0, -1))): b += [f'<rect x="306" y="{18+74*i}" width="42" height="62" rx="3" fill="#7a5a3c" stroke="{INK}" stroke-width="2"/><circle cx="340" cy="{50+74*i}" r="3" fill="{INK}"/>', text(384, 54+74*i, minus('{}, {}, {}'.format(*q)), 14)]
save('play-still.svg', 420, 250, b, 'A counter with three keys and the numbers 2, 1 and 0 beside them; under them lies a new key; on the right are three closed doors with their marks')
