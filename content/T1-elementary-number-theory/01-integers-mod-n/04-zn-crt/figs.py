"""The pictures of T1 1.4. All places of the hands and all days are computed as in sums.py."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

WALL = '#efe6d2'
RING = {3: 2, 4: 3, 5: 3, 7: 6}


def dial(cx, cy, r, n, at, mark=None, c=BLUE):
    """A dial with n places, a hand, and a red mark."""
    b = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="{max(2, r*.05):.1f}"/>']
    for i in range(n):
        a = 2*pi*i/n
        x, y = cx+r*.74*sin(a), cy-r*.74*cos(a)
        if i == mark: b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*.2:.1f}" fill="#f2b8a0" stroke="{RED}" stroke-width="2"/>')
        b.append(text(x, y+r*.105, i, round(r*.31, 1), RED if i == mark else INK, 'middle', 'font-weight="700"' if i in (mark, at) else ''))
    a = 2*pi*at/n
    return ''.join(b)+arrow(cx, cy, cx+r*.52*sin(a), cy-r*.52*cos(a), c, max(2.4, r*.07), r*.24)+f'<circle cx="{cx}" cy="{cy}" r="{r*.08:.1f}" fill="{INK}"/>'


def broom(x, y, a):
    return f'<g transform="rotate({a} {x} {y})">{line(x, y, x, y-128, WOOD, 5)}<path d="M{x-6} {y-18} h12 l7 34 h-26 Z" fill="#d9b25a" stroke="{INK}" stroke-width="1.3"/></g>'


# ---- 1: the clock behind the brooms
b = [f'<rect width="760" height="470" fill="{WALL}"/>', *(line(0, y, 760, y, '#dfd3ba', 1.4) for y in range(54, 420, 54)), *(line(x+(54 if j % 2 else 0), j*54, x+(54 if j % 2 else 0), 54+j*54, '#dfd3ba', 1.4) for j in range(8) for x in range(20, 760, 108))]
b += ['<rect y="424" width="760" height="46" fill="#b9a88a"/>', line(0, 424, 760, 424, '#8d7f66', 2)]
b += [f'<path d="M246 440 V48 L380 14 L514 48 V440 Z" fill="#8a6440" stroke="{INK}" stroke-width="2.4"/>', f'<rect x="264" y="62" width="232" height="362" rx="4" fill="#5b4028" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M264 62 L176 84 V440 L264 424 Z" fill="#9a7147" stroke="{INK}" stroke-width="2"/><path d="M252 82 L188 98 V420 L252 408 Z" fill="none" stroke="#6d4f30" stroke-width="2"/><circle cx="188" cy="262" r="5" fill="{GOLD}" stroke="{INK}"/>']
b += [dial(326, 122, 50, 3, 1), dial(434, 122, 50, 4, 0), dial(380, 268, 88, 12, 4)]
b += [line(514, 330, 540, 330, '#8f959a', 9), line(540, 330, 540, 370, '#8f959a', 8), line(540, 370, 566, 370, WOOD, 11)]
b += [person('oliver', 600, 456, 1.12, -1, -2), person('alice', 126, 456, 1.1, 1, 38), person('abel', 694, 458, 1.06, -1, 8), cat(320, 424, .82, '#1f1e1c')]
b += [broom(36, 420, 6), broom(56, 424, 14)]
save('1-clock.svg', 760, 470, b, 'A tall clock case with an open door; two small dials with three and with four places, a large one with twelve; the hands stand on 1, 0 and 4; Oliver holds the crank, Alice points at the dials, the professor watches, the cat sits in the case')


# ---- 2: the fields of the clock and of the watch
def fields(x0, y0, cell, m, n, col):
    """Columns are the places of the first dial, rows those of the second. Each field gets the first day that shows it."""
    day = {}
    for d in range(m*n): day.setdefault((d % m, d % n), d)
    b = []
    for i in range(m): b.append(text(x0+cell*(i+.5), y0-12, i, 20, col, 'middle', 'font-weight="700"'))
    for j in range(n):
        b.append(text(x0-18, y0+cell*(j+.5)+7, j, 20, GREEN, 'middle', 'font-weight="700"'))
        for i in range(m):
            d = day.get((i, j))
            b.append(f'<rect x="{x0+cell*i}" y="{y0+cell*j}" width="{cell}" height="{cell}" fill="{"#8b8472" if d is None else PAPER}" stroke="{SOFT}" stroke-width="1.6"/>')
            if d is not None: b.append(text(x0+cell*(i+.5), y0+cell*(j+.5)+9, d, 25, INK))
    for d in range(len(day)-1):
        (i, j), (p, q) = (d % m, d % n), ((d+1) % m, (d+1) % n)
        if p == i+1 and q == j+1: b.append(arrow(x0+cell*(i+.72), y0+cell*(j+.72), x0+cell*(p+.26), y0+cell*(q+.26), BLUE, 2.2, 8))
    return b+[f'<rect x="{x0}" y="{y0}" width="{cell*m}" height="{cell*n}" fill="none" stroke="{INK}" stroke-width="2.4"/>']


b = fields(74, 74, 62, 3, 4, BLUE)+fields(378, 48, 56, 4, 6, BLUE)
b += [f'<rect x="{74+62*2+3}" y="{74+62*3+3}" width="56" height="56" fill="none" stroke="{RED}" stroke-width="4"/>', f'<rect x="{378+3}" y="{48+56+3}" width="50" height="50" fill="none" stroke="{RED}" stroke-width="4"/>']
save('2-fields.svg', 650, 404, b, 'Left, a table with three columns and four rows, in which each field holds one of the days 0 to 11, and 11 is framed; right, a table with four columns and six rows, in which twelve fields hold a day and twelve are dark; the field of 0 and 1 is framed and dark')

# ---- 3: the steps from bell to bell
X = lambda d: 46+d*7.8  # noqa: E731
b, need = [], []
for k, (m, r) in enumerate(RING.items()):
    y, need = 74+k*84, [*need, (m, r)]
    b.append(line(X(0), y, X(84), y, SOFT, 2))
    b += [line(X(d), y-5, X(d), y+5, SOFT, 1.4) for d in range(0, 85)]
    good = [d for d in range(1, 85) if all(d % p == q for p, q in need)]
    for u, v in zip(good, good[1:], strict=False):
        if k == 0: continue
        b.append(f'<path d="M{X(u):.1f} {y-13} Q{(X(u)+X(v))/2:.1f} {y-13-min(34, (v-u)*1.7):.1f} {X(v):.1f} {y-13}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
        if u == good[0]: b.append(text((X(u)+X(v))/2, y-13-min(34, (v-u)*1.7)*.5-7, f'+{v-u}', 16, BLUE, 'middle', 'font-weight="700"'))
    for d in good:
        last = k == 3
        b.append(f'<circle cx="{X(d):.1f}" cy="{y}" r="{5 if k == 0 else 11 if not last else 15}" fill="{RED if last else GOLD}" stroke="{INK}" stroke-width="1.4"/>')
        if k and not last: b.append(text(X(d), y+29, d, 17, INK))
        if last: b.append(text(X(d), y+40, d, 27, RED, 'middle', 'font-weight="700"'))
    b += [f'<path d="M{736-19} {y+12} C{736-15} {y+4} {736-16} {y-18} 736 {y-18} s15 22 19 30 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><circle cx="736" cy="{y+15}" r="4" fill="{INK}"/>', text(736, y+7, m, 17, INK, 'middle', 'font-weight="700"')]
save('3-steps.svg', 776, 380, b, 'Four lines with the days 0 to 84; the first bell is right on many days, the first two on 11, 23, 35 and so on in steps of 12, three bells on 23 and 83 with a step of 60, all four on 83 alone')

# ---- the still picture of the play
b = [f'<rect x="6" y="6" width="348" height="262" rx="10" fill="#8a6440" stroke="{INK}" stroke-width="2"/>', dial(100, 74, 56, 3, 1, 2), dial(260, 74, 56, 4, 0, 3), dial(180, 188, 70, 12, 4)]
save('play-still.svg', 360, 274, b, 'Two small dials with three and with four places, the red marks on 2 and 3, and a large dial with twelve places')
