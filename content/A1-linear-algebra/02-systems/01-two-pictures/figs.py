"""The pictures of A1 2.1: the shop, the two drawings and the small door."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, paw, person, save, text

WALL, FLOOR, TEAL = '#efe2c8', '#a98a63', '#2f7f79'


def sack(x, y, s=1.0, c='#cdb48a', mark=''):
    """A full sack; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 C-40 -24 -34 -54 -12 -66 L-16 -78 L16 -78 L12 -66 C34 -54 40 -24 30 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<path d="M-13 -66 H13" stroke="#7a4a2b" stroke-width="4"/>{mark}</g>')


def scales(x, y, L=70, tilt=0, drop=150, c='#7d6a3a'):
    """A pair of hanging scales with its hook at (x, y). Returns the drawing and the middles of the two pans."""
    t = tilt*pi/180; ends = [(x-L*cos(t), y+30+L*sin(t)), (x+L*cos(t), y+30-L*sin(t))]
    b = [line(x, y-14, x, y+30, INK, 2.5), line(*ends[0], *ends[1], c, 7), f'<circle cx="{x}" cy="{y+30}" r="6" fill="{GOLD}" stroke="{INK}"/>']
    for ex, ey in ends:
        b += [line(ex, ey, ex-38, ey+drop, INK, 1.3), line(ex, ey, ex+38, ey+drop, INK, 1.3), f'<path d="M{ex-44:.1f} {ey+drop:.1f} H{ex+44:.1f} C{ex+34:.1f} {ey+drop+15:.1f} {ex-34:.1f} {ey+drop+15:.1f} {ex-44:.1f} {ey+drop:.1f} Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.3"/>']
    return ''.join(b), [(ex, ey+drop) for ex, ey in ends]


def iron(x, y, s=1.0):
    return f'<path d="M{x-10*s} {y} L{x-8*s} {y-19*s} H{x+8*s} L{x+10*s} {y} Z" fill="#59606c" stroke="{INK}"/><circle cx="{x}" cy="{y-23*s}" r="{4.5*s}" fill="none" stroke="#59606c" stroke-width="{3*s}"/>'


def room(w=760, h=400, floor=330):
    b = [f'<rect width="{w}" height="{h}" fill="{WALL}"/>', *(line(0, y, w, y, '#e4d4b4', 2) for y in range(80, floor, 50)), f'<rect y="{floor}" width="{w}" height="{h-floor}" fill="{FLOOR}"/>']
    return b+[line(0, y, w, y, '#94764f', 1.5) for y in range(floor+22, h, 24)]+[f'<rect width="{w}" height="26" y="22" fill="{WOOD}" stroke="{INK}"/>']


# ---- 1: the shop
b = room()
b += ['<path d="M596 0 L612 22 L640 22 L650 0 Z" fill="#bcd3e0"/>', *(line(624, y, 624, y+11, '#5b8fb0', 3) for y in (60, 96))]
s, pans = scales(150, 60, 74, 7, 182); b.append(s)
(px, py), (qx, qy) = pans
b += [sack(px, py, .8), iron(qx-20, qy), iron(qx+4, qy, 1.2), iron(qx+24, qy, .8)]
s, pans = scales(352, 60, 58, -4, 120); b.append(s)
b += [f'<path d="M{pans[0][0]-60:.0f} {pans[0][1]+30:.0f} q6 -9 0 -18 M{pans[0][0]+60:.0f} {pans[0][1]+30:.0f} q6 -9 0 -18" fill="none" stroke="#8a7a5a" stroke-width="2.5" stroke-linecap="round"/>']
b += [f'<rect x="508" y="284" width="238" height="14" fill="#8a5a34" stroke="{INK}"/><rect x="520" y="298" width="214" height="86" fill="{WOOD}" stroke="{INK}"/>', *(line(x, 298, x, 384, '#8a5a34', 2) for x in (573, 627, 681))]
b += [f'<path d="M590 280 C602 268 616 270 624 278 C634 270 648 268 660 280 L660 284 H590 Z" fill="#86aee0" stroke="{INK}"/>', line(624, 278, 624, 284, INK, 1.5), '<path d="M656 284 C664 300 658 318 664 336 L672 336 C674 312 668 298 670 284 Z" fill="#3f6fc4"/>']
b += [f'<path d="M640 342 L646 390 H694 L700 342 Z" fill="#9aa3ad" stroke="{INK}" stroke-width="1.5"/><ellipse cx="670" cy="342" rx="30" ry="7" fill="#1d4ed8" stroke="{INK}"/>']
b += [f'<circle cx="710" cy="116" r="4" fill="{INK}"/>', *(f'<g transform="rotate({a} 710 116)"><rect x="690" y="118" width="40" height="56" fill="#fffdf4" stroke="{INK}"/>{line(696, 134, 722, 134, SOFT, 2)}{line(696, 146, 724, 146, SOFT, 2)}{line(696, 158, 716, 158, SOFT, 2)}</g>' for a in (16, -12, 3))]
b += [person('abel', 296, 392, 1.02, -1, -8), person('alice', 556, 392, 1.05, 1, 50), person('oliver', 452, 392, 1.05, 1, -20), person('edmund', 372, 392, 1.05, -1, 34)]
save('1-shop.svg', 760, 400, b, 'A shop with large hanging scales: a sack hangs lower than the iron weights; Edmund, Professor Abel and Oliver look on; Alice points at slips of paper on a nail; a wet book lies on the counter and blue ink runs into a bucket')

