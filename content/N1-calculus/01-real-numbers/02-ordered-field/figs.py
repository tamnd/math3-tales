"""The pictures of N1 1.2. On the table the marks are 40 and 100 centimetres, on the river the numbers are metres."""
from math import sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SNOW, IRON, ROPE = '#f4f6f4', '#55606a', '#d9c49a'
FENOTH = ('officer', dict(coat='#2b4a8a', hair='#b9b4aa', h=126))


def cup(x, y, c, s=1.0):
    """A cup; (x, y) is the middle of its base."""
    return (f'<path d="M{x-11*s:.1f} {y-20*s:.1f} H{x+11*s:.1f} L{x+8*s:.1f} {y:.1f} H{x-8*s:.1f} Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M{x+11*s:.1f} {y-16*s:.1f} q{9*s:.1f} 1 {-1*s:.1f} {10*s:.1f}" fill="none" stroke="{INK}" stroke-width="{2*s:.1f}"/>')


def pepper(x, y, s=1.0):
    return (f'<path d="M{x-6*s:.1f} {y-16*s:.1f} L{x-8*s:.1f} {y:.1f} H{x+8*s:.1f} L{x+6*s:.1f} {y-16*s:.1f} Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>'
            f'<circle cx="{x:.1f}" cy="{y-21*s:.1f}" r="{6.5*s:.1f}" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>')


def boot(x, y, look, c='#7d93a3'):
    """A wet print of a boot from the side of the picture, look says where it goes."""
    return f'<g transform="translate({x} {y}) scale({look} 1)" fill="{c}" opacity=".75"><ellipse cx="4" cy="0" rx="9" ry="3.6"/><ellipse cx="-10" cy="0" rx="4" ry="3"/></g>'


def bare(g):
    """The ferrywoman without her cap: the three pieces of the cap go away, and she gets hair on top."""
    head, cap = g.split('<path d="M-19', 1)
    hy = -126+17
    return head+f'<path d="M-16.5 {hy+3} C-21 {hy-20} 12 {hy-25} 15.5 {hy-4} C6 {hy-4} -4 {hy-9} -8 {hy-6} C-10 {hy-2} -12 {hy+2} -16.5 {hy+3} Z" fill="#b9b4aa"/>'+cap.split('/>', 3)[3]


# ---- 1: the ferry house on Tuesday morning
b = ['<rect width="760" height="400" fill="#ead9bd"/>'] + [line(0, y, 760, y, '#d8c29d', 1.4) for y in range(32, 290, 32)]
b += ['<rect y="292" width="760" height="108" fill="#c9a878"/>'] + [line(0, y, 760, y, '#ad8b5c', 1.3) for y in (316, 344, 374)]
b += [f'<rect x="34" y="96" width="92" height="198" fill="#cfe0ea" stroke="{INK}" stroke-width="3"/>', f'<path d="M36 230 C60 216 96 222 125 212 V293 H36 Z" fill="{SNOW}"/>', f'<path d="M126 96 L160 116 V312 L126 294 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', f'<circle cx="153" cy="190" r="4" fill="{GOLD}"/>']
b += [f'<circle cx="{34+(i*37) % 88+2}" cy="{104+(i*53) % 116}" r="2.6" fill="#fff"/>' for i in range(16)]
b += [f'<rect x="222" y="58" width="150" height="196" rx="4" fill="#f7efd8" stroke="{INK}" stroke-width="2"/>']
for i in range(12):
    y = 74+15*i
    b.append(f'<circle cx="234" cy="{y}" r="3" fill="{IRON}"/>')
    if i < 11: b.append(line(245, y, 245+(104, 84, 96, 110, 70, 100, 88, 108, 92, 100, 80)[i], y, '#8d8672', 2.4))
