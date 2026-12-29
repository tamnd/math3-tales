"""The pictures of F1 3.1. The planks and what they lie on are the ones of sums.py."""
from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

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


def heap(x, y, w, rows, turn=0):
    """A heap of planks, seen from the side; (x, y) is the left end of its foot."""
    g = ''
    for r in range(rows):
        d = (r*37 % 11)-5
        g += f'<rect x="{x+d+r*1.5:.1f}" y="{y-(r+1)*8}" width="{w-r*3}" height="8" fill="{("#c99f66", "#bd9058", "#d6b07a")[r % 3]}" stroke="{INK}" stroke-width=".9"/>'
    return g


def tree(x, y, s=1.0, c='#7f9a5c'): return f'<rect x="{x-1.5*s:.1f}" y="{y-10*s:.1f}" width="{3*s:.1f}" height="{10*s:.1f}" fill="{WOOD}"/>'+''.join(f'<circle cx="{x+a*s:.1f}" cy="{y-b*s:.1f}" r="{r*s:.1f}" fill="{c}"/>' for a, b, r in ((-5, 13, 6), (5, 13, 6), (0, 19, 7)))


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


# ---- 1: Monday morning at the edge
b = gorge(760, 430, 262, 430, 640)
b += [tree(x, 256, s) for x, s in ((664, .7), (682, .9), (704, .75), (728, 1), (748, .8))]
b += [f'<path d="M-6 262 H350 L350 250 H-6 Z" fill="{GRASS}"/>', rails(0, 446, 254), coach(-70, 254, .98)]
b += [heap(214, 250, 128, 17), vernaxa(170, 262, 1.02, 1, 12), f'<circle cx="215" cy="180" r="8" fill="{GOLD}" stroke="{INK}"/><path d="M215 180 v-5 M215 180 l4 2" stroke="{INK}" stroke-width="1.4"/>']
b += [ponver(372, 262, 1.02, 1, -48), person('oliver', 418, 262, 1.04, 1, 14), person('alice', 306, 262, 1.04, 1, 20)]
b += [plank(500, 262, 118, 62, 13), *(f'<path d="M{x} {y} q{k} -16 {k*2.2:.0f} -34" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 6"/>' for x, y, k in ((500, 246, -8), (520, 238, -7)))]
b += [plank(396, 257, 58, 0, 7, '#b5a283', False), fog(760, 430, 372), cat(118, 262, .62)]
save('1-edge.svg', 760, 430, b, 'A deep gorge with fog at the bottom; on the left stand the last coach of the train, the guard with her watch, a high heap of planks, a broad man with a beard and an apron, Alice, and Oliver at the edge with his hands stretched out; a plank tips and falls into the gorge; the trees on the far side are as small as parsley')


# ---- 2: one plank walks
def lump(x, y, c='#fffdf7'): return f'<path d="M{x} {y-20} l7 -6 h26 l-7 6 Z" fill="#fff" stroke="{INK}"/><path d="M{x+26} {y-20} l7 -6 v20 l-7 6 Z" fill="#e2dccb" stroke="{INK}"/><rect x="{x}" y="{y-20}" width="26" height="20" fill="{c}" stroke="{INK}"/>'


b = ['<rect width="740" height="360" fill="#fffdf7"/><rect x="8" y="8" width="352" height="344" rx="10" fill="#efe3cd"/><rect x="372" y="8" width="360" height="344" rx="10" fill="#dde4e4"/>', f'<rect x="20" y="292" width="328" height="12" fill="{WOOD}" stroke="{INK}"/>']
for i, k in enumerate((4, 5, 6)): b += [lump(34+i*44, 292-j*20, '#f3d58a' if j == 5 else PAPER) for j in range(k)]+[text(48+i*44, 330, str(k), 22)]
for i in range(3): b += [lump(214+i*44, 292-j*20, '#f3d58a' if (i, j) == (0, 4) else PAPER) for j in range(5)]+[text(228+i*44, 330, '5', 22)]
b += [f'<path d="M136 160 C126 122 62 122 52 192" fill="none" stroke="{RED}" stroke-width="3"/><polygon points="51,200 44,186 59,187" fill="{RED}"/>', arrow(174, 240, 204, 240, INK, 3, 12)]
for i in range(3):
    x = 396+i*52
    b += [f'<rect x="{x}" y="{178-i*17+j*17}" width="40" height="17" fill="{"#f3d58a" if i == 2 and j == 0 else DECK}" stroke="{INK}"/>' for j in range(10+i)]
    x = 570+i*52
    b += [f'<rect x="{x}" y="{161+j*17}" width="40" height="17" fill="{"#f3d58a" if i == 0 and j == 0 else DECK}" stroke="{INK}"/>' for j in range(11)]
