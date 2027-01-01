"""The pictures of the workshop of S2 chapter 10: the shelf with seven prices, the game with a note of 50, the paper money, and five puzzles.

GAME, CHANGE, ROOT and STAIRS are the numbers of the game and of the puzzles. Each answer in the text is checked here by trying all heaps of money.
"""
import os
import sys
from itertools import combinations_with_replacement

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lane import DARK, INK, euclid_asleep, price
from sheet import Sheet, both
from shop import (
    MARK,
    TOP_EDGE,
    ball,
    board,
    boat,
    book,
    bucket,
    cap,
    cup,
    empty,
    fewest,
    kite,
    lamp,
    money,
    money_width,
    pay,
    purse,
    spinning_top,
    tagged,
    wide_price,
)

KIT = [100, 50, 20, 20, 10, 10, 5, 5, 2, 2, 2, 2, 1, 1, 1, 1]
SHELF = dict(top=10, cap=29, kite=36, book=38, ball=46, lamp=87, bucket=100)
GAME = [11, 12, 22, 25, 28, 31, 37, 42]
HEAPS = ([2, 2, 2, 1, 1, 1], [10, 5], [5, 5, 2])
WRONG = [20, 10, 1]
CATS = [20, 5, 2]
BOAT, NOTES = 365, [100] * 4
STAIRS = {2: [(10, 10)], 3: [(5, 5, 10)], 4: [(5, 5, 5, 5)], 5: [(1, 2, 2, 5, 10)]}

