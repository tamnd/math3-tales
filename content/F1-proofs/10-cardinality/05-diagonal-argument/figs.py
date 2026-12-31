"""The six pictures of F1 10.5, drawn from the numbers of the tale."""
import runpy
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BOOK, MOVED, NEW, SECOND, SIX, changed, digit

H = runpy.run_path(str(Path(__file__).parent.with_name('01-same-size') / 'hotel.py'))
box, sheets, DARK = H['box'], H['sheets'], H['DARK']

TEXT = {
    'en': dict(
        page='page', beat='beat', strike='strike', rest='rest', new='new', mine='new pattern', differ='different here', line='line', number='new number',
        a=('Page k has a beat k', 'this is all that is used'), b=('Do the opposite', 'different from each page'), c=('The new row', 'is on no page'), d=('Does it belong?', 'the question at the end'),
        e=('Drum patterns: yes', 'no list is complete'), f=('Fractions: no', 'the list may be complete'),
        titles=['A table with eight pages and eight beats, full circles for strikes and empty circles for rests',
                'The same table with the diagonal in orange, and below it the new pattern, which is the opposite of the diagonal',
                'Page 6 and the new pattern one below the other, with a frame around beat 6',
                'A table with the new pattern as page 0 and the old pages below it, its diagonal, and another new pattern',
                'Six decimals with the diagonal digit in a frame, and below them 0.455555',
                'Boxes: the beat k of page k and the opposite give a new row. The question if it belongs there has two ways out']),
    'vi': dict(
        page='trang', beat='nhịp', strike='gõ', rest='nghỉ', new='mới', mine='điệu mới', differ='khác nhau ở đây', line='hàng', number='số mới',
        a=('Trang k có nhịp k', 'chỉ dùng đến điều này'), b=('Làm ngược lại', 'khác với từng trang'), c=('Điệu mới', 'không ở trang nào'), d=('Có thuộc về đó không?', 'câu hỏi cuối cùng'),
        e=('Điệu trống: có', 'không danh sách nào đủ'), f=('Phân số: không', 'danh sách có thể đủ'),
        titles=['Bảng tám trang, tám nhịp, chấm đặc là gõ và vòng rỗng là nghỉ',
                'Cũng bảng ấy với đường chéo màu cam, bên dưới là điệu mới, ngược với đường chéo',
                'Trang 6 và điệu mới đặt trên dưới, có khung quanh nhịp 6',
                'Bảng có điệu mới ở trang 0, các trang cũ ở dưới, đường chéo của bảng và một điệu mới nữa',
                'Sáu số thập phân có chữ số trên đường chéo được đóng khung, bên dưới là 0,455555',
                'Các ô: nhịp k của trang k và việc làm ngược lại cho một dãy mới. Câu hỏi nó có thuộc về đó không có hai ngả']),
}


def mark(s, x, y, strike, colour=INK, r=10):
    if strike:
        s.dot(x, y, colour, r)
    else:
        s.dot(x, y, '#fff', r)
        s.ring(x, y, r, colour=colour, width=2, dash='')


def pages(s, t, book, x0=200, y0=64, dx=50, dy=34, diagonal=False, names=None):
    s.text(x0 + 3.5 * dx, 20, t['beat'], size=15, bold=True)
    s.text(x0 - 90, y0 + 3.5 * dy + 5, t['page'], size=15, bold=True)
    for n in range(8):
        s.text(x0 + n * dx, 39, n, size=15, bold=True)
    for k, page in enumerate(book):
        y = y0 + k * dy
        s.text(x0 - 40, y + 6, k, bold=True)
        for n, b in enumerate(page):
            on = diagonal and n == k
            if on:
                s.rect(x0 + n * dx - 16, y - 16, 32, 32, '#fdeedd', ORANGE, 2.4, r=4)
            mark(s, x0 + n * dx, y, b, ORANGE if on else INK)
        s.text(x0 + 7.85 * dx, y + 5, '. . .', bold=True)


def lower(s, words, row, y, x0=200, dx=50):
    s.rect(x0 - 24, y - 20, 7 * dx + 48, 40, '#dfeaf6', BLUE, 1.8, r=6)
    s.text(x0 - 36, y + 6, words, at='end', bold=True)
    for n, b in enumerate(row):
        mark(s, x0 + n * dx, y, b, BLUE)
    s.text(x0 + 7.85 * dx, y + 5, '. . .', bold=True)


