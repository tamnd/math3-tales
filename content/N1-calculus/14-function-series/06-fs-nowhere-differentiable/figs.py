"""The seven pictures of N1 14.6, drawn from the zigzag layers in sums.py."""
import runpy
from fractions import Fraction as F
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import hill, piece, zig

yard = runpy.run_path(str(Path(__file__).parent.parent / 'yard.py'))
frame, fork, key = yard['frame'], yard['fork'], yard['key']
FINE = 9

TEXT = {
    'en': dict(
        place='place x (m)', height='height (m)', layer='layer {}', after='evening {}', plan='the plan', piece='the framed piece', day='evening', slope='slope of the piece', over='over x = {}', third='over x = 1/3', round='round {}',
        direct='from A to B: slope {}', first='from A to P: slope {}', second='from P to B: slope {}', graph='the plan',
        titles=['Three zigzag lines with 1, 2 and 4 teeth, half, a quarter and an eighth of a metre high',
                'The broken lines after evenings 1, 2 and 3 and the plan above them, a hill with bumps on bumps',
                'Left: the plan with a frame around the piece from 0.25 to 0.5 above the height 0.5. Right: the piece enlarged. It looks like the whole plan',
                'Three broken lines: over 0 the slope climbs from 1 to 8, over 1/3 it changes between 1 and 0, over 0.3 it goes 1, 0, 1, 2, 1, 0, 1, 2',
                'A piece of the plan with the points A, P and B. A straight line from A to B and the detour from A to P to B',
                'Three drawings. In each the middle points of the old lines are lifted, and the new broken line has twice as many pieces',
                'A map with two branches: the heights have the total 1, so there is no jump. The slopes change by 1 each evening, so there is no slope at any place'],
        road=[('Layers of zigzags', 'half as high, twice as fine'), ('Count the heights', 'the budget has the total 1'), ('Count the slopes', 'each evening 1 up or down'), ('No jump', 'continuous at each place'), ('No slope', 'smooth at no place')]),
    'vi': dict(
        place='vị trí x (m)', height='độ cao (m)', layer='lớp {}', after='tối thứ {}', plan='bản vẽ', piece='khúc trong khung', day='tối thứ', slope='độ dốc của đoạn thẳng', over='trên x = {}', third='trên x = 1/3', round='lượt {}',
        direct='từ A tới B: độ dốc {}', first='từ A tới P: độ dốc {}', second='từ P tới B: độ dốc {}', graph='bản vẽ',
        titles=['Ba đường gấp khúc có 1, 2 và 4 răng, cao nửa mét, một phần tư mét và một phần tám mét',
                'Các đường gấp khúc sau tối 1, 2, 3 và bản vẽ nằm phía trên, một ngọn đồi có ụ mọc trên ụ',
                'Bên trái: bản vẽ với khung quanh khúc từ 0,25 đến 0,5, phía trên độ cao 0,5. Bên phải: khúc ấy phóng to, trông giống cả bản vẽ',
                'Ba đường gấp khúc: trên 0 độ dốc leo từ 1 đến 8, trên 1/3 đổi qua đổi lại giữa 1 và 0, trên 0,3 là 1, 0, 1, 2, 1, 0, 1, 2',
                'Một khúc bản vẽ với các điểm A, P và B. Đường thẳng từ A tới B và đường vòng từ A qua P tới B',
                'Ba hình. Ở mỗi hình, các điểm giữa của những đoạn cũ được nâng lên, và đường gấp khúc mới có số đoạn gấp đôi',
                'Sơ đồ hai nhánh: độ cao có tổng bằng 1 nên không có bước nhảy. Độ dốc mỗi tối đổi đúng 1 nên không chỗ nào có độ dốc'],
        road=[('Các lớp răng cưa', 'thấp bằng nửa, mịn gấp đôi'), ('Đếm độ cao', 'ngân sách có tổng bằng 1'), ('Đếm độ dốc', 'mỗi tối lên 1 hoặc xuống 1'), ('Không có bước nhảy', 'liên tục ở mọi chỗ'), ('Không có độ dốc', 'không chỗ nào trơn')]),
}


def corners(n, a=F(0), b=F(1)):
    w = 2**n
    return [(F(j, w), hill(n, F(j, w))) for j in range(int(a * w), int(b * w) + 1)]


def layers(t, num):
    s = Sheet(700, 190)
    for k, colour in enumerate((INK, BLUE, ORANGE)):
        x0 = 20 + 228 * k

        def at(u, v, x0=x0):
            return x0 + float(u) * 204, 140 - float(v) * 204
        s.line(x0, 140, x0 + 204, 140, GREY, 1.4)
        s.curve([at(F(j, 8), zig(2**k * F(j, 8)) / 2**k) for j in range(9)], colour, 3)
        s.text(x0 + 102, 170, f"{t['layer'].format(k + 1)}: {num(.5 / 2**k, 3)} m", bold=True, size=15)
    return s


