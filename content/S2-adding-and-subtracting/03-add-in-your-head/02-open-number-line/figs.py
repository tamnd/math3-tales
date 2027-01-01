"""The pictures of S2 3.2: from 46, twenty-seven steps to the right. Oliver hops 20 and 7, Alice hops 4, 20 and 3, and Jonas forgets a hop."""
import sys
from pathlib import Path

import kit
from landing import duck
from lane import BLUE, INK, RUST, apple, open_line
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import grove, hops, jonas, puff, table_top, tag  # noqa: E402

START, MORE = 46, 27
OLIVER, ALICE, SHORT = (20, 7), (4, 20, 3), (20,)


def feet(start, steps):
    places = [start]
    for n in steps:
        places.append(places[-1] + n)
    return places


END = START + MORE
assert END == 73 and sum(OLIVER) == sum(ALICE) == MORE
assert feet(START, OLIVER) == [46, 66, 73] and feet(START, ALICE) == [46, 50, 70, 73]
assert feet(START, SHORT)[-1] == 66 and END - 66 == 7  # the mistake: the hop of 7 is forgotten
TICKS = 9                                                # Oliver has come to 55 when he gives up
HOME, HOME_HOPS = (38, 25), (2, 20, 3)
assert sum(HOME_HOPS) == HOME[1] and feet(HOME[0], HOME_HOPS) == [38, 40, 60, 63]
TREES = ((60, .95), (640, 1.0))

TEXT = {
    'en': dict(bare='Jonas with a basket on each arm scratches a long line into the dust with his boot; Oliver looks for numbers and finds none', ticks='Only the number 46 stands on the line; Oliver has scratched nine small marks after it and holds his foot',
               oliver='From 46 Oliver makes a hop of 20 and a hop of 7 to the right, and a question mark stands where he lands', alice='From 46 Alice makes a hop of 4, one of 20 and one of 3, and a question mark stands under each landing',
               two='The same line: the hops of Oliver above it, 20 and 7, the hops of Alice below it, 4, 20 and 3; both end at 73', short='Jonas stands at 66 after one hop of 20, and three apples roll out of his basket; Oliver and Alice stand at 73', home='A string on the table with a slip of paper with 38; a toy duck hops 2, 20 and 3, and the last slip has a question mark'),
    'vi': dict(bare='Bác Jonas hai tay đeo hai giỏ, lấy mũi ủng vạch một đường dài trên đất; Oliver tìm mãi không thấy số nào', ticks='Trên đường kẻ chỉ có số 46; Oliver đã vạch thêm chín vạch nhỏ và đang ôm chân',
               oliver='Từ 46 Oliver nhảy 20 rồi nhảy 7 sang phải, chỗ đáp xuống có dấu hỏi', alice='Từ 46 Alice nhảy 4, rồi 20, rồi 3, dưới mỗi chỗ đáp xuống có một dấu hỏi',
               two='Vẫn đường kẻ ấy: phía trên là bước nhảy của Oliver, 20 và 7, phía dưới là bước nhảy của Alice, 4, 20 và 3; cả hai dừng ở 73', short='Bác Jonas nhảy một bước 20 rồi đứng ở 66, ba quả táo lăn ra khỏi giỏ; Oliver và Alice đứng ở 73', home='Sợi dây trên bàn, đầu dây có mẩu giấy ghi 38; con vịt đồ chơi nhảy 2, 20, rồi 3, mẩu giấy cuối có dấu hỏi'),
}


def line(s, y, marks, size=24):
    return open_line(s, 70, y, 560, 42, 78, marks, size)


def draw(lang, t, num):
    s = Sheet(700, 400)
    grove(s, 140, TREES)
    open_line(s, 300, 362, 340, 0, 1, dust=False)
    s.add(jonas(190, 352, 1.65), kit.person('oliver', 420, 350, 1.3, 1, 35), kit.person('alice', 560, 350, 1.3, -1))
    s.line(203, 348, 284, 361, INK, 8)
    s.save('01', lang, t['bare'])

    s = Sheet(700, 380)
    grove(s, 120, TREES)
    at = line(s, 300, [START])
    for i in range(1, TICKS + 1):
        s.line(at(START + i), 293, at(START + i), 307, INK, 3)
    s.add(kit.person('oliver', at(START + TICKS) + 26, 292, 1.35, -1, -88), kit.person('alice', 560, 292, 1.35, -1), kit.cat(660, 340, 1.0, '#26241f', -1))
    s.save('02', lang, t['ticks'])

    s = Sheet(700, 330)
    grove(s, 110, TREES)
    path = feet(START, OLIVER)
    at = line(s, 255, {START: START, path[1]: '?', path[2]: '?'}, 28)
    hops(s, at, path, 255, BLUE)
    s.add(kit.person('oliver', at(END) + 44, 250, 1.2, 1))
    s.save('03', lang, t['oliver'])

    s = Sheet(700, 330)
    grove(s, 110, TREES)
    path = feet(START, ALICE)
    at = line(s, 255, {n: '?' if n != START else n for n in path}, 28)
    hops(s, at, path, 255, RUST)
    s.add(kit.person('alice', at(END) + 50, 250, 1.2, 1))
    s.save('04', lang, t['alice'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#ecdcb4', r=16)
    at = open_line(s, 70, 170, 560, 42, 78, (), dust=False)
    for n in (START, END):
        s.line(at(n), 158, at(n), 182, INK, 5)
    tag(s, at(START) - 46, 170, START, 30)
    tag(s, at(END) + 46, 170, END, 30)
    hops(s, at, feet(START, OLIVER), 170, BLUE)
    hops(s, at, feet(START, ALICE), 170, RUST, under=True)
    s.add(kit.person('oliver', 642, 134, .95, -1), kit.person('alice', 642, 318, .95, -1))
    s.save('05', lang, t['two'])

    s = Sheet(700, 400)
    grove(s, 120, TREES)
    at = line(s, 325, [START, 66, END], 26)
    hops(s, at, feet(START, SHORT), 325, RUST, height=40)
    s.add(jonas(at(66) - 2, 318, 1.25, 1), kit.person('oliver', at(END) + 16, 318, 1.15, -1), kit.person('alice', at(END) + 74, 318, 1.15, -1))
    for i, (x, y) in enumerate(((300, 376), (342, 384), (262, 386))):
        s.add(apple(x, y, .95))
    puff(s, at(66), 318)
    s.save('06', lang, t['short'])

    s = Sheet(700, 300)
    table_top(s)
    path = feet(*(HOME[0], HOME_HOPS))
    at = open_line(s, 80, 200, 540, 36, 66, (), dust=False)
    hops(s, at, path, 200, RUST)
    tag(s, at(path[0]), 240, path[0], 28)
    tag(s, at(path[-1]), 240, '?', 28)
    s.add(duck(at(path[-1]) + 52, 192, 1.1, 1, '#f2c230'))
    s.save('07', lang, t['home'])


both(draw, TEXT)
