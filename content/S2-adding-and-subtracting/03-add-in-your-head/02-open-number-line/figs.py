"""The pictures of S2 3.2: from 46, twenty-seven steps to the right. Oliver hops 20 and 7, Alice hops 4, 20 and 3, and Jonas forgets a hop."""
import sys
from pathlib import Path

import kit
from landing import duck
from lane import BLUE, INK, RUST, apple, open_line
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import child, grove, hops, jonas, on_mark, puff, table_top, tag  # noqa: E402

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
    'en': dict(bare='Jonas with a basket on each arm scratches a long line into the dust with his boot; Oliver looks for numbers and finds none', ticks='Only the number 46 stands on the line; Oliver has scratched nine small marks after it and stands on the last one',
               oliver='From 46 Oliver makes a hop of 20 and a hop of 7 to the right, and a question mark stands under each landing; he stands on the last mark', alice='From 46 Alice makes a hop of 4, one of 20 and one of 3, and a question mark stands under each landing; she stands on the last mark',
               two='The same line: the hops of Oliver above it, 20 and 7, the hops of Alice below it, 4, 20 and 3; both end at 73, and there the two children stand on the same mark', short='Jonas stands at 66 after one hop of 20 and looks back, and three apples lie on the ground; Oliver and Alice stand farther on, at 73, and wave', home='A string on the table with a slip of paper with 38; a toy duck stands there, its first hop has a question mark, and a pencil and empty slips of paper lie ready'),
    'vi': dict(bare='Bác Jonas hai tay đeo hai giỏ, lấy mũi ủng vạch một đường dài trên đất; Oliver tìm mãi không thấy số nào', ticks='Trên đường kẻ chỉ có số 46; Oliver đã vạch thêm chín vạch nhỏ và đang đứng ở vạch cuối',
               oliver='Từ 46 Oliver nhảy 20 rồi nhảy 7 sang phải, dưới mỗi chỗ đáp xuống có một dấu hỏi; cậu đứng ở vạch cuối', alice='Từ 46 Alice nhảy 4, rồi 20, rồi 3, dưới mỗi chỗ đáp xuống có một dấu hỏi; cô bé đứng ở vạch cuối',
               two='Vẫn đường kẻ ấy: phía trên là bước nhảy của Oliver, 20 và 7, phía dưới là bước nhảy của Alice, 4, 20 và 3; cả hai dừng ở 73, hai bạn đứng chung một vạch', short='Bác Jonas nhảy một lần 20 rồi đứng ở 66, ngoái lại phía sau, ba quả táo nằm dưới đất; Oliver và Alice đứng tận 73, đang vẫy tay', home='Sợi dây trên bàn, đầu dây có mẩu giấy ghi 38; con vịt đồ chơi đứng ở đó, bước nhảy đầu tiên có dấu hỏi, bên cạnh có bút chì và mấy mẩu giấy trắng'),
}


def line(s, y, marks, size=24):
    return open_line(s, 60, y, 600, 44, 75, marks, size)


def draw(lang, t, num):
    s = Sheet(700, 400)
    grove(s, 140, TREES)
    open_line(s, 250, 362, 390, 0, 1, dust=False)
    s.add(jonas(190, 352, 1.65), child('oliver', 420, 350, 1.3, 1, 35, 'oh'), child('alice', 560, 350, 1.3, -1, None, 'flat'))
    s.line(205, 346, 226, 356, '#3b3a46', 13)
    s.save('01', lang, t['bare'])

    s = Sheet(700, 380)
    grove(s, 120, TREES)
    at = line(s, 300, [START])
    s.add(on_mark('oliver', at(START + TICKS), 300, 1.35, -1, -88, 'sad'), child('alice', 560, 298, 1.35, -1, None, 'flat'), kit.cat(655, 368, 1.0, '#26241f', -1))
    for i in range(1, TICKS + 1):
        s.line(at(START + i), 292, at(START + i), 312, INK, 3.6)
    s.save('02', lang, t['ticks'])

    s = Sheet(700, 330)
    grove(s, 110, TREES)
    path = feet(START, OLIVER)
    at = line(s, 255, {START: START, path[1]: '?', path[2]: '?'}, 28)
    s.add(on_mark('oliver', at(END), 255, 1.15, 1))
    hops(s, at, path, 255, BLUE)
    s.save('03', lang, t['oliver'])

    s = Sheet(700, 330)
    grove(s, 110, TREES)
    path = feet(START, ALICE)
    at = line(s, 255, {n: '?' if n != START else n for n in path}, 28)
    s.add(on_mark('alice', at(END), 255, 1.0, -1, -88, 'flat'))
    hops(s, at, path, 255, RUST)
    s.save('04', lang, t['alice'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#ecdcb4', r=16)
    at = open_line(s, 84, 170, 560, 45, 77, (), dust=False)
    s.add(on_mark('alice', at(END) + 13, 169, 1.0, -1, -40, 'oh'), on_mark('oliver', at(END), 170, 1.0, 1, None, 'oh'))
    for n in (START, END):
        s.line(at(n), 158, at(n), 182, INK, 5)
    tag(s, at(START) - 46, 170, START, 30)
    tag(s, at(END) + 70, 190, END, 30)
    hops(s, at, feet(START, OLIVER), 170, BLUE)
    hops(s, at, feet(START, ALICE), 170, RUST, under=True)
    s.save('05', lang, t['two'])

    s = Sheet(700, 400)
    grove(s, 120, TREES)
    at = line(s, 325, [START, 66, END], 26)
    s.add(jonas(at(66), 323, .98, -1, mood='oh'), on_mark('oliver', at(END), 325, .95, -1, 70), child('alice', at(END) + 44, 323, .95, -1, 80))
    hops(s, at, feet(START, SHORT), 325, RUST, height=52)
    for x, y in ((230, 376), (282, 384), (334, 374)):
        s.add(apple(x, y, .95))
    puff(s, at(66), 318)
    s.save('06', lang, t['short'])

    s = Sheet(700, 300)
    table_top(s)
    at = open_line(s, 60, 150, 580, 36, 66, (), dust=False)
    s.line(at(HOME[0]), 138, at(HOME[0]), 162, INK, 5)
    tag(s, at(HOME[0]), 200, HOME[0], 28)
    s.add(duck(at(HOME[0]) + 6, 150, 1.1, 1, '#f2c230'))
    s.path('M150 118 Q200 62 262 120', stroke=RUST, width=3.6, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 7.5"')
    s.poly([(270, 132), (254, 121), (268, 113)], fill=RUST)
    s.text(208, 74, '?', colour=RUST, size=26, bold=True)
    for x, y in ((330, 214), (414, 226), (498, 212)):       # the slips for the hops are still empty: the child chooses
        s.rect(x, y, 60, 42, '#fffdf7', '#9aa0a6', 2.4, r=4)
    s.line(582, 250, 646, 206, '#e0a63a', 9)
    s.line(576, 254, 583, 249, INK, 5)
    s.save('07', lang, t['home'])


both(draw, TEXT)
