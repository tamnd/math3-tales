"""The six pictures of F1 10.6, drawn from the clubs of the tale."""
import runpy
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import GATE, HOUSE, clubs, sleepless

H = runpy.run_path(str(Path(__file__).parent.with_name('01-same-size') / 'hotel.py'))
box, sheets = H['box'], H['sheets']

TEXT = {
    'en': dict(
        room='room', guest='guest', mine='the sleepless', guests='guests', clubs='clubs', leagues='leagues',
        sizes=['nobody', 'one', 'two', 'all three'], yes='yes', no='no', ask=('Guest 7: are you a', 'member of the sleepless?'),
        y1=('in the club', 'that meets in room 7'), y2=('at home in this room', 'so not sleepless'), n1=('not in the club', 'that meets in room 7'), n2=('strangers in this room', 'so sleepless'),
        a=('One club for each room', 'any house, any plan'), b=('The question at the door', 'are you a member here?'), c=('The sleepless', 'are in no room'), d=('Clubs are larger', 'than the guests'),
        f=('No largest size', 'clubs of clubs'), g=('The label', 'this club cannot exist'),
        titles=['Eight cards, one for each club of three guests, in rows of one, three, three and one',
                'Three rooms. In room 0 guest 0 sits at the table. In rooms 1 and 2 the guest lies in bed while others sit at the table',
                'Two ways from the question. The way of yes ends at no, and the way of no ends at yes',
                'A table with eight rooms and eight guests, full circles for members, the diagonal in orange, and below it the club of the sleepless',
                'Three floors: two guests, four clubs and sixteen leagues',
                'Boxes: any plan and the question at the door give the club without a room, then larger sizes, and the label beside it']),
    'vi': dict(
        room='phòng', guest='khách', mine='mất ngủ', guests='khách', clubs='câu lạc bộ', leagues='liên đoàn',
        sizes=['không ai', 'một', 'hai', 'cả ba'], yes='có', no='không', ask=('Khách 7: ông có thuộc', 'Câu lạc bộ Mất Ngủ không?'),
        y1=('thuộc câu lạc bộ', 'họp ở phòng 7'), y2=('ngồi với hội viên khác', 'nên không mất ngủ'), n1=('ngoài câu lạc bộ', 'họp ở phòng 7'), n2=('người lạ trong phòng', 'nên mất ngủ'),
        a=('Mỗi phòng một câu lạc bộ', 'nhà nào, xếp kiểu nào cũng được'), b=('Hỏi về phòng của mình', 'có là hội viên ở đây không?'), c=('Câu lạc bộ Mất Ngủ', 'không ở phòng nào'), d=('Các câu lạc bộ', 'có cỡ lớn hơn các vị khách'),
        f=('Không có cỡ lớn nhất', 'câu lạc bộ của câu lạc bộ'), g=('Mẩu giấy', 'câu lạc bộ không thể tồn tại'),
        titles=['Tám tấm thẻ, mỗi tấm một câu lạc bộ của ba vị khách, xếp thành các hàng một, ba, ba và một',
                'Ba căn phòng. Ở phòng 0, khách 0 ngồi bên bàn. Ở phòng 1 và phòng 2, khách nằm trên giường còn người khác ngồi bên bàn',
                'Hai ngả từ câu hỏi. Ngả đáp có dẫn đến không, ngả đáp không dẫn đến có',
                'Bảng tám phòng, tám khách, chấm đặc là hội viên, đường chéo màu cam, bên dưới là Câu lạc bộ Mất Ngủ',
                'Ba tầng: hai vị khách, bốn câu lạc bộ và mười sáu liên đoàn',
                'Các ô: bản xếp phòng bất kỳ và câu hỏi về phòng của mình cho câu lạc bộ không có phòng, rồi các cỡ lớn hơn, bên cạnh là mẩu giấy']),
}


def mark(s, x, y, full, colour=INK, r=10):
    s.dot(x, y, colour if full else '#fff', r)
    if not full:
        s.ring(x, y, r, colour=colour, width=2, dash='')


def eight(t, num):
    s = Sheet(700, 330)
    for k, name in enumerate(t['sizes']):
        row = [c for c in clubs(range(3)) if len(c) == k]
        y = 14 + k * 78
        s.text(120, y + 38, name, at='end', bold=True)
        for i, c in enumerate(row):
            x = 400 + (i - (len(row) - 1) / 2) * 176
            s.rect(x - 76, y, 152, 66, '#f5f1e8', INK, 1.6, r=8)
            for n in range(3):
                mark(s, x + (n - 1) * 44, y + 24, n in c, BLUE, 11)
                s.text(x + (n - 1) * 44, y + 56, n, size=15)
    return s


def head(s, x, y, n, colour):
    s.dot(x, y, colour, 17)
    s.text(x, y + 6, n, '#fff', bold=True)


def rooms(t, num):
    s = Sheet(700, 270)
    for r, club in enumerate(GATE):
        x = 14 + r * 228
        s.text(x + 108, 26, f"{t['room']} {r}", bold=True)
        s.rect(x, 40, 216, 216, '#f5f1e8', INK, 2, r=4)
        # the bed
        s.rect(x + 14, 70, 60, 128, '#fff', INK, 1.8, r=5)
        s.rect(x + 22, 78, 44, 26, PALE, GREY, 1.4, r=5)
        if r not in club:
            head(s, x + 44, 94, r, ORANGE)
        s.rect(x + 14, 116, 60, 82, '#dfeaf6', INK, 1.8, r=5)
        # the table and the members
        s.rect(x + 122, 112, 56, 72, '#c9a87a', INK, 1.8, r=8)
        spots = [(x + 150, 90), (x + 150, 208)]
        for (px, py), n in zip(spots, sorted(club, key=lambda n: n != r), strict=False):
            head(s, px, py, n, BLUE)
    return s


