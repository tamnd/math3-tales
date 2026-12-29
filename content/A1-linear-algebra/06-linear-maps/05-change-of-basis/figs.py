"""The pictures of A1 6.5: the workshop, one pin in two grids, the long way round, the parcel, and the crosswise ruler."""
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save, text

STONE, JOINT, WALL, BRASS, SHADE = '#f4f0e4', '#d9d2bf', '#e3dcc9', '#b98d3c', '#55524b'


def path(pts, c, o=1.0, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" opacity="{o}" {extra}/>'


def body(n=20):
    """The shadow of Oliver as flat pieces, in steps: feet at (0, 0), head up to (0, 3), the raised hand at (1, 2)."""
    head = [(.34*cos(2*pi*k/n), 2.64+.36*sin(2*pi*k/n)) for k in range(n)]
    return [head, [(-.09, 2.05), (.09, 2.05), (.09, 2.4), (-.09, 2.4)], [(-.36, 2.12), (.36, 2.12), (.3, .95), (-.3, .95)],
            [(-.29, 1.0), (-.03, 1.0), (-.06, 0), (-.27, 0)], [(.03, 1.0), (.29, 1.0), (.27, 0), (.06, 0)],
            [(.25, 2.12), (.3, 1.88), (1.0, 1.92), (1.0, 2.08)], [(-.36, 2.12), (-.2, 2.0), (-.44, 1.1), (-.58, 1.14)]]


def shade(to, f=lambda x, y: (x, y), c=SHADE, o=.8, extra=''):
    """The shadow after the gate f, drawn with the view to, which takes steps to places in the picture."""
    d = ' '.join('M'+' L'.join('{:.1f} {:.1f}'.format(*to(*f(*p))) for p in part)+' Z' for part in body())
    return f'<path d="{d}" fill="{c}" opacity="{o}" {extra}/>'


def nail(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" fill="{c}" {extra}/>'


def plate(x, y, rows, cw=30, ch=30, size=20):
    """A brass plate with numbers. Its top left corner is at (x, y)."""
    w, h = cw*len(rows[0])+16, ch*len(rows)+14
    return rect(x, y, w, h, '#e7cf97', f'rx="6" stroke="{BRASS}" stroke-width="3"')+''.join(text(x+8+cw*(j+.5), y+7+ch*(i+.5)+7, str(v), size, INK) for i, row in enumerate(rows) for j, v in enumerate(row))


def grown(x, y, s, look, coat, hair, trousers, arm, thin=1.0, bun=False):
    """A grown person with the feet at (x, y). look: 1 to the right, -1 to the left. arm: degrees below the level."""
    ax, ay = 34*cos(radians(arm)), 34*sin(radians(arm))
    g = f'<g transform="translate({x} {y}) scale({s*look*thin} {s})">'
    g += line(-7, -46, -7, -4, trousers, 10)+line(7, -46, 7, -4, trousers, 10)+line(-7, -2, -1, -2, INK, 7)+line(7, -2, 13, -2, INK, 7)
    g += f'<path d="M-16 -44 L-14 -92 Q0 -102 14 -92 L16 -44 Z" fill="{coat}"/>'+line(8, -86, 8+ax, -86+ay, INK, 11)+line(8, -86, 8+ax, -86+ay, coat, 9)+f'<circle cx="{8+ax:.1f}" cy="{-86+ay:.1f}" r="5.4" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="-113" r="16" fill="{SKIN}"/><path d="M-16 -110 Q-18 -132 0 -131 Q16 -131 15 -117 Q4 -124 -6 -119 Q-9 -110 -16 -110 Z" fill="{hair}"/>'
    if bun:
        g += f'<circle cx="-12" cy="-131" r="8" fill="{hair}"/>'
    return g+f'<circle cx="5" cy="-113" r="1.9" fill="{INK}"/><circle cx="12" cy="-113" r="1.9" fill="{INK}"/><path d="M4 -105 Q9 -102 13 -105" fill="none" stroke="{INK}" stroke-width="1.6"/></g>'


kester = lambda x, y, s, look=1, arm=20: grown(x, y, s*1.12, look, '#6b7f94', '#8d877a', '#4c4a55', arm, .8)
kora = lambda x, y, s, look=-1, arm=20: grown(x, y, s, look, '#a5485a', '#5b3a29', '#5d4a63', arm, 1, True)


def pin(x, y, c=RED):
    return line(x, y, x+7, y-20, '#6f6d66', 2.2)+f'<circle cx="{x+7}" cy="{y-22}" r="5" fill="{c}" stroke="{INK}" stroke-width="1"/>'


def straight(to, x0, x1, y0, y1, c=JOINT, w=1.2):
    return ''.join(line(*to(i, y0), *to(i, y1), c, w) for i in range(x0, x1+1))+''.join(line(*to(x0, j), *to(x1, j), c, w) for j in range(y0, y1+1))


def slanted(to, x0, x1, y0, y1, c, w=1.2):
    """The lines x + y = 2k and x - y = 2k inside a box."""
    g = ''
    for k in range(-20, 21):
        for up in (1, -1):
            pts = sorted({(x, y) for x in (x0, x1) for y in [up*(x-2*k)] if y0 <= y <= y1} | {(x, y) for y in (y0, y1) for x in [2*k+up*y] if x0 <= x <= x1})
            if len(pts) >= 2:
                g += line(*to(*pts[0]), *to(*pts[-1]), c, w)
    return g


if __name__ == '__main__':
    # ---- 1: the workshop
    W, H = 760, 420
    b = [rect(0, 0, W, H, WALL), rect(0, 300, W, 120, STONE), line(0, 300, W, 300, SOFT, 1.6)]+[line(x, 300, 380+(x-380)*1.7, H, JOINT, 1.3) for x in range(-20, 800, 60)]
    b += [line(380, 0, 380, 420, '#fff', 7), line(380, 0, 380, 420, '#d9d2bf', 1.4, 'stroke-dasharray="9 5"')]
    b += [rect(40, 150, 14, 180, WOOD), rect(186, 150, 14, 180, WOOD), rect(30, 142, 180, 14, WOOD), rect(34, 246, 172, 12, WOOD), rect(56, 158, 128, 90, '#fff8e4', f'stroke="{SOFT}"')]
    b += [line(62+8*i, 158, 62+8*i, 248, '#6b7f94', 1.3) for i in range(16)]+[line(58, 238-6*j, 182, 238-6*j, '#b98b5e', 3) for j in range(6)]
    b += [rect(334, 146, 92, 178, '#fbf5df', f'rx="6" stroke="{BRASS}" stroke-width="11"'), f'<path d="M334 262 C350 240 410 270 426 250 L426 306 C400 300 360 318 334 304 Z" fill="#d8e2ee" stroke="{SOFT}"/>']
    b += [plate(238, 160, ((2, 1), (1, 2))), plate(446, 160, ((3, 0), (0, 1)))]
    b += [f'<path d="M532 226 H730 L752 330 H506 Z" fill="#e9dcc0" stroke="{INK}" stroke-width="1.6"/>', rect(506, 330, 246, 12, WOOD, f'stroke="{INK}"')]+[rect(x, 342, 12, 56, WOOD, f'stroke="{INK}"') for x in (518, 728)]
    s = lambda x, y: (546+33*x-2*y, 318-24*y)
    b += [shade(s, lambda x, y: (x+y, y) if y >= 0 else (x, y), '#3f4254', .8)]
    b += [pin(*s(*q)) for q in ((-.25, .1), (1, 1.9), (2.3, 3.5), (3.7, 3.7), (3.4, 2.6), (2.5, 1.4), (1.2, .1), (4.1, 2.2))]
    b += [kester(214, 398, 1.25, 1, 26), kora(486, 414, 1.25, 1, 30), person('oliver', 306, 408, 1.1, 1, 24), person('alice', 420, 412, 1.05, -1, 12)]
    save('1-workshop.svg', W, H, b, 'A workshop with a chalk line down the middle. On the left the weaver at a loom, on the right the dressmaker at a table on which the shadow of Oliver is pinned down. On the line stands a gate. The left plate is 2 1 over 1 2 and the right plate is 3 0 over 0 1')

    # ---- 2: one pin
    W, H, K = 760, 330, 56
    b = [rect(0, 0, W, H, PAPER)]
    left, right = (lambda x, y: (90+K*x, 200-K*y)), (lambda x, y: (460+K*x, 200-K*y))
    for to, n in ((left, 0), (right, 1)):
        x0, y1 = to(-1, 3)
        b += [rect(x0, y1, 5*K, 5*K, '#e8eef5', f'stroke="{SOFT}" stroke-width="1.6"')]
        b += [straight(to, -1, 4, -2, 3, '#a9b8c9', 1.4) if n == 0 else slanted(to, -1, 4, -2, 3, '#c78a96', 1.4)]
    b += [arrow(*left(i, 0), *left(i+1, 0), BLUE, 4, 12) for i in range(3)]+[arrow(*left(3, 0), *left(3, 1), GREEN, 4, 12)]
    b += [arrow(*right(i, i), *right(i+1, i+1), BLUE, 4, 12) for i in range(2)]+[arrow(*right(2, 2), *right(3, 1), GREEN, 4, 12)]
    b += [text(left(1.5, 0)[0], left(0, -.45)[1], '3', 24, BLUE), text(*left(3.35, .4), '1', 24, GREEN), text(*right(.7, 1.25), '2', 24, BLUE), text(*right(2.75, 1.75), '1', 24, GREEN)]
    b += [nail(*left(0, 0)), nail(*right(0, 0)), pin(*left(3, 1)), pin(*right(3, 1))]
    save('2-one-pin.svg', W, H, b, 'The same pin in the same piece of cloth. On the left it is reached on straight squares, three to the right and one up. On the right it is reached on slanted squares, two up the slope and one down')

    # ---- 3: the long way round
    W, H = 760, 380
    b = [rect(0, 0, W, H, PAPER), rect(0, 0, W, 176, '#e8eef5'), rect(0, 176, W, 204, '#f6e7ea'), line(0, 176, W, 176, '#fff', 7), line(0, 176, W, 176, '#d9d2bf', 1.4, 'stroke-dasharray="9 5"')]
    b += [rect(x-54, y-28, 108, 56, '#fffdf7', f'rx="12" stroke="{c}" stroke-width="3"')+text(x, y+9, t, 26, INK) for x, y, t, c in ((150, 82, '3, 1', '#6b7f94'), (610, 82, '7, 5', '#6b7f94'), (150, 290, '2, 1', '#a5485a'), (610, 290, '6, 1', '#a5485a'))]
    b += [arrow(150, 258, 150, 114, INK, 3.4, 13), arrow(208, 82, 548, 82, INK, 3.4, 13), arrow(610, 114, 610, 258, INK, 3.4, 13), arrow(208, 290, 548, 290, INK, 3.4, 13)]
    b += [plate(341, 45, ((2, 1), (1, 2))), plate(341, 253, ((3, 0), (0, 1))), plate(166, 140, ((1, 1), (1, '−1'))), plate(504, 140, (('½', '½'), ('½', '−½')), 36, 30, 18)]
    b += [kester(54, 168, .95, 1, 24), kora(54, 366, .95, 1, 10), kester(706, 168, .95, -1, 24), kora(706, 366, .95, -1, 10)]
    save('3-round.svg', W, H, b, 'A square of four stations. At the bottom the dressmaker has 2, 1. An arrow with the dictionary leads up to 3, 1 with the weaver. His plate leads across to 7, 5. The dictionary back leads down to 6, 1. Along the bottom her own plate leads from 2, 1 to 6, 1 at once')

    # ---- 4: the parcel
    W, H = 760, 380
    b = [rect(0, 0, W, H, WALL), rect(0, 280, W, 100, STONE), line(0, 280, W, 280, SOFT, 1.6)]+[line(x, 280, 380+(x-380)*1.7, H, JOINT, 1.3) for x in range(-20, 800, 60)]
    b += [line(262, 0, 262, 316, '#fff', 7), line(262, 0, 262, 316, '#d9d2bf', 1.4, 'stroke-dasharray="9 5"')]
    b += [rect(20, 40, 150, 100, '#fff8e4', f'stroke="{SOFT}" stroke-width="1.6"')]+[line(28+9*i, 40, 28+9*i, 140, '#c9d4e0', 1) for i in range(16)]+[line(20, 50+9*i, 170, 50+9*i, '#c9d4e0', 1) for i in range(11)]
    b += [f'<path d="M{x-6} {y-6} l12 12 M{x+6} {y-6} l-12 12" stroke="{RED}" stroke-width="3"/>' for x, y in ((109, 59), (127, 59))]+[nail(55, 113)]
    b += [kester(200, 362, 1.4, 1, 6), kora(328, 362, 1.4, -1, 6)]
    b += ['<g transform="translate(-62 0)">']
    b += [rect(470, 262, 84, 12, WOOD, f'stroke="{INK}"'), rect(478, 274, 8, 84, WOOD), rect(538, 274, 8, 84, WOOD), f'<path d="M484 262 Q484 232 512 232 Q540 232 540 262 Z" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>']+[line(490+5*i, 240-4*(i % 3), 488+5.6*i, 224-5*(i % 3), '#6f6d66', 1.8)+f'<circle cx="{488+5.6*i:.1f}" cy="{222-5*(i % 3)}" r="3.2" fill="{(BLUE, "#fff", BRASS)[i % 3]}" stroke="{INK}" stroke-width=".8"/>' for i in range(9)]
    b += ['</g>']
    b += [person('oliver', 556, 366, 1.45, 1, 10), person('alice', 700, 366, 1.35, -1, 34)]
    b += [f'<g transform="translate(-60 0) rotate(-14 634 290)">{rect(570, 278, 132, 26, "#3f4254", f"""rx="13" stroke="{INK}" stroke-width="1.4" """)}<circle cx="689" cy="291" r="9" fill="none" stroke="#8f98b5" stroke-width="1.6"/><circle cx="689" cy="291" r="4" fill="none" stroke="#8f98b5" stroke-width="1.6"/>{line(606, 278, 606, 304, "#fff", 2.4)}{line(652, 278, 652, 304, "#fff", 2.4)}</g>']
    save('4-parcel.svg', W, H, b, 'Kester and Kora shake hands over the chalk line. On the wall is a cloth with two small crosses. Beside a cushion full of pins Oliver holds a dark roll that is tied with a thread, and Alice looks on')

    # ---- 5: the crosswise ruler and the handkerchief
    W, H, K = 760, 300, 34
    b = [rect(0, 0, W, H, PAPER)]
    to = lambda x, y: (100+K*x, 180-K*y)
    b += [rect(*to(-2, 4), 9*K, 7*K, '#fff', f'stroke="{SOFT}"'), straight(to, -2, 7, -3, 4, '#a9b8c9', 1.3)]
    b += [rect(*to(-1, 5), 8*K, 7*K, '#f3e6c4', f'stroke="{WOOD}" stroke-width="1.4" opacity=".55"'), slanted(to, -1, 7, -2, 5, '#a5485a', 1.7), nail(*to(0, 0)), pin(*to(3, 1)), pin(*to(5, 3), BLUE), pin(*to(2, -2), GREEN)]
    cloth = lambda cx, cy, u, v: f'<path d="M{cx} {cy} m{-u[0]-v[0]} {-u[1]-v[1]} l{2*u[0]} {2*u[1]} l{2*v[0]} {2*v[1]} l{-2*u[0]} {-2*u[1]} Z" fill="#e8eef5" stroke="{INK}" stroke-width="1.6"/>'+''.join(line(cx+u[0]*t-v[0], cy+u[1]*t-v[1], cx+u[0]*t+v[0], cy+u[1]*t+v[1], '#8fa3b8', 1.2)+line(cx+v[0]*t-u[0], cy+v[1]*t-u[1], cx+v[0]*t+u[0], cy+v[1]*t+u[1], '#8fa3b8', 1.2) for t in (-.75, -.5, -.25, 0, .25, .5, .75))
    b += [cloth(560, 76, (46, 0), (0, 46)), arrow(504, 76, 462, 76, RED, 3.4, 11), arrow(616, 76, 658, 76, RED, 3.4, 11)]
    b += [cloth(560, 218, (47, 22), (47, -22)), arrow(456, 218, 416, 218, RED, 3.4, 11), arrow(664, 218, 704, 218, RED, 3.4, 11)]
    save('5-paper.svg', W, H, b, 'On the left a transparent sheet with slanted squares lies on a sheet with straight squares, and three pins go through corners of both. On the right a handkerchief that is pulled along its threads and keeps its shape, and below one that is pulled across and gets long and narrow')

    # ---- the play
    b = [rect(0, 0, 460, 292, PAPER), rect(14, 14, 250, 264, '#e8eef5', f'stroke="{SOFT}"')]
    to = lambda x, y: (62+25*x, 176-25*y)
    b += [straight(to, -1, 8, -4, 6, '#c5d0dc', 1.1), arrow(*to(0, 0), *to(1, 1), RED, 3.4, 10), arrow(*to(0, 0), *to(1, -1), RED, 3.4, 10), nail(*to(0, 0)), pin(*to(3, 1), BLUE), pin(*to(7, 5), RED), arrow(*to(3.3, 1.4), *to(6.6, 4.6), SOFT, 2, 9)]
    b += [rect(292, 24+66*i, 148, 50, '#fffdf7', f'rx="8" stroke="{BRASS}" stroke-width="2.4"')+text(366, 58+66*i, '?', 24, INK) for i in range(3)]+[text(366, 256, '6, 1', 24, RED)]
    save('play-still.svg', 460, 292, b, 'A piece of cloth with one pin before the gate and one after it, two slanted arrows at the nought, and three empty cards one below the other')