# ---- 2: the streets
ox, oy, k = 56, 336, 24
X, Y = (lambda x: ox+k*x), (lambda y: oy-k*y)
b = [line(X(i), Y(0), X(i), Y(13), '#eee6d4', 1) for i in range(14)]+[line(X(0), Y(i), X(13), Y(i), '#eee6d4', 1) for i in range(14)]
b += [arrow(X(0), Y(0), X(13.6), Y(0), INK, 2), arrow(X(0), Y(0), X(0), Y(13.6), INK, 2)]
b += [text(X(i), oy+22, i, 14) for i in range(2, 13, 2)]+[text(ox-10, Y(i)+5, i, 14, INK, 'end') for i in range(2, 13, 2)]
b += [line(X(0), Y(10), X(10), Y(0), BLUE, 9, 'opacity=".25"'), line(X(1.75), Y(12.5), X(8), Y(0), RED, 9, 'opacity=".25"'), line(X(0), Y(10), X(10), Y(0), BLUE, 3), line(X(1.75), Y(12.5), X(8), Y(0), RED, 3)]
b += [f'<circle cx="{X(x)}" cy="{Y(y)}" r="4.5" fill="{PAPER}" stroke="{c}" stroke-width="2.5"/>' for x, y, c in ((9, 1, BLUE), (5, 5, BLUE), (2, 8, BLUE), (7, 2, RED), (5, 6, RED), (3, 10, RED))]
b += [line(X(6), Y(0), X(6), Y(4), INK, 1.4, 'stroke-dasharray="4 4"'), line(X(0), Y(4), X(6), Y(4), INK, 1.4, 'stroke-dasharray="4 4"'), f'<circle cx="{X(6)}" cy="{Y(4)}" r="8" fill="{GREEN}" stroke="{PAPER}" stroke-width="2"/>']
b += [text(X(6)+14, Y(4)-8, '(6, 4)', 18, GREEN, 'start'), text(X(3.6), Y(11.4), '2x + y = 16', 17, RED, 'start'), text(X(8.8), Y(2), 'x + y = 10', 17, BLUE, 'start'), text(X(13.3), oy-10, 'x', 18), text(ox+16, Y(13)-2, 'y', 18)]
save('2-streets.svg', 440, 372, b, 'Two straight lines on squared paper, one for x plus y equals ten and one for two x plus y equals sixteen; they cross in the point six, four')

