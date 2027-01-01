"""The pictures of S2 3.5: 52 apples, and Professor Abel wants 19. Oliver gives two baskets of ten, and one apple rolls back: 19 and 33."""
import sys
from pathlib import Path

import kit
from landing import duck
from lane import BLUE, DARK, INK, RUST, WOOD, apple, open_line, ten_basket
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import bow, child, grass, grove, hops, on_mark, plate, table_top, tag  # noqa: E402

HAD, WANTED, GIVEN = 52, 19, 20
assert divmod(HAD, 10) == (5, 2) and HAD - GIVEN == 32 and GIVEN - WANTED == 1
assert HAD - GIVEN + 1 == HAD - WANTED == 33
SLIP = HAD - GIVEN - 1
assert SLIP == 31 and GIVEN + 1 == 21
HOME, AWAY = 34, 9
assert HOME - 10 + 1 == HOME - AWAY == 25
TREES = ((60, .95), (640, 1.0))

TEXT = {
    'en': dict(first='Professor Abel with a fishing rod, five small baskets with ten apples each and two single apples; Oliver and Alice stand beside them', two='Two small baskets with ten apples each stand beside the professor; three small baskets and two single apples stand beside Oliver',
               more='The professor has his two full small baskets, and Alice holds out one more apple to him', home='An apple rolls from the professor to Oliver, and in one of his small baskets there is now a free place',
               line='The line in the dust: from 52 a hop of 20 to the left, and then a hop of 1 to the right, and there Oliver stands; under his mark lies a card with a question mark', fish='Professor Abel sits in a boat with a fishing rod, and a red apple hangs on the hook; two small baskets with ten and with eight apples stand in the boat; Oliver, Alice and the cat watch from the shore',
               table='Three plates with ten bottle tops each and four single bottle tops; a toy duck waits beside an empty plate'),
    'vi': dict(first='Ông Abel cầm cần câu, năm giỏ nhỏ, mỗi giỏ mười quả táo, và hai quả táo lẻ; Oliver và Alice đứng bên cạnh', two='Bên ông Abel có hai giỏ nhỏ, mỗi giỏ mười quả táo; bên Oliver có ba giỏ nhỏ và hai quả lẻ',
               more='Ông Abel đã có hai giỏ nhỏ đầy, Alice lại chìa thêm một quả nữa cho ông', home='Một quả táo lăn từ chỗ ông Abel về phía Oliver, trong một giỏ của ông bây giờ có một chỗ trống',
               line='Đường kẻ trên đất: từ 52 nhảy lùi 20 sang trái, rồi nhảy tới 1 sang phải, Oliver đứng ở đó; ngay dưới vạch có tấm thẻ ghi dấu hỏi', fish='Ông Abel ngồi câu trên thuyền, lưỡi câu móc một quả táo đỏ; trên thuyền có hai giỏ nhỏ đựng mười quả và tám quả táo; Oliver, Alice và con mèo đứng xem trên bờ',
               table='Ba cái đĩa, mỗi đĩa mười cái nắp chai, và bốn cái nắp chai lẻ; con vịt đồ chơi đợi bên một cái đĩa không'),
}


def fishing_rod(s, x1, y1, x2, y2, drop, end=None):
    s.path(f'M{x1} {y1} Q{(x1 + x2) / 2 + 8} {(y1 + y2) / 2 - 16} {x2} {y2}', stroke=WOOD, width=5, opacity=0, extra='stroke-linecap="round"')
    s.line(x2, y2, x2, drop, INK, 1.8)
    if end:
        s.add(end)


def cap(x, y, r=12):
    """A bottle top from above."""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#5f8fc9" stroke="#2b4f7f" stroke-width="2"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .6:.1f}" fill="#8fb5e0" stroke="none"/>')


def sides(s, left, loose):
    """The professor with the apples in `left` at the left, and the other ones at the right."""
    grass(s, False)
    s.add(kit.person('abel', 52, 236, 1.5, 1))
    for i, n in enumerate(left):
        s.add(ten_basket(178, 92 + 92 * i, .9, n))
    for i in range(3):
        s.add(ten_basket((466, 616, 466)[i], (92, 92, 184)[i], .86, 10))
    for i in range(loose):
        s.add(apple(570 + 46 * i, 188, 1.3))


