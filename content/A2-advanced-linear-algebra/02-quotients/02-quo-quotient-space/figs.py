"""The pictures of A2 2.2: two ways to add, the hole on the floor, the pots of Gilmirk, and thirty forgotten turns."""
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


def gallery(w, h, floor):
    """The dark gallery with the white steam behind."""
    b = [rect(0, 0, w, h, DARK), rect(0, 34, w, floor-34, STEAM)]
    b += [f'<path d="M0 {y} C{w*.2:.0f} {y-14} {w*.35:.0f} {y+12} {w*.5:.0f} {y} S{w*.85:.0f} {y-12} {w} {y+4}" fill="none" stroke="#dde4e6" stroke-width="5"/>' for y in range(60, floor, 44)]
    return b+[rect(0, 0, w, 34, DARK), rect(0, floor, w, h-floor, FLOOR)]


def chain(at, y, marks, size=14, hot=None):
    """The chain with the numbers: at(s) is the place of the mark s."""
    b = [line(at(marks[0])-14, y, at(marks[-1])+14, y, INK, 2)]
    for s in marks:
        c = RED if s == hot else INK
        b += [rect(at(s)-13, y+3, 26, 20, '#fffdf7', f'rx="3" stroke="{c}" stroke-width="{2.4 if s == hot else 1}"'), text(at(s), y+18, minus(s), size, c)]
    return b


def square(x, y, r, c, extra=''):
    return rect(x-r, y-r, 2*r, 2*r, c, extra)


