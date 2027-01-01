"""The pictures of tale S4 8.3. The partner of each dancer is 36 divided by the number, and the program draws it from that."""
# ruff: noqa: E501
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit  # noqa: E402
from lighthouse import BRASS, CREAM, DARK, INK, RUST, STONE, WOOD, _at, wall  # noqa: E402
from mirrors import box, card, dancer  # noqa: E402
from sheet import Sheet, both  # noqa: E402

ALL, HOME = 36, 28
FLOOR = '#e3c08c'
COAT = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 0, 8: 1, 9: 2, 10: 5, 11: 0, 12: 3, 18: 0, 36: 4}       # each dancer keeps his colour, and the colours do not show who belongs to whom

TEXT = {
    'en': dict(t1='A music box with the number 36 on a table, and in front of it dancers of tin with the numbers from 1 to 9', t2='1 dances with 36, and 2 dances with 18', t3='3 and 4 each hold up an arm, and the dancers from 5 to 12 wait in a row', t4='3 and 12, 4 and 9, and 5 sits with a cup of tea', t5='6 stands alone on the table',
               t6='6 dances with his own picture in the mirror', t7='Ten numbers in a row, nine of them with bridges between partners, and a grey 7 without a bridge', t8='Nine dancers and a mirror', t9='A list for the dance of 28 with five lines, and only the first line is filled'),
    'vi': dict(t1='Chiếc hộp nhạc đặt số 36 trên bàn, phía trước là các vũ công thiếc mang số từ 1 đến 9', t2='1 nhảy với 36, 2 nhảy với 18', t3='3 và 4 giơ tay lên, các vũ công từ 5 đến 12 đứng thành hàng chờ', t4='3 với 12, 4 với 9, còn 5 ngồi uống trà', t5='6 đứng một mình trên bàn',
               t6='6 nhảy với hình của mình trong gương', t7='Mười số đứng thành một hàng, chín số có cầu nối với bạn nhảy, còn số 7 màu xám thì không có cầu', t8='Chín vũ công và một tấm gương', t9='Danh sách có năm dòng cho điệu nhảy của số 28, mới điền dòng đầu'),
}


def partner(n):
    assert ALL % n == 0
    return ALL // n


def pair(s, x, y, n, k=1.0):
    """Two dancers who hold hands: n and its partner. x is the place of the hands."""
    d = 40 * k
    s.add(dancer(x - d, y, n, COAT[n], k, left=-38, right=12), dancer(x + d, y, partner(n), COAT[partner(n)], k, left=12, right=-38))


def table(s, edge=90, people=()):
    """Clara's long table. The dancers of tin stand on it, and the people stand behind it."""
    wall(s, '#dcebf2', '#00000012', edge)
    s.add(*people)
    s.rect(0, edge, s.w, s.h - edge, FLOOR)
    s.line(0, edge, s.w, edge, DARK, 2.4)
    for y in range(edge + 40, s.h - 16, 40):
        s.line(0, y, s.w, y, '#d0a76c', 1.6)
    s.rect(0, s.h - 14, s.w, 14, WOOD, DARK, 2)


def mirror(s, x, y, w, h):
    """A standing mirror with a frame of brass."""
    s.rect(x - 9, y - 9, w + 18, h + 18, BRASS, DARK, 2.4, r=6)
    s.rect(x, y, w, h, '#d3e6ee', DARK, 1.8)
    s.path(f'M{x + 10} {y + 46} l26 -30 M{x + 12} {y + 66} l38 -44', stroke='#fff', width=4, opacity=0)


def in_glass(s, x, y, k):
    """The 6 as the mirror shows it: his number is the wrong way round."""
    s.add('<g opacity=".7">' + dancer(x, y, '', 5, k, left=14, right=-38) + '</g>')
    s.add(_at(x, y, k, f'<rect x="-14" y="-50" width="28" height="31" rx="6" fill="#fff" stroke-width="1.8"/><g transform="scale(-1 1)"><text x="0" y="-25" font-size="27" font-weight="600" text-anchor="middle" fill="{INK}" stroke="none">6</text></g>'))


