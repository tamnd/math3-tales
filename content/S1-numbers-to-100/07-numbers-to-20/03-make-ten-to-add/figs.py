"""The pictures of S1 7.3: two ferries with eight and six people, and two of them change over.

FIRST and SECOND have each person once. The star hat and the flower hat leave SECOND and go to FIRST, and nobody else moves.
"""
import sys
from pathlib import Path

import kit
from landing import DARK, INK, RUST, cloud, ferry, rope, seat
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from quay import WATER, asleep, board, bowl, bowl_top, carla_top, cat_top, frame, hat, peg, steers, table, water  # noqa: E402

FIRST, SECOND = list(range(1, 9)), [9, 10, 11, 12, 'star', 'flower']
MOVE = ['star', 'flower']
AFTER, REST = FIRST + MOVE, [p for p in SECOND if p not in MOVE]
assert (len(FIRST), len(SECOND)) == (8, 6) and len(set(FIRST + SECOND)) == 14
assert (len(AFTER), len(REST)) == (10, 4) and set(AFTER + REST) == set(FIRST + SECOND)
BOWLS = {p: 2 if p in MOVE else 1 for p in FIRST + SECOND}
assert len(FIRST) + len(SECOND) + len(MOVE) == sum(BOWLS.values()) == 16

TEXT = {
    'en': dict(two='Two ferries from above: eight people sit in the first and six in the second, and Carla stands with her oar at the end of the first', cat='Euclid the cat has curled up on a free seat among eight people, and Carla stands beside them', over='A person with a star on the hat and one with a flower on the hat cross a plank from the second ferry to the first; Carla holds her oar, and Euclid is beside her',
               bowls='Alice shuts her eyes and imagines this: fourteen people sit at a long table; the star hat and the flower hat each have two bowls', ten='The first ferry has ten people now and the second has four, and a board has only a question mark', empty='Fourteen empty bowls stand in a row, Euclid looks into the last one, and fourteen people lie in the grass',
               home='Two paper strips with ten squares each: eight blue pegs on the first and six red pegs on the second'),
    'vi': dict(two='Hai con đò nhìn từ trên xuống: đò trước có tám người, bác Carla cầm mái chèo đứng ở cuối, đò sau có sáu người', cat='Mèo Euclid cuộn tròn trên một ghế trống, giữa tám người, bác Carla đứng ngay bên cạnh', over='Người đội mũ ngôi sao và người đội mũ bông hoa bước qua tấm ván, từ đò sau sang đò trước; bác Carla cầm mái chèo, Euclid ở bên cạnh',
               bowls='Alice nhắm mắt và tưởng tượng: mười bốn người ngồi quanh chiếc bàn dài; mũ ngôi sao và mũ bông hoa mỗi người có hai bát', ten='Đò trước bây giờ có mười người, đò sau có bốn người, tấm bảng chỉ có dấu hỏi', empty='Mười bốn cái bát không xếp thành một dãy, Euclid nhìn vào cái cuối cùng, mười bốn người nằm trên cỏ',
               home='Hai dải giấy, mỗi dải mười ô: tám cái kẹp xanh ở dải thứ nhất, sáu cái kẹp đỏ ở dải thứ hai'),
}


def person(x, y, k, who):
    return hat(x, y, k, 0, who) if isinstance(who, str) else hat(x, y, k, who)


def crew(s, x, y, k, people):
    """A ferry with these people on the seats 1, 2, 3 and so on."""
    ferry(s, x, y, k, range(1, len(people) + 1), lambda a, b, z, n: person(a, b, z, people[n - 1]))


