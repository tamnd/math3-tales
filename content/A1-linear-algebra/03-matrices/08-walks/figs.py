"""The pictures of A1 3.8. The numbers and the walks come from sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text
from sums import TEN, M, power

WATER, STONE, YELLOW, HORSE = '#9cc3d8', '#c7d3a8', '#e9b93f', '#8a5a3a'
SLIDE, LIFT, TWICE = (1, -1, 0, 1), (1, 0, 1, 1), (2, 0, 0, 1)


def go(m, p):
    """Send the point p through the machine with the plate m."""
    return m[0]*p[0]+m[1]*p[1], m[2]*p[0]+m[3]*p[1]


def shape(pts, ox, oy, u, fill, stroke=INK, w=2, extra=''):
    p = ' '.join(f'{ox+u*x:.1f},{oy-u*y:.1f}' for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def place(k, x, y):
    """Four small signs: a fountain, a tree, a mill wheel, a castle."""
    if k == 0: return f'<path d="M{x-14} {y+12} H{x+14} L{x+10} {y+2} H{x-10} Z" fill="{WATER}" stroke="{INK}" stroke-width="1.4"/><path d="M{x} {y+2} V{y-8} M{x} {y-8} q-9 -5 -9 5 M{x} {y-8} q9 -5 9 5" fill="none" stroke="{BLUE}" stroke-width="2"/>'
    if k == 1: return f'<rect x="{x-2.5}" y="{y+3}" width="5" height="10" fill="{WOOD}"/><path d="M{x} {y-15} L{x+12} {y+5} H{x-12} Z" fill="{GREEN}" stroke="{INK}" stroke-width="1.3"/>'
    if k == 2: return f'<circle cx="{x}" cy="{y}" r="11" fill="none" stroke="{WOOD}" stroke-width="4"/>'+''.join(line(round(x-a, 1), round(y-c, 1), round(x+a, 1), round(y+c, 1), WOOD, 3) for a, c in ((15, 0), (0, 15), (10.6, 10.6), (10.6, -10.6)))
    return f'<path d="M{x-13} {y+13} V{y-12} H{x-7} V{y-7} H{x-3} V{y-12} H{x+3} V{y-7} H{x+7} V{y-12} H{x+13} V{y+13} Z" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/><path d="M{x-4} {y+13} v-8 q4 -5 8 0 v8 Z" fill="#6b5a4a"/>'


def bag(x, y, s=1.0):
    """A bag of oats; (x, y) is the middle of its foot."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-13 0 Q-18 -16 -7 -24 L-10 -31 H10 L7 -24 Q18 -16 13 0 Z" fill="#d9c08c" stroke="{INK}" stroke-width="1.8"/><path d="M-8 -24 H8" stroke="{RED}" stroke-width="3"/></g>'


