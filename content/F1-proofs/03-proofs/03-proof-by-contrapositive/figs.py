"""The pictures of F1 3.3. The stones are counted in sums.py."""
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


def sitting(who, x, y, s, look, arm, hip, legs, seat=0):
    """A person who sits: the legs are cut off at the hip and drawn forward; seat is the height of the seat, 0 = the floor."""
    down = f'M2 {-seat-5} H26 V-3 H33' if seat else 'M2 -5 H38 v-7'
    return f'<clipPath id="sit-{who}"><rect x="-70" y="{-hip-160}" width="140" height="160"/></clipPath><g transform="translate({x} {y}) scale({s*look} {s})"><g transform="translate(0 {hip-seat})"><g clip-path="url(#sit-{who})">{person(who, 0, 0, 1, 1, arm)}</g></g><path d="{down}" fill="none" stroke="{legs}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>'


def coach(x, y, s=1.0, lit=False):
    """The end of the last coach with its three steps on the right; (x, y) is the point on the rail under the left end."""
    g = f'<rect x="-10" y="-176" width="196" height="118" rx="8" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M-10 -176 Q88 -206 186 -176 Z" fill="#26402c" stroke="{INK}" stroke-width="2"/><path d="M-10 -92 H186" stroke="{GOLD}" stroke-width="3"/>'
    g += ''.join(f'<rect x="{k}" y="-156" width="40" height="44" rx="4" fill="{LIT if lit else "#cfe0ea"}" stroke="{INK}"/>' for k in (12, 70, 128))
    g += f'<rect x="-10" y="-58" width="196" height="10" fill="#3b3a36"/><circle cx="50" cy="-26" r="24" fill="#59636c" stroke="{INK}" stroke-width="3"/><circle cx="50" cy="-26" r="6" fill="{INK}"/>'
    g += ''.join(f'<rect x="{186+i*16}" y="{-58+i*18}" width="30" height="7" fill="{WOOD}" stroke="{INK}"/>' for i in range(3))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def plank(x, y, w, turn=0, h=12, c=DECK, ink=True):
    """A plank with burnt letters on its side; (x, y) is the left end of its upper edge."""
    g = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
    if ink: g += f'<path d="M{w*.12:.1f} {h*.62:.1f} q3 -5 6 0 t6 0 t6 0 M{w*.12+26:.1f} {h*.62:.1f} q3 -5 6 0 t6 0 t6 0 t6 0" fill="none" stroke="#6b4423" stroke-width="1.5"/>' if w > 90 else ''
    return f'<g transform="translate({x} {y}) rotate({turn})">{g}</g>'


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



CLOUD = ((60, 26), (74, 30), (52, 22), (66, 28), (46, 20))


def cloud(x, y, w, c='#f6f4ef', o=.96):
    """A row of soft balls, w wide."""
    k, g, i = x, '', 0
    while k < x+w: a, h = CLOUD[i % 5]; g += f'<ellipse cx="{k}" cy="{y+(i*13 % 17)-8}" rx="{a}" ry="{h}" fill="{c}" opacity="{o}"/>'; k += a; i += 1
    return g


def stones(x, y, n, d, pairs=True):
    """n rows of n stones with side d: pairs lie along the rows, then along the last column; the last one gets a red ring."""
    b = [f'<rect x="{x-6}" y="{y-6}" width="{n*d+12}" height="{n*d+12}" rx="6" fill="#d8cfbb" stroke="{INK}" stroke-width="1.4"/>']
    for r in range(n):
        for c in range(0, n-1, 2): b += [f'<rect x="{x+c*d+2}" y="{y+r*d+2}" width="{2*d-4}" height="{d-4}" rx="5" fill="{BLUE}" stroke="{INK}" stroke-width="1"/>', line(x+c*d+d, y+r*d+4, x+c*d+d, y+r*d+d-4, INK, .8)]
    if n % 2:
        for r in range(0, n-1, 2): b += [f'<rect x="{x+(n-1)*d+2}" y="{y+r*d+2}" width="{d-4}" height="{2*d-4}" rx="5" fill="{YELLOW}" stroke="{INK}" stroke-width="1"/>', line(x+(n-1)*d+4, y+r*d+d, x+n*d-4, y+r*d+d, INK, .8)]
        b += [f'<rect x="{x+(n-1)*d+2}" y="{y+(n-1)*d+2}" width="{d-4}" height="{d-4}" rx="5" fill="#fff" stroke="{RED}" stroke-width="3.4"/>']
    return b


