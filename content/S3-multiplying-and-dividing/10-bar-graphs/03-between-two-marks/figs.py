"""The pictures of tale S3 10.3: a bar that ends between two numbers of the scale.

What one step is worth is a number here, so Alice's chalk steps and the ten small ones come from the program.
"""
import runpy
from pathlib import Path
from types import SimpleNamespace

from landing import CREAM, DARK, INK, WOOD
from market import board, cloth, hall, tray
from sheet import Sheet, both

D = SimpleNamespace(**runpy.run_path(str(Path(__file__).resolve().parent.parent / 'door.py')))
MONDAY, TUESDAY, GEESE = 20, 35, 7
CHALK = '#2a6fbb'
assert TUESDAY == (30 + 40) / 2 and GEESE == (6 + 8) / 2
assert 30 + 10 * (TUESDAY - 30) / 10 == 35 and [30 + n for n in range(1, 11)][4] == TUESDAY
TEXT = {'en': dict(monday='Monday', tuesday='Tuesday', title='The eggs of the hens', geese='geese', other='The eggs of the geese'),
        'vi': dict(monday='thứ Hai', tuesday='thứ Ba', title='Trứng gà', geese='ngỗng', other='Trứng ngỗng')}


def close_up(s, unit=24):
    """A piece of the board from near: the marks 30 and 40, and the bar of Tuesday. unit: the height of one egg. It returns the height of a number."""
    low = s.h - 20
    at = lambda n: low - 70 - (n - 30) * unit
    s.rect(14, 14, 672, s.h - 28, '#fdf6e6', WOOD, 11, r=6)
    s.rect(430, at(TUESDAY), 150, low - at(TUESDAY), D.HENS, INK, 2.4)
    for n in (30, 40):
        s.line(180, at(n), 660, at(n), '#d9cdb4', 2.4)
        s.line(162, at(n), 180, at(n), INK, 4)
        s.text(148, at(n) + 14, n, at='end', size=38, bold=True)
    s.line(430, at(30), 580, at(30), '#b87430', 2)
    s.line(180, low, 180, 30, INK, 4.4)
    s.line(20, low + 5, 680, low + 5, WOOD, 8)
    return at


def draw(lang, t, num):
    s = Sheet(700, 520)
    hall(s, 470, behind=False)
    b = board(s, 120, 424, 2, 4, gap=70, step=10, width=78, between=56, names=[t['monday'], t['tuesday']], title=t['title'], size=22)
    b.bar(1, MONDAY, D.HENS)
    b.bar(2, TUESDAY, D.HENS)
    s.add(D.pot(558, 500, .9, INK))
    s.save('01', lang, 'A scale with the numbers 0, 10, 20, 30 and 40; the bar of Tuesday ends half way between 30 and 40')

    s = Sheet(700, 420)
    at = close_up(s)
    step = at(30) - at(TUESDAY)
    for i, word in enumerate(('31', '32'), 1):
        y = at(30) - i * step
        s.line(180, y, 214, y, CHALK, 5)
        s.path(f'M196 {y + step - 4} Q262 {y + step / 2} 200 {y + 6}', stroke=CHALK, width=3.4, opacity=0, extra='stroke-linecap="round"')
        s.rect(236, y - 18, 52, 38, '#fdf6e6')              # no line of the board may run through a number
        s.text(262, y + 14, word, size=38)
    assert at(30) - 2 * step == at(40)
    s.save('02', lang, 'Two equal steps of chalk go up from 30: the first is called 31, and the second is called 32 and lies on the line of the 40')

    s = Sheet(700, 590)
    unit = 44
    at = close_up(s, unit)
    for n in range(31, 40):
        s.line(180, at(n), 226, at(n), CHALK, 4.4)
    for n in range(30, 40):                                 # one hop for each egg, from mark to mark
        s.path(f'M236 {at(n) - 4} q46 {4 - unit / 2} 0 {8 - unit}', stroke=CHALK, width=4, opacity=0, extra='stroke-linecap="round"')
    s.line(276, at(TUESDAY), 430, at(TUESDAY), '#c2410c', 4, '3 9')
    s.save('03', lang, 'Between 30 and 40 there are now ten small steps, and the bar ends at the fifth one')

    s = Sheet(700, 400)
    cloth(s, '#d9cfb9')
    eggs = 0
    for i, n in enumerate((10, 10, 10, 5)):
        tray(s, 186 + 328 * (i % 2), 108 + 184 * (i // 2), 2, 5, .82, eggs=n, dot=False)
        eggs += n
    assert eggs == TUESDAY
    s.save('04', lang, 'Three full trays with 10 eggs each, and a fourth one with 5 eggs')

    s = Sheet(700, 500)
    cloth(s, '#dfe8d6')
    b = board(s, 262, 434, 1, 4, gap=76, step=2, width=78, between=80, names=[t['geese']], title=t['other'], size=22)
    b.bar(1, GEESE, D.GEESE)
    s.save('05', lang, 'A scale with the numbers 0, 2, 4, 6 and 8; the bar of the geese ends half way between 6 and 8')

    s = Sheet(700, 250)
    cloth(s)
    x0, cm = 60, 29
    s.rect(x0 - 28, 120, 20 * cm + 56, 84, '#f3dc9a', INK, 2.6, r=4)
    for n in range(21):
        s.line(x0 + n * cm, 120, x0 + n * cm, 142, INK, 2.4)
    for n in (0, 10, 20):
        s.text(x0 + n * cm, 186, n, size=30, bold=True)
    for a in (0, 10):
        s.rect(x0 + a * cm + 26, 112, 10 * cm - 52, 100, CREAM, DARK, 2, r=3)
    x = x0 + 15 * cm
    s.path(f'M{x} 112 l-22 -34 h12 v-40 h20 v40 h12 Z', fill='#e59a4a', stroke=INK, width=2.4)
    s.save('06', lang, 'A ruler on which one sees only 0, 10 and 20; a paper arrow points half way between 10 and 20')


both(draw, TEXT)
