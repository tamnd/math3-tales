"""The six pictures of D1 15.7, drawn from the numbers of sums.py."""
from itertools import combinations
from math import cos, log10, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import DULL, GOOD, QUARRELS, SIZES, SPLIT, mean_dull

TEXT = {
    'en': dict(seat='number of seatings', parted='quarrels parted', mean='mean', table=['this table', 'the other table'], plans='number of plans', dull='dull groups of four',
               weather='weather', fish='fish', bad='one dull group', good='no dull group', group='guests in a group', number='mean number of dull groups', must='a plan must exist', silent='the method says nothing',
               road=[('The mean', 'not all lie below it'), ('Quarrels', 'at least 4 of 7'), ('Dull groups', 'mean 0.47: some plan has 0'),
                     ('23 guests', 'mean 0.234: a plan exists'), ('253 coins', 'a likely plan, not checked'), ('Mean above 1', 'no answer at all')],
               titles=['Columns 2, 2, 12, 12, 18, 18 for 0 to 5 parted quarrels, with the mean 3.5', 'Six musicians at two tables; five quarrels go across, two stay at one table',
                       'Columns for 0, 1, 2 and more dull groups; the column at 0 has 22484 plans', 'Six guests with 15 lines in two colours: left four guests joined by blue lines only, right two threes',
                       'Dots on a ladder of powers of ten for groups of 4 to 8; 7 and 8 lie below 1', 'Six boxes with arrows: the mean, quarrels, dull groups, 23 guests, 253 coins, mean above 1']),
    'vi': dict(seat='số cách xếp chỗ', parted='số mối bất hòa được tách', mean='trung bình', table=['bàn này', 'bàn kia'], plans='số sơ đồ', dull='số nhóm tẻ bốn người',
               weather='thời tiết', fish='giá cá', bad='một nhóm tẻ', good='không có nhóm tẻ', group='số người trong nhóm', number='số nhóm tẻ trung bình', must='phải có sơ đồ', silent='cách làm này không nói gì',
               road=[('Trung bình', 'không thể đều ở dưới'), ('Mối bất hòa', 'ít nhất 4 trong 7'), ('Nhóm tẻ', '0,47: có sơ đồ được 0'),
                     ('23 khách', '0,234: phải có sơ đồ'), ('253 đồng xu', 'dễ tốt, chưa kiểm tra'), ('Lớn hơn 1', 'chẳng có câu trả lời')],
               titles=['Các cột 2, 2, 12, 12, 18, 18 cho 0 đến 5 mối bất hòa được tách, trung bình là 3,5', 'Sáu nhạc công ở hai bàn; năm mối bất hòa bắc ngang, hai mối còn chung bàn',
                       'Các cột cho 0, 1, 2 nhóm tẻ và nhiều hơn; cột ở số 0 có 22484 sơ đồ', 'Sáu khách với 15 đoạn nối hai màu: bên trái bốn khách chỉ nối bằng nét xanh, bên phải là hai bộ ba',
                       'Các chấm trên thang lũy thừa của mười cho nhóm 4 đến 8 người; 7 và 8 nằm dưới 1', 'Sáu ô nối bằng mũi tên: trung bình, mối bất hòa, nhóm tẻ, 23 khách, 253 đồng xu, lớn hơn 1']),
}


def seatings(t, num):
    s = Sheet(700, 310)
    base = 230
    for k in range(6):
        n, x = SPLIT[k], 90 + k * 95
        s.rect(x, base - n * 9.5, 62, n * 9.5, ORANGE if k > 3 else BLUE, None, opacity=.55 if k > 3 else .4, r=2)
        s.text(x + 31, base - n * 9.5 - 8, num(n), size=15)
        s.text(x + 31, base + 24, num(k), bold=True)
    s.line(60, base, 670, base, INK, 1.5)
    x = 90 + 3.5 * 95 + 31
    s.line(x, 36, x, base + 40, INK, 1.5, dash='5 5')
    s.text(x, 26, f"{t['mean']} {num(3.5, 1)}", bold=True)
    s.text(x, base + 64, t['parted'], size=15)
    s.text(60, 26, t['seat'], at='start', size=15)
    return s


