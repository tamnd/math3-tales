"""The pictures of the workshop of S3 chapter 10. Each bar comes from its number, and sums.py works out the answers.

Picture 1 is the still picture of the play. Picture 2 is the race for two, 3 is the week on the kitchen door, and 4 to 10 belong to the puzzles.
"""
import runpy
from pathlib import Path
from types import SimpleNamespace

from landing import INK
from market import board, cloth
from sheet import Sheet, both

D = SimpleNamespace(**runpy.run_path(str(Path(__file__).resolve().parent.parent / 'door.py')))
N = SimpleNamespace(**runpy.run_path(str(Path(__file__).resolve().parent / 'sums.py')))
SAGE, PLUM, GOLD, TEAL = '#dfe8d6', '#a779a8', '#d8b04a', '#4c9a8f'
TEXT = {'en': dict(hens='hens', ducks='ducks', geese='geese', laid='Eggs of one week', eggs='Eggs', race='The race', days='Mon Tue Wed Thu Fri Sat Sun'.split(), dogs='Dogs that we met', a='A', b='B', c='C', tue='Tuesday',
                   drawer='In the drawer', worth='5 eggs', left='Mina\'s board', right='Oliver\'s board', what='? eggs'),
        'vi': dict(hens='gà', ducks='vịt', geese='ngỗng', laid='Trứng trong một tuần', eggs='Trứng', race='Cuộc đua', days='T2 T3 T4 T5 T6 T7 CN'.split(), dogs='Những chú chó em gặp', a='A', b='B', c='C', tue='Thứ Ba',
                   drawer='Trong ngăn kéo', worth='5 quả', left='Bảng của bà Mina', right='Bảng của Oliver', what='? quả')}


