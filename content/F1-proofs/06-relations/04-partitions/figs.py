"""The pictures of F1 6.4: the five new rows, the cake of the town, the five cakes with three figures, pieces as squares."""
from math import atan2, cos, hypot, pi, sin

from kit import BLUE, GOLD, INK, PAPER, RED, cat, person, save, text

STONE, STONE2, WOOD, WALL = '#cfc6b4', '#b9ae98', '#8a5a33', '#eadfc8'
OVEN, MILL, FORGE, WHEEL, COUNTER = '#c98f3a', '#8fa9b8', '#a5502f', '#5b7a4a', '#6b5b8c'


def keeper(x, y, s=1.0, look=1, arm=None):
    """The doorkeeper: a long red coat, and eleven keys on a ring."""
    g = person(('bernard', dict(h=134, coat='#7d2f35', hair='#4a3a2e')), x, y, s, look, arm)
    d = f'<circle cx="12" cy="-50" r="8" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'+''.join(f'<path d="M{x} {y} l{dx} 17 m-1 -1 h5 m-6 -4 h4" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/>' for x, y, dx in ((5, -46, -6), (9, -42, -3), (13, -42, 1), (17, -44, 5), (20, -48, 9)))
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{d}</g>'


def mayor(x, y, s=1.0, look=1, arm=None):
    """Grovexa, the mayor: tall, a dark green gown, a silver chain."""
    g = person(('clara', dict(h=138, coat='#2f5d50', hair='#5a5550')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="#d9dde0" stroke-width="3.6"/><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="{INK}" stroke-width=".7"/><circle cx="1" cy="-68" r="6" fill="#d9dde0" stroke="{INK}"/></g>'


def gavonn(x, y, s=1.0, look=1, arm=None, candle=False):
    """Gavonn: a long nightshirt, bare feet, flour in the eyebrows, a cap."""
    g = person(('bernard', dict(h=126, coat='#e9e4d6', hair='#8a5a2b', legs='#e8c9a8')), x, y, s, look, arm)
    d = f'<path d="M-13 -86 Q-20 -40 -24 -12 Q0 -6 26 -12 Q20 -44 15 -86 Z" fill="#f1efe8" stroke="{INK}" stroke-width="1.8"/><path d="M1 -84 V-52" stroke="{INK}" stroke-width="1"/><circle cx="1" cy="-74" r="1.6" fill="{INK}"/><circle cx="1" cy="-62" r="1.6" fill="{INK}"/>'
    if candle: d += f'<rect x="30" y="-84" width="6" height="18" fill="#fff" stroke="{INK}"/><path d="M33 -98 q6 8 0 13 q-6 -5 0 -13 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1"/>'
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{d}</g>'


def sugar(x, y, c, s=1.0, hat=None):
    """A little person made of sugar, seen from above at a slant."""
    g = f'<path d="M-4.6 9 Q-5 -1 0 -1 Q5 -1 4.6 9 Z" fill="{c}" stroke="{INK}" stroke-width="1"/><circle cx="0" cy="-4" r="4" fill="#fbe9d3" stroke="{INK}" stroke-width="1"/>'
    if hat: g += f'<path d="M-4.6 -5 Q0 -12 4.6 -5 Z" fill="{hat}" stroke="{INK}" stroke-width=".9"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def wave(r): return .05*sin(r/17)  # each cut goes round the people: the angle swings with the radius


def slice_(cx, cy, a, b, R):
    """The outline of the piece between the angles a and b, with crooked cuts."""
    rs = range(0, R+1, 6)
    p = [(cx+r*cos(a+wave(r)), cy+r*sin(a+wave(r))) for r in rs]
    p += [(cx+R*cos(a+wave(R)+(b-a)*k/24), cy+R*sin(a+wave(R)+(b-a)*k/24)) for k in range(1, 25)]
    p += [(cx+r*cos(b+wave(r)), cy+r*sin(b+wave(r))) for r in reversed(rs)]
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in p)+' Z'


def places(a, b, R, n):
    """n places on a six-sided lattice inside the piece, as wide apart as possible."""
    d = 30.0
    while True:
        d -= .1; out = []
        for i in range(-20, 21):
            for j in range(-20, 21):
                x, y = d*(i+j/2), d*j*.866; r = hypot(x, y)
                if not 14 < r < R-11: continue
                t = (((x*cos((a+b)/2)+y*sin((a+b)/2))/r), ((-x*sin((a+b)/2)+y*cos((a+b)/2))/r))
                ang = atan2(t[1], t[0])-wave(r)
                if abs(ang) < (b-a)/2 and ((b-a)/2-abs(ang))*r > 9.5: out.append((x, y, r))
        if len(out) >= n: return [p[:2] for p in sorted(sorted(out, key=lambda p: -p[2])[:n], key=lambda p: (round(p[1], 3), p[0]))]


def plate(x, y, r, c=PAPER): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="2"/>'


if __name__ == '__main__':
    # ---- 1: the five new rows on the square
    b = [f'<rect width="760" height="430" fill="{STONE}"/>']+[f'<path d="M{x} {y} h{w}" stroke="{STONE2}" stroke-width="3" stroke-linecap="round"/>' for x, y, w in ((30, 30, 50), (240, 22, 60), (420, 34, 46), (640, 24, 60), (30, 410, 60), (330, 416, 50), (520, 408, 60))]
    ROW = [(172, 122, OVEN), (352, 122, MILL), (622, 118, FORGE), (150, 318, WHEEL), (372, 318, COUNTER)]
    b += [f'<ellipse cx="{x}" cy="{y}" rx="{130 if i < 2 else 104}" ry="{84 if i < 2 else 78}" fill="{c}" fill-opacity=".2" stroke="{c}" stroke-width="5" stroke-dasharray="16 7"/>' for i, (x, y, c) in enumerate(ROW)]
    folk = lambda x, y, c, h, s=.62, look=1, w='bernard': person((w, dict(h=h, coat=c, hair=('#6b4a2e', '#cfcabd', '#3a3530', '#b9834a')[int(x) % 4])), x, y, s, look, None)
    b += [folk(80, 160, '#b06a7e', 122, w='clara'), folk(122, 172, '#4d5a78', 128), folk(168, 162, '#8a7a55', 118), folk(206, 178, '#5c6a78', 126)]
    b += [folk(324, 172, '#5c6a78', 126), folk(364, 162, '#7a5a6c', 120, w='clara'), folk(404, 174, '#4a6a62', 130), folk(446, 160, '#8a4a3a', 124)]
    b += [folk(560, 158, '#5a5550', 132), folk(602, 170, '#7a4a35', 128), folk(646, 158, '#3f5a6a', 132), folk(686, 170, '#6a5a3a', 128)]
    b += [folk(88, 360, '#a8324a', 128), folk(134, 370, '#2f5d8a', 122, w='clara'), folk(180, 358, '#c9a23a', 126), folk(222, 368, '#7a3f7a', 128)]
    b += [folk(310, 360, '#5b7a4a', 124, w='clara'), folk(352, 372, '#6a6f78', 128), gavonn(402, 366, .62, 1), folk(444, 358, '#8a7a55', 120)]
    b += [person(('clara', dict(h=118, coat='#f1e2b8', hair='#c98f3a')), 262, 196, .98, 1, 40)]
    b += [f'<path d="M108 56 v-22 l16 -5 v22" fill="none" stroke="{INK}" stroke-width="2.6"/><ellipse cx="104" cy="57" rx="5" ry="3.8" fill="{INK}"/><ellipse cx="120" cy="52" rx="5" ry="3.8" fill="{INK}"/>', text(372, 64, '7+5', 24), f'<path d="M608 58 Q602 40 614 32 L610 24 H632 L628 32 Q640 40 634 58 Z" fill="#f3ecd9" stroke="{INK}" stroke-width="2"/>']
    b += [f'<path d="M136 252 l10 -7 h12 l10 7 -5 10 -4 -2 v18 h-14 v-18 l-4 2 Z" fill="#a8324a" stroke="{INK}" stroke-width="1.7"/>', f'<circle cx="372" cy="262" r="13" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><circle cx="367" cy="259" r="1.8" fill="{INK}"/><circle cx="377" cy="259" r="1.8" fill="{INK}"/><path d="M366 268 h12 M368 265 v6 M372 265 v6 M376 265 v6" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<path d="M560 388 h170 v18 h-170 Z M584 370 h122 v18 h-122 Z" fill="#a4a8ae" stroke="{INK}" stroke-width="2"/>', person(('bernard', dict(h=122, coat='#4a4a55', hair='#cfcabd')), 640, 372, 1.0, -1, 14)]
    b += [f'<path d="M591 288 q7 -12 14 0" fill="none" stroke="{INK}" stroke-width="2"/><rect x="589" y="288" width="18" height="22" rx="3" fill="#ffd76a" stroke="{INK}" stroke-width="2"/>', f'<circle cx="700" cy="246" r="19" fill="{PAPER}" stroke="{RED}" stroke-width="3"/>', text(700, 255, '0', 26, RED), f'<circle cx="262" cy="58" r="19" fill="{PAPER}" stroke="{RED}" stroke-width="3"/>', text(262, 67, '2', 26, RED), keeper(512, 408, .9, 1, 24)]
    save('1-rows.svg', 760, 430, b, 'Five chalk loops full of people. The first two loops overlap, and a young woman stands in both, marked with a 2. The night watchman sits outside of all loops, marked with a 0. The doorkeeper points at him')

    # ---- 2: the cake of the town. 240 figures, one place for each
    b = [f'<rect width="760" height="540" fill="{WALL}"/><ellipse cx="380" cy="272" rx="306" ry="258" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><ellipse cx="380" cy="272" rx="292" ry="245" fill="none" stroke="#a87343" stroke-width="2"/>']
    R, sliver, a0, total = 216, .09, -pi/2-.5, 0
    unit = (2*pi-sliver)/240
    for n, c, ice in ((36, OVEN, '#f8e7c4'), (30, MILL, '#e3edf2'), (0, INK, '#fbf3ea'), (54, WHEEL, '#dfead6'), (72, COUNTER, '#e6e0f0'), (48, FORGE, '#f3dcd0')):
        a1 = a0+(n*unit if n else sliver); m = (a0+a1)/2; k = 16 if n else 30; cx, cy = 380+k*cos(m), 268+k*sin(m); d = slice_(cx, cy, a0, a1, R)
        b += [f'<path d="{d}" transform="translate(0 9)" fill="#9a6a3c" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="{d}" fill="{ice}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>']
        if n:
            pts = places(a0, a1, R, n); total += len(pts)
            mid = next(j for j in range(len(pts)//2-3, len(pts)) if pts[j][1] == pts[j+2][1] and pts[j][1] == pts[j-1][1])
            hats = {mid: '#fff', mid+1: '#6b4a2e'} if c == OVEN else {mid: '#fff'} if c == COUNTER else {}
            b += [sugar(cx+x, cy+y, '#f1efe8' if j in hats and hats[j] == '#fff' else c, .92, hats.get(j)) for j, (x, y) in enumerate(pts)]
        a0 = a1
    assert total == 240, total
    b += [cat(66, 500, .95)]
    save('2-cake.svg', 760, 540, b, 'A large round cake seen from above, on a wooden board. It is cut with crooked cuts into five pieces with 36, 30, 54, 72 and 48 little sugar people, and into one very thin piece with nobody on it. The cat sits beside the board')

    # ---- 3: the five cakes with three figures
    b = [f'<rect width="760" height="230" fill="{PAPER}"/>']
    T = [(0, -36), (-34, 26), (34, 26)]; ICE, HAT = ('#f8e7c4', '#dfead6', '#e6e0f0'), (RED, BLUE, GOLD)
    for i, p in enumerate(((0, 1, 2), (0, 0, 1), (0, 1, 0), (1, 0, 0), (0, 0, 0))):
        x, y = 86+i*147, 108
        b.append(f'<circle cx="{x}" cy="{y+6}" r="68" fill="#9a6a3c" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="68" fill="{ICE[0]}" stroke="{INK}" stroke-width="2"/>')
        cut = {(0, 1, 2): 'M0 0 L0 68 M0 0 L-59 -34 M0 0 L59 -34', (0, 0, 1): 'M59 -34 Q10 -8 0 68', (0, 1, 0): 'M-59 -34 Q-10 -8 0 68', (1, 0, 0): 'M-59 -34 Q0 10 59 -34', (0, 0, 0): ''}[p]
        if cut: b.append(f'<path d="{cut}" transform="translate({x} {y})" fill="none" stroke="{PAPER}" stroke-width="9"/><path d="{cut}" transform="translate({x-4} {y})" fill="none" stroke="{INK}" stroke-width="1.6"/><path d="{cut}" transform="translate({x+4} {y})" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        b += [sugar(x+dx, y+dy, HAT[j], 2.3) for j, (dx, dy) in enumerate(T)]+[text(x, 212, ('1', '2', '3', '4', '?')[i], 24, RED if i == 4 else INK)]
    save('3-five.svg', 760, 230, b, 'Five round cakes, each with a red, a blue and a golden figure. In the first cake each figure has its own piece. In the next three cakes two figures share a piece. The fifth cake is not cut, and a question mark stands below it')

    # ---- 4: the pieces and the squares
    b = [f'<rect width="760" height="380" fill="{PAPER}"/>']
    P = {'A': (0, 86, 104), 'B': (0, 156, 84), 'C': (0, 122, 162), 'D': (1, 250, 118), 'E': (1, 276, 188), 'F': (2, 148, 274)}; CC = ('#f0cf8a', '#bcd3dd', '#e2b19f')
    b += [f'<path d="M58 60 Q120 26 190 62 Q206 120 160 194 Q110 214 66 170 Q34 110 58 60 Z" fill="{CC[0]}" stroke="{INK}" stroke-width="2"/><path d="M218 78 Q270 60 300 110 Q328 190 296 226 Q246 236 224 180 Z" fill="{CC[1]}" stroke="{INK}" stroke-width="2"/><path d="M106 246 Q150 222 196 254 Q208 300 156 316 Q100 312 106 246 Z" fill="{CC[2]}" stroke="{INK}" stroke-width="2"/>']
    b += [plate(x, y, 21)+text(x, y+8, k, 23) for k, (_, x, y) in P.items()]
    b += [f'<path d="M340 176 H392 M392 206 H340" stroke="{INK}" stroke-width="3" fill="none"/><path d="M404 176 l-15 -8 v16 Z M328 206 l15 -8 v16 Z" fill="{INK}"/>']
    q, x0, y0, c2 = 'ABCDEF', 466, 54, 0
    for i, u in enumerate(q):
        b += [text(x0-22, y0+32+i*46, u, 21), text(x0+23+i*46, y0-12, u, 21)]
        for j, v in enumerate(q):
            same = P[u][0] == P[v][0]; c2 += same
            b.append(f'<rect x="{x0+j*46}" y="{y0+i*46}" width="46" height="46" fill="{CC[P[u][0]] if same else "#f7f2e4"}" stroke="{INK if same else "#cfc6b4"}" stroke-width="1.6"/>'+(f'<circle cx="{x0+23+j*46}" cy="{y0+23+i*46}" r="6" fill="{INK}"/>' if same else ''))
    assert c2 == 14
    save('4-squares.svg', 760, 380, b, 'On the left three pieces: A, B and C in one, D and E in another, F alone. On the right a table with the rows and columns A to F. The marked boxes form a square of three by three, a square of two by two and a single box')

    # ---- the play, standing still
    b = [f'<rect width="420" height="236" fill="{STONE}"/><circle cx="112" cy="118" r="92" fill="#fbf3ea" stroke="{INK}" stroke-width="2"/>']
    b += [plate(x, y, 25, c)+text(x, y+9, k, 25) for k, x, y, c in (('A', 76, 82, '#f0cf8a'), ('B', 148, 82, '#f0cf8a'), ('C', 76, 154, '#bcd3dd'), ('D', 148, 154, '#e2b19f'))]
    for i in range(15):
        x, y = 246+i % 5*37, 62+i//5*56; b.append(f'<rect x="{x-15}" y="{y-20}" width="30" height="40" rx="4" fill="{PAPER}" fill-opacity="{1 if i < 2 else .4}" stroke="{INK}" stroke-width="1.4"/>')
        if i < 2: b += [f'<circle cx="{x+dx}" cy="{y+dy}" r="5.4" fill="{c}" stroke="{INK}" stroke-width="1"/>' for (dx, dy), c in zip(((-7, -8), (7, -8), (-7, 8), (7, 8)), (('#f0cf8a',)*4, ('#f0cf8a', '#f0cf8a', '#bcd3dd', '#bcd3dd'))[i], strict=True)]
    save('play-still.svg', 420, 236, b, 'A plate with four figures A, B, C and D in three colours, and beside it fifteen small boxes. Two of them are filled')
