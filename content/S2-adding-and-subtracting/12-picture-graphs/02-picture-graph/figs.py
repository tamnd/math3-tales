"""The pictures of S2 12.2: six fat parrots, ten narrow donkeys, squares of one size, and one line to start from.

Each row is drawn from the number of votes. The asserts say which row reaches furthest in each picture.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, INK, WOOD
from lane import room
from school import HAT, SKINS, START, VOTES, animal, cat, ida, kid, row, sheet_of_paper, squares
from sheet import Sheet, both

STEP = dict(cat=36, donkey=40, parrot=98, snail=56)             # how much room one animal takes when each child draws as it likes
WILD = {kind: STEP[kind] * n for kind, n in VOTES.items()}
assert max(WILD, key=WILD.get) == 'parrot' and WILD['parrot'] > WILD['cat'] > WILD['donkey']
SHIFT = 4                                                       # the donkeys begin four squares too far to the right
assert SHIFT + VOTES['donkey'] > VOTES['cat'] > VOTES['donkey'] > VOTES['parrot'] > VOTES['snail']
CELL = 38
assert VOTES['donkey'] - VOTES['parrot'] == 4

TEXT = {
    'en': dict(wild='Four rows on a long sheet: thirteen narrow cats, ten narrow donkeys, six very wide parrots and two snails. The row of the parrots is the longest', alice='Alice paints a parrot that is as wide as a cushion. Oliver draws narrow donkeys, and Euclid sits between them',
               give='Ida holds some paper squares, three children have one each, and three more lie on the table. All of them have the same size', shift='Four rows of animals in squares of one size. The row of the donkeys begins further to the right than the others and ends furthest to the right',
               line='Four rows of animals in squares of one size. All rows begin at one thick line: cat, donkey, parrot, snail', pairs='Six parrots and ten donkeys in squares. A short line joins each parrot with the donkey below it',
               squeeze='The fat parrot beside an empty square. It is wider than the square', spoons='Four tablespoons one behind the other, and below them five teaspoons one behind the other. The row of the tablespoons is longer'),
    'vi': dict(wild='Bốn dãy hình trên tờ giấy dài: mười ba con mèo hẹp, mười con lừa hẹp, sáu con vẹt rất to ngang và hai con ốc sên. Dãy vẹt dài nhất', alice='Alice tô một con vẹt to như cái gối. Oliver vẽ những con lừa hẹp, Euclid ngồi ở giữa',
               give='Cô Ida cầm mấy ô giấy vuông, ba bạn mỗi bạn một ô, còn ba ô nằm trên bàn. Ô nào cũng to bằng nhau', shift='Bốn dãy hình trong những ô vuông cùng cỡ. Dãy lừa bắt đầu lùi sang phải hơn các dãy kia và thò ra xa nhất bên phải',
               line='Bốn dãy hình trong những ô vuông cùng cỡ. Dãy nào cũng bắt đầu từ một vạch đậm: mèo, lừa, vẹt, ốc sên', pairs='Sáu con vẹt và mười con lừa trong ô vuông. Mỗi con vẹt được nối bằng một nét ngắn với con lừa bên dưới',
               squeeze='Con vẹt béo đứng cạnh một ô vuông còn trống. Vẹt to ngang hơn cả ô', spoons='Bốn chiếc thìa canh xếp nối đuôi nhau, bên dưới là năm chiếc thìa cà phê xếp nối đuôi nhau. Dãy thìa canh dài hơn'),
}


def spoon(x, y, high):
    """An upright spoon; (x, y) is its middle and high its length."""
    k = high / 100
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f})" stroke="#6f7a80" stroke-width="{2 / k:.1f}"><path d="M-4 2 H4 L6 46 Q0 54 -6 46 Z" fill="#cfd8dc"/><ellipse cy="-24" rx="17" ry="26" fill="#cfd8dc"/><ellipse cy="-25" rx="10.5" ry="18" fill="#e9eef0" stroke="none"/></g>')


def draw(lang, t, num):
    # 1: each child draws as it likes
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#dcc193')
    sheet_of_paper(s, 20, 16, 660, 388)
    for i, (kind, n) in enumerate(VOTES.items()):
        y = (76, 156, 254, 350)[i]
        fat, k = dict(cat=(.62, .9), donkey=(.72, .96), parrot=(1.85, 1.3), snail=(.86, .86))[kind]
        for j in range(n):
            s.add(animal(kind, 56 + STEP[kind] * (j + .5), y, k, fat / k))
    s.save('01', lang, t['wild'])

    # 2: two painters
    s = Sheet(700, 380)
    room(s, 236, window=620)
    s.rect(36, 250, 628, 18, WOOD, DARK, 2.5, r=4)
    for x in (62, 638):
        s.line(x, 268, x, 364, DARK, 10)
    s.add(kit.person('oliver', 100, 250 + 74, 1.5, 1, -8), kit.person('alice', 560, 250 + 66, 1.5, -1, 8))
    s.rect(36, 250, 628, 18, WOOD, DARK, 2.5, r=4)
    for j in range(3):
        s.rect(176 + 52 * j, 176, 46, 72, '#fffdf7', '#a89c80', 2)
        s.add(animal('donkey', 199 + 52 * j, 212, 1, .72))
    s.rect(376, 160, 128, 88, '#fffdf7', '#a89c80', 2)
    s.add(animal('parrot', 440, 206, 1.25, 1.75), cat(346, 364, 1.25, 1))
    s.save('02', lang, t['alice'])

    # 3: squares of one size
    s = Sheet(700, 360)
    room(s, 236, window=620)
    side = 46

    def paper(x, y, turn=0):
        return f'<rect x="{x - side / 2}" y="{y - side / 2}" width="{side}" height="{side}" fill="#fffdf7" stroke="{INK}" stroke-width="2.5" transform="rotate({turn} {x} {y})"/>'
    fan = f'<g transform="scale({1 / 1.5:.4f})">' + ''.join(paper(20 + 5 * j, -18 - 2 * j, 6 * j) for j in range(3)) + '</g>'
    s.add(ida(96, 342, 1.5, 1, 4, fan))
    s.rect(216, 250, 200, 16, WOOD, DARK, 2.5, r=4)
    for x in (234, 398):
        s.line(x, 266, x, 342, DARK, 9)
    for j in range(3):
        s.add(paper(252 + 62 * j, 227))
    for x, i in ((470, 4), (558, HAT), (642, 7)):
        s.add(kid(x, 342, 1.7, i, hat=i == HAT), paper(x, 288))
        for a in (x - side / 2, x + side / 2):
            s.add(f'<circle cx="{a}" cy="296" r="6.5" fill="{SKINS[0]}" stroke="#8a6238" stroke-width="1.2"/>')
    s.save('03', lang, t['give'])

    # 5: one size, and two starts
    def rows(shift, kinds=tuple(VOTES), y0=22, cell=CELL):
        for i, kind in enumerate(kinds):
            at = 70 + (shift if kind == 'donkey' else 0) * cell
            y = y0 + i * (cell + 14)
            squares(s, at, y, VOTES[kind], 1, cell, start=False, colour='#a89c80')
            row(s, kind, VOTES[kind], at, y, cell)

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, CREAM)
    rows(SHIFT)
    s.save('05', lang, t['shift'])

    # 6: one size, one start
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, CREAM)
    s.line(67, 8, 67, 242, START, 6)
    rows(0)
    s.save('06', lang, t['line'])

    # 7: each parrot has a donkey
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, CREAM)
    cell = 60
    s.line(47, 14, 47, 236, START, 6)
    for kind, y in (('parrot', 24), ('donkey', 156)):
        squares(s, 50, y, VOTES[kind], 1, cell, start=False, colour='#a89c80')
        row(s, kind, VOTES[kind], 50, y, cell)
    for j in range(VOTES['parrot']):
        s.line(50 + cell * (j + .5), 90, 50 + cell * (j + .5), 150, '#2f66ad', 4)
    s.save('07', lang, t['pairs'])

    # 4: how the fat parrot comes into the square
    s = Sheet(700, 260)
    s.rect(0, 0, 700, 260, CREAM)
    s.add(animal('parrot', 190, 130, 2.5, 1.75))
    assert 2.5 * 1.75 * 52 > 180                                # the parrot is wider than the square
    s.rect(440, 40, 180, 180, '#fffdf7', INK, 3)
    s.save('04', lang, t['squeeze'])

    # 8: the spoons at home
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#dcc193')
    for y in (70, 140):
        s.line(0, y, 700, y, '#c9ac7a', 2)
    big, small = 156, 94
    assert 4 * big > 5 * small                                  # the row with fewer spoons is longer
    for n, y, high in ((4, 64, big), (5, 150, small)):
        for j in range(n):
            s.add(f'<g transform="translate({36 + high * (j + .5)} {y}) rotate(90)">{spoon(0, 0, high * .96)}</g>')
    s.save('08', lang, t['spoons'])


both(draw, TEXT)
