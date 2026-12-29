"""The pictures of A1 2.7: the contest on the square, the work as piles of sheets, the table before and after the scissors, the two flat lines, and the way of the draught."""
from math import cos, pi, sin
from random import Random

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

WALL, FLOOR, STONE = '#efe2c8', '#a98a63', '#d9d2c0'
PERCY = ('dealer', dict(coat='#6b7280', hair='#4b5563', h=146))
IVO = ('edmund', dict(coat='#4d7c5a', hair='#3a2a20', h=138))
ELEANOR = ('nell', dict(coat='#8a3b52', hair='#3b2a26'))


def donkey(x, y, s=1.0):
    """Madam on her feet, looking to the left."""
    c, d = '#9a948c', '#6f6a64'
    g = f'<g transform="translate({x} {y}) scale({-s} {s})">'+''.join(f'<path d="M{a} -36 V0" stroke="{d}" stroke-width="8" stroke-linecap="round"/>' for a in (-26, -14, 22, 34))
    g += f'<path d="M-36 -62 C-10 -70 14 -66 34 -66 L62 -100 L74 -84 L46 -36 C20 -26 -14 -28 -36 -34 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/><path d="M-37 -56 q-14 12 -10 30" fill="none" stroke="{d}" stroke-width="4"/>'
    g += f'<path d="M56 -102 L52 -140 L66 -110 Z M68 -108 L74 -142 L80 -104 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M52 -100 C58 -118 80 -116 86 -102 L104 -78 C102 -66 88 -66 80 -74 C66 -78 54 -84 52 -100 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
    return g+f'<path d="M70 -99 h9" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/><circle cx="97" cy="-79" r="1.8" fill="{INK}"/></g>'


def crate(x, y, s=26):
    return f'<rect x="{x}" y="{y-s}" width="{s+6}" height="{s}" fill="#c89a62" stroke="{INK}" stroke-width="1.2"/>'+line(x, y-s/2, x+s+6, y-s/2, '#7c5d38', 1.3)+f'<rect x="{x+s*.35:.1f}" y="{y-s*.8:.1f}" width="{s*.5:.1f}" height="{s*.35:.1f}" fill="#fffdf4" stroke="{INK}" stroke-width=".7"/>'


def table(x, y, w):
    return f'<rect x="{x}" y="{y}" width="{w}" height="10" fill="#8a5a34" stroke="{INK}"/>'+line(x+12, y+10, x+8, y+66, '#8a5a34', 7)+line(x+w-12, y+10, x+w-8, y+66, '#8a5a34', 7)


def sheet(x, y, a, w=44, h=9, lines=2):
    return f'<g transform="rotate({a} {x} {y})"><rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" fill="#fffdf4" stroke="{INK}"/>'+''.join(line(x-w/2+5, y-h+3+3*i, x+w/2-6, y-h+3+3*i, SOFT, 1.4) for i in range(lines))+'</g>'


