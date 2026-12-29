"""The pictures of T1 1.7. The numbers on the stairs, on the way and on the wall are computed as in sums.py."""
from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

WALL, STONE, NIGHT = '#e6d9bd', '#b9ae9a', '#3d4560'


def year(y):
    return pow(3, y, 97)


def candle(x, y, s=1.0):
    return f'<circle cx="{x}" cy="{y-34*s}" r="{34*s}" fill="{GOLD}" opacity=".25"/><rect x="{x-4*s}" y="{y-24*s}" width="{8*s}" height="{24*s}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/><path d="M{x} {y-42*s} c{7*s} {9*s} {4*s} {16*s} 0 {16*s} s{-7*s} {-7*s} 0 {-16*s} Z" fill="{GOLD}" stroke="{RED}" stroke-width="1.2"/>'


# ---- 1: the stairs with the years
W, H, N, dx, dy = 760, 440, 13, 46, 24
b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<path d="M34 214 v-90 a34 34 0 0 1 68 0 v90 Z" fill="{NIGHT}" stroke="{WOOD}" stroke-width="7"/>', '<circle cx="78" cy="128" r="10" fill="#f6e7a8"/>', *(f'<circle cx="{x}" cy="{y}" r="1.8" fill="#f6e7a8"/>' for x, y in ((52, 122), (60, 158), (88, 176), (50, 196)))]
x0, y0 = 138, 412
pts = [(x0, y0)]
for i in range(1, N+1): pts += [(x0+(i-1)*dx, y0-i*dy), (x0+i*dx, y0-i*dy)]
b.append(f'<path d="M0 {y0} H{x0} '+' '.join(f'L{x} {y}' for x, y in pts)+f' H{W} V{H} H0 Z" fill="{STONE}" stroke="{INK}" stroke-width="2"/>')
b.append(text(x0-26, y0+21, year(0), 20, PAPER, 'middle', 'font-weight="700"'))
for i in range(1, 11):
    b.append(text(x0+(i-1)*dx+dx/2, y0-i*dy+20, year(i), 20, PAPER, 'middle', 'font-weight="700"'))
b += [person('oliver', x0+9.45*dx, y0-10*dy, 1.12, 1, 52), line(x0+9.45*dx+31, y0-10*dy-91, x0+9.45*dx+39, y0-10*dy-99, PAPER, 5)]
b += [cat(x0+4.5*dx, y0-5*dy, .72, look=-1), candle(24, y0, .95), person('alice', 86, y0, 1.12, 1, 8)]
save('1-stairs.svg', W, H, b, 'Night in the tower; on the stairs stand the numbers 1, 3, 9, 27, 81, 49, 50, 53, 62, 89 and 73 in chalk; Oliver walks up with the chalk, the cat comes down, and Alice stands below with a candle')

# ---- 2: the way by halves
Y = [1, 3, 7, 15, 31, 62, 125, 250, 500, 1000]
b = []
for k, y in enumerate(Y):
    row, col = divmod(k, 5)
    x, yy = 72+col*144, 78+row*176
    if k % 5 != 4:
        odd = Y[k+1] % 2
        b.append(arrow(x+35, yy-(9 if odd else 0), x+107, yy-(9 if odd else 0), BLUE, 3, 10))
        b.append(text(x+71, yy-20 if odd else yy-11, 'n²', 23, BLUE, 'middle', 'font-weight="700"'))
        if odd: b += [arrow(x+35, yy+11, x+107, yy+11, RED, 3, 10), text(x+71, yy+34, '× 3', 18, RED, 'middle', 'font-weight="700"')]
    b += [f'<circle cx="{x}" cy="{yy}" r="32" fill="{GOLD if y == 1000 else PAPER}" stroke="{INK}" stroke-width="2.2"/>', text(x, yy+9, year(y), 27, INK, 'middle', 'font-weight="700"'), text(x, yy+58, y, 19, '#6b675e')]
b += [f'<path d="M648 146 C648 178 72 160 72 212" fill="none" stroke="{BLUE}" stroke-width="3"/>', arrow(72, 208, 72, 220, BLUE, 3, 10), text(436, 158, 'n²', 23, BLUE, 'middle', 'font-weight="700"')]
save('2-way.svg', 720, 330, b, 'Ten circles for the years 1, 3, 7, 15, 31, 62, 125, 250, 500 and 1000 with the numbers 3, 27, 53, 85, 44, 93, 48, 73, 91 and 36; nine blue arrows for squares, and five red arrows for times 3')

# ---- 3: the wall beside the bell
b = ['<rect width="760" height="430" fill="#d9cdb4"/>', '<rect y="388" width="760" height="42" fill="#a98f68"/>', line(0, 388, 760, 388, '#7a6546', 2)]
b += [f'<path d="M28 290 v-160 a92 92 0 0 1 184 0 v160 Z" fill="#cfd9dc" stroke="{WOOD}" stroke-width="8"/>', '<path d="M32 286 C70 240 110 262 140 246 S190 250 208 238 V286 Z" fill="#93a58d"/>', f'<rect x="6" y="54" width="228" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M66 190 C88 168 78 70 120 70 S152 168 174 190 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/><circle cx="120" cy="197" r="10" fill="{INK}"/>', cat(196, 54, .62, look=-1)]
b += ['<path d="M252 0 V356" stroke="#7a5a3a" stroke-width="4.5"/>', line(252, 318, 252, 362, RED, 9)]
wall = [year(40*k) for k in range(1, 26)]
for i, n in enumerate(wall):
    r, c = divmod(i, 6)
    if n == 1: b.append(f'<circle cx="{306+c*76}" cy="{46+r*46}" r="19" fill="none" stroke="{RED}" stroke-width="3"/>')
    b.append(text(306+c*76, 56+r*46, n, 30, RED if i == 24 else INK, 'middle', 'font-weight="700"'))
assert wall[:6] == wall[6:12] == wall[12:18] == wall[18:24] and wall[24] == wall[0] == 36
b += [person('oliver', 372, 418, 1.12, -1, 40), person('alice', 470, 418, 1.1, -1, 20), candle(560, 420, .9)]
b += [f'<circle cx="{x}" cy="{y}" r="{q}" fill="#fffdf7" opacity=".85"/>' for x, y, q in ((352, 406, 5), (394, 410, 4), (380, 398, 3), (340, 416, 3), (410, 418, 3))]
save('3-wall.svg', 760, 430, b, 'Dawn in the bell chamber; on the wall stand four rows with the numbers 36, 35, 96, 61, 62 and 1, and below them one more 36 in red; Oliver points at it, Alice stands beside him, and the cat sits on the beam above the bell')

# ---- the still picture of the play
b = [f'<circle cx="{40+i*70}" cy="74" r="25" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(40+i*70, 83, year(y), 24, INK, 'middle', 'font-weight="700"')+text(40+i*70, 126, y, 18, '#6b675e') for i, y in enumerate((1, 2, 3, 6, 7))]
b += [arrow(67+i*70, 74, 83+i*70, 74, RED if i % 2 else BLUE, 3, 9)+text(75+i*70, 40, '+1' if i % 2 else '× 2', 17, RED if i % 2 else BLUE, 'middle', 'font-weight="700"') for i in range(4)]
save('play-still.svg', 360, 144, b, 'Five circles for the years 1, 2, 3, 6 and 7 with the numbers 3, 9, 27, 50 and 53; the arrows between them say times 2, plus 1, times 2, plus 1')
