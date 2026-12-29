"""The pictures of A2 2.5: the valve with three wheels, the heaps of recipes, a difference, and the knocks of the last morning."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, arrow, cat, line, person, save, text

DARK, FLOOR, SHADE = '#3f454d', '#2f343b', '#7b828a'
DUNMIRRA = ('clara', dict(h=158, coat='#4b5a52', hair='#3b3a36'))
GERDISK = ('officer', dict(h=146, coat='#3d4f6b', hair='#77736c'))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def dot(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {extra}/>'


def graph(x0, y0, w, h, lo, hi):
    """The frame of a small drawing from nine to noon, and the function that finds a place in it."""
    at = lambda x, y: (x0+w*x/3, y0+h*(hi-y)/(hi-lo))
    b = [rect(x0-14, y0-12, w+28, h+24, '#fffdf7', f'stroke="{INK}" stroke-width="1.6"'), line(x0-8, at(0, 0)[1], x0+w+8, at(0, 0)[1], INK, 1.6)]
    return b, at


def curve(at, r, c, w=3, extra=''):
    pts = [at(k/20, r[0]+r[1]*k/20+r[2]*(k/20)**2) for k in range(61)]
    return '<path d="M'+' L'.join(f'{u:.1f} {v:.1f}' for u, v in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>'


def wheel(x, y, r, s, c='#dfb95a'):
    return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{PAPER}" stroke-width="3" stroke-dasharray="8 5"/>', text(x, y+r*.32, s, r*.95, INK, 'middle', 'font-weight="700"')]


if __name__ == '__main__':
    # ---- 1: the valve as a chalk drawing on the bricks
    W, H, FL = 760, 400, 330
    b = [rect(0, 0, W, H, '#5b463e'), rect(0, FL, W, H-FL, FLOOR)]
    b += [line(0, y, W, y, '#4c3a33', 2) for y in range(24, FL, 24)]
    chalk = 'fill="none" stroke="#f3eee2" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
    b += [f'<path d="M206 206 L334 206 M206 250 L334 250 M334 188 L334 268 L390 228 L446 188 L446 268 L390 228 L334 188 M390 228 L390 150 M346 150 L434 150 M446 206 L570 206 M446 250 L570 250" {chalk}/>']
    b += [rect(330, 42, 120, 56, '#d9b65c', f'rx="4" stroke="{INK}" stroke-width="2.4"')]+[dot(x, y, 3, INK) for x in (339, 441) for y in (51, 89)]+[text(390, 80, '12 : 0', 28, INK, 'middle', 'font-weight="700"')]
    for x, s, n in ((270, '6', '1'), (390, '1', 'x'), (510, '?', 'x²')):
        b += wheel(x, 292, 27, s, '#dfb95a' if s != '?' else '#c9ced3')+[text(x+44, 312, n, 22, PAPER)]
    b += [person(DUNMIRRA, 92, 390, 1.25, 1, 40), person('oliver', 634, 392, 1.2, -1, 40), person('alice', 712, 392, 1.2, -1)]
    save('1-wheels.svg', W, H, b, 'A chalk drawing of a valve on a brick wall. Below it are three wheels. The one with the name 1 shows a 6, the one with the name x shows a 1, and the one with the name x squared shows a question mark. Above the valve hangs a small plate with 12 and 0. The tall woman and the children stand beside it')

    # ---- 2: three heaps
    W, H = 760, 330
    b = [rect(0, 0, W, H, '#e8e0cc')]
    tones = ((BLUE, ''), (RED, 'stroke-dasharray="10 5"'), (GREEN, 'stroke-dasharray="3 5"'), (INK, ''))
    for x0, n, heap in ((44, 0, ((6, 1, -1), (3, -1, 0), (0, -3, 1), (0, 0, 0))), (288, 2, ((5, -1, 0), (-1, 1, 0), (2, 3, -1), (2, 0, 0))), (532, 4, ((7, -1, 0), (1, 1, 0), (4, -3, 1), (4, 0, 0)))):
        g, at = graph(x0, 62, 180, 200, -2.6, 7.4)
        b += g+[curve(at, r, c, 3, e) for r, (c, e) in zip(heap, tones, strict=True)]
        u, v = at(3, n)
        b += [dot(u, v, 8, GOLD, f'stroke="{INK}" stroke-width="2.4"'), text(x0+90, 36, str(n), 30, INK, 'middle', 'font-weight="700"')]
        b += [text(at(x, 0)[0], 300, str(9+x), 16) for x in range(4)]
    save('2-heaps.svg', W, H, b, 'Three drawings with the numbers 0, 2 and 4. In each of them four lines run from nine to noon. They begin in different places, and at noon they all meet in one point, at the height 0, 2 or 4')

    # ---- 3: the difference of two recipes from the heap with the two
    W, H = 760, 330
    b = [rect(0, 0, W, H, '#e8e0cc')]
    g, at = graph(54, 44, 270, 220, -2, 7)
    b += g+[curve(at, (5, -1, 0), BLUE, 4), curve(at, (-1, 1, 0), RED, 4, 'stroke-dasharray="11 6"')]
    b += [line(at(x, 5-x)[0], at(x, 5-x)[1]+5, at(x, x-1)[0], at(x, x-1)[1]-5, SHADE, 2.4, 'stroke-dasharray="3 5"') for x in (0, 1, 2)]
    b += [text(at(x, 0)[0]+14, at(x, 2)[1]+6, str(6-2*x), 18) for x in (0, 1, 2)]+[dot(*at(3, 2), 8, GOLD, f'stroke="{INK}" stroke-width="2.4"')]
    b += [text(at(x, 0)[0], 300, str(9+x), 16) for x in range(4)]+[arrow(356, 154, 402, 154, INK, 4, 14)]
    g, at = graph(442, 44, 270, 220, -2, 7)
    b += g+[curve(at, (6, -2, 0), GREEN, 5)]+[dot(*at(x, 6-2*x), 5, INK) for x in (0, 1, 2)]+[text(at(x, 0)[0]+16, at(x, 6-2*x)[1]-8, str(6-2*x), 18) for x in (0, 1, 2)]
    b += [dot(*at(3, 0), 8, GOLD, f'stroke="{INK}" stroke-width="2.4"')]+[text(at(x, 0)[0], 300, str(9+x), 16) for x in range(4)]
    save('3-difference.svg', W, H, b, 'On the left a falling and a rising line meet at noon at the height 2. The distances between them are 6, 4 and 2 at nine, ten and eleven. On the right these distances are drawn as a line of their own, and it is nought at noon')

    # ---- 4: the knocks of the morning
    W, H, FL = 760, 360, 296
    b = [rect(0, 0, W, H, DARK), rect(0, FL, W, H-FL, FLOOR)]
    for x, n in enumerate((6, 6, 4, 0)):
        u = 250+130*x
        b += [rect(u-30, FL-34*(k+1), 60, 30, '#e8c45a', f'rx="4" stroke="{INK}" stroke-width="1.6"') for k in range(n)]
        b += [text(u, 328, str(9+x), 20, PAPER)]
    b += [rect(350, FL-34*7, 60, 30, 'none', f'rx="4" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"'), text(436, FL-34*6-8, '7 ?', 22, PAPER), text(640, FL-14, '0', 34, PAPER, 'middle', 'font-weight="700"')]
    b += [rect(596, FL-4, 88, 4, PAPER), person(GERDISK, 60, 346, 1.2, 1, 20), person('oliver', 136, 348, 1.2, 1, 60), cat(708, 340, 1.0)]
    save('4-morning.svg', W, H, b, 'Four posts of yellow blocks, one for each hour: six at nine, six at ten, four at eleven and none at noon. Above the post of ten o clock a seventh block is only dashed, with a question mark')

    # ---- the play
    W, H = 460, 250
    b = [rect(0, 0, W, H, FLOOR)]
    g, at = graph(40, 32, 250, 160, -2, 9)
    b += g+[curve(at, (6, 1, 0), BLUE, 3)]+[dot(*at(x, 6+x), 5.5, INK) for x in range(4)]
    u, v = at(3, 0)
    b += [rect(u-9, v-9, 18, 18, 'none', f'stroke="{RED}" stroke-width="3"')]+[text(at(x, 0)[0], 230, str(9+x), 17, PAPER) for x in range(4)]
    for k, (s, n) in enumerate((('6', '1'), ('1', 'x'), ('?', 'x²'))):
        b += wheel(360, 50+66*k, 24, s, '#c9ced3' if s != '?' else '#dfb95a')+[text(410, 57+66*k, n, 20, PAPER)]
    save('play-still.svg', W, H, b, 'A line rises from 6 to 9 between nine o clock and noon, but a red square at noon says that it ought to be nought. Beside it are three wheels with 6, 1 and a question mark')