BLUE, YELLOW = '#9dbcd8', '#efc75e'

# ---- 1: the gap; the only plank that reaches across goes down
b = [f'<rect width="760" height="430" fill="{SKY}"/>', f'<path d="M0 330 H250 L244 380 L236 430 H0 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M548 430 L560 330 L550 194 H760 V430 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/><path d="M550 194 L566 178 H760 V194 Z" fill="#efe9da" stroke="{INK}" stroke-width="1.4"/>']
b += [line(580+i*32, 194, 591+i*30, 178, '#8b857a', 1.2) for i in range(6)]
b += [f'<path d="M14 330 L252 256 L252 270 L60 330 Z" fill="{DECK}" stroke="{INK}" stroke-width="1.4"/>', *(line(x, 330, x, 330-(x-14)*.311+8, '#8a6a44', 7) for x in (120, 180, 236))]
b += [plank(254, 254, 112, -6, 14, '#d6b07a', False), text(312, 284, 'n · n = 2 · k', 19)]
b += [f'<path d="M372 228 L560 160 L564 172 L376 240 Z" fill="#fffdf4" stroke="{INK}" stroke-width="1.6" stroke-dasharray="7 5"/>', arrow(540, 148, 392, 202, RED, 3, 13), text(446, 158, '?', 36, RED)]
b += [cloud(560, 40, 220), cloud(520, 78, 260), cloud(700, 122, 100, o=.86), cloud(572, 112, 40, o=.8), cloud(700, 176, 100, o=.8)]
b += [plank(588, 164, 104, 0, 13, '#d6b07a', False), text(640, 154, 'n = 2 · k', 19)]
b += [fog(760, 430, 384), person('alice', 86, 304, .92, 1, -20), ponver(170, 278, .92, 1, 12), cat(30, 326, .6)]
b += [f'<rect x="96" y="243" width="22" height="27" fill="#fffdf4" stroke="{INK}" stroke-width="1" transform="rotate(8 107 256)"/><circle cx="108" cy="252" r="3.4" fill="{ROCK2}"/>']
save('1-gap.svg', 760, 430, b, 'A wooden ramp ends in front of a gap; on its last plank stands n times n is 2 times k. On the other side a floor of stone lies higher up in the cloud, with the plank n is 2 times k. Between them a plank is drawn with broken lines, with an arrow that goes down')

# ---- 2: under the bridge
def under(x, y, w, s='', c=DECK, ink=INK, n=17):
    """A plank seen from below: its underside is a slanted face; (x, y) is the left end of the far edge."""
    g = f'<path d="M{x} {y} H{x+w} l-14 34 H{x-14} Z" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'
    return g+(text(x+w/2-7, y+23, s, n, ink) if s else ''.join(f'<path d="M{x+14+k} {y+14+(k//22 % 2)*3} q4 -6 8 0 t8 0" fill="none" stroke="#6b4423" stroke-width="1.6"/>' for k in range(0, int(w)-46, 22)))


