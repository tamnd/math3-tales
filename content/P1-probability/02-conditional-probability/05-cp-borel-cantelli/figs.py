"""The pictures of P1 2.5: the bowl and the board, rows of evenings, a strip for the finite sum and one slip for all evenings. All numbers come from sums.py."""
from math import exp

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LAST, SLIP, board, bowl, quiet, runs

GOLD, BALL = '#f0c02a', '#b5b5b5'
TEXT = {
    'en': dict(
        evening='evening', bowl='bowl', board='board', win='each dot: one win', always='after each page there is still a win', last='the last win', later='and so on', empty='nothing more', strip='1/n² has room between 1/n and 1/(n − 1)', key='1/n² for one evening',
        none='chance of no win after evening 100, up to', line='1 − x', curve='e to the power −x', touch='they touch at 0', slip='the slip: 0.03', wins='wins on the evenings 1 to 33', loses='from evening 34 on: 1/n is smaller', law='the dots are 1/n, from n = 7',
        road=[('A chance goes to 0', 'and does it stop?'), ('Infinitely often', 'after each page'), ('Finite sum', 'there is a last win'), ('Infinite sum', 'does not end'), ('Independent', 'the second lemma needs it'), ('One slip', 'and it ends after all')],
        titles=['Bowls with 1, 2, 3 and 10 balls and boards with 1, 4, 9 and 100 squares. One ball and one square are golden', 'Two fields with twelve rows of dots over the evenings 1 to 200. The dots of the bowl get thinner, the dots of the board soon stop',
                'Two rows of pages. In the upper one golden dots come again and again. In the lower one the last golden dot is marked', 'A strip from 0 to 1 with cuts at 1/2, 1/3, 1/4 and so on. In each piece lies a shorter bar of the length 1/4, 1/9, 1/16',
                'Five bars for the evenings 100, 200, 400, 800 and 1600. Each is half as long as the one before: 1, 1/2, 1/4, 1/8, 1/16', 'The curve of e to the power -x and the line 1 - x. The line lies below the curve and touches it at 0',
                'The chances 1/n as falling dots for the evenings 1 to 60 and a line at the height 0.03. Up to evening 33 the dots are above the line', 'Six steps: a chance goes to 0, infinitely often, finite sum, infinite sum, independent, one slip']),
    'vi': dict(
        evening='tối thứ', bowl='bát', board='bảng', win='mỗi chấm: một lần trúng', always='sau trang nào cũng còn lần trúng', last='lần trúng cuối', later='cứ thế mãi', empty='không còn gì nữa', strip='1/n² vừa chỗ giữa 1/n và 1/(n − 1)', key='1/n² của một buổi tối',
        none='xác suất không trúng lần nào sau tối thứ 100, tính đến', line='1 − x', curve='e mũ −x', touch='chạm nhau tại 0', slip='mẩu giấy: 0,03', wins='trúng từ tối thứ 1 đến tối thứ 33', loses='từ tối thứ 34: 1/n nhỏ hơn', law='các chấm là 1/n, từ n = 7',
        road=[('Xác suất dần về 0', 'liệu có dừng không?'), ('Xảy ra vô số lần', 'sau trang nào cũng còn'), ('Tổng hữu hạn', 'có một lần cuối'), ('Tổng vô hạn', 'không bao giờ dứt'), ('Độc lập', 'bổ đề hai cần điều này'), ('Một mẩu giấy', 'rốt cuộc vẫn dừng')],
        titles=['Những cái bát có 1, 2, 3 và 10 quả bóng, những tấm bảng có 1, 4, 9 và 100 ô. Một quả bóng và một ô màu vàng', 'Hai khung, mỗi khung mười hai hàng chấm theo các tối từ 1 đến 200. Chấm của bát thưa dần, chấm của bảng sớm dừng lại',
                'Hai hàng trang sổ. Hàng trên cứ thỉnh thoảng lại có chấm vàng. Ở hàng dưới, chấm vàng cuối cùng được đánh dấu', 'Một dải từ 0 đến 1 bị cắt tại 1/2, 1/3, 1/4 và cứ thế. Trong mỗi đoạn có một thanh ngắn hơn, dài 1/4, 1/9, 1/16',
                'Năm thanh cho các tối thứ 100, 200, 400, 800 và 1600. Thanh sau dài bằng nửa thanh trước: 1, 1/2, 1/4, 1/8, 1/16', 'Đường cong e mũ -x và đường thẳng 1 - x. Đường thẳng nằm dưới đường cong và chạm nó tại 0',
                'Các xác suất 1/n là những chấm thấp dần từ tối thứ 1 đến tối thứ 60, và một đường ngang ở độ cao 0,03. Đến tối thứ 33 các chấm còn ở trên đường ấy', 'Sáu bước: xác suất dần về 0, xảy ra vô số lần, tổng hữu hạn, tổng vô hạn, độc lập, một mẩu giấy']),
}
PLACES = {1: [(0, 0)], 2: [(-1, 0), (1, 0)], 3: [(-2, 0), (0, 0), (2, 0)], 10: [(-3, 0), (-1, 0), (1, 0), (3, 0), (-2, -1.75), (0, -1.75), (2, -1.75), (-1, -3.5), (1, -3.5), (0, -5.25)]}


