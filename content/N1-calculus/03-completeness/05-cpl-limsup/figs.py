"""The pictures of N1 3.5: the kitchen over the lock, the two stairs, the two halves of the fork, and the play on paper."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, cat, line, person, save, text

SNOW, STONE, JOINT, BRASS, SKY, WATER, SKIN = '#eef1f4', '#b9b4a8', '#9d978a', '#d3a637', '#cbd6df', '#8fb3cf', '#f0cba8'
KOLUMM = ('edmund', dict(h=140, coat='#5b6b52', hair='#8c8881'))


def mark(n):
    return 3 + (-1)**n*(1+1/n)


def high(n):
    return max(mark(n), mark(n+1))


def low(n):
    return min(mark(n), mark(n+1))


def wall(x, y, w, h, rows=3, step=46):
    c = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>']
    for r in range(rows):
        yy = y+h*r/rows
        if r: c += [line(x, yy, x+w, yy, JOINT, 1.4)]
        i = step*(.5 if r % 2 else 1)
        while i < w-2:
            c += [line(x+i, yy, x+i, yy+h/rows, JOINT, 1.4)]
            i += step
    return c


# 1: the kitchen over lock eleven, 32 dots for one metre
W, H = 640, 450
Y = lambda v: 420-32*v
FLOOR = Y(8.3)
wy, mid = Y(4.5), 330
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect x="96" y="6" width="468" height="{FLOOR-6:.1f}" fill="#efe3c6" stroke="{INK}" stroke-width="2"/>']
body += wall(0, FLOOR+8, 96, H-FLOOR-8, 7, 60)+wall(564, FLOOR+8, 76, H-FLOOR-8, 7, 60)+[f'<rect x="0" y="420" width="{W}" height="30" fill="{JOINT}"/>']
body += [f'<rect x="96" y="{wy}" width="468" height="{420-wy}" fill="{WATER}"/>', line(96, wy, 564, wy, BLUE, 3)]
body += [f'<path d="M170 {wy-34} H510 L484 {wy+59} H196 Z" fill="#7a3b2e" stroke="{INK}" stroke-width="2.4"/>', f'<rect x="216" y="{wy-76}" width="84" height="42" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
body += [f'<rect x="{x}" y="{wy-64}" width="18" height="18" fill="{BRASS}" stroke="{INK}"/>' for x in (228, 266)]
body += [f'<rect x="96" y="{FLOOR:.1f}" width="468" height="9" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>']
top = Y(8.7)
body += [f'<rect x="{mid-19}" y="{top}" width="38" height="{wy-34-top}" fill="{INK}"/>', f'<rect x="{mid-19}" y="{top+32}" width="38" height="16" fill="{RED}"/>', f'<path d="M{mid} {top-6} q-16 -14 2 -26 q18 -10 4 -30" fill="none" stroke="#9a9a9a" stroke-width="6" stroke-linecap="round"/>']
body += [f'<path d="M{mid-46} {FLOOR-1:.1f} L{mid-22} {FLOOR-9:.1f} M{mid+46} {FLOOR-1:.1f} L{mid+22} {FLOOR-9:.1f}" stroke="{WOOD}" stroke-width="7"/>']
body += [f'<rect x="488" y="{FLOOR-56:.1f}" width="66" height="56" fill="#55585c" stroke="{INK}" stroke-width="2"/>', f'<rect x="502" y="{FLOOR-38:.1f}" width="26" height="22" fill="{GOLD}" stroke="{INK}"/>', f'<path d="M496 {FLOOR-88:.1f} H546 L542 {FLOOR-57:.1f} H500 Z" fill="{RED}" stroke="{INK}" stroke-width="2"/>', f'<path d="M512 {FLOOR-96:.1f} q-6 -8 2 -14 M528 {FLOOR-96:.1f} q-6 -8 2 -14" fill="none" stroke="#9a9a9a" stroke-width="3"/>']
body += [person(KOLUMM, 418, FLOOR, .86, -1, 70), person('alice', 236, FLOOR, .86, 1, 10), person('oliver', 158, FLOOR, .86, 1, 40)]
body += [line(72, 420, 72, FLOOR, INK, 2)]+[line(66 if v % 2 else 60, Y(v), 78, Y(v), INK, 2) for v in range(9)]+[text(46, Y(v)+6, str(v), 18) for v in (0, 2, 4, 6, 8)]
save('1-kitchen.svg', W, H, body, 'A cut through lock eleven. The ship floats on the water, and her funnel comes up through the floor of the kitchen, where Kolumm, Alice and Oliver stand')

# 2: the jumping water and the two stairs
W, H = 640, 330
X, Y = (lambda n: 66+(n-1)*31), (lambda v: 290-(v-.6)*64)
body = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>', line(46, 290, 625, 290, INK, 1.6), line(46, 290, 46, 14, INK, 1.6)]
for v in (1, 2, 3, 4): body += [line(40, Y(v), 46, Y(v), INK, 1.6), text(28, Y(v)+6, str(v), 18)]
body += [line(46, Y(v), 625, Y(v), '#a8a08c', 2, 'stroke-dasharray="7 6"') for v in (2, 4)]
body += ['<path d="M'+' L'.join(f'{X(n)} {Y(mark(n)):.1f}' for n in range(1, 19))+f'" fill="none" stroke="{BLUE}" stroke-width="1.4" opacity=".6"/>']
stairs = []
for f, c in ((high, RED), (low, GREEN)):
    d = f'M{X(1)} {Y(f(1)):.1f}'
    for n in range(2, 19): d += f' H{X(n)-10} V{Y(f(n)):.1f}'
    stairs += [f'<path d="{d} H625" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>']
body += stairs+[f'<circle cx="{X(n)}" cy="{Y(mark(n)):.1f}" r="4.8" fill="{BLUE}"/>' for n in range(1, 19)]
body += [text(X(n), 312, str(n), 16) for n in (1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 18)]
save('2-stairs.svg', W, H, body, 'Blue points jump between about two and about four. A red stair over them goes down towards four, and a green stair under them goes up towards two')

# 3: the two halves of the fork, 70 dots for one metre
W, H = 640, 460
Y = lambda v: 430-70*v
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect x="300" y="{Y(2)}" width="{W}" height="{H-Y(2)}" fill="{WATER}"/>', line(300, Y(2), W, Y(2), BLUE, 3)]
body += wall(0, 190, 180, 270, 6, 70)+wall(180, 282, 120, 178, 4, 70)+[f'<rect x="300" y="430" width="340" height="30" fill="{JOINT}"/>']
body += [line(420, 40, 420, 424, '#6d6f70', 7), f'<circle cx="420" cy="{Y(4)}" r="13" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="4 4"/>', f'<circle cx="420" cy="{Y(2)}" r="13" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/>']
body += [f'<path d="M456 {Y(3.75)} C484 {Y(3.3)} 484 {Y(2.7)} 456 {Y(2.25)} M456 {Y(2.45)} L454 {Y(2.22)} L470 {Y(2.32)}" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>']
for y, back in ((Y(4)-22, -1), (Y(2)+22, 1)):
    d = f'M{180 if back < 0 else 300} {y+back*16} H330 V{y} H444'
    body += [f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="15" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{BRASS}" stroke-width="11" stroke-linejoin="round"/>']
body += [person('alice', 122, 190, 1.15, 1, 24), person('oliver', 238, 282, 1.02, 1, -30), cat(40, 190, .8)]
body += [line(560, 430, 560, 60, INK, 2)]+[line(552, Y(v), 568, Y(v), INK, 2.4) for v in range(6)]+[text(588, Y(v)+7, str(v), 21) for v in range(6)]
save('3-halves.svg', W, H, body, 'Two separate brass prongs in the lock, one just above four metres where Alice stands and one just below two metres where Oliver stands. The knob on the rod jumps between them')

# the play on paper
W, H = 620, 260
X, Y = (lambda n: 34+(n-1)*36), (lambda v: 236-(v-.6)*52)
body = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']+[line(20, 24+i*24, 605, 24+i*24, '#e4dfd2', 1) for i in range(9)]
body += [line(X(5)-14, Y(high(5)), 605, Y(high(5)), RED, 4), line(X(5)-14, Y(low(5)), 605, Y(low(5)), GREEN, 4)]
body += [f'<circle cx="{X(n)}" cy="{Y(mark(n)):.1f}" r="5" fill="{BLUE}"/>' for n in range(1, 17)]+[text(X(n), 254, str(n), 16) for n in (1, 5, 8, 12, 16)]
body += [f'<path d="M-4 62 L52 66 C76 58 104 56 128 60 C142 62 142 78 128 79 L108 80 L148 82 C162 84 162 101 148 102 L110 102 L154 106 C166 109 165 125 153 126 L110 125 L146 130 C158 133 156 148 144 148 L100 146 C84 160 66 160 52 154 L-4 160 Z" fill="{SKIN}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>', f'<path d="M-4 52 H40 V168 H-4 Z" fill="#d9a41c" stroke="{INK}" stroke-width="2"/>']
save('play-still.svg', W, H, body, 'A hand lies over the first points of a row. One line runs along the highest and one along the lowest of the points that are left')
