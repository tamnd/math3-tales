"""The four pictures of the workshop of N1 4, drawn from the numbers in sums.py."""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import shifts, steer

TEXT = {
    'en': dict(table='the table', edge='edge', cm='cm', you='you', friend='your friend', rest='rest', used='number of slips used', total='total', goal='the goal: 1.5', hole='one point is missing', left='from the left', right='to the right',
               titles=['Four books in a pile, each farther out than the one below. The top one lies wholly beyond the edge of the table',
                       'A strip in blue and orange pieces of 1/3, 1/9 and 1/27, and a small white rest',
                       'A path that climbs in orange steps over the line at 1.5 and falls in blue steps below it',
                       'A curved line with a small ring where one point is missing']),
    'vi': dict(table='mặt bàn', edge='mép bàn', cm='cm', you='bạn', friend='người kia', rest='còn lại', used='số phiếu đã dùng', total='tổng riêng', goal='đích: 1,5', hole='thiếu một điểm', left='từ bên trái', right='sang bên phải',
               titles=['Bốn quyển sách chồng lên nhau, quyển trên nhô xa hơn quyển dưới. Quyển trên cùng nằm hẳn ngoài mép bàn',
                       'Một dải giấy gồm các mẩu xanh và cam dài 1/3, 1/9 và 1/27, cùng một mẩu trắng nhỏ còn lại',
                       'Một đường leo bằng những bước cam qua vạch 1,5 rồi tụt xuống bằng những bước xanh',
                       'Một đường cong có vòng tròn nhỏ ở chỗ thiếu một điểm']),
}


def books(t, num):
    s = Sheet(700, 300)
    u, edge, top, h = 11, 330, 60, 36                                   # u points for one centimetre
    out = [24 * x for x in shifts(4)]
    s.rect(30, top + 4 * h, edge - 30, 26, '#cfc9bb', INK, 1.5)
    s.text(150, top + 4 * h + 19, t['table'], size=15)
    s.line(edge, 34, edge, top + 4 * h + 60, GREY, 1.2, '5 5')
    s.text(edge - 8, 48, t['edge'], at='end', size=15)
    for j in range(4):
        right = edge + float(sum(out[j:])) * u
        y = top + j * h
        s.rect(right - 24 * u, y, 24 * u, h - 3, ORANGE if j == 0 else SAND, INK, 1.4, r=3, opacity=.75 if j == 0 else 1)
        under = right - float(out[j]) * u
        s.line(under, y + h / 2 - 2, right, y + h / 2 - 2, BLUE, 2)
        for x in (under, right):
            s.line(x, y + h / 2 - 7, x, y + h / 2 + 3, BLUE, 2)
        s.text(right + 10, y + h / 2 + 4, f"{int(out[j])} {t['cm']}", BLUE, 'start', 15, True)
    far = edge + 25 * u
    s.size(edge, top + 4 * h + 56, far, top + 4 * h + 56, f"25 {t['cm']}")
    return s


def strip(t, num):
    s = Sheet(700, 170)
    x, w = 40.0, 620
    for k in (1, 2, 3):
        for colour in (BLUE, ORANGE):
            step = w / 3 ** k
            s.rect(x, 40, step, 60, colour, INK, 1.2, opacity=.6)
            if k < 3:
                s.text(x + step / 2, 76, f'1/{3 ** k}', size=18 if k == 1 else 15, bold=True)
            else:
                s.text(x + step / 2 + (-7 if colour == BLUE else 7), 30, f'1/{3 ** k}', size=14)
            x += step
    s.rect(x, 40, w / 27, 60, 'none', INK, 1.2)
    for X, colour, words in ((60, BLUE, t['you']), (240, ORANGE, t['friend']), (460, 'none', t['rest'])):
        s.rect(X, 128, 18, 18, colour, INK, 1.2, opacity=.6)
        s.text(X + 27, 143, words, at='start', size=15)
    return s


def steered(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 80, 270, 54, 130
    y = lambda v: y0 - float(v) * h
    for v in (0, .5, 1, 1.5):
        s.line(x0, y(v), x0 + 580, y(v), INK if v in (0, 1.5) else PALE, 1.5 if v in (0, 1.5) else 1, '7 5' if v == 1.5 else None)
        s.text(x0 - 10, y(v) + 5, num(v), at='end', size=14)
    s.line(x0, y0, x0, 44, INK, 1.5)
    s.text(x0 + 330, y(1.5) - 16, t['goal'], size=15, bold=True)
    old = (x0, y0)
    for n, (slip, total) in enumerate(steer(F(3, 2), 10), 1):
        p = (x0 + n * w, y(total))
        colour = ORANGE if slip > 0 else BLUE
        s.line(*old, *p, colour, 3)
        s.dot(*p, colour, 4)
        name = ('+' if slip > 0 else '−') + ('1' if abs(slip) == 1 else f'1/{abs(slip).denominator}')
        s.text(p[0] + (14 if n == 1 else 0), p[1] + (24 if n not in (3, 9) else -10), name, colour, size=14, bold=True)
        s.text(p[0], y0 + 20, n, size=14)
        old = p
    s.text(x0 + 290, y0 + 46, t['used'], size=15)
    s.text(20, 28, t['total'], at='start', size=15)
    return s


def pen(t, num):
    s = Sheet(700, 210)
    f = lambda x: 120 - 60 * ((x - 60) / 580) ** 2 + 22 * ((x - 60) / 580)
    s.curve([(x, f(x)) for x in range(60, 373, 4)], INK, 3)
    s.curve([(x, f(x)) for x in range(388, 641, 4)], INK, 3)
    s.ring(380, f(380), 7, colour=ORANGE, width=2.4, dash='')
    s.text(380, f(380) - 24, t['hole'], ORANGE, size=16, bold=True)
    s.arrow(230, 158, 330, 158, GREY, 2)
    s.text(280, 182, t['left'], size=15)
    s.arrow(430, 158, 530, 158, GREY, 2)
    s.text(480, 182, t['right'], size=15)
    return s


def draw(lang, t, num):
    for i, make in enumerate((books, strip, steered, pen)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
