"""The pictures of P1 13.6: six rounds, the mean with its band, 100 intervals, pairs of twins, garden nights and bowls, three ways, the road."""
from itertools import accumulate
from math import log10, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CORRECTED, DRUNK, EXACT, PACKETS, SLOPE, TRIPLES, TWINS, paths, report

TRUE = float(EXACT)
TEXT = {
    'en': dict(
        round='round', nights=['1st night', '2nd night', '3rd night'], milk='milk', drunk='drunk', full='full', rounds='rounds', packet='packet', both='both miss',
        garden='garden nights', share='bowls drunk', twins='twins', loose='two independent tigers', of='of 1000', ways=['10 000 plain rounds', '5000 pairs of twins', '10 000 corrected rounds'],
        titles=['Six rows with three fields each. The fields that belong to the garden are orange. The milk is drunk in rounds 1, 2, 5 and 6',
                'The mean jumps at the beginning and becomes quieter, and the band around it becomes narrow',
                'One hundred short lines below each other. Ninety-eight of the intervals cross the line at 11/15 and two do not',
                'Two squares of 1000 small fields. On the left 22 are dark, on the right 71',
                'Dots at 0 garden nights and 0 bowls, and at 1, 2 and 3 garden nights and 1 bowl, with a line that climbs by 0.36 for each night',
                'Three intervals one below the other. Each contains 11/15, and the lowest is the narrowest',
                'The road of the tale in six steps'],
        road=[('A round', 'drunk 1, full 0'), ('The mean', 'nearer and nearer'), ('Give or take', '1.96 usual deviations'),
              ('The fence', 'true in 95 of 100'), ('Twins', 'luck cancels'), ('Companion', 'corrects the mean')]),
    'vi': dict(
        round='lượt', nights=['đêm 1', 'đêm 2', 'đêm 3'], milk='bát sữa', drunk='uống hết', full='còn nguyên', rounds='số lượt', packet='gói', both='cùng lỡ',
        garden='số đêm ở khu vườn', share='số bát bị uống', twins='song sinh', loose='hai con cọp độc lập', of='trong 1000',
        ways=['10 000 lượt thường', '5000 cặp song sinh', '10 000 lượt đã chỉnh'],
        titles=['Sáu hàng, mỗi hàng ba ô. Ô thuộc về khu vườn có màu cam. Sữa bị uống hết ở các lượt 1, 2, 5 và 6',
                'Trung bình nhảy lên xuống lúc đầu rồi yên dần, còn dải màu bao quanh thì hẹp lại',
                'Một trăm đoạn thẳng ngắn. Chín mươi tám khoảng cắt đường thẳng ở 11/15, hai khoảng thì không',
                'Hai hình vuông, mỗi hình 1000 ô nhỏ. Bên trái có 22 ô đậm, bên phải có 71 ô đậm',
                'Các chấm ở 0 đêm và 0 bát, và ở 1, 2, 3 đêm và 1 bát, cùng một đường thẳng đi lên 0,36 cho mỗi đêm',
                'Ba khoảng xếp từ trên xuống. Khoảng nào cũng chứa 11/15, khoảng dưới cùng hẹp nhất',
                'Con đường của truyện qua sáu bước'],
        road=[('Một lượt', 'uống là 1, còn là 0'), ('Trung bình', 'mỗi lúc một gần'), ('Xê dịch', '1,96 độ lệch thường gặp'),
              ('Hàng rào', 'đúng 95 trên 100'), ('Song sinh', 'may rủi triệt tiêu'), ('Bạn đồng hành', 'chỉnh lại trung bình')]),
}


def six(t, num):
    s = Sheet(700, 372)
    for k, name in enumerate(t['nights']):
        s.text(205 + 130 * k, 24, name, size=15)
    s.text(580, 24, t['milk'], size=15)
    for r, u in enumerate(TRIPLES[:6]):
        y, here = 38 + 55 * r, None
        s.text(120, y + 30, r + 1, at='end', bold=True)
        if not r:
            s.text(98, y + 30, t['round'], at='end', size=15)
        for k, a in enumerate(u):
            here = a < (.4 if here is None else .5 if here else 1 / 3)
            s.cell(145 + 130 * k, y, 120, 45, num(a, 4), ORANGE if here else GREY, .38 if here else .1)
        s.text(580, y + 29, t['drunk'] if DRUNK[r] else t['full'], bold=bool(DRUNK[r]))
    return s


def running(t, num):
    s = Sheet(700, 370)
    x0, y0, w, h = 80, 310, 190, 270
    def at(n, q): return x0 + (log10(n) - 1) * w, y0 - (q - .4) / .6 * h
    sums = list(accumulate(DRUNK))
    marks = sorted({round(10 ** (1 + 3 * k / 260)) for k in range(261)})
    line, up, down = [], [], []
    for n in marks:
        q = sums[n - 1] / n
        e = 1.96 * sqrt(q * (1 - q) / n)
        line.append(at(n, q))
        up.append(at(n, min(1, q + e)))
        down.append(at(n, max(.4, q - e)))
    for q in (.4, .5, .6, .7, .8, .9, 1):
        s.line(x0, at(10, q)[1], x0 + 3 * w, at(10, q)[1], PALE, 1)
        s.text(x0 - 10, at(10, q)[1] + 5, num(q, 1), GREY, at='end', size=14)
    s.poly(up + down[::-1], BLUE, None, opacity=.2)
    s.curve(line, ORANGE, 2.5)
    s.line(x0, y0, x0 + 3 * w, y0, GREY, 1.5)
    for k, name in enumerate(('10', '100', '1000', '10 000')):
        s.line(x0 + k * w, y0, x0 + k * w, y0 + 5, GREY, 1.5)
        s.text(x0 + k * w, y0 + 23, name, GREY, size=14)
    s.text(x0 + 1.5 * w, y0 + 48, t['rounds'], size=15)
    return s


