"""The six pictures of tale 9.2. The numbers come from sums.py."""
import os
import sys
from math import e, exp, pi, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import PLACE, stair, wave

TEXT = {
    'en': dict(hours='hours', km='km from the start', fast='60 km an hour', way='his way', most='at most 30 km', title1='The way of a driver between two lines of 60 kilometres an hour',
               steps=['4th derivative', '3rd derivative', 'bend', 'slope', 'the mistake'], cap='The slope of the first one is at most 1.', s='s', title2='Five curves from s to s to the fifth over 120, each with its height at 3',
               metres='metres', nail='nail', wave='the wave', end='end of the wave', title3='The wave and four of its copies over five metres',
               third='third derivative of the horn', cm='cm from the nail', here='here it is 1.31', small='smallest value 1', large='largest value 2.72', title4='The third derivative of the horn from the nail to the mouth',
               title5='Bars for the numbers 3 to the k over k factorial',
               road=[('The difference', ('starts with zeros', 'at the nail')), ('The stairs', ('a cap on one derivative', 'climbs down to the curve')), ('Lagrange form', ('the next piece, with the', 'derivative at a place c')),
                     ('The promise', ('wrong by at most M times', 'the next power, over (n+1)!')), ('Cap stays', ('wave and horn: many', 'numbers reach each place')), ('Cap grows', ('slide: the promise is', 'true and of no use'))],
               title6='The stairs lead to the Lagrange form and to the promise. The promise is small if the cap stays'),
    'vi': dict(hours='giờ', km='km tính từ chỗ xuất phát', fast='60 km một giờ', way='đường bác đi', most='nhiều nhất 30 km', title1='Đường đi của bác lái xe nằm giữa hai vạch 60 kilômét một giờ',
               steps=['đạo hàm cấp 4', 'đạo hàm cấp 3', 'độ uốn', 'độ dốc', 'phần sai'], cap='Độ dốc của đường đầu tiên nhiều nhất là 1.', s='s', title2='Năm đường cong từ s đến s mũ năm chia 120, kèm độ cao tại 3',
               metres='mét', nail='đinh', wave='con sóng', end='cuối con sóng', title3='Con sóng và bốn bản chép trên quãng năm mét',
               third='đạo hàm cấp ba của chiếc loa', cm='cm tính từ cây đinh', here='ở đây nó bằng 1,31', small='giá trị nhỏ nhất 1', large='giá trị lớn nhất 2,72', title4='Đạo hàm cấp ba của chiếc loa từ cây đinh ra miệng loa',
               title5='Các cột biểu diễn số 3 mũ k chia k giai thừa',
               road=[('Hiệu của hai đường', ('ở chỗ cây đinh', 'có toàn số 0')), ('Cầu thang', ('trần của một đạo hàm', 'dẫn dần xuống phần sai')), ('Dạng Lagrange', ('mảnh kế tiếp, đạo hàm', 'lấy tại một chỗ c')),
                     ('Lời hứa', ('sai nhiều nhất M lần lũy', 'thừa kế tiếp, chia (n+1)!')), ('Trần đứng yên', ('sóng, loa: thêm số thì', 'tới được mọi chỗ')), ('Trần tăng mãi', ('cầu trượt: lời hứa đúng', 'mà vô dụng'))],
               title6='Cầu thang dẫn tới dạng Lagrange và tới lời hứa. Lời hứa nhỏ khi cái trần đứng yên'),
}


def graph(p, f, a, b, low, high, steps=400):
    """The points of the graph of f from a to b that lie between low and high."""
    xs = [a + (b - a) * i / steps for i in range(steps + 1)]
    return [p(x, f(x)) for x in xs if low <= f(x) <= high]


