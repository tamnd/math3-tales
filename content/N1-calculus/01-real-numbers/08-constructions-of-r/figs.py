"""The pictures of N1 1.8. Alice searches for the glove at 1.36, so the answers are: behind 1, before 3/2, behind 5/4."""
from math import sin, sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

ROPE, TWIST, EDGE, DARK, IRON, TIN, SNOW = '#d9c49a', '#c0a873', '#8a7348', '#7a5c36', '#55606a', '#9aa6ad', '#f4f6f4'
FENOTH = ('officer', dict(coat='#2b4a8a', hair='#b9b4aa', h=126))
MAKER = ('clara', dict(coat='#5b6b3f', hair='#b8703a', h=112))
HUSBAND = ('bernard', dict(coat='#7b8a92', hair='#cfc9bd', legs='#4a4238', h=150))
KEEPER = ('bernard', dict(coat='#8a5a2b', hair='#8b8579', h=118))
AUNTS = ('clara', dict(coat='#7a3f52', hair='#a39d92', h=106)), ('clara', dict(coat='#3f6470', hair='#d0cabd', h=110))
R2, GLOVE = sqrt(2), 1.36


def rope(x, y, w, h=26, turn=1):
    g = f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{ROPE}" stroke="{EDGE}" stroke-width="1.5"/>'
    u = x+6
    while u < x+w-14:
        g += line(u, y+h-2, u+13, y+2, TWIST, 1.4) if turn > 0 else line(u, y+2, u+13, y+h-2, TWIST, 1.4)
        u += 17
    return g


def frac(x, y, t, c=INK, s=14):
    """A fraction as a/b, or a whole number."""
    if '/' not in t: return text(x, y+5, t, s+2, c)
    p, q = t.split('/')
    w = 4.5*max(len(p), len(q))+3
    return text(x, y-3, p, s, c)+line(x-w, y+1, x+w, y+1, c, 1.3)+text(x, y+s, q, s, c)


def glove(x, y, c=GOLD, s=1.0):
    """A glove that lies with its opening at (x, y)."""
    return f'<path d="M{x} {y} l{-9*s} {-10*s} v{-13*s} q0 {-5*s} {5*s} {-5*s} h{8*s} q{5*s} 0 {5*s} {5*s} v{3*s} l{5*s} {-3*s} q{4*s} {s} {s} {5*s} l{-6*s} {9*s} Z" fill="{c}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'


def coil(x, y, turn):
    """A rope on a sledge; (x, y) is the middle of the runners."""
    g = f'<path d="M{x-74} {y-8} q-6 8 4 8 H{x+66} q14 0 16 -16" fill="none" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/><rect x="{x-68}" y="{y-20}" width="136" height="8" fill="{WOOD}" stroke="{INK}"/>'
    for i in range(4):
        w, h = 122-10*i, 17
        g += f'<rect x="{x-w/2}" y="{y-37-17*i}" width="{w}" height="{h}" rx="8" fill="{ROPE}" stroke="{EDGE}" stroke-width="1.6"/>'
        for u in range(int(x-w/2)+8, int(x+w/2)-14, 13): g += line(u, y-(23 if turn > 0 else 34)-17*i, u+9, y-(34 if turn > 0 else 23)-17*i, TWIST, 1.5)
    return g+f'<ellipse cx="{x}" cy="{y-89}" rx="34" ry="6" fill="#a58f61" stroke="{EDGE}"/>'


def dog(x, y, c='#8f8577', s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-17 -15 q-9 -3 -8 -13" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/><rect x="-18" y="-22" width="32" height="13" rx="6" fill="{c}"/>'
            f'<path d="M10 -20 l5 -13 l4 4 l9 3 l-1 6 l-9 2 Z" fill="{c}"/>'+''.join(line(u, -11, u, 0, c, 4) for u in (-14, -8, 6, 11))+f'<circle cx="19" cy="-26" r="1.3" fill="{INK}"/></g>')


def reeds(x, y, s=1.0, n=9):
    g = ''
    for i in range(n):
        u = x+(i-n/2)*6*s; h = (24+7*sin(i*2.3))*s; lean = 3*sin(i*1.7+1)*s
        g += line(u, y, u+lean, y-h, '#a08f55', 2*s)
        if i % 2: g += f'<ellipse cx="{u+lean:.1f}" cy="{y-h:.1f}" rx="{1.9*s:.1f}" ry="{5*s:.1f}" fill="#7a4a2b"/>'
    return g


