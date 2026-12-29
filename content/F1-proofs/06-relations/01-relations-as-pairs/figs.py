"""The pictures of F1 6.1: the sweep at the door, the lane with its arrows, one page and two readers, and the two tables."""
from math import atan2, cos, hypot, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, cat, line, person, save, text

SKY, STONE, STONE2, WOOD, WALL = '#dbe7ea', '#cfc6b4', '#b9ae98', '#8a5a33', '#eadfc8'
R = [tuple(p) for p in 'AB AC AD AE BD CA CB DB DE EB EE'.split()]


def bubble(x, y, w, h, tx, ty):
    return f'<path d="M{x+14} {y} H{x+w-14} Q{x+w} {y} {x+w} {y+14} V{y+h-14} Q{x+w} {y+h} {x+w-14} {y+h} H{x+14} Q{x} {y+h} {x} {y+h-14} V{y+14} Q{x} {y} {x+14} {y} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>' + ''.join(f'<circle cx="{x+w/2+(tx-x-w/2)*k:.0f}" cy="{y+h+(ty-y-h)*k:.0f}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>' for k, r in ((.3, 7), (.62, 5), (.88, 3.4)))


def sweep(x, y, s=1.0, look=1, arm=None):
    """The chimney sweep: black from top to toe, a top hat, a brush on the shoulder."""
    g = person(('edmund', dict(h=130, coat='#2c2b2e', hair='#1f1d1c', legs='#2c2b2e')), x, y, s, look, arm)
    d = '<path d="M0 -84 L12 -84 L15 -20 L-4 -20 Z" fill="#3a393d"/><path d="M-14 -122 L-12 -152 H13 L15 -122 Z" fill="#26252a" stroke="#1f1d1c" stroke-width="1.4"/><path d="M-22 -121 H24" stroke="#1f1d1c" stroke-width="5" stroke-linecap="round"/>'
    d += '<path d="M-20 -30 L-34 -150" stroke="#8a5a33" stroke-width="4"/>'+''.join(f'<path d="M-35 -156 L{-35+26*cos(a):.1f} {-156+26*sin(a):.1f}" stroke="#1f1d1c" stroke-width="2.6"/>' for a in [k*pi/9 for k in range(18)])
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{d}</g>'


