"""The pictures of tale 3.4: twenty throws, the bars of step 10, the factors, two products, a hundred tosses, exactly half and nearly half."""
from math import comb

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import MANY, STEP, TALLY

TEXT = {
    'en': dict(
        titles=['Twenty throws of ten coins, sorted by the number of heads', 'The numbers of step 10 as bars', 'The factors from stone to stone on step 10',
                'Two products that fit into each other', 'The chances for a hundred tosses, from 30 to 70 heads', 'The chance of exactly half heads and of 40 to 60 per cent heads for 10, 100 and 1000 tosses'],
        heads='number of heads', ways='252 of 1024', first='first product', second='second product', left='left over', larger='factor larger than 1', smaller='factor smaller than 1',
        fifty='exactly 50: about 8 of 100', wide='45 to 55: about 73 of 100',
        tosses='tosses', half='exactly half', near='from 40% to 60%', over='more than 0.999'),
    'vi': dict(
        titles=['Hai mươi lượt tung mười đồng xu, xếp theo số mặt ngửa', 'Các số của bậc 10 vẽ thành cột', 'Các thừa số từ viên đá này sang viên đá kế tiếp ở bậc 10',
                'Hai tích xen kẽ vào nhau', 'Xác suất khi tung một trăm lần, từ 30 đến 70 mặt ngửa', 'Xác suất ra đúng một nửa và từ 40 đến 60 phần trăm mặt ngửa khi tung 10, 100 và 1000 lần'],
        heads='số mặt ngửa', ways='252 trong 1024', first='tích thứ nhất', second='tích thứ hai', left='còn lại', larger='thừa số lớn hơn 1', smaller='thừa số nhỏ hơn 1',
        fifty='đúng 50: khoảng 8 trong 100', wide='từ 45 đến 55: khoảng 73 trong 100',
        tosses='lần tung', half='đúng một nửa', near='từ 40% đến 60%', over='hơn 0,999'),
}


def tally(t, num):
    s = Sheet(700, 208)
    for k in range(11):
        x = 80 + 54 * k
        for j in range(TALLY[k]):
            s.dot(x, 134 - 25 * j, ORANGE if k == 5 else BLUE, 10)
        s.text(x, 170, k, bold=k == 5)
    s.line(50, 150, 650, 150, INK, 2)
    s.text(350, 197, t['heads'], size=15)
    return s


def bars(t, num):
    s = Sheet(700, 318)
    for k, a in enumerate(STEP):
        x, h = 50 + 56 * k, a * .85
        s.rect(x, 262 - h, 44, h, ORANGE if k == 5 else BLUE, r=2, opacity=1 if k == 5 else .55)
        s.text(x + 22, 262 - h - 8, a, bold=k == 5, size=15)
        s.text(x + 22, 284, k, bold=k == 5)
    s.line(40, 262, 670, 262, INK, 2)
    s.text(350, 309, t['heads'], size=15)
    return s


def factors(t, num):
    s = Sheet(700, 200)
    for k, a in enumerate(STEP):
        x = 44 + 61 * k
        s.rect(x - 24, 104, 48, 34, ORANGE if k == 5 else SAND, ORANGE if k == 5 else GREY, r=6)
        s.text(x, 127, a, '#fff' if k == 5 else INK, bold=k == 5)
        if k < 10:
            up = 10 - k > k + 1
            m, c = x + 30.5, BLUE if up else GREY
            s.arrow(x + 6, 98, x + 55, 98, c, 2, head=7)
            s.text(m, 60, 10 - k, c if up else INK, size=15, bold=up)
            s.line(m - 10, 66, m + 10, 66, INK, 1.5)
            s.text(m, 82, k + 1, c if up else INK, size=15, bold=up)
    s.text(172, 30, t['larger'], BLUE, size=15, bold=True)
    s.text(500, 30, t['smaller'], INK, size=15, bold=True)
    s.line(44 + 305, 14, 44 + 305, 92, GREY, 1.5, '5 5')
    s.text(350, 172, t['heads'] + ': 0, 1, 2, ..., 10', size=15)
    return s


def products(t, num):
    s = Sheet(700, 230)
    s.text(20, 66, t['first'], at='start', size=15)
    s.text(20, 166, t['second'], at='start', size=15)
    for i in range(5):
        for x, y, a, c in ((180 + 88 * i, 60, 2 * i + 1, BLUE), (224 + 88 * i, 160, 2 * i + 2, ORANGE)):
            s.rect(x - 20, y - 32, 40, 62, c, r=6, opacity=.14)
            for v, dy in ((a, -10), (a + 1, 20)):
                last = v in (1, 11)
                s.text(x, y + dy, v, INK, bold=last, size=17)
                if not last:
                    s.line(x - 11, y + dy + 1, x + 11, y + dy - 12, ORANGE, 2)
            s.line(x - 13, y - 3, x + 13, y - 3, INK, 1.5)
        x = 180 + 88 * i
        s.line(x + 14, 84, x + 34, 136, GREY, 1.5, '4 4')
        if i:
            s.line(x - 14, 84, x - 32, 136, GREY, 1.5, '4 4')
    s.arrow(596, 110, 626, 110, GREY, 2)
    s.text(655, 100, 1, bold=True, size=20)
    s.line(638, 108, 672, 108, INK, 2)
    s.text(655, 130, 11, bold=True, size=20)
    s.text(655, 156, t['left'], size=15)
    return s


def hundred(t, num):
    s = Sheet(740, 292)
    for v in (2, 4, 6, 8):
        s.line(14, 246 - v * 25, 686, 246 - v * 25, '#d5d2cb', 1)
        s.text(692, 251 - v * 25, num(v / 100), at='start', size=14)
    for k in range(30, 71):
        x, h = 20 + 16 * (k - 30), comb(100, k) / 2 ** 100 * 2500
        near = 45 <= k <= 55
        s.rect(x, 246 - h, 13, h, ORANGE if k == 50 else BLUE, r=1, opacity=1 if k == 50 else .6 if near else .22)
        if k % 5 == 0:
            s.text(x + 6.5, 266, k, size=15, bold=k == 50)
    s.line(14, 246, 686, 246, INK, 2)
    s.text(24, 24, t['fifty'], ORANGE, at='start', size=15, bold=True)
    s.arrow(250, 20, 341, 42, ORANGE, 2)
    for y, words in zip((68, 87), t['wide'].split(': '), strict=True):
        s.text(24, y, words, BLUE, at='start', size=15, bold=True)
    s.text(350, 287, t['heads'], size=15)
    return s


def nearly(t, num):
    s = Sheet(700, 272)
    for i, (n, (half, near)) in enumerate(MANY.items()):
        y = 40 + 78 * i
        s.text(110, y + 24, f"{n} {t['tosses']}", at='end', bold=True)
        for dy, v, c, words in ((0, half, ORANGE, num(half, 3)), (28, near, BLUE, t['over'] if near > .999 else num(near, 3))):
            s.rect(126, y + dy - 6, 430 * v, 22, c, r=2, opacity=.75)
            s.text(134 + 430 * v, y + dy + 11, words, at='start', size=15)
    s.line(126, 30, 126, 248, INK, 2)
    for x, c, words in ((250, ORANGE, t['half']), (420, BLUE, t['near'])):
        s.rect(x, 6, 18, 18, c, r=3, opacity=.75)
        s.text(x + 26, 21, words, at='start', size=15)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((tally, bars, factors, products, hundred, nearly), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