def games(t, num):
    s = Sheet(700, 330)
    s.text(24, 104, t['bowl'], at='start', bold=True)
    s.text(24, 252, t['board'], at='start', bold=True)
    for x, n, gold in ((150, 1, 0), (290, 2, 1), (430, 3, 0), (590, 10, 5)):
        s.text(x, 26, f"{t['evening']} {n}", bold=True, size=15)
        s.path(f'M{x - 52} 94 Q{x - 44} 140 {x} 140 Q{x + 44} 140 {x + 52} 94', SAND, INK, 2.5)
        for k, (dx, dy) in enumerate(PLACES[n]):
            s.dot(x + 9.5 * dx, 128 + 9.5 * dy, GOLD if k == gold else BALL, 9)
        side = {1: 24, 2: 24, 3: 24, 10: 11}[n]
        x0, y0 = x - side * n / 2, 248 - side * n / 2
        for i in range(n):
            for j in range(n):
                s.rect(x0 + side * j, y0 + side * i, side, side, GOLD if (i, j) == {1: (0, 0), 2: (1, 0), 3: (0, 2), 10: (6, 3)}[n] else 'white', GREY, 1)
        s.text(x, 322, f'1/{n * n}' if n > 1 else '1', size=15)
        s.text(x, 164, f'1/{n}' if n > 1 else '1', size=15)
    return s


def rows(t, num):
    s = Sheet(700, 424)
    x0, u = 60, 3.05
    for top, name, chance in ((36, 'bowl', bowl), (226, 'board', board)):
        s.text(x0, top - 10, t[name], at='start', bold=True)
        s.rect(x0, top, u * LAST + 6, 160, 'none', GREY, 1.2)
        for i, evenings in enumerate(runs(chance)):
            for n in evenings:
                s.dot(x0 + u * n, top + 14 + 12 * i, ORANGE if name == 'bowl' else BLUE, 4.2)
    for n in (1, 50, 100, 150, 200):
        s.text(x0 + u * n, 404, n, size=14)
    s.text(676, 26, t['win'], at='end', size=15)
    s.text(x0 - 8, 404, t['evening'], at='end', size=13)
    return s


def books(t, num):
    s = Sheet(700, 250)
    for y, wins, say in ((48, (0, 1, 3, 6, 10, 15), 'always'), (168, (0, 2, 3, 7), 'last')):
        for k in range(18):
            s.rect(24 + 32 * k, y, 28, 38, 'white', GREY, 1.2)
            if k in wins:
                s.dot(38 + 32 * k, y + 19, GOLD, 9)
        s.text(612, y + 25, '· · ·', at='start', bold=True)
        if say == 'always':
            s.text(24, y - 14, t['always'], at='start', bold=True, size=15)
            s.text(676, y + 62, t['later'], at='end', size=15)
        else:
            s.text(262, y - 26, t['last'], bold=True, size=15)
            s.arrow(262, y - 20, 262, y + 6, INK, 1.8, head=8)
            s.text(676, y + 62, t['empty'], at='end', size=15)
    return s


