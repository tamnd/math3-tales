"""The pictures of the workshop of S2 chapter 6.

PAGES has the six pages of the play, with the number of bands that fly or get tied; play.js has the same pages.
The asserts also try each hand of the game, and the turned numbers of the last puzzle.
"""
from itertools import combinations, permutations

import kit
from lane import CREAM, DARK, INK, RED, RUST, TINT, digits_of, euclid_asleep, room, squares, table
from sheet import Sheet, both

PAGES = [(526, '+', 319, 845, 1), (736, '−', 214, 522, 0), (275, '+', 349, 624, 2), (582, '−', 247, 335, 1), (243, '+', 125, 368, 0), (602, '−', 335, 267, 2)]


for a, sign, b, c, n in PAGES:
    assert c == (a + b if sign == '+' else a - b) and n == sum((a % p + b % p >= p) if sign == '+' else (a % p < b % p) for p in (10, 100))


def best(hand):
    """The sum below 1001 that is closest to 1000, from six different digits, or None."""
    sums = (100 * (p[0] + p[3]) + 10 * (p[1] + p[4]) + p[2] + p[5] for p in permutations(hand) if p[0] and p[3])
    return max((n for n in sums if n <= 1000), default=None)


NO_FIT = [h for h in combinations(range(10), 6) if best(h) is None]
assert NO_FIT == [(0, 4, 6, 7, 8, 9), (0, 5, 6, 7, 8, 9), (4, 5, 6, 7, 8, 9)]
assert all(best(h[:-1] + (new,)) is not None for h in combinations(range(10), 6) for new in range(10) if new not in h)       # the largest card goes: one swap is enough for each hand
HAND = (6, 1, 4, 2, 9, 7)
assert 614 + 297 == 911 and best(HAND) == 983 == 719 + 264
assert (250 + 31, 250 + 310) == (281, 560) and 356 + 279 == 635 and 564 - 238 == 326 and 400 - 156 == 244 and 354 + 156 == 510 and (10 - 6, 10 - 5, 4 - 1) == (4, 5, 3)
WAYS = ('54 + 99', '348 + 276', '700 − 698')
assert (54 + 99, 348 + 276, 700 - 698) == (153, 624, 2)
LOT = (2, 11, 13)
assert 100 * LOT[0] + 10 * LOT[1] + LOT[2] == 323
assert {(100 * (n + 2) + 10 * (n + 1) + n) - (100 * n + 10 * (n + 1) + n + 2) for n in range(1, 8)} == {198}


def put(s, at, row, n, size, hide=()):
    for place, d in enumerate(digits_of(n)):
        if place not in hide:
            x, y = at(row, place)
            s.text(x, y + size * .24, str(d), size=round(size * .66), bold=True)


def page(s, x, y, a, sign, b, size, lang, answer=None, hide=()):
    """A page without small digits. hide: the places of the lower number that stay empty."""
    at = squares(s, x, y, 4, 3, size)
    put(s, at, 1, a, size)
    put(s, at, 2, b, size, hide)
    px, py = at(2, 3)
    s.text(px, py + (size * .24 if lang == 'en' else -size * .26), sign, size=round(size * .66), bold=True)
    s.line(x + 6, y + 3 * size, x + 4 * size - 3, y + 3 * size, INK, 4)
    if answer is not None:
        put(s, at, 3, answer, size)
    return at


def card(s, x, y, words, w, h, turn=0, size=38):
    s.add(f'<g transform="rotate({turn} {x} {y})">')
    s.rect(x - w / 2 + 3, y - h / 2 + 4, w, h, '#a87f54', r=8, opacity=.5)
    s.rect(x - w / 2, y - h / 2, w, h, '#fffdf7', DARK, 2.4, r=8)
    s.text(x, y + size * .35, words, size=size, bold=True)
    if words in ('6', '9'):
        s.line(x - size * .3, y + size * .52, x + size * .3, y + size * .52, INK, 4)
    s.add('</g>')


def number(s, x, y, i):
    s.dot(x, y, RUST, 18)
    s.text(x, y + 8, str(i), '#ffffff', size=22, bold=True)


TEXT = {
    'en': dict(play='The counting table with six big bundles and two rods, and beside it a page with 602 minus 335', game='Six digit cards laid as 614 and 297, with a line under the 6 and the 9, and a page with their sum 911',
               make='Three steps: three folded sheets, a band round the fold, and the open book with a white, a blue, a red and a yellow column on the right page', slid='A page with 250 and a paper strip 31 that lies too far to the left; the sum says 560',
               lost='A page with 356 + 279 = 635 without small digits', cat='A page with 564 minus 2, a cat, 8 = 326', two='Two pages with 400 minus 156, page A with 354 and page B with 244', ways='Three cards: 54 + 99, 348 + 276 and 700 − 698',
               heap='The counting table: two big bundles, nine bundles and two in front, nine rods and four in front', turn='Oliver holds 3, 2, 1 and Alice holds 1, 2, 3'),
    'vi': dict(play='Bàn đếm có sáu bó to và hai que lẻ, bên cạnh là trang giấy có phép tính 602 trừ 335', game='Sáu thẻ chữ số xếp thành 614 và 297, số 6 và số 9 có gạch chân, bên cạnh là trang giấy ghi tổng 911',
               make='Ba bước: ba tờ giấy gấp đôi, sợi dây quanh nếp gấp, và cuốn sổ mở ra, trang bên phải có cột trắng, cột xanh, cột đỏ, cột vàng', slid='Trang giấy ghi 250, băng giấy 31 nằm lệch sang trái; tổng ghi 560',
               lost='Trang giấy 356 + 279 = 635 không có số nhớ', cat='Trang giấy 564 trừ 2, con mèo, 8 bằng 326', two='Hai trang giấy cùng phép tính 400 trừ 156, trang A ghi 354, trang B ghi 244', ways='Ba tấm thẻ: 54 + 99, 348 + 276 và 700 − 698',
               heap='Bàn đếm: hai bó to, chín bó và hai bó phía trước, chín que và bốn que phía trước', turn='Oliver cầm 3, 2, 1, còn Alice cầm 1, 2, 3'),
}


