"""The pictures of the workshop of S2 chapter 8: the play with the hidden number, the game, the box, and eight puzzles.

The asserts hold the answers that the text gives.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from floor import hammer, hand, paper_sheet, pencil, studio, table_top
from landing import ferry_side
from lane import CREAM, INK, RED, WOOD, euclid_asleep, strips
from sheet import Sheet, both

ADD = [(34, 25, 59), (32, 16, 48), (30, 17, 47)]             # the play: part, part, whole
TAKE = [(80, 35, 45), (63, 27, 36), (64, 41, 23)]
assert all(a + b == c for a, b, c in ADD) and all(a - b == c for a, b, c in TAKE)
EXAMPLE = (40, 15)                                           # the picture over the play is no story of the play
assert EXAMPLE not in [pair[:2] for pair in ADD]
GAME = (12, 8)
assert sum(GAME) == 20
LONG, LEFT, RIGHT = 12, 4, 3                                 # puzzle 1
HIDDEN = LONG - LEFT - RIGHT
A, B = 11, 9                                                 # puzzle 2
SHELLS = (50, 18)                                            # puzzle 3
JAR, CAT = 30, 45                                            # puzzle 4
NAILS, EXTRA = 75, 28                                        # puzzle 5
BOAT, ON, OFF = 30, 9, 12                                    # puzzle 6
ALL, NELL, FEWER = 90, 40, 12                                # puzzle 7
PAIR, MORE = 50, 10                                          # puzzle 8
assert HIDDEN == 5 and sum(SHELLS) == 68 and SHELLS[0] - SHELLS[1] == 32 and CAT > JAR
assert NAILS - EXTRA == 47 and BOAT - ON == 21 and 21 + OFF == 33 and 33 - OFF + ON == BOAT
WILL = NELL - FEWER
ALICE = ALL - NELL - WILL
SHORT = (PAIR - MORE) // 2
assert (WILL, ALICE) == (28, 22) and SHORT == 20 and 2 * SHORT + MORE == PAIR

TEXT = {
    'en': dict(play='A strip of two parts. 40 is white, the blue part has 15, and the whole has a question mark', game='A strip lies on a table. One hand covers the number on its blue part, and the white part says 12. The bracket over both says 20',
               make='A strip with a question mark, the same strip from behind with lines of writing, and a box full of strips', cat='A strip of squares. Euclid the cat sleeps on it and hides some squares in the middle', start='Two strips of squares, A and B. The strip B starts further to the right',
               three='Three pictures of strips. In A 50 and 18 lie end to end. In B the strips 50 and 18 start at one wall, and the piece of the 50 that sticks out has a question mark. In C the strip is 50 long, and 18 of it is folded under', eats='A strip for 30 biscuits, and below it a longer strip for 45 biscuits', nails='Two strips start at one wall. The upper one is longer, and the piece that sticks out says 28. A hammer lies beside them',
               parts='A strip of three parts, with the whole 90. The first part is 40 for Nell, and the parts of William and Alice have question marks', pair='Two strips start at one wall. The lower one is longer by a piece that says 10',
               trip='A boat, drawn three times, sails past two landings. At the first landing 12 get off, at the second 9 get on. At the end the boat says 30, and before that it has question marks'),
    'vi': dict(play='Một băng giấy gồm hai phần. Phần trắng 40, phần xanh 15, chỗ số tất cả có dấu hỏi', game='Băng giấy nằm trên bàn. Một bàn tay che số ở phần xanh, phần trắng ghi 12. Dấu ngoặc phía trên ghi 20',
               make='Một băng giấy có dấu hỏi, mặt sau băng giấy có mấy dòng chữ, và một chiếc hộp đầy băng giấy', cat='Một băng giấy gồm các ô vuông. Mèo Euclid nằm ngủ ở trên, che mất mấy ô ở giữa', start='Hai băng giấy A và B gồm các ô vuông. Băng B nằm lệch sang bên phải',
               three='Ba hình vẽ băng giấy. Ở A, 50 và 18 nối đầu nhau. Ở B, băng 50 và băng 18 cùng bắt đầu sát tường, khúc thừa ra của băng 50 có dấu hỏi. Ở C, băng dài 50, một phần 18 đã gập đi', eats='Một băng cho 30 chiếc bánh, bên dưới là một băng dài hơn cho 45 chiếc bánh', nails='Hai băng giấy cùng bắt đầu sát tường. Băng trên dài hơn, khúc thừa ra ghi 28. Bên cạnh có cái búa',
               parts='Một băng giấy ba phần, tất cả là 90. Phần đầu là 40, của Nell. Phần của William và phần của Alice có dấu hỏi', pair='Hai băng giấy cùng bắt đầu sát tường. Băng dưới dài hơn, khúc thừa ra ghi 10',
               trip='Một chiếc đò được vẽ ba lần, đi qua hai bến. Ở bến thứ nhất 12 người lên bờ, ở bến thứ hai 9 người lên đò. Cuối cùng trên đò ghi 30, trước đó là các dấu hỏi'),
}


def squares(s, x, y, n, size, paper='#fffdf7'):
    for i in range(n):
        s.rect(x + size * i, y, size, size, paper, INK, 2)


def wall(s, x, y, h):
    s.rect(x - 16, y, 16, h, WOOD, INK, 2)


def draw(lang, t, num):
    # 1: the play
    s = paper_sheet(210)
    strips(s, 75, 96, EXAMPLE, 10, h=70, whole='?', size=32)
    s.save('01', lang, t['play'])

    # 2: the game
    s = table_top(296)
    _, b, c = strips(s, 50, 104, GAME, 30, labels=[str(GAME[0]), ''], h=70, whole=sum(GAME), size=32)
    hand(s, (b + c) / 2, 112, 'oliver', 8, 1.5)
    s.add(pencil(150, 250, 1.3, -10))
    s.save('02', lang, t['game'])

    # 3: the box
    s = table_top(240)
    strips(s, 30, 92, [3, 2], 40, labels=['8', '?'], h=52, whole='13', size=26)
    s.arrow(244, 118, 274, 118, INK, 4, head=14)
    s.rect(292, 92, 200, 52, '#fffdf7', INK, 2.2)
    for j, w in ((105, 176), (118, 160), (131, 90)):
        s.path(f'M304 {j}' + ' q5 -7 10 0 t10 0' * (w // 20), stroke='#5d6a86', width=2, opacity=0)
    for i, paper in enumerate(('#fffdf7', '#a9c9e8', '#f3cf73', '#c8dfae', '#fffdf7')):
        s.rect(540 + 24 * i, 62 + 9 * (i % 3), 20, 110, paper, INK, 2)
    s.rect(528, 122, 138, 84, '#b5622d', INK, 2.4, r=3)
    s.rect(560, 146, 74, 34, CREAM, INK, 2, r=3)
    strips(s, 569, 156, [4, 3], 8, labels=['', ''], h=14)
    s.save('03', lang, t['make'])

    # 4: squares under the cat
    s = studio(210, 30)
    squares(s, 38, 92, LONG, 52)
    k = HIDDEN * 52 / 128
    s.rect(38 + 52 * LEFT, 84, 52 * HIDDEN, 68, RED, INK, 2, r=10)
    s.add(euclid_asleep(38 + 52 * (LEFT + HIDDEN / 2), 128, min(k, 1.9)))
    s.save('04', lang, t['cat'])

    # 5: two strips that do not start together
    s = paper_sheet(200)
    for y, name, x, n, paper in ((28, 'A', 70, A, '#fffdf7'), (116, 'B', 210, B, '#f3cf73')):
        s.text(36, y + 36, name, size=28, bold=True)
        squares(s, x, y, n, 50, paper)
    s.save('05', lang, t['start'])

    # 6: three strips with the same numbers
    s = paper_sheet(520)
    u = 8
    for name, y in (('A', 120), ('B', 278), ('C', 450)):
        s.text(34, y, name, size=28, bold=True)
    strips(s, 84, 84, SHELLS, u, h=54, whole='?', size=28)
    wall(s, 84, 190, 148)
    strips(s, 84, 200, [SHELLS[0]], u, labels=[''], h=54, size=28)
    s.line(84 + SHELLS[1] * u, 202, 84 + SHELLS[1] * u, 252, INK, 2, dash='5 6')          # as far as the other strip goes
    s.text(84 + sum(SHELLS) * u / 2, 237, '?', size=30, bold=True)
    s.text(84 + SHELLS[0] * u + 14, 237, str(SHELLS[0]), size=28, bold=True, at='start')
    strips(s, 84, 272, [SHELLS[1]], u, h=54, size=28, colours=(1,))
    strips(s, 84, 416, [SHELLS[0] - SHELLS[1], SHELLS[1]], u, labels=['?', str(SHELLS[1])], h=54, folded=(1,), whole=SHELLS[0], size=28)
    s.save('06', lang, t['three'])

    # 7: more than there is
    s = table_top(220)
    strips(s, 60, 44, [JAR], 13, h=56, size=30)
    strips(s, 60, 130, [CAT], 13, h=56, size=30, colours=(2,))
    s.save('07', lang, t['eats'])

    # 8: nails
    s = paper_sheet(230)
    wall(s, 90, 20, 190)
    strips(s, 90, 40, [NAILS - EXTRA, EXTRA], 7, labels=['', str(EXTRA)], h=62, size=30, colours=(0, 0))
    strips(s, 90, 132, [NAILS - EXTRA], 7, labels=[''], h=62)
    s.add(hammer(570, 166, 1.9))
    s.save('08', lang, t['nails'])

    # 9: the boat at two landings
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#bfe0ec')
    s.path('M0 0 H700 V58 Q560 70 420 60 T140 62 T0 56 Z', fill='#a9c58f')
    for x, n, up in ((222, OFF, True), (478, ON, False)):
        s.rect(x - 34, 46, 68, 74, WOOD, INK, 2, r=3)
        s.arrow(x - 14, 112 if up else 56, x - 14, 56 if up else 112, INK, 4, head=14)
        s.text(x + 13, 94, str(n), size=28, bold=True)
    for x in (222, 478):
        s.arrow(x - 24, 196, x + 24, 196, '#fff', 4, head=14)
    for x, n in ((95, '?'), (350, '?'), (605, str(BOAT))):
        s.add(ferry_side(x, 200, .62))
        s.rect(x - 30, 148, 60, 42, CREAM, INK, 2, r=5)
        s.text(x, 180, n, size=30, bold=True)
    s.save('09', lang, t['trip'])

    # 10: three parts
    s = paper_sheet(210)
    _, *ends = strips(s, 35, 76, [NELL, WILL, ALICE], 7, labels=[str(NELL), '?', '?'], h=66, whole=ALL, size=32, colours=(0, 2, 1))
    for who, x0, x1 in zip(('Nell', 'William', 'Alice'), (35, *ends), ends, strict=False):
        s.text((x0 + x1) / 2, 176, who, size=24)
    s.save('10', lang, t['parts'])

    # 11: a pair
    s = paper_sheet(230)
    wall(s, 110, 20, 190)
    strips(s, 110, 40, [SHORT], 16, labels=['?'], h=62, size=32)
    strips(s, 110, 132, [SHORT, MORE], 16, labels=['', str(MORE)], h=62, size=32, colours=(1, 1))
    s.save('11', lang, t['pair'])


both(draw, TEXT)
