"""The eight pictures of D1 7.2, drawn from the cards that sums.py finds peg by peg."""
import sys
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CHANGE, DOUBLE, FIB, ONES, PATTERNS, SECOND, TOTALS, UNIT, WATER

sys.path.append(str(Path(__file__).parents[1]))
from washing import key, washing

GREEN, GOLD = '#398d76', '#e3b62f'
TEXT = {
    'en': dict(
        ones='line S', twin='line xS', rest='S − xS', kitchen='kitchen', salt='salt', b='line B', xb='line x · B', always='always 0', need='1 is needed here',
        step='step {}', today='new on this day', before='from the days before', known='already there', new='new', signs=['2x', '−x', 'x²'], places='in the place of x:',
        zero='peg 0', bad='1 + x in the place of x', good='2x in the place of x', noend='no end',
        days=['Thu', 'Fri', 'Sat', 'Sun', 'Mon'], each='each day', meter='on the meter', go='divide by 1 − x', back='multiply by 1 − x',
        colours=['white', 'blue', 'yellow'],
        road=[('A line and its twin', 'only one card is left'), ('The label 1/(1 − x)', 'the inverse'), ('Peg by peg', 'if the first card is not 0'),
              ('Put in 2x', 'powers of 2'), ('Divide by 1 − x', 'running totals'), ('Do it k times', 'shirts in k colours')],
        titles=['Three lines: ones from peg 0, ones from peg 1, and their difference 1, 0, 0, 0',
                'The line B with question marks and the line x times B, which has a 0 on peg 0. A card before peg 0 would be in the kitchen',
                'Four pictures of one line that is filled: 1; then 1, 1; then 1, 1, 2; then 1, 1, 2, 3',
                'Three lines: 1, 2, 4, 8, 16, 32; then 1, minus 1, 1, minus 1; then 1, 0, 1, 0',
                'Two tables of powers. With 1 + x each power has a 1 on peg 0. With 2x the powers lie on a diagonal',
                'Bars for the water of each day, 3, 1, 4, 1, 5, and for the totals 3, 4, 8, 9, 14',
                'Ten rows with three shirts and two sticks, one row for each way to colour the shirts',
                'Six steps: the twin, the label, peg by peg, put in 2x, running totals, k colours']),
    'vi': dict(
        ones='dây S', twin='dây xS', rest='S − xS', kitchen='bếp', salt='muối', b='dây B', xb='dây x · B', always='luôn là 0', need='ở đây cần số 1',
        step='bước {}', today='thêm trong ngày', before='từ những ngày trước', known='đã có', new='mới', signs=['2x', '−x', 'x²'], places='đặt vào chỗ của x:',
        zero='kẹp 0', bad='đặt 1 + x vào chỗ của x', good='đặt 2x vào chỗ của x', noend='không dứt',
        days=['T5', 'T6', 'T7', 'CN', 'T2'], each='mỗi ngày', meter='trên đồng hồ', go='chia cho 1 − x', back='nhân với 1 − x',
        colours=['trắng', 'xanh', 'vàng'],
        road=[('Dây và bản sao', 'chỉ còn một tấm thẻ'), ('Nhãn 1/(1 − x)', 'nghịch đảo'), ('Từng kẹp một', 'nếu thẻ đầu khác 0'),
              ('Thay x bằng 2x', 'các lũy thừa của 2'), ('Chia cho 1 − x', 'tổng dồn'), ('Làm k lần', 'áo có k màu')],
        titles=['Ba sợi dây: các số 1 từ kẹp số 0, các số 1 từ kẹp số 1, và hiệu của chúng 1, 0, 0, 0',
                'Dây B với các dấu hỏi và dây x nhân B có số 0 ở kẹp số 0. Tấm thẻ đứng trước kẹp số 0 sẽ nằm trong bếp',
                'Bốn hình của một dây được điền dần: 1; rồi 1, 1; rồi 1, 1, 2; rồi 1, 1, 2, 3',
                'Ba sợi dây: 1, 2, 4, 8, 16, 32; rồi 1, trừ 1, 1, trừ 1; rồi 1, 0, 1, 0',
                'Hai bảng lũy thừa. Với 1 + x, lũy thừa nào cũng có số 1 ở kẹp số 0. Với 2x, các số nằm trên đường chéo',
                'Cột nước của từng ngày, 3, 1, 4, 1, 5, và của tổng dồn 3, 4, 8, 9, 14',
                'Mười hàng, mỗi hàng ba chiếc áo và hai cái que, ứng với mười cách tô màu',
                'Sáu bước: bản sao, cái nhãn, từng kẹp một, thay bằng 2x, tổng dồn, k màu']),
}


