"""The pictures of A1 4.1. The numbers on the lamps are computed as in sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, line, person, save, text

PLUS, CROSS = (0, 6, 0, 6, 6, 6, 0, 6, 0), (7, 0, 7, 0, 7, 0, 7, 0, 7)
WALL, BOARD = '#efe6d2', '#33405c'
LINNET = ('nell', dict(coat='#5a3f6b', hair='#c9c3b6', h=126))


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def bulb(x, y, n, r=22):
    """A lamp at the level n from 0 to 10: the light grows with the level, and the number stands below."""
    g = disc(x, y, r, '#222c42', f'stroke="{PAPER}" stroke-width="1"')
    if n: g += disc(x, y, r*(.3+.07*n), '#ffcf5a')+disc(x, y, r*(.12+.05*n), '#fff3c9')
    return g


def board(x, y, levels, step=58):
    """Nine lamps in three rows; (x, y) is the top left corner."""
    w = 3*step+14
    g = rect(x, y, w, w+36, BOARD, f'rx="10" stroke="{INK}" stroke-width="2"')
    for i, n in enumerate(levels):
        cx, cy = x+7+step*(i % 3+.5), y+10+(step+10)*(i//3+.5)-6
        g += bulb(cx, cy, n)+text(cx, cy+36, n, 14, PAPER)
    return g


def lamp(v): return max(0, min(10, v))


# ---- 1: the library
b = [rect(0, 0, 760, 400, WALL), rect(0, 340, 760, 60, '#c9a878'), line(0, 340, 760, 340, '#8a6a48', 3)]
b += [rect(20, 14, 400, 220, '#a07a4e', f'stroke="{INK}" stroke-width="1.5"')]
spines = ['#7a3b2e', '#2f6b5e', '#33405c', '#c79a2b', '#6b5b8c', '#4d7c5a', '#8a5a2b']
for r in range(3):
    b.append(rect(28, 22+72*r, 384, 62, '#6d4f30'))
    if r == 1: continue
    for i in range(27):
        h = 40+(i*7+r*5) % 17; b.append(rect(32+14*i, 84+72*r-h, 12, h, spines[(i*3+r) % 7]))
b += [rect(186, 151, 76, 15, PAPER, f'stroke="{INK}" stroke-width=".8"')]  # the empty label under the middle shelf
b += [rect(60, 104, 74, 48, '#dcebf0', f'stroke="{INK}"'), arrow(72, 142, 96, 118, BLUE, 3, 10), arrow(96, 144, 124, 130, RED, 3, 10), arrow(108, 122, 124, 112, GREEN, 2.5, 8)]
b += [rect(186, 100, 60, 52, '#fffdf7', f'stroke="{INK}"'), '<polyline points="192,134 202,140 212,128 222,116 230,124 240,110" fill="none" stroke="#c2410c" stroke-width="2.5"/>', line(192, 144, 240, 144, INK, 1)]
b += [rect(300, 108, 84, 44, PAPER, f'stroke="{INK}"'), text(342, 137, '3 − x', 20)]
b += [line(452, 20, 402, 344, WOOD, 6), line(500, 20, 470, 344, WOOD, 6), *(line(452-50*t, 20+324*t, 500-30*t, 20+324*t, WOOD, 5) for t in (.1, .24, .38, .52, .66, .8, .94)), disc(402, 348, 7, INK), disc(470, 348, 7, INK)]
b += [person('abel', 452, 184, .98, -1, 34)]
b += [disc(640, 70, 40, PAPER, f'stroke="{WOOD}" stroke-width="8"'), line(640, 70, 640, 44, INK, 3), line(640, 70, 626, 50, INK, 4), rect(628, 114, 24, 60, '#8a6a48'), disc(640, 164, 9, GOLD), '<path d="M668 26 q10 -16 24 -8 l10 2 l-9 5 q-2 14 -18 12 Z" fill="#26211f"/><path d="M702 19 l9 -2 l-8 6 Z" fill="#c79a2b"/>']
b += [rect(500, 296, 236, 13, WOOD, f'stroke="{INK}"'), *(line(x, 309, x, 386, '#8a6a48', 8) for x in (516, 720))]
b += [rect(612, 262, 78, 34, PAPER, f'stroke="{INK}"'), *(line(618, 268+5*i, 684, 268+5*i, INK, .8) for i in range(5)), *(disc(x, y, 3.4, INK)+line(x+3, y, x+3, y-13, INK, 1.4) for x, y in ((630, 284), (644, 279), (658, 288), (672, 276)))]
b += [rect(520, 284, 56, 12, '#7a3b2e'), rect(524, 280, 48, 5, PAPER)]
b += [person(LINNET, 300, 392, 1.1, -1, 58), person('oliver', 590, 396, 1.02, 1, 30), person('alice', 176, 394, 1.05, 1, 62)]
save('1-library.svg', 760, 400, b, 'A library: on the middle shelf a map with arrows, a copybook with a curve and a paper with algebra; the professor stands on a ladder, Linnet puts something on the shelf, Alice points, and Oliver looks at a sheet of music on a table; on the wall a clock with a bird')

# ---- 2: the hole
both = tuple(lamp(a+c) for a, c in zip(PLUS, CROSS, strict=True))
back = tuple(lamp(a-c) for a, c in zip(both, CROSS, strict=True))
b = []
for i, n in enumerate((PLUS, CROSS, both, back)):
    b.append(board(14+216*i, 16, n))
for i, s in enumerate(('+', '=')): b.append(text(209+216*i, 134, s, 30))
b.append(arrow(640, 124, 658, 124, INK, 3, 12))
b.append(disc(14+216*3+7+58*1.5, 16+10+68*1.5-6, 27, 'none', f'stroke="{RED}" stroke-width="4" stroke-dasharray="7 5"'))
save('2-hole.svg', 864, 256, b, 'Four boards with nine lamps each: a plus sign of sixes, a cross of sevens, both together with a ten in the middle, and a plus sign with a three in the middle, which has a dashed ring around it')


# ---- 3: the handle and the paper
def scale(x, top, vals, capped):
    g = line(x, 300, x+290, 300, INK, 2)
    for v in range(0, top+1, 2): g += line(x-6, 300-19*v, x, 300-19*v, INK, 1.5)+text(x-12, 305-19*v, v, 14, INK, 'end')
    g += line(x, 300, x, 300-19*top, INK, 2)
    for i, v in enumerate(vals):
        g += rect(x+24+88*i, 300-19*v, 56, 19*v, '#ffcf5a' if capped else '#b9cbe8', f'stroke="{INK}" stroke-width="1.5"')+text(x+52+88*i, 292, v, 20)
    return g


b = [scale(60, 10, (6, 10, 3), True), scale(440, 14, (6, 13, 6), False)]
b += [line(60, 110, 350, 110, WOOD, 7), rect(172, 53, 56, 57, 'none', f'stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 5"'), text(200, 88, 3, 20, RED)]
for x in (60, 440): b += [text(x+96, 326, '+ 7', 19), text(x+184, 326, '− 7', 19)]
save('3-paper.svg', 760, 344, b, 'Two charts with three bars each: on the left 6, 10 and 3 under a wooden bar at ten, with a dashed box of 3 above it; on the right 6, 13 and 6')

# ---- 4: the steps of the loudness
b = [line(40, 60, 620, 60, WOOD, 8)]
for i in range(8): b.append(line(40, 60+26*i, 46, 60+26*i, INK, 1.5))
x, lev = 70, 3                                      # steps below the top
pts = [(x, lev)]
for _ in range(5): x += 40; lev = max(0, lev-1); pts.append((x, lev))
for _ in range(5): x += 40; lev += 1; pts.append((x, lev))
for (x1, l1), (x2, l2) in zip(pts, pts[1:], strict=False):
    if l1 == l2: b.append(line(x1, 70, x2, 70, RED, 4, 'stroke-dasharray="4 7"'))
    else: b.append(line(x1, 70+26*l1, x2, 70+26*l1, BLUE, 4)+line(x2, 70+26*l1, x2, 70+26*l2, BLUE, 4))
b += [disc(70, 148, 8, GREEN, f'stroke="{INK}"'), disc(470, 200, 8, RED, f'stroke="{INK}"'), line(80, 148, 600, 148, GREEN, 1.6, 'stroke-dasharray="3 6"'), arrow(540, 152, 540, 198, INK, 2.5, 11), line(480, 200, 600, 200, RED, 1.6, 'stroke-dasharray="3 6"'), text(566, 182, 2, 22)]
save('4-steps.svg', 650, 226, b, 'A staircase goes up three steps to a wooden ceiling, runs along it for two dashed steps and comes down five steps; it ends two steps lower than it began')

# ---- the play, standing still
b = [rect(0, 0, 420, 250, '#fffdf7')]
for i, n in enumerate((6, 7, 10)):
    x = 70+140*i
    b += [rect(x-26, 40, 52, 160, '#f0e9d8', f'stroke="{INK}"'), rect(x-26, 200-16*n, 52, 16*n, '#ffcf5a', f'stroke="{INK}"'), text(x, 226, n, 20)]
b += [text(140, 130, '+', 34), text(280, 130, '=', 34), line(320, 40, 380, 40, WOOD, 7), text(350, 24, '?', 24, RED)]
save('play-still.svg', 420, 250, b, 'Three lamps as columns: six and seven make ten, with a question mark over the last one')