# ---- 3: the arrows
ox, oy, k = 50, 360, 19.5
X, Y = (lambda x: ox+k*x), (lambda y: oy-k*y)
b = [line(X(i), Y(0), X(i), Y(17), '#eee6d4', 1) for i in range(13)]+[line(X(0), Y(i), X(12), Y(i), '#eee6d4', 1) for i in range(18)]
b += [arrow(X(0), Y(0), X(12.5), Y(0), INK, 2), arrow(X(0), Y(0), X(0), Y(17.8), INK, 2)]
b += [text(X(i), oy+22, i, 14) for i in range(2, 13, 2)]+[text(ox-10, Y(i)+5, i, 14, INK, 'end') for i in range(2, 17, 2)]
b += [arrow(X(i), Y(2*i), X(i+1), Y(2*i+2), BLUE, 4, 12) for i in range(6)]+[arrow(X(6+i), Y(12+i), X(7+i), Y(13+i), GOLD, 4, 12) for i in range(4)]
b += [f'<circle cx="{X(10)}" cy="{Y(16)}" r="13" fill="none" stroke="{GREEN}" stroke-width="3.5"/>', f'<circle cx="{X(0)}" cy="{Y(0)}" r="5" fill="{INK}"/>', text(X(10)+20, Y(16)+6, '(10, 16)', 18, GREEN, 'start')]
b += [text(X(3)+16, Y(6)+20, '6 · (1, 2)', 18, BLUE, 'start'), text(X(8)+14, Y(14)+14, '4 · (1, 1)', 18, '#8f6b12', 'start')]
save('3-arrows.svg', 360, 394, b, 'Six blue arrows one to the right and two up, then four golden arrows one to the right and one up; they lead from nought to the point ten, sixteen')

# ---- 4: the small door
b = room(620, 380, 312)[:-1]
b += [f'<path d="M226 316 V150 H394 V316 Z" fill="#cbb692" stroke="{INK}" stroke-width="2"/>', f'<rect x="242" y="164" width="136" height="148" fill="#5f3f28" stroke="{INK}" stroke-width="2"/>', *(line(x, 166, x, 311, '#4a2f1d', 2.5) for x in (276, 310, 344))]
b += [f'<rect x="242" y="{y}" width="136" height="9" fill="#3a3f47"/>' for y in (184, 282)]
star = ' '.join(f'{310+r*sin(pi*i/8):.1f},{236-r*cos(pi*i/8):.1f}' for i in range(16) for r in ((27 if i % 2 == 0 else 13),))
b += [f'<polygon points="{star}" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>', f'<circle cx="310" cy="236" r="7.5" fill="#17120e" stroke="{INK}"/>', '<rect x="244" y="312" width="132" height="4" fill="#17120e"/>']
b += [sack(66, 362, 1.75), sack(168, 372, 1.5, '#bfa071'), sack(560, 366, 1.8), sack(486, 376, 1.2, '#d8c49b')]
b.append(cat(330, 360, 1.05))
b += [paw(x, y, .42, BLUE) for x, y in ((216, 366), (242, 352), (268, 366), (292, 352))]
save('4-door.svg', 620, 380, b, 'Between big sacks a low dark door without a handle; it has a round keyhole with a golden star around it; the black cat sits in front of it, and blue paw marks lead to him')

# ---- the play, standing still
b = [f'<rect width="420" height="300" fill="{PAPER}"/>']
k = 13
b += [line(24+k*i, 60, 24+k*i, 216, '#eee6d4', 1) for i in range(13)]+[line(24, 60+k*i, 180, 60+k*i, '#eee6d4', 1) for i in range(13)]
b += [line(24, 216-130, 24+130, 216, BLUE, 3), line(24+13*2, 60, 24+13*8, 216, RED, 3), f'<circle cx="{24+13*5}" cy="{216-13*5}" r="7" fill="{GOLD}" stroke="{INK}"/>', line(24, 216, 180, 216, INK, 2), line(24, 60, 24, 216, INK, 2)]
u, v = 14.5, 9.6
b += [line(232, 216, 404, 216, INK, 2), line(232, 60, 232, 216, INK, 2), arrow(232, 216, 232+5*u, 216-10*v, BLUE, 4, 13), arrow(232+5*u, 216-10*v, 232+10*u, 216-15*v, GOLD, 4, 13), f'<circle cx="{232+10*u}" cy="{216-16*v}" r="11" fill="none" stroke="{GREEN}" stroke-width="3"/>']
b += [text(102, 40, '5, 5', 20), text(318, 40, '10, 15', 20)]
b += [line(60, y, 360, y, SOFT, 5)+f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" stroke="{INK}"/>' for y, x, c in ((250, 185, BLUE), (280, 185, GOLD))]
save('play-still.svg', 420, 300, b, 'On the left two lines and a point beside their crossing; on the right a walk of a blue and a golden arrow that ends one step below the goal; below are two sliders')