b += ['<g transform="translate(240 252)"><path d="M-22 -4 C-24 -25 22 -27 22 -4 Z" fill="#2b4a8a" stroke="#3b3a36" stroke-width="1.4"/><path d="M-22 -3 H30" stroke="#3b3a36" stroke-width="5" stroke-linecap="round"/><circle cx="8" cy="-12" r="3.6" fill="#c79a2b"/></g>']
b += [f'<rect x="396" y="92" width="104" height="106" fill="#43484b" stroke="{WOOD}" stroke-width="6"/>', text(448, 132, '162', 21, '#f3f1e8'), text(448, 158, '141', 21, '#f3f1e8'), line(422, 166, 474, 166, '#f3f1e8', 2), text(448, 190, '303', 23, '#f8e08a')]
b += [f'<rect x="662" y="178" width="76" height="118" rx="5" fill="{IRON}" stroke="{INK}" stroke-width="2"/>', '<rect x="676" y="218" width="48" height="34" fill="#f3a45c" stroke="#3b3a36" stroke-width="2"/>', f'<rect x="690" y="0" width="20" height="178" fill="{IRON}" stroke="{INK}" stroke-width="2"/>']
b += [f'<path d="M604 270 H642 L638 304 H608 Z" fill="#33312e" stroke="{INK}"/>', line(632, 272, 650, 226, WOOD, 5), f'<path d="M604 270 C606 246 640 246 642 270" fill="none" stroke="{INK}" stroke-width="2"/>']
b += [person('alice', 392, 322, .98, 1, -20), person('abel', 566, 322, .98, -1, -24), bare(person(FENOTH, 478, 322, .98, -1, 24))]
b += [f'<rect x="356" y="262" width="230" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', line(372, 276, 366, 350, '#7a5c36', 8), line(570, 276, 576, 350, '#7a5c36', 8)]
b += [cup(426, 262, '#fff', .9), cup(536, 262, '#9cc3d8', .9), f'<path d="M462 262 C458 246 492 246 494 262 Z" fill="#c98f4b" stroke="{INK}"/>', f'<path d="M372 262 V244 H388 V262 Z" fill="#dbe7ec" stroke="{INK}"/>', line(380, 246, 374, 214, GREEN, 3), line(378, 232, 390, 218, GREEN, 3)]
b += [person('oliver', 150, 340, 1, 1, -30), cat(690, 340, .8, look=-1)]
b += [boot(330-44*i, 354, -1) for i in range(6)] + [boot(118+44*i, 378, 1) for i in range(6)]
save('1-house.svg', 760, 400, b, 'A room with a stove and a table. A boy stands at the open door, and on the floor wet prints go to the door and come back. On the wall is a board with eleven lines and twelve nails, and on the last nail hangs a cap. A slate says 162, 141 and 303')

# ---- 2: the bill of Monday, call after call
STOPS = [0, 100, 150, 140]


def px(v):
    return 60+4*v


b = [f'<rect x="{px(0)}" y="34" width="{4*150}" height="10" fill="{ROPE}" stroke="#8a7348"/>'] + [line(px(v), 30, px(v), 48, INK, 2)+text(px(v), 24, str(v), 14) for v in (0, 50, 100, 150)]
b.append(line(px(100*sqrt(2)), 28, px(100*sqrt(2)), 338, RED, 1.6, 'stroke-dasharray="5 5"'))
rows = [(p, q, str(abs(q-p))) for p, q in zip(STOPS, STOPS[1:], strict=False)]
for i, (p, q, label) in enumerate(rows):
    y = 84+46*i
    b += [arrow(px(p), y, px(q), y, BLUE if q > p else GREEN, 4, 13), text((px(p)+px(q))/2+(0 if abs(q-p) > 20 else -40), y+(-9 if abs(q-p) > 20 else 5), label, 17, BLUE if q > p else GREEN)]
b += [arrow(px(140), 222, px(141.67), 222, BLUE, 3, 6), arrow(px(141.67), 236, px(141.38), 236, GREEN, 2, 3), text(px(140)-34, 234, '2', 17, BLUE), line(px(0), 262, px(150), 262, SOFT, 2), text(px(150)+46, 164, '162', 22, INK), f'<path d="M{px(150)+8} 72 q10 0 10 16 V148 q0 10 6 10 q-6 0 -6 10 V226 q0 16 -10 16" fill="none" stroke="{INK}" stroke-width="1.6"/>']
b += [arrow(px(141.42), 296, px(0), 296, GREEN, 4, 13), text(px(70), 287, '141', 17, GREEN), text(px(150)+46, 303, '141', 22, INK), line(px(150)+20, 316, px(150)+72, 316, INK, 1.6), text(px(150)+46, 340, '303', 24, RED)]
save('2-monday.svg', 740, 356, b, 'A scale from 0 to 150 metres. Arrows below it go 100 to the right, 50 to the right, 10 to the left, then 2 in small pieces, and at the end 141 to the left. The lengths together are 303')

# ---- 3: from cup to cup over the pepper
b = []


def at(v):
    return 40+4.6*v


for row, (stop, good) in enumerate(((70, True), (120, False), (20, False))):
    y = 96+118*row
    b += [f'<rect x="{at(5):.1f}" y="{y}" width="{4.6*125:.1f}" height="16" fill="#f6e08e" stroke="#9c8430"/>'] + [line(at(v), y, at(v), y+(9 if v % 10 == 0 else 5), '#6d5c22', 1.1) for v in range(5, 131, 5)] + [text(at(v), y+31, str(v), 12) for v in range(10, 131, 10)]
    b += [f'<rect x="{at(40):.1f}" y="{y}" width="{4.6*60:.1f}" height="16" fill="{BLUE}" opacity=".18"/>', cup(at(40), y, '#fff'), cup(at(100), y, '#9cc3d8'), pepper(at(stop), y)]
    lo, hi = (40, 100)
    b += [arrow(at(lo), y-34, at(stop), y-34, BLUE, 3, 10), arrow(at(stop), y-44 if not good else y-34, at(hi), y-44 if not good else y-34, GREEN, 3, 10)]
    a, c = abs(stop-lo), abs(hi-stop)
    b += [text(at(136)+22, y+8, f'{a} + {c}', 17), text(at(136)+22, y+30, f'= {a+c}', 19, INK if good else RED)]