def heap(s, x, y, n, colour):
    """n eggs in rows of ten, so that one can count them in tens."""
    for i in range(n):
        s.add(D.painted_egg(x + 27 * (i % 10), y + 34 * (i // 10), .84, colour))


def draw(lang, t, num):
    s = Sheet(700, 500)
    cloth(s, SAGE)
    b = board(s, 88, 430, 2, 10, gap=32, step=10, width=32, between=56, names=[t['hens'], t['ducks']])
    assert N.PLAY == (30, 45) and max(N.PLAY) <= 10 * 10
    heap(s, 392, 110, N.PLAY[0], D.HENS)
    heap(s, 392, 264, N.PLAY[1], D.DUCKS)
    s.text(374, 82, t['hens'], at='start', size=20, bold=True)
    s.text(374, 236, t['ducks'], at='start', size=20, bold=True)
    s.save('01', lang, 'A board with a scale of tens and no bars yet. Beside it lie 30 orange eggs and 45 blue eggs in rows of ten')

    s = Sheet(700, 380)
    cloth(s)
    b = D.paper(s, 150, 308, 6, 5, gap=40, step=1, width=40, between=34, names=[str(i) for i in range(1, 7)], title=t['race'], size=20)
    for i, n in enumerate(N.RACE, 1):
        b.bar(i, n, {2: D.DUCKS, 4: GOLD}.get(i, '#c9c3b6'), each=1)
    s.save('02', lang, 'A sheet with six bars over the numbers 1 to 6. They have 2, 4, 0, 3, 5 and 1 squares')

    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#a9c3b4')
    for x in (26, 366):
        s.rect(x, 20, 308, 390, 'none', '#7d9a8a', 4, r=6)
    s.add(f'<circle cx="672" cy="240" r="15" fill="#d8b04a" stroke="{INK}" stroke-width="2.4"/>')
    b = D.paper(s, 110, 340, 7, 6, gap=36, step=1, width=36, between=36, names=t['days'], title=t['dogs'], size=19)
    for i, n in enumerate(N.DOGS, 1):
        b.bar(i, n, '#c98a57', each=1)
    s.save('03', lang, 'A paper on the kitchen door with a scale from 0 to 6 and seven days. Monday has 3 squares, Tuesday none, Wednesday 4, and the other days are empty')

    s = Sheet(700, 440)
    cloth(s, SAGE)
    b = board(s, 190, 372, 3, 8, gap=32, step=5, width=64, between=44, names=[t['hens'], t['ducks'], t['geese']], title=t['laid'], size=20)
    for i, (n, c) in enumerate(zip(N.WEEK, (D.HENS, D.DUCKS, D.GEESE), strict=True), 1):
        b.bar(i, n, c)
    s.save('04', lang, 'Three painted bars beside a scale that goes up in fives. The hens reach 40, the ducks 25 and the geese 10')

    s = Sheet(700, 410)
    cloth(s, SAGE)
    b = board(s, 190, 342, 3, 9, gap=30, step=1, width=30, between=78, names=[t['a'], t['b'], t['c']], title=t['eggs'], size=20)
    for i, (n, top) in enumerate(N.PAPER, 1):
        b.bar(i, n, (D.HENS, D.DUCKS, D.GEESE)[i - 1], each=1, air=30 * (top - n) / (n - 1))
    s.save('05', lang, 'Three bars of paper squares beside a scale in ones. In one of them the squares do not touch')

    s = Sheet(700, 430)
    cloth(s, SAGE)
    b = board(s, 142, 358, 4, 9, gap=30, step=1, width=50, between=54, names='ABCD', title=t['drawer'], size=20)
    for i, (n, c) in enumerate(zip(N.DRAWER, (PLUM, GOLD, TEAL, '#d2694f'), strict=True), 1):
        b.bar(i, n, c)
    s.save('06', lang, 'Four bars with the letters A, B, C and D. They reach 5, 9, 3 and 7')

    s = Sheet(700, 410)
    cloth(s, SAGE)
    b = board(s, 190, 342, 3, 8, gap=32, numbers=(0,), step=5, width=64, between=44, names=[t['hens'], t['ducks'], t['geese']], title=t['tue'], size=20)
    for i, (n, c) in enumerate(zip(N.LOST, (D.HENS, D.DUCKS, D.GEESE), strict=True), 1):
        b.bar(i, n * 5, c)
    s.save('07', lang, 'Three bars beside a scale on which only the 0 is left. The hens end at the fourth line, the ducks at the seventh and the geese at the second')

    s = Sheet(700, 400)
    cloth(s)
    for x, name, marks in zip((130, 350, 570), 'ABC', N.LADDERS, strict=True):
        s.rect(x - 74, 26, 148, 348, '#fffdf7', '#b9b3a4', 2, r=8)
        s.text(x, 62, name, size=26, bold=True)
        s.line(x + 16, 92, x + 16, 346, INK, 3.4)
        for i, n in enumerate(marks):
            s.line(x + 4, 346 - 56 * i, x + 16, 346 - 56 * i, INK, 3.4)
            s.text(x - 4, 354 - 56 * i, n, at='end', size=24, bold=True)
    s.save('08', lang, 'Three scales with five marks each at equal distances. A has 0, 5, 10, 20, 40. B has 0, 3, 6, 9, 12. C has 0, 10, 20, 30, 50')

    s = Sheet(700, 326)
    cloth(s, SAGE)
    s.rect(60, 32, 580, 262, '#fdf6e6', '#b98a55', 11, r=6)
    s.line(180, 50, 180, 262, INK, 3.4)
    for i, (n, c) in enumerate(zip(N.LYING, (D.HENS, D.DUCKS, D.GEESE), strict=True)):
        y = 62 + 66 * i
        s.text(166, y + 32, t[('hens', 'ducks', 'geese')[i]], at='end', size=21, bold=True)
        for j in range(-(-n // 10)):
            s.rect(180 + 50 * j, y, 5 * min(10, n - 10 * j), 50, c, INK, 2.2)
    s.rect(482, 62, 50, 50, '#fffdf7', INK, 2.2)
    s.text(507, 144, {'en': '10 eggs', 'vi': '10 quả'}[lang], size=21, bold=True)
    s.save('09', lang, 'The bars lie on their sides: the hens have 3 squares, the ducks 5, and the geese one and a half. One square is 10 eggs')

    s = Sheet(700, 440)
    cloth(s, SAGE)
    for x, n, size, worth, name, c in ((92, 3, 84, t['what'], t['left'], '#d2694f'), (432, 6, 42, t['worth'], t['right'], '#5f97c9')):
        s.rect(x - 52, 40, 280, 364, '#fdf6e6', '#b98a55', 11, r=6)
        s.text(x + 88, 82, name, size=20, bold=True)
        s.line(x - 20, 380, x + 196, 380, INK, 3.2)
        for i in range(n):
            s.rect(x, 380 - size * (i + 1), size, size, c, INK, 2.2)
        s.rect(x + 158 - size / 2, 210 - size / 2, size, size, c, INK, 2.2)
        s.text(x + 158, 210 + size / 2 + 30, worth, size=20, bold=True)
    s.save('10', lang, 'Two bars of the same height on two boards. The left one has 3 large squares, the right one 6 small squares. A small square is 5 eggs')


both(draw, TEXT)