def strip(t, num):
    s = Sheet(700, 190)
    x0, w, y = 30, 640, 62
    s.text(x0, 24, t['strip'], at='start', bold=True, size=15)
    s.rect(x0, y, w, 50, SAND, INK, 1.5)
    for n in range(2, 41):
        a, b = w / n, w / (n - 1)
        s.line(x0 + a, y, x0 + a, y + 50, INK if n < 12 else GREY, 1.2)
        s.rect(x0 + a, y + 12, w / n**2, 26, ORANGE, 'none', opacity=1 if n < 12 else .7)
        assert w / n**2 < b - a
        if n < 5:
            s.text(x0 + a, y + 72, f'1/{n}', bold=True, size=15)
            s.text(x0 + (a + b) / 2, y - 8, f'{t["evening"]} {n}' if n < 4 else n, size=14)
    s.text(x0 + w, y + 72, '1', bold=True, size=15)
    s.text(x0, y + 72, '0', bold=True, size=15)
    s.rect(x0 + 330, 156, 40, 18, ORANGE, 'none')
    s.text(x0 + 380, 171, t['key'], at='start', size=15)
    return s


def halves(t, num):
    s = Sheet(700, 268)
    x0, w = 130, 500
    s.text(24, 26, t['none'], at='start', bold=True)
    for i in range(5):
        n, y = 100 * 2**i, 44 + 42 * i
        v = quiet(bowl, 100, n)
        s.text(x0 - 12, y + 21, f"{t['evening']} {n}", at='end', size=15)
        s.bar(x0, y, w * v, 30, BLUE)
        s.text(x0 + w * float(v) + 10, y + 21, v, at='start', bold=True, size=15)
    s.line(x0, 38, x0, 252, GREY, 1.5)
    return s


def curves(t, num):
    s = Sheet(700, 330)
    x0, y0, u, v = 260, 236, 150, 88
    s.arrow(30, y0, 680, y0, GREY, 1.5, head=8)
    s.arrow(x0, 318, x0, 12, GREY, 1.5, head=8)
    for k in (-1, 1, 2):
        s.line(x0 + u * k, y0 - 4, x0 + u * k, y0 + 4, GREY, 1.5)
        s.text(x0 + u * k, y0 + (22 if k != 1 else -10), num(k, 0) if k > 0 else '−1', size=14)
    s.text(x0 - 10, y0 - v + 18, '1', at='end', size=14)
    s.curve([(x0 + u * x / 50, y0 - v * exp(-x / 50)) for x in range(-45, 131)], ORANGE, 3.5)
    s.line(x0 - u * 1.4, y0 - v * 2.4, x0 + u * 1.85, y0 + v * .85, BLUE, 3)
    s.dot(x0, y0 - v, INK, 5.5)
    s.text(x0 + 16, y0 - v - 14, t['touch'], at='start', size=15)
    s.text(x0 + u * 1.6, y0 - v * .33, t['curve'], ORANGE, 'start', bold=True)
    s.text(x0 + u * 1.62, y0 + v * .5, t['line'], BLUE, 'start', bold=True)
    return s


def lazy(t, num):
    s = Sheet(700, 330)
    x0, y0, u, v, top = 60, 276, 10, 1500, .15
    s.rect(x0, 36, u * 33.5, y0 - 36, '#fbe3cc', 'none')
    for k in (0, .05, .1, .15):
        s.line(x0, y0 - v * k, x0 + 610, y0 - v * k, PALE if k else GREY, 1.5)
        s.text(x0 - 8, y0 - v * k + 5, num(k, 2), at='end', size=14)
    s.line(x0, y0 - v * float(SLIP), x0 + 610, y0 - v * float(SLIP), BLUE, 3)
    for n in range(7, 61):
        s.dot(x0 + u * n, y0 - v / n, ORANGE if bowl(n) > SLIP else GREY, 4)
    assert 1 / 7 < top
    for n in (10, 20, 33, 50, 60):
        s.text(x0 + u * n, y0 + 20, n, size=14, bold=n == 33)
    s.text(x0 + 610, y0 + 42, t['evening'] + ' n', at='end', size=15)
    s.text(x0 + 608, y0 - v * float(SLIP) - 10, t['slip'], BLUE, 'end', bold=True)
    s.text(x0 + 167, 26, t['wins'], bold=True, size=15)
    s.text(x0 + 345, y0 - v * .085, t['loses'], at='start', size=15)
    s.text(x0 + 130, y0 - v * .115, t['law'], at='start', size=15)
    return s


def draw(lang, t, num):
    made = [f(t, num) for f in (games, rows, books, strip, halves, curves, lazy)]
    s = Sheet(700, 204)
    s.road(t['road'])
    for n, (page, title) in enumerate(zip([*made, s], t['titles'], strict=True), 1):
        page.save(f'{n:02d}', lang, title)


both(draw, TEXT)