b = [f'<rect width="760" height="440" fill="{SKY}"/>', cloud(-20, 26, 800, '#f6f4ef', .8)]
b += [f'<path d="M640 440 L652 330 L620 240 L634 168 L606 128 H760 V440 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.8"/><path d="M606 128 L616 112 H760 V128 Z" fill="#efe9da" stroke="{INK}" stroke-width="1.4"/><path d="M670 200 l40 8 M682 290 l46 6 M668 366 l52 8" stroke="{ROCK2}" stroke-width="3" fill="none"/>']
b += [under(14, 128, 86), under(104, 128, 86), under(194, 128, 86), line(40, 162, 40, 440, '#8a6a44', 9), line(150, 162, 150, 440, '#8a6a44', 9), line(40, 220, 150, 300, '#8a6a44', 6)]
b += [under(488, 128, 112, '2 · k + 1', '#d6b07a'), under(604, 140, 156, 'p · p = 2 · q · q', '#8f9190', '#fff')]
b += [line(222, 128, 222, 30, '#8a6a44', 8), line(216, 32, 462, 32, '#8a6a44', 8), line(222, 70, 268, 34, '#8a6a44', 5)]
b += [f'<path d="M108 70 L226 24 H436 Q446 24 446 34 V222" fill="none" stroke="#7d5a34" stroke-width="3"/><circle cx="436" cy="34" r="9" fill="#59636c" stroke="{INK}"/>']
b += [ponver(96, 126, .72, 1, -26), cat(166, 126, .5)]
b += [person('alice', 446, 316, 1.0, 1, 62), f'<path d="M446 206 L410 284 M446 206 L482 284" stroke="#7d5a34" stroke-width="2.4"/><path d="M404 282 H488 L478 330 H414 Z" fill="#b98a52" stroke="{INK}" stroke-width="1.6"/><path d="M408 296 H485 M411 311 H482" stroke="#7d5a34" stroke-width="2"/><rect x="400" y="277" width="92" height="9" rx="4" fill="#a4743f" stroke="{INK}" stroke-width="1.2"/>']
b += [f'<circle cx="497" cy="215" r="46" fill="{LIT}" opacity=".28"/><rect x="489" y="205" width="16" height="21" rx="4" fill="{LIT}" stroke="{INK}" stroke-width="1.4"/>', fog(760, 440, 396)]
save('2-basket.svg', 760, 440, b, 'Seen from under the bridge: Alice hangs in a coal basket on a rope that Ponver holds, and lifts a lantern; all planks show writing on their undersides, and on the old grey one at the rock stands in chalk p times p is 2 times q times q')

# ---- 3: seven rows and six rows
b = ['<rect width="700" height="330" fill="#fffdf7"/>', *stones(40, 24, 7, 36), *stones(410, 42, 6, 36)]
b += [text(166, 312, '7 · 7 = 2 · 24 + 1', 23), text(518, 312, '6 · 6 = 2 · 18', 23)]
save('3-corner.svg', 700, 330, b, 'On the left seven rows of seven stones: blue pairs along the rows, yellow pairs in the last column, and one stone in the corner with a red ring. On the right six rows of six stones, all in blue pairs')


# ---- 4: four planks between two shores
def ribbon(y, left, right, c, back=False, under=False):
    a, z = (560, 180) if back else (180, 560)
    g = f'<rect x="150" y="{y}" width="440" height="40" rx="4" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'+arrow(a, y+20, z, y+20, INK, 2.6, 11)
    g += ''.join(f'<rect x="{x-w/2}" y="{y+5}" width="{w}" height="30" rx="4" fill="#fffdf4" stroke="{INK}" stroke-width="1"/>'+text(x, y+27, s, 20) for x, s, w in ((236, left, 76), (504, right, 76)))
    return g


b = ['<rect width="740" height="306" fill="#fffdf7"/>', f'<path d="M0 0 H112 L104 90 L118 170 L108 306 H0 Z M740 0 H628 L640 100 L624 190 L634 306 H740 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/>']
b += [text(54, 162, 'P', 40, '#fff'), text(690, 162, 'Q', 40, '#fff')]
b += [ribbon(22, 'P', 'Q', '#d6b07a'), ribbon(92, 'P', 'Q', '#cfd8dc', True), ribbon(162, '¬P', '¬Q', '#cfd8dc'), ribbon(232, '¬P', '¬Q', '#d6b07a', True)]
save('4-shores.svg', 740, 306, b, 'Four planks between the shore P and the shore Q: from P to Q, from Q to P, from not P to not Q, and from not Q to not P. The first and the last have the same colour of wood, the two in the middle are grey')

