"""The pictures of F1 6.6: two lists, seven arrows and five, the town from above, three nets."""
from math import atan2, cos, hypot, pi, sin

from kit import BLUE, GOLD, INK, PAPER, RED, cat, line, person, save, text

STONE, STONE2, WOOD, WALL = '#cfc6b4', '#b9ae98', '#8a5a33', '#eadfc8'
G = dict(O='#c98f3a', M='#8fa9b8', F='#a5502f', W='#5b7a4a', C='#6b5b8c')
SIGN = dict(
    O='<path d="M0 -3 C-15 -18 -18 7 0 11 C18 7 15 -18 0 -3 M-9 10 L6 -5 M9 10 L-6 -5" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/>',
    M='<path d="M-10 13 Q-15 0 -5 -7 L-8 -14 H8 L5 -7 Q15 0 10 13 Z" fill="#fff"/><path d="M-6 -7 H6" stroke="#8fa9b8" stroke-width="2.6"/>',
    F='<path d="M-15 -8 H13 V-3 Q5 -1 4 4 L9 11 H-9 L-4 4 Q-5 -2 -15 -8 Z" fill="#fff"/>',
    W='<circle r="12" fill="none" stroke="#fff" stroke-width="3.6"/><path d="M-12 0 H12 M0 -12 V12 M-8 -8 L8 8 M8 -8 L-8 8" stroke="#fff" stroke-width="2"/>',
    C='<path d="M-13 -2 H13 L9 12 H-9 Z" fill="#fff"/><path d="M-9 -2 Q0 -23 9 -2" fill="none" stroke="#fff" stroke-width="3"/>')