# ---- 1: the contest
b = ['<rect width="760" height="290" fill="#dfeaf0"/>', f'<rect y="290" width="760" height="120" fill="{STONE}"/>', *(line(0, y, 760, y, '#c2b9a2', 1.2) for y in (316, 346, 378))]
b += [f'<rect x="-10" y="92" width="190" height="198" fill="#e9c98f" stroke="{INK}" stroke-width="1.5"/><path d="M-26 94 L85 30 L196 94 Z" fill="#b5472f" stroke="{INK}" stroke-width="1.5"/><rect x="108" y="194" width="52" height="96" fill="#7a5230" stroke="{INK}"/><rect x="16" y="176" width="68" height="56" fill="#cfe4ee" stroke="{INK}"/>']
b += [line(50, 110, 50, 118, INK, 2), line(24, 120, 76, 120, GOLD, 4), *(line(x, 120, x+d, 142, INK, 1)+line(x, 120, x-d, 142, INK, 1)+f'<path d="M{x-12} 142 h24 q-12 9 -24 0" fill="{GOLD}" stroke="{INK}"/>' for x, d in ((27, 10), (73, 10)))]
b += [f'<rect x="612" y="70" width="96" height="220" fill="#d8dcc4" stroke="{INK}" stroke-width="1.5"/><path d="M604 72 L660 -4 L716 72 Z" fill="#5b6b7a" stroke="{INK}" stroke-width="1.5"/><circle cx="660" cy="116" r="28" fill="#fffdf4" stroke="{INK}" stroke-width="2.5"/>']
b += [line(660+24*sin(pi*i/6), 116-24*cos(pi*i/6), 660+20*sin(pi*i/6), 116-20*cos(pi*i/6), INK, 1.6) for i in range(12)]
b += [line(660, 116, 660+13*sin(2*pi*8.25/12), 116-13*cos(2*pi*8.25/12), INK, 3.4), line(660, 116, 680, 116, INK, 2.2)]
b += [crate(302+36*i, 292) for i in range(4)]+[crate(320+36*i, 266) for i in range(3)]+[crate(338+36*i, 240) for i in range(2)]+[crate(356, 214)]
b += [f'<path d="M506 246 H602 V262 H506 Z" fill="#a87c4c" stroke="{INK}" stroke-width="1.5"/><circle cx="560" cy="272" r="24" fill="none" stroke="{INK}" stroke-width="5"/>', *(line(560-24*cos(a), 272-24*sin(a), 560+24*cos(a), 272+24*sin(a), INK, 2.4) for a in (.2, 1.0, 1.8, 2.6)), line(506, 254, 462, 244, WOOD, 5)]
b += [*(crate(507+23*i+11.5*j, 246-15*j, 15) for j in range(4) for i in range(4-j)), donkey(480, 300, .8), person(IVO, 628, 310, .92, -1)]
b += [person(PERCY, 92, 388, 1.0, 1, 30), table(120, 326, 150), sheet(170, 326, 0, 56), sheet(170, 320, 2, 56), f'<circle cx="222" cy="321" r="7" fill="{GOLD}" stroke="{INK}"/>', *(line(236+5*i, 325, 240+5*i, 304, c, 2.6) for i, c in enumerate((RED, BLUE, GOLD, GREEN, RED, BLUE)))]
b += [person(ELEANOR, 340, 392, 1.0, 1, 40), sheet(376, 330, -20, 24, 30, 5)]
b += [person('oliver', 484, 390, 1.05, 1, 24), table(508, 332, 156), sheet(560, 332, 0, 60), sheet(606, 332, -3, 48), person('alice', 700, 390, 1.05, -1, 20), person('abel', 422, 396, 1.0, 1), cat(738, 400, .7, look=-1)]
save('1-square.svg', 760, 410, b, 'A square with a shop, a church clock at a quarter past eight, a donkey with a cart and a pile of crates. On the left a tall man in a grey coat sits at one table, on the right Alice and Oliver at the other')

# ---- 2: the work as piles of sheets
u, v, H = 7.0, 3.6, 7.0


def pile(x, y, n, c):
    """n - 1 sheets, seen from a corner; the sheet for m rows is m wide, m deep and one high. (x, y) is the front corner of the lowest one."""
    g = ''
    for i, m in enumerate(range(n-1, 0, -1)):
        yy = y-i*(H)-i*v; w, d = m*u, m*v
        g += f'<path d="M{x:.1f} {yy:.1f} L{x-w:.1f} {yy-d:.1f} V{yy-d-H:.1f} L{x:.1f} {yy-H:.1f} Z" fill="{c[1]}" stroke="{INK}" stroke-width=".8"/><path d="M{x:.1f} {yy:.1f} L{x+w:.1f} {yy-d:.1f} V{yy-d-H:.1f} L{x:.1f} {yy-H:.1f} Z" fill="{c[2]}" stroke="{INK}" stroke-width=".8"/>'
        g += f'<path d="M{x:.1f} {yy-H:.1f} L{x-w:.1f} {yy-d-H:.1f} L{x:.1f} {yy-2*d-H:.1f} L{x+w:.1f} {yy-d-H:.1f} Z" fill="{c[0]}" stroke="{INK}" stroke-width=".8"/>'
    return g


SMALL, LARGE = ('#f3d98a', '#c79a2b', '#e0b84e'), ('#b9cdf0', '#5f82c4', '#8ba9dd')
b = [pile(104, 226, 10, SMALL), pile(368, 226, 20, LARGE), pile(676, 186, 10, SMALL), pile(600, 226, 10, SMALL)]
b += [text(104, 262, '10', 24), text(368, 262, '20', 24), text(640, 262, '10 + 10', 24)]
b += [text(104, 292, '805', 22, '#8f6b12'), text(368, 292, '5910', 22, BLUE), text(640, 292, '805 + 805', 22, '#8f6b12')]
save('2-piles.svg', 760, 310, b, 'Three groups of stepped pyramids made of sheets: a small one for ten goods, a large one for twenty goods, and two small ones side by side')