# ---- 5: Wednesday evening, seven rows on each side of the rails, seen from above the needle
b = ['<defs><linearGradient id="eve" x2="0" y2="1"><stop offset="0" stop-color="#4f5877"/><stop offset="1" stop-color="#c08f86"/></linearGradient></defs>', '<rect width="760" height="460" fill="url(#eve)"/>']
P = [(196, 330), (300, 196), (560, 196), (664, 330)]                      # the floor: the four corners, front left, back left, back right, front right
mix = lambda p, q, t: (p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t)
deep = lambda i: i*1.55/(i*.55+14)                                        # row lines come closer together at the back
b += [f'<path d="M196 330 H664 L640 392 L650 460 H206 L216 396 Z" fill="#6f6470" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M{P[0][0]} {P[0][1]} L{P[1][0]} {P[1][1]} H{P[2][0]} L{P[3][0]} {P[3][1]} Z" fill="#efe9da" stroke="{INK}" stroke-width="1.6"/>']
b += [line(*mix(P[0], P[3], i/14), *mix(P[1], P[2], i/14), '#8b857a', .9) for i in range(1, 14)]+[line(*mix(P[0], P[1], deep(i)), *mix(P[3], P[2], deep(i)), '#8b857a', .9) for i in range(1, 14)]
L7, R7 = mix(P[0], P[1], deep(7)), mix(P[3], P[2], deep(7))
b += [f'<path d="M0 {L7[1]-6:.1f} H{L7[0]:.1f} V{L7[1]+8:.1f} H0 Z" fill="{DECK}" stroke="{INK}" stroke-width="1.2"/>', *(line(40+i*62, L7[1]+8, 40+i*62, 460, '#6d5236', 8) for i in range(3)), rails(0, int(R7[0]), int(L7[1]))]
b += [fog(760, 460, 408, '#8d8796', .85)]
b += [f'<path d="M70 {L7[1]-8:.1f} L90 {L7[1]-112:.1f} H196 L176 {L7[1]-8:.1f} Z" fill="none" stroke="#8a6a44" stroke-width="8" stroke-linejoin="round"/>']
b += [cat(120, L7[1]-6, .62), person('oliver', 372, 214, .74, 1, 40), person('alice', 330, 216, .74, 1, 10), ponver(268, 306, .9, -1, 26), vernaxa(520, 322, .92, 1, 30)]
b += [f'<path d="M700 460 L712 330 L704 262 H760 V460 Z" fill="#393541" stroke="{INK}" stroke-width="1.4"/><circle cx="730" cy="236" r="34" fill="{LIT}" opacity=".2"/><circle cx="730" cy="236" r="16" fill="{LIT}" opacity=".42"/><circle cx="730" cy="236" r="6.5" fill="{LIT}"/>']
b += [cloud(120, 40, 260, '#e9e4e6', .85), cloud(440, 58, 300, '#e9e4e6', .85)]
save('5-rails.svg', 760, 460, b, 'Evening on the needle: a square floor with fourteen rows of stones, the rails run across the middle with seven rows on each side; the frame of the deck in front of it leans, with the cat under it, and a lamp burns on the far side')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e4ecef"/>', plank(30, 26, 360, 0, 44, '#d6b07a', False), text(210, 55, 'P → Q', 24)]
b += [f'<rect x="{30+(i % 2)*184}" y="{104+(i//2)*58}" width="176" height="44" rx="5" fill="#fffdf4" stroke="{RED if i == 3 else INK}" stroke-width="{2.6 if i == 3 else 1.2}"/>'+text(118+(i % 2)*184, 133+(i//2)*58, s, 21) for i, s in enumerate(('Q → P', '¬P → ¬Q', '¬P → Q', '¬Q → ¬P'))]
save('play-still.svg', 420, 236, b, 'A plank with the sentence if P then Q, and under it four slips; the slip if not Q then not P has a red edge')
