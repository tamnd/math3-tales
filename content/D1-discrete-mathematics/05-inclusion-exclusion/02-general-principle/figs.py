"""The pictures of D1 5.2: the fifteen lists, the two clerks, and the pairs."""
from itertools import combinations

from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, arrow, line, person, save, text

WALL, FLOOR, CORN = '#efe4cc', '#c9a473', '#e3b21c'
COAT = dict(R='#6b5b4a', C='#4a6a78', K='#2b2a2e')
HUE = ('#5b9bc8', RED, '#7a5a3c', GOLD)
SIGN = ('M0 -8 C4 -2 6 1 6 3 A6 6 0 0 1 -6 3 C-6 1 -4 -2 0 -8 Z', 'M-7 -7 H7 V7 H4 L1.5 1 L-1 7 L-3.5 2 L-5 7 H-7 Z', 'M0 7 V-7 M0 2 L-6 -4 M0 2 L6 -4', 'M-6 -6 L8 0 L-6 6 Z')
PART = {(1, 0, 0): 30, (0, 1, 0): 20, (0, 0, 1): 10, (1, 1, 0): 40, (1, 0, 1): 12, (0, 1, 1): 8, (1, 1, 1): 20, (0, 0, 0): 20}
PECK = {(1, 0, 0): 3, (0, 1, 0): 3, (0, 0, 1): 2, (1, 1, 0): 10, (1, 0, 1): 4, (0, 1, 1): 2, (1, 1, 1): 8, (0, 0, 0): 4}
SIZE = {J: sum(PECK[p] if 3 in J else n for p, n in PART.items() if all(p[i] for i in J if i < 3)) for r in range(1, 5) for J in combinations(range(4), r)}


def pigeon(x, y, s=1.0, c='#8e99a8', look=1, legs=True):
    """A pigeon; (x, y) is the point between its feet."""
    g = (f'<path d="M-3 -9 L-5 0 H-1 M5 -9 L5 0 H9" fill="none" stroke="{RED}" stroke-width="2" stroke-linecap="round"/>' if legs else '')
    g += f'<path d="M-14 -18 L-36 -11 L-34 -5 L-12 -8 Z" fill="{c}" stroke="{INK}" stroke-width="1"/><path d="M-20 -14 C-14 -30 6 -32 13 -44 C20 -48 26 -42 24 -34 C22 -18 12 -6 -4 -7 C-12 -7 -18 -9 -20 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
    g += f'<path d="M-24 -12 C-14 -25 0 -25 6 -20 C2 -11 -10 -9 -24 -12 Z" fill="#fff" opacity=".38"/><path d="M12 -36 C16 -30 21 -30 24 -33 C22 -24 18 -20 14 -18 C10 -24 10 -30 12 -36 Z" fill="#4d7c5a" opacity=".55"/><path d="M24 -41 L32 -38 L24 -36 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/><circle cx="19" cy="-41" r="1.9" fill="{INK}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def clerk(kind, x, y, s=1.0, look=1, arm=(32, -66)):
    """A clerk of the town hall, standing: 'R' is broad, 'C' is tall, and 'K' signs for the mayor."""
    h, w = dict(R=(120, 21), C=(144, 12), K=(128, 13))[kind]
    c, top, (ax, ay) = COAT[kind], -h+17, arm
    g = f'<path d="M-7 -20 V-3 H0 M7 -20 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-{w*.75:.0f} {top+22} H{w*.75:.0f} L{w} -18 H-{w} Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>'
    if kind == 'K': g += f'<path d="M2 {top+17} L10 {top+17} L6 {top+34} Z" fill="#fff"/><path d="M-13 {top+26} L12 -34" stroke="{GOLD}" stroke-width="4"/>'
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{c}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/><circle cx="0" cy="{top}" r="15" fill="{SKIN}"/>'
    g += {'R': f'<path d="M-15 {top+4} C-20 {top-14} -8 {top-18} -3 {top-16} C-8 {top-6} -8 {top} -15 {top+4} Z" fill="#8d8a86"/><path d="M6 {top+7} q8 -4 14 2 q-8 3 -14 -2" fill="#8d8a86"/>',
          'C': f'<path d="M-15 {top+5} C-20 {top-18} 10 {top-24} 15 {top-5} C4 {top-8} -6 {top-8} -15 {top+5} Z" fill="#8d4a2a"/><circle cx="-11" cy="{top-13}" r="8" fill="#8d4a2a"/>',
          'K': f'<path d="M-15 {top+5} C-19 {top-4} -16 {top-10} -9 {top-10} C-8 {top-4} -9 {top+2} -15 {top+5} Z" fill="#b9a27a"/><path d="M-9 {top-12} q8 -5 16 -1" fill="none" stroke="#b9a27a" stroke-width="2"/>'}[kind]
    g += f'<circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    if kind != 'R': g += f'<path d="M4 {top+6} q4 {3 if kind == "C" else 1} 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def toes(x, y, s=1.0, turn=0):
    """One footprint of a pigeon."""
    return f'<path transform="translate({x} {y}) rotate({turn}) scale({s})" d="M0 5 L0 -6 M0 0 L-5 -5 M0 0 L5 -5" fill="none" stroke="#7a5a3c" stroke-width="1.8" stroke-linecap="round"/>'


