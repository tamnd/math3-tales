"""The pictures of A1 3.5. The bridges are computed with the plates, once read across and once read downwards."""
from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

BRASS, WATER, STONE = '#d2ad55', '#9cc3d8', '#c7d3a8'
TURN, STRETCH = (0, -1, 1, 0), (2, 0, 0, 1)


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


def flip(m):
    """The mirror in the diagonal."""
    return m[0], m[2], m[1], m[3]


def table(x, y, rows, w=40, h=34, cs=None, fs=20, fill='#fff'):
    """A table of numbers; (x, y) is the corner at the upper left. cs gives a colour for each row and column."""
    b = [f'<rect x="{x}" y="{y}" width="{w*len(rows[0])}" height="{h*len(rows)}" rx="4" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>']
    for r, row in enumerate(rows):
        for c, n in enumerate(row): b.append(text(x+w*(c+.5), y+h*(r+.5)+fs*.34, str(n).replace('-', '−'), fs, cs(r, c) if cs else INK))
    return b


def plate(x, y, m, s=1.0, cs=None):
    """A brass plate; (x, y) is its middle."""
    return ''.join(table(round(x-33*s, 1), round(y-27*s, 1), (m[:2], m[2:]), round(33*s, 1), round(27*s, 1), cs, round(20*s, 1), BRASS))


BRIDGE = ((0, 0), (0, 4), (-.4, 4), (-.4, 0))


def bridge(ms, ox, oy, u):
    """The bridge after the machines ms, with its arrow."""
    def f(p):
        for m in ms: p = go(m, p)
        return p
    x, y = f((0, 4))
    return [shape([f(p) for p in BRIDGE], ox, oy, u, '#e2bd6b', INK, 1.8), arrow(ox, oy, ox+u*x, oy-u*y, RED, 3.4, 11)]


# ---- 1: the supper of Delia
b = ['<rect width="760" height="390" fill="#cfc8ba"/>']
for r in range(9):
    b.append(line(0, 32*r, 760, 32*r, '#b8b0a0', 1.6))
    b += [line(76*k+(38 if r % 2 else 0), 32*r, 76*k+(38 if r % 2 else 0), 32*r+32, '#b8b0a0', 1.6) for k in range(11)]
b += ['<rect y="288" width="760" height="102" fill="#8d8172"/>', f'<path d="M60 170 V80 q42 -56 84 0 V170 Z" fill="#e8b98a" stroke="{INK}" stroke-width="2"/>', line(102, 54, 102, 170, INK, 2), line(60, 112, 144, 112, INK, 2)]
b += [f'<circle cx="640" cy="72" r="34" fill="#fff" stroke="{INK}" stroke-width="3"/>', *(f'<circle cx="{x}" cy="{y}" r="2.2" fill="{INK}"/>' for x, y in ((640, 45), (667, 72), (640, 99), (613, 72))), line(640, 72, 665, 72, INK, 2.6), line(640, 72, 646, 86.4, INK, 4)]
b += [f'<rect x="40" y="262" width="580" height="18" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>', *(f'<rect x="{x}" y="280" width="18" height="90" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>' for x in (64, 578))]
gx = 276
b += [f'<path d="M66 226 L82 262 H{gx-8} L{gx} 226 Z" fill="{WATER}"/><path d="M60 218 L80 264 H{gx-6} L{gx} 226" fill="none" stroke="#5b6066" stroke-width="5" stroke-linejoin="round"/><path d="M70 234 q17 -7 34 0 t34 0 t34 0 t34 0 t34 0 t26 0" fill="none" stroke="#fff" stroke-width="2"/>']
b += [f'<rect x="{gx}" y="130" width="88" height="132" fill="{STONE}" stroke="{INK}" stroke-width="2"/>', *(f'<rect x="{gx+k}" y="112" width="20" height="20" fill="{STONE}" stroke="{INK}" stroke-width="2"/>' for k in (0, 34, 68)), f'<path d="M{gx+4} 262 V206 q40 -34 80 0 V262 Z" fill="#6b5a4a" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M500 216 H596 Q592 262 548 262 Q504 262 500 216 Z" fill="#fff" stroke="{INK}" stroke-width="2"/><ellipse cx="548" cy="216" rx="48" ry="10" fill="#d98a3a" stroke="{INK}" stroke-width="2"/>']
b += [f'<path d="M{gx} 226 L540 206 L541 217 L{gx} 238 Z" fill="#e2bd6b" stroke="{INK}" stroke-width="2"/>', *(line(gx+44*k, round(226-3.35*k, 1), gx+44*k, round(238-3.4*k, 1), '#8d6f2c', 1.6) for k in range(1, 6))]
b += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d98a3a" stroke="{INK}" stroke-width="1.2"/>' for x, y, r in ((520, 176, 6), (546, 158, 8), (574, 178, 5), (590, 154, 6), (504, 154, 4))]
b += [f'<circle cx="561" cy="134" r="11" fill="#f3ead2" stroke="{INK}" stroke-width="1.6"/><circle cx="561" cy="134" r="5.5" fill="none" stroke="{INK}" stroke-width="1.2"/>']
b += [person(('clara', dict(coat='#3f6b52', hair='#c8c2b6')), 676, 380, 1.4, -1, 42), line(626, 246, 604, 226, '#5b6066', 4)]
save('1-soup.svg', 760, 390, b, 'In the kitchen of the castle the model bridge has fallen inwards, through the gate and into the soup; Delia stands beside it with a spoon')

