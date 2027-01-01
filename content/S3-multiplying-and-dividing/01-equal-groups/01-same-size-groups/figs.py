"""The pictures of S3 1.1: the Egg Market, four nests, the kitchen, and one egg that moves. The numbers come from sums.py."""
import sys
from math import cos, radians, sin
from pathlib import Path

import kit
from market import CREAM, DARK, INK, basket, cloth, egg, guest, hall, hen, nest, table
from sheet import Sheet, both
from sums import BOWLS, LEFT, MOVED, NESTS, SEEN

sys.path.append(str(Path(__file__).parents[1]))
from henhouse import bowl, inside, slate, spoon

CAT, K = '#26241f', 1.34
AT = [98, 266, 434, 602]                                # the middle of each nest


def egg_cup(x, y, full):
    """An egg cup, 34 wide and 34 high; (x, y) is the middle of its base."""
    g = egg(x, y - 42, .94) if full else ''
    return g + f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-17 -36 Q-15 -14 -4 -12 V-6 L-11 0 H11 L4 -6 V-12 Q15 -14 17 -36 Q0 -30 -17 -36 Z" fill="#8fb7cf"/></g>'


def kitchen(s, each, full):
    """Abel behind the table, with so many cups for each of the four nests."""
    s.rect(0, 0, 700, 400, '#f3e6cd')
    s.rect(60, 44, 150, 110, '#dff0f4', DARK, 5)
    s.line(135, 44, 135, 154, DARK, 4)
    for x in (262, 320, 378):
        s.add(f'<path d="M{x} 50 V82" stroke="{DARK}" stroke-width="3"/><path d="M{x - 24} 82 h48 q-2 30 -24 30 t-24 -30 Z" fill="#8f9aa0" stroke="{INK}" stroke-width="2"/>')
    s.line(236, 50, 404, 50, DARK, 6)
    s.add(kit.person('abel', 560, 360, 1.5, -1, 32))
    table(s, 350, 384, 660, 128)
    step, wide = 44 if each == 2 else 37, 128 if each == 2 else 132
    for i in range(len(NESTS)):
        for j in range(each):
            s.add(egg_cup((70 if each == 2 else 50) + wide * i + step * j, 257, full))


TEXT = {
    'en': dict(hall='The Egg Market: a long hall with a red roof on wooden posts. Pim, Alice and Oliver look at an egg that rolls over the floor to a black cat', first='Oliver looks into the first nest, where two eggs lie. Hens sit on the other three nests. He holds the slate, and Pim looks on',
               cups='Abel stands in the kitchen behind a table with egg cups, two for each of four nests', left='Each cup has an egg, and four more eggs lie in the basket. Abel holds the slate with the 2',
               nests='Four nests with two, four, three and three eggs', same='Three eggs lie in each of the four nests. Alice stands behind them, and Oliver holds up the small slate with a 3', twelve='Abel stands behind twelve egg cups, three for each of four nests. Each has an egg, and the basket is empty',
               cat='Four empty nests, and a black cat lies in the third one', bowls='Four bowls with five, one, two and four spoons'),
    'vi': dict(hall='Chợ Trứng: một mái ngói đỏ dài trên những cột gỗ. Ông Pim, Alice và Oliver nhìn theo quả trứng đang lăn về phía con mèo đen', first='Oliver nhìn vào ổ đầu tiên, trong ổ có hai quả trứng. Ba ổ kia có gà đang nằm. Cậu cầm tấm bảng con, ông Pim đứng nhìn',
               cups='Ông Abel đứng trong bếp, sau chiếc bàn bày cốc đựng trứng, mỗi ổ hai cốc, có bốn ổ', left='Cốc nào cũng có trứng, trong giỏ còn bốn quả nữa. Ông Abel cầm tấm bảng ghi số 2',
               nests='Bốn ổ có hai, bốn, ba và ba quả trứng', same='Cả bốn ổ đều có ba quả trứng. Alice đứng phía sau, Oliver giơ tấm bảng con có số 3', twelve='Ông Abel đứng sau mười hai chiếc cốc, mỗi ổ ba chiếc, có bốn ổ. Cốc nào cũng có trứng, còn giỏ thì trống',
               cat='Bốn ổ trống, một con mèo đen nằm trong ổ thứ ba', bowls='Bốn cái bát đựng năm, một, hai và bốn cái thìa'),
}


def row(s, y, eggs):
    """The four nests on their bench."""
    s.rect(16, y - 2, 668, 13, '#c98f4e', DARK, 2, r=3)
    for x in (52, 636):
        s.rect(x, y + 11, 12, 30, DARK)
    for x, n in zip(AT, eggs, strict=True):
        s.add(nest(x, y, n, K))