def envelope(x, y, s=1.0, wet=0, torn=0, feet=0, peck=0, corn=0, turn=0):
    """A closed envelope with its damages; (x, y) is its middle, and it is 60 wide and 38 high."""
    edge = 'M-30 -19 H30 V19 H12 L7 9 L1 19 L-4 12 L-9 19 H-30 Z' if torn else 'M-30 -19 H30 V19 H-30 Z'
    g = f'<path d="{edge}" fill="#fffaf0" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/><path d="M-30 -19 L0 3 L30 -19" fill="none" stroke="{INK}" stroke-width="1.1"/><circle cx="0" cy="2" r="4" fill="{RED}"/>'
    if wet: g += '<path d="M-29 18 V-8 C-22 -14 -12 -6 -14 2 C-6 6 -8 14 -10 18 Z" fill="#7fb2d6" opacity=".72"/><path d="M-20 25 c-4 6 4 6 0 0 M-26 29 c-4 6 4 6 0 0" fill="#7fb2d6" stroke="#7fb2d6"/>'
    if feet: g += toes(12, -9, .9, 60)+toes(19, 2, .9, 60)+toes(24, 11, .9, 75)
    g += f'<rect x="15" y="-16" width="12" height="13" fill="#cfe0c4" stroke="{INK}" stroke-width=".8"/>' if not feet else ''
    if peck: g += f'<path d="M30 -19 H21 L24 -15 L20 -12 L26 -10 L25 -5 L30 -6 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>'
    g += ''.join(f'<ellipse cx="{-24+i*8}" cy="-25" rx="3.4" ry="4.4" fill="{CORN}" stroke="{INK}" stroke-width=".8"/>' for i in range(corn))
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({s})">{g}</g>'


def mark(x, y, i, s=1.0):
    """The sign of one damage: 0 a drop, 1 a torn edge, 2 a foot, 3 a beak."""
    look = f'fill="none" stroke="{HUE[i]}" stroke-width="2.6" stroke-linecap="round"' if i == 2 else f'fill="{HUE[i]}"'
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({s})" d="{SIGN[i]}" {look}/>'


def marks(x, y, J, s=1.0):
    """The signs of a list, side by side; (x, y) is their middle."""
    return ''.join(mark(x+(k-(len(J)-1)/2)*21*s, y, i, s) for k, i in enumerate(J))


def sheet(x, y, J, w=112, h=74, n=None):
    """One list on the wall; (x, y) is the middle of its upper edge."""
    c = GREEN if len(J) % 2 else RED
    return f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/><circle cx="{x}" cy="{y+1}" r="3.5" fill="{c}"/>' + marks(x, y+24, J, 1.15) + (text(x, y+h-12, n, 25, c) if n is not None else '')


