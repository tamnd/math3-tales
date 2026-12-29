"""The pictures of A1 3.7. The triangles and the loads come from sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text
from sums import LOADS, LOW, UP, A, down, up

BRASS, FLOOR = '#d2ad55', '#9b958a'


def table(x, y, rows, w=40, h=34, cs=None, fs=20, fill='#fff'):
    """A table of numbers; (x, y) is the corner at the upper left. cs gives a colour for each row and column."""
    b = [f'<rect x="{x}" y="{y}" width="{w*len(rows[0])}" height="{h*len(rows)}" rx="4" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>']
    for r, row in enumerate(rows):
        for c, n in enumerate(row): b.append(text(x+w*(c+.5), y+h*(r+.5)+fs*.34, str(n).replace('-', '−'), fs, cs(r, c) if cs else INK))
    return b


def plate(x, y, m, s=1.0, cs=None):
    """A brass plate; (x, y) is its middle."""
    return ''.join(table(round(x-33*s, 1), round(y-27*s, 1), (m[:2], m[2:]), round(33*s, 1), round(27*s, 1), cs, round(20*s, 1), BRASS))



def num(v):
    """A number as a reader writes it."""
    return f'{float(v):g}'


CAT = f'''<g fill="{INK}"><ellipse rx="42" ry="15"/><circle cx="38" cy="-10" r="12.5"/><path d="M28 -17 L29 -32 L38 -21 Z M39 -21 L49 -31 L50 -15 Z"/>
<path d="M-36 6 Q-60 16 -30 14" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/></g>
<g stroke="{PAPER}" stroke-width="1.6" fill="none"><path d="M31 -10 q3 3 6 0 M41 -10 q3 3 6 0"/></g>'''


# ---- 1: the ledger on the bench
b = ['<rect width="760" height="380" fill="#7d4434"/>']
for r in range(15):
    b.append(line(0, 18*r, 760, 18*r, '#6a3729', 1.4))
    b += [line(38*k+(19 if r % 2 else 0), 18*r, 38*k+(19 if r % 2 else 0), 18*r+18, '#6a3729', 1.4) for k in range(21)]
b += [f'<rect y="262" width="760" height="118" fill="{FLOOR}"/>', f'<rect x="600" y="30" width="120" height="120" fill="#27364d" stroke="{WOOD}" stroke-width="8"/>', line(660, 30, 660, 150, WOOD, 5), line(600, 90, 720, 90, WOOD, 5)]
b += [f'<circle cx="{x}" cy="{y}" r="1.8" fill="{PAPER}"/>' for x, y in ((622, 52), (640, 74), (684, 48), (706, 70), (676, 118), (624, 126))]
b += [line(380, 0, 380, 52, INK, 2.5), f'<path d="M346 78 L364 50 H396 L414 78 Z" fill="#3f6b52" stroke="{INK}" stroke-width="2"/><path d="M352 80 L212 262 H548 L408 80 Z" fill="#ffe7a0" opacity=".28"/><ellipse cx="380" cy="80" rx="15" ry="7" fill="#fff3c4"/>']
b += [person('edmund', 170, 330, 1.25, 1, -30), person('oliver', 80, 338, 1.2, 1, -20), person('alice', 596, 338, 1.25, -1, -36), person('abel', 696, 340, 1.12, -1, 20)]
b += [f'<ellipse cx="634" cy="208" rx="26" ry="6" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M616 204 v-12 h16 v12 Z M630 204 v-15 h16 v15 Z" fill="#c98d4a" stroke="{INK}" stroke-width="1.4"/>']
b += [f'<rect x="206" y="262" width="352" height="16" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="226" y="278" width="16" height="84" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/><rect x="522" y="278" width="16" height="84" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M262 260 L284 212 Q336 200 384 214 Q432 200 482 212 L506 260 Q440 246 384 260 Q326 246 262 260 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', line(384, 214, 384, 260, INK, 2)]
for i, row in enumerate(A): b += [text(314+42*j, 228+20*i, v, 18) for j, v in enumerate(row)]
b += [f'<g transform="translate(440 224)">{CAT}</g>']
save('1-ledger.svg', 760, 380, b, 'An evening in the shed: under a lamp a thick ledger lies open on the bench, with the numbers 2, 1, 4 and 5 on the left page, and the cat lies on the right page')

# ---- 2: three loads, side by side
b = []
for k, load in enumerate(LOADS[:3]):
    x, z = 16+246*k, down(LOW, load)
    b += [f'<rect x="{x}" y="14" width="226" height="262" rx="5" fill="#fff" stroke="{INK}" stroke-width="2"/>', f'<rect x="{x+12}" y="54" width="118" height="208" rx="6" fill="#dfe7ee"/>', f'<rect x="{x+142}" y="54" width="70" height="208" rx="6" fill="#fbe0d4"/>']
    b += [f'<circle cx="{x+113}" cy="34" r="14" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>', text(x+113, 40, k+1, 17)]
    for y, rows, right in ((92, A, load), (196, UP, z)):
        for i, row in enumerate(rows):
            b += [text(x+46+50*j, y+36*i, num(v), 25, BLUE) for j, v in enumerate(row)]
            b.append(text(x+177, y+36*i, num(right[i]), 25, RED))
    b.append(arrow(x+71, 140, x+71, 168, BLUE, 3, 9))
    b.append(arrow(x+177, 140, x+177, 168, RED, 3, 9))
save('2-pages.svg', 740, 290, b, 'Three pages of the ledger; the blue numbers on the left, 2 1 4 5 and below them 2 1 0 3, are the same on each page, and only the red numbers on the right differ')

# ---- 3: the coach goes through two rooms
load, z = LOADS[4], down(LOW, LOADS[4])
x = up(UP, z)


def room(cx, m, tint, downwards):
    """A room with its plate on the wall, a door on each side and the way inside."""
    s = [f'<path d="M{cx-88} 58 L{cx} 14 L{cx+88} 58 Z" fill="#a9553f" stroke="{INK}" stroke-width="2"/>', f'<rect x="{cx-80}" y="58" width="160" height="150" fill="{tint}" stroke="{INK}" stroke-width="2"/>']
    s += [line(cx-80, 88, cx-80, 182, PAPER, 6), line(cx+80, 88, cx+80, 182, PAPER, 6), plate(cx+12, 133, [num(v) for r in m for v in r], 1.35)]
    y = (92, 178) if downwards else (178, 92)
    return [*s, arrow(cx-54, y[0], cx-54, y[1], GREEN, 4.5, 13)]


def pair(cx, v, c):
    return [f'<rect x="{cx-31}" y="86" width="62" height="94" rx="6" fill="#fff" stroke="{c}" stroke-width="2.4"/>', text(cx, 124, num(v[0]), 27, c), text(cx, 166, num(v[1]), 27, c)]


b = [*pair(42, load, RED), arrow(78, 133, 110, 133, INK, 3, 10), *room(204, LOW, '#f3e3bd', True), arrow(292, 133, 322, 133, INK, 3, 10), *pair(360, z, RED)]
b += [arrow(396, 133, 428, 133, INK, 3, 10), *room(522, UP, '#d6e4ee', False), arrow(610, 133, 640, 133, INK, 3, 10), *pair(678, x, BLUE)]
save('3-rooms.svg', 724, 222, b, 'The numbers 7 and 20 go into the first room, where one goes down, and come out as 7 and 6; in the second room one goes up, and they come out as 2.5 and 2')

# ---- 4: one full table and two triangles
b, n, s = [], 6, 27


def tiles(ox, kind, c):
    q = [f'<rect x="{ox}" y="20" width="{n*s}" height="{n*s}" fill="#fff" stroke="{INK}" stroke-width="1.8"/>']
    for i in range(n):
        for j in range(n):
            full = kind == 'A' or (kind == 'L' and i >= j) or (kind == 'U' and i <= j)
            q.append(f'<rect x="{ox+s*j+2}" y="{20+s*i+2}" width="{s-4}" height="{s-4}" rx="3" fill="{c if full else "#f1ede2"}"/>')
            if kind == 'L' and i == j: q.append(text(ox+s*(j+.5), 20+s*(i+.5)+6, 1, 17, '#fff'))
    return [*q, text(ox+n*s/2, 212, kind, 24)]


b = [*tiles(20, 'A', '#5b7fb5'), text(208, 112, '=', 34), *tiles(236, 'L', '#a9713a'), *tiles(422, 'U', '#3d7f69')]
save('4-triangles.svg', 604, 224, b, 'A square table with all places full is the product of a table with a lower triangle and ones on its diagonal, and a table with an upper triangle')

# ---- 5: a hundred loads with a thousand unknowns: one square is two thirds of a billion steps
b, u = [], 24
for k in range(100): b.append(f'<rect x="{20+u*(k % 10)}" y="{16+u*(k//10)}" width="{u-3}" height="{u-3}" rx="2" fill="{RED}"/>')
solve = 100*2*1000**2/(2/3*1000**3)
b += [f'<rect x="400" y="{16+u*9}" width="{u-3}" height="{u-3}" rx="2" fill="{BLUE}"/>', f'<rect x="{400+u}" y="{16+u*9}" width="{(u-3)*solve:.1f}" height="{u-3}" rx="1.5" fill="{GREEN}"/>', line(320, 16, 320, 253, SOFT, 2)]
save('5-hundred.svg', 520, 270, b, 'On the left a hundred red squares of work, on the right one blue square and a narrow green strip')

# ---- the play, standing still
b = ['<rect x="12" y="14" width="190" height="140" rx="8" fill="#dfe7ee"/><rect x="214" y="14" width="86" height="140" rx="8" fill="#fbe0d4"/>']
for i, row in enumerate(UP): b += [text(66+80*j, 66+58*i, num(v), 34, BLUE) for j, v in enumerate(row)]
b += [text(257, 66, 7, 34, RED), text(257, 124, 6, 34, RED), arrow(322, 142, 322, 26, GREEN, 5, 14)]
for y, h, v in ((42, 24, '2'), (104, 30, '2.5')): b += [f'<path d="M{384-h} {y+24} L{384-h+9} {y-22} H{384+h-9} L{384+h} {y+24} Z" fill="#4b4f55"/><path d="M376 {y-22} v-9 h16 v9" fill="none" stroke="#4b4f55" stroke-width="4"/>', text(384, y+13, v, 23, '#fff')]
save('play-still.svg', 430, 168, b, 'The numbers 2 1 0 3 on the left, 7 and 6 beside them, an arrow that goes up, and two weights with the numbers 2 and 2.5')