def draw(lang, t, num):
    # 1: the market, and an egg without a nest
    s = Sheet(700, 430)
    hall(s, 290)
    table(s, 190, 372, 300, 84)
    s.add(basket(110, 288, 'red', 5, .78), basket(252, 288, 'blue', 6, .78))
    s.add(guest('pim', 404, 372, 1.08, 1, 5), kit.person('alice', 478, 380, 1.08, 1, -40), kit.person('oliver', 530, 372, 1.08, 1, -25))
    s.add(egg(566, 404, .8, turn=70), kit.cat(646, 412, 1.0, CAT, -1))
    for x, y, n in ((528, 398, 20), (520, 407, 26), (530, 416, 18)):
        s.line(x - n, y, x, y, '#8a6238', 2.6)
    s.save('01', lang, t['hall'])

    # 2: Oliver looks into the first nest, and only there
    s = Sheet(700, 360)
    inside(s, 286)
    s.add(kit.person('oliver', 50, 330, 1.2, 1, -66))
    slate(s, 76, 300, .42)
    for x, n, colour in zip((168, 292, 416, 540), (NESTS[0], 0, 0, 0), ('', 'brown', 'white', 'grey'), strict=True):
        s.add(nest(x, 262, n, .98))
        if colour:
            s.add(hen(x, 244, .98, -1 if colour == 'white' else 1, colour, sit=True))
    s.rect(104, 262, 502, 12, '#c98f4e', DARK, 2)
    for x in (122, 578):
        s.rect(x - 6, 274, 12, 52, DARK)
    s.add(guest('pim', 652, 340, 1.2, -1))
    s.save('02', lang, t['first'])

    # 3 and 4: the kitchen waits, and the eggs come
    for name, full in (('03', False), ('04', True)):
        s = Sheet(700, 400)
        kitchen(s, SEEN, full)
        x, y = 560 - 1.5 * (7 + 42 * cos(radians(32))), 360 - 1.5 * (146 - 42 + 42 * sin(radians(32)))
        slate(s, x, y - 22, .5, SEEN)
        if full:
            s.add(basket(626, 258, 'red', LEFT, .9))
        s.save(name, lang, t['left' if full else 'cups'])

    # 5: all four nests, and no hen on them
    s = Sheet(700, 284)
    inside(s, 196)
    row(s, 222, NESTS)
    s.save('05', lang, t['nests'])

    # 6: the same in each
    s = Sheet(700, 400)
    inside(s, 306)
    s.add(kit.person('alice', 232, 352, 1.7, 1, -20), kit.person('oliver', 462, 352, 1.7, -1, 42))
    slate(s, 462 - 1.7 * (7 + 34 * cos(radians(42))), 352 - 1.7 * (118 - 42 + 34 * sin(radians(42))) - 20, .46, MOVED[0])
    row(s, 346, MOVED)
    s.save('06', lang, t['same'])

    # 7: a cup for each egg
    s = Sheet(700, 400)
    kitchen(s, MOVED[0], True)
    s.add(basket(634, 258, 'red', 0, .86))
    s.save('07', lang, t['twelve'])

    # 8: Euclid
    s = Sheet(700, 294)
    inside(s, 206)
    row(s, 232, [0] * 4)
    s.add(f'<g transform="translate({AT[2]} 206)" fill="{CAT}"><path d="M-54 -2 C-60 -38 -24 -46 6 -42 C46 -40 58 -18 50 0 Q0 12 -54 -2 Z"/><circle cx="-34" cy="-34" r="19"/><path d="M-50 -42 L-50 -66 L-34 -52 Z M-32 -52 L-18 -64 L-18 -42 Z"/><path d="M48 -6 C66 -34 40 -50 30 -36" fill="none" stroke="{CAT}" stroke-width="9" stroke-linecap="round"/>'
          f'<path d="M-45 -33 q4 4 8 0 M-32 -33 q4 4 8 0" fill="none" stroke="{CREAM}" stroke-width="2.2" stroke-linecap="round"/></g>')
    s.save('08', lang, t['cat'])

    # 9: now you
    s = Sheet(700, 250)
    cloth(s)
    for x, n in zip((94, 264, 434, 604), BOWLS, strict=True):
        s.add(bowl(x, 92, 1.16, {5: '#4f8a5b', 1: '#3f78b5', 2: '#cf4a3c', 4: '#8161ab'}[n]))
        for i in range(n):
            s.add(spoon(x, 94 + (i - (n - 1) / 2) * 17, 1.0, 0))
    s.save('09', lang, t['bowls'])


both(draw, TEXT)