# ---- 2: one plate, two ways
b, u = [], 19
for side in (0, 1):
    ox = 110 if side == 0 else 340
    m = flip(TURN) if side else TURN
    c = (lambda r, c: (BLUE, GREEN)[c]) if side else (lambda r, c: (BLUE, GREEN)[r])
    b += [*paper(ox, 122, u, -5 if side == 0 else -1, 1 if side == 0 else 5, -1, 5), f'<g opacity=".35">{"".join(bridge([], ox, 122, u))}</g>', *bridge([m], ox, 122, u)]
    px = 224 if side == 0 else 504
    b.append(plate(px, 74, TURN, 1.35, c))
    for k in (0, 1):
        if side: b.append(arrow(px-22+44*k, 18, px-22+44*k, 34, (BLUE, GREEN)[k], 3.4, 10))
        else: b.append(arrow(px-68, 56+36*k, px-49, 56+36*k, (BLUE, GREEN)[k], 3.4, 10))
b += [line(293, 14, 293, 146, SOFT, 1.6)]
save('2-two-ways.svg', 566, 156, b, 'The same plate 0 −1 over 1 0 read along its rows turns the bridge to the left; read along its columns it turns the bridge to the right')

# ---- 3: the mirror on the diagonal
L = ((12, 8, 15), (10, 14, 9))
b = [*table(20, 34, L, 48, 40, lambda r, c: (BLUE, GREEN)[r], 23), arrow(178, 74, 226, 74, INK, 3.4, 11), *table(244, 14, tuple(zip(*L, strict=True)), 48, 40, lambda r, c: (BLUE, GREEN)[c], 23)]
for k, m in enumerate((TURN, STRETCH)):
    x = 424+212*k
    b += [plate(x, 74, m, 1.15, lambda r, c: INK if r == c else (RED if r < c else BLUE)), line(x-46, 37, x+46, 111, '#7fa9b8', 5), arrow(x+50, 74, x+68, 74, INK, 3, 9), plate(x+108, 74, flip(m), 1.15, lambda r, c: INK if r == c else (BLUE if r < c else RED))]
save('3-diagonal.svg', 796, 148, b, 'The table 12 8 15 over 10 14 9 becomes a table with three rows and two columns; a glass on the diagonal exchanges the numbers of the turner, and the stretcher stays the same')


# ---- 4: a line in front of the glass
def lying(x, y):
    return ''.join(table(x-33, y-14, ((0, 4),), 33, 28, lambda r, c: RED, 20))


def standing(x, y):
    return ''.join(table(x-16, y-27, ((0,), (4,)), 32, 27, lambda r, c: RED, 20))


