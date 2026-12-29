"""The pictures of A1 1.7. The two messages are the lists of sums.py, and a black button is a long flash."""
from math import acos, cos, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save

ROOM, BOARD, DARK = '#efe3cb', '#b98d58', '#7c5d38'
WED = [int(c) for c in '0010001000 0011011000 0011111000 0010101000 0011111001 0001110001 0011111001 0111111101 0111111110 0110110000' if c in '01']
MOVED = [35, 40, 49, 50, 59, 60, 69, 70, 79]
THU = [1-c if i in MOVED else c for i, c in enumerate(WED)]


def button(x, y, long, r):
    c, d = ('#2f2e2b', '#8d8a83') if long else (PAPER, '#a39c8b')
    g = f'<ellipse cx="{x+r*.08:.1f}" cy="{y+r*.16:.1f}" rx="{r}" ry="{r}" fill="{DARK}" opacity=".45"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1"/>'
    return g+''.join(f'<circle cx="{x+u*r*.24:.1f}" cy="{y+v*r*.24:.1f}" r="{r*.11:.1f}" fill="{d}"/>' for u in (-1, 1) for v in (-1, 1))


def mint(x, y, r):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1"/>'
    for k in range(6):
        a = k*1.0472
        g += f'<path d="M{x} {y} Q{x+r*.7*cos(a):.1f} {y+r*.7*sin(a):.1f} {x+r*.96*cos(a+.5):.1f} {y+r*.96*sin(a+.5):.1f} Q{x+r*.5*cos(a+.7):.1f} {y+r*.5*sin(a+.7):.1f} {x} {y} Z" fill="{RED}"/>'
    return g