def book(t, num):
    s = Sheet(700, 340)
    pages(s, t, BOOK)
    s.text(375, 334, '. . .', bold=True)
    mark(s, 625, 110, 1)
    s.text(645, 115, t['strike'], at='start', size=15)
    mark(s, 625, 146, 0)
    s.text(645, 151, t['rest'], at='start', size=15)
    return s


def diagonal(t, num):
    s = Sheet(700, 400)
    pages(s, t, BOOK, diagonal=True)
    s.arrow(375, 322, 375, 346, BLUE, 2.5)
    lower(s, t['mine'], NEW, 372)
    return s


def compare(t, num):
    s = Sheet(700, 210)
    x0, dx = 200, 56
    s.rect(x0 + 6 * dx - 24, 14, 48, 150, '#fdeedd', ORANGE, 2.4, r=6)
    for n in range(8):
        s.text(x0 + n * dx, 38, n, size=15, bold=True)
    s.text(x0 - 40, 78, f"{t['page']} 6", at='end', bold=True)
    s.text(x0 - 40, 138, t['mine'], at='end', bold=True)
    for n in range(8):
        mark(s, x0 + n * dx, 72, BOOK[6][n], INK, 13)
        mark(s, x0 + n * dx, 132, NEW[n], BLUE, 13)
        s.text(x0 + n * dx, 107, '=' if BOOK[6][n] == NEW[n] else '≠', ORANGE if n == 6 else GREY, bold=n == 6)
    s.text(x0 + 6 * dx, 192, t['differ'], size=15, bold=True, colour=ORANGE)
    return s


def repaired(t, num):
    s = Sheet(700, 400)
    s.rect(176, 46, 398, 36, '#dfeaf6', BLUE, 1.6, r=6)
    pages(s, t, MOVED, diagonal=True)
    s.arrow(375, 322, 375, 346, BLUE, 2.5)
    lower(s, t['mine'], SECOND, 372)
    return s


def decimals(t, num):
    s = Sheet(700, 350)
    x0, dx = 330, 46
    point = num(0.5)[1]
    for i, (a, b) in enumerate(SIX, 1):
        y = 34 + (i - 1) * 42
        s.text(90, y + 6, f"{t['line']} {i}", size=15)
        s.text(190, y + 6, f'{a}/{b}', bold=True)
        s.text(240, y + 6, '=')
        s.text(284, y + 6, f'0{point}', size=18)
        for k in range(1, 7):
            on = k == i
            x = x0 + (k - 1) * dx
            if on:
                s.rect(x - 15, y - 15, 30, 30, '#fdeedd', ORANGE, 2.2, r=4)
            s.text(x, y + 6, digit(a, b, k), size=18, bold=on)
        s.text(x0 + 6 * dx, y + 5, '. . .', bold=True)
    y = 316
    s.rect(266, y - 20, 316, 40, '#dfeaf6', BLUE, 1.8, r=6)
    s.text(230, y + 6, t['number'], at='end', bold=True)
    s.text(284, y + 6, f'0{point}', size=18)
    for k, d in enumerate(changed(SIX)):
        s.text(x0 + k * dx, y + 6, d, size=18, bold=True, colour=BLUE)
    s.text(x0 + 6 * dx, y + 5, '. . .', bold=True)
    return s


def rests(t, num):
    s = Sheet(700, 340)
    s.arrow(150, 142, 150, 94, GREY, 2)
    s.arrow(150, 256, 150, 214, GREY, 2)
    s.arrow(292, 58, 382, 58, GREY, 2)
    s.arrow(500, 94, 440, 150, GREY, 2)
    s.arrow(580, 94, 600, 254, GREY, 2)
    box(s, 20, 258, 270, 66, *t['a'], fill='#fdeedd', stroke=ORANGE)
    box(s, 20, 144, 270, 66, *t['b'])
    box(s, 20, 24, 270, 66, *t['c'], fill='#dfeaf6', stroke=BLUE)
    box(s, 384, 24, 296, 66, *t['d'], fill='#fdeedd', stroke=ORANGE)
    box(s, 324, 154, 230, 66, *t['e'], fill='#dfeaf6', stroke=BLUE)
    box(s, 450, 258, 230, 66, *t['f'], fill='#fff')
    s.add(kit.cat(360, 324, .8))
    return s


both(lambda lang, t, num: sheets((book, diagonal, compare, repaired, decimals, rests), t, num, lang), TEXT)
