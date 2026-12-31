"""The six pictures of tale 9.3. The numbers come from sums.py."""
import os
import sys
from math import e, sin, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EXACT_E, HIGH, LOW, SUM, band, missing, parts, root, zeros

TEXT = {
    'en': dict(zeros='zeros of the mistake after the point', steps='steps', alice='Alice, one line for each step', oliver='Oliver, one factor for each step', goal='ten zeros',
               title1='The number of zeros of the mistake after 1 to 14 steps, for the two ways', safe='Ten digits are safe', open='No digit is safe', truth='e is somewhere here', small='smallest', large='largest', space='0.000000000055',
               title2='Two pairs of ends on a line. The first pair has ten equal digits after the point, the second has none', root='root curve', nail='nail', title3='The root of 1 plus x from minus 1 to 3 with the copies T1 and T2',
               wave='wave', copy='copy', bandw='band', title4='The copy of the wave from minus 3 to 3 with its band, and the wave inside', side='1.0488 m', lock='LOCK TWO', title5='A square brass plate with the number e in ten digits after the point',
               road=[('A number', ('is the height of a', 'curve at some place')), ('A near nail', ('where all numbers', 'are known')), ('The promise', ('a cap says how many', 'pieces are needed')),
                     ('Digits', ('add the rounding,', 'compare both ends')), ('Side', ('the sign says: too', 'small or too large')), ('Stretch', ('one promise for all', 'places: a band'))],
               title6='A number becomes a height, a near nail gives a copy, and the promise has three uses'),
    'vi': dict(zeros='số chữ số 0 của phần sai sau dấu phẩy', steps='số bước', alice='Alice, mỗi bước một dòng', oliver='Oliver, mỗi bước một lần nhân', goal='mười chữ số 0',
               title1='Số chữ số 0 của phần sai sau 1 đến 14 bước, theo hai cách', safe='Mười chữ số chắc chắn', open='Không chữ số nào chắc chắn', truth='e nằm đâu đó ở đây', small='nhỏ nhất', large='lớn nhất', space='0,000000000055',
               title2='Hai cặp đầu mút. Cặp trên giống nhau mười chữ số sau dấu phẩy, cặp dưới không giống chữ số nào', root='đường căn', nail='đinh', title3='Căn bậc hai của 1 cộng x từ âm 1 đến 3 cùng hai bản chép T1 và T2',
               wave='con sóng', copy='bản chép', bandw='dải', title4='Bản chép của con sóng từ âm 3 đến 3 với dải bao quanh, con sóng nằm bên trong', side='1,0488 m', lock='ÂU THỨ HAI', title5='Tấm biển đồng hình vuông khắc số e với mười chữ số sau dấu phẩy',
               road=[('Một con số', ('là độ cao của một', 'đường cong ở một chỗ')), ('Cây đinh gần', ('nơi đã biết', 'mọi con số')), ('Lời hứa', ('cái trần cho biết cần', 'bao nhiêu mảnh')),
                     ('Chữ số', ('cộng phần làm tròn,', 'so hai đầu')), ('Phía sai', ('dấu cho biết bản chép', 'thừa hay thiếu')), ('Cả quãng', ('một lời hứa cho mọi', 'chỗ: một cái dải'))],
               title6='Con số thành một độ cao, cây đinh gần cho bản chép, và lời hứa có ba cách dùng'),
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
        if y == v:
            s.arrow(x + w + 4, y + h / 2, u - 4, v + h / 2, INK, 2)
        else:
            s.arrow(x + w / 2, y + h + 4, u + w / 2, v - 4, INK, 2)


def digits(units):
    """2718281828437 is 2.718281828437."""
    return f'{units // 10**12}.{units % 10**12:012d}'


def draw(lang, t, num):
    point = lambda words: words.replace('.', ',') if lang == 'vi' else words

    # 1. zeros after the point
    s = Sheet(700, 350)
    x0, y0, a, b = 60, 295, 42, 21
    p = lambda x, y: (x0 + a * x, y0 - b * y)
    for k in range(0, 13, 2):
        s.line(*p(0, k), *p(14, k), PALE, 1)
        s.text(x0 - 10, p(0, k)[1] + 5, num(k), GREY, at='end', size=14)
    for k in range(2, 15, 2):
        s.text(p(k, 0)[0], y0 + 20, num(k), GREY, size=14)
    s.arrow(x0, y0, p(14, 0)[0] + 24, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, p(0, 12.6)[1], GREY, 1.5, head=8)
    s.text(x0 - 40, 18, t['zeros'], at='start', size=15)
    s.text(p(7, 0)[0], y0 + 44, t['steps'], size=15)
    s.line(*p(0, 10), *p(14, 10), ORANGE, 1.5, '6 5')
    s.text(p(.4, 10)[0], p(0, 10)[1] - 8, t['goal'], at='start', size=15)
    mine = [(n, zeros(missing(n))) for n in range(1, 15)]
    his = [(n, zeros(EXACT_E - parts(n))) for n in range(1, 15)]
    for x, y in his:
        s.dot(*p(x, y), INK, 8)
    for x, y in mine:
        s.dot(*p(x, y), BLUE, 5)
    s.text(p(9.3, 6)[0] + 8, p(0, 6)[1] + 26, t['alice'], at='start')
    s.text(p(12.4, 1)[0], p(0, 1)[1] - 4, t['oliver'], at='end')
    s.save('01', lang, t['title1'])

    # 2. both ends
    s = Sheet(700, 330)
    s.text(350, 26, t['safe'], bold=True)
    low, high = point(digits(LOW)), point(digits(HIGH))
    for x, words, name in ((175, low, t['small']), (525, high, t['large'])):
        s.rect(x - 135, 42, 270, 38, SAND, r=6)
        # ten digits after the point are 12 signs. Each sign has a place of its own.
        for i, c in enumerate(words):
            s.text(x - 111 + 17 * i, 68, c, ORANGE if i > 11 else INK, size=20, bold=i < 12)
        s.text(x, 150, name, size=15)
    s.line(175, 118, 525, 118, BLUE, 5)
    for x in (175, 525):
        s.line(x, 104, x, 132, INK, 2)
    place = 175 + 350 * (e * 10**12 - LOW) / (HIGH - LOW)
    s.dot(place, 118, ORANGE, 6)
    s.text(place + 6, 143, t['truth'], size=15)
    s.line(30, 182, 670, 182, PALE, 2)
    s.text(350, 216, t['open'], bold=True)
    for x, v in ((175, 1.9999), (525, 2.0001)):
        s.rect(x - 70, 230, 140, 38, SAND, r=6)
        s.text(x, 256, num(v, 4), ORANGE, size=20)
        s.line(x, 284, x, 312, INK, 2)
    s.line(175, 298, 525, 298, BLUE, 5)
    s.save('02', lang, t['title2'])

    # 3. the root
    s = Sheet(700, 330)
    p = s.plane(200, 270, 125, xs=(-1, 3), ys=(0, 2), unit_y=100, num=lambda v: '' if v == 1 else num(v), names=('x', ''))
    s.text(p(1, 0)[0], p(0, 0)[1] + 20, num(1), GREY, size=14)
    s.text(p(-1, 1)[0] - 8, p(0, 1)[1] + 5, num(1), GREY, at='end', size=14)
    s.curve(graph(p, lambda x: sqrt(1 + x), -1, 3, -1, 3, 1200), '#c4c4c4', 9)
    s.curve(graph(p, lambda x: root(1, x), -1, 2.6, -.2, 2.3), INK, 2)
    s.curve(graph(p, lambda x: root(2, x), -1, 3, -.2, 2.3), BLUE, 2.5)
    s.dot(*p(0, 1), ORANGE, 6)
    s.text(p(0, 1)[0] - 12, p(0, 1)[1] - 14, t['nail'], at='end', size=15)
    s.text(p(3, 2)[0] + 10, p(3, 2)[1] + 5, t['root'], at='start')
    s.text(p(3, 1.375)[0] + 10, p(3, 1.375)[1] + 5, 'T₂', at='start', bold=True)
    s.text(p(2.6, 2.3)[0] + 10, p(2.6, 2.3)[1] + 6, 'T₁', at='start', bold=True)
    s.line(*p(.1, 0), *p(.1, 1.05), ORANGE, 2, '4 4')
    s.text(p(.1, 0)[0] + 4, p(0, 0)[1] - 10, num(.1), at='start', size=15)
    s.save('03', lang, t['title3'])

    # 4. the band
    s = Sheet(700, 370)
    p = s.plane(340, 185, 98, xs=(-3, 3), ys=(-2, 2), unit_y=66, num=num, names=('x', ''))
    xs = [i / 50 for i in range(-127, 128)]
    top = [p(x, band(x)[0] + band(x)[1]) for x in xs]
    low = [p(x, band(x)[0] - band(x)[1]) for x in xs]
    s.poly(top + low[::-1], BLUE, opacity=.2)
    s.curve([p(x, band(x)[0]) for x in xs], BLUE, 2.5)
    s.curve([p(i / 50, sin(i / 50)) for i in range(-145, 146)], INK, 2.2)
    s.dot(*p(0, 0), ORANGE, 6)
    s.text(p(1.57, 1)[0], p(0, 1.2)[1], t['wave'])
    s.text(p(2.54, band(2.54)[0])[0] + 8, p(2.54, -.62)[1], t['copy'], at='start')
    s.text(p(2.54, 0)[0] - 4, p(0, .85)[1], t['bandw'], at='start')
    s.save('04', lang, t['title4'])

    # 5. the plate
    s = Sheet(700, 270)
    s.rect(245, 20, 210, 210, '#ead9ad', '#a58a3f', 3, 6)
    for x in (260, 440):
        for y in (35, 215):
            s.dot(x, y, '#a58a3f', 4)
    s.text(350, 90, t['lock'], size=18, bold=True)
    s.text(350, 145, point(str(SUM)[0] + '.' + str(SUM)[1:11]), size=27, bold=True)
    s.size(245, 246, 455, 246, '')
    s.text(470, 251, t['side'], at='start')
    s.save('05', lang, t['title5'])

    # 6. the road
    s = Sheet(700, 260)
    r = t['road']
    boxes(s, [(12 + 240 * (i % 3), 12 + 146 * (i // 3), *r[i]) for i in range(6)], [(0, 1), (1, 2), (2, 3), (2, 4), (2, 5)])
    s.save('06', lang, t['title6'])


both(draw, TEXT)