# ---- 1: two sledges on the pier before sunrise
b = ['<rect width="760" height="380" fill="#5d7490"/>', '<rect y="96" width="760" height="70" fill="#8d9cae"/>', '<path d="M0 132 C140 108 260 128 400 116 C540 106 660 128 760 116 V170 H0 Z" fill="#c4ced6"/>', '<rect y="160" width="760" height="74" fill="#86a9bb"/>']
b += [f'<path d="M{x} {y} q7 -5 14 0 t14 0" fill="none" stroke="#dcebf1" stroke-width="2"/>' for x, y in ((60, 184), (210, 204), (330, 180), (520, 208), (650, 186))]
b += [f'<path d="M0 232 C160 224 300 236 460 228 C600 222 700 232 760 228 V380 H0 Z" fill="{SNOW}"/>']
b += ['<ellipse cx="386" cy="318" rx="150" ry="30" fill="#f8e7a8" opacity=".55"/>', line(386, 322, 386, 96, INK, 5), f'<path d="M372 96 h28 l-5 -24 h-18 Z" fill="#f8e08a" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M366 72 h40 l-20 -14 Z" fill="{IRON}"/>', f'<circle cx="402" cy="206" r="13" fill="none" stroke="{GOLD}" stroke-width="5"/>', line(386, 193, 402, 193, INK, 4)]
b += [coil(212, 322, 1), coil(566, 322, -1)] + [f'<rect x="{x}" y="262" width="26" height="34" fill="#fffdf7" stroke="{INK}" transform="rotate({r} {x+13} 279)"/>'+''.join(line(x+5, y, x+21, y, '#a9a291', 1.6) for y in (270, 277))+line(x+9, 288, x+21, 288, RED, 2.6) for x, r in ((199, -5), (553, 4))]
b += [person(MAKER, 118, 326, .92, 1, 60), person(HUSBAND, 662, 330, .92, -1, 40), person('oliver', 308, 336, .92, -1, 30), person('alice', 462, 336, .92, 1, 30), person(FENOTH, 386, 340, .92, 1, 5)]
b += [person(AUNTS[0], 34, 330, .8, 1, 10), person(AUNTS[1], 72, 340, .8, 1, 10), dog(716, 338, '#6f675c'), dog(738, 354, '#a39278'), dog(700, 362, '#8f8577'), cat(438, 352, .6, look=-1)]
save('1-ropes.svg', 760, 380, b, 'A pier in the snow before sunrise. Under a lamp with one iron ring stands the ferrywoman. On the left and on the right is a sledge with a thick coil of rope, wound in opposite directions, each with the same bill. The rope makers, the children, two aunts, some dogs and a black cat stand beside them')

# ---- 2: the same answers on two ropes that run in opposite directions
b = []
U, L = (lambda v: 40+300*v), (lambda v: 720-318*v)
b += [rope(24, 74, 632), rope(68, 250, 668, turn=-1)]
for f, side in ((lambda v: U(v), 0), (lambda v: L(v), 1)):
    y = (74, 250)[side]
    for v, t, c in ((0, '0', INK), (1, '1', RED), (1.5, '3/2', BLUE), (1.25, '5/4', RED), (2, '2', INK)):
        b += [line(f(v), y-5, f(v), y+31, c, 3 if c != INK else 1.6), frac(f(v), y+46 if side else y-29, t, c, 14)]
    if side: b += [f'<rect x="{f(1.5):.1f}" y="{y-3}" width="{f(1.25)-f(1.5):.1f}" height="32" fill="{GOLD}" opacity=".5"/>', text((f(1.5)+f(1.25))/2, y+20, '?', 22)]
    else: b += [glove(f(GLOVE), y+3)]
for v, c in ((1, RED), (1.25, RED), (1.5, BLUE)): b.append(line(U(v), 108, L(v), 242, c, 1.5, 'stroke-dasharray="5 5"'))
b += [arrow(U(.3), 140, U(.62), 140, INK, 2.4, 9), arrow(L(.3), 216, L(.62), 216, INK, 2.4, 9)]
save('2-answers.svg', 760, 330, b, 'Two ropes. On the upper one the numbers go from left to right, on the lower one from right to left and a bit further apart. A glove lies on the upper rope between 5/4 and 3/2. Dashed lines lead from each mark to the same mark below, and there a gold piece between 5/4 and 3/2 is left')

