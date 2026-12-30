"""The four pictures of the workshop of T1 Chapter 8. The numbers come from sums.py."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import START, TOP

TEXT = {
    'en': dict(names=('large side x', 'small side y', 'miss'), handle='handle m', two='2 beans', none='empty', one='1 bean', box='boxes', size='7 by 7 boxes',
               crease='crease', first='first sheet', second='second sheet', short='210 mm', long='297 mm', tops='two table tops', floors='three floors', less='one missing', more='one left over',
               titles=['A box with three windows that show 4, 1 and 3. Below it the numbers from 1 to 20, and an arrow at 4.',
                       'A board of 7 by 7 boxes. 3 by 3 boxes in the middle hold two beans, two corners of 2 by 2 boxes are empty, all others hold one. Below it the measures y, x, y.',
                       'A sheet of paper with a slanted crease. Beside it the same sheet, folded, with the crease against the long side of a second sheet. They look equally long.',
                       'Above, two squares with 1 tile each and three squares with 1 tile. Below, squares with 4 and 9 tiles and three squares with 4.']),
    'vi': dict(names=('cạnh lớn x', 'cạnh nhỏ y', 'độ lệch'), handle='tay quay m', two='2 hạt', none='trống', one='1 hạt', box='ô', size='7 nhân 7 ô',
               crease='nếp gấp', first='tờ thứ nhất', second='tờ thứ hai', short='210 mm', long='297 mm', tops='hai mặt bàn', floors='ba cái sàn', less='thiếu một', more='thừa một',
               titles=['Một cái hộp có ba ô cửa sổ hiện 4, 1 và 3. Bên dưới là các số từ 1 đến 20, có mũi tên chỉ số 4.',
                       'Bảng 7 nhân 7 ô. Phần 3 nhân 3 ô ở giữa có hai hạt đậu mỗi ô, hai góc 2 nhân 2 ô để trống, các ô khác có một hạt. Bên dưới ghi các cạnh y, x, y.',
                       'Tờ giấy có nếp gấp xiên. Bên cạnh là tờ ấy đã gấp, nếp gấp áp vào cạnh dài của tờ thứ hai. Nhìn thì dài bằng nhau.',
                       'Bên trên là hai hình vuông 1 viên và ba hình vuông 1 viên. Bên dưới là hai hình vuông 4 và 9 viên và ba hình vuông 4 viên.']),
}


def wheel(t, num):
    s = Sheet(700, 270)
    s.rect(16, 12, 668, 132, SAND, INK, 2.5, r=14)
    for (x, w), name, v in zip(((36, 250), (302, 220), (538, 126)), t['names'], START[13], strict=True):
        s.rect(x, 46, w, 60, '#fff', INK, 2, r=8)
        s.text(x + w / 2, 87, str(v), BLUE, size=30, bold=True)
        s.text(x + w / 2, 132, name, size=16)
    s.line(30, 186, 670, 186, INK, 2)
    for m in range(1, TOP + 1):
        x = 38 + (m - 1) * 33
        s.text(x, 176, str(m), ORANGE if m == 4 else INK, size=17, bold=m == 4)
        s.line(x, 182, x, 190, INK, 1.5)
    s.arrow(38 + 99, 236, 38 + 99, 196, ORANGE)
    s.text(137, 256, t['handle'], ORANGE, bold=True)
    return s


def beans(t, num):
    s = Sheet(700, 372)
    x0, y0, u = 60, 14, 41
    for i in range(7):
        for j in range(7):
            n = (i < 5 and j < 5) + (i > 1 and j > 1)
            x, y = x0 + j * u, y0 + i * u
            s.rect(x, y, u, u, '#fff' if n == 0 else PALE, GREY, 1, opacity=1)
            for k in range(n):
                s.dot(x + u / 2 + (0 if n == 1 else 9 * (2 * k - 1)), y + u / 2, INK, 6.5)
    s.rect(x0, y0, 5 * u, 5 * u, 'none', BLUE, 3.5)
    s.rect(x0 + 2 * u, y0 + 2 * u, 5 * u, 5 * u, 'none', ORANGE, 3.5)
    s.text(x0 + 3.5 * u, 364, t['size'], size=15)
    for a, b, name in ((0, 2, 'y'), (2, 5, 'x'), (5, 7, 'y')):
        s.size(x0 + a * u + 3, y0 + 7 * u + 14, x0 + b * u - 3, y0 + 7 * u + 14)
        s.text(x0 + (a + b) / 2 * u, y0 + 7 * u + 36, name, size=18, bold=True, italic=True)
    for y, n, words in ((70, 2, f'{t["two"]}: 9 {t["box"]}'), (150, 0, f'{t["none"]}: 4 + 4 = 8 {t["box"]}'), (230, 1, f'{t["one"]}: 32 {t["box"]}')):
        s.rect(430, y - 20, u, u, PALE if n else '#fff', GREY, 1)
        for k in range(n):
            s.dot(430 + u / 2 + (0 if n == 1 else 9 * (2 * k - 1)), y + u / 2 - 20, INK, 6.5)
        s.text(490, y + 7, words, at='start', size=18, bold=n != 1)
    return s


def paper(t, num):
    s = Sheet(700, 326)
    u = .8
    w, h, y = 210 * u, 297 * u, 16
    s.rect(30, y, w, h, '#fff', INK, 2)
    s.poly([(30, y + w), (30 + w, y), (30 + w, y + w)], PALE, GREY, 1.2)
    s.line(30, y + w, 30 + w, y, ORANGE, 4, dash='9 5')
    s.text(30 + w / 2 + 16, y + w / 2 + 40, t['crease'], bold=True, at='start')
    s.text(30 + w / 2, y + h - 24, t['first'])
    s.text(30 + w / 2, y + h + 20, t['short'], size=15)
    s.arrow(220, 120, 270, 120, INK)
    # the folded sheet, turned so that the crease stands upright against the second sheet
    side, r = 470, sqrt(.5) * u

    def place(a, b):
        return side - (a + b - 210) * r, y + h / 2 - (a - b) * r
    s.poly([place(0, 210), place(210, 0), place(210, 297), place(0, 297)], '#fff', INK, 2)
    s.poly([place(0, 210), place(210, 0), place(210, 210)], PALE, GREY, 1.2)
    s.rect(side + 5, y, w, h, '#fff', INK, 2)
    s.line(side, y, side, y + h, ORANGE, 5)
    s.text(side - 10, y + h / 2 - 8, t['crease'], bold=True, at='end')
    s.text(side + 14, y + h / 2, t['long'], at='start', bold=True)
    s.text(side + 5 + w / 2, y + h - 24, t['second'])
    s.text(side + 5 + w / 2, y + h + 20, t['short'], size=15)
    return s


def trials(t, num):
    s = Sheet(700, 270)
    u = 26

    def tiles(x, y, n, colour):
        for i in range(n):
            for j in range(n):
                s.rect(x + i * u, y + j * u, u, u, colour, '#fff', 1.5, opacity=.55)
    s.text(145, 24, t['tops'], bold=True)
    s.text(410, 24, t['floors'], bold=True)
    for y, (a, b), c, words, left in ((60, (1, 1), 1, t['less'], '2 < 3'), (150, (2, 3), 2, t['more'], '13 > 12')):
        tiles(90, y, a, BLUE)
        tiles(170, y, b, BLUE)
        for k in range(3):
            tiles(320 + k * 74, y, c, INK)
        s.text(570, y + 24, left, at='start', size=20, bold=True)
        s.text(570, y + 48, words, ORANGE, at='start', size=16, bold=True)
    s.line(30, 124, 670, 124, GREY, 1)
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((wheel, beans, paper, trials), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