def scribe(x, y, s=1.0, look=1, arm=None, long=True):
    """One of the two scribes: a grey gown, a quill behind the ear, long or short sleeves."""
    g = person(('bernard', dict(h=126, coat='#5c6a78' if long else '#8a7a55', hair='#cfcabd' if long else '#b9834a')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-6 -112 Q-22 -128 -30 -146 Q-16 -138 -4 -116 Z" fill="#fff" stroke="{INK}" stroke-width="1.1"/></g>'


def house(x, y, w, h, c, letter, roof='#a5502f'):
    """A narrow house on the line y; its door carries a letter."""
    g = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="2"/><path d="M{x-10} {y-h} L{x+w/2} {y-h-52} L{x+w+10} {y-h} Z" fill="{roof}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    dx = x+w/2-26
    return g+f'<path d="M{dx} {y} V{y-82} Q{dx+26} {y-104} {dx+52} {y-82} V{y} Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><circle cx="{dx+43}" cy="{y-42}" r="3.4" fill="{GOLD}" stroke="{INK}"/><circle cx="{dx+26}" cy="{y-66}" r="14" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(dx+26, y-59.5, letter, 19)


def goose(x, y, s=1.0, look=1):
    return f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-22 -14 Q-20 0 0 0 Q18 0 18 -16 Q18 -22 13 -26 Q11 -42 14 -50 Q18 -58 9 -60 Q1 -60 2 -48 Q3 -34 -2 -28 Q-18 -30 -30 -22 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M14 -56 L26 -53 L15 -50 Z" fill="#e58a2b" stroke="{INK}" stroke-width="1"/><circle cx="10" cy="-55" r="1.6" fill="{INK}"/><path d="M-4 0 v9 h7 M5 0 v9 h7" stroke="#e58a2b" stroke-width="2.6" fill="none"/></g>'


def icon(k, x, y, s=1.0):
    """The sign beside a door: brush, bag, sack, goose, lantern."""
    if k == 'D': return goose(x, y+20*s, .74*s)
    g = {'A': ''.join(f'<path d="M0 -8 L{17*cos(a):.1f} {-8+17*sin(a):.1f}" stroke="#1f1d1c" stroke-width="2.6"/>' for a in [j*pi/7 for j in range(14)])+'<path d="M0 -8 V24" stroke="#8a5a33" stroke-width="4"/>',
         'B': f'<path d="M-7 -8 Q-7 -18 0 -18 Q7 -18 7 -8" fill="none" stroke="{INK}" stroke-width="3"/><rect x="-20" y="-9" width="40" height="28" rx="5" fill="#6e4a35" stroke="{INK}" stroke-width="1.6"/><path d="M0 -3 V13 M-8 5 H8" stroke="#fff" stroke-width="5"/>',
         'C': f'<path d="M-15 20 Q-22 0 -9 -11 L-13 -20 H13 L9 -11 Q22 0 15 20 Z" fill="#f3ecd9" stroke="{INK}" stroke-width="1.7"/><path d="M-10 -11 H10" stroke="#a5502f" stroke-width="3"/>',
         'E': f'<path d="M-8 -13 Q0 -26 8 -13" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-11 -12 H11 L8 -5 H-8 Z M-11 20 H11 V14 H-11 Z" fill="#4a4a55" stroke="{INK}"/><rect x="-8" y="-5" width="16" height="19" fill="#ffd76a" stroke="{INK}" stroke-width="1.4"/>'}[k]
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def road(p, q, bend=0.0, r=34, c=INK, w=3.2, head=13):
    """An arrow from the circle around p to the circle around q, bent to its left side by bend."""
    (x1, y1), (x2, y2) = p, q
    d = hypot(x2-x1, y2-y1); ux, uy = (x2-x1)/d, (y2-y1)/d
    mx, my = (x1+x2)/2+uy*bend, (y1+y2)/2-ux*bend
    a, b = atan2(my-y1, mx-x1), atan2(y2-my, x2-mx)
    sx, sy, ex, ey = x1+r*cos(a), y1+r*sin(a), x2-r*cos(b), y2-r*sin(b)
    g = f'<path d="M{sx:.1f} {sy:.1f} Q{mx:.1f} {my:.1f} {ex-head*.7*cos(b):.1f} {ey-head*.7*sin(b):.1f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    return g+'<path d="M'+' L'.join(f'{ex-k*cos(b+t):.1f} {ey-k*sin(b+t):.1f}' for k, t in ((0, 0), (head, .42), (head, -.42)))+f' Z" fill="{c}"/>'


def loop(x, y, r=34, c=INK, side=1):
    x0, y0, x1, y1 = x+side*r*.72, y-r*.72, x+side*r*.98, y+r*.28
    return f'<path d="M{x0:.1f} {y0:.1f} C{x+side*r*1.6:.1f} {y-r*2.1:.1f} {x+side*r*3:.1f} {y-r*.7:.1f} {x1+side*10:.1f} {y1+1:.1f}" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/><path d="M{x1:.1f} {y1+3:.1f} L{x1+side*13:.1f} {y1-9:.1f} L{x1+side*15:.1f} {y1+6:.1f} Z" fill="{c}"/>'


if __name__ == '__main__':
    # ---- 1: the sweep at the door of the doctor
    b = [f'<rect width="760" height="440" fill="{SKY}"/><path d="M0 340 H760 V440 H0 Z" fill="{STONE}"/>']
    b += [f'<path d="M{x} {y} h{w}" stroke="{STONE2}" stroke-width="3" stroke-linecap="round"/>' for x, y, w in ((30, 372, 50), (150, 402, 70), (300, 384, 46), (420, 418, 60), (560, 380, 60), (650, 410, 54), (220, 428, 40), (86, 424, 34))]
    b += [house(18, 344, 150, 170, '#d9c49a', 'A'), house(214, 344, 190, 230, WALL, 'B', '#7c4a3a'), house(452, 344, 130, 150, '#c9d2c0', 'C'), house(618, 344, 130, 180, '#e2cfae', 'D', '#7c4a3a')]
    b += [f'<rect x="262" y="140" width="94" height="72" fill="#5c4632" stroke="{INK}" stroke-width="2"/>']
    b += ['<clipPath id="w"><rect x="230" y="60" width="180" height="152"/></clipPath><g clip-path="url(#w)">'+person(('bernard', dict(h=140, coat='#f1efe8', hair='#8a5a2b')), 304, 288, 1.0, 1, 22)+'</g>', f'<rect x="254" y="208" width="110" height="10" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<g transform="translate(362 166) rotate(28)"><path d="M-12 -12 H12 L8 12 H-8 Z" fill="#8a8d92" stroke="{INK}" stroke-width="1.6"/></g><path d="M372 172 Q398 186 406 240 M366 178 Q386 200 392 246 M378 168 Q412 180 422 236" fill="none" stroke="#6ba3c4" stroke-width="4" stroke-linecap="round"/>']
    b += [sweep(410, 396, 1.0, -1, 20), f'<g transform="rotate(-10 362 316)"><rect x="342" y="302" width="40" height="27" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/><path d="M342 302 L362 318 L382 302" fill="none" stroke="{INK}" stroke-width="1.4"/><circle cx="362" cy="320" r="4" fill="{RED}"/></g>']
    b += [''.join(f'<path d="M{x} {y} q-4 7 0 10 q4 -3 0 -10" fill="#6ba3c4"/>' for x, y in ((388, 268), (432, 272), (442, 300), (380, 344), (446, 340)))]
    b += [person('alice', 560, 404, 1.12, -1, 24), person('abel', 640, 398, 1.08, -1, -30), cat(500, 420, .8, look=-1)]
    b += [bubble(20, 24, 176, 54, 292, 158), text(108, 50, '?', 30, RED), text(74, 60, '!', 30, RED), text(140, 60, '!', 30, RED)]
    save('1-door.svg', 760, 440, b, 'A lane with four doors, A to D. From a window above door B a man in a white coat shouts and pours water on a chimney sweep, who holds a letter. Alice, the professor and the cat look on')

    # ---- 2: the lane with its arrows
    P = dict(A=(150, 122), B=(394, 96), C=(118, 330), D=(438, 352), E=(630, 206))
    b = [f'<rect width="760" height="440" fill="{STONE}"/>']+[f'<path d="M{(i*97) % 740+6} {(i*61) % 424+8} h{22+i % 4*8}" stroke="{STONE2}" stroke-width="3" stroke-linecap="round"/>' for i in range(44)]
    for u, v in R: b.append(loop(*P['E'], c='#fffdf4') if u == v else road(P[u], P[v], 24 if (v, u) in R else 0, c='#fffdf4', w=5, head=18))
    for u, v in R: b.append(loop(*P['E'], c=BLUE) if u == v else road(P[u], P[v], 24 if (v, u) in R else 0, c=BLUE, w=3, head=15))
    for k, (x, y) in P.items(): b.append(f'<circle cx="{x}" cy="{y}" r="32" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'+text(x, y+11, k, 32))
    for k, dx, dy in (('A', -66, 0), ('B', 0, -60), ('C', -64, 6), ('D', 66, 8), ('E', 8, 70)): b.append(icon(k, P[k][0]+dx, P[k][1]+dy, 1.12))
    save('2-lane.svg', 760, 440, b, 'Five round stones A, B, C, D and E in a lane, each with a sign: a brush, a bag, a sack of flour, a goose, a lantern. Eleven chalk arrows join them. Four arrows come in at B and only one goes out from B, to D. One arrow leaves E and comes back to E')

    # ---- 3: one page and two readers
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="372" width="760" height="58" fill="#b08a5b"/>']
    b += [scribe(196, 404, 1.12, 1, 6), person('oliver', 632, 408, 1.12, -1, 14), scribe(566, 402, 1.12, -1, 8, long=False)]
    b += [f'<path d="M236 318 H526 L540 334 H222 Z" fill="#a06c3f" stroke="{INK}" stroke-width="2"/><path d="M250 334 V416 M512 334 V416" stroke="{WOOD}" stroke-width="12"/>', f'<path d="M286 316 Q334 296 381 312 Q428 296 476 316 V306 Q428 284 381 300 Q334 284 286 306 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>']

    def page(x, y, rows, c, sign):
        g = [f'<rect x="{x}" y="{y}" width="236" height="186" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
        for i, (u, v) in enumerate(rows): g.append(icon(u, x+44, y+34+i*58, .86)+text(x+86, y+43+i*58, u, 25)+text(x+150, y+43+i*58, v, 25)+icon(v, x+194, y+34+i*58, .86)+sign(x+118, y+34+i*58, c))
        return ''.join(g)

    b += [page(28, 22, ('AB', 'BD', 'CA'), BLUE, lambda x, y, c: road((x-14, y), (x+15, y), 0, 0, c, 3.4, 12)), page(496, 22, ('AC', 'DB', 'BA'), GREEN, lambda x, y, c: road((x+14, y), (x-15, y), 0, 0, c, 3.4, 12))]
    b += [line(286, 214, 372, 296, '#8b8476', 2, 'stroke-dasharray="5 6"'), line(474, 214, 390, 296, '#8b8476', 2, 'stroke-dasharray="5 6"')]
    save('3-table.svg', 760, 430, b, 'A table with an open book. On the left sits a scribe who reads: A B, B D, C A. On the right sits another scribe with Oliver, and they read the same lines from behind: A C, D B, B A. In the left page the arrows point to the right, in the right page they point to the left')

    # ---- 4: the two tables
    b = [f'<rect width="760" height="350" fill="{PAPER}"/>']
    for k, (rel, c) in enumerate(((R, BLUE), ([(v, u) for u, v in R], GREEN))):
        x, y, u = 96+k*366, 70, 50
        b += [f'<rect x="{x+i*u}" y="{y+i*u}" width="{u}" height="{u}" fill="#f3e7c4"/>' for i in range(5)]
        b += [line(x+i*u, y, x+i*u, y+5*u, '#a9a08c', 1.6)+line(x, y+i*u, x+5*u, y+i*u, '#a9a08c', 1.6) for i in range(6)]
        b += [text(x+(i+.5)*u, y-12, 'ABCDE'[i], 24)+text(x-22, y+(i+.5)*u+9, 'ABCDE'[i], 24) for i in range(5)]
        for p, q in rel: cx, cy = x+('ABCDE'.index(q)+.5)*u, y+('ABCDE'.index(p)+.5)*u; b.append(line(cx-11, cy-11, cx+11, cy+11, c, 5.5)+line(cx+11, cy-11, cx-11, cy+11, c, 5.5))
    b.append(road((358, 34), (450, 34), 22, 0, INK, 3, 13)+road((450, 40), (358, 40), 22, 0, INK, 3, 13))
    save('4-tables.svg', 760, 350, b, 'Two tables with five rows and five columns, A to E. In the left one there are crosses for the eleven pairs of the lane. The right one is the same table with rows and columns exchanged')

    # ---- the play, standing still
    Q = dict(A=(66, 70), B=(210, 44), C=(60, 176), D=(236, 184), E=(352, 104))
    b = [f'<rect width="420" height="236" fill="{STONE}"/>']+[loop(*Q['E'], 22, BLUE, 1) if u == v else road(Q[u], Q[v], 16 if (v, u) in R else 0, 23, BLUE, 2.6, 11) for u, v in R]
    for k, (x, y) in Q.items(): b.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(x, y+8, k, 23))
    b.append(f'<g transform="translate(262 30)"><rect x="-16" y="-11" width="32" height="22" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M-16 -11 L0 3 L16 -11" fill="none" stroke="{INK}" stroke-width="1.4"/><circle cx="0" cy="4" r="3.4" fill="{RED}"/></g>')
    save('play-still.svg', 420, 236, b, 'Five round stones A to E with arrows between them. A letter lies beside B')