# ---- 3: the table before and after the scissors
rnd = Random(4)
rows, cols = list(range(20)), list(range(20))
rnd.shuffle(rows); rnd.shuffle(cols)
k, b = 16, []
for ox, rs, cs in ((22, rows, cols), (418, range(20), range(20))):
    b.append(f'<rect x="{ox}" y="20" width="{20*k}" height="{20*k}" fill="#fffdf4" stroke="{INK}" stroke-width="1.6"/>')
    b += [line(ox+i*k, 20, ox+i*k, 20+20*k, '#e6dcc6', 1)+line(ox, 20+i*k, ox+20*k, 20+i*k, '#e6dcc6', 1) for i in range(1, 20)]
    b += [f'<circle cx="{ox+(j+.5)*k:.1f}" cy="{20+(i+.5)*k:.1f}" r="5.4" fill="{RED if r < 10 else BLUE}"/>' for i, r in enumerate(rs) for j, c in enumerate(cs) if (r < 10) == (c < 10)]
b += [line(418+10*k, 12, 418+10*k, 20+20*k+8, INK, 2, 'stroke-dasharray="7 5"'), line(410, 20+10*k, 418+20*k+8, 20+10*k, INK, 2, 'stroke-dasharray="7 5"')]
b += [arrow(354, 180, 404, 180, INK, 4, 14)]
save('3-sorted.svg', 760, 360, b, 'Two square tables with twenty rows and twenty columns. On the left red and blue dots lie everywhere. On the right the red dots fill the upper left quarter and the blue dots the lower right quarter')

# ---- 4: the two flat lines
ox, oy, s = 62, 356, 1.6
X, Y = (lambda x: ox+s*x), (lambda y: oy-s*y)
b = [line(X(i), Y(0), X(i), Y(200), '#eee6d4', 1)+line(X(0), Y(i), X(200), Y(i), '#eee6d4', 1) for i in range(0, 201, 25)]
b += [arrow(X(0), Y(0), X(212), Y(0), INK, 2), arrow(X(0), Y(0), X(0), Y(212), INK, 2)]
b += [text(X(i), oy+22, i, 15) for i in (50, 100, 150, 200)]+[text(ox-10, Y(i)+5, i, 15, INK, 'end') for i in (50, 100, 150, 200)]
b += [line(X(0), Y(200), X(200), Y(0), BLUE, 3), line(X(0), Y(2100/11), X(200), Y(100/11), SOFT, 5), line(X(0), Y(2150/11), X(200), Y(150/11), RED, 3)]
b += [f'<circle cx="{X(100)}" cy="{Y(100)}" r="8" fill="{GREEN}" stroke="{PAPER}" stroke-width="2"/><circle cx="{X(50)}" cy="{Y(150)}" r="8" fill="{RED}" stroke="{PAPER}" stroke-width="2"/>']
b += [f'<path d="M{X(100)-2} {Y(100)-16} Q{X(92)} {Y(140)} {X(62)} {Y(150)-4}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="6 5"/>', f'<path d="M{X(57)} {Y(150)-5} l13 -5 l-2 11 Z" fill="{INK}"/>']
b += [text(X(100)-16, Y(100)+28, '(100, 100)', 19, GREEN, 'end'), text(X(50)+6, Y(150)-20, '(50, 150)', 19, RED, 'start')]
b += [text(X(112), Y(168), '10x + 10y = 2000', 18, BLUE, 'start'), text(X(112), Y(150), '10x + 11y = 2100', 18, '#8d8672', 'start'), text(X(112), Y(132), '10x + 11y = 2150', 18, RED, 'start')]
b += [text(X(207), oy-12, 'x', 19, extra='font-style="italic"'), text(ox+18, Y(206), 'y', 19, extra='font-style="italic"')]
save('4-bags.svg', 500, 392, b, 'Two nearly parallel lines that cross at one hundred, one hundred. When one of them moves by a hair, the crossing jumps to fifty, one hundred and fifty')


# ---- 5: the way of the draught
def sack(x, y, s=1.0, c='#cdb48a'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 C-40 -24 -34 -54 -12 -66 L-16 -78 L16 -78 L12 -66 C34 -54 40 -24 30 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
            '<path d="M-13 -66 H13" stroke="#7a4a2b" stroke-width="4"/></g>')


