"""The pictures of A2 2.4: the ring between the lamp and two curtains, the net, three directions of which one arrives, and the thin steam."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, arrow, line, person, save, text

DARK, FLOOR, STEAM, IRON, SHADE = '#3f454d', '#2f343b', '#eef2f3', '#6d7680', '#7b828a'
DUNMIRRA = ('clara', dict(h=158, coat='#4b5a52', hair='#3b3a36'))
GERDISK = ('officer', dict(h=146, coat='#3d4f6b', hair='#77736c'))
GILMIRK = ('magnus', dict(h=126, coat='#8a7345', hair='#6b4a2f'))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" {extra}/>'


def dot(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {extra}/>'


def minus(n):
    return str(n).replace('-', '−')


def chain(at, y, marks, size=14, hot=None):
    """The chain with the numbers: at(s) is the place of the mark s."""
    b = [line(at(marks[0])-14, y, at(marks[-1])+14, y, INK, 2)]
    for s in marks:
        c = RED if s == hot else INK
        b += [rect(at(s)-13, y+3, 26, 20, '#fffdf7', f'rx="3" stroke="{c}" stroke-width="{2.4 if s == hot else 1}"'), text(at(s), y+18, minus(s), size, c)]
    return b


if __name__ == '__main__':
    # ---- 1: the two banks from the side
    W, H, FL = 760, 400, 320
    b = [rect(0, 0, W, H, DARK), rect(0, FL, W, H-FL, FLOOR), rect(0, 34, 176, FL-34, STEAM), poly([(446, 50), (500, 34), (500, FL+34), (446, FL)], STEAM, 'opacity=".95"')]
    b += [f'<path d="M0 {y} C50 {y-14} 110 {y+12} 176 {y}" fill="none" stroke="#dde4e6" stroke-width="5"/>' for y in (120, 164, 208, 252, 296)]
    b += [line(10, 62, 170, 62, INK, 2)]
    for s in range(1, 6):
        c = RED if s == 3 else INK
        b += [rect(-5+31*s-12, 65, 25, 22, '#fffdf7', f'rx="3" stroke="{c}" stroke-width="{2.6 if s == 3 else 1}"'), text(-5+31*s, 82, str(s), 15, c)]
    b += [f'<path d="M83 {FL} L84 232 Q88 224 92 232 L93 {FL} Z" fill="{SHADE}"/>', line(88, 90, 88, 222, SHADE, 1.4, 'stroke-dasharray="3 6"')]
    # the net on the first curtain, seen from the side
    b += [line(510+u, 60-6*k, 510+u, FL+20-6*k+14, '#8b6a3c', 1.8) for k, u in enumerate((0, 12, 24, 36))]
    b += [line(510, y, 546, y-16, '#8b6a3c', 1.8) for y in range(76, 340, 32)]
    b += [dot(476, 196, 9, SHADE), line(476, 205, 476, 318, SHADE, 4)]
    # Gilmirk with the spare table and the spare lamp
    b += [rect(292, 372, 74, 18, '#8c4a3f', f'rx="8" stroke="{INK}" stroke-width="1.6"')]
    b += [poly([(414, 196), (414, 222), (252, 244), (252, 232)], '#ffe9a8', 'opacity=".6"'), poly([(252, 232), (252, 244), (93, 262), (93, 236)], '#ffe9a8', 'opacity=".35"')]
    b += [person(GILMIRK, 330, 376, 1.2, -1, 25)]
    b += [rect(196, 290, 120, 12, IRON, f'stroke="{INK}" stroke-width="2"'), rect(204, 302, 9, 82, IRON), rect(300, 302, 9, 82, IRON), line(252, 290, 252, 238, INK, 5), dot(252, 236, 5, GOLD, f'stroke="{INK}" stroke-width="1.4"')]
    b += [rect(404, 184, 30, 48, '#7a5a35', f'rx="5" stroke="{INK}" stroke-width="2"'), line(419, 232, 419, 384, '#7a5a35', 6)]
    # the signal table with the needle and the ring
    b += [poly([(722, 164), (722, 190), (640, 190), (640, 178)], '#ffe9a8', 'opacity=".7"'), poly([(640, 178), (640, 190), (484, 206), (484, 188)], '#ffe9a8', 'opacity=".4"')]
    b += [rect(566, 290, 146, 12, IRON, f'stroke="{INK}" stroke-width="2"'), rect(576, 302, 10, 84, IRON), rect(692, 302, 10, 84, IRON), line(640, 290, 640, 136, INK, 4)]
    b += [line(633, y, 647, y, INK, 2) for y in (262, 223, 184, 145)]
    b += [f'<ellipse cx="640" cy="184" rx="15" ry="8" fill="none" stroke="{GOLD}" stroke-width="6"/>']
    b += [rect(716, 152, 44, 50, '#7a5a35', f'rx="5" stroke="{INK}" stroke-width="2"'), person('oliver', 604, 392, .82, 1, 60), person(GERDISK, 670, 392, .8, -1)]
    save('1-two-banks.svg', W, H, b, 'The gallery from the side. On the right a lamp and a table with a long needle, and a ring sits on the second notch of the needle. Its shadow falls on a thin bank of steam with a net of string. Behind it, in the gap, a round man sits at a second table with a pin and a lamp, and the shadow of this pin falls on the old steam under the number 3')

    # ---- 2: the net, and the table of Gilmirk from above
    W, H = 760, 330
    b = [rect(0, 0, W, H, FLOOR), rect(26, 40, 330, 220, STEAM, f'stroke="{INK}" stroke-width="2"')]
    at = lambda p: 48+32*p
    up = lambda q: 226-52*q
    b += [line(at(p), 52, at(p), 246, RED if p == 0 else '#8b6a3c', 3.4 if p == 0 else 1.8) for p in range(10)]+[line(36, up(q), 346, up(q), '#8b6a3c', 1.8) for q in range(4)]
    b += [text(at(p), 284, str(p), 15, PAPER) for p in range(10)]+[text(14, up(q)+5, str(q), 15, PAPER) for q in range(4)]
    b += [dot(at(7), up(2), 12, '#59616a', f'stroke="{PAPER}" stroke-width="2"')]
    b += [arrow(364, 122, 392, 122, PAPER, 3, 11)]
    at = lambda p: 432+33*p
    hole = lambda p, q: (at(p), 104+34*q)
    b += [rect(400, 0, 360, 92, STEAM)]+chain(at, 14, range(10), 14, 3)
    b += [rect(at(0)-18, 92, 9*33+36, 5*34+26, '#dfe3e6', f'stroke="{INK}" stroke-width="2"'), rect(at(3)-4, 40, 8, 56, SHADE), line(*hole(9.4, 3.2), *hole(3, 0), '#ffd95e', 14, 'opacity=".8"')]
    b += [dot(*hole(p, q), 4, '#8b939b') for p in range(10) for q in range(6)]+[arrow(*hole(6.6, 1.8), *hole(3.4, .2), GOLD, 3, 12), dot(*hole(7, 2), 10, INK, f'stroke="{PAPER}" stroke-width="2"')]
    b += [text(at(p), 314, str(p), 15, PAPER) for p in range(10)]
    save('2-net.svg', W, H, b, 'On the left a net of string with the numbers 0 to 9 across and 0 to 3 up, and a dark shadow at seven across and two up. On the right a table from above with a pin in the hole of row 2 and column 7. The light goes from it to the number 3 on the chain')

    # ---- 3: three, two, one
    W, H = 760, 330
    b = [rect(0, 0, W, H, '#f6f1e3'), rect(0, 296, W, 34, '#d9d0ba')]
    for x in (300, 520):
        b += [poly([(x-16, 66), (x+16, 54), (x+16, 284), (x-16, 296)], '#dbe4e8', f'stroke="{SHADE}" stroke-width="2"')]
    b += [line(74, 296, 74, 84, INK, 4), f'<ellipse cx="74" cy="124" rx="19" ry="10" fill="none" stroke="{GOLD}" stroke-width="7"/>', rect(664, 157, 54, 50, '#fffdf7', f'rx="5" stroke="{RED}" stroke-width="3"'), text(691, 192, '3', 28, RED)]
    b += [arrow(116, 242, 276, 242, RED, 5, 15), line(292, 230, 308, 254, RED, 5), line(292, 254, 308, 230, RED, 5)]
    b += [line(116, 118, 498, 118, GREEN, 5, 'stroke-dasharray="14 8"'), line(512, 106, 528, 130, GREEN, 5), line(512, 130, 528, 106, GREEN, 5)]
    b += [arrow(116, 182, 654, 182, BLUE, 7, 18)]
    b += [text(196, 230, '2, 1, 0', 17), text(196, 106, '2, 0, 1', 17)]
    b += [text(x, 40, n, 34, INK, 'middle', 'font-weight="700"') for x, n in ((190, '3'), (410, '2'), (600, '1'))]+[text(300, 40, '−1', 22, RED), text(520, 40, '−1', 22, GREEN)]
    save('3-three-two-one.svg', W, H, b, 'Three arrows start at a ring on the left, under the number 3. The red one with the walk 2, 1, 0 ends at the first curtain. The dashed green one with the walk 2, 0, 1 ends at the second curtain. The blue one goes through both and arrives at the number on the chain. Between the curtains stands the number 2, and behind them the number 1')

    # ---- 4: Monday evening
    W, H, FL = 760, 400, 300
    b = [rect(0, 0, W, H, DARK), rect(0, 34, W, FL-34, '#6a5148')]
    b += [line(0, y, W, y, '#574239', 2) for y in range(58, FL, 24)]+[line(x+(18 if k % 2 else 0), 34+24*k, x+(18 if k % 2 else 0), 58+24*k, '#574239', 2) for k in range(11) for x in range(20, W, 44)]
    b += [f'<path d="M0 {y} C160 {y-24} 240 {y+20} 380 {y} S640 {y-20} 760 {y+6}" fill="none" stroke="{STEAM}" stroke-width="{w}" opacity=".32"/>' for y, w in ((130, 14), (196, 20), (262, 34))]
    b += [rect(0, FL, W, H-FL, FLOOR)]
    at = lambda s: 46+36*s
    b += chain(at, 48, range(-1, 10), 14)
    b += [line(430+28*k, 96, 430+28*k, 318, RED if k == 0 else '#c9a86a', 3 if k == 0 else 2) for k in range(9)]+[line(422, 118+46*k, 662, 118+46*k, '#c9a86a', 2) for k in range(5)]+[line(414, 96, 670, 96, INK, 4)]
    b += [f'<path d="M150 {FL} L152 226 Q156 218 160 226 L162 {FL} Z" fill="{SHADE}" opacity=".35"/>']
    b += [person(DUNMIRRA, 70, 390, 1.1, 1), person('abel', 204, 390, 1.08, 1), person('oliver', 286, 392, 1.1, 1), person('alice', 356, 392, 1.1, 1), person(GILMIRK, 548, 392, 1.12, -1, 60), person(GERDISK, 690, 390, 1.08, -1)]
    b += [rect(574, 338, 46, 20, '#8c4a3f', f'rx="8" stroke="{INK}" stroke-width="1.6" transform="rotate(-14 597 348)"')]
    save('4-thin.svg', W, H, b, 'The gallery in the evening. A brick wall can be seen through the last thin strips of steam. A net of string hangs from a rod with nothing behind it. A very pale shadow stands under the chain with numbers. The professor, the children, the tall woman and the two signallers stand there, and the round one has a cushion under his arm')

    # ---- the play
    W, H = 460, 250
    b = [rect(0, 0, W, H, FLOOR)]
    hole = lambda x, y: (32+19*x, 70+22*y)
    b += [rect(18, 56, 199, 138, '#dfe3e6', f'stroke="{INK}" stroke-width="1.6"')]+[dot(*hole(x, y), 3, '#8b939b') for x in range(10) for y in range(6)]
    b += [f'<circle cx="{hole(5, 1)[0]}" cy="{hole(5, 1)[1]}" r="9" fill="none" stroke="{GOLD}" stroke-width="5"/>', dot(*hole(5, 1), 3.4, INK)]
    at, up = lambda p: 258+19*p, lambda q: 174-28*q
    b += [rect(240, 56, 204, 138, STEAM)]+[line(at(p), 64, at(p), 186, RED if p == 0 else '#8b6a3c', 2.6 if p == 0 else 1.3) for p in range(10)]+[line(246, up(q), 438, up(q), '#8b6a3c', 1.3) for q in range(4)]
    b += [dot(at(3), up(1), 8, '#59616a'), arrow(130, 34, 330, 34, PAPER, 3, 11), text(230, 232, '?', 30, PAPER, 'middle', 'font-weight="700"')]
    save('play-still.svg', W, H, b, 'On the left a table from above with a ring over the hole of column 5 and row 1. On the right the net with the shadow at three across and one up. Below them a question mark')