def sign(k, x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><circle r="22" fill="{G[k]}" stroke="{INK}" stroke-width="2"/>{SIGN[k]}</g>'


def lady(k, x, y, s, look, arm=None):
    """The lady of the Mill or of the Forge: a coat, white hair, a flat hat, a little silver sign on the collar."""
    g = person(('clara', dict(h=112, coat={'M': '#6b5b4a', 'F': '#4a5168'}[k], hair='#dcdcdc')), x, y, s, look, arm)
    hat = {'M': '#8fa9b8', 'F': '#a5502f'}[k]
    pin = '<circle cx="6" cy="-60" r="4.6" fill="none" stroke="#eef0f2" stroke-width="2"/><path d="M2 -60 H10 M6 -64 V-56" stroke="#eef0f2" stroke-width="1.3"/>' if k == 'M' else '<path d="M0 -64 H12 V-61 L8 -59 L10 -55 H2 L4 -59 Z" fill="#eef0f2"/>'
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{pin}<ellipse cx="0" cy="-109" rx="23" ry="4.6" fill="{hat}" stroke="{INK}" stroke-width="1.6"/><path d="M-12 -110 Q-11 -122 0 -122 Q11 -122 12 -110 Z" fill="{hat}" stroke="{INK}" stroke-width="1.6"/></g>'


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


def banner(x, y, w=104, h=150, cloth=True):
    """A crossbar with four rings, and the cloth, if there is one."""
    g = f'<rect x="{x-w/2-8}" y="{y-8}" width="{w+16}" height="7" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>'
    if cloth: g += f'<path d="M{x-w/2} {y+6} H{x+w/2} V{y+h} L{x+w/4} {y+h-14} L{x} {y+h} L{x-w/4} {y+h-14} L{x-w/2} {y+h} Z" fill="#fffdf4" stroke="{INK}" stroke-width="2"/>'
    return g+''.join(f'<circle cx="{x-w/2+8+i*(w-16)/3:.1f}" cy="{y+3}" r="5" fill="none" stroke="{GOLD}" stroke-width="2.6"/>' for i in range(4))


def road(p, q, r=30, c=INK, w=3.2, head=13, dash=''):
    """A straight arrow from the circle around p to the circle around q; head=0 gives a line."""
    (x1, y1), (x2, y2) = p, q
    a = atan2(y2-y1, x2-x1); d = hypot(x2-x1, y2-y1)-r
    sx, sy, ex, ey = x1+r*cos(a), y1+r*sin(a), x1+d*cos(a), y1+d*sin(a)
    g = f'<path d="M{sx:.1f} {sy:.1f} L{ex-head*.7*cos(a):.1f} {ey-head*.7*sin(a):.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {dash}/>'
    return g if not head else g+'<path d="M'+' L'.join(f'{ex-k*cos(a+t):.1f} {ey-k*sin(a+t):.1f}' for k, t in ((0, 0), (head, .42), (head, -.42)))+f' Z" fill="{c}"/>'


def home(x, y, c, s=1.0):
    """A small house seen from the hill."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-15 0 V-20 H15 V0 Z" fill="#fffaf0" stroke="{INK}" stroke-width="1.8"/><path d="M-20 -19 L-11 -36 H11 L20 -19 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M-4 0 V-11 H4 V0 Z" fill="{WOOD}"/></g>'


def folk(p, q, k, n, t0, t1, off=6):
    """n people two by two on the road from p to q, between the parts t0 and t1."""
    d = hypot(q[0]-p[0], q[1]-p[1]); ux, uy = (q[0]-p[0])/d, (q[1]-p[1])/d
    return ''.join(f'<circle cx="{p[0]+(q[0]-p[0])*t-uy*z:.1f}" cy="{p[1]+(q[1]-p[1])*t+ux*z:.1f}" r="4.4" fill="{G[k]}" stroke="{INK}" stroke-width="1.3"/>' for i in range(n) for t in [t0+(t1-t0)*i/(n-1)] for z in (-off, off))


if __name__ == '__main__':
    # ---- 1: two lists
    b = [f'<rect width="760" height="420" fill="#dfe9ec"/><path d="M0 250 V150 H70 V120 L110 88 L150 120 V160 H236 V112 L282 74 L328 112 V170 H430 V126 H520 V96 L566 60 L612 96 V150 H690 V118 H760 V250 Z" fill="#cbbfa8"/><rect y="250" width="760" height="170" fill="{STONE}"/>']
    b += [line(x, 250, x*1.7-266, 420, STONE2, 1.6) for x in range(60, 740, 76)]+[line(0, y, 760, y, STONE2, 1.6) for y in (276, 312, 360)]
    b += [f'<rect x="448" y="70" width="8" height="300" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/><circle cx="452" cy="66" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>', banner(452, 96, 112, 150, False), gavonn(480, 372, 1.12, -1)]
    for x, order in ((62, 'MOFWC'), (698, 'FMWOC')):
        b.append(f'<path d="M{x-34} 86 H{x+34} V356 q-17 12 -34 0 t-34 0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')
        b += [sign(k, x, 116+j*53, 1) for j, k in enumerate(order)]
    b += [lady('M', 170, 402, 1.62, 1, 20), lady('F', 610, 402, 1.62, -1, 20), mayor(338, 400, 1.5, -1, 58)]
    hx, hy = 338-1.5*(7+42*cos(58*pi/180)), 400+1.5*(-138+42-42*sin(58*pi/180))
    b += [f'<g transform="translate({hx:.1f} {hy:.1f}) rotate(-24)"><rect x="-3.5" y="-34" width="7" height="46" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><path d="M-3.5 -34 L0 -44 L3.5 -34 Z" fill="{INK}"/><rect x="-3.5" y="6" width="7" height="9" fill="#d9dde0" stroke="{INK}" stroke-width="1.2"/></g>', cat(236, 406, 1.05, 1)]
    save('1-lists.svg', 760, 420, b, 'The square of the town. On the left an old lady with a silver mill wheel, on the right an old lady with a silver anvil. Beside each hangs a list with the signs of five guilds, in two different orders. Between them the mayor holds a pencil in the air, and behind her Gavonn holds the pole without a cloth')

    # ---- 2: seven arrows and five lines
    b = [f'<rect width="760" height="390" fill="{STONE}"/>', line(380, 24, 380, 366, STONE2, 2.4, 'stroke-dasharray="6 8"')]
    P = dict(M=(112, 330), F=(312, 330), O=(72, 196), W=(294, 196), C=(180, 58))
    E = ('MO', 'MW', 'FW', 'OC', 'WC')
    for ox in (0, 382):
        at = {k: (x+ox, y) for k, (x, y) in P.items()}
        if ox: b += [road(at[u], at[v], 28, '#fffdf4', 7, 0) for u, v in E]+[road(at[u], at[v], 28, INK, 3.6, 0) for u, v in E]
        else: b += [road(at[u], at[v], 30, INK, 3.6, 16) for u, v in E]+[road(at[u], at[v], 30, RED, 3.6, 16, 'stroke-dasharray="9 8"') for u, v in ('MC', 'FC')]
        b += [sign(k, *at[k], 1.22) for k in P]
    save('2-arrows.svg', 760, 390, b, 'Twice the signs of the five guilds, the Mill and the Forge below, the Oven and the Wheel in the middle, the Counter on top. On the left there are seven arrows, two of them dashed in red, and one of these crosses a black one. On the right there are five lines without heads, and none crosses another')

    # ---- 3: the town from above
    b = ['<rect width="760" height="500" fill="#cfd9b4"/>']
    P = dict(M=(214, 424), F=(640, 424), O=(156, 244), W=(566, 244), C=(372, 112))
    b.append('<path d="M372 262 C400 300 420 330 384 372 C350 408 300 420 282 500" fill="none" stroke="#8fbccd" stroke-width="22" stroke-linecap="round"/><circle cx="370" cy="248" r="26" fill="#8fbccd" stroke="#b9ae98" stroke-width="9"/>')
    b += [f'<path d="M{P[u][0]} {P[u][1]} L{P[v][0]} {P[v][1]}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for c, w in ((STONE2, 38), ('#efe6d0', 32)) for u, v in E]
    b += [f'<circle cx="{x}" cy="{y}" r="36" fill="#efe6d0" stroke="{STONE2}" stroke-width="3"/>' for x, y in P.values()]
    b.append(f'<g transform="translate(394 332) rotate(-27)"><path d="M-24 -18 H24 M-24 18 H24" stroke="{WOOD}" stroke-width="6" stroke-linecap="round"/></g>')
    b.append('<rect x="300" y="0" width="144" height="74" fill="#8d8578"/>'+''.join(f'<rect x="{332+j*5}" y="{62-j*11}" width="{80-j*10}" height="11" fill="#e4dcc8" stroke="{INK}" stroke-width="1"/>' for j in range(6))+''.join(line(x, 2, x, 76, INK, 4) for x in range(306, 444, 15))+line(300, 74, 444, 74, INK, 7))
    b += [home(x, y, G[k], s) for k, x, y, s in (('M', 118, 438, 1.5), ('M', 162, 482, 1.2), ('F', 712, 420, 1.5), ('F', 690, 484, 1.4), ('F', 590, 484, 1.2), ('O', 76, 252, 1.6), ('O', 100, 312, 1.3), ('O', 84, 184, 1.2), ('W', 652, 236, 1.6), ('W', 636, 300, 1.2), ('W', 640, 176, 1.3), ('C', 244, 78, 1.4), ('C', 200, 118, 1.2), ('C', 498, 78, 1.4), ('C', 546, 114, 1.2))]
    b.append(f'<g transform="translate(283 458)"><circle r="19" fill="none" stroke="{WOOD}" stroke-width="5"/><path d="M-19 0 H19 M0 -19 V19 M-13 -13 L13 13 M13 -13 L-13 13" stroke="{WOOD}" stroke-width="3"/></g>')
    b += [folk(P['M'], P['O'], 'M', 7, .34, .74), folk(P['M'], P['W'], 'M', 13, .16, .86), folk(P['F'], P['W'], 'F', 8, .24, .76)]
    b += [sign(k, *P[k], 1.05) for k in P]
    save('3-town.svg', 760, 500, b, 'The town from above. The mill at the brook and the forge are at the bottom, the ovens on the left, the wheel makers on the right, the counters at the market on top, in front of a grille with stairs behind it. Five lanes join them. Small people walk from the mill to the ovens and over a bridge to the wheel makers, and others from the forge to the wheel makers')

    # ---- 4: three nets
    b = [f'<rect width="760" height="400" fill="{PAPER}"/>']
    ball = lambda x, y, s, c, r=25: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="2.2"/>'+text(x, y+8.5, s, 25)
    P = dict(M=(94, 330), F=(238, 330), O=(62, 200), W=(212, 200), C=(136, 70)); N = dict(M='2', F='3', O='4', W='6', C='12')
    L = dict(O='#f0cf8a', M='#bcd3dd', F='#e2b19f', W='#c0d4b0', C='#d3c3e2')
    b += [line(*P[u], *P[v], INK, 3) for u, v in E]+[ball(*P[k], N[k], L[k]) for k in P]
    b += [line(356, 330, 356, 70, INK, 3)]+[ball(356, 330-j*260/3, n, '#fffdf4') for j, n in enumerate(('1', '2', '4', '8'))]
    X, Y = 596, (346, 254, 146, 54); U = (-104, 0, 104)
    pos = {(): (X, Y[0]), (0, 1, 2): (X, Y[3])} | {(i,): (X+U[i], Y[1]) for i in range(3)} | {(0, 1): (X+U[0], Y[2]), (0, 2): (X, Y[2]), (1, 2): (X+U[2], Y[2])}
    b += [line(*pos[p], *pos[q], INK, 3) for p in pos for q in pos if len(q) == len(p)+1 and set(p) < set(q)]
    thing = (lambda x, y: f'<circle cx="{x}" cy="{y}" r="8" fill="{RED}" stroke="{INK}" stroke-width="1.3"/>', lambda x, y: f'<rect x="{x-7.5}" y="{y-7.5}" width="15" height="15" fill="{BLUE}" stroke="{INK}" stroke-width="1.3"/>', lambda x, y: f'<path d="M{x} {y-9.5} L{x+9.5} {y+7} H{x-9.5} Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.3"/>')
    for p, (x, y) in pos.items():
        b.append(f'<circle cx="{x}" cy="{y}" r="29" fill="#fffdf4" stroke="{INK}" stroke-width="2.2"/>')
        spot = {0: (), 1: ((0, 0),), 2: ((-10.5, 0), (10.5, 0)), 3: ((-11, 8), (11, 8), (0, -11))}[len(p)]
        b += [thing[i](x+dx, y+dy) for i, (dx, dy) in zip(p, spot, strict=True)]
    save('4-hasse.svg', 760, 400, b, 'Three nets. On the left 2 and 3 below, 4 and 6 above them, 12 on top, joined by five lines. In the middle 1, 2, 4 and 8 on one line. On the right a cube that stands on a corner, from an empty circle at the bottom to a circle with a ball, a square and a triangle on top')

    # ---- the play, standing still
    b = [f'<rect width="420" height="236" fill="{STONE}"/>']
    P = dict(M=(74, 176), F=(218, 176), O=(46, 102), W=(192, 102), C=(120, 30))
    b += [road(P[u], P[v], 23, INK, 3, 0) for u, v in E]+[sign(k, *P[k], .98) for k in P]
    b += [f'<rect x="{262+j*30}" y="{34+i*34}" width="28" height="30" rx="4" fill="#fffdf4" stroke="{INK}" stroke-width="1.2"/>' for i in range(5) for j in range(5)]
    b += [sign(k, 276+j*30, 49, .55) for j, k in enumerate('MOFWC')]+[text(336, 224, '1 / 5', 20)]
    save('play-still.svg', 420, 236, b, 'The net of the five guilds, and beside it a table with five rows. The first row is filled with one line of march')