def twin(t, num):
    s = Sheet(700, 330)
    at = washing(s, 180, 46, ONES[:7], 66, name=t['ones'], hot=(0,))
    washing(s, 180, 142, [0] + ONES[:6], 66, name=t['twin'], colour=ORANGE)
    s.line(80, 206, 640, 206, GREY, 1.2)
    washing(s, 180, 252, UNIT[:7], 66, name=t['rest'], colour=GREEN, hot=(0,))
    for k in range(7):
        s.text(at(k), 112, '−', bold=True, size=18)
    return s


def kitchen(t, num):
    s = Sheet(700, 300)
    s.rect(20, 14, 190, 272, SAND, None, 0, 8)
    s.text(115, 40, t['kitchen'], italic=True)
    s.rect(210, 14, 12, 272, '#d8b98a', INK, 1.2)
    at = washing(s, 290, 82, ['?'] * 5, 76, name='', post=False)
    washing(s, 290, 214, [0] + ['?'] * 4, 76, name='', post=False, colour=ORANGE, hot=(0,))
    s.text(120, 108, t['b'], bold=True)
    s.text(60, 240, t['xb'], bold=True)
    for k in range(4):
        s.arrow(at(k) + 10, 128, at(k + 1) - 10, 192, GREY, 1.8, head=9)
    s.rect(140, 150, 38, 32, '#fff', INK, 1.6, 3)
    s.text(159, 171, '1', bold=True)
    s.arrow(182, 170, 266, 226, INK, 2, '6 5', 10)
    s.text(118, 172, '−1', size=14)
    s.text(290, 274, t['always'], size=14, italic=True)
    s.path('M62 142h22l4 34h-30z', '#fff', INK, 1.5)
    s.text(73, 196, t['salt'], size=14)
    return s


def filling(t, num):
    s = Sheet(700, 376)
    for row in range(4):
        y = 40 + row * 91
        cards = FIB[:row + 1] + ['?'] * (4 - row)
        hot = (row,)
        at = washing(s, 210, y, cards, 88, hot=hot, hot_colour=ORANGE, dim=tuple(range(row + 1, 5)))
        s.text(136, y + 30, t['step'].format(row), at='end', bold=True)
        if row >= 2:
            s.path(f'M{at(row - 2)} {y + 44}q{88} 26 {at(row) - at(row - 2)} 0', stroke=ORANGE, width=2)
            s.path(f'M{at(row - 1)} {y + 44}q44 12 {at(row) - at(row - 1)} 0', stroke=ORANGE, width=2)
        elif row == 1:
            s.path(f'M{at(0)} {y + 44}q44 14 88 0', stroke=ORANGE, width=2)
    return s


def three(t, num):
    s = Sheet(700, 310)
    s.text(150, 20, t['places'], at='end', size=14, italic=True)
    for k, (line, colour) in enumerate(((DOUBLE, BLUE), (CHANGE, ORANGE), (SECOND, GREEN))):
        washing(s, 210, 52 + k * 94, [str(c).replace('-', '−') for c in line[:7]], 64, name=t['signs'][k], colour=colour, hot=tuple(i for i in range(7) if line[i]))
    return s


