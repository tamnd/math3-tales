"""The pictures of S2 8.1: 236 white and 358 blue buttons, 61 dots of ink, and two strips that tell the whole story.

All strips of one picture have one unit, so the lengths are true beside each other.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from floor import BLUE_BUTTON, WHITE_BUTTON, hand, ink, ink_pot, jar, paper_sheet, pencil, quill, spoon, studio, table_top
from lane import INK, guest, strips
from sheet import both

WHITE, BLUE, DOTS = 236, 358, 61
ALL = WHITE + BLUE
assert ALL == 594 and 200 + 300 == 500 and 30 + 50 == 80 and 6 + 8 == 14 and 500 + 80 + 14 == ALL
assert DOTS < WHITE < BLUE < ALL < 1000

TEXT = {
    'en': dict(jars='Nell stands beside a jar of white buttons and a fuller jar of blue buttons, and Oliver and Alice look at them', dots='A sheet of paper with many dots of ink and a few paw prints, and Oliver beside it with ink on his ears',
               torn='Two strips of paper without numbers lie below each other, a short white one and a longer blue one', whole='The white strip with 236 and the blue strip with 358 lie end to end, and the bracket over both has a question mark',
               sizes='A large white strip and a large blue strip lie end to end below the number 594, and under them are two tiny strips of the same two papers', home='A short strip of paper with the number 20 lies on a table above a long yellow paper without a number that runs over the edge of the picture, with a spoon and a pencil'),
    'vi': dict(jars='Nell đứng bên một lọ cúc trắng và một lọ cúc xanh đầy hơn, Oliver và Alice đang nhìn', dots='Tờ giấy có rất nhiều chấm mực và mấy vết chân mèo, bên cạnh là Oliver tai dính mực',
               torn='Hai băng giấy chưa ghi số nằm trên dưới, băng trắng ngắn, băng xanh dài hơn', whole='Băng trắng ghi 236 và băng xanh ghi 358 nằm nối đầu nhau, dấu ngoặc phía trên có dấu hỏi',
               sizes='Một băng trắng và một băng xanh lớn nằm nối đầu nhau dưới số 594, phía dưới nữa là hai băng tí hon cùng hai màu ấy', home='Băng giấy ngắn ghi số 20 nằm trên bàn, phía dưới là một dải giấy vàng dài chưa ghi số, chạy ra ngoài mép tranh, cạnh đó có thìa và bút chì'),
}


def draw(lang, t, num):
    # 1: two jars
    s = studio(360, 170, window=600, sail=300, scraps=((60, 330), (250, 345), (655, 335)))
    s.add(guest('nell', 92, 300, 1.25, 1, 4, holding=False))
    jar(s, 262, 318, WHITE / 400, WHITE_BUTTON, seed=2)
    jar(s, 412, 318, BLUE / 400, BLUE_BUTTON, seed=5)
    s.add(kit.person('alice', 540, 300, 1.25, -1), kit.person('oliver', 624, 306, 1.25, -1))
    s.save('01', lang, t['jars'])

    # 2: the sheet with the dots
    s = studio(400, 110, scraps=((672, 150),))
    s.poly([(34, 150), (520, 138), (532, 378), (26, 386)], '#fffdf7', INK, 2)
    n = 0
    for i in range(DOTS):
        row, place = divmod(i, 10)
        x, y = 74 + 44 * place + (7 * i % 5), 172 + 31 * row + (11 * i % 7) - 3
        s.dot(x, y, '#26324f', 7)
        n += 1
    assert n == 61
    for x, y, turn in ((150, 364, 0), (214, 354, 0), (286, 364, 0), (350, 354, 0)):
        s.add(f'<g transform="rotate({turn} {x} {y})">{kit.paw(x, y, 1.9, "#26324f")}</g>')
    s.add(kit.cat(300, 142, 1.1, '#26241f', 1))
    s.add(kit.person('oliver', 622, 366, 1.9, -1, -20), ink(645, 173, 11, 4), quill(486, 274, .6, -24), ink_pot(566, 386, .9))
    s.save('02', lang, t['dots'])

    # 3: two strips, and no numbers yet
    s = studio(330, 60, scraps=((50, 92), (655, 300), (560, 105)))
    strips(s, 96, 110, [WHITE], 1.2, labels=[''], h=58)
    strips(s, 96, 202, [BLUE], 1.2, labels=[''], h=58, colours=(1,))
    hand(s, 480, 244, 'nell', -12)
    s.save('03', lang, t['torn'])

    # 4: end to end
    s = paper_sheet(210)
    strips(s, 53, 104, [WHITE, BLUE], 1, h=66, whole='?', size=30)
    s.save('04', lang, t['whole'])

    # 5: large and small
    s = studio(370, 30, scraps=((640, 320), (40, 330)))
    strips(s, 53, 104, [WHITE, BLUE], 1, h=66, whole=ALL, size=30)
    strips(s, 320, 222, [WHITE, BLUE], .1, labels=['', ''], h=16)
    hand(s, 349, 248, 'oliver', 4, 1.6)
    s.save('05', lang, t['sizes'])

    # 6: at home, the strip for 60 is still to be torn
    s = table_top(250)
    strips(s, 60, 40, [20], 7, h=54, size=28)
    strips(s, 60, 124, [100], 7, labels=[''], h=54, colours=(2,))              # not torn yet: it runs out of the picture
    s.add(spoon(300, 60, 1.25, 8), pencil(520, 222, .9, -12))
    s.save('06', lang, t['home'])


both(draw, TEXT)
