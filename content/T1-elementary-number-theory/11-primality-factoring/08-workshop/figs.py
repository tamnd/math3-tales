"""The four pictures of the workshop of T1 Chapter 11: folded strips, 91 beans, seven and nine cups, and the remainders of 2 to the power n."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SLIP, VISITORS, prime, strip, walk

TEXT = {
    'en': dict(
        ask='The question 2', fold='folded', last='the end', a='10 · 10 − 3 · 3', b='7 · 13', cups='{} cups, times {}', low='remainder', x='n', prime='prime', comp='composite', one='nobody on 1',
        titles=['Four visitors, 2047, 1729, 577 and 1105, each with a folded strip. Only the last number is to be seen, and it is 1 each time',
                'On the left 91 beans as a square of ten by ten without a corner of three by three, on the right as seven rows of thirteen',
                'Seven cups in a circle, all visited except 0, and nine cups in a circle, where 0, 3 and 6 stay empty',
                'Dots for the odd numbers from 3 to 35. The primes all stand at height 2, the composite numbers higher, and nobody stands at 1']),
    'vi': dict(
        ask='Câu hỏi số 2', fold='đang gấp', last='số cuối', a='10 · 10 − 3 · 3', b='7 · 13', cups='{} cốc, nhân {}', low='số dư', x='n', prime='số nguyên tố', comp='hợp số', one='trên vạch 1 không có ai',
        titles=['Bốn vị khách 2047, 1729, 577 và 1105, mỗi vị một dải giấy đang gấp. Chỉ thấy số cuối cùng, và số nào cũng là 1',
                'Bên trái là 91 hạt đậu xếp hình vuông mười nhân mười khuyết góc ba nhân ba, bên phải là bảy hàng mười ba hạt',
                'Bảy cốc xếp vòng tròn, cốc nào cũng được ghé trừ cốc 0, và chín cốc xếp vòng tròn, các cốc 0, 3 và 6 bị bỏ trống',
                'Các chấm ứng với số lẻ từ 3 đến 35. Các số nguyên tố đều ở độ cao 2, các hợp số ở cao hơn, không số nào ở độ cao 1']),
}


def folded(t, num):
    s = Sheet(700, 300)
    s.text(28, 34, t['ask'], at='start', size=18, bold=True)
    s.text(606, 34, t['last'], size=15)
    for j, n in enumerate(VISITORS):
        y = 50 + 60 * j
        s.rect(28, y, 104, 46, BLUE, INK, 1.6, 8, .22)
        s.text(80, y + 31, n, size=22, bold=True)
        row = strip(n, 2)
        for i in range(len(row)):
            x = 576 - 62 * (len(row) - 1 - i)
            if i == len(row) - 1:
                s.rect(x, y, 60, 46, '#fff', INK, 1.6)
                s.text(x + 30, y + 32, row[i][1], size=22, bold=True)
            else:
                s.rect(x, y + (5 if i % 2 else 0), 62, 41, SAND, INK, 1.2)
                s.text(x + 31, y + 30, '?', colour=GREY, size=18)
    return s


def beans(t, num):
    s = Sheet(700, 270)
    u = 21
    for i in range(10):
        for j in range(10):
            x, y = 40 + u * j, 30 + u * i
            if i >= 7 and j >= 7:
                s.ring(x, y, 7, 7, GREY, 1.2, dash='3 3')
            else:
                s.dot(x, y, ORANGE if i >= 7 else BLUE, 7.5)
    s.arrow(262, 124, 332, 124, INK, 2.5)
    for i in range(7):
        for j in range(13):
            s.dot(372 + u * j + (8 if j > 9 else 0), 62 + u * i, ORANGE if j > 9 else BLUE, 7.5)
    s.text(135, 256, t['a'], size=17, bold=True)
    s.text(502, 256, t['b'], size=17, bold=True)
    return s


def cups(t, num):
    s = Sheet(700, 330)
    for cx, n, k in ((180, 7, 3), (520, 9, 2)):
        r, w = 116, walk(n, k)
        at = [(cx + r * sin(2 * pi * i / n), 150 - r * cos(2 * pi * i / n)) for i in range(n)]
        for a, b in zip(w, w[1:] + w[:1], strict=True):
            (x1, y1), (x2, y2) = at[a], at[b]
            d = ((x2 - x1)**2 + (y2 - y1)**2)**.5
            p, q = (x2 - x1) / d * 21, (y2 - y1) / d * 21
            s.arrow(x1 + p, y1 + q, x2 - p, y2 - q, INK, 1.8, head=9)
        for i, (x, y) in enumerate(at):
            s.dot(x, y, '#fff', 19)
            s.dot(x, y, BLUE if i in w else PALE, 19)
            s.ring(x, y, 19, 19, INK, 1.6, dash='')
            s.text(x, y + 7, i, colour='#fff' if i in w else INK, size=18, bold=True)
        s.text(cx, 316, t['cups'].format(n, k), size=18, bold=True)
    return s


def slip(t, num):
    s = Sheet(700, 330)
    X, Y = lambda n: 70 + (n - 3) * 18.2, lambda r: 282 - 9.2 * r
    s.line(54, Y(0), 668, Y(0), INK, 1.8)
    s.line(54, Y(0), 54, 24, INK, 1.8)
    s.line(54, Y(1), 668, Y(1), ORANGE, 2.2, dash='7 5')
    for r in (10, 20):
        s.line(54, Y(r), 668, Y(r), '#e2ddd0', 1.2)
        s.text(46, Y(r) + 5, r, at='end', size=15)
    s.text(46, Y(1) + 4, 1, at='end', size=15, bold=True)
    s.text(62, 32, t['low'], at='start', size=15)
    for n, r in SLIP:
        s.dot(X(n), Y(r), BLUE if prime(n) else ORANGE, 6.5)
        s.text(X(n), 304, n, size=14)
    s.text(682, 305, t['x'], size=15, italic=True)
    s.dot(190, 60, BLUE, 6.5)
    s.text(204, 65, t['prime'], at='start', size=16)
    s.dot(190, 86, ORANGE, 6.5)
    s.text(204, 91, t['comp'], at='start', size=16)
    s.line(180, 112, 200, 112, ORANGE, 2.2, dash='7 5')
    s.text(208, 117, t['one'], at='start', size=16)
    return s


def draw(lang, t, num):
    for i, make in enumerate((folded, beans, cups, slip)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