if __name__ == '__main__':
    # ---- 1: the table from above, Oliver adds the round pins, Alice adds the square ones
    W, H, K, R = 760, 380, 34, 44
    at = lambda s: 383+K*s
    hole = lambda x, y: (at(x), 104+R*y)
    ring = f'stroke="{PAPER}" stroke-width="2"'
    b = [rect(0, 0, W, H, FLOOR), rect(0, 0, W, 92, STEAM)]+chain(at, 14, range(-10, 10), 14, 5)
    b += [rect(at(0)-19, 92, 9*K+38, 5*R+26, '#dfe3e6', f'stroke="{INK}" stroke-width="2"')]
    b += [text(at(x), 358, str(x), 15, PAPER) for x in range(10)]+[text(at(0)-33, hole(0, y)[1]+5, str(y), 15, PAPER) for y in range(6)]
    b += [rect(at(5)-4, 40, 8, 56, SHADE), line(*hole(9.55, 2.275), *hole(5, 0), '#ffd95e', 17, 'opacity=".8"')]
    b += [dot(*hole(x, y), 4.2, '#8b939b') for x in range(10) for y in range(6)]
    b += [dot(*hole(*p), 9, BLUE, ring) for p in ((5, 1), (2, 0))]+[dot(*hole(7, 1), 12, BLUE, f'stroke="{INK}" stroke-width="3"')]
    b += [square(*hole(*p), 8, GREEN, ring) for p in ((3, 0), (6, 2))]+[square(*hole(9, 2), 10.5, GREEN, f'stroke="{INK}" stroke-width="3"')]
    b += [person('oliver', 50, 230, 1.0, 1, 10), person('alice', 50, 366, 1.0, 1, 20)]
    b += [dot(104, 160, 8, BLUE, ring), text(120, 166, '(5, 1) + (2, 0)', 19, PAPER, 'start'), text(120, 196, '= (7, 1)', 19, PAPER, 'start')]
    b += [square(104, 294, 7, GREEN, ring), text(120, 300, '(3, 0) + (6, 2)', 19, PAPER, 'start'), text(120, 330, '= (9, 2)', 19, PAPER, 'start')]
    save('1-two-ways.svg', W, H, b, 'The table from above. Oliver has the round blue pins in (5, 1) and (2, 0), and their sum is in (7, 1). Alice has the square green pins in (3, 0) and (6, 2), and their sum is in (9, 2). Both sums stand on the same beam of light, which ends at the number 5')

    # ---- 2: the table goes on over the floor
    W, H, K, R = 760, 420, 38, 46
    at = lambda s: 58+K*s
    hole = lambda x, y: (at(x), 104+R*y)
    b = [rect(0, 0, W, H, FLOOR), rect(0, 0, W, 92, STEAM)]+chain(at, 14, range(10), 14, 5)
    b += [line(0, y, W, y, '#3a4048', 2) for y in (190, 290, 390)]
    b += [rect(at(0)-19, 92, 9*K+38, 5*R+26, '#dfe3e6', f'stroke="{INK}" stroke-width="2"')]
    b += [rect(at(5)-4, 40, 8, 56, SHADE), line(*hole(17.5, 6.25), *hole(5, 0), '#ffd95e', 13, 'opacity=".6"'), arrow(*hole(16.6, 5.8), *hole(5.35, .18), GOLD, 3, 13)]
    for x in range(18):
        for y in range(7):
            u, v = hole(x, y)
            if x < 10 and y < 6:
                b += [dot(u, v, 4.2, '#8b939b')]
            else:
                b += [f'<circle cx="{u}" cy="{v}" r="4" fill="none" stroke="#c9ced3" stroke-width="1.6" stroke-dasharray="4 2"/>']
    b += [dot(*hole(9, 3), 9, BLUE, ring), dot(*hole(8, 3), 9, BLUE, ring)]
    u, v = hole(17, 6)
    b += [line(u-10, v-10, u+10, v+10, PAPER, 5), line(u-10, v+10, u+10, v-10, PAPER, 5), rect(u-104, v+5, 82, 26, FLOOR), text(u-62, v+24, '(17, 6)', 19, PAPER)]
    b += [person(DUNMIRRA, 560, 214, .92, 1, -25), person('oliver', 640, 214, .95, -1, 20), person('alice', 702, 214, .95, -1)]
    save('2-floor.svg', W, H, b, 'The iron table with sixty holes, and beside it the same pattern of holes in chalk on the floor. A cross on the floor marks the hole (17, 6). The light goes from there over the floor and over the table and arrives at the number 5')

    # ---- 3: the pots of Gilmirk
    W, H = 760, 330
    b = [rect(0, 0, W, H, '#f6f1e3'), rect(0, 292, W, 38, '#d9d0ba')]
    pot = {0: 210, 2: 380, 4: 550}
    for n, x in pot.items():
        b += [poly([(x-58, 60), (x+58, 60), (x+46, 142), (x-46, 142)], '#8d959c', f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"'), rect(x-64, 50, 128, 13, '#6d7680', f'rx="6" stroke="{INK}" stroke-width="2"'), text(x, 36, str(n), 22, INK, 'middle', 'font-weight="700"')]
        for i, q in enumerate((n, n+1)):
            b += [dot(x-24+48*i, 102, 17, PAPER if i == 0 else '#ffe7b0', f'stroke="{INK}" stroke-width="1.8"'), text(x-24+48*i, 109, str(q), 20)]
    b += [text(300, 226, '0 + 2 = 2', 26, BLUE), arrow(338, 200, 372, 152, BLUE, 3, 12), text(470, 270, '1 + 3 = 4', 26, RED), arrow(512, 244, 546, 152, RED, 3, 12)]
    b += [person(GILMIRK, 80, 306, 1.35, 1), person('alice', 680, 306, 1.35, -1, 25)]
    save('3-pots.svg', W, H, b, 'Three pots with the names 0, 2 and 4. In them are the numbers 0 and 1, 2 and 3, 4 and 5. The sum 0 + 2 = 2 goes into the pot 2, but 1 + 3 = 4 goes into the pot 4')

    # ---- 4: a hundred and twenty quarters
    W, H, C = 760, 370, 26
    b = [rect(0, 0, W, H, FLOOR)]
    for d in range(5):
        y = 26+66*d
        b += [text(208, y+34, str(d+1), 20, PAPER)]
        for t in range(6):
            x = 238+66*t
            b += [rect(x+C*(q % 2), y+C*(q//2), C, C, '#e8c45a' if t % 2 else '#f3e3ad', f'stroke="{INK}" stroke-width="1.4"') for q in range(4)]
            b += [rect(x, y, 2*C, 2*C, 'none', f'stroke="{PAPER}" stroke-width="2.6"')]
    b += [text(710, 201, '30', 54, PAPER, 'middle', 'font-weight="700"'), arrow(636, 184, 658, 184, PAPER, 3, 10)]
    b += [person(GILMIRK, 56, 352, 1.4, 1), person('oliver', 136, 354, 1.3, 1, 40)]
    save('4-quarters.svg', W, H, b, 'Five rows of small squares on the floor, one row for each day, one square for each hour. Four squares make a block, there are six blocks in each row, and beside them stands the number 30')

    # ---- the play
    W, H, K, R = 460, 250, 21, 28
    at = lambda s: 241+K*s
    hole = lambda x, y: (at(x), 70+R*y)
    b = [rect(0, 0, W, H, FLOOR), rect(0, 0, W, 58, STEAM)]
    b += [text(at(s), 22, minus(s), 12, RED if s == 5 else INK, 'middle', 'font-weight="700"' if s == 5 else '') for s in range(-10, 10)]
    b += [rect(at(0)-14, 58, 9*K+28, 5*R+26, '#dfe3e6', f'stroke="{INK}" stroke-width="1.6"')]
    b += [dot(*hole(x, y), 3.4, '#8b939b') for x in range(10) for y in range(6)]
    b += [dot(*hole(3, 0), 7, BLUE), dot(*hole(5, 1), 7, BLUE), dot(*hole(7, 2), 7, BLUE), dot(*hole(9, 3), 7, BLUE)]
    b += [square(*hole(*p), 6, GREEN) for p in ((2, 0), (4, 1), (6, 2), (8, 3))]
    b += [dot(60, 130, 9, BLUE, ring), text(100, 138, '+', 26, PAPER), square(140, 130, 8, GREEN, ring), text(100, 186, '= 5 ?', 26, PAPER)]
    save('play-still.svg', W, H, b, 'The table from above with the four round pins of the order three and the four square pins of the order two. Does it matter which ones one adds?')
