"""The pictures of N1 3.2: a year in steps, two pulls, a loss three times, two columns, the last stretch, the road."""
import os
import sys
from math import e

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import LOSS, SECONDS, high, low, year

TEXT = {
    'en': dict(titles=['The height during a year with 1, 2, 4 and 12 parts', 'The multiplier falls to 1 and the number of times grows', 'A ninth is taken away three times, from the whole and from what is left',
                       'Two columns of heights with e between them', 'The heights for 12, 365 and 31536000 parts below e', 'The steps of the tale'],
               parts=['1 part', '2 parts', '4 parts', '12 parts'], start='start', end='end of year', m='m',
               mult='multiplier 1 + 1/n', times='how often one multiplies', n='parts',
               whole='a ninth of the whole each time', left='a ninth of what is left each time', begin='start', after='after 3 times',
               honest='the honest year', more='one part too many', parts_axis='parts n',
               forms=['12 parts: each month', '365 parts: each day', '31 536 000 parts: each second'], line='e', below='{} below e',
               road=[('A contract', '100 % in n parts'), ('Two pulls', '1 + 1/n, and n times'), ('More brings more', 'by the small rule'),
                     ('A lid', 'one part too many'), ('The gap closes', 'less than 3/n'), ('The number e', 'about 2.71828')]),
    'vi': dict(titles=['Chiều cao trong một năm, chia 1, 2, 4 và 12 kỳ', 'Hệ số nhân tiến đến 1, số lần nhân tăng', 'Ba lần mất một phần chín, của số ban đầu và của phần còn lại',
                       'Hai cột chiều cao, số e nằm giữa', 'Chiều cao ứng với 12, 365 và 31536000 kỳ, dưới số e', 'Các bước của câu chuyện'],
               parts=['1 kỳ', '2 kỳ', '4 kỳ', '12 kỳ'], start='đầu năm', end='cuối năm', m='m',
               mult='hệ số nhân 1 + 1/n', times='số lần nhân', n='số kỳ',
               whole='mỗi lần mất 1/9 của số ban đầu', left='mỗi lần mất 1/9 của phần còn lại', begin='lúc đầu', after='sau 3 lần',
               honest='năm nhận đúng', more='năm nhận lố một kỳ', parts_axis='số kỳ n',
               forms=['12 kỳ: mỗi tháng', '365 kỳ: mỗi ngày', '31 536 000 kỳ: mỗi giây'], line='e', below='thấp hơn e {}',
               road=[('Hợp đồng', '100 % chia n kỳ'), ('Hai lực kéo', '1 + 1/n, và n lần'), ('Thêm kỳ, thêm nước', 'nhờ quy tắc nhỏ'),
                     ('Có trần', 'nhận lố một kỳ'), ('Khoảng cách khép', 'nhỏ hơn 3/n'), ('Con số e', 'khoảng 2,71828')]),
}


def steps(s, lang, t, num):
    for i, n in enumerate((1, 2, 4, 12)):
        x0, w = 40 + 168 * i, 118
        y = lambda h: 250 - 72 * h
        s.line(x0, 250, x0 + w + 8, 250, GREY)
        s.line(x0, 250, x0, 40, GREY)
        for h in (1, 2):
            s.text(x0 - 6, y(h) + 5, h, GREY, at='end', size=14)
        heights = [float(h) for h in year(n)]
        points = [(x0, y(0))]
        for k, h in enumerate(heights[:-1]):
            points += [(x0 + w * k / n, y(h)), (x0 + w * (k + 1) / n, y(h))]
        s.poly([*points, (x0 + w, y(0))], fill=BLUE, opacity=.25)
        s.curve([*points[1:], (x0 + w, y(heights[-1]))])
        s.dot(x0 + w, y(heights[-1]), ORANGE, 6)
        s.text(x0 + w, y(heights[-1]) - 12, num(heights[-1], 0 if n == 1 else 2) + ' m', bold=True, size=15)
        s.text(x0 + w / 2, 24, t['parts'][i], bold=True)
        s.text(x0, 270, t['start'], GREY, at='start', size=14)
        s.text(x0 + w + 12, 288, t['end'], GREY, at='end', size=14)


