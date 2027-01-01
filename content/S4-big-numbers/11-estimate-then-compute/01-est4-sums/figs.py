"""The pictures of S4 11.1: a front page with an empty place, two slips, two bars, a finer look, the press, and a receipt. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from landing import clock
from lighthouse import room
from sheet import GREY, INK, Sheet, both
from sums import DAYS, RECEIPT, nearest

sys.path.append(str(Path(__file__).parents[1]))
from office import BLUE, YELLOW, cat, eleanor, grid, letters, serious, sheet

ORANGE = '#d9730d'
TEXT = {
    'en': dict(name='THE LIGHTHOUSE NEWS', days=('Saturday', 'Sunday'), up='made bigger', down='made smaller', big=.125, line=('More than 6000', 'at the feast'), asked='asked: 6000', book='CASH BOOK', coins='coins', total='total',
               titles=('The front page has an empty place at the top, and it is five to six', 'Two slips of paper with 3874 and 2217', 'Two bars, one a little shorter than 4000 and one a little longer than 2000', 'A number line from 5900 to 6200', 'The press prints the headline at six', 'Oliver has the exact sum at ten past six', 'The newspaper and the cash book', 'A till receipt with the total folded back')),
    'vi': dict(name='TIN HẢI ĐĂNG', days=('Thứ bảy', 'Chủ nhật'), up='làm tròn lên', down='làm tròn xuống', big=.11, line=('Hơn 6000 người', 'đi hội'), asked='cô hỏi: 6000', book='SỔ TIỀN', coins='đồng', total='tổng cộng',
               titles=('Trang nhất còn trống phía trên, đồng hồ chỉ sáu giờ kém năm', 'Hai mẩu giấy ghi 3874 và 2217', 'Hai thanh dài, một thanh ngắn hơn 4000 một chút, một thanh dài hơn 2000 một chút', 'Tia số từ 5900 đến 6200', 'Máy in in dòng tin lúc sáu giờ', 'Oliver tính xong lúc sáu giờ mười', 'Tờ báo và cuốn sổ tiền', 'Hóa đơn gập phần tổng cộng ra sau')),
}


def front(s, x, y, w, t, headline=None, photo=True):
    """The front page, w wide and 1.3 w high."""
    h = w * 1.3
    sheet(s, x, y, w, h)
    s.text(x + w / 2, y + w * .115, t['name'], size=round(w * (.07 if len(t['name']) > 12 else .085)), bold=True)
    s.line(x + 12, y + w * .15, x + w - 12, y + w * .15, INK, 2.5)
    if headline:
        for i, words in enumerate(headline):
            s.text(x + w / 2, y + w * (.29 + .15 * i), words, size=round(w * t['big']), bold=True)
    else:
        s.rect(x + 14, y + w * .19, w - 28, w * .28, '#fff8df', ORANGE, 3, r=4)
    top, c = y + w * .54, (w - 40) / 3
    for i in range(3):
        u = x + 14 + i * (c + 6)
        if i == 1 and photo:
            s.rect(u, top, c, w * .32, '#cfe0e6', INK, 1.6)
            s.add(f'<path d="M{u + 6:.1f} {top + w * .31:.1f} l{c * .2:.1f} -{w * .16:.1f} l{c * .2:.1f} {w * .1:.1f} l{c * .2:.1f} -{w * .18:.1f} l{c * .25:.1f} {w * .24:.1f} Z" fill="#8fa9b2"/>')
            letters(s, u, top + w * .38, c, 4, w * .07, width=w * .018)
        else:
            letters(s, u, top + 4, c, 10, w * .07, width=w * .018)


def slip(s, x, y, day, number, turn=0):
    s.add(f'<g transform="rotate({turn} {x + 110} {y + 70})">')
    sheet(s, x, y, 220, 140)
    s.text(x + 110, y + 44, day, size=26)
    s.text(x + 110, y + 104, number, size=54, bold=True)
    s.add('</g>')


def bars(s, t):
    x0, unit = 50, .14
    X = lambda n: x0 + n * unit                          # noqa: E731
    for i, (d, c) in enumerate(zip(DAYS, (BLUE, YELLOW), strict=True)):
        y, r = 92 + i * 168, nearest(d, 1000)
        s.rect(x0, y, d * unit, 56, c, INK, 2, opacity=.8)
        s.text(x0 + d * unit / 2, y + 38, d, size=30, bold=True)
        s.path(f'M{X(r):.1f} {y - 22} V{y + 78}', stroke=ORANGE, width=4)
        s.text(X(r), y - 32, r, size=28, bold=True)
        if d < r:
            s.rect(X(d), y, X(r) - X(d), 56, 'none', ORANGE, 2.5)
        s.text(X(r) + (-12 if d < r else 14), y + 84, t['up'] if d < r else t['down'], at='end' if d < r else 'start', size=22)


def line(s, t):
    """5900 to 6200, and how far 6100 can shrink."""
    X = lambda n: 60 + (n - 5900) * 1.94                # noqa: E731
    y = 190
    s.line(24, y, 676, y, INK, 3)
    for n in range(5900, 6201, 10):
        big = n % 100 == 0
        s.line(X(n), y - (16 if big else 7), X(n), y + (16 if big else 7), INK, 3 if big else 1.6)
        if big:
            s.text(X(n), y + 48, n, size=28, bold=n in (6000, 6100))
    s.path(f'M{X(6000)} {y - 20} V{y - 92}', stroke=ORANGE, width=4)
    s.text(X(6000), y - 104, t['asked'], size=24, bold=True)
    s.dot(X(6100), y, BLUE, 12)
    s.path(f'M{X(6100)} {y - 18} Q{X(6055)} {y - 74} {X(6012)} {y - 30}', stroke=BLUE, width=4, extra='stroke-linecap="round" stroke-dasharray="9 10"')
    s.text(X(6058), y - 66, '?', at='start', size=40, bold=True)


def draw(lang, t, num):
    title = iter(t['titles'])

    s = Sheet(700, 430)
    room(s, 700, 330, None)
    front(s, 44, 24, 292, t)
    s.add(clock(566, 92, 72, 5, 55), eleanor(440, 408, 1.45, -1, 20), kit.person('alice', 648, 412, 1.35, -1), serious('oliver', 556, 412, 1.35, -1, mouth='-'))
    s.save('01', lang, next(title))

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#d9b98a')
    for u in (70, 160, 236):
        s.line(0, u, 700, u, '#c39e6a', 2)
    slip(s, 60, 74, t['days'][0], DAYS[0], -4)
    slip(s, 390, 66, t['days'][1], DAYS[1], 5)
    s.save('02', lang, next(title))

    s = Sheet(700, 360)
    bars(s, t)
    s.save('03', lang, next(title))

    s = Sheet(700, 270)
    line(s, t)
    s.save('04', lang, next(title))

    s = Sheet(700, 430)
    room(s, 700, 350, None)
    s.add(clock(606, 86, 66, 6, 0))
    s.rect(40, 96, 200, 250, '#55645f', INK, 3, r=10)                            # the press
    for u, v, r in ((90, 150, 34), (190, 150, 34), (140, 232, 46)):
        s.dot(u, v, '#c9d3d0', r)
        s.ring(u, v, r, None, INK, 3, '')
        s.dot(u, v, INK, 7)
    s.rect(232, 290, 300, 16, '#8a6238', INK, 2)
    s.rect(500, 306, 16, 90, '#8a6238')
    s.path('M196 176 Q260 176 262 282', stroke='#fffdf7', width=26, opacity=0)
    front(s, 268, 46, 200, t, t['line'])
    s.add(kit.person('alice', 590, 410, 1.5, -1, 50))
    s.save('05', lang, next(title))

    s = Sheet(700, 380)
    room(s, 700, 300, None)
    s.add(clock(110, 92, 70, 6, 10))
    sheet(s, 250, 30, 220, 236)
    rows = [' 3874', '+2217', ' 6091'] if lang == 'en' else [' 3874', ' 2217', ' 6091']
    grid(s, 292, 88, rows, 34, 62, 44)
    if lang == 'vi':
        s.text(276, 120, '+', size=40, bold=True)
    s.line(272, 168, 452, 168, INK, 4)
    s.add(kit.person('oliver', 566, 364, 1.75, -1, 28), cat(150, 362, 1.3))
    s.save('06', lang, next(title))

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#d9b98a')
    front(s, 50, 26, 236, t, t['line'])
    s.rect(352, 60, 300, 230, '#7a2f3a', INK, 3, r=8)
    s.rect(366, 72, 272, 206, '#fffdf7', INK, 1.6, r=3)
    s.text(502, 112, t['book'], size=26, bold=True)
    for v in (138, 226):
        s.line(384, v, 620, v, GREY, 1.6)
    s.text(470, 196, sum(DAYS), size=52, bold=True)
    s.text(540, 194, t['coins'], at='start', size=26)
    s.save('07', lang, next(title))

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#cfe2e3')
    sheet(s, 232, 24, 236, 292)
    for i, p in enumerate(RECEIPT):
        y = 76 + 54 * i
        s.path(f'M256 {y - 8} h{(96, 74, 110, 60)[i]}', stroke='#b9b4a6', width=9)
        s.text(440, y, p, at='end', size=36, bold=True)
    s.poly([(232, 316), (468, 316), (456, 268), (244, 268)], fill='#ece5d2', stroke=INK, width=2)
    s.line(252, 282, 448, 282, '#cfc6ae', 2)
    s.save('08', lang, next(title))


both(draw, TEXT)