# ---- 3: the piles, once at the half and once at the landing
b = []
for row, (name, lows, highs) in enumerate((('1/2', ('0', '1/4', '1/3', '2/5', '3/7'), ('1/2', '4/7', '3/5', '2/3', '1')), ('√2', ('0', '1', '5/4', '7/5', '41/29'), ('99/70', '17/12', '3/2', '5/3', '2')))):
    y = 118+190*row
    b += [f'<path d="M34 {y+38} C70 {y-34} 260 {y-46} 344 {y+38} Z" fill="{RED}" opacity=".13"/>', f'<path d="M416 {y+38} C500 {y-46} 690 {y-34} 726 {y+38} Z" fill="{BLUE}" opacity=".12"/>', line(24, y+40, 736, y+40, EDGE, 3)]
    b += [frac(70+58*i, y+8, t, RED, 16) for i, t in enumerate(lows)]
    b += [frac(446+(30 if row and i else 0)+(58 if not row else 52)*i, y+8, t, BLUE, 16) for i, t in enumerate(highs)]
    b += [f'<path d="M380 {y+38} v-62 c13 6 17 32 0 62 Z" fill="#dfe6ea" stroke="{INK}" stroke-width="1.5"/>', f'<rect x="376" y="{y-62}" width="13" height="40" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>']
    b.append(text(380, y-76, name, 22) if row else frac(380, y-88, name, INK, 17))
    if row == 0: b.append(f'<circle cx="446" cy="{y+10}" r="25" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
save('3-piles.svg', 760, 370, b, 'Two rows of fractions, each with a knife in the middle. Above, the knife stands at one half, the fractions below it make a red pile, and the half itself is the first of the blue pile and has a ring round it. Below, the knife stands at the square root of two, and neither pile has an end at the knife')

# ---- 4: the bolt
b = ['<rect width="760" height="400" fill="#f3d9bd"/>', '<rect y="80" width="760" height="70" fill="#f0bf95"/>', '<circle cx="560" cy="150" r="26" fill="#ee9a55"/>', '<path d="M0 142 C120 124 240 140 420 130 V176 H0 Z" fill="#e8edf0"/>', '<rect y="168" width="760" height="232" fill="#9cc4d3"/>']
b += [f'<path d="M{x} {y} q7 -5 14 0 t14 0" fill="none" stroke="#e8f4f8" stroke-width="2"/>' for x, y in ((30, 210), (120, 260), (60, 330), (240, 372), (330, 200), (30, 380))] + [f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.3:.0f}" fill="#fff" opacity=".55"/>' for x, y, r in ((90, 236, 80), (250, 216, 90), (180, 350, 100), (370, 384, 70))]
b += [f'<path d="M470 400 V262 C520 240 640 246 760 232 V400 Z" fill="{SNOW}"/>', f'<rect x="444" y="296" width="190" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>'] + [f'<rect x="{x}" y="312" width="10" height="60" fill="{DARK}"/>' for x in (456, 540, 616)]
b += [line(0, 212, 660, 212, INK, 9), line(0, 212, 660, 212, ROPE, 6), f'<rect x="648" y="190" width="16" height="106" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M126 296 H436 L420 326 H142 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>'] + [line(x, 296, x, 146, IRON, 3) for x in range(146, 380, 26)] + [f'<path d="M106 146 L146 110 H410 L450 146 Z" fill="{TIN}" stroke="{INK}" stroke-width="1.8"/>', '<path d="M112 146 q10 10 24 2 t30 0 t30 1 t34 -1 t36 1 t34 -1 t36 1 t34 -1 t34 0 t32 -2 L410 110 H146 Z" fill="#fff" opacity=".55"/>']
b += [person(FENOTH, 178, 296, .98, 1, 25), f'<rect x="222" y="198" width="8" height="42" rx="3" fill="{IRON}" transform="rotate(16 226 220)"/>', f'<circle cx="221" cy="198" r="6" fill="{RED}"/>', person('abel', 258, 296, .98, 1, 10), person('oliver', 312, 296, .98, 1, 30), person('alice', 368, 296, .98, 1, 38)]
b += [f'<rect x="398" y="150" width="34" height="146" fill="{IRON}" fill-opacity=".45" stroke="{IRON}" stroke-width="4"/>', line(415, 152, 415, 294, IRON, 2.4), f'<circle cx="440" cy="234" r="11" fill="none" stroke="{GOLD}" stroke-width="5"/>', f'<circle cx="462" cy="234" r="11" fill="none" stroke="{GOLD}" stroke-width="5"/>', line(473, 234, 476, 298, IRON, 5), line(404, 234, 482, 234, INK, 7), line(404, 234, 482, 234, '#c9d2d6', 4), f'<path d="M408 234 v-12" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>']
b += [reeds(700, 300, 1.3, 11), reeds(740, 330, 1.2, 8), line(604, 296, 604, 186, INK, 3), f'<rect x="596" y="166" width="16" height="22" fill="#f8e08a" stroke="{INK}" stroke-width="1.5"/>', person(KEEPER, 560, 296, .98, -1, 12), f'<ellipse cx="518" cy="222" rx="17" ry="5" fill="{INK}"/>', line(520, 222, 536, 225, INK, 4), cat(500, 296, .62, look=-1)]
save('4-landing.svg', 760, 400, b, 'The ferry with the tin roof stands at the landing in the evening light. A bolt goes from its iron door through two brass rings, and Alice has her hand on it. The ferrywoman has the lever, Oliver and the professor wait behind the door. On the landing stand the lamp keeper with a pan and the black cat')

# ---- 5: two strips with the same dot
b, D = [], .35
for y, w, side in ((56, 440, RED), (150, 660, GREEN)):
    X = [40+w*i/8 for i in range(9)]
    b += [f'<rect x="40" y="{y}" width="{w}" height="38" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>', text(40, y+58, '0', 15), text(40+w, y+58, '1', 15)]
    b += [line(X[4], y, X[4], y+38, BLUE, 2.6), line(X[2], y, X[2], y+38, BLUE, 2.2), line(X[3], y, X[3], y+38, BLUE, 1.8), frac(X[4], y+53, '1/2', BLUE, 13), frac(X[2], y+53, '1/4', BLUE, 13), frac(X[3], y+53, '3/8', BLUE, 13)]
    b += [f'<rect x="{X[2]:.1f}" y="{y+1}" width="{X[3]-X[2]:.1f}" height="36" fill="{GOLD}" opacity=".3"/>', f'<circle cx="{40+w*D:.1f}" cy="{y+19}" r="6" fill="{side}"/>', text(40+w*D, y-10, '7' if w == 440 else '10½', 17, side)]
save('5-strips.svg', 740, 236, b, 'Two strips of paper, one of 20 and one of 30 centimetres. On both there are lines at one half, one quarter and three eighths, and a dot between one quarter and three eighths. On the short strip it is at 7 centimetres, on the long one at 10 and a half')

# ---- the still of the play
b = [f'<rect width="640" height="250" fill="{PAPER}"/>', rope(20, 66, 560, 24), rope(28, 176, 596, 24, -1)]
P, Q = (lambda v: 40+260*v), (lambda v: 610-278*v)
b += [f'<rect x="{Q(1.5):.1f}" y="172" width="{Q(1)-Q(1.5):.1f}" height="32" fill="{BLUE}" opacity=".35"/>', text((Q(1.5)+Q(1))/2, 196, '?', 24)]
for v, t, c in ((0, '0', INK), (1, '1', RED), (1.5, '3/2', BLUE), (2, '2', INK)):
    b += [line(P(v), 62, P(v), 94, c, 2.6), line(Q(v), 172, Q(v), 204, c, 2.6), frac(P(v), 110, t, c), frac(Q(v), 222, t, c)]
b += [glove(P(R2), 68, s=1.2), arrow(P(.3), 140, P(.6), 140, INK, 2.4, 9), arrow(Q(.3), 140, Q(.6), 140, INK, 2.4, 9)]
save('play-still.svg', 640, 250, b, 'Two ropes that run in opposite directions. A glove lies on the upper one behind 1 and before 3/2. On the lower one the piece between 1 and 3/2 is blue and has a question mark')
