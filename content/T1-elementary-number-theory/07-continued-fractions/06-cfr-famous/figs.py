"""The eight pictures of T1 7.6, drawn from the towers of e and of pi."""
from fractions import Fraction
from math import e

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CARDS, LAW, PI, SHARES, E, floors

GREEN = '#398d76'
TEXT = {
    'en': dict(
        coins='coins after one year', times='payments in a year', guest='the number pi', floor='floor', bet='bet', ends='ends: 355/113', repeats='repeats for ever', goes='goes on: the number pi',
        next='the next floor is', rest='the rest t', pi='pi, a thousand floors', law='the law of chance', more='> 4',
        road=[('The coin', 'a law without repetition'), ('Two cards', 'which floors are certain'), ('The biscuits', 'not 4 but 14'), ('One beginning', 'and three ways'), ('A thousand floors', 'the shares of chance'), ('The map', 'ends, repeats, neither')],
        titles=['Five bars: 2, 2.25, 2.441, 2.613 and 2.715 coins, and above them a line at 2.718',
                'Bars for the floors 1 to 24 of e. Between ones of the same height stand 2, 4, 6, 8, 10, 12, 14 and 16 like stairs',
                'Five rows of boxes with floors, for 3.14, 3.1416, 3.14159, 3.14159265 and the number pi',
                'Boxes with 1, 1, 1, 2, 1, 3, 1 in blue, and then a box with a 4 crossed out and a box with 14',
                'Four boxes 3, 7, 15, 1, and from there three ways: ends, repeats, goes on with 292',
                'A line from 0 to 1. The part from one half to 1 is marked 1, from one third to one half 2, and so on',
                'Bars for the shares of 1, 2, 3, 4 and larger floors of pi, with a dot for the law near the top of each bar',
                'Six steps: the coin, two cards, the biscuits, one beginning, a thousand floors, the map']),
    'vi': dict(
        coins='số tiền sau một năm (đồng)', times='số lần trả lãi trong năm', guest='số pi thật', floor='tầng', bet='cược', ends='dừng: 355/113', repeats='lặp lại mãi', goes='đi tiếp: số pi',
        next='tầng kế tiếp là', rest='phần dư t', pi='số pi, một nghìn tầng', law='luật may rủi', more='> 4',
        road=[('Đồng tiền', 'quy luật không lặp lại'), ('Hai tấm danh thiếp', 'tầng nào chắc chắn'), ('Đĩa bánh quy', 'không phải 4 mà 14'), ('Một đoạn đầu', 'và ba ngả đường'), ('Một nghìn tầng', 'tỉ lệ của may rủi'), ('Tấm bản đồ', 'dừng, lặp, hay không')],
        titles=['Năm thanh: 2; 2,25; 2,441; 2,613 và 2,715 đồng, phía trên là đường kẻ ở mức 2,718',
                'Các thanh cho tầng 1 đến 24 của số e. Xen giữa các số 1 là 2, 4, 6, 8, 10, 12, 14 và 16 như bậc thang',
                'Năm hàng ô ghi các tầng của 3,14; 3,1416; 3,14159; 3,14159265 và của số pi',
                'Các ô xanh ghi 1, 1, 1, 2, 1, 3, 1, rồi một ô số 4 bị gạch và một ô số 14',
                'Bốn ô 3, 7, 15, 1, từ đó có ba ngả: dừng, lặp lại, đi tiếp với 292',
                'Đoạn thẳng từ 0 đến 1. Đoạn từ một phần hai đến 1 ghi số 1, từ một phần ba đến một phần hai ghi số 2, và cứ thế',
                'Các thanh cho tỉ lệ của 1, 2, 3, 4 và các số lớn hơn trong tháp của pi, gần đỉnh mỗi thanh có một chấm chỉ luật',
                'Sáu bước: đồng tiền, hai tấm danh thiếp, đĩa bánh quy, một đoạn đầu, một nghìn tầng, tấm bản đồ']),
}


def coins(t, num):
    s, x0, y0, k = Sheet(700, 310), 60, 250, 74
    s.line(x0, y0, 680, y0, INK, 2)
    s.line(x0, y0 - e * k, 640, y0 - e * k, ORANGE, 2.5, '8 5')
    s.text(650, y0 - e * k + 6, 'e', ORANGE, 'start', size=22, italic=True)
    for i, n in enumerate((1, 2, 4, 12, 365)):
        v, x = (1 + 1 / n)**n, x0 + 24 + 114 * i
        s.rect(x, y0 - v * k, 72, v * k, BLUE, opacity=.55)
        s.text(x + 36, y0 - v * k + 26, num(v, 3 if n > 2 else 2 if n == 2 else 0), bold=True)
        s.text(x + 36, y0 + 24, n)
    s.text(x0, 26, t['coins'], at='start', size=15)
    s.text(680, y0 + 48, t['times'], at='end', size=15)
    return s


