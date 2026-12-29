"""The pictures of F1 3.4. The numbers are the ones of sums.py."""
from kit import GOLD, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

SKY, FOG, ROCK, ROCK2, GRASS, LIT, DECK = '#e4ecef', '#f3f1ea', '#a08f7b', '#7f705e', '#9fae78', '#ffd36b', '#c99f66'


def ponver(x, y, s=1.0, look=1, arm=None):
    """The builder: broad, a sailcloth apron, a cap, and a pencil in his beard."""
    g = person(('boris', dict(h=138, coat='#5f7f8c', hair='#9a5a34', legs='#4a4a55')), 0, 0, 1, 1, arm)
    g += f'<path d="M-6 -94 L14 -94 L17 -28 L-9 -28 Z" fill="#eee3c6" stroke="{INK}" stroke-width=".9"/><path d="M-3 -58 H13 V-44 H-3 Z" fill="none" stroke="{INK}" stroke-width=".9"/>'
    g += f'<path d="M-17 -127 C-18 -144 12 -146 15 -129 L25 -126 L-17 -124 Z" fill="#6a4a33" stroke="{INK}" stroke-width="1"/><path d="M-3 -104 L17 -109" stroke="{GOLD}" stroke-width="3.4"/><path d="M17 -109 l4 -1" stroke="{INK}" stroke-width="2.4"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def coach(x, y, s=1.0, lit=False):
    """The end of the last coach with its three steps on the right; (x, y) is the point on the rail under the left end."""
    g = f'<rect x="-10" y="-176" width="196" height="118" rx="8" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M-10 -176 Q88 -206 186 -176 Z" fill="#26402c" stroke="{INK}" stroke-width="2"/><path d="M-10 -92 H186" stroke="{GOLD}" stroke-width="3"/>'
    g += ''.join(f'<rect x="{k}" y="-156" width="40" height="44" rx="4" fill="{LIT if lit else "#cfe0ea"}" stroke="{INK}"/>' for k in (12, 70, 128))
    g += f'<rect x="-10" y="-58" width="196" height="10" fill="#3b3a36"/><circle cx="50" cy="-26" r="24" fill="#59636c" stroke="{INK}" stroke-width="3"/><circle cx="50" cy="-26" r="6" fill="{INK}"/>'
    g += ''.join(f'<rect x="{186+i*16}" y="{-58+i*18}" width="30" height="7" fill="{WOOD}" stroke="{INK}"/>' for i in range(3))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def gorge(w, h, top, edge, far, sky=SKY, night=False, steps=((0, 74), (34, 60), (30, 70), (38, 90))):
    """The gorge: the near side goes from 0 to edge, the far side begins at far; top is the height of the ground."""
    r1, r2, gr = ('#4a4550', '#393541', '#3f4a40') if night else (ROCK, ROCK2, GRASS)
    b = [f'<rect width="{w}" height="{h}" fill="{sky}"/>']
    b += [f'<path d="M{far} {top} L{w} {top-8} V{h} H{far-46} L{far-30} {top+120} L{far-10} {top+56} Z" fill="{r2}"/><path d="M{far-4} {top+3} L{w} {top-8} V{top+4} L{far} {top+9} Z" fill="{gr}"/>']
    x, y, d = edge, top, f'M0 {top} H{edge}'
    for a, k in steps: x -= a; y += k; d += f' L{x+a*.75 if a else x:.0f} {y-k:.0f} L{x:.0f} {y-k+6:.0f} L{x-3:.0f} {y:.0f}'
    b += [f'<path d="{d} L{x-4:.0f} {h} H0 Z" fill="{r1}" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M0 {top} H{edge}" stroke="{gr}" stroke-width="9"/>']
    b += [f'<path d="M{k} {top+q} l{m} 7 M{k+14} {top+q+22} l{m+8} 5" stroke="{r2 if not night else INK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>' for k, q, m in ((36, 40, 40), (120, 74, 52), (210, 36, 38), (60, 128, 46)) if k < edge-120]
    return b


