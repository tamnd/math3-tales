"""The pictures of 5.6: the lamp across the water, three sums and then five, the row above, two boots on a chalk line, the hailstorm."""
from math import comb

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DAMAGED, PARTIAL, S, unlucky

SORTER = ('edmund', dict(coat='#3c4f63', hair='#8f8a82'))
CHALK = '#efe9dc'

TEXT = {
    'en': dict(
        titles=['A lamp on the quay and a boat in the harbour', 'Three sums before six o’clock', 'The numbers split into the row above', 'Two boots on a chalk line', 'All five sums and the true number', 'Ten letters from the hailstorm', 'The road from the signal book to the boots'],
        have='has a sign', no='has no sign', all_of='all of these faults', one_of='at least one fault', after='after step', most='at most', least='at least', true='the true number: 390', ten='only ten letters are there', row='the row of 4', left='what is left', boxes='boxes of a hundred envelopes',
        road=[('The lamp', '31 questions, 30 minutes'), ('Cut off', '608, 301, 414'), ('One letter', '3, 0, 1'), ('The row above', '1, −3, 3, −1, 0'), ('Two boots', 'from 301 to 414'), ('The hailstorm', '50, −50, 50, 0, 10')]),
    'vi': dict(
        titles=['Ngọn đèn trên bến và con tàu ngoài cảng', 'Ba kết quả trước sáu giờ', 'Tách các số thành hàng phía trên', 'Đôi ủng trên vạch phấn', 'Cả năm kết quả và số thật', 'Mười lá thư qua trận mưa đá', 'Con đường từ sổ tín hiệu đến đôi ủng'],
        have='có tín hiệu', no='không có tín hiệu', all_of='mắc tất cả các lỗi này', one_of='mắc ít nhất một lỗi', after='sau bước', most='nhiều nhất', least='ít nhất', true='số thật: 390', ten='chỉ có mười lá thư', row='hàng của số 4', left='còn lại', boxes='hộp một trăm phong bì',
        road=[('Ngọn đèn', '31 câu hỏi, 30 phút'), ('Dừng giữa chừng', '608, 301, 414'), ('Một lá thư', '3, 0, 1'), ('Hàng phía trên', '1, −3, 3, −1, 0'), ('Đôi ủng', 'từ 301 đến 414'), ('Trận mưa đá', '50, −50, 50, 0, 10')]),
}


def lamp(s, x, y, k=1.0):
    s.dot(x, y, '#fff3c4', 17 * k)
    s.rect(x - 8 * k, y - 10 * k, 16 * k, 20 * k, '#f4c542', INK, 1.5, r=2)
    s.poly([(x - 11 * k, y - 10 * k), (x + 11 * k, y - 10 * k), (x, y - 20 * k)], '#6a5a3a', INK, 1.3)
    s.rect(x - 11 * k, y + 10 * k, 22 * k, 5 * k, '#6a5a3a', INK, 1.2)


def harbour(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 150, '#f3d9b8')
    s.rect(0, 150, 700, 180, '#8fb6c6')
    for x, y in ((330, 200), (430, 180), (610, 226), (380, 262), (520, 286), (640, 178)):
        s.path(f'M{x} {y} q8 -6 16 0 t16 0', stroke='#fff', width=2)
    s.rect(0, 250, 300, 80, '#b9a88a', INK, 1.4)
    for x in (60, 130, 200, 270):
        s.line(x, 250, x, 330, '#9a896c', 1.5)
    # the big boat with its lamp
    s.poly([(420, 168), (660, 168), (630, 212), (446, 212)], '#7a3b2e', INK, 1.6)
    s.rect(560, 122, 66, 46, '#f7f3ea', INK, 1.4)
    s.rect(580, 84, 22, 38, '#c98a3a', INK, 1.4)
    for x in (576, 606):
        s.dot(x, 144, '#8fb6c6', 6)
    s.line(478, 168, 478, 84, INK, 3)
    lamp(s, 478, 76, .8)
    # the rowing boat
    s.poly([(316, 292), (404, 292), (392, 312), (328, 312)], '#b98a5a', INK, 1.4)
    s.line(338, 278, 376, 320, '#6a4a2a', 3)
    # the people on the quay
    s.add(kit.person('alice', 52, 306, .95, 1, 10), kit.person('oliver', 122, 306, .95, 1, 0), kit.person(SORTER, 210, 300, 1, 1, 40))
    lamp(s, 247, 192, 1)
    s.add(kit.cat(278, 252, .7, look=1))
    # what the signal book knows
    for x, w, head, words, c in ((14, 180, t['have'], t['all_of'], BLUE), (206, 180, t['no'], t['one_of'], ORANGE)):
        s.rect(x, 14, w, 60, '#fff', INK, 1.4, r=4)
        s.text(x + w / 2, 38, words, INK, size=15)
        s.text(x + w / 2, 62, head, c, size=15, bold=True)
    return s


def chart(sheet, values, X, Y, clock=None, shade=None):
    """The sums after each step as dots, joined by arrows."""
    s = sheet
    for i, v in enumerate(values):
        c = BLUE if i % 2 == 0 else ORANGE
        if i:
            s.line(X(i - 1), Y(values[i - 1]), X(i), Y(v), GREY, 1.8, '5 5')
    for i, v in enumerate(values):
        c = BLUE if i % 2 == 0 else ORANGE
        s.dot(X(i), Y(v), c, 7)
        s.text(X(i), Y(v) + (-14 if i % 2 == 0 else 26), str(v).replace('-', '−'), c, bold=True, size=18)