def hundred(t, num):
    s = Sheet(700, 590)
    x0, u, y0 = 100, 1000, 20
    def x(q): return x0 + (q - .5) * u + 30
    for q in (.5, .6, .7, .8, .9, 1):
        s.line(x(q), y0, x(q), y0 + 520, PALE, 1)
        s.text(x(q), y0 + 541, num(q, 1), GREY, size=14)
    for k, (m, e) in enumerate(PACKETS):
        miss = abs(m - TRUE) > 1.96 * e
        y = y0 + 8 + 5.1 * k
        s.line(x(m - 1.96 * e), y, x(m + 1.96 * e), y, ORANGE if miss else BLUE, 4 if miss else 1.6)
        s.add(f'<circle cx="{x(m):.1f}" cy="{y:.1f}" r="{3.5 if miss else 1.8}" fill="{INK}"/>')
        if miss:
            s.text(x(m + 1.96 * e) + 10, y + 5, f'{t["packet"]} {k + 1}', at='start', size=14, bold=True)
    s.line(x(TRUE), y0 - 4, x(TRUE), y0 + 524, INK, 2)
    s.text(x(TRUE), y0 + 562, '11/15', bold=True)
    return s


def twins(t, num):
    s = Sheet(700, 360)
    for x, many, head in ((50, 22, 'twins'), (375, 71, 'loose')):
        s.text(x + 137, 24, t[head], bold=True)
        for k in range(1000):
            s.add(f'<rect x="{x + 6.9 * (k % 40):.1f}" y="{42 + 10.4 * (k // 40):.1f}" width="5.7" height="9" fill="{INK if k < many else SAND}"/>')
        s.text(x + 137, 332, f'{t["both"]}: {many} {t["of"]}')
    return s


def companion(t, num):
    s = Sheet(700, 370)
    x0, y0, w, h = 150, 290, 140, 200
    for k in range(4):
        s.line(x0 + k * w, y0 + 12, x0 + k * w, y0 - h - 30, PALE, 1)
        s.text(x0 + k * w, y0 + 42, k, GREY, size=15)
    for b in (0, 1):
        s.line(x0 - 30, y0 - b * h, x0 + 3 * w + 30, y0 - b * h, GREY if not b else PALE, 1.2)
        s.text(x0 - 42, y0 - b * h + 5, b, GREY, at='end', size=15)
    p = paths()
    for k in range(4):
        q = float(sum(c for path, c in p.items() if sum(path) == k))
        s.add(f'<circle cx="{x0 + k * w}" cy="{y0 - (k > 0) * h}" r="{46 * sqrt(q):.1f}" fill="{BLUE}" fill-opacity=".45" stroke="{BLUE}"/>')
    def on(c): return x0 + c * w, y0 - (TRUE + float(SLOPE) * (c - 1.2)) * h
    s.line(*on(-.15), *on(2.35), ORANGE, 3)
    s.line(x0 + 1.2 * w, y0, *on(1.2), INK, 1.5, '5 4')
    s.dot(*on(1.2), INK, 5)
    s.text(x0 + 1.2 * w + 9, y0 - 12, num(1.2), at='start', bold=True, size=15)
    s.text(x0 + 1.5 * w, y0 + 68, t['garden'], size=15)
    s.text(x0 - 62, 34, t['share'], at='middle', size=15)
    return s


def three(t, num):
    s = Sheet(700, 250)
    def x(q): return 455 + (q - .7333) * 17000
    s.line(x(TRUE), 20, x(TRUE), 196, INK, 2)
    s.text(x(TRUE), 240, '11/15', bold=True)
    for q in (.72, .73, .74):
        s.line(x(q), 196, x(q), 202, GREY, 1.5)
        s.text(x(q), 219, num(q, 2), GREY, size=14)
    s.line(x(.7205) - 20, 196, x(.7405) + 30, 196, GREY, 1.5)
    for k, (row, name) in enumerate(zip((DRUNK, TWINS, CORRECTED), t['ways'], strict=True)):
        m, e = report(row)
        y = 48 + 54 * k
        s.line(x(m - 1.96 * e), y, x(m + 1.96 * e), y, BLUE, 5)
        for q in (m - 1.96 * e, m + 1.96 * e):
            s.line(x(q), y - 9, x(q), y + 9, BLUE, 2.5)
        s.dot(x(m), y, ORANGE, 6)
        s.text(14, y + 5, name, at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((six, running, hundred, twins, companion, three, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
