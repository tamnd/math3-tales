"""The six pictures of F1 10.4, drawn from the numbers of the tale."""
import runpy
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROOMS, before, hundred, key, pair

H = runpy.run_path(str(Path(__file__).parent.with_name('01-same-size') / 'hotel.py'))
box, sheets, WOOD, DARK = H['box'], H['sheets'], H['WOOD'], H['DARK']

TEXT = {
    'en': dict(
        old='old room', house='house', room='room', row='row', three='three numbers', two='two numbers', one='one number', there='times', less='less one',
        a=('Doubling', 'one new crowd'), b=('Last two digits', 'a hundred lists'), c=('Slanting walk', 'pairs of numbers'), d=('A list for each number', 'if each list is given'),
        e=('Three, four, ...', 'a pair again and again'), f=('Primes', 'one product for each number'), g=('All finite rows', 'and all texts'), h=('One list of all', 'countable'),
        titles=['A door with the number 4207. The part 42 is marked as old room, the part 07 as house',
                'A table of the rooms 0 to 499, a hundred in a row. The rooms 7, 107, 207, 307 and 407 stand one below the other',
                'A grid with a row for each house and a column for each old room, and a slanting walk over it',
                'The numbers 1, 2, 3 become 8 and 3, and then 69, with arrows in both directions',
                'Three columns of prime factors for 600: three times 2, once 3, twice 5, and below them the row 2, 0, 1',
                'Boxes: the walk carries the lists and the rows of three, the primes carry all finite rows, and all lead to one list']),
    'vi': dict(
        old='phòng cũ', house='nhà', room='phòng', row='bộ số', three='ba số', two='hai số', one='một số', there='số lần', less='bớt một',
        a=('Nhân đôi', 'một đám đông mới'), b=('Hai chữ số cuối', 'một trăm danh sách'), c=('Lối đi chéo', 'các cặp số'), d=('Mỗi số một danh sách', 'nếu đã có sẵn danh sách'),
        e=('Bộ ba, bộ bốn, ...', 'ghép cặp nhiều lần'), f=('Số nguyên tố', 'mỗi số có một tích duy nhất'), g=('Mọi bộ hữu hạn', 'và mọi văn bản'), h=('Một danh sách chung', 'đếm được'),
        titles=['Cánh cửa mang số 4207. Phần 42 ghi là phòng cũ, phần 07 ghi là nhà',
                'Bảng các phòng từ 0 đến 499, mỗi hàng một trăm phòng. Các phòng 7, 107, 207, 307 và 407 nằm thẳng một cột',
                'Bảng ô vuông, mỗi nhà một hàng, mỗi phòng cũ một cột, có lối đi chéo chạy qua',
                'Các số 1, 2, 3 thành 8 và 3, rồi thành 69, với mũi tên theo cả hai chiều',
                'Ba cột thừa số nguyên tố của 600: ba lần số 2, một lần số 3, hai lần số 5, bên dưới là bộ 2, 0, 1',
                'Các ô: lối đi chéo đỡ các danh sách và các bộ ba, số nguyên tố đỡ mọi bộ hữu hạn, tất cả dẫn tới một danh sách']),
}


def digits(t, num):
    s = Sheet(700, 270)
    s.rect(270, 20, 160, 230, WOOD, DARK, 2.5, r=5)
    s.dot(412, 150, DARK, 6)
    front, tail = f'{hundred(7, 42)}'[:2], f'{hundred(7, 42)}'[2:]
    s.rect(290, 50, 58, 54, '#fff', BLUE, 2.5, r=4)
    s.rect(352, 50, 58, 54, '#fff', ORANGE, 2.5, r=4)
    s.text(319, 88, front, size=32, bold=True)
    s.text(381, 88, tail, size=32, bold=True)
    s.arrow(284, 77, 200, 77, BLUE, 2.5)
    s.arrow(416, 77, 500, 77, ORANGE, 2.5)
    s.text(190, 83, f"{t['old']} 42", at='end', bold=True)
    s.text(510, 83, f"{t['house']} 7", at='start', bold=True)
    s.add(kit.cat(230, 248, .8))
    s.line(120, 250, 580, 250, DARK, 2)
    return s


def columns(t, num):
    s = Sheet(700, 300)
    heads = ['0', '1', '. . .', '7', '. . .', '99']
    x0, w, h = 130, 90, 40
    s.text(x0 + 3 * w, 22, t['house'], bold=True)
    s.text(110, 48, t['old'], at='end', size=15, bold=True)
    for i, k in enumerate(heads):
        s.text(x0 + (i + .5) * w, 48, k, bold=True, colour=ORANGE if k == '7' else INK)
    for n in range(5):
        y = 60 + n * h
        s.text(110, y + 26, n, at='end', bold=True)
        for i, k in enumerate(heads):
            seven = k == '7'
            s.rect(x0 + i * w, y, w, h, '#fdeedd' if seven else SAND if i % 2 else '#fff', ORANGE if seven else DARK, 2.4 if seven else 1)
            s.text(x0 + (i + .5) * w, y + 26, hundred(int(k), n) if k.isdigit() else '. . .', bold=seven)
    s.text(x0 + 3.5 * w, 282, '. . .', bold=True)
    s.text(x0 + .5 * w, 282, '. . .', bold=True)
    return s