def powers(t, num):
    s = Sheet(700, 312)
    rows = [[1, 0, 0, 0], [1, 1, 0, 0], [1, 2, 1, 0], [1, 3, 3, 1]]
    good = [[1, 0, 0, 0], [0, 2, 0, 0], [0, 0, 4, 0], [0, 0, 0, 8]]
    for x0, table, head, names in ((96, rows, t['bad'], ['1', '1 + x', '(1 + x)²', '(1 + x)³']), (440, good, t['good'], ['1', '2x', '(2x)²', '(2x)³'])):
        s.text(x0 + 90, 26, head, bold=True)
        for j in range(4):
            s.text(x0 + 22 + j * 46, 58, j, size=14)
        s.rect(x0 - 2, 66, 48, 200, ORANGE, None, 0, 6, .14)
        for i, row in enumerate(table):
            s.text(x0 - 12, 92 + i * 44, names[i], at='end', size=15)
            for j, v in enumerate(row):
                s.cell(x0 + 2 + j * 46, 70 + i * 44, 40, 36, v, BLUE if v else PALE, .2 if v else .5, INK if v else GREY, bool(v))
        s.text(x0 + 22 + 46, 258, '⋮', size=20)
        s.text(x0 + 22, 258, '⋮', size=20)
    s.text(118, 290, '1 + 1 + 1 + 1 + ⋯', size=15, bold=True, at='middle')
    s.text(206, 290, t['noend'], at='start', size=14, italic=True)
    s.text(462, 290, '1 + 0 + 0 + 0 + ⋯ = 1', size=15, bold=True)
    return s


def water(t, num):
    s = Sheet(700, 350)
    base, u = 262, 14
    for x0, values, head, colour in ((40, WATER, t['each'], BLUE), (430, TOTALS, t['meter'], ORANGE)):
        s.text(x0 + 110, 28, head, bold=True)
        s.line(x0 - 6, base, x0 + 226, base, GREY, 1.5)
        for k, v in enumerate(values):
            x = x0 + k * 45
            if colour == ORANGE and k:
                s.rect(x + 2, base - TOTALS[k - 1] * u, 36, TOTALS[k - 1] * u, colour, opacity=.35)
                s.rect(x + 2, base - v * u, 36, WATER[k] * u, colour, opacity=.85)
            else:
                s.rect(x + 2, base - v * u, 36, v * u, colour, opacity=.85)
            s.text(x + 20, base - v * u - 8, v, bold=True)
            s.text(x + 20, base + 22, t['days'][k], size=14)
    key(s, 440, 314, ORANGE, t['today'], .85)
    key(s, 440, 338, ORANGE, t['before'], .35)
    s.arrow(290, 128, 412, 128, INK, 2)
    s.text(350, 114, t['go'], size=14)
    s.arrow(412, 188, 290, 188, INK, 2)
    s.text(350, 212, t['back'], size=14)
    return s


def shirt(s, x, y, colour):
    s.path(f'M{x - 7} {y - 11}l7 4l7 -4l10 7l-5 7l-4 -2v13h-16v-13l-4 2l-5 -7z', colour, INK, 1.2)


def sticks(t, num):
    s = Sheet(700, 330)
    fills = ['#ffffff', '#7fb0e0', GOLD]
    for n, places in enumerate(PATTERNS):
        x0, y = 70 + (n // 5) * 330, 34 + (n % 5) * 50
        s.rect(x0 - 30, y - 21, 270, 42, SAND, None, 0, 6)
        colour = 0
        for p in range(5):
            x = x0 + p * 50
            if p in places:
                s.rect(x - 3, y - 17, 6, 34, INK, r=2)
                colour += 1
            else:
                shirt(s, x, y, fills[colour])
    for k, x in enumerate((180, 310, 430)):
        s.rect(x, 292, 16, 16, fills[k], INK, 1.2, 2)
        s.text(x + 24, 305, t['colours'][k], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (twin, kitchen, filling, three, powers, water, sticks, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
