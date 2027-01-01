"""The pictures of S2 3.5: 52 apples, and Professor Abel wants 19. Oliver gives two baskets of ten, and one apple rolls back: 19 and 33."""
import sys
from pathlib import Path

import kit
from landing import duck
from lane import BLUE, INK, RUST, WOOD, apple, open_line, ten_basket
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import grass, grove, hops, peg, plate, table_top, tag  # noqa: E402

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
               line='The line in the dust: from 52 a hop of 20 to the left, and then a hop of 1 to the right, with a question mark under it', fish='Professor Abel stands at the water with a fishing rod, and a red apple hangs on the hook',
               table='Three plates with ten clothes pegs each and four single pegs; a toy duck waits beside an empty plate'),
    'vi': dict(first='Ông Abel cầm cần câu, năm giỏ nhỏ, mỗi giỏ mười quả táo, và hai quả táo lẻ; Oliver và Alice đứng bên cạnh', two='Bên ông Abel có hai giỏ nhỏ, mỗi giỏ mười quả táo; bên Oliver có ba giỏ nhỏ và hai quả lẻ',
               more='Ông Abel đã có hai giỏ nhỏ đầy, Alice lại chìa thêm một quả nữa cho ông', home='Một quả táo lăn từ chỗ ông Abel về phía Oliver, trong một giỏ của ông bây giờ có một chỗ trống',
               line='Đường kẻ trên đất: từ 52 nhảy lùi 20 sang trái, rồi nhảy tới 1 sang phải, ở dưới có dấu hỏi', fish='Ông Abel đứng câu bên bờ nước, lưỡi câu móc một quả táo đỏ',
               table='Ba cái đĩa, mỗi đĩa mười cái kẹp quần áo, và bốn cái kẹp lẻ; con vịt đồ chơi đợi bên một cái đĩa không'),
}


def fishing_rod(s, x1, y1, x2, y2, drop, end=None):
    s.path(f'M{x1} {y1} Q{(x1 + x2) / 2 + 8} {(y1 + y2) / 2 - 16} {x2} {y2}', stroke=WOOD, width=5, opacity=0, extra='stroke-linecap="round"')
    s.line(x2, y2, x2, drop, INK, 1.8)
    if end:
        s.add(end)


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
    s.add(kit.person('oliver', 606, 344, 1.35, -1), kit.person('alice', 664, 344, 1.35, -1))
    s.save('01', lang, t['first'])

    s = Sheet(700, 264)
    sides(s, (10, 10), 2)
    s.add(kit.person('oliver', 332, 236, 1.35, -1, 20))
    s.save('02', lang, t['two'])

    s = Sheet(700, 264)
    sides(s, (10, 10), 1)
    s.add(kit.person('alice', 346, 236, 1.35, -1, 10), apple(296, 158, 1.3))
    s.save('03', lang, t['more'])

    s = Sheet(700, 290)
    sides(s, (10, 9), 2)
    s.path('M196 232 Q230 262 290 258', stroke=RUST, width=3.6, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 8"')
    s.poly([(322, 258), (302, 248), (302, 268)], fill=RUST)
    s.add(kit.person('oliver', 350, 222, 1.35, -1, -20), apple(276, 256, 1.3))
    s.save('04', lang, t['home'])

    s = Sheet(700, 320)
    grove(s, 110, TREES)
    at = open_line(s, 60, 225, 560, 31, 53, {52: 52, 32: '', 33: ''}, 30)
    hops(s, at, [52, 32], 225, BLUE)
    hops(s, at, [32, 33], 225, RUST, under=True, height=18)
    tag(s, at(33) + 52, 266, '?', 32)
    s.add(kit.cat(300, 300, 1.0, '#26241f', 1), kit.person('oliver', 655, 218, 1.2, -1))
    s.save('05', lang, t['line'])

    s = Sheet(700, 360)
    grove(s, 120, ((80, 1.0), (250, .8)))
    s.path('M330 360 Q350 250 470 226 T700 208 V360 Z', fill='#a9d3e6')
    for x, y in ((450, 300), (600, 262), (560, 335), (650, 320)):
        s.path(f'M{x - 20} {y} q10 -7 20 0 t20 0', stroke='#5f9fbd', width=3, opacity=0, extra='stroke-linecap="round"')
    s.add(kit.person('abel', 290, 330, 1.5, 1, 30), kit.cat(214, 336, 1.1, '#26241f', 1))
    fishing_rod(s, 318, 164, 520, 92, 236, apple(520, 250, 1.3))
    for i in range(2):
        s.add(ten_basket(90, 260 + 56 * i, .66, (10, 8)[i]))
    s.save('06', lang, t['fish'])

    s = Sheet(700, 310)
    table_top(s)
    for i in range(3):
        x = 96 + 156 * i
        s.add(plate(x, 92, 74))
        for j in range(10):
            s.add(peg(x - 32 + 16 * (j % 5), 74 + 38 * (j // 5), .66))
    for i in range(4):
        s.add(peg(60 + 30 * i, 230, .95))
    s.add(plate(500, 236, 66), duck(618, 250, 1.4, -1, '#f2c230'))
    s.save('07', lang, t['table'])


both(draw, TEXT)
