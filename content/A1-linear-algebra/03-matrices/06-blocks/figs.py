"""The pictures of A1 3.6. The table of the clockwork comes from sums.py."""
from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text
from sums import NAMES, ROOMS, T, order

BRASS, FLOOR = '#d2ad55', '#9b958a'
TINTS = '#f3d9a4', '#cfe0ee', '#f4c9b6', '#d3e3c4', '#e2d3ea', '#f0e3b8'
NEW = ''.join(ROOMS)
SORTED = order(T, NAMES, NEW)


def go(m, p):
    """Send the point p through the machine with the plate m."""
    return m[0]*p[0]+m[1]*p[1], m[2]*p[0]+m[3]*p[1]


def shape(pts, ox, oy, u, fill, stroke=INK, w=2, extra=''):
    p = ' '.join(f'{ox+u*x:.1f},{oy-u*y:.1f}' for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def paper(ox, oy, u, x0, x1, y0, y1):
    """Squared paper with its two axes."""
    b = [f'<rect x="{ox+u*x0:.1f}" y="{oy-u*y1:.1f}" width="{u*(x1-x0):.1f}" height="{u*(y1-y0):.1f}" fill="#fff" stroke="{SOFT}"/>']
    b += [line(ox+u*x, oy-u*y0, ox+u*x, oy-u*y1, '#ddd8cb', 1) for x in range(x0, x1+1)]
    b += [line(ox+u*x0, oy-u*y, ox+u*x1, oy-u*y, '#ddd8cb', 1) for y in range(y0, y1+1)]
    return [*b, line(ox+u*x0, oy, ox+u*x1, oy, '#9a958a', 1.6), line(ox, oy-u*y0, ox, oy-u*y1, '#9a958a', 1.6)]


def table(x, y, rows, w=40, h=34, cs=None, fs=20, fill='#fff'):
    """A table of numbers; (x, y) is the corner at the upper left. cs gives a colour for each row and column."""
    b = [f'<rect x="{x}" y="{y}" width="{w*len(rows[0])}" height="{h*len(rows)}" rx="4" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>']
    for r, row in enumerate(rows):
        for c, n in enumerate(row): b.append(text(x+w*(c+.5), y+h*(r+.5)+fs*.34, str(n).replace('-', '−'), fs, cs(r, c) if cs else INK))
    return b


def plate(x, y, m, s=1.0, cs=None):
    """A brass plate; (x, y) is its middle."""
    return ''.join(table(round(x-33*s, 1), round(y-27*s, 1), (m[:2], m[2:]), round(33*s, 1), round(27*s, 1), cs, round(20*s, 1), BRASS))


def machine(x, y, nums, s=1.0, c='#5f7f86'):
    """A machine of the shed; (x, y) is the middle of its foot."""
    b = [f'<g transform="translate({x} {y}) scale({s})">', f'<path d="M-46 0 L-42 -22 H42 L46 0 Z" fill="#4b4f55"/><rect x="-54" y="-92" width="108" height="72" rx="6" fill="{c}" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<rect x="-60" y="-64" width="12" height="26" rx="2" fill="{INK}"/><rect x="48" y="-64" width="12" height="26" rx="2" fill="{INK}"/>']
    b += [f'<circle cx="0" cy="-44" r="15" fill="#4b4f55"/><circle cx="0" cy="-44" r="5" fill="{BRASS}"/>', line(0, -44, 20, -26, BRASS, 5), f'<circle cx="21" cy="-25" r="5.5" fill="{RED}"/>']
    return ''.join([*b, plate(0, -120, nums), '</g>'])


def big(ox, oy, m, names, w=30, h=27, rooms=(), blue=True):
    """A table with names at the side and along the top; the numbers that are not zero are blue."""
    n = len(m)
    b = [f'<rect x="{ox}" y="{oy}" width="{w*n}" height="{h*n}" fill="#fff" stroke="{INK}" stroke-width="1.8"/>']
    at = 0
    for k, size in enumerate(rooms):
        b.append(f'<rect x="{ox+w*at}" y="{oy+h*at}" width="{w*size}" height="{h*size}" fill="{TINTS[k]}" stroke="{INK}" stroke-width="1.8"/>')
        at += size
    for i in range(n):
        b += [text(ox+w*(i+.5), oy-9, names[i], 17, INK), text(ox-14, round(oy+h*(i+.5)+6, 1), names[i], 17, INK)]
        for j in range(n):
            x, y, v = ox+w*(j+.5), round(oy+h*(i+.5)+6, 1), m[i][j]
            if v and blue and not rooms: b.append(f'<rect x="{ox+w*j+2}" y="{oy+h*i+2}" width="{w-4}" height="{h-4}" rx="4" fill="#cfe0f7"/>')
            b.append(text(x, y, str(v).replace('-', '−'), 18 if v else 14, BLUE if v else '#c3bdb0'))
    return b


# ---- 1: the paper on the floor
b = ['<rect width="760" height="390" fill="#a9553f"/>']
for r in range(12):
    b.append(line(0, 18*r, 760, 18*r, '#8f4534', 1.4))
    b += [line(38*k+(19 if r % 2 else 0), 18*r, 38*k+(19 if r % 2 else 0), 18*r+18, '#8f4534', 1.4) for k in range(21)]
b += [f'<rect y="196" width="760" height="194" fill="{FLOOR}"/>', f'<rect x="604" y="30" width="116" height="168" fill="#e9dfc6" stroke="{WOOD}" stroke-width="8"/>', machine(52, 196, (0, -1, 1, 0), .8), machine(174, 196, (2, 0, 0, 1), .8), machine(420, 196, (0, 1, 1, 0), .8)]
FAR, NEAR, TOP, LOW = 440, 700, 212, 382


def spot(i, j, n=13):
    """The corner of row i and column j on the floor, seen from the front."""
    t = i/n
    t = t/(t+(1-t)*NEAR/FAR)
    wide = FAR+(NEAR-FAR)*t
    return round(366-wide/2+wide*j/n, 1), round(TOP+(LOW-TOP)*t, 1), wide/FAR


p = [spot(0, 0), spot(0, 13), spot(13, 13), spot(13, 0)]
b.append(f'<path d="M{" L".join(f"{q[0]} {q[1]}" for q in p)} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
for i in range(1, 13):
    b += [line(*spot(i, 0)[:2], *spot(i, 13)[:2], SOFT, 1.2), line(*spot(0, i)[:2], *spot(13, i)[:2], SOFT, 1.2)]
for i in range(13):
    for j in range(13):
        if i+j == 0: continue
        x, y, k = spot(i+.78, j+.5)
        v = NAMES[j-1] if i == 0 else NAMES[i-1] if j == 0 else T[i-1][j-1]
        b.append(f'<g transform="translate({x} {y}) scale(1 .62)">{text(0, 0, str(v).replace("-", "−"), round(12.5*k, 1), INK if i*j == 0 or v else "#a8a295")}</g>')
b += [person('abel', 668, 212, 1.0, -1, 24), f'<path d="M610 82 q-1 14 7 14 h7 q8 0 7 -14 Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/>', person('alice', 262, 286, 1.15, 1, -38), line(306, 250, 316, 268, '#c79a2b', 4), person('oliver', 62, 372, 1.25, 1, -30), line(110, 318, 121, 334, BLUE, 6)]
b += [f'<g transform="translate(476 318)" fill="{INK}"><ellipse rx="42" ry="17"/><circle cx="36" cy="-13" r="13"/><path d="M26 -21 L27 -36 L36 -25 Z M37 -25 L47 -35 L48 -19 Z"/><path d="M-36 6 Q-60 20 -26 21 H4" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M36 -13 q3 3 6 0 M44 -14 q2 2 4 0" fill="none" stroke="{PAPER}" stroke-width="1.6"/></g>']
save('1-floor.svg', 760, 390, b, 'A sheet of paper with twelve rows and twelve columns of numbers covers the floor of the shed; Alice stands on it with a pencil, Oliver has a blue crayon, the professor stands in the door with a cup, and the cat lies on three rows')

# ---- 2 and 3: the clockwork before and after
save('2-blue.svg', 404, 366, big(34, 32, T, NAMES), 'A table with the letters A to L at the side and along the top; sixteen blue numbers are scattered among a hundred and twenty-eight noughts')
save('3-rooms.svg', 404, 366, big(34, 32, SORTED, NEW, rooms=(2,)*6), 'The same table in the order A F B K C H D J E L G I; the numbers stand in six small squares along the diagonal')

# ---- 4: every pair into its own room
b, v = [], range(1, 13)
for k, (pair, m) in enumerate(ROOMS.items()):
    x = 66+124*k
    a = [v[NAMES.index(c)] for c in pair]
    out = [sum(n*w for n, w in zip(r, a, strict=True)) for r in m]
    b += [f'<rect x="{x-56}" y="84" width="112" height="102" rx="6" fill="{TINTS[k]}" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M{x-22} 84 h44 M{x-22} 186 h44" stroke="{PAPER}" stroke-width="4"/>']
    b += [text(x-18, 24, pair[0], 17), text(x+18, 24, pair[1], 17), text(x-18, 50, a[0], 21, RED), text(x+18, 50, a[1], 21, RED), arrow(x, 60, x, 102, RED, 3.2, 10), plate(x, 134, (*m[0], *m[1]), 1.12), arrow(x, 170, x, 212, GREEN, 3.2, 10)]
    b += [text(x-22, 238, str(out[0]).replace('-', '−'), 21, GREEN), text(x+22, 238, str(out[1]).replace('-', '−'), 21, GREEN)]
save('4-pairs.svg', 752, 252, b, 'Six rooms in a row; into each go two of the twelve numbers, through a plate with four numbers, and two numbers come out')

# ---- the play, standing still
DEMO = [[1, 0, 2, 0], [0, 3, 0, 1], [1, 0, 1, 0], [0, 2, 0, 1]]
b = [*big(34, 32, DEMO, 'ABCD', 36, 32), arrow(196, 96, 236, 96, INK, 3.4, 11), *big(276, 32, order(DEMO, 'ABCD', 'ACBD'), 'ACBD', 36, 32, rooms=(2, 2))]
save('play-still.svg', 430, 170, b, 'A table for A, B, C and D; when B and C have changed places, two small rooms can be seen')