def tables(t, num):
    s = Sheet(700, 300)
    seat = {0: 0, 1: 0}
    P = {}
    for i, side in enumerate(GOOD):
        P[i] = (190 + 320 * side, 80 + 76 * seat[side])
        seat[side] += 1
    for side in (0, 1):
        s.rect(130 + 320 * side, 44, 120, 224, SAND, GREY, 1.5, r=16)
        s.text(190 + 320 * side, 26, t['table'][side], bold=True)
    for a, b in QUARRELS:
        if GOOD[a] == GOOD[b]:
            ((x1, y1), (x2, y2)) = P[a], P[b]
            bend = 0 if abs(y1 - y2) < 100 else 46
            s.path(f'M{x1} {y1} Q{x1 + (bend if GOOD[a] else -bend)} {(y1 + y2) / 2} {x2} {y2}', None, INK, 2.5, extra='stroke-dasharray="7 6"')
        else:
            s.line(*P[a], *P[b], ORANGE, 3)
    for i, (x, y) in P.items():
        s.dot(x, y, BLUE, 15)
        s.add(f'<text x="{x}" y="{y + 5.5}" text-anchor="middle" font-size="16" font-weight="bold" fill="#fff">{"ABCDEF"[i]}</text>')
    return s


def plans(t, num):
    s = Sheet(700, 320)
    base = 240
    bars = [(str(k), DULL[k]) for k in range(4)] + [('4+', sum(n for k, n in DULL.items() if k > 3))]
    for k, (name, n) in enumerate(bars):
        x = 110 + k * 112
        s.rect(x, base - n / 120, 74, max(n / 120, 2), ORANGE if k == 0 else BLUE, None, opacity=.55 if k == 0 else .4, r=2)
        s.text(x + 37, base - n / 120 - 9, str(n), size=15)
        s.text(x + 37, base + 24, name, bold=True)
    s.line(80, base, 670, base, INK, 1.5)
    x = 110 + 37 + 112 * 15 / 32
    s.line(x + 6, 40, x + 6, base + 40, INK, 1.5, dash='5 5')
    s.text(x + 16, 46, f"{t['mean']} {num(15 / 32, 2)}", at='start', bold=True)
    s.text(420, base + 62, t['dull'], size=15)
    s.text(20, 26, t['plans'], at='start', size=15)
    return s


def six(t, num):
    s = Sheet(700, 340)
    for cx, blue, name in ((180, None, t['bad']), (520, [0, 1, 0, 1, 0, 1], t['good'])):
        P = [(cx + 112 * sin(2 * pi * i / 6 + pi / 6), 140 - 112 * cos(2 * pi * i / 6 + pi / 6)) for i in range(6)]
        four = {0, 5, 1, 4}
        for a, b in combinations(range(6), 2):
            weather = {a, b} <= four if blue is None else blue[a] != blue[b]
            s.line(*P[a], *P[b], BLUE if weather else ORANGE, 3.5 if weather else 2.5, dash=None if weather else '7 5')
        for x, y in P:
            s.dot(x, y, INK, 8)
        s.text(cx, 290, name, bold=True)
    s.line(210, 322, 250, 322, BLUE, 3.5)
    s.text(258, 327, t['weather'], at='start', size=15)
    s.line(380, 322, 420, 322, ORANGE, 2.5, dash='7 5')
    s.text(428, 327, t['fish'], at='start', size=15)
    return s


def ladder(t, num):
    s = Sheet(700, 370)
    X, Y = (lambda k: 130 + (k - 4) * 80), (lambda m: 180 - 48 * log10(m))
    s.rect(90, 180, 400, 130, BLUE, None, opacity=.14)
    s.line(90, 180, 490, 180, INK, 2)
    s.line(90, 44, 90, 310, INK, 1.5)
    for m, w in ((100, '100'), (10, '10'), (1, '1'), (.1, num(.1, 1)), (.01, num(.01, 2))):
        s.line(85, Y(m), 90, Y(m), INK, 1.2)
        s.text(80, Y(m) + 5, w, at='end', size=15)
    for k in SIZES:
        m = float(mean_dull(23, k))
        s.dot(X(k), Y(m), INK if m > 1 else BLUE, 7)
        s.text(X(k) + 13, Y(m) + (-6 if m > 1 else 18 if k == 7 else -8), num(m, 1 if m > 1 else 3 if m > .1 else 4), at='start' if k < 8 else 'end', size=15, bold=True)
        s.text(X(k), 333, num(k), bold=True)
    s.text(290, 360, t['group'], size=15)
    s.text(20, 24, t['number'], at='start', size=15)
    s.text(505, 120, t['silent'], at='start', size=15)
    s.text(505, 250, t['must'], at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 218)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((seatings, tables, plans, six, ladder, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
