"""The pictures of A1 3.4. The arrows, the houses and the F are computed with the plates of the three slides."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

BRASS, FLOOR, CLOTH = '#d2ad55', '#9b958a', '#7fa07a'
SWAP, TWICE, TURN = (0, 1, 1, 0), (2, 0, 0, 1), (0, -1, 1, 0)
LEFT, UP = (1, -1, 0, 1), (1, 0, 1, 1)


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


def plate(x, y, nums, s=1.0, cs=(INK,)*4):
    """A brass plate; (x, y) is its middle."""
    b = [f'<rect x="{x-33*s:.1f}" y="{y-26*s:.1f}" width="{66*s:.1f}" height="{52*s:.1f}" rx="3" fill="{BRASS}" stroke="{INK}" stroke-width="1.6"/>']
    return ''.join([*b, *(text(x+(-15+30*(i % 2))*s, y+(-4+22*(i//2))*s, str(n).replace('-', '−'), 20*s, cs[i]) for i, n in enumerate(nums))])


def machine(x, y, nums, s=1.0, c='#5f7f86'):
    """A machine of the shed; (x, y) is the middle of its foot."""
    b = [f'<g transform="translate({x} {y}) scale({s})">', f'<path d="M-46 0 L-42 -22 H42 L46 0 Z" fill="#4b4f55"/><rect x="-54" y="-92" width="108" height="72" rx="6" fill="{c}" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<rect x="-60" y="-64" width="12" height="26" rx="2" fill="{INK}"/><rect x="48" y="-64" width="12" height="26" rx="2" fill="{INK}"/>']
    b += [f'<circle cx="0" cy="-44" r="15" fill="#4b4f55"/><circle cx="0" cy="-44" r="5" fill="{BRASS}"/>', line(0, -44, 20, -26, BRASS, 5), f'<circle cx="21" cy="-25" r="5.5" fill="{RED}"/>']
    return ''.join([*b, plate(0, -120, nums), '</g>'])


def tool(x, y, nums, c, s=1.0):
    """A small brass tool with its plate; (x, y) is its middle."""
    b = [f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-17" width="80" height="34" rx="9" fill="{c}" stroke="{INK}" stroke-width="1.8"/><rect x="-44" y="-8" width="7" height="16" rx="2" fill="{INK}"/><rect x="37" y="-8" width="7" height="16" rx="2" fill="{INK}"/>']
    return ''.join([*b, plate(0, 0, nums, .52), '</g>'])


HOUSE = (((0, 0), (3, 0), (3, 2), (1.5, 3.2), (0, 2)), '#f1cf8a'), (((1.6, 0), (2.4, 0), (2.4, 1.4), (1.6, 1.4)), '#8a5a3a')


def house(ms, ox, oy, u, extra=''):
    def f(p):
        for m in ms: p = go(m, p)
        return p
    return [shape([f(p) for p in pts], ox, oy, u, c, INK, 1.8, extra) for pts, c in HOUSE]


# ---- 1: the shed on Thursday
b = ['<rect width="760" height="390" fill="#a9553f"/>']
for r in range(14):
    b.append(line(0, 20*r, 760, 20*r, '#8f4534', 1.4))
    b += [line(38*k+(19 if r % 2 else 0), 20*r, 38*k+(19 if r % 2 else 0), 20*r+20, '#8f4534', 1.4) for k in range(21)]
b += [f'<rect y="270" width="760" height="120" fill="{FLOOR}"/>', '<g transform="rotate(5 210 352)">', machine(132, 352, TURN, 1.6), '</g>', '<ellipse cx="80" cy="346" rx="20" ry="7" fill="#d9a25c" stroke="#3b3a36" stroke-width="1.6"/>']
b += [f'<rect x="372" y="262" width="300" height="16" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>', *(f'<rect x="{x}" y="278" width="15" height="90" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>' for x in (386, 643))]
b += [f'<path d="M408 172 L420 106 H640 L628 172 Z" fill="#c98f52" stroke="{INK}" stroke-width="1.8"/><path d="M424 162 L434 116 H628 L618 162 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>', *(line(440+3*k, 128+9*k, 606-14*k, 128+9*k, '#8a8578', 1.6) for k in range(3))]
b += [f'<rect x="408" y="172" width="220" height="90" fill="#c98f52" stroke="{INK}" stroke-width="1.8"/><rect x="418" y="180" width="200" height="74" fill="{CLOTH}" stroke="{INK}" stroke-width="1.2"/>']
b += [tool(466, 198, SWAP, '#e2c57a', .95), tool(466, 236, (1, 0, 3, 1), '#e2c57a', .95), tool(560, 198, TWICE, '#e2c57a', .95)]
b += [f'<rect x="536" y="220" width="48" height="30" fill="#fff" stroke="{INK}" stroke-width="1.4"/>', *(line(536, 220+5*k, 584, 220+5*k, SOFT, 1) for k in range(1, 6)), line(560, 217, 560, 253, RED, 2.4)]
b += [person('oliver', 268, 380, 1.25, -1, 14), person('alice', 344, 382, 1.25, 1, 34), person('abel', 712, 380, 1.18, -1, 26), cat(596, 106, .55)]
save('1-box.svg', 760, 390, b, 'The big turner stands crooked on a biscuit; on the bench is an open cigar box with three small brass tools and a pack of cards')

# ---- 2: the three tools and the arrow (2, 3)
b, u = [], 17
for k, (m, w) in enumerate(((SWAP, 5), (TWICE, 5), ((1, 0, 3, 1), 5))):
    ox, oy = 26+236*k, 190
    x, y = go(m, (2, 3))
    b += [*paper(ox, oy, u, 0, w, 0, 10), arrow(ox, oy, ox+2*u, oy-3*u, SOFT, 4, 11), arrow(ox, oy, ox+x*u, oy-y*u, (BLUE, GREEN, RED)[k], 4, 12), tool(ox+156, 74, m, '#e2c57a', 1.25)]
    b += [text(ox+136, 134, '2', 21, '#8a8578'), text(ox+136, 160, '3', 21, '#8a8578'), arrow(ox+148, 142, ox+172, 142, INK, 2.4, 8), text(ox+186, 134, x, 21, (BLUE, GREEN, RED)[k]), text(ox+186, 160, y, 21, (BLUE, GREEN, RED)[k])]
save('2-tools.svg', 716, 206, b, 'The grey arrow (2, 3) becomes (3, 2) in the first tool, (4, 3) in the second and (2, 9) in the third')


# ---- 3: the pack of cards
def pack(ox, oy, k, up):
    """Twenty-six cards with a house in ink on their edges. If up is true the cards stand like books."""
    b, t, n = [], 6, 26
    ink = [((40, 0), (40, 84)), ((40, 84), (78, 128)), ((78, 128), (116, 84)), ((116, 84), (116, 0)), ((66, 0), (66, 46)), ((66, 46), (90, 46)), ((90, 46), (90, 0))]
    for i in range(n):
        lo, hi = t*i, t*(i+1)
        if up: b.append(f'<rect x="{ox+lo:.1f}" y="{oy-156-k*lo:.1f}" width="{t}" height="156" fill="#fff" stroke="#8a8578" stroke-width="1"/>')
        else: b.append(f'<rect x="{ox-k*lo:.1f}" y="{oy-hi:.1f}" width="156" height="{t}" fill="#fff" stroke="#8a8578" stroke-width="1"/>')
        for (x1, y1), (x2, y2) in ink:
            v1, v2 = (x1, x2) if up else (y1, y2)
            if v1 == v2:
                if not lo <= v1 < hi: continue
                a, c = 0, 1
            else:
                a, c = sorted(((lo-v1)/(v2-v1), (hi-v1)/(v2-v1)))
                a, c = max(a, 0), min(c, 1)
                if a >= c: continue
            p, q = (x1+a*(x2-x1), y1+a*(y2-y1)), (x1+c*(x2-x1), y1+c*(y2-y1))
            dx, dy = (0, k*lo) if up else (-k*lo, 0)
            b.append(line(round(ox+p[0]+dx, 1), round(oy-p[1]-dy, 1), round(ox+q[0]+dx, 1), round(oy-q[1]-dy, 1), BLUE, 3))
    return b


b = [f'<rect y="246" width="800" height="26" fill="{WOOD}"/>', line(0, 246, 800, 246, INK, 1.6)]
b += [*pack(30, 246, 0, False), arrow(196, 150, 236, 150, INK, 3, 10), *pack(320, 246, .55, False), arrow(322, 74, 262, 74, RED, 4, 13)]
b += [*pack(590, 246, .55, True), arrow(766, 246, 766, 176, RED, 4, 13)]
save('3-cards.svg', 800, 272, b, 'A pack of cards with a small house in ink on its edges; pushed at the top, the house leans to the left; a standing pack is pushed, and the house leans upwards')

# ---- 4: lean, lean, lean
b, u, ms = [], 19, []
for k, ox in enumerate((36, 288, 540, 792)):
    if k:
        ms.append((LEFT, UP, LEFT)[k-1])
        b += [tool(ox-138, 78, ms[-1], '#e2c57a', .84), arrow(ox-162, 112, ox-114, 112, INK, 3, 10)]
    b += [*paper(ox, 118, u, -1 if k == 0 else -5, 4, -1, 5), *house(ms, ox, 118, u, 'fill-opacity=".75"')]
    for p, c in (((4, 0), BLUE), ((0, 4), RED)):
        for m in ms: p = go(m, p)
        b.append(arrow(ox, 118, ox+u*p[0], 118-u*p[1], c, 4, 12))
save('4-lean.svg', 884, 152, b, 'A house with a red and a blue arrow leans to the left, then upwards, then to the left again; in the end it has made a quarter turn')

# ---- 5: the F out of squares
F, b, u, ms = [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 4), (2, 4), (1, 2)], [], 20, []
for k in range(4):
    ox, oy = (24, 236, 420, 628)[k], 132
    if k: ms.append((LEFT, UP, LEFT)[k-1])
    x0, x1 = ((0, 4), (-5, 2), (-5, 2), (-5, 2))[k]
    b += [f'<rect x="{ox+u*x0}" y="{oy-u*5}" width="{u*(x1-x0)}" height="{u*6}" fill="#fff" stroke="{SOFT}"/>', *(line(ox+u*x, oy-u*5, ox+u*x, oy+u, '#ddd8cb', 1) for x in range(x0, x1+1)), *(line(ox+u*x0, oy-u*y, ox+u*x1, oy-u*y, '#ddd8cb', 1) for y in range(-1, 6))]
    for c in F:
        for m in ms: c = go(m, c)
        b.append(f'<rect x="{ox+u*c[0]}" y="{oy-u*(c[1]+1)}" width="{u}" height="{u}" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(f'<circle cx="{ox+u/2}" cy="{oy-u/2}" r="4" fill="{RED}"/>')
save('5-squares.svg', 690, 176, b, 'An F out of eight squares; its rows slide to the left, its columns slide up and down, its rows slide to the left again, and the F lies on its back')

# ---- the play, standing still
b = [*paper(100, 112, 24, -4, 4, -2, 4), *house([LEFT], 100, 112, 24, 'fill-opacity=".6"'), shape([go(TURN, p) for p in HOUSE[0][0]], 100, 112, 24, 'none', RED, 2.4, 'stroke-dasharray="6 5"')]
b += [f'<g>{line(224, y, 330, y, SOFT, 6)}<circle cx="{x}" cy="{y}" r="9" fill="{BLUE}"/></g>' for x, y in ((250, 50), (277, 90), (277, 130))]
save('play-still.svg', 350, 172, b, 'A golden house that leans to the left over the dashed outline of a house on its back, and three sliders')
