"""The pictures of S3 1.1: the Egg Market, four nests, the kitchen, and one egg that moves. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from landing import jump
from market import CREAM, DARK, INK, basket, closed_box, cloth, egg, guest, hall, hen, nest, table
from sheet import Sheet, both
from sums import BOWLS, EXPECTED, LEFT, MOVED, NESTS

sys.path.append(str(Path(__file__).parents[1]))
from henhouse import bowl, inside, slate, spoon

CAT, K = '#26241f', 1.34
AT = [98, 266, 434, 602]                                # the middle of each nest


def egg_cup(x, y, full):
    """An egg cup, 34 wide and 34 high; (x, y) is the middle of its base."""
    g = egg(x, y - 42, .94) if full else ''
    return g + f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-17 -36 Q-15 -14 -4 -12 V-6 L-11 0 H11 L4 -6 V-12 Q15 -14 17 -36 Q0 -30 -17 -36 Z" fill="#8fb7cf"/></g>'


def kitchen(s, full):
    """Abel behind the table, with two cups for each nest."""
    s.rect(0, 0, 700, 400, '#f3e6cd')
    s.rect(60, 44, 150, 110, '#dff0f4', DARK, 5)
    s.line(135, 44, 135, 154, DARK, 4)
    for x in (262, 320, 378):
        s.add(f'<path d="M{x} 50 V82" stroke="{DARK}" stroke-width="3"/><path d="M{x - 24} 82 h48 q-2 30 -24 30 t-24 -30 Z" fill="#8f9aa0" stroke="{INK}" stroke-width="2"/>')
    s.line(236, 50, 404, 50, DARK, 6)
    s.add(kit.person('abel', 560, 360, 1.5, -1, 32))
    table(s, 350, 384, 660, 128)
    pairs = [(70 + 128 * i, 100 + 128 * i + 14) for i in range(len(EXPECTED))]
    for pair in pairs:
        for x in pair:
            s.add(egg_cup(x, 257, full))


TEXT = {
    'en': dict(hall='The Egg Market: a long hall with a red roof on wooden posts. Pim, Alice and Oliver look at an egg that rolls over the floor to a black cat', first='Oliver looks into the first nest, where two eggs lie. Hens sit on the other three nests. He holds the slate, and Pim looks on',
               cups='Abel stands in the kitchen behind a table with egg cups, two for each of four nests', left='Each cup has an egg, and four more eggs lie in the basket',
               nests='Four nests with two, four, three and three eggs', move='One egg goes from the second nest over to the first', same='Three eggs lie in each of the four nests, and the slate says 3',
               cat='Four empty nests, and a black cat lies in the third one', bowls='Four bowls with five, one, two and four spoons'),
    'vi': dict(hall='Chợ Trứng: một mái ngói đỏ dài trên những cột gỗ. Ông Pim, Alice và Oliver nhìn theo quả trứng đang lăn về phía con mèo đen', first='Oliver nhìn vào ổ đầu tiên, trong ổ có hai quả trứng. Ba ổ kia có gà đang nằm. Cậu cầm tấm bảng con, ông Pim đứng nhìn',
               cups='Ông Abel đứng trong bếp, sau chiếc bàn bày cốc đựng trứng, mỗi ổ hai cốc, có bốn ổ', left='Cốc nào cũng có trứng, trong giỏ còn bốn quả nữa',
               nests='Bốn ổ có hai, bốn, ba và ba quả trứng', move='Một quả trứng chuyển từ ổ thứ hai sang ổ đầu tiên', same='Cả bốn ổ đều có ba quả trứng, trên bảng ghi số 3',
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
    s.add(basket(100, 288, 'red', 5, .78), closed_box(206, 288, .66), closed_box(286, 288, .66))
    s.add(guest('pim', 404, 372, 1.08, 1, 5), kit.person('alice', 478, 380, 1.08, 1, -40), kit.person('oliver', 530, 372, 1.08, 1, -25))
    s.add(egg(566, 404, .8, turn=70), kit.cat(646, 412, 1.0, CAT, -1))
    for x, y, n in ((528, 398, 20), (520, 407, 26), (530, 416, 18)):
        s.line(x - n, y, x, y, '#8a6238', 2.6)
    s.save('01', lang, t['hall'])

    # 2: Oliver looks into the first nest, and only there
    s = Sheet(700, 360)
    inside(s, 286)
    s.add(kit.person('oliver', 50, 330, 1.2, 1, -66))
    slate(s, 76, 300, .5)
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
        kitchen(s, full)
        if full:
            s.add(basket(606, 258, 'red', LEFT, .98))
        if not full:
            slate(s, 622, 217, .74, EXPECTED[0])
        s.save(name, lang, t['left' if full else 'cups'])

    # 5: all four nests, and no hen on them
    s = Sheet(700, 284)
    inside(s, 196)
    row(s, 222, NESTS)
    s.save('05', lang, t['nests'])

    # 6: one egg goes over
    s = Sheet(700, 314)
    inside(s, 226)
    row(s, 252, [NESTS[0], MOVED[1], *NESTS[2:]])
    jump(s, AT[1] - 14, AT[0] + 16, 168, 48)
    s.add(egg((AT[0] + AT[1]) / 2, 118, 1.0, turn=-14))
    s.save('06', lang, t['move'])

    # 7: the same in each
    s = Sheet(700, 414)
    inside(s, 326)
    slate(s, 350, 96, 1.16, MOVED[0])
    row(s, 352, MOVED)
    s.save('07', lang, t['same'])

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
    for x, n in zip((96, 265, 434, 603), BOWLS, strict=True):
        s.add(bowl(x, 128, 1.2, {5: '#4f8a5b', 1: '#3f78b5', 2: '#cf4a3c', 4: '#8161ab'}[n]))
        for i in range(n):
            s.add(spoon(x, 128 + (i - (n - 1) / 2) * 22, 1.08, 0))
    s.save('09', lang, t['bowls'])


both(draw, TEXT)