def fog(w, h, y, c=FOG, o=.9): return ''.join(f'<path d="M-20 {y+k*20} Q{w*.12:.0f} {y+k*20-20} {w*.27:.0f} {y+k*20} T{w*.55:.0f} {y+k*20} T{w*.82:.0f} {y+k*20} T{w*1.1:.0f} {y+k*20} V{h} H-20 Z" fill="{c}" opacity="{o*(.36+.3*k):.2f}"/>' for k in range(3))


def rails(x1, x2, y): return f'<path d="M{x1} {y} H{x2}" stroke="#6b665c" stroke-width="5"/>'+''.join(line(x, y-4, x-5, y+8, '#7d5a34', 6) for x in range(int(x1)+8, int(x2)-10, 28))



# ---- 1: four decks, and the square on the brace
b = ['<rect width="640" height="360" fill="#fffdf7"/>']
X, Y, S = 60, 30, 150
b += [f'<path d="M{X+S} {Y} L{X+2*S} {Y+S} L{X+S} {Y+2*S} L{X} {Y+S} Z" fill="#efc75e" opacity=".75"/>']
b += [f'<rect x="{X+i*S}" y="{Y+j*S}" width="{S}" height="{S}" fill="none" stroke="#8a6a44" stroke-width="6"/>' for i in range(2) for j in range(2)]
b += [f'<path d="M{X+S} {Y} L{X+2*S} {Y+S} L{X+S} {Y+2*S} L{X} {Y+S} Z" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round"/>']
b += [text(X+S/2, Y-10, '1', 22), text(X-18, Y+S/2+6, '1', 22)]
b += [text(X+S+sx*36, Y+S+sy*36+8, '½', 26) for sx in (-1, 1) for sy in (-1, 1)]
b += [f'<path d="M430 80 h64 v64 h-64 Z" fill="none" stroke="#8a6a44" stroke-width="6"/><path d="M430 144 L494 80" stroke="{RED}" stroke-width="5"/>', text(462, 172, '1', 20), text(548, 122, '?', 40, RED)]
b += [text(500, 232, '½ + ½ + ½ + ½ = 2', 23), text(500, 280, '? · ? = 2', 27, RED)]
save('1-two.svg', 640, 360, b, 'Four square decks side by side and one above the other; the brace of each is red, and the four braces enclose a yellow square that is made of four halves; beside it stands question mark times question mark is 2')