b += [f'<path d="M520 138 C508 96 426 98 416 162" fill="none" stroke="{RED}" stroke-width="3"/><polygon points="415,171 408,157 423,158" fill="{RED}"/>', line(562, 160, 724, 160, BLUE, 2.4, 'stroke-dasharray="6 5"'), arrow(548, 200, 566, 200, INK, 3, 11)]
b += ['<clipPath id="right"><rect x="372" y="8" width="360" height="344" rx="10"/></clipPath><g clip-path="url(#right)"><g transform="translate(366 0)">'+fog(372, 360, 262, '#eef1f0', 1)+'</g></g>']
b += [text(416, 60, 'n', 21, extra='font-style="italic"')]
b += [text(x, 60, s, 21) for x, s in ((468, 'n+1'), (520, 'n+2'))]+[text(590+i*52, 60, 'n+1', 21) for i in range(3)]
save('2-legs.svg', 740, 360, b, 'On the left three towers of sugar lumps with 4, 5 and 6 lumps; the top lump of the third walks to the first, and then each tower has 5; on the right the same with three heaps of planks whose feet are in the fog, n, n+1 and n+2, and afterwards n+1 three times')


# ---- 3: the six planks
def board(x, y, w, n, inside):
    """A numbered plank of the stack; (x, y) is its upper left corner."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="44" fill="{DECK}" stroke="{INK}" stroke-width="1.6"/><path d="M{x+44} {y+38} H{x+w-10} M{x+50} {y+6} H{x+w-30}" stroke="#b58a50" stroke-width="1.4"/><circle cx="{x+22}" cy="{y+22}" r="14" fill="{PAPER}" stroke="{INK}"/>{text(x+22, y+28, str(n), 18)}{inside}'


def nail(x, y): return f'<path d="M{x} {y+3} V{y+66}" stroke="#4b5258" stroke-width="3.4"/><path d="M{x-6} {y+2} H{x+6}" stroke="#4b5258" stroke-width="4"/>'


def bars(x, y, ks): return ''.join(f'<rect x="{x+i*13}" y="{y-k*3.4:.1f}" width="9" height="{k*3.4:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width=".9"/>' for i, k in enumerate(ks))


b = ['<rect width="740" height="360" fill="#e4ecef"/>', f'<path d="M0 294 H300 V250 H520 V206 H740 V360 H0 Z" fill="{ROCK}" stroke="{INK}" stroke-width="2"/>', *(f'<path d="M{x} {y} l34 7 m-20 12 l40 5" stroke="{ROCK2}" stroke-width="2.4" fill="none"/>' for x, y in ((60, 334), (210, 332), (360, 280), (460, 312), (580, 226), (660, 262), (560, 316)))]
b += [board(36, 250, 252, 1, text(180, 279, 'n,  n+1,  n+2', 21)), board(66, 206, 224, 3, text(221, 234, 'n+1, n+1, n+1', 18))]
b += [board(312, 206, 198, 2, bars(388, 242, (4, 7))+bars(440, 242, (5, 6))+f'<path d="M404 215 q-6 -4 -10 5" fill="none" stroke="{RED}" stroke-width="2.4"/>'+text(429, 238, '=', 20))]
b += [board(118, 162, 382, 4, text(320, 191, '3 · (n+1)', 22)), board(530, 162, 186, 5, ''.join(f'<rect x="588" y="{172+j*8}" width="38" height="6" fill="{PAPER}" stroke="{INK}" stroke-width=".9"/>' for j in range(3))+text(662, 191, '3 · k', 21))]
b += [board(230, 118, 448, 6, ''.join(f'<rect x="{318+i*44}" y="{128+j*8}" width="32" height="6" fill="{PAPER}" stroke="{INK}" stroke-width=".9"/>' for i in range(5) for j in range(3))+text(560, 147, '+ ...', 22))]
b += [nail(276, 112), nail(633, 112), nail(160, 160), nail(478, 160), nail(284, 202)]
save('3-stack.svg', 740, 360, b, 'Six numbered planks on a rock with three steps; the planks 1, 2 and 5 lie on the rock; 3 lies on 1, 4 lies on 2 and 3, and 6 lies on 4 and 5; nails go through each plank into the ones below it')

# ---- 4: Monday evening
b = gorge(760, 400, 262, 420, 640, '#2b3350', True)
b += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="#e8e6da"/>' for x, y in ((420, 40), (470, 92), (530, 34), (590, 76), (640, 28), (700, 60), (740, 110), (560, 130), (450, 150), (350, 30))]
b += [rails(0, 436, 254), coach(-20, 254, 1.16, True), f'<circle cx="668" cy="238" r="26" fill="{LIT}" opacity=".18"/><circle cx="668" cy="238" r="12" fill="{LIT}" opacity=".4"/><circle cx="668" cy="238" r="4.4" fill="{LIT}"/>']
b += [f'<path d="M{434+i*26} 262 V400" stroke="#8a6a44" stroke-width="9"/>' for i in range(3)]+[line(430, 300, 492, 330, '#8a6a44', 6), line(430, 340, 492, 312, '#8a6a44', 6), f'<rect x="396" y="254" width="104" height="11" fill="{DECK}" stroke="{INK}"/>']
b += [sitting('alice', 214, 260, 1.05, 1, 12, 34, '#7a4a2b', 58), sitting('oliver', 252, 258, 1.05, 1, -30, 40, '#4a4a55', 34), person('abel', 300, 260, 1.04, 1, 6)]
b += [heap(336, 252, 52, 6), ponver(408, 256, .98, -1, -18), cat(476, 254, .62), fog(760, 400, 352, '#5a6078', .8)]
save('4-lamp.svg', 760, 400, b, 'Night at the gorge; Oliver and Alice sit on the steps of the coach, the professor stands beside them, Ponver counts planks beside the first trestle, whose feet are in the fog, and the cat sits at the end of it; on the far side burns one tiny light')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e4ecef"/>', f'<path d="M0 196 H150 V170 H420 V236 H0 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/>']
for x, y, w, n in ((14, 170, 128, 'C'), (30, 144, 116, 'E'), (158, 144, 116, 'A'), (62, 118, 200, 'F'), (290, 144, 116, 'D')):
    b.append(f'<rect x="{x}" y="{y}" width="{w}" height="26" fill="{DECK}" stroke="{INK}" stroke-width="1.4"/><circle cx="{x+15}" cy="{y+13}" r="9.5" fill="{PAPER}" stroke="{INK}"/>'+text(x+15, y+18, n, 14)+f'<path d="M{x+34} {y+16} q4 -7 8 0 t8 0 t8 0 t8 0 t8 0" fill="none" stroke="#6b4423" stroke-width="1.6"/>')
b += [f'<g transform="translate(150 64) rotate(-7)"><rect width="206" height="26" fill="#f3d58a" stroke="{INK}" stroke-width="1.4"/><circle cx="15" cy="13" r="9.5" fill="{PAPER}" stroke="{INK}"/>{text(15, 18, "B", 14)}<path d="M36 16 q4 -7 8 0 t8 0 t8 0 t8 0 t8 0 t8 0 t8 0" fill="none" stroke="#6b4423" stroke-width="1.6"/></g><path d="M206 0 V58 M206 0" stroke="{WOOD}" stroke-width="3"/>', text(320, 112, '?', 30, RED)]
save('play-still.svg', 420, 236, b, 'Planks with the letters A to F; five of them lie on a rock or on each other, and the plank B hangs on a rope above them with a question mark')