if __name__ == '__main__':
    # ---- 1: the wall
    b = [f'<rect width="800" height="500" fill="{WALL}"/>']
    for r in range(1, 5):
        row = [J for J in SIZE if len(J) == r]; y = 24+(r-1)*92; w = 118 if r == 3 else 104; gap = 124 if r == 3 else 110
        b += [line(20, y-6, 688, y-6, '#a07a4a', 2)] + [sheet(355+(k-(len(row)-1)/2)*gap, y, J, w, 76, SIZE[J]) for k, J in enumerate(row)]
        total = sum(SIZE[J] for J in row)
        b += [text(782, y+48, f'{"+" if r % 2 else "−"}{total}', 30, GREEN if r % 2 else RED, 'end')]
    b += [line(700, 392, 784, 392, INK, 2), text(782, 428, 144, 34, INK, 'end'), f'<rect y="480" width="800" height="20" fill="{FLOOR}"/>']
    b += [person('oliver', 60, 484, .92, 1, 60), clerk('C', 560, 486, .9, 1, (30, -96)), person('alice', 160, 484, .9, 1, 35), envelope(250, 462, .7, 1, 1, 1, 1)]
    save('2-wall.svg', 800, 500, b, 'Fifteen sheets hang on the wall in four rows: four, six, four and one. The rows add up to 276, 184, 60 and 8, with the signs plus, minus, plus, minus, and the sum is 144. Oliver, Alice and the column clerk stand below')

    # ---- 2: the two clerks and one letter
    b = [f'<rect width="800" height="330" fill="{WALL}"/><rect y="270" width="800" height="60" fill="{FLOOR}"/>']
    b += [clerk('R', 90, 304, 1.6, 1, (44, -58)), clerk('C', 710, 304, 1.6, -1, (44, -62))]
    b += [f'<path d="M150 214 q-14 40 -2 62 h40 q12 -22 -2 -62 Z" fill="#c9b28a" stroke="{INK}" stroke-width="1.4"/><ellipse cx="168" cy="214" rx="18" ry="6" fill="{CORN}" stroke="{INK}"/>']
    b += [envelope(400, 196, 3, 1, 1, 1, 1, 1)]
    b += [text(238, 66, '+8', 44, GREEN), text(562, 66, '−7', 44, RED), text(400, 66, '= 1', 44)]
    b += [arrow(238, 82, 296, 142, GREEN, 5, 16), arrow(504, 142, 562, 82, RED, 5, 16)]
    b += [pigeon(262, 312, .8, '#8e99a8', 1), pigeon(480, 312, .8, '#b8a99a', -1), pigeon(408, 318, .7, '#a9b1ba', 1)]
    save('2-clerks.svg', 800, 330, b, 'A letter that is wet, torn, walked on and pecked. The broad row clerk gives it eight grains of corn, the tall column clerk takes seven, and one is left. Pigeons wait below')

    # ---- 3: seven pairs and one alone
    b = [f'<rect width="800" height="400" fill="{WALL}"/>']
    plain = [J for J in SIZE if 0 not in J]
    for k, J in enumerate(plain):
        x, y = 104+(k % 4)*198, 22+k//4*188
        K = (0, *J)
        for M, dx in ((J, -40), (K, 40)):
            c = GREEN if len(M) % 2 else RED
            b += [f'<rect x="{x+dx-37}" y="{y+(8 if dx > 0 else 0)}" width="74" height="112" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>']
            b += [mark(x+dx+(-14 if n % 2 == 0 and n+1 < len(M) else 14 if n % 2 else 0), y+(8 if dx > 0 else 0)+22+n//2*28, i, 1.35) for n, i in enumerate(M)]
            b += [text(x+dx, y+(8 if dx > 0 else 0)+102, '+1' if len(M) % 2 else '−1', 22, c)]
        b += [text(x, y+148, '0', 24)]
    x, y = 104+3*198, 210
    b += [f'<rect x="{x-46}" y="{y}" width="92" height="120" fill="#ffe58a" stroke="{INK}" stroke-width="2.4"/>', mark(x, y+32, 0, 1.9), text(x, y+88, '+1', 36, GREEN), text(x, y+152, '1', 28)]
    save('2-pairs.svg', 800, 400, b, 'Seven pairs of sheets. In each pair the second sheet has the drop for wet and the first has not, one says plus 1 and the other minus 1. The sheet with nothing but the drop stands alone with plus 1')

    # ---- the play, before it starts
    b = []
    for k, J in enumerate(J for J in SIZE if 3 not in J):
        x, y = 74+(k % 3)*135, 10+k//3*84
        b += [sheet(x, y, J, 122, 74, '+1' if len(J) % 2 else '−1')]
    save('play-still.svg', 418, 262, b, 'Seven sheets for a letter that is wet, torn and walked on: three sheets with one damage give a slip, three with two take one, and the sheet with all three gives one')