def scales(x, y, L, tilt, drop):
    t = tilt*pi/180; ends = [(x-L*cos(t), y+30+L*sin(t)), (x+L*cos(t), y+30-L*sin(t))]
    g = line(x, y-14, x, y+30, INK, 2.5)+line(*ends[0], *ends[1], '#7d6a3a', 7)+f'<circle cx="{x}" cy="{y+30}" r="6" fill="{GOLD}" stroke="{INK}"/>'
    for ex, ey in ends:
        g += line(ex, ey, ex-38, ey+drop, INK, 1.3)+line(ex, ey, ex+38, ey+drop, INK, 1.3)+f'<path d="M{ex-44:.1f} {ey+drop:.1f} H{ex+44:.1f} C{ex+34:.1f} {ey+drop+15:.1f} {ex-34:.1f} {ey+drop+15:.1f} {ex-44:.1f} {ey+drop:.1f} Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.3"/>'
    return g, [(ex, ey+drop) for ex, ey in ends]


b = [f'<rect width="760" height="400" fill="{WALL}"/>', *(line(0, y, 760, y, '#e4d4b4', 2) for y in range(80, 300, 50)), f'<rect y="306" width="760" height="94" fill="{FLOOR}"/>', *(line(0, y, 760, y, '#94764f', 1.5) for y in (330, 356, 382)), f'<rect width="760" height="24" y="22" fill="{WOOD}" stroke="{INK}"/>']
b += [f'<path d="M50 308 V158 H198 V308 Z" fill="#cbb692" stroke="{INK}" stroke-width="2"/><rect x="62" y="170" width="124" height="130" fill="#5f3f28" stroke="{INK}" stroke-width="2"/>', *(line(x, 172, x, 299, '#4a2f1d', 2.5) for x in (93, 124, 155)), '<rect x="62" y="300" width="124" height="7" fill="#17120e"/>']
star = ' '.join(f'{124+r*sin(pi*i/8):.1f},{234-r*cos(pi*i/8):.1f}' for i in range(16) for r in ((24 if i % 2 == 0 else 12),))
b += [f'<polygon points="{star}" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/><circle cx="124" cy="234" r="7" fill="#17120e" stroke="{INK}"/>']
s, pans = scales(498, 60, 82, -5, 196); b.append(s)
b += [sack(*pans[0], .72), *(f'<path d="M{pans[1][0]+dx-9*z} {pans[1][1]} l{2*z} {-18*z} h{14*z} l{2*z} {18*z} Z" fill="#59606c" stroke="{INK}"/>' for dx, z in ((-14, 1), (14, 1.2)))]
b += [f'<rect x="672" y="296" width="98" height="12" fill="#8a5a34" stroke="{INK}"/><rect x="682" y="308" width="84" height="84" fill="{WOOD}" stroke="{INK}"/>', f'<path d="M700 296 v-8 h26 v8 Z M704 288 h18 l-3 -34 h-12 Z" fill="#e9eef0" stroke="{INK}"/><path d="M713 286 C704 276 712 268 728 260 C724 272 726 280 713 286 Z" fill="{GOLD}"/>']
b += [sack(24, 384, 1.35), sack(268, 342, 1.5, '#bfa071')]
for y0, dy, x1 in ((312, 0, 540), (322, 8, 512), (334, 16, 478)):
    b.append(f'<path d="M{118+dy*3} {y0-6} C{150+dy*2} {y0+18} {170+dy} {346+dy} {230} {346+dy*1.6} S{380} {330+dy} {x1-20} {330+dy*.8}" fill="none" stroke="#fdfdf6" stroke-width="5" stroke-linecap="round" opacity=".9"/><path d="M{x1} {330+dy*.8} l-22 -9 l5 9 l-5 9 Z" fill="#fdfdf6"/>')
b += [f'<path d="M{pans[0][0]+d} {pans[0][1]+50} q7 -11 0 -24" fill="none" stroke="#fdfdf6" stroke-width="5" stroke-linecap="round"/>' for d in (-24, 0, 24)]
b += [sack(236, 398, 1.05, '#d8c49b'), line(406, 372, 432, 368, '#e8c25a', 3.4), cat(382, 394, .85, look=1), person('oliver', 646, 394, 1.0, -1, 12)]
save('5-draught.svg', 760, 400, b, 'A low door with a star around its keyhole. White lines come out below the door, go between two sacks and along the floor, and rise below the left pan of the scales. The flame of a lamp leans over')

# ---- the first moment of the play
b = [pile(210, 226, 20, LARGE), text(210, 262, '5910', 26, BLUE), text(210, 288, '20', 18)]
save('play-still.svg', 420, 300, b, 'A stepped pyramid of nineteen sheets for a table with twenty goods')