heaps = lambda n, k: [h for h in combinations_with_replacement((1, 2, 5, 10), k) if sum(h) == n]                       # noqa: E731
assert len(KIT) == 16 and sum(KIT) == 232
assert {n: len(fewest(p)) for n, p in SHELF.items()} == dict(top=1, cap=4, kite=4, book=5, ball=4, lamp=5, bucket=1)
assert [len(fewest(50 - p)) for p in GAME] == [5, 5, 4, 2, 2, 4, 3, 3]
assert all(not [v for v in set(fewest(50 - p)) if fewest(50 - p).count(v) > KIT.count(v)] for p in GAME)                 # the paper money is enough for each change
assert sum(len(fewest(50 - p)) for p in GAME) == 28                                                                      # all strokes together
assert fewest(BOAT) == [100, 100, 100, 50, 10, 5] and sum(NOTES) - BOAT == 35 == sum([5, 10, 20])
assert [sum(h) for h in HEAPS] == [9, 15, 12]
assert heaps(17, 4) == [(1, 1, 5, 10), (2, 5, 5, 5)]
assert 29 + sum(WRONG) == 60 and sum(WRONG) - 10 == 50 - 29
assert 50 - sum(CATS) == 23 and 25 + 12 + 8 == 45
assert {k: heaps(20, k) for k in (2, 3, 4, 5)} == STAIRS
assert [n for n in range(1, 200) if not any((n - 5 * a) % 2 == 0 for a in range(n // 5 + 1))] == [1, 3]

TEXT = {
    'en': dict(shelf='Seven things with their prices: a top 10, a cap 29, a kite 36, a book 38, a ball 46, a lamp 87, a bucket 100', game='A note of 50 shells, and around it eight labels: 11, 12, 22, 25, 28, 31, 37 and 42',
               make='At the left a sheet of paper with sixteen fields, a coin or a note in each one. At the right two drawings. First a sheet with a fold line and an arrow from the lower edge upwards. Then the folded sheet with tape on two sides and a strip that stands out at the top', heaps='Three purses. A: 2, 2, 2, 1, 1, 1. B: 10 and 5. C: 5, 5, 2',
               four='Four covered coins and a label with 17 shells', wrong='The cap for 29 shells. Alice has paid with a note of 50, and the change is 20, 10 and 1', cat='Euclid sleeps on the label of a cup. Beside it a note of 50, and the change: 20, 5 and 2',
               stairs='At the left a note of 20. At the right four rows of empty places, for two, three, four and five coins', boat='A rowing boat with the price 365, and four red notes of 100', paid='paid', back='change'),
    'vi': dict(shelf='Bảy món có ghi giá: con quay 10, cái mũ 29, cái diều 36, quyển sách 38, quả bóng 46, cái đèn 87, cái xô 100', game='Một tờ 50 vỏ sò, xung quanh là tám nhãn giá: 11, 12, 22, 25, 28, 31, 37 và 42',
               make='Bên trái là tờ giấy chia mười sáu ô, mỗi ô vẽ một đồng xu hoặc một tờ tiền. Bên phải là hai hình. Hình đầu là tờ giấy có đường gấp và mũi tên từ mép dưới lên. Hình sau là tờ giấy đã gấp, dán hai bên, phía trên thừa một dải làm nắp', heaps='Ba cái ví. A: 2, 2, 2, 1, 1, 1. B: 10 và 5. C: 5, 5, 2',
               four='Bốn đồng xu bị che và một nhãn ghi 17 vỏ sò', wrong='Cái mũ giá 29 vỏ sò. Alice đưa tờ 50, tiền trả lại là 20, 10 và 1', cat='Mèo Euclid ngủ trên nhãn giá của cái cốc. Bên cạnh là tờ 50, và tiền trả lại: 20, 5 và 2',
               stairs='Bên trái là một tờ 20. Bên phải là bốn hàng chỗ trống cho hai, ba, bốn và năm đồng xu', boat='Một cái thuyền chèo giá 365 và bốn tờ tiền đỏ ghi 100', paid='đưa', back='trả lại'),
}


def draw(lang, t, num):
    s = Sheet(700, 480)
    board(s)
    s.line(20, 250, 680, 250, '#c9a464', 3, '2 11')
    for (name, thing, k), x, y in zip((('top', spinning_top, 1.4), ('cap', cap, 1.25), ('kite', lambda x, y, k: kite(x, y - 66, k, 0, False), 1), ('book', book, 1.35), ('ball', ball, 1.35), ('lamp', lamp, 1.15), ('bucket', lambda x, y, k: bucket(x, y, k, False), .95)),
                                      (100, 268, 436, 604, 140, 350, 560), (146, 146, 146, 146, 398, 398, 398), strict=True):
        if SHELF[name] < 100:
            tagged(s, thing, x, y, SHELF[name], k, 1.15)
        else:
            s.add(thing(x, y, k))
            s.add(wide_price(x - 64, y + 39, SHELF[name], 1.15))
    s.save('01', lang, t['shelf'])

    s = Sheet(700, 380)
    board(s)
    for i, n in enumerate(GAME):
        s.add(price((36, 200, 364, 528)[i % 4] + 4, (70, 310)[i // 4], n, 1.3))
    s.add(money(50, 350, 190, 1.25))
    s.save('02', lang, t['game'])

    s = Sheet(700, 470)
    s.rect(0, 0, 700, 470, '#f6ead2')
    s.rect(24, 30, 400, 340, '#fff', DARK, 2.6)
    for i, v in enumerate(KIT):
        s.add(money(v, 74 + 100 * (i % 4), 72.5 + 85 * (i // 4), .62 if v > 10 else .95))
    for i in (1, 2, 3):
        s.line(24 + 100 * i, 30, 24 + 100 * i, 370, '#8a8f93', 2.4, '9 7')
        s.line(24, 30 + 85 * i, 424, 30 + 85 * i, '#8a8f93', 2.4, '9 7')
    s.rect(512, 30, 130, 184, '#f7ddbb', DARK, 2.6)                                                     # the whole sheet, with the line where one folds it
    s.line(512, 138, 642, 138, '#8a6238', 2.6, '9 7')
    s.path('M577 196 C540 176 540 104 570 76 M574 72 l-19 5 M574 72 l-3 19', stroke=MARK, width=5)
    s.path('M577 232 V258 M577 264 l-11 -13 M577 264 l11 -13', stroke=DARK, width=4)
    s.rect(512, 322, 130, 108, '#f7ddbb', DARK, 2.6)                                                    # folded up, with tape on both sides
    s.path('M512 322 V290 H642 V322', '#f4cfa6', DARK, 2.6)
    for x in (499, 629):
        s.rect(x, 334, 26, 84, '#bcd9ea', '#6f97ad', 1.8, 3)
    for y, n in ((52, 1), (312, 2)):
        s.add(f'<circle cx="474" cy="{y}" r="20" fill="#fffdf7" stroke="{DARK}" stroke-width="2.4"/>')
        s.text(474, y + 9, n, size=26, bold=True)
    s.save('03', lang, t['make'])

    s = Sheet(700, 340)
    board(s)
    for i, heap in enumerate(HEAPS):
        x = 126 + 224 * i
        s.add(purse(x, 62, 1.05))
        s.text(x, 118, 'ABC'[i], '#fff', size=34, bold=True)
        rows = [heap[:3], heap[3:]] if len(heap) > 3 else [heap]
        for j, row in enumerate(rows):
            k = .9
            pay(s, x - (sum(money_width(v, k) for v in row) + 12 * k * (len(row) - 1)) / 2, (204 if len(rows) > 1 else 238) + 72 * j, row, k, 12)
    for x in (238, 462):
        s.line(x, 24, x, 316, '#c9a464', 3, '2 11')
    s.save('04', lang, t['heaps'])

    s = Sheet(700, 230)
    board(s)
    for i in range(4):
        x = 92 + 104 * i
        s.add(empty(x, 115, 42))
        s.text(x, 129, '?', INK, size=40, bold=True)
    s.add(price(520, 115, 17, 1.45))
    s.save('05', lang, t['four'])

    s = Sheet(700, 300)
    board(s)
    tagged(s, cap, 118, 138, 29, 1.5, 1.2)
    for x in (236, 452):
        s.line(x, 24, x, 276, '#c9a464', 3, '2 11')
    s.add(money(50, 344, 160, 1.3))
    s.text(344, 66, t['paid'], size=26, bold=True)
    s.text(574, 66, t['back'], size=26, bold=True)
    s.add(money(20, 574, 132, 1.1), money(10, 530, 226, 1.3), money(1, 620, 226, 1.1))
    s.save('06', lang, t['wrong'])

    s = Sheet(700, 300)
    board(s)
    s.add(cup(118, 88, 1.15), price(58, 210, '', 1.25), euclid_asleep(138, 212, 1.3))
    for x in (236, 452):
        s.line(x, 24, x, 276, '#c9a464', 3, '2 11')
    s.add(money(50, 344, 160, 1.3))
    s.text(344, 66, t['paid'], size=26, bold=True)
    s.text(574, 66, t['back'], size=26, bold=True)
    s.add(money(20, 574, 132, 1.1), money(5, 530, 226, 1.15), money(2, 620, 226, 1.15))
    s.save('07', lang, t['cat'])

    s = Sheet(700, 430)
    board(s)
    s.add(money(20, 128, 215, 1.4))
    s.line(246, 24, 246, 406, TOP_EDGE, 4)
    for row, n in enumerate(STAIRS):
        y = 66 + 100 * row
        for i in range(n):
            s.add(empty(306 + 84 * i, y, 35))
    s.save('08', lang, t['stairs'])

    s = Sheet(700, 300)
    board(s)
    s.add(boat(164, 168, 1.15), wide_price(90, 226, BOAT, 1.25))
    s.line(330, 24, 330, 276, '#c9a464', 3, '2 11')
    for i, v in enumerate(NOTES):
        s.add(money(v, 430 + 164 * (i % 2), 100 + 100 * (i // 2), 1.1))
    s.save('09', lang, t['boat'])


both(draw, TEXT)
