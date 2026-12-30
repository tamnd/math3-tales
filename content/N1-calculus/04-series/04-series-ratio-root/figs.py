"""The seven pictures of N1 4.4, drawn from the wages, the fireworks and the limping bill in sums.py."""
from itertools import pairwise

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import DAYS, PARTS, VOLCANO, limp, part, root

GREEN = '#398d76'
TEXT = {
    'en': dict(
        day='day', cost='cost of the day, coins', bill='the bill', near='the neighbour, 2/3 each time', ratios='ratio to the item before', to='from day n to day n + 1', item='item', coins='coins',
        stone='from stone n to stone n + 1', line='r = 0.9', ratio='ratios', roots='roots', number='number of the item',
        road=[('Ask each item', 'what part of the last?'), ('Limit below 1', 'a neighbour grows'), ('Limit above 1', 'there is no total'),
              ('Limit equal to 1', 'the test is silent'), ('Ratios that jump', 'take the mean factor'), ('Stop in time', 'next item / (1 − r)')],
        titles=['Columns for the days 1 to 8. Column n has n boxes, and each box is half as high as in the column before',
                'Bars for the days 3 to 10 and a line of steps above them that shrinks by one third each time',
                'Dots that fall from 1 towards 1/2, with lines at 1, 2/3 and 1/2',
                'Bars that rise to about 2756 at items 9 and 10 and then fall to nearly 0 at item 30',
                'Dots 1/2, 2/3, 3/4 and so on that rise towards the line at 1 and pass the line at 0.9',
                'Two rows of dots. The upper row jumps between 2 and 1/8, the lower one comes nearer and nearer to 1/2',
                'Six boxes with arrows: ask each item, limit below 1, limit above 1, limit equal to 1, ratios that jump, stop in time']),
    'vi': dict(
        day='ngày', cost='tiền công cả ngày, đồng', bill='hóa đơn', near='hàng xóm, mỗi lần còn 2/3', ratios='tỉ số với khoản trước', to='từ ngày n sang ngày n + 1', item='khoản thứ', coins='đồng',
        stone='từ phiến n sang phiến n + 1', line='r = 0,9', ratio='tỉ số', roots='căn', number='thứ tự của khoản',
        road=[('Hỏi từng khoản', 'bằng mấy phần khoản trước?'), ('Giới hạn dưới 1', 'hàng xóm mọc ra'), ('Giới hạn trên 1', 'không có tổng'),
              ('Giới hạn bằng 1', 'tiêu chuẩn im lặng'), ('Tỉ số nhảy lung tung', 'lấy số nhân trung bình'), ('Dừng đúng lúc', 'khoản kế tiếp / (1 − r)')],
        titles=['Các cột cho ngày 1 đến ngày 8. Cột n có n ô, mỗi ô cao bằng nửa ô của cột trước',
                'Các cột cho ngày 3 đến ngày 10 và một đường bậc thang phía trên, mỗi lần giảm một phần ba',
                'Các chấm giảm từ 1 về 1/2, với các vạch ở mức 1, 2/3 và 1/2',
                'Các cột lên tới khoảng 2756 ở khoản 9 và 10 rồi giảm gần về 0 ở khoản 30',
                'Các chấm 1/2, 2/3, 3/4, ... lên dần tới vạch 1 và vượt qua vạch 0,9',
                'Hai dãy chấm. Dãy trên nhảy giữa 2 và 1/8, dãy dưới càng lúc càng gần 1/2',
                'Sáu ô nối bằng mũi tên: hỏi từng khoản, giới hạn dưới 1, trên 1, bằng 1, tỉ số nhảy, dừng đúng lúc']),
}


def frame(s, x0, y0, right, top, down, side):
    s.line(x0, y0, right, y0, INK, 1.5)
    s.line(x0, y0, x0, top, INK, 1.5)
    s.text((x0 + right) / 2, y0 + 44, down, size=15)
    s.text(20, top - 18, side, at='start', size=15)