def three(t, num):
    s = Sheet(700, 300)
    X, Y = (lambda i: 190 + i * 160), (lambda v: 250 - v * .32)
    for v in (0, 200, 400, 600):
        s.line(110, Y(v), 640, Y(v), PALE if v else INK, 1.3)
        s.text(98, Y(v) + 5, v, INK, 'end')
    chart(s, PARTIAL[:3], X, Y)
    for i in range(3):
        s.text(X(i), 280, f"5:{35 + 10 * i}")
    return s


def above(t, num):
    s = Sheet(700, 250)
    low, high = [comb(4, j) for j in range(5)], [comb(3, j) for j in range(4)]
    X = lambda j: 190 + j * 104
    s.text(118, 50, t['row'], INK, 'end', bold=True, size=15)
    s.text(118, 206, t['left'], INK, 'end', bold=True, size=15)
    for j, v in enumerate(low):
        s.cell(X(j) - 36, 26, 72, 36, ('' if not j else '− ' if j % 2 else '+ ') + str(v), SAND, 1, INK, True)
        parts = [high[j - 1] if j else 0, high[j] if j < 4 else 0]
        for i, p in enumerate(parts):
            if p:
                x = X(j) + (-22 if i == 0 else 22)
                s.line(X(j), 62, x, 88, GREY, 1.3)
                s.cell(x - 17, 88, 34, 34, p, PALE, 1, INK, True)
        if j < 4:
            # the right part of this number and the left part of the next one cancel
            x1, x2 = X(j) + 22, X(j + 1) - 22
            s.path(f'M{x1} 126 q0 20 {(x2 - x1) / 2} 20 q{(x2 - x1) / 2} 0 {(x2 - x1) / 2} -20', stroke=ORANGE, width=2.2)
        rest = sum((-1) ** i * low[i] for i in range(j + 1))
        s.cell(X(j) - 30, 182, 60, 38, str(rest).replace('-', '−'), BLUE if rest else '#fff', 1, '#fff' if rest else INK, True)
        s.arrow(X(j), 152, X(j), 178, INK, 1.6)
    return s


def boot(s, x, y, flip=1):
    """A boot with its heel exactly on x and its toes away from the truth."""
    s.path(f'M{x} {y - 74} h{20 * flip} v46 q{4 * flip} 10 {16 * flip} 13 q{7 * flip} 4 {5 * flip} 15 h{-41 * flip} z', '#3b3a36', INK, 1.6)
    s.rect(min(x, x + 20 * flip) - 2, y - 80, 24, 10, '#5d5a52', INK, 1.2)
    s.line(x, y - 8, x, y + 14, ORANGE, 4)


def asleep(s, x, y):
    ink = '#26262b'
    s.path(f'M{x - 34} {y} q-6 -30 28 -32 q36 -2 38 32 z', ink)
    s.dot(x - 24, y - 12, ink, 12)
    s.poly([(x - 35, y - 19), (x - 33, y - 32), (x - 25, y - 23)], ink)
    s.poly([(x - 24, y - 23), (x - 16, y - 32), (x - 14, y - 18)], ink)
    s.path(f'M{x + 30} {y - 4} q-22 8 -46 2', stroke='#4a4a52', width=6)
    s.path(f'M{x - 31} {y - 11} q4 3 7 0 M{x - 21} {y - 11} q4 3 7 0', stroke='#e8d9a0', width=1.6)


def boots(t, num):
    s = Sheet(700, 268)
    s.rect(0, 40, 700, 228, '#8a7f72')
    s.rect(0, 40, 700, 6, '#6d6358')
    X = lambda v: 60 + v * .9
    s.line(30, 180, 670, 180, CHALK, 5)
    for v in range(0, 700, 100):
        s.line(X(v), 168, X(v), 192, CHALK, 3)
        s.text(X(v), 216, v, '#fff', size=16)
    for i in range(6):
        x = X(100 * i) + 6
        s.rect(x, 230, 78, 24, SAND, INK, 1.3)
        s.text(x + 39, 247, i + 1, INK, bold=True)
    for v, words, flip, at in ((301, t['least'], -1, -50), (414, t['most'], 1, 50)):
        boot(s, X(v), 178, flip)
        s.text(X(v) + at, 82, words, '#fff', 'end' if flip < 0 else 'start', size=16)
        s.text(X(v) + at, 106, v, '#fff', 'end' if flip < 0 else 'start', size=20, bold=True)
    asleep(s, (X(301) + X(414)) / 2 + 2, 178)
    s.text(350, 26, t['boxes'], INK, size=15)
    return s


def five(t, num):
    s = Sheet(700, 330)
    X, Y = (lambda i: 150 + i * 112), (lambda v: 268 - (v - 280) * .68)
    s.rect(90, Y(414), 570, Y(301) - Y(414), PALE, opacity=.55)
    s.line(90, Y(DAMAGED), 660, Y(DAMAGED), INK, 1.8, '7 5')
    s.text(660, Y(DAMAGED) + 40, t['true'], INK, 'end', bold=True, size=15)
    chart(s, PARTIAL, X, Y)
    for i in range(5):
        s.text(X(i), 306, f"{t['after']} {i + 1}", INK, size=14)
    return s


def hail(t, num):
    s = Sheet(700, 306)
    X, Y = (lambda i: 150 + i * 112), (lambda v: 142 - v * 1.6)
    s.rect(90, Y(10), 570, Y(0) - Y(10), SAND)
    s.line(90, Y(0), 660, Y(0), INK, 1.5)
    s.text(80, Y(0) + 6, 0, INK, 'end')
    s.text(80, Y(10) + 2, 10, INK, 'end')
    chart(s, unlucky(10, 5, 5), X, Y)
    s.text(660, 40, t['ten'], INK, 'end', size=15)
    for i in range(5):
        s.text(X(i), 284, f"{t['after']} {i + 1}", INK, size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert len(S) == 5
    for n, (picture, title) in enumerate(zip((harbour, three, above, boots, five, hail, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
