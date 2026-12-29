"""The pictures of A1 1.6. A right hand with its thumb up turns against the clock as seen from above, and an ordinary thread rises to the right."""
from math import cos, hypot, pi, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save

ROOM, BOARD, DARK, IRON = '#efe3cb', '#b98d58', '#7c5d38', '#a9b2ba'


def button(x, y, c, r=5):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.6}" fill="{c}" stroke="{INK}" stroke-width="1"/>'


def lying(who, x, y, s, head):
    """A person flat on the back, with the head to the right (1) or to the left (-1)."""
    return f'<g transform="translate({x} {y}) rotate({90*head})">'+person(who, 0, 0, s, -head, 6)+'</g>'


def thread(x, y0, y1, r, lean, c, step=9):
    """A screw from the side. lean is 1 if the grooves rise to the right, and -1 if they rise to the left."""
    g = f'<rect x="{x-r}" y="{y0}" width="{2*r}" height="{y1-y0}" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
    d, y = r*.45, y0+r*.45+2
    while y < y1-d:
        g += line(x-r-1.5, y+lean*d, x+r+1.5, y-lean*d, INK, 2.2)
        y += step
    return g


def tip(u, v, p, q, c, h):
    """The point of an arrow that comes from (u, v) and ends at (p, q)."""
    d = hypot(p-u, q-v)
    a, e = (p-u)/d*h, (q-v)/d*h
    return f'<path d="M{p+a*.8:.1f} {q+e*.8:.1f} L{p-a*.3-e*.6:.1f} {q-e*.3+a*.6:.1f} L{p-a*.3+e*.6:.1f} {q-e*.3-a*.6:.1f} Z" fill="{c}"/>'


def ring(x, y, rx, ry, way, c=RED, w=3.2):
    """The arrow round a standing pole, open at the back. way 1: the front goes to the right."""
    pts = [(x+rx*cos(a), y+ry*sin(a)) for a in [pi-.35-(pi-.7)*i/16 if way == 1 else .35+(pi-.7)*i/16 for i in range(17)]]
    (u, v), (p, q) = pts[-2], pts[-1]
    return '<path d="M'+' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'+tip(u, v, p, q, c, 7+2.6*w)


def table(x0, x1, y, floor, lift, loose=None, gap=0):
    """The large table from the side. The leg at loose hangs down by the gap, and the other legs stand on books."""
    g = ''
    for x, back in ((x0+70, 1), (x1-88, 1), (x0+20, 0), (x1-28, 0)):
        w = 18 if back else 24
        if x == loose:
            g += thread(x, y+13, y+13+gap+2, 8, -1, BOARD, 7)+f'<rect x="{x-w/2}" y="{y+13+gap}" width="{w}" height="{floor-lift-y-13}" fill="{BOARD}" stroke="{INK}" stroke-width="1.5"/>'
        else:
            g += f'<rect x="{x-w/2}" y="{y+13}" width="{w}" height="{floor-lift-y-13}" fill="{DARK if back else BOARD}" stroke="{INK}" stroke-width="1.5"/>'
            if lift:
                g += f'<rect x="{x-24}" y="{floor-lift}" width="48" height="{lift}" fill="{"#7a3b2e" if back else "#4d7c5a"}" stroke="{INK}" stroke-width="1.4"/>'+line(x-20, floor-5, x+20, floor-5, PAPER, 1.4)
    return g+f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="14" rx="3" fill="{BOARD}" stroke="{INK}" stroke-width="1.6"/>'


def room(w, h, floor):
    g = [f'<rect width="{w}" height="{h}" fill="{ROOM}"/><rect y="{floor-14}" width="{w}" height="{h-floor+14}" fill="#c9ab7c"/>', line(0, floor-14, w, floor-14, SOFT, 1.5)]
    return g+[line(0, y, w, y, '#b2946a', 1.2) for y in range(floor+14, h, 22)]


