"""The pictures of the workshop of P1 Chapter 13: longest rows, the pancake, twenty fences, sixty fences, thirteen keys."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FENCES, FIELDS, LOOSE, MIDDLE, TRUE, edge, inside, missing, short

TEXT = {
    'en': dict(
        pages='pages of 1000', row='longest row of alike letters', loose='100 loose peas', fields='one pea in each field', rounds='{} rounds each', fence='fence', true='11/15',
        keys=['sure?', 'news', 'a number', 'a price', 'counting', 'waiting', 'two at once', 'best guess', 'one function', 'long run', 'the hill', 'the walk', 'on paper'],
        titles=['A bar chart. The bar at 6 is the highest with 264 pages of 1000, the bar at 4 has 28',
                'The tray twice, with the same crooked round outline. On the left the peas lie in clumps and leave gaps, on the right there is one in each of 100 fields',
                'Twenty short lines below each other with their numbers, and an upright line at 11/15',
                'Three columns of twenty short lines. The lines become shorter from left to right. Orange are number 8 on the left, 10, 15, 16 and 19 in the middle and 4 on the right',
                'A board with thirteen hooks in two rows. On each hook hangs a key with a tag, numbered from 1 to 13']),
    'vi': dict(
        pages='số tờ trong 1000', row='chuỗi dài nhất gồm những chữ giống nhau', loose='100 hạt đậu để tự do', fields='mỗi ô một hạt đậu', rounds='mỗi hàng rào {} lượt', fence='hàng rào', true='11/15',
        keys=['chắc không?', 'tin mới', 'một con số', 'giá cả', 'đếm', 'đợi', 'từng cặp số', 'phỏng đoán', 'một hàm số', 'về lâu dài', 'ngọn đồi', 'chuyến đi', 'trên giấy'],
        titles=['Biểu đồ cột. Cột ở số 6 cao nhất với 264 tờ trong 1000, cột ở số 4 có 28 tờ',
                'Cái khay vẽ hai lần, với cùng một đường viền tròn méo. Bên trái các hạt đậu chỗ dày chỗ thưa, bên phải mỗi ô trong 100 ô có một hạt',
                'Hai mươi đoạn thẳng ngắn xếp từ trên xuống, có đánh số, và một đường thẳng đứng ở 11/15',
                'Ba cột, mỗi cột hai mươi đoạn thẳng ngắn. Từ trái sang phải các đoạn ngắn dần. Màu cam là số 8 ở bên trái, các số 10, 15, 16, 19 ở giữa và số 4 ở bên phải',
                'Tấm bảng có mười ba cái móc xếp thành hai hàng. Mỗi móc treo một chìa khóa có thẻ, đánh số từ 1 đến 13']),
}


def longest_rows(t, num):
    s = Sheet(700, 340)
    x0, y0, w, h = 85, 275, 47, 215
    for q in range(0, 301, 100):
        s.line(x0, y0 - q * h / 300, x0 + 12 * w, y0 - q * h / 300, PALE, 1)
        s.text(x0 - 9, y0 - q * h / 300 + 5, q, GREY, at='end', size=14)
    for k in range(3, 15):
        q = 1000 * (short(100, k) - short(100, k - 1))
        x = x0 + (k - 3) * w
        s.rect(x + 3, y0 - q * h / 300, w - 6, q * h / 300, ORANGE if k < 5 else BLUE, None, opacity=.6)
        s.text(x + w / 2, y0 + 21, k, GREY, size=15)
        s.text(x + w / 2, y0 - q * h / 300 - 7, round(q), size=14)
    s.line(x0, y0, x0 + 12 * w, y0, GREY, 1.5)
    s.text(20, 26, t['pages'], at='start', size=15)
    s.text(x0 + 6 * w, y0 + 48, t['row'], size=15)
    return s


def pancake(t, num):
    s = Sheet(700, 290)
    u = 10.8
    for x0, name, peas in ((13, 'loose', LOOSE), (363, 'fields', FIELDS)):
        y0 = 40
        s.text(x0 + 15 * u, 24, t[name], bold=True)
        s.poly([(x0 + u * (MIDDLE[0] + edge(a) * cos(a)), y0 + u * (20 - MIDDLE[1] - edge(a) * sin(a))) for a in (2 * pi * k / 180 for k in range(180))], ORANGE, INK, 1.5, opacity=.25)
        if name == 'fields':
            for k in range(1, 10):
                s.line(x0 + 3 * k * u, y0, x0 + 3 * k * u, y0 + 20 * u, GREY, .7)
                s.line(x0, y0 + 2 * k * u, x0 + 30 * u, y0 + 2 * k * u, GREY, .7)
        s.rect(x0, y0, 30 * u, 20 * u, None, INK, 2, r=4)
        for x, y in peas:
            s.add(f'<circle cx="{x0 + u * x:.1f}" cy="{y0 + u * (20 - y):.1f}" r="3.6" fill="{BLUE if inside(x, y) else "#fff"}" stroke="{BLUE}" stroke-width="1.4"/>')
    return s


def row_of_fences(s, rounds, x, y0, step, colour):
    for k, (q, e) in enumerate(FENCES[rounds], 1):
        y, out = y0 + step * k, colour and k in missing(FENCES[rounds])
        s.line(x(q - e), y, x(q + e), y, ORANGE if out else BLUE, 4 if out else 2.4)
        for a in (q - e, q + e):
            s.line(x(a), y - 4, x(a), y + 4, ORANGE if out else BLUE, 2)


def twenty(t, num):
    s = Sheet(700, 440)
    def x(q): return 110 + (q - .5) * 1150
    for q in (.5, .6, .7, .8, .9):
        s.line(x(q), 22, x(q), 392, PALE, 1)
        s.text(x(q), 411, num(q, 1), GREY, size=14)
    row_of_fences(s, 100, x, 18, 18, False)
    for k in range(1, 21):
        s.text(60, 18 + 18 * k + 5, k, GREY, at='end', size=14)
    s.line(x(TRUE), 16, x(TRUE), 392, INK, 1.6)
    s.text(x(TRUE), 431, t['true'], bold=True, size=15)
    return s


def sixty(t, num):
    s = Sheet(700, 330)
    for i, rounds in enumerate((100, 400, 1600)):
        def x(q, i=i): return 125 + 230 * i + (q - TRUE) * 480
        s.text(x(TRUE), 24, t['rounds'].format(rounds), size=15, bold=True)
        row_of_fences(s, rounds, x, 34, 12.5, True)
        for k in missing(FENCES[rounds]):
            s.text(18 + 230 * i, 34 + 12.5 * k + 5, k, at='start', size=14, bold=True)
        s.line(x(TRUE), 38, x(TRUE), 294, INK, 1.5)
        s.text(x(TRUE), 315, t['true'], size=15)
    return s


def board(t, num):
    s = Sheet(700, 330)
    s.rect(8, 8, 684, 314, SAND, INK, 2, r=10)
    for k, name in enumerate(t['keys']):
        row, i = divmod(k, 7)
        x, y = 62 + 96 * i + 48 * row, 38 + 150 * row
        s.ring(x, y + 12, 10, colour=ORANGE, width=4, dash=None)
        s.line(x, y + 22, x, y + 58, ORANGE, 4)
        s.line(x, y + 48, x + 10, y + 48, ORANGE, 4)
        s.line(x, y + 57, x + 8, y + 57, ORANGE, 4)
        s.dot(x, y, INK, 4)
        s.rect(x - 46, y + 68, 92, 50, '#fff', INK, 1.3, r=5)
        s.text(x, y + 88, k + 1, bold=True)
        s.text(x, y + 108, name, size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((longest_rows, pancake, twenty, sixty, board), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
