"""The pictures of tale S3 10.1: painted eggs become a smear, and then paper squares that stand on top of each other beside a scale.

The program counts the eggs and the squares, and the air between Oliver's squares comes from its own number: five squares reach the seven.
"""
import runpy
from pathlib import Path
from types import SimpleNamespace

import kit
from landing import DARK, INK, WOOD
from market import board, cloth, guest, hall
from sheet import Sheet, both

D = SimpleNamespace(**runpy.run_path(str(Path(__file__).resolve().parent.parent / 'door.py')))
LAID = dict(hens=7, ducks=5, geese=4)
COLOUR = dict(hens=D.HENS, ducks=D.DUCKS, geese=D.GEESE)
AIR = (7 - 5) / (5 - 1)             # in steps: four gaps between five squares
assert AIR == .5 and 5 + 4 * AIR == LAID['hens'] and len(set(LAID.values())) == 3
TEXT = {'en': dict(hens='hens', ducks='ducks', geese='geese', title='Eggs this morning', cups='cups', spoons='spoons', kitchen='In the kitchen'),
        'vi': dict(hens='gà', ducks='vịt', geese='ngỗng', title='Trứng sáng nay', cups='cốc', spoons='thìa', kitchen='Trong bếp')}


def plank(s, t, wet=False):
    """The board as Mina first painted it: one row for each kind of bird."""
    s.rect(30, 24, 640, 300, '#fdf6e6', WOOD, 11, r=6)
    s.rect(24, 18, 652, 312, 'none', DARK, 2, r=9)
    for row, (bird, n) in enumerate(LAID.items()):
        y = 78 + 96 * row
        s.text(60, y + 8, t[bird], at='start', size=24, bold=True)
        if wet:
            D.smear(s, 186, y, 440, 72, COLOUR[bird], row + 1)     # one length for all: the smear gives nothing away
        else:
            s.add(*[D.painted_egg(200 + 66 * i, y, 1.75, COLOUR[bird]) for i in range(n)])


def squares_with_air(b, i, n, pushed, colour):
    """Oliver's squares. The first `pushed` of them lie close together, and the others still have air below them. It returns the top in steps."""
    x, _ = b.at(i, 0)
    bottom = [j if j < pushed else j * (1 + AIR) for j in range(n)]
    for h in bottom:
        b.s.rect(round(x - b.width / 2, 1), round(b.y - (h + 1) * b.gap, 1), b.width, b.gap, colour, INK, 2)
    return bottom[-1] + 1


def draw(lang, t, num):
    names = [t[b] for b in LAID]
    s = Sheet(700, 348)
    plank(s, t)
    s.save('01', lang, 'The painted board: 7 eggs for the hens, 5 for the ducks and 4 for the geese')

    s = Sheet(700, 400)
    plank(s, t, wet=True)
    for x, y, turn, bird in ((470, 196, 62, 'ducks'), (604, 138, 38, 'hens'), (330, 300, 84, 'geese')):
        s.add(D.finger(x, y, turn, .95, COLOUR[bird]))
    s.save('02', lang, 'At noon the paint is a smear, and three fingers are full of it')

    s = Sheet(700, 480)
    hall(s, 426, behind=False)
    b = board(s, 120, 404, 3, 8, gap=36, width=36, between=58, names=names, size=20)
    b.bar(1, LAID['hens'], D.HENS, each=1)
    s.add(guest('mina', 590, 458, 1.55, -1, arm=18, holds=False))
    s.save('03', lang, 'The bar of the hens has 7 paper squares and stands beside a scale from 0 to 8')

    s = Sheet(700, 480)
    hall(s, 426, behind=False)
    b = board(s, 120, 404, 3, 8, gap=36, width=36, between=58, names=names, size=20)
    b.bar(1, LAID['hens'], D.HENS, each=1)
    assert squares_with_air(b, 2, LAID['ducks'], 0, D.DUCKS) == LAID['hens']
    s.add(kit.person('oliver', 560, 458, 1.75, -1, 30))
    s.save('04', lang, 'Oliver left air between his 5 squares, and the bar reaches up to 7')

    s = Sheet(700, 560)
    cloth(s, '#e9dfc8')
    b = board(s, 250, 486, 1, 8, gap=44, width=44, between=94, names=[t['ducks']], size=22)
    assert squares_with_air(b, 1, LAID['ducks'], 2, D.DUCKS) == 7
    x, y = b.at(1, 3.5)             # the third square is the next one, and the finger lies on it
    s.add(D.finger(x + 6, y, 0, 1.25), kit.arrow(x + 190, y - 120, x + 190, y - 50, '#c2410c', 7, 26))
    s.save('05', lang, 'Two squares already lie close together, and a finger pushes the third one down')

    s = Sheet(700, 480)
    cloth(s, '#dfe8d6')
    b = board(s, 210, 410, 3, 8, gap=37, width=37, between=62, names=names, title=t['title'], size=21)
    for i, (bird, n) in enumerate(LAID.items(), 1):
        b.bar(i, n, COLOUR[bird], each=1)
    s.save('06', lang, 'The bar graph with its title: hens 7, ducks 5, geese 4')

    s = Sheet(700, 470)
    cloth(s)
    b = D.paper(s, 96, 400, 2, 7, gap=42, width=42, between=46, names=[t['cups'], t['spoons']], title=t['kitchen'], size=21)
    b.bar(1, 3, '#c96a5b', each=1)
    b.bar(2, 5, '#8fa4ae', each=1)
    s.add(*[D.cup(400 + 100 * i, 150, 1.35) for i in range(3)])
    s.add(*[D.spoon(372 + 50 * i, 270, 1.25) for i in range(6)])
    s.rect(440, 380, 42, 42, '#ffffff', INK, 2)         # white: its colour must not tell where it belongs
    s.save('07', lang, 'Three cups and six spoons lie on the table; on the paper are 3 squares and 5 squares, and one square lies free')


both(draw, TEXT)
