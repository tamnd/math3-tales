"""The pictures of tale S3 10.2: a ladybird goes from the top of the white bar to the top of the brown one.

16 brown eggs, 9 white ones, 16 crumbs. The steps that she climbs are counted here, and so are the crumbs that stay.
"""
import runpy
from pathlib import Path
from types import SimpleNamespace

import kit
from landing import DARK, INK, WOOD
from market import board, cloth, hall
from sheet import Sheet, both

D = SimpleNamespace(**runpy.run_path(str(Path(__file__).resolve().parent.parent / 'door.py')))
BROWN, WHITE = 16, 9
CLIMB = len(range(WHITE + 1, BROWN + 1))
LEFT = BROWN - CLIMB
assert (CLIMB, LEFT, BROWN + WHITE) == (7, 9, 25)
TEXT = {'en': dict(brown='brown', white='white', title='Eggs on Wednesday', forks='forks', spoons='spoons'),
        'vi': dict(brown='nâu', white='trắng', title='Trứng hôm thứ Tư', forks='nĩa', spoons='thìa')}


def week(s, t, x, y, gap=21, marks=17, width=84, between=56, **more):
    b = board(s, x, y, 2, marks, gap=gap, width=width, between=between, names=[t['brown'], t['white']], title=t['title'], **more)
    b.bar(1, BROWN, D.BROWN)
    b.bar(2, WHITE, D.WHITE)
    return b


def ledge(s, x, y, crumbs):
    """Four small shelves with four places each, so that one can count the crumbs. (x, y) is the left end of the lowest shelf; the top one is 156 higher."""
    for row in range(4):
        h = y - 52 * row
        s.rect(x, h, 200, 9, WOOD, DARK, 2, r=3)
        s.add(*[D.crumb(x + 28 + 48 * i, h - 7, 1.0, 37 * (i + 3 * row) % 50 - 25) for i in range(4) if 4 * row + i < crumbs])
    s.line(x + 4, y + 30, x + 4, y - 190, DARK, 8)
    s.line(x + 196, y + 30, x + 196, y - 190, DARK, 8)


def draw(lang, t, num):
    s = Sheet(700, 520)
    cloth(s, '#dfe8d6')
    b = week(s, t, 206, 454)
    x, y = b.at(2, WHITE)
    s.add(D.ladybird(x, y, 1.25, -1))
    s.save('01', lang, 'The brown bar reaches 16 and the white bar 9; a ladybird sits on the top of the white bar')

    s = Sheet(700, 520)
    cloth(s, '#dfe8d6')
    b = week(s, t, 176, 454, width=66, between=106)
    x, y = b.at(1, WHITE)
    edge = x + b.width / 2
    s.line(b.at(2, 0)[0] - 36, y, edge + 46, y, '#c2410c', 5, '3 9')     # her way along the line of the nine
    s.add(D.ladybird(edge + 30, y, 1.1, -1))
    s.add(kit.arrow(edge + 20, y - 40, edge + 20, y - 40 - 4 * b.gap, '#c2410c', 5, 20))
    s.save('02', lang, 'The ladybird has walked along the line of the 9 to the brown bar and wants to climb up')

    s = Sheet(700, 440)
    hall(s, 392, behind=False)
    ledge(s, 420, 384, BROWN)
    s.add(kit.person('alice', 270, 426, 2.1, 1, 35))
    s.save('03', lang, 'Alice has laid out 16 crumbs in rows of four')

    s = Sheet(700, 520)
    cloth(s, '#dfe8d6')
    b = week(s, t, 92, 454)
    x, y = b.at(1, BROWN)
    s.add(D.ladybird(x, y, 1.25, -1))
    ledge(s, 476, 360, LEFT)
    s.save('04', lang, 'The ladybird is on the top of the brown bar, and 9 crumbs are left')

    s = Sheet(700, 520)
    cloth(s, '#dfe8d6')
    b = week(s, t, 206, 454)
    x, y = b.at(1, WHITE)
    w = b.width
    s.rect(x - w / 2, y - CLIMB * b.gap, w, CLIMB * b.gap, '#f2c230', INK, 2.4)
    for i in range(1, CLIMB):
        s.line(x - w / 2, y - i * b.gap, x + w / 2, y - i * b.gap, INK, 1.8)
    s.line(x + w / 2, y, b.at(2, 0)[0] - w / 2, y, '#c2410c', 4, '3 9')
    s.save('05', lang, 'The piece of the brown bar above the line of the 9 is yellow and has 7 steps')

    s = Sheet(700, 680)
    cloth(s, '#dfe8d6')
    b = board(s, 240, 636, 1, BROWN + WHITE + 1, gap=21.5, width=110, between=70, title=t['title'])
    x, y = b.at(1, BROWN)
    b.bar(1, BROWN, D.BROWN)
    s.rect(x - 55, y - WHITE * b.gap, 110, WHITE * b.gap, D.WHITE, INK, 2.2)
    s.text(x, y + 150, t['brown'], size=22, bold=True)
    s.text(x, y - 70, t['white'], size=22, bold=True)
    s.save('06', lang, 'The white bar stands on the top of the brown bar, and the scale has a number at each line')

    s = Sheet(700, 430)
    cloth(s)
    b = D.paper(s, 150, 364, 2, 10, gap=29, width=72, between=56, names=[t['spoons'], t['forks']], size=20)
    b.bar(1, 8, '#8fa4ae', each=1)
    b.bar(2, 3, '#d8b04a', each=1)
    x, y = b.at(2, 3)
    s.add(D.button(x, y - 17, 1.1))
    s.add(*[D.spoon(508 + 44 * (i % 4), 110 + 104 * (i // 4), .78) for i in range(8)], *[D.fork(508 + 44 * i, 340, .78) for i in range(3)])
    s.save('07', lang, 'A sheet of paper with 8 squares for the spoons and 3 for the forks; a button lies on top of the forks')


both(draw, TEXT)