def pulls(s, lang, t, num):
    s.text(100, 28, t['n'], bold=True, at='end')
    s.text(130, 28, t['mult'], bold=True, at='start')
    s.text(400, 28, t['times'], bold=True, at='start')
    for i, n in enumerate((1, 2, 4, 12, 24)):
        y = 44 + 38 * i
        s.text(100, y + 19, n, at='end')
        s.bar(130, y, 90 * (1 + 1 / n), 26, BLUE, .75)
        s.text(138 + 90 * (1 + 1 / n), y + 19, num(1 + 1 / n, 0 if n == 1 else 3 if n > 4 else None), at='start', size=15)
        for k in range(n):
            s.rect(400 + 11.5 * k, y + 2, 8, 22, ORANGE)
    s.line(220, 38, 220, 236, INK, 1.5, '5 5')
    s.text(220, 254, '1', bold=True)


def loss(s, lang, t, num):
    y = lambda h: 250 - 205 * h
    for j, (name, col) in enumerate((('whole', GREY), ('left', BLUE))):
        x0 = 50 + 335 * j
        s.text(x0 + 125, 24, t[name], bold=True, size=15)
        s.line(x0 - 8, 250, x0 + 262, 250, GREY)
        for k in range(4):
            h = 1 - k / 9 if j == 0 else float(LOSS[k])
            before = None if k == 0 else (1 - (k - 1) / 9 if j == 0 else float(LOSS[k - 1]))
            s.rect(x0 + 66 * k, y(h), 50, 250 - y(h), col, opacity=.4)
            if before is not None:
                s.rect(x0 + 66 * k, y(before), 50, y(h) - y(before), ORANGE, opacity=.75)
            s.text(x0 + 66 * k + 25, y(h) + 22, num(h, 0 if k == 0 else 3), size=15)
        s.text(x0 + 25, 270, t['begin'], GREY, size=14)
        s.text(x0 + 223, 270, t['after'], GREY, size=14)


def label(s, x, y, letter, words):
    """The letter with a small n below, and what it means."""
    s.text(x, y, letter, at='start', italic=True)
    s.text(x + 9, y + 5, 'n', at='start', size=11, italic=True)
    s.text(x + 26, y, words, at='start')


def columns(s, lang, t, num):
    x, y = (lambda n: 60 + 25 * n), (lambda h: 280 - 118 * (h - 1.85))
    s.arrow(60, 280, 600, 280, GREY, 1.5, head=8)
    s.line(60, 280, 60, 16, GREY)
    s.text(606, 285, t['parts_axis'], at='start', size=15)
    for h in (2, 3, 4):
        s.text(50, y(h) + 5, f'{h} m', GREY, at='end', size=14)
    s.line(60, y(e), 580, y(e), INK, 1.5, '6 5')
    s.text(588, y(e) + 6, 'e', at='start', bold=True)
    for n in range(1, 21):
        s.line(x(n), y(low(n)), x(n), y(high(n)), '#cccccc', 1.5)
        s.dot(x(n), y(high(n)), ORANGE, 5)
        s.dot(x(n), y(low(n)), BLUE, 5)
    for n in (1, 5, 10, 15, 20):
        s.text(x(n), 300, n, GREY, size=14)
    s.dot(330, 50, ORANGE, 6)
    label(s, 344, 55, 'f', t['more'])
    s.dot(330, 76, BLUE, 6)
    label(s, 344, 81, 'e', t['honest'])


def grain(s, lang, t, num):
    unit = 1750
    y = lambda h: 44 + (e - h) * unit
    s.line(40, 44, 660, 44, ORANGE, 2.5)
    s.text(666, 50, 'e', at='start', bold=True)
    for i, n in enumerate((12, 365, SECONDS)):
        x = 60 + 205 * i
        top = y(low(n))
        s.rect(x, top, 180, 250 - top, BLUE, opacity=.3)
        s.line(x, top, x + 180, top, BLUE, 3)
        s.text(x + 90, 276, t['forms'][i], size=14)
        d = (e - low(n)) * 1000
        gap = num(d, 0 if n == 12 else 1) + ' mm' if n < SECONDS else '< ' + num(.001, 3) + ' mm'
        s.text(x + 90, 230 if i else 208, t['below'].format(gap), size=15)
        for k in (0, 1):                                                # the sign that the column goes on below
            s.line(x + 6, 254 - 5 * k, x + 20, 246 - 5 * k, INK, 1.5)
    s.line(40, 250, 660, 250, GREY)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((steps, 300), (pulls, 268), (loss, 285), (columns, 315), (grain, 295), (lambda s, *_: s.road(t['road']), 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