save('3-stops.svg', 760, 380, b, 'Three times the same tape measure with a cup at 40 and a cup at 100. With the pepper pot at 70 the way is 30 and 30. With the pot at 120 it is 80 and 20, and with the pot at 20 it is 20 and 80')

# ---- 4: the bathtub
X, Y = (lambda v: 70+4.1*v), (lambda c: 330-2.05*c)
b = [line(X(0), Y(0), X(142), Y(0), INK, 2), line(X(0), Y(0), X(0), Y(150), INK, 2)] + [line(X(v), Y(0), X(v), Y(0)+6, INK, 1.4)+text(X(v), Y(0)+22, str(v), 14) for v in range(0, 141, 20)]
b += [line(X(0), Y(c), X(142), Y(c), SOFT, 1)+text(X(0)-20, Y(c)+5, str(c), 14) for c in (20, 40, 60, 80, 100, 120, 140)]
b += [f'<path d="M{X(0)} {Y(140)} L{X(40)} {Y(60)} H{X(100)} L{X(138)} {Y(136)} V{Y(140)} Z" fill="#cfe4ec" opacity=".75"/>', f'<path d="M{X(0)} {Y(140)} L{X(40)} {Y(60)} H{X(100)} L{X(138)} {Y(136)}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>']
b += [cup(X(40), Y(0), '#fff', .9), cup(X(100), Y(0), '#9cc3d8', .9), line(X(40), Y(12), X(40), Y(60), INK, 1.2, 'stroke-dasharray="4 4"'), line(X(100), Y(12), X(100), Y(60), INK, 1.2, 'stroke-dasharray="4 4"')]
b += [line(X(110), Y(80), X(120), Y(80), RED, 2.4)+line(X(120), Y(80), X(120), Y(100), RED, 2.4), text(X(115), Y(80)+18, '10', 15, RED), text(X(120)+16, Y(90)+5, '20', 15, RED), text(X(70), Y(60)-10, '60', 18, BLUE)]
b += [f'<circle cx="{X(s):.1f}" cy="{Y(abs(s-40)+abs(s-100)):.1f}" r="6" fill="{GOLD}" stroke="{INK}"/>' for s in (10, 55, 70, 86, 110, 120)]
save('4-tub.svg', 680, 366, b, 'A curve like a bathtub. Its bottom is flat at the height 60 from the place 40 to the place 100. On both sides it goes up, 20 upwards for each 10 sideways. Six golden dots lie on it')

# ---- 5: two strings beside the tape
u = 37.5; h = sqrt(50**2-u**2); K = 6


def q(v, w):
    return 90+K*(v-30), 270-K*w


b = [f'<rect width="600" height="340" fill="{PAPER}"/>', f'<rect x="{q(24, 0)[0]}" y="270" width="{K*89}" height="18" fill="#f6e08e" stroke="#9c8430"/>'] + [line(q(v, 0)[0], 270, q(v, 0)[0], 279, '#6d5c22', 1.1) for v in range(25, 116, 5)] + [text(q(v, 0)[0], 306, str(v), 14) for v in range(30, 111, 10)]
ax, bx, (cx, cy) = q(40, 0), q(100, 0), q(40+u, h)
b += [line(*ax, cx, cy, BLUE, 3.5), line(*bx, cx, cy, GREEN, 3.5), text((ax[0]+cx)/2-18, (ax[1]+cy)/2-6, '50', 18, BLUE), text((bx[0]+cx)/2+18, (bx[1]+cy)/2-6, '40', 18, GREEN)]
b += [f'<path d="M{ax[0]+K*50*c:.1f} {270-K*50*sqrt(1-c*c):.1f} A{K*50} {K*50} 0 0 1 {ax[0]+K*50:.1f} 270" fill="none" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="5 6"/>' for c in (.6,)]
b += [f'<path d="M{bx[0]-K*40:.1f} 270 A{K*40} {K*40} 0 0 1 {bx[0]-K*40*.35:.1f} {270-K*40*sqrt(1-.35**2):.1f}" fill="none" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="5 6"/>']
b += [f'<circle cx="{x}" cy="{y}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>' for x, y in (ax, bx)] + [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7" fill="{RED}"/>']
save('5-strings.svg', 600, 326, b, 'A tape measure with coins at 40 and 100. A string of 50 from the first coin and a string of 40 from the second one meet at a red point above the tape')

# ---- the still picture of the play
b = [f'<rect x="20" y="150" width="380" height="14" fill="{ROPE}" stroke="#8a7348"/>'] + [line(20+38*i, 150, 20+38*i, 164, INK, 1.2) for i in range(11)]
b += [f'<rect x="{x-5}" y="112" width="10" height="38" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' for x in (110, 262)] + [arrow(110, 96, 330, 96, BLUE, 4, 13), arrow(330, 78, 262, 78, GREEN, 4, 13), pepper(330, 150, 1.3), text(186, 196, '60', 20), text(220, 84, '?', 26, RED)]
save('play-still.svg', 420, 220, b, 'A rope with two posts and a pepper pot outside. One arrow goes past the second post to the pot, and one arrow comes back')