def grow(t, num):
    s = Sheet(700, 410)
    at = frame(s, (70, 50, 460, 290), (0, .25, .5, .75, 1), (0, .2, .4, .6, .8), t['place'], t['height'], num)
    s.curve([at(*p) for p in corners(FINE)], INK, 2.4)
    for n, colour in ((3, ORANGE), (2, BLUE), (1, GREY)):
        s.curve([at(*p) for p in corners(n)], colour, 2.6)
    key(s, 560, 110, [(t['plan'], INK), (t['after'].format(3), ORANGE), (t['after'].format(2), BLUE), (t['after'].format(1), GREY)])
    return s


def glass(t, num):
    s = Sheet(700, 330)
    s.text(185, 24, t['plan'], bold=True)
    at = frame(s, (60, 60, 250, 200), (0, .25, .5, .75, 1), (0, .2, .4, .6, .8), t['place'], '', num)
    s.curve([at(*p) for p in corners(FINE)], INK, 2)
    (a, b), (c, d) = at(.25, .7), at(.5, .5)
    s.rect(a, b, c - a, d - b, 'none', ORANGE, 2.6)
    s.text(535, 24, t['piece'], ORANGE, bold=True)
    at = frame(s, (410, 60, 250, 200), (.25, .5), (.5, .6, .7), t['place'], '', num)
    s.curve([at(*p) for p in corners(FINE + 2, F(1, 4), F(1, 2))], INK, 2)
    s.rect(410, 60, 250, 200, 'none', ORANGE, 2.6)
    return s


def walk(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 460, 250), range(1, 9), (0, 2, 4, 6, 8), t['day'], t['slope'], num)
    for x, colour in ((F(0), GREY), (F(3, 10), ORANGE), (F(1, 3), BLUE)):
        points = [at(n, piece(n, x)[2]) for n in range(1, 9)]
        s.curve(points, colour, 2.6)
        for p in points:
            s.dot(*p, colour, 6 if x != F(1, 3) else 4)
    key(s, 552, 110, [(t['over'].format(0), GREY), (t['over'].format(num(.3)), ORANGE), (t['third'], BLUE)])
    return s


def detour(t, num):
    s = Sheet(700, 330)
    a, b, slope = piece(3, F(3, 10))
    x = F(3, 10)
    high = hill(14, x)

    def at(u, v):
        return 60 + float((u - a) / (b - a)) * 360, 280 - float(v - F(1, 2)) * 1350
    s.curve([at(*p) for p in corners(10, a, b)], GREY, 1.6)
    A, P, B = at(a, hill(3, a)), at(x, high), at(b, hill(3, b))
    s.line(*A, *B, BLUE, 3)
    s.curve([A, P, B], ORANGE, 3)
    s.line(P[0], 284, P[0], P[1] + 10, GREY, 1.4, '5 5')
    s.line(50, 284, 430, 284, GREY, 1.5)
    s.text(P[0], 306, 'x', italic=True)
    for (u, v), name, dx, dy in ((A, 'A', -16, -8), (P, 'P', -14, -10), (B, 'B', 16, 14)):
        s.dot(u, v, INK, 5.5)
        s.text(u + dx, v + dy, name, bold=True, italic=True)
    first, second = (high - F(1, 2)) / (x - a), (hill(3, b) - high) / (b - x)
    assert second < slope < first
    rows = [(t['first'].format(num(float(first), 1)), ORANGE), (t['direct'].format(num(int(slope))), BLUE), (t['second'].format(num(float(second), 1)), ORANGE), (t['graph'], GREY)]
    key(s, 465, 120, rows, 28)
    return s


def halving(t, num):
    s = Sheet(700, 220)
    for n in range(1, 4):
        x0 = 20 + 228 * (n - 1)

        def at(u, v, x0=x0):
            return x0 + float(u) * 204, 170 - float(v) * 204
        s.curve([at(*p) for p in corners(n - 1)] if n > 1 else [at(0, 0), at(1, 0)], GREY, 2, )
        s.curve([at(*p) for p in corners(n)], BLUE, 3)
        w = F(1, 2**(n - 1))
        for j in range(2**(n - 1)):
            m = (j + F(1, 2)) * w
            old = hill(n - 1, m) if n > 1 else F(0)
            s.arrow(*at(m, old), at(m, 0)[0], at(m, old + w / 2)[1] + 3, ORANGE, 2.4, head=9)
        s.text(x0 + 102, 202, t['round'].format(n), bold=True, size=15)
    return s


def road(t, num):
    s = Sheet(700, 178)
    r = t['road']
    fork(s, [(0, .5, *r[0]), (1, 0, *r[1]), (1, 1, *r[2]), (2, 0, *r[3]), (2, 1, *r[4])], [(0, 1), (0, 2), (1, 3), (2, 4)], down=88)
    return s


PICTURES = [layers, grow, glass, walk, detour, halving, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