def draw(lang, t, num):
    s = Sheet(700, 380)
    grove(s, 120, ((70, .95), (600, 1.0)))
    s.add(kit.person('abel', 60, 340, 1.5, 1, 30))
    fishing_rod(s, 104, 262, 152, 44, 150)
    for i in range(5):
        s.add(ten_basket(196 + 130 * (i % 3), 232 + 64 * (i // 3), .76, 10))
    for i in range(2):
        s.add(apple(440 + 36 * i, 302, 1.15))
    s.add(kit.person('oliver', 590, 344, 1.3, -1), kit.person('alice', 648, 344, 1.3, -1))
    s.save('01', lang, t['first'])

    s = Sheet(700, 264)
    sides(s, (10, 10), 2)
    s.add(child('oliver', 332, 236, 1.35, -1, 20))
    s.save('02', lang, t['two'])

    s = Sheet(700, 264)
    sides(s, (10, 10), 1)
    s.add(child('alice', 346, 236, 1.35, -1, 10, 'flat'), apple(296, 158, 1.3))
    s.save('03', lang, t['more'])

    s = Sheet(700, 290)
    sides(s, (10, 9), 2)
    bow(s, (222, 232), (236, 260), (276, 259), RUST, 4, 17)
    s.add(child('oliver', 356, 250, 1.35, -1, -20, 'flat'), apple(298, 256, 1.3))
    s.save('04', lang, t['home'])

    s = Sheet(700, 350)
    grove(s, 110, TREES)
    at = open_line(s, 60, 225, 580, 29, 52.4, {52: 52, 32: '', 33: ''}, 30)
    s.add(on_mark('oliver', at(33), 225, 1.1, 1, -88))
    hops(s, at, [52, 32], 225, BLUE)
    hops(s, at, [32, 33], 225, RUST, under=True, height=18)
    s.line(at(33), 236, at(33), 284, DARK, 2.4, '3 6')
    tag(s, at(33), 306, '?', 32)
    s.add(child('alice', 520, 342, .98, -1, None, 'flat'), kit.cat(420, 334, 1.0, '#26241f', -1))
    s.save('05', lang, t['line'])

    s = Sheet(700, 360)
    grove(s, 120, ((70, 1.0), (215, .8)))
    s.path('M236 360 Q262 262 380 222 T700 196 V360 Z', fill='#a9d3e6')
    s.add(kit.person('abel', 604, 322, 1.4, -1, 25))
    for i in range(2):
        s.add(ten_basket(430 + 104 * i, 224, .62, (10, 8)[i]))
    s.path('M352 244 H688 Q676 322 626 326 H424 Q374 322 352 244 Z', fill='#b5713a', stroke=DARK, width=4, opacity=1)
    s.path('M364 268 H682 M380 294 H668', stroke=DARK, width=2.6, opacity=0)
    for x, y in ((300, 318), (330, 344), (560, 346), (668, 344), (450, 344)):
        s.path(f'M{x - 20} {y} q10 -7 20 0 t20 0', stroke='#5f9fbd', width=3, opacity=0, extra='stroke-linecap="round"')
    s.add(child('oliver', 52, 322, 1.2, 1, None, 'flat'), child('alice', 128, 326, 1.2, 1, 20, 'oh'), kit.cat(196, 340, 1.0, '#26241f', 1))
    fishing_rod(s, 562, 170, 312, 84, 262, apple(312, 276, 1.3))
    s.save('06', lang, t['fish'])

    s = Sheet(700, 310)
    table_top(s)
    for i in range(3):
        x = 96 + 156 * i
        s.add(plate(x, 92, 74))
        for j in range(10):
            s.add(cap(x - 42 + 21 * (j % 5), 81 + 23 * (j // 5), 9.6))
    for i in range(4):
        s.add(cap(60 + 32 * i, 234))
    s.add(plate(500, 236, 66), duck(618, 250, 1.4, -1, '#f2c230'))
    s.save('07', lang, t['table'])


both(draw, TEXT)
