"""The 7 pictures of tale 9.6: the last rows, the table with 15 boxes, seven numbers by sevens, 233, the table with 24 boxes, small clocks, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from postoffice import BLUE, BRASS, GREY, INK, ORANGE, SAND, SOFT, chart, clock, place
from sheet import Sheet, both
from sums import BEDS, TROOP, fits

TEXT = {
    'en': dict(
        titles=['What the lantern shows', 'Fifteen numbers in fifteen boxes', 'Seven numbers by sevens', 'The number 233 and the troop', 'Rows of four and of six', 'One large clock and three small ones',
                'What lies on what in tale 9.6'],
        rows='rows of {}', dark='dark: ? full rows', last='last row: {}', by='remainder by {}', part=['2 · 70 = 140', '3 · 21 = 63', '2 · 15 = 30'], away='take away 105', left='23', empty='grey: empty',
        big='105 hours', small='{} hours', number='number', leaves='by sevens',
        boxes=[('No box gets two', '15 would divide the difference'), ('Each box is full', 'as many boxes as numbers'), ('Last rows fix the number', 'below 3 · 5 · 7'), ('Fours and sixes', 'a common divisor spoils it'),
               ('Small clocks', 'they replace a large one')]),
    'vi': dict(
        titles=['Ngọn đèn soi thấy gì', 'Mười lăm số trong mười lăm ô', 'Bảy số chia cho 7', 'Số 233 và đội lính', 'Hàng bốn và hàng sáu', 'Một đồng hồ lớn và ba đồng hồ nhỏ', 'Điều gì dựa vào điều gì trong truyện 9.6'],
        rows='xếp hàng {}', dark='tối: ? hàng đủ', last='hàng cuối: {}', by='số dư khi chia cho {}', part=['2 · 70 = 140', '3 · 21 = 63', '2 · 15 = 30'], away='bớt 105', left='23', empty='xám: trống',
        big='105 giờ', small='{} giờ', number='số', leaves='chia 7 dư',
        boxes=[('Không ô nào hai số', 'hiệu sẽ là bội của 15'), ('Ô nào cũng đầy', 'số ô bằng số các số'), ('Hàng cuối cho biết số', 'khi nhỏ hơn 3 · 5 · 7'), ('Hàng bốn, hàng sáu', 'ước chung làm hỏng việc'),
               ('Đồng hồ nhỏ', 'thay cho đồng hồ lớn')]),
}


def guard(s, x, y, colour=BLUE):
    """A guard from above the shoulders: a cap and a coat. (x, y) is the middle of the feet."""
    s.path(f'M{x - 9} {y}V{y - 16}Q{x} {y - 26} {x + 9} {y - 16}V{y}Z', colour, INK, 1.2)
    s.dot(x, y - 28, SAND, 6.5)
    s.ring(x, y - 28, 6.5, 6.5, INK, 1.2, None)
    s.path(f'M{x - 7} {y - 30}V{y - 41}H{x + 7}V{y - 30}Z', INK, INK, 1)


def lantern(t, num):
    s = Sheet(700, 230)
    for x, n in ((20, 3), (222, 5), (450, 7)):
        wide = 30 * n + 34
        s.rect(x, 40, max(wide, 168), 72, '#333', INK, 1.5, 4)
        middle = x + max(wide, 168) / 2
        s.text(middle, 28, t['rows'].format(n), size=17, bold=True)
        s.text(middle, 82, t['dark'], '#fff', size=16)
        s.rect(x, 118, max(wide, 168), 66, '#fff3c9', INK, 1.5, 4)
        for k in range(n):
            gx = middle - 15 * (n - 1) + 30 * k
            if k < TROOP % n:
                guard(s, gx, 176)
            else:
                s.ring(gx, 170, 9, 5, GREY, 1.5, '3 3')
        s.text(middle, 212, t['last'].format(TROOP % n), size=17, bold=True)
    return s


def table(s, x, y, m, n, t, limit, wide=70, high=44):
    """m lines and n columns with the numbers below the limit in the box of their remainders."""
    s.text(x + wide * n / 2, y - 32, t['by'].format(n), size=16, bold=True)
    s.text(x - 34, y + high * m / 2 + 5, t['by'].format(m), at='end', size=16, bold=True)
    for b in range(n):
        s.text(x + wide * (b + .5), y - 8, b, SOFT, size=16)
    for a in range(m):
        s.text(x - 14, y + high * (a + .5) + 6, a, SOFT, size=16)
        for b in range(n):
            inside = fits([(m, a), (n, b)], limit)
            s.rect(x + wide * b, y + high * a, wide, high, '#fff' if inside else GREY, INK, 1.2, opacity=1 if inside else .45)
            s.text(x + wide * (b + .5), y + high * (a + .5) + 6, ', '.join(map(str, inside)), size=18 if len(inside) < 2 else 17, bold=True)


def fifteen(t, num):
    s = Sheet(700, 214)
    table(s, 250, 62, 3, 5, t, 15)
    s.rect(250 + 70 * 3, 62 + 44 * 2, 70, 44, 'none', ORANGE, 4)
    return s


def third(t, num):
    s = Sheet(700, 150)
    s.text(112, 56, t['number'], at='end', size=17, bold=True)
    s.text(112, 114, t['leaves'], at='end', size=17, bold=True)
    for k, x in enumerate(fits([(3, 2), (5, 3)], BEDS)):
        good = x == TROOP
        for y, v in ((30, x), (88, x % 7)):
            s.rect(126 + 80 * k, y, 74, 40, ORANGE if good else SAND, INK, 2.5 if good else 1.2, 4, .55 if good else 1)
            s.text(163 + 80 * k, y + 27, v, size=19, bold=good)
    return s


def built(t, num):
    s, x0, u = Sheet(700, 190), 26, 2.78
    x = x0
    for n, words, colour, deep in ((140, t['part'][0], BLUE, .3), (63, t['part'][1], ORANGE, .4), (30, t['part'][2], BLUE, .6)):
        s.rect(x, 48, n * u, 42, colour, INK, 1.5, opacity=deep)
        s.text(x + n * u / 2 + (8 if n == 30 else 0), 36, words, size=16)
        x += n * u
    x = x0
    for n, words, colour in ((TROOP, t['left'], ORANGE), (BEDS, t['away'], None), (BEDS, t['away'], None)):
        s.rect(x, 116, n * u, 42, colour or '#fff', INK, 1.5, opacity=.55 if colour else 1)
        if not colour:
            s.line(x + 4, 154, x + n * u - 4, 120, GREY, 1.5)
            s.rect(x + n * u / 2 - 62, 125, 124, 24, '#fff')
        s.text(x + n * u / 2, 143, words, size=17, bold=bool(colour))
        x += n * u
    s.text(x0 + 233 * u / 2, 182, '233 = 23 + 105 + 105', size=16)
    return s


def twentyfour(t, num):
    s = Sheet(700, 262)
    table(s, 236, 62, 4, 6, t, 24, 72, 42)
    s.rect(236 + 72 * 2, 62 + 42, 72, 42, 'none', ORANGE, 4)
    s.text(452, 254, t['empty'], SOFT, size=15)
    return s


def small(t, num):
    s = Sheet(700, 268)
    s.ring(150, 122, 104, 104, BRASS, 5, None)
    for k in range(BEDS):
        (x1, y1), (x2, y2) = place(150, 122, 100, BEDS, k), place(150, 122, 86 if k % 5 == 0 else 93, BEDS, k)
        s.line(x1, y1, x2, y2, INK, 1)
    x, y = place(150, 122, 60, BEDS, TROOP)
    s.arrow(150, 122, x, y, INK, 4, head=12)
    s.dot(150, 122, INK, 6)
    x, y = place(150, 122, 74, BEDS, TROOP)
    s.text(x, y + 7, TROOP, ORANGE, size=18, bold=True)
    s.text(150, 256, t['big'], size=17, bold=True)
    s.text(292, 132, '=', size=34, bold=True)
    for cx, n in ((378, 3), (502, 5), (626, 7)):
        clock(s, cx, 122, 56, n, None, (TROOP % n,), size=16)
        x, y = place(cx, 122, 19, n, TROOP % n)
        s.arrow(cx, 122, x, y, INK, 3, head=9)
        s.text(cx, 208, t['small'].format(n), size=17, bold=True)
    return s


def chain(t, num):
    s = Sheet(700, 276)
    spots = {'two': (240, 12), 'full': (240, 108), 'fix': (12, 204), 'spoil': (470, 12), 'clocks': (240, 204)}
    colour = {'two': BLUE, 'fix': ORANGE, 'clocks': ORANGE}
    chart(s, {k: (*spots[k], *box, colour.get(k)) for k, box in zip(spots, t['boxes'], strict=True)},
          [('two', 'full'), ('full', 'fix'), ('full', 'clocks'), ('spoil', 'two', 'side')], w=215)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((lantern, fifteen, third, built, twentyfour, small, chain), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