def question(t, num):
    s = Sheet(700, 400)
    box(s, 215, 12, 270, 62, *t['ask'], fill='#fdeedd', stroke=ORANGE)
    for x, word, a, b, end in ((24, 'yes', 'y1', 'y2', 'no'), (416, 'no', 'n1', 'n2', 'yes')):
        s.rect(x + 80, 96, 100, 38, '#dfeaf6', BLUE, 2, r=18)
        s.text(x + 130, 121, t[word], bold=True, size=18)
        box(s, x, 168, 260, 62, *t[a], fill='#fff')
        box(s, x, 264, 260, 62, *t[b], fill='#fff')
        s.rect(x + 80, 354, 100, 38, '#fdeedd', ORANGE, 2, r=18)
        s.text(x + 130, 379, t[end], bold=True, size=18)
        s.arrow(x + 130, 136, x + 130, 164, GREY, 2)
        s.arrow(x + 130, 232, x + 130, 260, GREY, 2)
        s.arrow(x + 130, 328, x + 130, 351, GREY, 2)
    s.arrow(213, 60, 178, 94, GREY, 2)
    s.arrow(487, 60, 522, 94, GREY, 2)
    s.line(208, 373, 268, 373, ORANGE, 2.4)
    s.line(268, 373, 432, 115, ORANGE, 2.4)
    s.arrow(432, 115, 492, 115, ORANGE, 2.4)
    s.line(492, 373, 432, 373, ORANGE, 2.4)
    s.line(432, 373, 268, 115, ORANGE, 2.4)
    s.arrow(268, 115, 208, 115, ORANGE, 2.4)
    return s


def diagonal(t, num):
    s = Sheet(700, 400)
    x0, y0, dx, dy = 220, 64, 50, 34
    s.text(x0 + 3.5 * dx, 20, t['guest'], size=15, bold=True)
    s.text(x0 - 90, y0 + 3.5 * dy + 5, t['room'], size=15, bold=True)
    for n in range(8):
        s.text(x0 + n * dx, 39, n, size=15, bold=True)
    for r, club in enumerate(HOUSE):
        y = y0 + r * dy
        s.text(x0 - 40, y + 6, r, bold=True)
        for n in range(8):
            if n == r:
                s.rect(x0 + n * dx - 16, y - 16, 32, 32, '#fdeedd', ORANGE, 2.4, r=4)
            mark(s, x0 + n * dx, y, n in club, ORANGE if n == r else INK)
        s.text(x0 + 7.85 * dx, y + 5, '. . .', bold=True)
    s.arrow(x0 + 3.5 * dx, 322, x0 + 3.5 * dx, 346, BLUE, 2.5)
    y = 372
    s.rect(x0 - 24, y - 20, 7 * dx + 48, 40, '#dfeaf6', BLUE, 1.8, r=6)
    s.text(x0 - 36, y + 6, t['mine'], at='end', bold=True)
    for n in range(8):
        mark(s, x0 + n * dx, y, n in sleepless(HOUSE), BLUE)
    s.text(x0 + 7.85 * dx, y + 5, '. . .', bold=True)
    return s


def floors(t, num):
    s = Sheet(700, 300)
    four = clubs(range(2))
    s.text(108, 262, t['guests'], at='end', bold=True, size=15)
    for i in range(2):
        head(s, 330 + i * 140, 256, i, INK)
    s.text(108, 166, t['clubs'], at='end', bold=True, size=15)
    at = [190 + i * 140 for i in range(4)]
    for i, c in enumerate(four):
        s.rect(at[i] - 40, 134, 80, 54, '#dfeaf6', BLUE, 1.8, r=8)
        for n in range(2):
            mark(s, at[i] - 17 + 34 * n, 161, n in c, INK, 10)
    s.text(108, 62, t['leagues'], at='end', bold=True, size=15)
    for i, league in enumerate(clubs(four)):
        x = 136 + i * 35.6
        s.rect(x - 15, 26, 30, 62, '#fdeedd', ORANGE, 1.6, r=5)
        for k, c in enumerate(four):
            mark(s, x, 35 + k * 14.6, c in league, BLUE, 4.6)
    s.arrow(400, 230, 400, 198, GREY, 2)
    s.arrow(400, 126, 400, 96, GREY, 2)
    return s


def rests(t, num):
    s = Sheet(700, 350)
    s.arrow(150, 266, 150, 226, GREY, 2)
    s.arrow(150, 154, 150, 98, GREY, 2)
    s.arrow(284, 61, 408, 61, GREY, 2)
    s.arrow(545, 98, 545, 152, GREY, 2)
    s.arrow(284, 189, 408, 285, GREY, 2)
    box(s, 14, 268, 268, 66, *t['a'], fill='#fdeedd', stroke=ORANGE)
    box(s, 14, 156, 268, 66, *t['b'])
    box(s, 14, 28, 268, 66, *t['c'], fill='#dfeaf6', stroke=BLUE)
    box(s, 412, 28, 268, 66, *t['d'], fill='#dfeaf6', stroke=BLUE)
    box(s, 412, 156, 268, 66, *t['f'], fill='#fff')
    box(s, 412, 268, 268, 66, *t['g'], fill='#fff')
    s.add(kit.cat(346, 200, .7))
    return s


both(lambda lang, t, num: sheets((eight, rooms, question, diagonal, floors, rests), t, num, lang), TEXT)
