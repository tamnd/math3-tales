"""The pictures of tale S3 10.5: two Fridays on one board, and a square that is worth 10 eggs in one bar and 5 in the other.

Every bar is drawn from its eggs and from what one square is worth. Oliver's bar has squares of 5 that are as large as squares of 10, and that is the trouble.
"""
import runpy
from pathlib import Path
from types import SimpleNamespace

import kit
from landing import DARK, INK
from market import BED, BOX, board, cart, closed_box, cloth, egg, guest, hall, yard
from sheet import Sheet, both

D = SimpleNamespace(**runpy.run_path(str(Path(__file__).resolve().parent.parent / 'door.py')))
LAST, THIS = 80, 45
RED, BLUE = '#d2694f', '#5f97c9'
OLIVER = THIS // 5                            # his squares, 5 eggs in each
READ = OLIVER * 10                            # what the scale of tens says beside them
assert (LAST // 10, OLIVER, READ, LAST // 5) == (8, 9, 90, 16) and READ > LAST > THIS
TEXT = {'en': dict(last='last Friday', this='this Friday', title='Eggs sold', l='last', t='this', five='1 square: 5 eggs', ten='1 square: 10 eggs'),
        'vi': dict(last='tuần trước', this='tuần này', title='Trứng đã bán', l='trước', t='này', five='1 ô: 5 quả', ten='1 ô: 10 quả')}


def bean(x, y, turn=0):
    return f'<path transform="translate({x:.1f} {y:.1f}) rotate({turn})" d="M-11 1 Q-11 -9 0 -8 Q11 -9 11 1 Q10 8 5 6 Q0 3 -5 6 Q-10 8 -11 1 Z" fill="#8a3b2e" stroke="{INK}" stroke-width="1.8"/>'


def cups(s, y, n, each):
    """A bar that lies on its side: n cups, and the beans of each cup in front of it in rows of five. It returns the number of beans."""
    for i in range(n):
        x = 142 + 140 * i
        s.add(D.cup(x, y, 1.5, RED))
        for j in range(each):
            s.add(bean(x - 50 + 25 * (j % 5), y + 24 + 24 * (j // 5), 17 * (j * 3 + i) % 40 - 20))
    return n * each


def key(s, x, y, side, colour, eggs):
    """What one square is worth: the square, as large as in the bar, and its eggs below it in a frame. (x, y) is the left upper corner."""
    s.rect(x + 62 - side / 2, y + 16, side, side, colour, INK, 2.2)
    s.add(*[egg(x + 20 + 21 * (i % 5), y + 78 + 32 * (i // 5), .74) for i in range(eggs)])
    s.rect(x, y, 124, 72 + 32 * (eggs // 5), 'none', DARK, 2.4, r=10)


def bubble(s, x, y, words, to):
    """What somebody says, with a tail that goes to the point `to`."""
    s.path(f'M{x - 20} {y + 20} L{to[0]} {to[1]} L{x + 14} {y + 26} Z', fill='#ffffff', stroke=INK, width=2.4)
    s.add(f'<rect x="{x - 56}" y="{y - 34}" width="112" height="64" rx="26" fill="#ffffff" stroke="{INK}" stroke-width="2.4"/>')
    s.path(f'M{x - 17} {y + 22} L{to[0]} {to[1]} L{x + 11} {y + 22} Z', fill='#ffffff')
    s.text(x, y + 11, words, size=36, bold=True)


def draw(lang, t, num):
    days = [t['last'], t['this']]
    s = Sheet(700, 500)
    cloth(s, '#dfe8d6')
    b = board(s, 88, 430, 2, 9, gap=36, step=10, width=36, between=120, names=days, title=t['title'], size=20)
    b.bar(1, LAST, RED, each=10)
    key(s, 550, 130, 36, RED, 10)
    s.save('01', lang, 'The bar of last Friday has 8 squares and reaches 80; a small picture says that one square is 10 eggs')

    s = Sheet(700, 530)
    cloth(s, '#dfe8d6')
    b = board(s, 88, 460, 2, 10, gap=36, step=10, width=36, between=120, names=days, title=t['title'], size=20)
    b.bar(1, LAST, RED, each=10)
    b.bar(2, READ, BLUE, each=10)
    key(s, 550, 130, 36, RED, 10)
    key(s, 550, 300, 36, BLUE, 5)
    s.save('02', lang, 'Last Friday has 8 squares and this Friday has 9 squares, all of one size, beside a scale of tens; but a red square is 10 eggs and a blue one only 5')

    s = Sheet(700, 480)
    yard(s, 250)
    s.rect(0, 96, 330, 300, '#e9d3a8', DARK, 2.4)
    s.path('M-10 104 L330 104 L372 104 L330 30 L-10 30 Z', fill='#c9503f', stroke=DARK, width=2.4)
    s.path('M70 396 V210 Q70 160 120 160 H220 Q270 160 270 210 V396 Z', fill='#7b5a38', stroke=DARK, width=3)
    k, n = .72, 0
    for row, wide in enumerate((3, 3, 3, 3, 2, 1)):
        for i in range(wide):
            s.add(closed_box(172 + (i - (wide - 1) / 2) * 112, 414 - row * BOX * k, k))
            n += 1
    s.add(kit.cat(172, 414 - 6 * BOX * k + 2, 1.15, '#26241f', 1))
    s.add(cart(530, 430, 1.05, 1))
    for row, wide in enumerate((2, 2, 1)):
        for i in range(wide):
            s.add(closed_box(530 + (i - (wide - 1) / 2) * 96, 430 - BED * 1.05 - row * BOX * .6, .6))
            n += 1
    assert n == 20
    s.save('03', lang, 'A mountain of shut egg boxes stands before the door of the hall, a cart brings more, and the cat sits at the very top')

    s = Sheet(700, 510)
    hall(s, 460, behind=False)
    b = board(s, 292, 462, 1, 10, gap=32, step=10, width=36, between=60, size=18)
    b.bar(1, READ, BLUE, each=10)
    x, y = b.at(1, READ)
    s.line(292, y, x - 18, y, '#c2410c', 4, '3 9')               # what Mina does: to the top, then across
    s.add(guest('mina', 120, 490, 1.75, 1, arm=40, holds=False), kit.person('oliver', 612, 490, 1.75, -1, 48))
    s.rect(501, 352, 32, 32, BLUE, INK, 2.2)                      # what Oliver did: one square for five eggs
    s.add(*[egg(485 + 16 * i, 404, .58) for i in range(5)])
    bubble(s, 104, 148, READ, (124, 246))
    bubble(s, 606, 168, THIS, (610, 262))
    s.save('04', lang, 'Mina and Oliver point at the same bar of 9 squares. She says 90, and he says 45')

    s = Sheet(700, 556)
    cloth(s, '#dfe8d6')
    tops = []
    for x, each, gap, between, words in ((112, 5, 22, 48, t['five']), (436, 10, 44, 34, t['ten'])):
        b = board(s, x, 490, 2, 90 // each, gap=gap, step=each, width=gap, between=between, names=[t['l'], t['t']], title=words, size=18)
        b.bar(1, LAST, RED, each=each)
        b.bar(2, THIS, BLUE, each=each)
        tops.append((b.at(1, LAST)[1], b.at(2, THIS)[1]))
    assert tops[0] == tops[1]
    s.save('05', lang, 'Both Fridays twice. In fives they have 16 and 9 small squares, in tens 8 and four and a half large ones, and the tops are at the same heights')

    s = Sheet(700, 330)
    cloth(s)
    assert (cups(s, 110, 3, 5), cups(s, 256, 4, 5)) == (15, 20)
    s.save('06', lang, 'A row of 3 cups and a row of 4 cups, and 5 beans lie in front of each cup')

    s = Sheet(700, 350)
    cloth(s)
    assert (cups(s, 110, 3, 5), cups(s, 256, 2, 10)) == (15, 20)
    s.save('07', lang, 'The upper row still has 3 cups with 5 beans each, and the lower row has 2 cups with 10 beans each')


both(draw, TEXT)