def stairs(t, num):
    s, x0, y0, k = Sheet(700, 270), 34, 220, 11
    s.line(20, y0, 690, y0, INK, 2)
    for i, a in enumerate(E[1:25], 1):
        x = x0 + 27 * (i - 1)
        s.rect(x, y0 - a * k, 21, a * k, ORANGE if a > 1 else BLUE, opacity=.85)
        s.text(x + 10.5, y0 - a * k - 8, a, ORANGE if a > 1 else BLUE, size=15, bold=a > 1)
        if i % 3 == 1:
            s.path(f'M{x} {y0 + 8}v7h75v-7', stroke=GREY, width=1.5)
            s.text(x + 37.5, y0 + 34, (i + 2) // 3, GREY, size=15)
    return s


def cards(t, num):
    s = Sheet(700, 280)
    rows = [(c.replace('.', num(.5)[1]), floors(Fraction(c))) for c in CARDS] + [(t['guest'], PI[:10])]
    for r, (label, tower) in enumerate(rows):
        y = 16 + 52 * r
        s.text(150, y + 25, label, at='end', bold=r == 4)
        for i, a in enumerate(tower):
            right = tower[:i + 1] == PI[:i + 1]
            s.cell(166 + 44 * i, y, 40, 36, a, BLUE if right else ORANGE, .2 if right else .45, bold=True)
    s.text(166 + 44 * 10 + 10, 16 + 208 + 25, '...', at='start')
    return s


def biscuits(t, num):
    s = Sheet(700, 200)
    for i, a in enumerate(PI[5:12]):
        s.cell(74 + 58 * i, 70, 50, 54, a, BLUE, .2, bold=True)
        s.text(99 + 58 * i, 148, 5 + i, GREY, size=15)
    x = 74 + 58 * 7 + 20
    s.cell(x, 20, 54, 54, '', GREY, .12)
    s.line(x + 4, 70, x + 50, 24, ORANGE, 2)
    s.line(x + 4, 24, x + 50, 70, ORANGE, 2)
    s.dot(x + 27, 47, '#f3f3f3', 15)
    s.text(x + 27, 54, 4, INK, size=22, bold=True)
    s.text(x + 66, 54, t['bet'], GREY, 'start', size=15)
    s.cell(x, 92, 54, 54, PI[12], ORANGE, .5, bold=True)
    s.text(x + 27, 170, 12, GREY, size=15)
    s.text(20, 148, t['floor'], GREY, 'start', size=15)
    return s


def ways(t, num):
    s = Sheet(700, 260)
    for i, a in enumerate((3, 7, 15, 1)):
        s.cell(24 + 58 * i, 98, 50, 50, a, BLUE, .2, bold=True)
    for y, colour, words, boxes in ((40, GREY, t['ends'], ()), (123, GREEN, t['repeats'], (3, 7, 15, 1)), (206, ORANGE, t['goes'], (292, 1, 1, 1))):
        s.arrow(260, 123, 318, y, colour, 2.5)
        if boxes:
            for i, a in enumerate(boxes):
                s.cell(326 + 50 * i, y - 20, 44, 40, a, colour, .3, bold=True)
            s.text(532, y + 6, '...', colour, 'start', bold=True)
            s.text(326, y + 40, words, colour, 'start', size=15, bold=True)
        else:
            s.line(328, y - 20, 328, y + 20, INK, 5)
            s.text(344, y + 6, words, INK, 'start', size=15, bold=True)
    return s


def target(t, num):
    s, x0, k, y = Sheet(700, 165), 40, 620, 56
    colours = [BLUE, ORANGE, GREEN, '#9670b5', '#b58b45']
    for n in range(1, 40):
        a, b = 1 / (n + 1), 1 / n
        s.rect(x0 + a * k, y, (b - a) * k, 58, colours[(n - 1) % 5], opacity=.45)
        if n < 6:
            s.text(x0 + (a + b) / 2 * k, y + 36, n, bold=True, size=20 if n < 4 else 16)
    s.rect(x0, y, k / 40, 58, GREY, opacity=.4)
    s.line(x0, y + 58, x0 + k, y + 58, INK, 2)
    for v, label in ((0, '0'), (1 / 4, '1/4'), (1 / 3, '1/3'), (1 / 2, '1/2'), (1, '1')):
        s.line(x0 + v * k, y + 58, x0 + v * k, y + 67, INK, 1.6)
        s.text(x0 + v * k, y + 86, label, size=15)
    s.text(x0 + .75 * k, y - 16, t['next'] + ' 1', BLUE, bold=True)
    s.text(x0 + .75 * k, y + 86, t['rest'], size=15)
    return s


def shares(t, num):
    s, x0, y0, k = Sheet(700, 300), 60, 250, 470
    for v in (.1, .2, .3, .4):
        s.line(x0, y0 - v * k, 690, y0 - v * k, '#e2ded5', 1)
        s.text(x0 - 8, y0 - v * k + 5, f'{round(100 * v)}%', at='end', size=14)
    s.line(x0, y0, 690, y0, INK, 2)
    for i, (share, law) in enumerate(zip(SHARES, LAW, strict=True)):
        x = x0 + 30 + 122 * i
        s.rect(x, y0 - share * k, 70, share * k, BLUE, opacity=.5)
        s.dot(x + 35, y0 - law * k, ORANGE, 7)
        s.text(x + 35, y0 + 24, i + 1 if i < 4 else t['more'], bold=True)
    s.rect(380, 36, 22, 16, BLUE, opacity=.5)
    s.text(410, 50, t['pi'], at='start', size=15)
    s.dot(391, 76, ORANGE, 7)
    s.text(410, 81, t['law'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((coins, stairs, cards, biscuits, ways, target, shares, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