def wages(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 80, 270, 72, 400
    for v in (0.25, 0.5):
        s.line(x0, y0 - v * h, x0 + 8 * w + 16, y0 - v * h, PALE, 1)
        s.text(x0 - 10, y0 - v * h + 5, num(v), at='end', size=14)
    frame(s, x0, y0, x0 + 8 * w + 16, 50, t['day'], t['cost'])
    for n in range(1, 9):
        x, each = x0 + 18 + (n - 1) * w, h / 2 ** n
        for j in range(n):
            s.rect(x, y0 - (j + 1) * each, 44, each, BLUE if n % 2 else ORANGE, '#fff' if n > 5 else INK, .6 if n > 5 else 1.2, opacity=.7)
        s.text(x + 22, y0 - n * each - 8, str(DAYS[n - 1]), size=14, bold=True)
        s.text(x + 22, y0 + 20, n, size=14)
    return s


def own(t, num):
    s = Sheet(700, 310)
    x0, y0, w, h = 80, 250, 70, 500
    for v in (0.1, 0.2, 0.3):
        s.line(x0, y0 - v * h, x0 + 8 * w + 10, y0 - v * h, PALE, 1)
        s.text(x0 - 10, y0 - v * h + 5, num(v), at='end', size=14)
    frame(s, x0, y0, x0 + 8 * w + 10, 50, t['day'], t['cost'])
    top = 3 / 8
    for i in range(8):
        v = float(DAYS[i + 2])
        x = x0 + 10 + i * w
        s.rect(x, y0 - top * h, w - 10, top * h, ORANGE, ORANGE, 2, opacity=.18)
        s.rect(x + 9, y0 - v * h, w - 28, v * h, BLUE, INK, 1, opacity=.85)
        s.text(x + 30, y0 + 20, i + 3, size=14)
        top *= 2 / 3
    s.rect(400, 60, 18, 18, BLUE, INK, 1, opacity=.85)
    s.text(426, 75, t['bill'], at='start', size=15)
    s.rect(400, 90, 18, 18, ORANGE, ORANGE, 2, opacity=.18)
    s.text(426, 105, t['near'], at='start', size=15)
    return s


def dots(t, num, values, levels, down):
    s = Sheet(700, 310)
    x0, y0, h = 90, 250, 185
    w = 570 / (len(values) + 1)
    for v, name, colour in levels:
        s.line(x0, y0 - v * h, x0 + 580, y0 - v * h, colour, 2, '' if v == 1 else '7 5')
        s.text(x0 - 10, y0 - v * h + 5, name, colour, 'end', 15, True)
    s.text(x0 - 10, y0 + 5, 0, at='end', size=14)
    frame(s, x0, y0, x0 + 580, 50, down, t['ratios'])
    for n, v in enumerate(values, 1):
        s.dot(x0 + n * w, y0 - v * h, BLUE, 5)
        if len(values) < 15 or n in (1, 5, 10, 15, 20):
            s.text(x0 + n * w, y0 + 20, n, size=14)
    return s


def limit(t, num):
    return dots(t, num, [float(v) for v in PARTS], ((1, '1', INK), (2 / 3, '2/3', ORANGE), (1 / 2, '1/2', GREEN)), t['to'])


def volcano_(t, num):
    s = Sheet(700, 320)
    x0, y0, w, h = 80, 260, 19, .07
    for v in (1000, 2000):
        s.line(x0, y0 - v * h, x0 + 590, y0 - v * h, PALE, 1)
        s.text(x0 - 10, y0 - v * h + 5, num(v, 0).replace('\u202f', ''), at='end', size=14)
    frame(s, x0, y0, x0 + 590, 50, t['item'], t['coins'])
    for n, v in enumerate(VOLCANO, 1):
        s.rect(x0 + n * w - 7, y0 - v * h, 14, v * h, ORANGE if n in (9, 10) else BLUE, opacity=.85)
        if n in (1, 5, 10, 15, 20, 25, 30):
            s.text(x0 + n * w, y0 + 20, n, size=14)
    return s


def creep(t, num):
    return dots(t, num, [n / (n + 1) for n in range(1, 21)], ((1, '1', INK), (.9, t['line'], ORANGE)), t['stone'])


def limping(t, num):
    s = Sheet(700, 350)
    x0, w = 100, 43
    for y0, h, name, values, levels in (
            (140, 50, t['ratio'], [float(part(limp, n)) for n in range(1, 12)], ((2, '2'), (.125, '1/8'))),
            (290, 110, t['roots'], [root(limp, n) for n in range(1, 13)], ((1, '1'), (.5, '1/2')))):
        s.text(20, y0 - 60, name, at='start', size=16, bold=True)
        for v, word in levels:
            s.line(x0, y0 - v * h, x0 + 12.5 * w, y0 - v * h, ORANGE if word == '1/2' else PALE, 1.8, '7 5' if word == '1/2' else '')
            s.text(x0 + 12.5 * w + 8, y0 - v * h + 5, word, at='start', size=15)
        s.line(x0, y0, x0 + 12.5 * w, y0, INK, 1.5)
        points = [(x0 + n * w, y0 - v * h) for n, v in enumerate(values, 1)]
        for a, b in pairwise(points):
            s.line(*a, *b, GREY, 1.2)
        for p in points:
            s.dot(*p, BLUE, 5)
    for n in range(1, 13):
        s.text(x0 + n * w, 310, n, size=14)
    s.text(x0 + 6.2 * w, 336, t['number'], size=15)
    return s


def map_(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((wages, own, limit, volcano_, creep, limping, map_)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