# ---- 1: under the table and above it
F = 372
b = room(760, 430, F)
b += [f'<rect x="36" y="60" width="130" height="296" fill="#a7694f" stroke="{INK}" stroke-width="1.5"/><rect x="24" y="48" width="154" height="16" fill="{WOOD}" stroke="{INK}"/><path d="M58 356 V170 Q101 130 144 170 V356 Z" fill="#3a2f2a"/>', '<path d="M84 354 q-12 -30 8 -52 q2 20 12 24 q4 -16 0 -30 q24 24 12 58 Z" fill="#e9973d"/>']
b += [f'<path d="M176 372 h62 l-7 -20 h-48 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/><path d="M182 361 h50" stroke="{DARK}" stroke-width="2"/>']
b += [f'<rect x="600" y="50" width="120" height="104" fill="#aebccb" stroke="{PAPER}" stroke-width="9"/>', line(660, 50, 660, 154, PAPER, 6)]+[line(x, y, x-5, y+15, '#7d90a5', 1.6) for x, y in ((622, 66), (640, 96), (616, 118), (684, 70), (704, 100), (680, 124))]
b += [f'<path d="M260 96 H470" stroke="{DARK}" stroke-width="8"/>']+[f'<rect x="{x}" y="{92-k}" width="{w}" height="{k}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for x, w, k, c in ((270, 14, 46, '#7a3b2e'), (285, 18, 52, '#4d7c5a'), (304, 12, 42, BLUE), (317, 20, 50, GOLD), (380, 22, 44, '#6b5b8c'), (403, 14, 50, '#7a3b2e'))]
b += [f'<path d="M456 314 h60 M464 314 V360 M508 314 V360" stroke="{DARK}" stroke-width="6"/>', person('alice', 486, 312, 1.25, 1, -4)]
b += [table(270, 590, 256, F, 13, 562, 14), f'<ellipse cx="562" cy="255" rx="11" ry="3.6" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/>', ring(562, 340, 25, 8, 1)]
b += [lying('oliver', 398, 376, 1.12, 1), lying('abel', 740, 376, 1.06, -1)]
b += [button(x, y, c) for x, y, c in ((60, 392, INK), (96, 410, PAPER), (150, 394, PAPER), (212, 404, INK), (258, 390, PAPER), (300, 412, INK), (352, 402, PAPER), (430, 412, INK), (482, 400, PAPER), (548, 412, PAPER), (596, 400, INK), (650, 414, PAPER), (704, 402, INK), (744, 414, PAPER), (24, 414, PAPER), (402, 398, INK))]
b += [f'<rect x="120" y="398" width="44" height="22" fill="{BLUE}" stroke="{INK}" stroke-width="1.4" transform="rotate(-14 142 409)"/>', button(174, 417, INK), button(184, 409, PAPER)]
save('1-table.svg', 760, 430, b, 'A room with a hearth and an empty basket. Oliver and the professor lie under a large table and turn its loose leg. Alice looks from above at the end of the screw, and buttons lie all over the floor')


# ---- 2: one turn, two clocks
def clock(x, y, r, way):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffef9" stroke="{INK}" stroke-width="3"/>'+''.join(line(x+r*.86*sin(k*pi/6), y-r*.86*cos(k*pi/6), x+r*.95*sin(k*pi/6), y-r*.95*cos(k*pi/6), INK, 3 if k % 3 == 0 else 1.4) for k in range(12))
    a0, a1 = -.9*way, 2.6*way
    pts = [(x+r*.62*sin(a), y-r*.62*cos(a)) for a in (a0+(a1-a0)*i/24 for i in range(25))]
    (u, v), (p, q) = pts[-2], pts[-1]
    return g+'<path d="M'+' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)+f'" fill="none" stroke="{RED}" stroke-width="5"/>'+tip(u, v, p, q, RED, 21)+f'<circle cx="{x}" cy="{y}" r="{r*.27}" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>'+line(x-r*.27, y, x+r*.27, y, INK, 3)


def eye(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 0 Q0 -22 24 0 Q0 22 -24 0 Z" fill="#fff" stroke="{INK}" stroke-width="2.4"/><circle r="9" fill="{BLUE}"/><circle r="4" fill="{INK}"/></g>'


b = [f'<rect width="700" height="420" fill="{ROOM}"/>', thread(170, 142, 238, 18, -1, BOARD, 13), f'<rect x="138" y="238" width="64" height="112" fill="{BOARD}" stroke="{INK}" stroke-width="1.8"/>']
b += [f'<path d="M30 160 H152 V196 H30 Z M188 160 H310 V196 H188 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/><ellipse cx="170" cy="142" rx="18" ry="6" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>', ring(170, 296, 58, 17, 1, RED, 5)]
b += [line(170, 74, 170, 130, SOFT, 2.4, 'stroke-dasharray="5 6"'), line(170, 358, 170, 374, SOFT, 2.4, 'stroke-dasharray="5 6"'), eye(170, 52), eye(170, 392)]
b += [line(204, 52, 420, 92, SOFT, 2, 'stroke-dasharray="5 6"'), line(204, 392, 420, 330, SOFT, 2, 'stroke-dasharray="5 6"'), clock(510, 108, 88, -1), clock(510, 312, 88, 1)]
save('2-clocks.svg', 700, 420, b, 'The leg goes round in one way. An eye above it sees a clock that runs backwards, and an eye below it sees a clock that runs forwards')


# ---- 3: the screw from the tin and the leg, each with a hand
def hand(x, y, s, sleeve):
    """A right hand round a pole, with the thumb up, seen from outside. With s below zero it is a left hand."""
    g = f'<g transform="translate({x} {y}) scale({s} {abs(s)})"><path d="M-118 -20 H-58 V24 H-118 Z" fill="{sleeve}" stroke="{INK}" stroke-width="1.8"/><path d="M-60 -16 Q-40 -34 -22 -32 V38 Q-44 36 -60 20 Z" fill="{SKIN}" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M-36 -24 C-34 -50 -28 -74 -20 -78 C-8 -80 -8 -66 -12 -30 Z" fill="{SKIN}" stroke="{INK}" stroke-width="1.6"/>'
    return g+''.join(f'<rect x="-28" y="{-32+18*i}" width="{(54, 58, 56, 48)[i]}" height="17" rx="8.5" fill="{SKIN}" stroke="{INK}" stroke-width="1.6"/>' for i in range(4))+'</g>'


b = [f'<rect width="720" height="400" fill="{ROOM}"/>', line(360, 20, 360, 380, '#d8c8a6', 2)]
b += [f'<path d="M184 74 L200 34 L216 74 Z" fill="{IRON}" stroke="{INK}" stroke-width="1.6"/>', thread(200, 72, 330, 18, 1, IRON, 17), f'<path d="M166 330 H234 L218 352 H182 Z" fill="{IRON}" stroke="{INK}" stroke-width="1.8"/>']
b += [thread(520, 40, 268, 24, -1, BOARD, 21), f'<rect x="480" y="268" width="80" height="94" fill="{BOARD}" stroke="{INK}" stroke-width="1.8"/>']
b += [hand(196, 216, 1, '#2f6f8f'), hand(524, 206, -1, '#2f6f8f'), ring(200, 300, 52, 14, 1, RED, 4.4), ring(520, 322, 66, 16, -1, RED, 4.4)]
b += [arrow(272, 150, 272, 60, BLUE, 5, 18), arrow(602, 150, 602, 60, BLUE, 5, 18)]
save('3-screws.svg', 720, 400, b, 'An iron screw whose grooves rise to the right, held by a right hand. Beside it the wooden thread of the leg, whose grooves rise to the left, held by a left hand. Both thumbs point up, and the fingers curl in opposite ways')

# ---- 4: the broom in the hole
b = room(760, 400, 346)
b += [f'<rect x="60" y="40" width="112" height="98" fill="#aebccb" stroke="{PAPER}" stroke-width="9"/>', line(116, 40, 116, 138, PAPER, 6)]+[line(x, y, x-5, y+15, '#7d90a5', 1.6) for x, y in ((82, 56), (100, 84), (76, 108), (140, 60), (158, 90), (134, 114))]
b += [person('abel', 180, 344, 1.22, 1, 14), table(90, 480, 214, 350, 12, 452, 3), f'<ellipse cx="452" cy="213" rx="11" ry="3.6" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/>']
b += [line(372, 262, 640, 262, INK, 9), line(372, 262, 640, 262, WOOD, 6), f'<path d="M378 250 L340 238 V286 L378 274 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M340 247 L364 253 M340 262 H368 M340 277 L364 271" stroke="{DARK}" stroke-width="1.6"/>', f'<rect x="440" y="254" width="24" height="16" fill="{BOARD}"/>', line(440, 254, 440, 270, INK, 1.5), line(464, 254, 464, 270, INK, 1.5)]
b += [person('oliver', 588, 368, 1.25, 1, 15), person('alice', 700, 368, 1.25, -1, 12)]
b += [f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" fill="{c}" stroke="{INK}"/>' for x, y, c in ((300, 382, PAPER), (520, 386, INK))]
save('4-broom.svg', 760, 400, b, 'The professor holds the table. A broom goes through a hole in the loose leg, Oliver pushes at the end of its stick, and Alice moves his elbow')


# ---- 5: three pushes and their areas, seen from above
def push(x, y, r, f, k=1.0):
    """The hand is r metres out and the push is f newtons; one metre is 130 and 100 newtons are 80."""
    hx, u, v = x+130*r*k, .8*f[0]*k, -.8*f[1]*k
    g = f'<path d="M{x} {y} L{hx} {y} L{hx+u} {y+v} L{x+u} {y+v} Z" fill="{BLUE}" opacity=".2"/><path d="M{hx+u} {y+v} L{x+u} {y+v} L{x} {y}" fill="none" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="5 5"/>' if v else ''
    g += line(x-26*k, y, x+168*k, y, INK, 10*k)+line(x-26*k, y, x+168*k, y, WOOD, 7*k)+f'<circle cx="{x}" cy="{y}" r="{20*k}" fill="{BOARD}" stroke="{INK}" stroke-width="2"/>'+line(x-20*k, y, x+20*k, y, INK, 3)
    return g+arrow(hx, y, hx+u, y+v, RED, 5*k, 16*k)+f'<circle cx="{hx}" cy="{y}" r="{7*k}" fill="{SKIN}" stroke="{INK}" stroke-width="1.6"/>'


def big(x, y, s, c=INK):
    return f'<text x="{x}" y="{y}" font-size="24" font-weight="700" text-anchor="middle" fill="{c}">{s}</text>'


b = [f'<rect width="760" height="210" fill="{ROOM}"/>', line(246, 20, 246, 190, '#d8c8a6', 2), line(508, 20, 508, 190, '#d8c8a6', 2)]
b += [push(44, 66, .3, (0, -100)), push(296, 66, 1.2, (60, -80)), push(548, 66, 1.2, (0, -100)), big(130, 118, 30, BLUE), big(410, 106, 96, BLUE), big(626, 116, 120, BLUE)]
save('5-areas.svg', 760, 210, b, 'Three times the broom from above. A push near the leg gives a small area, an askew push at the end a larger one, and a square push at the end the largest one')

b = [f'<rect width="460" height="260" fill="{ROOM}"/>', push(60, 90, 1.2, (60, -80), 1.25), thread(400, 60, 120, 12, -1, BOARD, 10), f'<rect x="380" y="120" width="40" height="80" fill="{BOARD}" stroke="{INK}" stroke-width="1.5"/>', arrow(440, 90, 440, 190, BLUE, 5, 15)]
save('play-still.svg', 460, 260, b, 'The broom from above with a push at its end and the area between the two arrows. Beside it the leg from the side, with the third arrow')