def slant(t, num):
    s = Sheet(700, 400)
    k, x0, y0 = 72, 170, 62

    def at(house, n):
        return x0 + (n + .5) * k * 1.15, y0 + (house + .5) * k * .92

    s.text(at(0, 2)[0], 22, t['old'], bold=True)
    s.text(100, at(2, 0)[1] + 5, t['house'], at='end', bold=True)
    for i in range(5):
        s.text(at(0, i)[0], 48, i, bold=True)
        s.text(140, at(i, 0)[1] + 5, i, bold=True)
    for d in range(5):
        if d:
            s.arrow(*at(d, 0), at(0, d)[0] - 14, at(0, d)[1] + 12, BLUE, 4)
        if d < 4:
            s.line(*at(0, d), *at(d + 1, 0), ORANGE, 1.4, '5 5')
    for house in range(5):
        for n in range(5):
            x, y = at(house, n)
            on = house + n < 5
            s.dot(x, y, '#fff', 19)
            s.ring(x, y, 19, colour=BLUE if on else PALE, width=2, dash='')
            s.text(x, y + 5, ROOMS[house][n], INK if on else GREY, size=15, bold=on)
    s.add(kit.cat(640, 380, .8))
    return s


def nested(t, num):
    s = Sheet(700, 185)
    a = pair(1, 2)
    b = pair(a, 3)
    if (a, b, before(11)) != (8, 69, 66):
        raise ValueError(a, b)

    def tag(x, y, words, colour):
        s.rect(x - 32, y - 24, 64, 48, '#fff', colour, 2.4, r=6)
        s.text(x, y + 8, words, size=22, bold=True)

    for x, n in ((70, 1), (150, 2), (230, 3)):
        tag(x, 90, n, BLUE if n < 3 else GREY)
    s.path('M70 122v14h80v-14', stroke=BLUE, width=2)
    for x, n, c in ((370, a, BLUE), (450, 3, GREY)):
        tag(x, 90, n, c)
    s.path('M370 122v14h80v-14', stroke=ORANGE, width=2)
    tag(620, 90, b, ORANGE)
    for x in (272, 492):
        s.arrow(x, 80, x + 54 + (36 if x > 400 else 0), 80, INK, 2.5)
        s.arrow(x + 54 + (36 if x > 400 else 0), 104, x, 104, GREY, 2, '5 4')
    s.text(110, 160, '3 · 4 / 2 + 2 = 8', size=15)
    s.text(410, 160, '11 · 12 / 2 + 3 = 69', size=15)
    for x, w in ((150, t['three']), (410, t['two']), (620, t['one'])):
        s.text(x, 46, w, bold=True)
    return s


def factors(t, num):
    s = Sheet(700, 330)
    row = (2, 0, 1)
    s.text(60, 60, key(row), at='start', size=30, bold=True)
    s.text(148, 58, '=', size=24)
    for i, (p, a) in enumerate(zip((2, 3, 5), row, strict=True)):
        x = 250 + i * 140
        for j in range(a + 1):
            top = j == a
            s.rect(x - 34, 150 - j * 46, 68, 42, '#fdeedd' if top else '#dfeaf6', ORANGE if top else BLUE, 2, r=4)
            s.text(x, 178 - j * 46, p, size=20, bold=True)
        s.text(x, 228, a + 1, size=18, bold=True)
        s.text(x, 304, a, size=22, bold=True, colour=BLUE)
        s.arrow(x, 238, x, 280, GREY, 2)
    s.text(190, 228, t['there'], at='end', size=15)
    s.text(190, 264, t['less'], at='end', size=15, colour=ORANGE)
    s.text(190, 304, t['row'], at='end', size=16, bold=True)
    s.text(620, 304, 'C A B', size=18, bold=True)
    s.text(320, 180, '·', size=24)
    s.text(460, 180, '·', size=24)
    return s


def rests(t, num):
    s = Sheet(700, 350)
    s.arrow(170, 260, 130, 214, GREY, 2)
    s.arrow(250, 260, 330, 214, GREY, 2)
    s.arrow(574, 260, 574, 214, GREY, 2)
    s.arrow(130, 142, 270, 92, GREY, 2)
    s.arrow(350, 142, 350, 92, GREY, 2)
    s.arrow(574, 142, 430, 92, GREY, 2)
    s.arrow(196, 52, 236, 52, GREY, 2)
    box(s, 100, 262, 230, 68, *t['c'], fill='#fdeedd', stroke=ORANGE)
    box(s, 460, 262, 230, 68, *t['f'], fill='#fdeedd', stroke=ORANGE)
    box(s, 10, 144, 214, 68, *t['d'])
    box(s, 244, 144, 200, 68, *t['e'])
    box(s, 464, 144, 226, 68, *t['g'])
    box(s, 240, 20, 220, 68, *t['h'], fill='#dfeaf6', stroke=BLUE)
    box(s, 10, 20, 184, 68, *t['b'], fill='#fff')
    return s


both(lambda lang, t, num: sheets((digits, columns, slant, nested, factors, rests), t, num, lang), TEXT)