# ---- 2: supper in the last coach
b = ['<rect width="760" height="440" fill="#d9c08e"/><rect y="0" width="760" height="26" fill="#2f6b3e"/><rect y="300" width="760" height="140" fill="#8a5f3c"/>']
b += [line(0, y, 760, y, '#74502f', 1.2) for y in (330, 366, 406)]
b += [f'<rect x="560" y="64" width="150" height="136" rx="8" fill="#39435e" stroke="{WOOD}" stroke-width="9"/>', line(635, 64, 635, 200, WOOD, 5), '<circle cx="676" cy="100" r="13" fill="#efe9da"/><path d="M566 178 q36 -20 70 -4 t70 -6 v28 h-140 Z" fill="#5c6484"/>']
b += [f'<rect x="196" y="48" width="262" height="78" rx="4" fill="#fffdf4" stroke="{GOLD}" stroke-width="7"/>', text(270, 98, '4 / 6', 28), line(236, 104, 304, 74, RED, 4), arrow(316, 88, 344, 88, INK, 2.6, 10), text(390, 98, '2 / 3', 28)]
b += [f'<rect x="60" y="54" width="96" height="66" rx="4" fill="#fffdf4" stroke="{WOOD}" stroke-width="5"/>', *(line(72, 70+k*12, 144, 70+k*12, '#8b857a', 2) for k in range(4))]
b += [ponver(668, 388, 1.24, -1, -10), f'<path d="M592 292 l116 -22 4 20 -116 24 Z" fill="#c9d3d6" stroke="{INK}" stroke-width="1.2"/><path d="M596 316 l114 -24" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/><path d="M704 262 l26 -6 6 40 -26 4 Z" fill="{WOOD}" stroke="{INK}"/>']
b += [person('abel', 62, 372, 1.24, 1, -40), vernaxa(160, 368, 1.26, 1, 14)]
b += [f'<path d="M306 226 h70 v120 h-70 Z" fill="#a4743f" stroke="{INK}" stroke-width="1.6"/>', person('oliver', 340, 384, 1.4, 1, 58), f'<path d="M318 281 L364 281 L341 316 Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/>', person('alice', 500, 386, 1.4, -1, -6)]
b += [f'<rect x="96" y="330" width="484" height="16" rx="4" fill="#fffdf4" stroke="{INK}" stroke-width="1.6"/><path d="M104 346 H572 L566 388 q-24 -10 -46 0 t-46 0 t-46 0 t-46 0 t-46 0 t-46 0 t-46 0 t-46 0 t-46 0 t-40 0 Z" fill="#f4ecd8" stroke="{INK}" stroke-width="1.4"/><path d="M130 388 V430 M546 388 V430" stroke="{WOOD}" stroke-width="10"/>']
b += [f'<ellipse cx="{x}" cy="329" rx="30" ry="6" fill="#e8eef0" stroke="{INK}" stroke-width="1.2"/>' for x in (150, 236, 340, 444, 530)]
b += [f'<circle cx="500" cy="196" r="40" fill="{LIT}" opacity=".3"/>', line(500, 26, 500, 180, INK, 1.6), f'<path d="M484 200 L492 180 H508 L516 200 Z" fill="{LIT}" stroke="{INK}" stroke-width="1.4"/>', cat(620, 424, .9, look=-1)]
save('2-supper.svg', 760, 440, b, 'Supper in the last coach; Oliver sits on the sixth chair with a napkin round his neck and points up at the framed rule, on which 4 over 6 is struck out and 2 over 3 stands beside it; Alice asks, the professor and Vernaxa listen, and Ponver stands at the window with his saw')

# ---- 3: the fold. B is the corner of the crease, C the right angle, A the other end of the long side
b = ['<rect width="720" height="330" fill="#fffdf7"/>']
u = 7.0                                                                    # one unit is 7 pixels: a = 29, c = 41, almost
a, r2 = 29*u, 2**.5
B, C, A = (60, 270), (60+a, 270), (60+a, 270-a)
D, E = (B[0]+a/r2, B[1]-a/r2), (C[0], C[1]-a*(r2-1))
pt = lambda *q: ' L'.join(f'{x:.1f} {y:.1f}' for x, y in q)
b += [f'<path d="M{pt(A, B, C)} Z" fill="#f7ecd0" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>', text((B[0]+C[0])/2, 298, 'a', 24), text(C[0]+18, 190, 'a', 24), text(144, 158, 'c', 24)]
b += [f'<path d="M{pt(B, E)}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="7 5"/>', f'<path d="M206 262 Q196 200 162 178" fill="none" stroke="{RED}" stroke-width="2.4"/><path d="M162 178 l14 1 l-7 11 Z" fill="{RED}"/>']
dx = 340
mv = lambda q: (q[0]+dx, q[1])
b += [arrow(300, 200, 362, 200, INK, 3, 13)]
b += [f'<path d="M{pt(mv(B), mv(E), mv(D))} Z" fill="#e2cf9f" stroke="{INK}" stroke-width="2"/><path d="M{pt(mv(B), mv(C), mv(E))} Z" fill="none" stroke="#8b857a" stroke-width="1.4" stroke-dasharray="4 5"/><path d="M{pt(mv(A), mv(D), mv(E))} Z" fill="#efc75e" stroke="{RED}" stroke-width="3" stroke-linejoin="round"/>']
m = mv(((B[0]+D[0])/2, (B[1]+D[1])/2))
b += [text(m[0]-16, m[1]-8, 'a', 24), text(mv(((A[0]+D[0])/2, 0))[0]-32, (A[1]+D[1])/2-8, 'c − a', 22), text(mv(A)[0]+44, (A[1]+E[1])/2+8, '2a − c', 22)]
save('3-fold.svg', 720, 330, b, 'On the left half a square with two short sides a and the long side c, and the short side is folded onto the long one; on the right the folded paper, and in the upper corner a small yellow triangle of the same shape is left with the sides c minus a and 2a minus c')

