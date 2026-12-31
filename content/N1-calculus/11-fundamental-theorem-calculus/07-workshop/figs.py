"""The four pictures of the workshop of N1 Chapter 11: four pages of each book, the jug under the tap, the field on squared paper, the order that was left over."""
import os
import sys
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import BLUE, INK, ORANGE, Graph
from sheet import Sheet, both
from sums import FAST, JUG, MUCH

TEXT = {
    'en': dict(titles=['Eight small graphs for the days 0 to 4: the pages 1 to 4 of How Fast above and the pages A to D of How Much below',
                       'Left: the water in the jug at 0, 5, 10, 15 and 20 seconds, from 0 to 700. Right: four steps with the flows 20, 30, 40 and 50',
                       'The curve 1/x from 1 to 4 on squared paper with ten squares on the length 1. Dark squares lie under it, light ones are touched',
                       'The curve root of 1 + x squared from 0 to 2 with four boards under it and four pieces of cloth above it'],
               fast='How Fast {}', much='How Much {}', day='day', water='water (ml)', flow='mean flow (ml a second)', time='time (s)', boards='boards: 2.67', cloth='cloth: 3.29', page='page: ?', f='√(1 + x²)'),
    'vi': dict(titles=['Tám đồ thị nhỏ cho các ngày 0 đến 4: các trang 1 đến 4 của sổ Nhanh ở trên và các trang A đến D của sổ Nhiều ở dưới',
                       'Bên trái: nước trong ca lúc 0, 5, 10, 15 và 20 giây, từ 0 đến 700. Bên phải: bốn bậc với lưu lượng 20, 30, 40 và 50',
                       'Đường cong 1/x từ 1 đến 4 trên giấy kẻ ô, mười ô là độ dài 1. Ô sẫm nằm dưới đường cong, ô nhạt bị chạm vào',
                       'Đường cong căn của 1 + x bình phương từ 0 đến 2 với bốn tấm ván bên dưới và bốn tấm vải bên trên'],
               fast='sổ Nhanh {}', much='sổ Nhiều {}', day='ngày', water='nước (ml)', flow='lưu lượng trung bình (ml mỗi giây)', time='thời gian (s)', boards='ván: 2,67', cloth='vải: 3,29', page='trang: ?', f='√(1 + x²)'),
}


def heap(t, num):
    s = Sheet(700, 430)
    for i in range(4):
        x0 = 44 + 172 * i
        g = Graph(s, x0, 124, 30, 18, (0, 4), (-4, 4), ('', t['fast'].format(i + 1)), num, range(5), (-4, -2, 0, 2, 4))
        if i == 3:
            g.curve(lambda x: 3, 0, 2, BLUE)
            g.curve(lambda x: -1, 2, 4, BLUE)
            g.ring(2, 3)
            g.dot(2, -1, BLUE, 5)
        else:
            g.curve(FAST[i], 0, 4, BLUE)
        name = 'ABCD'[i]
        g = Graph(s, x0, 384, 30, 14, (0, 4), (0, 9), ('', t['much'].format(name)), num, range(5), (0, 3, 6, 9))
        g.curve(MUCH[name][0], 0, 4, ORANGE)
        s.text(g.at(2, 0)[0], 422, t['day'], size=14)
    return s


def jug(t, num):
    s = Sheet(700, 318)
    left = Graph(s, 72, 256, 12, .27, (0, 20), (0, 700), ('', t['water']), num, range(0, 21, 5), (0, 250, 500))
    right = Graph(s, 400, 256, 12, 3.6, (0, 20), (0, 52), ('', t['flow']), num, range(0, 21, 5), range(0, 51, 10))
    for k in range(4):
        a, b = 5 * k, 5 * k + 5
        s.line(*left.at(a, JUG[k]), *left.at(b, JUG[k + 1]), ORANGE, 2.5)
        v = (JUG[k + 1] - JUG[k]) / 5
        x, y = right.at(a, v)
        s.rect(x, y, 60, 256 - y, BLUE, BLUE, opacity=.24)
        s.line(x, y, x + 60, y, BLUE, 3)
    for k in range(5):
        left.dot(5 * k, JUG[k])
        if k:
            s.text(left.at(5 * k, 0)[0] - 12, left.at(0, JUG[k])[1] - 8, num(JUG[k]), at='end', size=14)
    for g in (left, right):
        s.text(g.at(10, 0)[0], 304, t['time'], size=15)
    return s


def squared(t, num):
    s = Sheet(700, 292)
    u = 19
    x0, y0 = 72, 246
    for k in range(10, 40):
        low, high = 100 // (k + 1), -(-100 // k)
        for r in range(high):
            s.rect(x0 + (k - 10) * u, y0 - (r + 1) * u, u, u, BLUE, opacity=.42 if r < low else .14)
    for k in range(31):
        s.line(x0 + k * u, y0, x0 + k * u, y0 - 10 * u, '#bbb' if k % 10 else INK, 1)
    for r in range(11):
        s.line(x0, y0 - r * u, x0 + 30 * u, y0 - r * u, '#bbb' if r % 10 else INK, 1)
    s.curve([(x0 + (x - 10) * u, y0 - 100 / x * u) for x in [10 + k / 4 for k in range(121)]], INK, 3)
    for v in (1, 2, 3, 4):
        s.text(x0 + (v - 1) * 10 * u, y0 + 22, num(v), size=15)
    for v in (0, 1):
        s.text(x0 - 12, y0 - v * 10 * u + 5, num(v), at='end', size=15)
    s.text(x0 + 15 * u, y0 + 40, 'x', size=15)
    s.text(x0 + 4, y0 - 10 * u - 12, '1/x', at='start', size=15)
    return s


def order(t, num):
    s = Sheet(700, 330)

    def f(x):
        return sqrt(1 + x * x)
    g = Graph(s, 130, 276, 150, 100, (0, 2), (0, 2.25), ('x', t['f']), num, (0, .5, 1, 1.5, 2), (0, 1, 2))
    for k in range(4):
        a = k / 2
        x, y = g.at(a, f(a + .5))
        s.rect(x, y, 75, g.at(0, f(a))[1] - y, ORANGE, ORANGE, opacity=.22)
        x, y = g.at(a, f(a))
        s.rect(x, y, 75, 276 - y, BLUE, BLUE, opacity=.24)
    g.curve(f, 0, 2, INK)
    for y, colour, words in ((90, ORANGE, t['cloth']), (126, BLUE, t['boards'])):
        s.rect(490, y - 14, 24, 17, colour, opacity=.35)
        s.text(524, y, words, at='start')
    s.text(524, 176, t['page'], at='start', bold=True, size=18)
    return s


PICTURES = [heap, jug, squared, order]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