def lay(page, x, y, wide, step, r, last='button'):
    """The buttons of a page in rows; (x, y) is the middle of the first one."""
    g = ''
    for i, c in enumerate(page):
        u, v = x+step*(i % wide), y+step*(i//wide)
        if i == 99 and last == 'empty':
            g += f'<circle cx="{u}" cy="{v}" r="{r}" fill="none" stroke="{PAPER}" stroke-width="1.6" stroke-dasharray="4 4"/>'
        else:
            g += mint(u, v, r) if i == 99 and last == 'mint' else button(u, v, c, r)
    return g


def board(x, y, w, h):
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{BOARD}" stroke="{INK}" stroke-width="2"/>'
    return g+''.join(line(x+14, y+h*k/5, x+w-14, y+h*k/5, '#a57c49', 1.4) for k in range(1, 5))


# ---- 1: one, two, three and a hundred numbers
b = [f'<rect width="760" height="200" fill="{ROOM}"/>']+[line(x, 24, x, 176, '#d8c8a6', 2) for x in (190, 380, 570)]
b += [line(26, 110, 166, 110, INK, 2.4)]+[line(x, 104, x, 116, INK, 1.8) for x in range(36, 166, 20)]+[f'<circle cx="116" cy="110" r="8" fill="{BLUE}"/>']
b += [arrow(222, 160, 356, 160, INK, 2.4, 11), arrow(222, 160, 222, 36, INK, 2.4, 11), line(222, 82, 306, 82, BLUE, 1.8, 'stroke-dasharray="5 5"'), line(306, 82, 306, 160, BLUE, 1.8, 'stroke-dasharray="5 5"'), f'<circle cx="306" cy="82" r="8" fill="{BLUE}"/>']
b += [arrow(450, 124, 556, 142, INK, 2.4, 11), arrow(450, 124, 404, 164, INK, 2.4, 11), arrow(450, 124, 450, 30, INK, 2.4, 11)]
P, Q, S = (520, 136), (490, 170), (420, 150)
b += [line(*p, *q, BLUE, 1.8, 'stroke-dasharray="5 5"') for p, q in ((P, Q), (Q, S), (P, (520, 66)), (Q, (490, 100)), ((520, 66), (490, 100)))]+['<circle cx="490" cy="100" r="8" fill="'+BLUE+'"/>']
b += [f'<rect x="{601+13*(i%10)}" y="{35+13*(i//10)}" width="11" height="11" rx="2" fill="{BLUE}" opacity="{.15+.8*((i*37+11) % 97)/97:.2f}"/>' for i in range(100)]
save('1-dims.svg', 760, 200, b, 'A dot on a line, a dot on a map with two axes, a dot in a room with three axes, and a field of a hundred small squares, each with its own shade')

# ---- 2: rows of twenty
b = [f'<rect width="760" height="250" fill="{ROOM}"/>', board(18, 20, 724, 210), lay(WED, 56, 57, 20, 34, 13, 'empty')]
save('2-twenty.svg', 760, 250, b, 'A hundred black and white buttons on a table in five rows of twenty. One sees no picture, and the last place is empty')

# ---- 3: rows of ten
b = [f'<rect width="560" height="470" fill="{ROOM}"/>', board(50, 16, 460, 438), lay(WED, 91, 46, 10, 42, 17, 'mint')]
save('3-cat.svg', 560, 470, b, 'The same buttons in ten rows of ten. The black ones make a sitting cat with two ears, two eyes and a tail on the right. In the last place lies a striped peppermint')


# ---- 4: the two nights, and the nine places
def rings(x, y, step, r):
    return ''.join(f'<circle cx="{x+step*(i%10)}" cy="{y+step*(i//10)}" r="{r}" fill="none" stroke="{RED}" stroke-width="4"/>' for i in MOVED)


b = [f'<rect width="760" height="392" fill="{ROOM}"/>', board(14, 16, 360, 360), board(386, 16, 360, 360)]
b += [lay(WED, 41, 43, 10, 34, 13, 'mint'), lay(THU, 413, 43, 10, 34, 13), rings(41, 43, 34, 16), rings(413, 43, 34, 16)]
save('4-nights.svg', 760, 392, b, 'Two pictures of a cat side by side. In the second one the tail is on the left, and one eye is shut. Nine places have a red ring in both pictures')

# ---- 5: the hearth
FUR = '#2a2926'
b = [f'<rect width="760" height="420" fill="{ROOM}"/><rect y="330" width="760" height="90" fill="#c9ab7c"/>', line(0, 330, 760, 330, SOFT, 1.5), line(0, 364, 760, 364, '#b2946a', 1.2), line(0, 394, 760, 394, '#b2946a', 1.2)]
b += [f'<rect x="250" y="40" width="96" height="112" fill="#8f9fb0" stroke="{PAPER}" stroke-width="9"/>', line(298, 40, 298, 152, PAPER, 6)]+[line(x, y, x-5, y+17, '#66798c', 1.8) for x, y in ((272, 54), (286, 88), (264, 112), (318, 58), (334, 92), (314, 120))]
b += [f'<rect x="410" y="104" width="170" height="228" fill="#a7694f" stroke="{INK}" stroke-width="1.5"/><rect x="392" y="90" width="206" height="18" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/><path d="M438 332 V214 Q495 162 552 214 V332 Z" fill="#3a2f2a"/>']
b += ['<path d="M468 330 q-16 -42 12 -74 q2 28 16 34 q8 -22 2 -44 q36 36 18 84 Z" fill="#e9973d"/><path d="M482 330 q-6 -22 8 -36 q12 14 10 36 Z" fill="#f6d06a"/>']
b += [f'<path d="M448 88 l22 -13 h58 l22 13 Z" fill="#ece7da" stroke="{INK}" stroke-width="1.3"/><path d="M528 80 l26 -11 q-7 11 1 20 Z" fill="#7f9aa8" stroke="{INK}" stroke-width="1.3"/>']+[line(x, 79, x+9, 79, '#a39c8b', 1.2) for x in (476, 492, 508)]
# the basket: its inside, the cat, and then the front of it
b += [f'<ellipse cx="668" cy="324" rx="72" ry="17" fill="{DARK}" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<path d="M716 322 C748 300 744 258 722 246" fill="none" stroke="{FUR}" stroke-width="11" stroke-linecap="round"/><path d="M626 338 C612 292 628 256 664 254 C706 254 722 294 716 338 Z" fill="{FUR}"/><path d="M646 338 V282 M668 338 V286" stroke="#4a4843" stroke-width="2"/>']
b += [f'<path d="M616 212 L610 180 L638 196 Z M676 212 L682 180 L654 196 Z" fill="{FUR}"/><ellipse cx="646" cy="226" rx="35" ry="33" fill="{FUR}"/>', '<path d="M622 216 q8 7 16 0 M654 216 q8 7 16 0" fill="none" stroke="#f0d878" stroke-width="2.6" stroke-linecap="round"/><path d="M642 224 h8 l-4 5 Z" fill="#d98a84"/>']
b += ['<path d="M632 236 Q646 228 660 236 Q664 256 646 258 Q628 256 632 236 Z" fill="#a83a3a"/><ellipse cx="646" cy="251" rx="8" ry="5" fill="#e58d8d"/><path d="M635 235 l3 8 l3 -9 Z M651 234 l3 9 l3 -8 Z" fill="#fff"/>']+[line(x, y, x+d, y+e, '#8d8a83', 1.3) for x, y, d, e in ((626, 232, -26, -4), (626, 238, -25, 4), (666, 232, 26, -4), (666, 238, 25, 4))]
b += ['<path d="M680 258 q10 -22 34 -8 q10 16 -4 22 q-18 4 -30 -14 Z" fill="#4a5fd0" stroke="#2b3b98" stroke-width="1.2"/><path d="M686 258 q12 -4 22 6" stroke="#f1cf57" stroke-width="2" fill="none"/>']
b += [f'<path d="M596 324 Q668 356 740 324 L726 376 Q668 392 610 376 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>']+[f'<path d="M{600+d} {338+k} Q668 {367+k} {736-d} {338+k}" fill="none" stroke="{DARK}" stroke-width="2"/>' for d, k in ((0, 0), (4, 13), (8, 26))]
b += [person('abel', 84, 392, 1.35, 1, -30), person('oliver', 238, 396, 1.42, 1, 8), person('alice', 352, 396, 1.42, 1, -12)]
b += [button(494, 398, 0, 9), f'<path d="M514 396 h26 M518 403 h16" stroke="{DARK}" stroke-width="1.8" stroke-linecap="round"/>']
save('5-hearth.svg', 760, 420, b, 'Rain behind the window and a fire in the hearth. In the basket sits a black cat and yawns, with a blue petal on its back. A white button rolls over the floor, and the professor, Oliver and Alice look on')

# ---- 6: the triangle of the two pages, true to scale
A, K, O = acos(46/(50*51)**.5), 78, (60, 146)
t0 = -acos(46/(50*51)**.5)/2
u, v = (O[0]+K*50**.5*cos(t0), O[1]-K*50**.5*sin(t0)), (O[0]+K*51**.5*cos(t0+A), O[1]-K*51**.5*sin(t0+A))
pts = ' '.join(f'{O[0]+84*cos(t0+A*i/12):.1f},{O[1]-84*sin(t0+A*i/12):.1f}' for i in range(13))
b = [f'<rect width="760" height="292" fill="{ROOM}"/>', f'<polyline points="{pts}" fill="none" stroke="{GOLD}" stroke-width="5"/>']
b += [line(*u, *v, RED, 4, 'stroke-dasharray="9 8"'), arrow(*O, *u, INK, 4.5, 18), arrow(*O, *v, BLUE, 4.5, 18), f'<circle cx="{O[0]}" cy="{O[1]}" r="6" fill="{INK}"/>']


def tiny(page, x, y):
    return f'<rect x="{x-4}" y="{y-4}" width="68" height="68" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>'+''.join(f'<rect x="{x+6*(i%10)}" y="{y+6*(i//10)}" width="6" height="6" fill="{INK}"/>' for i, c in enumerate(page) if c)


b += [tiny(WED, 650, 218), tiny(THU, 650, 14)]
b += [f'<text x="{x}" y="{y}" font-size="25" font-weight="700" text-anchor="middle" fill="{c}">{s}</text>' for x, y, c, s in ((330, 238, INK, '√50'), (330, 72, BLUE, '√51'), (626, 155, RED, '3'))]
save('6-triangle.svg', 760, 292, b, 'Two long arrows from one point, one to the small picture of Wednesday and one to that of Thursday. The angle between them is narrow, and the dashed line between the tips has the length 3')

b = [f'<rect width="460" height="250" fill="{ROOM}"/>', board(8, 14, 218, 218), board(234, 14, 218, 218), lay(WED, 27, 33, 10, 20, 8), lay(THU, 253, 33, 10, 20, 8)]
save('play-still.svg', 460, 250, b, 'Two fields of a hundred buttons. Each shows a cat, and the tails are on different sides')