def wheel(x, y, r):
    s = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{WOOD}" stroke-width="6"/>']
    for a, c in ((1, 0), (0, 1), (.707, .707), (.707, -.707)): s.append(line(round(x-r*a, 1), round(y-r*c, 1), round(x+r*a, 1), round(y+r*c, 1), WOOD, 3.4))
    return ''.join([*s, f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}"/>'])


def horse(x, y, s=1.0):
    """A horse that looks to the right; (x, y) is the ground below its middle."""
    legs = ''.join(f'<path d="M{a} -58 L{b} -30 L{c} 0" fill="none" stroke="{HORSE}" stroke-width="11" stroke-linejoin="round"/><rect x="{c-7}" y="-7" width="15" height="8" fill="{INK}"/>' for a, b, c in ((-42, -48, -44), (-30, -28, -30), (34, 36, 34), (46, 50, 48)))
    return f"""<g transform="translate({x} {y}) scale({s})"><path d="M-54 -84 Q-78 -78 -72 -36" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>{legs}
<path d="M-56 -78 Q-54 -98 -26 -96 Q4 -88 28 -98 Q46 -120 62 -140 L66 -154 L74 -143 Q86 -138 104 -112 Q106 -100 94 -100 Q82 -108 74 -112 Q66 -96 58 -72 Q46 -48 20 -50 Q-10 -46 -34 -50 Q-56 -54 -56 -78 Z" fill="{HORSE}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>
<path d="M64 -144 Q42 -130 28 -98" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><circle cx="80" cy="-128" r="2.6" fill="{INK}"/><path d="M89 -136 L82 -108 M24 -98 Q34 -72 24 -50" stroke="{RED}" stroke-width="3.4" fill="none"/></g>"""


# ---- 1: ten past seven on the square
b = ['<rect width="760" height="390" fill="#e6eef0"/>', '<path d="M0 236 Q120 176 250 214 T520 206 T760 200 V390 H0 Z" fill="#cfd9b8"/>']
b += [place(1, x, y).replace('<path', '<path opacity=".9"') for x, y in ((36, 196), (62, 190), (88, 184), (112, 188), (136, 194))]
b += [place(3, 700, 172), '<path d="M0 300 H760 V390 H0 Z" fill="#d8cfbd"/>', *(line(k*76+(38 if r % 2 else 0), 300+30*r, k*76+(38 if r % 2 else 0), 330+30*r, '#bdb39f', 1.5) for r in range(3) for k in range(11)), *(line(0, y, 760, y, '#bdb39f', 1.5) for y in (300, 330, 360))]
# the church clock
b += [f'<rect x="176" y="60" width="64" height="240" fill="#e8dcc4" stroke="{INK}" stroke-width="2"/><path d="M170 60 L208 10 L246 60 Z" fill="#a9553f" stroke="{INK}" stroke-width="2"/><circle cx="208" cy="98" r="24" fill="#fff" stroke="{INK}" stroke-width="2.4"/>', line(208, 98, 225.3, 88, INK, 2.4), line(208, 98, 200.4, 111.2, INK, 4)]
# the fountain with the cigar box on its edge
b += [f'<path d="M20 352 L32 306 H164 L176 352 Z" fill="{STONE}" stroke="{INK}" stroke-width="2"/><rect x="24" y="296" width="148" height="13" rx="4" fill="{STONE}" stroke="{INK}" stroke-width="2"/><path d="M98 296 V240 M98 242 q-26 -14 -30 42 M98 242 q26 -14 30 42" fill="none" stroke="{WATER}" stroke-width="5"/>']
b += [f'<rect x="138" y="280" width="30" height="16" rx="2" fill="#b5793f" stroke="{INK}" stroke-width="1.8"/>', line(138, 286, 168, 286, INK, 1.4)]
# the coach
b += [wheel(332, 322, 34), f'<path d="M296 196 H456 V292 Q456 306 440 306 H312 Q296 306 296 292 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="2.4"/><path d="M288 196 Q376 170 464 196 Z" fill="#3a3a3a" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="346" y="206" width="62" height="98" rx="4" fill="#f0c95c" stroke="{INK}" stroke-width="2"/><rect x="354" y="212" width="46" height="32" rx="3" fill="#cfe3ea" stroke="{INK}" stroke-width="1.6"/><rect x="306" y="212" width="30" height="32" rx="3" fill="#cfe3ea" stroke="{INK}" stroke-width="1.6"/><rect x="418" y="212" width="30" height="32" rx="3" fill="#cfe3ea" stroke="{INK}" stroke-width="1.6"/>']
b += [person(('boris', dict(coat='#27364d')), 482, 286, .9, 1, 24), f'<path d="M456 262 H520 V284 H536 V294 H456 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="2.4"/>', wheel(494, 328, 28)]
b += [bag(x, 262, .82) for x in (512, 532, 552)]
b += [line(456, 262, 566, 262, INK, 4), line(536, 290, 600, 290, WOOD, 6)]
b += [horse(642, 354, 1.05), f'<path d="M506 226 Q590 240 726 226" fill="none" stroke="{INK}" stroke-width="1.8"/>']
b += [person('oliver', 268, 372, 1.05, 1, -28), person('alice', 408, 378, 1.05, 1, -48)]
save('1-square.svg', 760, 390, b, 'Ten past seven on the square: a yellow coach with a driver, three bags of oats and a horse; the children stand beside it, and a cigar box lies on the edge of the fountain')

# ---- 2: the map
AT = {'A': (70, 120), 'B': (230, 44), 'C': (230, 196), 'D': (390, 120)}
EDGES = ('AB', 'AC', 'BC', 'BD', 'CD')


def net(ox, oy, u, w=5, c='#cbbf9f'):
    return [line(round(ox+u*AT[p][0], 1), round(oy+u*AT[p][1], 1), round(ox+u*AT[q][0], 1), round(oy+u*AT[q][1], 1), c, w) for p, q in EDGES]


def spot(k, x, y, r=30):
    """A place with its sign, and its letter beside it."""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'+place(k, x, y)


b = [f'<rect x="4" y="4" width="452" height="232" rx="4" fill="{PAPER}" stroke="{SOFT}" stroke-width="2"/>', line(4, 4, 230, 110, '#ddd3bc', 2), line(456, 4, 230, 110, '#ddd3bc', 2), *net(0, 0, 1, 9)]
for k, (n, (x, y)) in enumerate(AT.items()): b += [spot(k, x, y), text(x+(0 if n in 'AD' else 46), y+(52 if n in 'AD' else 9), n, 25, BLUE)]
save('2-map.svg', 460, 240, b, 'A map with four places A, B, C and D: a square, a wood, a mill and a castle; roads go from A to B, A to C, B to C, B to D and C to D')

# ---- 3: the numbers go from row to row
b = []
X, Y = (90, 220, 350, 480), (100, 190, 280, 370)
rows = [[1, 0, 0, 0]]+[power(M, n)[0] for n in (1, 2, 3)]
for r in range(3):
    for i in range(4):
        for j in range(4):
            if M[i][j]:
                hot = r == 2 and j == 3
                dx, dy = X[j]-X[i], Y[r+1]-Y[r]
                e = 24/(dx*dx+dy*dy)**.5
                b.append(arrow(round(X[i]+e*dx, 1), round(Y[r]+e*dy, 1), round(X[j]-e*dx, 1), round(Y[r+1]-e*dy, 1), RED if hot else '#b9b1a0', 3.4 if hot else 2.2, 10 if hot else 7))
b += [place(k, x, 34) for k, x in enumerate(X)]
for r, row in enumerate(rows):
    for x, v in zip(X, row, strict=True): b += [f'<circle cx="{x}" cy="{Y[r]}" r="21" fill="{"#fbe0d4" if (r, x) == (3, 480) else "#fff"}" stroke="{INK}" stroke-width="2"/>', text(x, Y[r]+8, v, 23, INK if v else '#a39c8c')]
    b += [bag(20+15*k, Y[r]+9, .5) for k in range(r)]
save('3-rows.svg', 530, 402, b, 'Four rows of numbers under the signs of the four places: 1 0 0 0, then 0 1 1 0, then 2 1 1 2, then 2 5 5 2; arrows go along the roads from each row to the next')


# ---- 4: noon
def bridge(ms):
    def f(p):
        for m in ms: p = go(m, p)
        return p
    return f


b, u = [], 17
for k, ms in enumerate(((), (SLIDE,), (SLIDE, LIFT), (SLIDE, LIFT, SLIDE), (SLIDE, LIFT, SLIDE, TWICE))):
    ox, oy, f = 172+214*(k % 3)+(107 if k > 2 else 0), 92+142*(k//3), bridge(ms)
    b += [f'<rect x="{ox-9.4*u:.1f}" y="{oy+8}" width="{10.4*u:.1f}" height="34" fill="{WATER}"/>', f'<rect x="{ox-9.4*u:.1f}" y="{oy}" width="{1.4*u:.1f}" height="42" fill="#9b958a" stroke="{INK}" stroke-width="1.4"/>', f'<rect x="{ox+7}" y="{oy-62}" width="{1.6*u:.1f}" height="104" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', *(f'<rect x="{ox+7+d}" y="{oy-70}" width="6" height="9" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/>' for d in (0, 10.5, 21))]
    b.append(shape([f(p) for p in ((0, 0), (0, 4), (.42, 4), (.42, 0))], ox, oy, u, '#e2bd6b', INK, 1.8))
    b += [line(*(round(v, 1) for p in ((0, t), (.42, t)) for v in (ox+u*f(p)[0], oy-u*f(p)[1])), '#8d6f2c', 1.6) for t in (1, 2, 3)]
    x, y = f((0, 4))
    b += [f'<circle cx="{ox+u*x:.1f}" cy="{oy-u*y:.1f}" r="4.5" fill="{RED}"/>', f'<circle cx="{ox-140}" cy="{oy-66}" r="12" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>', text(ox-140, oy-60, k, 16)]
save('4-bridge.svg', 646, 280, b, 'Five small pictures of the bridge: upright, leaning over the moat, slanting down to the level of the road, straight and four metres long, and at last eight metres long to the other bank')

# ---- 5: the ten walks
b = []
order = sorted(TEN, key=lambda w: (w[3], w))
u = .3
for k, w in enumerate(order):
    ox, oy = 8+148*(k % 5), 8+118*(k//5)
    last = BLUE if w[3] == 'B' else GREEN
    b += [f'<rect x="{ox}" y="{oy}" width="140" height="110" rx="6" fill="#fff" stroke="{SOFT}" stroke-width="1.5"/>', *net(ox+1, oy+2, u, 4)]
    used = {}
    for i, (p, q) in enumerate(zip(w, w[1:], strict=False)):
        road = ''.join(sorted(p+q))
        n = used[road] = used.get(road, 0)+1
        (x1, y1), (x2, y2) = (tuple((ox+1+u*AT[c][0], oy+2+u*AT[c][1])) for c in (p, q))
        dx, dy = x2-x1, y2-y1
        d = (dx*dx+dy*dy)**.5
        sx, sy = dy/d*5*(1 if w.count(p+q)+w.count(q+p) > 1 else 0), -dx/d*5*(1 if w.count(p+q)+w.count(q+p) > 1 else 0)
        if n == 3: sx, sy = sx*2.1, sy*2.1
        b.append(arrow(round(x1+dx*.17+sx, 1), round(y1+dy*.17+sy, 1), round(x2-dx*.13+sx, 1), round(y2-dy*.13+sy, 1), last if i == 3 else INK, 2.6, 7))
    b += [f'<circle cx="{ox+1+u*x:.1f}" cy="{oy+2+u*y:.1f}" r="4.5" fill="{INK}"/>' for x, y in AT.values()]
    b.append(text(ox+70, oy+99, w[:3], 18, INK, 'end')+text(ox+71, oy+99, w[3:], 18, last, 'start'))
save('5-ten.svg', 748, 244, b, 'Ten small maps with the walks ABABD, ABDBD, ACABD, ACDBD, ABCBD in the upper row, and ABACD, ABDCD, ACACD, ACBCD, ACDCD in the lower row')

# ---- the play, standing still
b = [*net(0, 0, 1, 9), arrow(100, 100, 196, 54, RED, 4.5, 13)]
for k, (n, (x, y)) in enumerate(AT.items()): b += [spot(k, x, y), text(x+(0 if n in 'AD' else 46), y+(52 if n in 'AD' else 9), n, 25, BLUE)]
b += [bag(28+32*k, 232, .85) for k in range(2)]
save('play-still.svg', 460, 244, b, 'The map with four places; the first stretch from A to B is driven, and two bags of oats are left')