def boxes(s, items, joins, w=196, h=88):
    """Boxes with a title and two lines at the places of items, and an arrow for each pair in joins."""
    for x, y, title, lines in items:
        s.rect(x, y, w, h, SAND, INK, r=9)
        s.text(x + w / 2, y + 27, title, bold=True)
        for i, line in enumerate(lines):
            s.text(x + w / 2, y + 49 + 20 * i, line, size=14)
    for i, j in joins:
        (x, y), (u, v) = items[i][:2], items[j][:2]
        if y == v and u < x:
            s.arrow(x - 4, y + h / 2, u + w + 4, v + h / 2, INK, 2)
        elif y == v:
            s.arrow(x + w + 4, y + h / 2, u - 4, v + h / 2, INK, 2)
        else:
            s.arrow(x + w / 2, y + h + 4, u + w / 2, v - 4, INK, 2)


def draw(lang, t, num):
    # 1. the driver
    s = Sheet(700, 330)
    x0, y0, a, b = 100, 165, 800, 4.3
    p = lambda h, km: (x0 + a * h, y0 - b * km)
    s.poly([p(0, 0), p(.5, 30), p(.5, -30)], SAND)
    s.arrow(x0, y0, x0 + 440, y0, GREY, 1.5, head=8)
    s.arrow(x0, 300, x0, 24, GREY, 1.5, head=8)
    for km in (-30, -15, 15, 30):
        s.text(x0 - 10, p(0, km)[1] + 5, num(km), GREY, at='end', size=14)
    s.text(p(.25, 0)[0], y0 + 20, num(.25), GREY, size=14)
    s.text(p(.5, 0)[0] - 6, y0 + 20, num(.5), GREY, at='end', size=14)
    s.text(x0 + 446, y0 + 5, t['hours'], at='start', size=15)
    s.text(x0 - 60, 16, t['km'], at='start', size=15)
    s.line(*p(0, 0), *p(.5, 30), ORANGE, 2.5)
    s.line(*p(0, 0), *p(.5, -30), ORANGE, 2.5)
    # the speed of this way is 60 (0.45 + 0.5 cos(17 h)), never above 60 and never below -60
    km = lambda h: 60 * (.45 * h + .5 * sin(17 * h) / 17)
    s.curve([p(i / 200, km(i / 200)) for i in range(101)], BLUE, 3)
    s.dot(*p(.5, km(.5)), BLUE, 6)
    s.text(p(.5, km(.5))[0] + 12, p(.5, km(.5))[1] - 4, t['way'], at='start')
    s.text(p(.22, 18)[0] - 12, p(.22, 18)[1] - 6, t['fast'], at='end')
    s.size(p(.5, 0)[0] + 130, y0, p(.5, 0)[0] + 130, p(.5, 30)[1], '')
    s.text(p(.5, 0)[0] + 130, p(.5, 30)[1] - 10, t['most'], size=15)
    s.save('01', lang, t['title1'])

    # 2. the stairs
    s = Sheet(700, 290)
    for k in range(1, 6):
        x0, y0, u, v = 34 + 134 * (k - 1), 205, 30, 30
        p = lambda x, y: (x0 + u * x, y0 - v * y)
        s.arrow(x0, y0, x0 + 3 * u + 14, y0, GREY, 1.5, head=7)
        s.arrow(x0, y0, x0, y0 - 4.5 * v - 14, GREY, 1.5, head=7)
        s.line(*p(3, 0), *p(3, stair(k, 3)), GREY, 1.2, '4 4')
        s.curve([p(i / 20, stair(k, i / 20)) for i in range(61)], ORANGE if k == 5 else BLUE, 3)
        s.dot(*p(3, stair(k, 3)), ORANGE if k == 5 else BLUE, 5)
        s.text(p(3, 0)[0] - 8, p(3, stair(k, 3))[1] - 10, num(stair(k, 3), 1), bold=True)
        s.text(p(3, 0)[0], y0 + 20, num(3), GREY, size=14)
        s.text(x0 - 4, y0 + 20, num(0), GREY, size=14)
        s.text(x0 + 1.5 * u, y0 + 20, t['s'], size=14, italic=True)
        s.text(x0 + 1.5 * u + 6, y0 + 46, t['steps'][k - 1], size=15, bold=k == 5)
    s.text(350, 280, t['cap'], size=15)
    s.save('02', lang, t['title2'])

    # 3. the wave
    s = Sheet(700, 350)
    p = s.plane(60, 175, 108, xs=(0, 5), ys=(-1, 1), unit_y=95, num=num, names=(t['metres'], ''))
    low, high = -1.55, 1.55
    s.line(*p(3, low), *p(3, -.33), INK, 1.5, '6 5')
    s.line(*p(3, 0), *p(3, high), INK, 1.5, '6 5')
    s.text(p(3, high)[0], p(3, high)[1] - 6, t['end'], size=15)
    s.curve(graph(p, sin, 0, 5.2, low, high), '#c4c4c4', 9)
    for n in (3, 5, 7, 9):
        g = graph(p, lambda x: wave(n, x), 0, 5.2, low, high)
        s.curve(g, BLUE, 2.2)
        x, y = g[-1]
        up = n in (5, 9)
        s.text(x + (10 if up else -20) - (18 if n == 5 else 0), y + (-6 if up else 18), f'x{"³⁵⁷⁹"[(n - 3) // 2]}', bold=True)
    s.dot(*p(0, 0), ORANGE, 6)
    s.text(p(0, 0)[0] + 10, p(0, 0)[1] + 38, t['nail'], at='start', size=15)
    s.text(p(pi / 2, 1)[0] - 10, p(0, 1)[1] - 14, t['wave'], at='middle')
    s.save('03', lang, t['title3'])

    # 4. the place c
    s = Sheet(700, 340)
    x0, y0, a, b = 90, 285, 390, 85
    p = lambda x, y: (x0 + a * x, y0 - b * y)
    s.arrow(x0, y0, x0 + a + 24, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, p(0, 3)[1], GREY, 1.5, head=8)
    for k in (1, 2):
        s.text(x0 - 10, p(0, k)[1] + 5, num(k), GREY, at='end', size=14)
    for k in range(0, 11, 2):
        s.text(p(k / 10, 0)[0], y0 + 20, num(k), GREY, size=14)
    s.text(p(.5, 0)[0], y0 + 43, t['cm'], size=15)
    s.text(x0 - 60, 20, t['third'], at='start', size=15)
    s.line(*p(0, 1), *p(1, 1), GREY, 1.5, '6 5')
    s.line(*p(0, e), *p(1, e), GREY, 1.5, '6 5')
    s.text(p(1, 1)[0] + 10, p(1, 1)[1] + 5, t['small'], at='start')
    s.text(p(1, e)[0] + 10, p(1, e)[1] + 5, t['large'], at='start')
    s.curve([p(i / 50, exp(i / 50)) for i in range(51)], BLUE, 3)
    s.line(*p(PLACE, exp(PLACE)), *p(PLACE, 0), ORANGE, 2, '5 4')
    s.dot(*p(PLACE, exp(PLACE)), ORANGE, 7)
    s.text(p(PLACE, exp(PLACE))[0] + 9, p(0, .72)[1], t['here'], at='start')
    s.text(p(PLACE, 0)[0] + 9, y0 - 12, 'c', bold=True, at='start')
    s.save('04', lang, t['title4'])

    # 5. the factorial wins
    s = Sheet(700, 270)
    for k in range(1, 12):
        x, h = 30 + 58 * (k - 1), 42 * stair(k, 3)
        s.rect(x, 225 - h, 44, max(h, 1.5), BLUE if k < 6 else ORANGE, opacity=.85)
        s.text(x + 22, 225 - h - 8, num(stair(k, 3), 1 if k < 8 else 2 if k < 11 else 3), size=15)
        s.text(x + 22, 246, num(k), GREY, size=14)
    s.line(24, 225, 676, 225, GREY, 1.5)
    s.text(12, 246, 'k', italic=True, size=15)
    s.save('05', lang, t['title5'])

    # 6. the road
    s = Sheet(700, 260)
    r = t['road']
    places = [(12, 12), (252, 12), (492, 12), (252, 158), (12, 158), (492, 158)]
    items = [(*at, *r[i]) for i, at in enumerate(places)]
    boxes(s, items, [(0, 1), (1, 2), (1, 3), (3, 4), (3, 5)])
    s.save('06', lang, t['title6'])


both(draw, TEXT)