# ---- 4: Thursday night
b = [*gorge(760, 420, 320, 470, 650, '#2f3850', True)]
b += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="{PAPER}"/>' for x, y in ((60, 40), (150, 84), (240, 30), (330, 70), (404, 36), (520, 60), (600, 26), (700, 74), (560, 120), (30, 130))]+['<circle cx="640" cy="66" r="20" fill="#efe9da"/>']
b += [rails(0, 470, 312), coach(-104, 312, 1, True)]
F = ((262, 306), (262, 146), (422, 146), (422, 306))
b += [f'<path d="M{pt(F[0], F[2])}" stroke="{RED}" stroke-width="13"/><path d="M{pt(F[0], F[2])}" stroke="#d6b07a" stroke-width="9"/>', f'<path d="M{pt(*F)} Z" fill="none" stroke="#a4743f" stroke-width="13" stroke-linejoin="miter"/>']
b += [line(F[2][0]-26, F[2][1]+10, F[2][0]-10, F[2][1]+26, INK, 2.6), line(F[0][0]+10, F[0][1]-26, F[0][0]+26, F[0][1]-10, INK, 2.6), cat(342, 140, .78)]
b += [person('oliver', 160, 312, .98, 1, 34), person('alice', 204, 312, .98, 1, 14), ponver(452, 310, .96, 1, -24)]
b += [f'<circle cx="700" cy="290" r="36" fill="{LIT}" opacity=".2"/><circle cx="700" cy="290" r="17" fill="{LIT}" opacity=".45"/><circle cx="700" cy="290" r="7" fill="{LIT}"/>', arrow(540, 378, 500, 378, PAPER, 2.4, 10), arrow(596, 378, 636, 378, PAPER, 2.4, 10), text(568, 385, '?', 26, PAPER), fog(760, 420, 392, '#565d75', .8)]
save('4-brace.svg', 760, 420, b, 'Night at the gorge; a square frame with a brace from corner to corner stands on the deck, with a pencil stroke at each end of the brace, and the cat sits on top; Oliver, Alice and Ponver stand beside it, two arrows show that the gorge grows wider and narrower, and the lamp burns on the far side')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#efe3cd"/>', f'<path d="M34 62 h120 v120 h-120 Z" fill="none" stroke="#a4743f" stroke-width="9"/><path d="M34 182 L149 67" stroke="{RED}" stroke-width="7"/>']
b += [f'<circle cx="154" cy="62" r="34" fill="none" stroke="{INK}" stroke-width="4"/>', line(178, 86, 200, 108, INK, 7), text(94, 220, '7 / 5', 26)]
b += [f'<path d="M262 40 h76 v96 h-76 Z" fill="#a4743f" stroke="{INK}" stroke-width="1.6"/><path d="M250 136 h100 v14 h-100 Z M260 150 v52 M340 150 v52" fill="#bd9058" stroke="{INK}" stroke-width="2"/>', text(300, 100, '?', 44, '#fff'), text(300, 226, 'p / q', 24)]
save('play-still.svg', 420, 236, b, 'On the left a square frame with a brace that is a little too short, seen through a lens; on the right an empty chair with a question mark')