def draw(lang, t, num):
    # 1: the still picture of the play
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#f7efdc')
    table(s, 14, 34, .58, 6, 0, 2, legs=0)
    page(s, 463, 34, 602, '−', 335, 54, lang)
    s.save('01', lang, t['play'])

    # 2: the game
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#ecd2a8')
    for i, d in enumerate(HAND):
        card(s, 82 + 98 * (i % 3), 90 + 124 * (i // 3), str(d), 84, 108, (-2, 1, 2, 1, -2, 1)[i], 56)
    page(s, 440, 40, 614, '+', 297, 54, lang, 911)
    s.save('02', lang, t['game'])

    # 3: the book to make
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dfe8d8')
    for i in range(3):
        number(s, (40, 262, 452)[i], 36, i + 1)
    for i in range(3):
        y = 190 - 26 * i
        s.path(f'M30 {y + 40} L122 {y} L214 {y + 40} L214 {y + 52} L122 {y + 12} L30 {y + 52} Z', fill='#fffdf7', stroke=DARK, width=2.4)
    s.rect(262, 92, 140, 170, '#fffdf7', DARK, 2.4, r=4)
    for i in (1, 2):
        s.line(402 + 4 * i, 94 + 3 * i, 402 + 4 * i, 262 + 3 * i, DARK, 2)
    s.path('M262 84 Q250 177 262 270 Q276 177 262 84 Z', stroke=RED, width=6, opacity=0)
    for side in (-1, 1):
        for i in (2, 1, 0):
            s.path(f'M567 {92 + 3 * i} Q{567 + side * 50} {78 + 3 * i} {567 + side * (112 + 3 * i)} {88 + 3 * i} V{242 + 3 * i} Q{567 + side * 50} {232 + 3 * i} 567 {246 + 3 * i} Z', fill='#fffdf7', stroke=DARK, width=2)
    for i, fill in enumerate(('#fffdf7', TINT['blue'], TINT['red'], TINT['plain'])):
        for j in range(4):
            s.rect(578 + 24 * i, 100 + 32 * j, 24, 32, fill, '#a9b4bd', 1.3)
    s.line(567, 80, 567, 262, RED, 6)
    s.save('03', lang, t['make'])

    # 4: the strip has slid again
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#ecd2a8')
    at = page(s, 250, 34, 250, '+', 31, 56, lang, 560, hide=(0, 1))
    (x2, y), (x1, _) = at(2, 2), at(2, 1)
    s.rect(x2 - 25, y - 23, 106, 46, CREAM, DARK, 2.4)
    for x, d in ((x2, 3), (x1, 1)):
        s.text(x, y + 14, str(d), size=37, bold=True)
    s.save('04', lang, t['slid'])

    # 5: no small digits
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#ecd2a8')
    page(s, 250, 34, 356, '+', 279, 56, lang, 635)
    s.save('05', lang, t['lost'])

    # 6: the cat
    s = Sheet(700, 310)
    s.rect(0, 0, 700, 310, '#ecd2a8')
    at = page(s, 240, 34, 564, '−', 238, 60, lang, 326, hide=(1,))
    x, y = at(2, 1)
    s.add(euclid_asleep(x, y + 1, .86))
    s.save('06', lang, t['cat'])

    # 7: two pages
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#ecd2a8')
    for x, name, answer in ((90, 'A', 354), (440, 'B', 244)):
        page(s, x, 52, 400, '−', 156, 52, lang, answer)
        s.text(x + 104, 34, name, size=28, bold=True)
    s.save('07', lang, t['two'])

    # 8: which way
    s = Sheet(700, 130)
    s.rect(0, 0, 700, 130, '#ecd2a8')
    for x, words, turn in zip((122, 350, 578), WAYS, (-2, 1, 2), strict=True):
        card(s, x, 64, words, 206, 80, turn, 34)
    s.save('08', lang, t['ways'])

    # 9: trays that are too full
    s = Sheet(700, 430)
    room(s, 150)
    table(s, 46, 20, .87, 2, 9, 9, front=(0, 2, 4), legs=30)
    s.save('09', lang, t['heap'])

    # 10: turned round
    s = Sheet(700, 330)
    room(s, 210)
    s.add(kit.person('oliver', 84, 314, 1.75, 1, 20), kit.person('alice', 616, 314, 1.75, -1, 20))
    for x0, row in ((176, (3, 2, 1)), (396, (1, 2, 3))):
        for i, d in enumerate(row):
            card(s, x0 + 66 * i, 150, str(d), 60, 78, 0, 46)
    s.save('10', lang, t['turn'])


both(draw, TEXT)