def draw(lang, t, num):
    # 1: eight and six
    s = Sheet(700, 210)
    water(s)
    rope(s, 'M330 104 Q350 130 384 108', .8)
    crew(s, 18, 20, .97, FIRST)
    steers(s, 18, 20, .97)
    crew(s, 364, 20, .97, SECOND)
    s.save('01', lang, t['two'])

    # 2: a cat
    s = Sheet(700, 330)
    water(s)
    crew(s, 92, 26, 1.58, FIRST)
    steers(s, 92, 26, 1.58)
    s.add(cat_top(*seat(92, 26, 9, 1.58), 1.5))
    s.save('02', lang, t['cat'])

    # 3: two change over
    s = Sheet(700, 230)
    water(s)
    s.add(f'<path d="M256 62 L446 92 L440 128 L250 98 Z" fill="#d9bd90" stroke="{DARK}" stroke-width="2"/>')
    crew(s, 8, 36, .84, FIRST)
    crew(s, 415, 36, .84, REST)
    s.add(carla_top(258, 128, .6), cat_top(226, 156, .62))
    s.add(f'<path d="M256 68 L440 97 L435 124 L251 95 Z" fill="#d9bd90" stroke="{DARK}" stroke-width="2"/>')
    for x, who in ((330, 'star'), (388, 'flower')):
        s.add(hat(x, 94 + (x - 345) * .16, 1.05, 0, who))
    s.path('M296 60 Q270 34 242 52', stroke=RUST, width=4, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 8"')
    s.poly([(226, 64), (236, 44), (250, 60)], fill=RUST)
    s.save('03', lang, t['over'])

    # 4: sixteen bowls, and only Alice sees them
    s = Sheet(700, 450)
    s.rect(0, 0, 700, 450, WATER)
    s.rect(0, 410, 700, 40, '#d9bd90')
    s.line(0, 410, 700, 410, DARK, 3)
    s.add('<path d="M96 30 Q140 2 210 14 Q300 -6 390 12 Q480 -4 570 14 Q650 4 676 44 Q702 90 690 150 Q704 220 676 262 Q650 312 570 304 Q480 320 390 306 Q300 320 210 304 Q130 312 90 286 Q46 250 56 180 Q40 70 96 30 Z" fill="#fff" stroke="#7d8790" stroke-width="3"/>')
    for x, y, a in ((152, 326, 15), (128, 352, 9)):
        s.add(f'<circle cx="{x}" cy="{y}" r="{a}" fill="#fff" stroke="#7d8790" stroke-width="3"/>')
    s.add(kit.person('alice', 74, 436, 1.15, 1, -40), kit.person('oliver', 300, 436, 1, -1, 20))
    eyes = 436 - 1.15 * 88
    s.add(f'<path d="M75 {eyes - 3} h16" stroke="{kit.SKIN}" stroke-width="8"/>' + ''.join(f'<path d="M{x} {eyes} q4 4 8 0" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>' for x in (74, 83)))
    s.add('<g transform="translate(78 26) scale(.855)">')
    s.rect(18, 78, 664, 174, '#d9b27c', DARK, 3, r=10)
    order = [1, 2, 9, 3, 'flower', 4, 5], [6, 10, 7, 'star', 11, 8, 12]
    assert sorted(map(str, order[0] + order[1])) == sorted(map(str, BOWLS))
    laid = 0
    for row, (y, z) in zip(order, ((46, 112), (286, 218)), strict=True):
        for i, who in enumerate(row):
            x = 62 + 96 * i
            s.add(person(x, y, 1.35, who))
            for d in ((0,) if BOWLS[who] == 1 else (-22, 22)):
                s.add(bowl_top(x + d, z, .96))
                laid += 1
    s.add('</g>')
    assert laid == 16
    s.save('04', lang, t['bowls'])

    # 5: ten and four
    s = Sheet(700, 310)
    water(s)
    rope(s, 'M330 104 Q350 130 384 108', .8)
    crew(s, 18, 20, .97, AFTER)
    steers(s, 18, 20, .97)
    crew(s, 364, 20, .97, REST)
    board(s, 274, 204, 152, 94, '?', 76)
    s.save('05', lang, t['ten'])

    # 6: nothing left
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#fdeccb')
    s.add(cloud(160, 42, .9), cloud(430, 32, .6))
    s.rect(0, 112, 700, 288, '#bcd6a0')
    s.rect(14, 142, 672, 16, '#d9b27c', DARK, 2.4, r=4)
    for x in (70, 350, 630):
        s.rect(x - 7, 158, 14, 46, DARK)
    for i in range(len(AFTER) + len(REST)):
        s.add(bowl(40 + 42 * i, 142, .64, full=False))
    s.add(kit.cat(648, 142, 1.25, '#26241f', -1))
    full = [2, 9, 4, 'star', 6, 1, 11, 3, 10, 'flower', 7, 5, 12, 8]
    assert sorted(map(str, full)) == sorted(map(str, AFTER + REST)) and len(full) == 14
    for i, who in enumerate(full):
        row, column = divmod(i, 7)
        s.add(asleep(64 + 95 * column, 262 + 86 * row + (0, 10, -6, 6)[i % 4], .8, *((0, who) if isinstance(who, str) else (who,))))
    s.save('06', lang, t['empty'])

    # 7: now you
    s = Sheet(700, 250)
    table(s)
    frame(s, 52, 66, 56, len(FIRST), lambda x, y, i: peg(x, y, .74, '#3f78b5'))
    frame(s, 370, 66, 56, len(SECOND), lambda x, y, i: peg(x, y, .74, '#cf4a3c'))
    s.save('07', lang, t['home'])


both(draw, TEXT)