b, u = [], 13
for r, order in enumerate(((STRETCH, TURN), (TURN, STRETCH))):
    oy = 66+112*r
    b += [plate(60, oy, STRETCH, 1), plate(142, oy, TURN, 1), standing(204, oy)]
    b += [lying(306, oy), plate(388, oy, flip(order[0]), 1), plate(470, oy, flip(order[1]), 1), arrow(514, oy, 540, oy, INK, 3, 9)]
    b += [*paper(666, oy+30, u, -9, 1, -1, 5), *bridge(order, 666, oy+30, u)]
b += [f'<rect x="240" y="16" width="9" height="212" rx="4" fill="#bcd6df" stroke="{INK}" stroke-width="1.4"/>', *(line(243, y, 247, y-10, '#fff', 2) for y in (50, 100, 150, 200))]
save('4-order.svg', 696, 244, b, 'Left of a mirror stand the stretcher, the turner and the arrow. Right of it the arrow lies in front; in the upper row the plates keep their order and the bridge is too short, in the lower row they have changed places and it reaches across')

# ---- 5: the table of Thomas
D = ((0, 3, 4, 7), (3, 0, 2, 4), (4, 2, 0, 3), (7, 4, 3, 0))


def place(k, x, y):
    """Four small signs: a fountain, a tree, a mill wheel, a castle."""
    if k == 0: return f'<path d="M{x-14} {y+12} H{x+14} L{x+10} {y+2} H{x-10} Z" fill="{WATER}" stroke="{INK}" stroke-width="1.4"/><path d="M{x} {y+2} V{y-8} M{x} {y-8} q-9 -5 -9 5 M{x} {y-8} q9 -5 9 5" fill="none" stroke="{BLUE}" stroke-width="2"/>'
    if k == 1: return f'<rect x="{x-2.5}" y="{y+3}" width="5" height="10" fill="{WOOD}"/><path d="M{x} {y-15} L{x+12} {y+5} H{x-12} Z" fill="{GREEN}" stroke="{INK}" stroke-width="1.3"/>'
    if k == 2: return f'<circle cx="{x}" cy="{y}" r="11" fill="none" stroke="{WOOD}" stroke-width="4"/>'+''.join(line(round(x-a, 1), round(y-c, 1), round(x+a, 1), round(y+c, 1), WOOD, 3) for a, c in ((15, 0), (0, 15), (10.6, 10.6), (10.6, -10.6)))
    return f'<path d="M{x-13} {y+13} V{y-12} H{x-7} V{y-7} H{x-3} V{y-12} H{x+3} V{y-7} H{x+7} V{y-12} H{x+13} V{y+13} Z" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/><path d="M{x-4} {y+13} v-8 q4 -5 8 0 v8 Z" fill="#6b5a4a"/>'


b = [f'<rect x="6" y="6" width="272" height="236" rx="6" fill="{PAPER}" stroke="{WOOD}" stroke-width="5"/>', *(place(k, 90+48*k, 32) for k in range(4)), *(place(k, 36, 74+42*k) for k in range(4))]
b += [*table(66, 53, D, 48, 42, lambda r, c: '#a39c8c' if r == c else (BLUE if r < c else GREEN), 23), line(66, 53, 258, 221, '#7fa9b8', 3)]
save('5-roads.svg', 284, 248, b, 'A table with four rows and four columns and small signs for the square, the wood, the mill and the castle; the numbers on both sides of the diagonal are the same')

# ---- the play, standing still
b = [plate(48, 40, STRETCH, 1), plate(128, 40, TURN, 1), standing(188, 40), line(16, 82, 372, 82, SOFT, 1.5), lying(49, 124), plate(128, 124, flip(STRETCH), 1), plate(208, 124, flip(TURN), 1)]
b += [*paper(348, 148, 13, -7, 1, -1, 4), *bridge((STRETCH, TURN), 348, 148, 13)]
save('play-still.svg', 376, 172, b, 'Above the two plates of the village with a standing arrow at the end, below the two plates for the castle with a lying arrow in front, and a bridge that is too short')
