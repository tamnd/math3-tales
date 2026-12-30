"""The pictures of N1 7.6: the slanted tea, the cork, the starts of the sledge, the ladder."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import slope_of_tea, start

TEXT = {
    'en': dict(titles=['Three cups of tea on a sledge that goes to the right', 'The distance, the speed and the acceleration of the cork', 'Three starts, each with its position, its speed and its second derivative', 'The fourth start, with a joint at 0', 'The ladder of smoothness', 'The steps of the tale'],
               cups=('open road', 'start', 'stop'), change=('the speed stays the same', '2 m/s more each second', '2 m/s less each second'), way='distance (m)', speed='speed (m/s)', acc='acceleration (m/s²)', time='time (s)',
               boxes=('letter box 1', 'letter box 2', 'letter box 3'), rows=('position', 'speed', 'second derivative'), rungs=('no jump', 'the first derivative has no jump', 'the second derivative has no jump', 'polynomials'), starts=('start 1', 'starts 2 and 4', 'start 3', 'all the way up'), road=[
                   ('The tea', 'the speed of the speed'), ('Three starts', 'the corner moves down'), ('A joint', 'the quotient at each order'), ('Go on', 'to 0, or without end'),
                   ('The ladder', 'how smooth it is'), ('What for?', 'forces and rails')]),
    'vi': dict(titles=['Ba chén trà trên xe trượt đang đi sang phải', 'Quãng đường, tốc độ và gia tốc của nút bấc', 'Ba lần khởi hành, với vị trí, vận tốc và đạo hàm cấp hai', 'Lần khởi hành thứ tư, có chỗ nối tại 0', 'Cái thang của độ trơn', 'Các bước của câu chuyện'],
               cups=('đường trường', 'khởi hành', 'dừng'), change=('tốc độ không đổi', 'mỗi giây tăng 2 m/s', 'mỗi giây giảm 2 m/s'), way='quãng đường (m)', speed='tốc độ (m/s)', acc='gia tốc (m/s²)', time='thời gian (s)',
               boxes=('thùng thư 1', 'thùng thư 2', 'thùng thư 3'), rows=('vị trí', 'vận tốc', 'đạo hàm cấp hai'), rungs=('không có bước nhảy', 'đạo hàm cấp một không nhảy', 'đạo hàm cấp hai không nhảy', 'đa thức'), starts=('lần 1', 'lần 2 và lần 4', 'lần 3', 'lên tới cùng'), road=[
                   ('Chén trà', 'tốc độ của tốc độ'), ('Ba lần khởi hành', 'điểm gãy lùi một hàng'), ('Chỗ nối', 'tính tỉ số ở mỗi cấp'), ('Đi tiếp', 'về 0, hoặc không hết'),
                   ('Cái thang', 'trơn đến mức nào'), ('Để làm gì?', 'lực và đường ray')]),
}


def cups(s, lang, t, num):
    for i, a in enumerate((0, 2, -2)):
        cx, top, w, h = 125 + 225 * i, 40, 120, 96
        k = float(slope_of_tea(a))
        y = 78
        wall = lambda v: w / 2 - 14 * (v - top) / h
        lh, rh = y - k * w / 2, y + k * w / 2
        s.poly([(cx - wall(lh), lh), (cx + wall(rh), rh), (cx + w / 2 - 14, top + h), (cx - w / 2 + 14, top + h)], '#b5651d', None, 0, .55)
        s.line(cx - wall(lh), lh, cx + wall(rh), rh, '#7a3d0c', 3)
        s.line(cx - w / 2 - 6, y, cx + w / 2 + 6, y, GREY, 1.3, '5 4')
        s.path(f'M{cx - w / 2} {top}L{cx - w / 2 + 14} {top + h}H{cx + w / 2 - 14}L{cx + w / 2} {top}', 'none', INK, 3)
        s.path(f'M{cx - w / 2 - 14} {top + h + 5}H{cx + w / 2 + 20}q14 0 14 -16', 'none', '#7a5a3c', 6)
        s.text(cx, 176, t['cups'][i], bold=True)
        s.text(cx, 200, t['change'][i], size=15)
    s.arrow(290, 226, 410, 226, ORANGE, 3)


def frame(s, x, y, w, h, name='', at='start'):
    s.arrow(x, y, x + w, y, GREY, 1.4, head=7)
    s.arrow(x, y, x, y - h, GREY, 1.4, head=7)
    if name:
        s.text(x + 10, y - h + 8, name, INK, at='start', size=15)


def cork(s, lang, t, num):
    k = 42
    for i, (name, f, unit, top) in enumerate(((t['way'], lambda v: v * v / 10, 9, 10), (t['speed'], lambda v: v / 5, 40, 2), (t['acc'], lambda v: 1 / 5, 200, .2))):
        y = 126 + 128 * i
        frame(s, 100, y, 12 * k - 40, 112, name)
        for v in range(0, 11, 2):
            s.line(100 + k * v, y, 100 + k * v, y + 5, GREY, 1.3)
        s.line(100, y - unit * top, 100 + 10 * k, y - unit * top, PALE, 1.2)
        s.text(90, y - unit * top + 5, num(top), GREY, at='end', size=14)
        s.curve([(100 + k * v / 5, y - unit * f(v / 5)) for v in range(51)], (BLUE, ORANGE, INK)[i], 3.5)
    for v in range(0, 11, 2):
        s.text(100 + k * v, 402, v, GREY, size=14)
    s.text(100 + 11.2 * k, 402, t['time'], at='start', size=15)


def pieces(s, k, order, x0, y0, ux, uy, first, last, colour):
    """The graph of one start in two pieces, before 0 and after 0, with a ring or a dot at a jump."""
    e = 1e-9
    n = 60
    before = [first * (1 - i / n) for i in range(n + 1)]
    after = [last * i / n for i in range(n + 1)]
    value = lambda v: float(start(k, v)[order])
    s.curve([(x0 + ux * v, y0 - uy * value(min(v, -e))) for v in before], colour, 3.5)
    s.curve([(x0 + ux * v, y0 - uy * value(max(v, e))) for v in after], colour, 3.5)
    a, b = value(-e), value(e)
    if abs(a - b) > .01:
        for v in (a, b):
            s.ring(x0, y0 - uy * v, 5, colour=ORANGE, width=2.5, dash='')
    return a, b


def starts(s, lang, t, num):
    for i in range(3):
        x0 = 216 + 180 * i
        s.text(x0 + 24, 24, t['boxes'][i], bold=True)
        for order in range(3):
            y0 = 126 + 112 * order
            s.arrow(x0 - 56, y0, x0 + 108, y0, GREY, 1.4, head=7)
            s.arrow(x0, y0 + 8, x0, y0 - 88, GREY, 1.4, head=7)
            pieces(s, i + 1, order, x0, y0, 50, 18, -1, 1.9, BLUE)
            if order == i:
                s.dot(x0, y0, ORANGE, 6)
            if order > i + 1:
                s.rect(x0 - 56, y0 - 86, 166, 96, 'white', None, 0, 0, .55)
    for order in range(3):
        s.text(20, 100 + 112 * order, t['rows'][order], at='start', bold=True, size=15)


def fourth(s, lang, t, num):
    for order, (uy, y0) in enumerate(((22, 176),) * 3):
        x0 = 122 + 228 * order
        s.arrow(x0 - 100, y0, x0 + 96, y0, GREY, 1.4, head=7)
        s.arrow(x0, y0 + 96, x0, y0 - 134, GREY, 1.4, head=7)
        s.text(x0, 28, t['rows'][order], bold=True)
        last = (1.7, 1.33, .95)[order]
        pieces(s, 4, order, x0, y0, 45, uy, -2, last, BLUE)
        if order < 2:
            s.dot(x0, y0, ORANGE, 6)
        for v in ((4,), (-4, 4), (2,))[order]:
            s.line(x0 - 4, y0 - uy * v, x0 + 4, y0 - uy * v, GREY, 1.5)
            s.text(x0 + (12 if order < 2 else -12), y0 - uy * v + (5 if order < 2 else -8), num(v), GREY, at='start' if order < 2 else 'end', size=14)
        s.text(x0 + 88, y0 + 22, 't', GREY, italic=True)


def ladder(s, lang, t, num):
    left, right = 130, 270
    for x in (left, right):
        s.line(x, 330, x, 16, '#7a5a3c', 8)
    for i, name in enumerate(('C⁰', 'C¹', 'C²', 'C^∞')):
        y = 300 - 78 * i - (20 if i == 3 else 0)
        s.line(left - 4, y, right + 4, y, '#7a5a3c', 8)
        s.text(98, y + 7, 'C∞' if i == 3 else name, at='end', size=20, bold=True)
        s.text(300, y - 4, t['starts'][i], ORANGE, at='start', bold=True)
        s.text(300, y + 17, t['rungs'][i], at='start')
    for y in (102, 92, 82):
        s.dot(200, y, GREY, 2.5)
    s.add(kit.cat(200, 296, 1.1))
    s.add(kit.person('oliver', 600, 330, 1.2, look=-1))


def road(s, lang, t, num):
    s.road(t['road'])


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((cups, 246), (cork, 414), (starts, 366), (fourth, 290), (ladder, 344), (road, 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