def draw(lang, t, num):
    s = Sheet(700, 372)
    table(s, 190, [kit.person('clara', 306, 300, 1.9, -1, -26), kit.person('oliver', 450, 304, 1.85, -1, -36), kit.person('alice', 590, 304, 1.85, -1, -30)])
    s.add(box(140, 236, .95, ALL))
    for i in range(9):
        s.add(dancer(46 + i * 76, 350, i + 1, COAT[i + 1], .84))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 210)
    table(s, 60)
    pair(s, 190, 186, 1, 1.35)
    pair(s, 510, 186, 2, 1.35)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 300)                                                     # the question: 3 and 4 ask, and eight others wait
    table(s, 50)
    s.add(dancer(250, 148, 3, COAT[3], 1.1, left=-38, right=50), dancer(450, 148, 4, COAT[4], 1.1, left=-38, right=50))
    waiting = list(range(5, 13))
    assert partner(3) in waiting and partner(4) in waiting
    for i, n in enumerate(waiting):
        s.add(dancer(50 + i * 86, 274, n, COAT[n], .95))
    s.save('03', lang, t['t3'])

    s = Sheet(700, 230)
    table(s, 60)
    pair(s, 136, 196, 3, 1.3)
    pair(s, 356, 196, 4, 1.3)
    assert ALL % 5
    s.add(_at(594, 210, 1.0, f'<path d="M-34 0 V-44 M34 0 V-44 M-34 -44 V-116" stroke-width="7"/><rect x="-40" y="-52" width="80" height="11" rx="3" fill="{RUST}"/>'))
    s.add(dancer(594, 170, 5, 4, 1.15, left=-60, right=10))
    s.add(_at(648, 90, 1.0, '<path d="M-11 -14 H11 L8 2 H-8 Z" fill="#7fb0d6"/><path d="M11 -11 q9 2 0 9" fill="none" stroke-width="3"/><path d="M-4 -20 q4 -6 0 -12 M4 -20 q4 -6 0 -12" fill="none" stroke="#8a8a8a"/>'))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 290)
    table(s, 150, [kit.person('oliver', 130, 268, 1.9, 1), kit.person('alice', 570, 268, 1.9, -1)])
    assert partner(6) == 6
    s.add(dancer(350, 254, 6, 5, 1.15, left=-38, right=14))
    s.save('05', lang, t['t5'])

    s = Sheet(700, 290)
    table(s, 110)
    mirror(s, 376, 76, 172, 172)
    in_glass(s, 456, 242, 1.35)
    s.add(dancer(290, 254, 6, 5, 1.35, left=-38, right=14))
    s.save('06', lang, t['t6'])

    asked = [n for n in range(1, ALL + 1) if ALL % n == 0]                  # the bridges, one inside the other
    assert asked == [1, 2, 3, 4, 6, 9, 12, 18, 36] and ALL % 7
    s = Sheet(700, 330)
    x = {n: 42 + i * 68.4 for i, n in enumerate(sorted([*asked, 7]))}
    for i, n in enumerate(asked[:4]):
        a, b, c = x[n], x[partner(n)], ('#cf4a3c', '#2f6f8f', '#4d7c5a', '#a06a1e')[i]
        s.path(f'M{a} 244 C{a} {16 + i * 48} {b} {16 + i * 48} {b} 244', stroke=c, width=5, opacity=0)
    s.path(f'M{x[6] - 10} 244 C{x[6] - 30} 186 {x[6] + 30} 186 {x[6] + 10} 244', stroke='#7a4a72', width=5, opacity=0)
    s.line(16, 268, 684, 268, DARK, 3)
    for n in asked:
        card(s, x[n], 268, n, 56, 46, CREAM, 26)
    card(s, x[7], 268, 7, 56, 46, '#e4e4e4', 26, edge='#8a8a8a')            # the 7 has no bridge
    s.save('07', lang, t['t7'])

    s = Sheet(700, 460)                                                     # the whole ball
    table(s, 150, [kit.person('clara', 200, 264, 1.75, 1, -30), kit.person('oliver', 350, 262, 1.7, 1, -34), kit.person('alice', 500, 262, 1.7, -1, -30)])
    for i, n in enumerate((1, 2, 3)):
        pair(s, 118 + i * 232, 284, n, 1.05)
    pair(s, 160, 424, 4, 1.05)
    mirror(s, 482, 314, 122, 122)
    in_glass(s, 540, 430, 1.05)
    s.add(dancer(420, 434, 6, 5, 1.05, left=-38, right=14))
    s.save('08', lang, t['t8'])

    s = Sheet(700, 350)                                                     # the list for 28: more lines than one needs
    s.rect(0, 0, 700, 350, '#efe2c8')
    s.rect(180, 14, 340, 322, STONE, DARK, 2.4, r=6)
    card(s, 350, 46, HOME, 76, 46, '#fff', 30)
    for i in range(5):
        y = 104 + i * 50
        card(s, 262, y, 1 if i == 0 else '', 76, 42, '#fff', 26)
        card(s, 438, y, HOME if i == 0 else '', 76, 42, '#fff', 26)
        s.line(306, y, 394, y, RUST, 4)
    s.save('09', lang, t['t9'])


both(draw, TEXT)
