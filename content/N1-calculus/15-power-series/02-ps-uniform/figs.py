"""The pictures of N1 15.2: heights that fall behind, wicks for four visitors, the bet, a band, shares at the rope, a jump, and the fork."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import NEED

TEXT = {
    'en': dict(mark='mark', spans='height, spans', wicks='{} wicks', full='the full curve', need='wicks', edge='edge', rope='rope', at='at mark {}',
               first='First game', second='Second game', keeper='the keeper names a number', oliver='Oliver goes to a mark', w1='Oliver wins', w2='the keeper wins', band='band',
               jump='jump of 1 span', never='cannot be', thin='band of 0.1', half='halfway', yours='your mark', wick='wick',
               road=[('One number for all marks?', 'the marks of an interval'), ('The whole ring', 'first lamp: no'), ('Behind a rope', 'always yes'), ('Up to the edge', 'yes, if the bill is finite'),
                     ('No jump behind the rope', 'a thin band shows it'), ('No jump in the ring', 'a rope halfway to the edge')],
               titles=['The curve of the first lamp and three running heights', 'The number of wicks at four marks', 'The bet in two orders', 'The band around the curve between two ropes',
                       'Sizes of shares at the rope and behind it', 'A jump against a thin band, and a rope halfway', 'Where one number of wicks is enough, and what follows']),
    'vi': dict(mark='vạch', spans='độ cao, gang', wicks='{} sợi bấc', full='đường cong đầy đủ', need='số sợi bấc', edge='mép', rope='dây thừng', at='ở vạch {}',
               first='Kiểu thứ nhất', second='Kiểu thứ hai', keeper='bác giữ đèn hô một số', oliver='Oliver chọn một vạch', w1='Oliver thắng', w2='bác giữ đèn thắng', band='dải',
               jump='nhảy 1 gang', never='không thể có', thin='dải 0,1', half='chính giữa', yours='vạch đang xét', wick='sợi bấc',
               road=[('Một số cho mọi vạch?', 'các vạch của một đoạn'), ('Cả vòng sáng', 'đèn đầu tiên: không'), ('Phía trong dây', 'luôn có'), ('Tới tận mép', 'có, nếu hóa đơn hữu hạn'),
                     ('Trong dây: không nhảy', 'nhờ một dải hẹp'), ('Cả vòng: không nhảy', 'chăng dây ở chính giữa')],
               titles=['Đường cong của ngọn đèn đầu tiên và ba độ cao dở dang', 'Số sợi bấc cần ở bốn vạch', 'Cuộc cá cược theo hai thứ tự', 'Dải quanh đường cong ở giữa hai sợi dây',
                       'Độ lớn các phần góp ở chỗ chăng dây và phía trong', 'Bước nhảy trước một dải hẹp, và sợi dây ở chính giữa', 'Khi nào một số sợi bấc là đủ, và được gì']),
}


def full(x):
    return 1 / (1 - x)


def part(x, k):
    """The height after k wicks of the first lamp."""
    return (1 - x ** k) / (1 - x)


def axes(s, x0, y0, u, h, ticks, rows, right, t, num):
    for v in rows:
        s.line(x0 - u, y0 - v * h, x0 + right, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - u - 12, y0 - v * h + 5, v, at='end', size=14)
    for x in ticks:
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 24, num(x), size=14)


def heights(t, num):
    s = Sheet(700, 370)
    x0, y0, u, h = 330, 310, 260, 21
    axes(s, x0, y0, u, h, (-1, -.5, 0, .5, .9, 1), (0, 5, 10), 262, t, num)
    s.line(x0 + u, y0, x0 + u, 40, GREY, 1.3, '6 5')
    xs = [k / 400 for k in range(-392, 397)]
    for k, colour in ((5, ORANGE), (11, ORANGE), (20, ORANGE)):
        pts = [(x, part(x, k)) for x in xs if part(x, k) < 12.6]
        s.curve([(x0 + x * u, y0 - v * h) for x, v in pts], colour, 2)
        x, v = pts[-1]
        s.text(x0 + u + 12, y0 - v * h + (0 if k == 20 else 5), t['wicks'].format(k), colour, 'start', 14, True)
    s.curve([(x0 + x * u, y0 - full(x) * h) for x in xs if full(x) < 12.6], BLUE, 3.5)
    s.text(x0 + .74 * u, y0 - 7.6 * h, t['full'], BLUE, 'end', 15, True)
    s.text(20, 24, t['spans'], at='start', size=15)
    s.text(x0 - .25 * u, y0 + 44, t['mark'], size=14)
    return s


def needs(t, num):
    s = Sheet(700, 270)
    s.text(100, 28, t['mark'], at='end', size=15)
    s.text(120, 28, t['need'], at='start', size=15)
    for i, x in enumerate((.5, .9, .95, .99)):
        y, w = 48 + 54 * i, NEED[x] * .42
        s.text(100, y + 25, num(x), at='end', size=17, bold=True)
        s.rect(120, y, w, 36, ORANGE if x == .99 else BLUE, INK, 1, opacity=.8)
        s.text(120 + w + 10, y + 25, num(NEED[x]), at='start', size=16, bold=True)
    return s


def bet(t, num):
    s = Sheet(700, 330)
    for x, title, one, two, win, colour in ((180, t['first'], t['keeper'], t['oliver'], t['w1'], ORANGE), (520, t['second'], t['oliver'], t['keeper'], t['w2'], BLUE)):
        s.text(x, 34, title, size=17, bold=True)
        for y, k, line in ((60, 1, one), (150, 2, two)):
            s.rect(x - 140, y, 280, 60, SAND, INK, r=9)
            s.dot(x - 112, y + 30, INK, 14)
            s.text(x - 112, y + 35, k, '#ffffff', size=15, bold=True)
            s.text(x - 88, y + 36, line, at='start', size=15)
        s.arrow(x, 122, x, 146, INK, 2)
        s.arrow(x, 212, x, 240, INK, 2)
        s.rect(x - 100, 244, 200, 50, colour, INK, r=9, opacity=.2)
        s.text(x, 275, win, size=16, bold=True)
    return s


def band(t, num):
    s = Sheet(700, 390)
    x0, y0, u, h = 320, 330, 270, 23
    axes(s, x0, y0, u, h, (-.9, 0, .5, .9), (0, 5, 10), 285, t, num)
    xs = [k / 400 for k in range(-360, 361)]
    s.poly([(x0 + x * u, y0 - (full(x) + 1) * h) for x in xs] + [(x0 + x * u, y0 - (full(x) - 1) * h) for x in reversed(xs)], BLUE, opacity=.18)
    s.curve([(x0 + x * u, y0 - full(x) * h) for x in [k / 400 for k in range(-360, 369)] if full(x) < 12.7], BLUE, 3)
    s.curve([(x0 + x * u, y0 - part(x, 22) * h) for x in [k / 400 for k in range(-394, 396)] if part(x, 22) < 12.7], ORANGE, 2.2)
    for x in (-.9, .9):
        s.line(x0 + x * u, y0, x0 + x * u, 46, INK, 3)
        s.text(x0 + x * u - (12 if x > 0 else -12), 62, t['rope'], at='end' if x > 0 else 'start', size=15, bold=True)
    s.text(x0 + .97 * u, y0 - 10.5 * h, t['wicks'].format(22), ORANGE, 'start', 15, True)
    s.text(x0 + .7 * u, y0 - 6.8 * h, t['full'], BLUE, 'end', 15, True)
    s.text(x0 - .45 * u, y0 - 2.1 * h, t['band'], BLUE, size=15)
    s.text(20, 24, t['spans'], at='start', size=15)
    s.text(x0 - .35 * u, y0 + 44, t['mark'], size=14)
    return s


def shares(t, num):
    s = Sheet(700, 290)
    y0, h, w = 220, 250, 24
    for v in (.2, .4, .6):
        s.line(40, y0 - v * h, 690, y0 - v * h, PALE, 1)
        s.text(34, y0 - v * h + 5, num(v), at='end', size=13)
    for x0, x, name in ((45, .5, t['at'].format(num(.5))), (270, .7, t['at'].format(num(.7))), (495, .9, t['rope'] + ', ' + num(.9))):
        s.line(x0, y0, x0 + 8 * w, y0, INK, 1.5)
        for i in range(8):
            n = i + 4
            s.rect(x0 + 3 + i * w, y0 - .9 ** n * h, w - 6, .9 ** n * h, 'none', GREY, 1.2)
            s.rect(x0 + 3 + i * w, y0 - x ** n * h, w - 6, x ** n * h, ORANGE if x == .9 else BLUE, INK, 1, opacity=.85)
            s.text(x0 + (i + .5) * w, y0 + 19, n, size=13)
        s.text(x0 + 4 * w, y0 + 50, name, size=16, bold=True)
    return s


def jump(t, num):
    s = Sheet(700, 270)

    def f(x):
        return 150 + 45 * sqrt(1 + x / 200) * x / 170

    xs = range(-150, 151, 5)
    # left: a curve without jumps, its band, and a jump of ten band widths
    x0, y0, h = 180, 310, 1
    s.poly([(x0 + x, y0 - (f(x) + 10) * h) for x in xs] + [(x0 + x, y0 - (f(x) - 10) * h) for x in reversed(xs)], ORANGE, opacity=.25)
    s.curve([(x0 + x, y0 - f(x)) for x in xs], ORANGE, 2)
    s.curve([(x0 + x, y0 - f(x) + 4) for x in xs if x <= 0], BLUE, 3.5)
    s.curve([(x0 + x, y0 - f(x) - 96) for x in xs if x >= 0], BLUE, 3.5)
    s.dot(x0, y0 - f(0) + 4, BLUE, 5)
    s.dot(x0, y0 - f(0) - 96, BLUE, 5)
    s.dot(x0, y0 - f(0) - 96, '#ffffff', 3)
    s.line(x0, y0 - f(0) - 88, x0, y0 - f(0) - 4, INK, 1.4, '5 4')
    s.text(x0 - 12, y0 - f(0) - 52, t['jump'], at='end', size=15, bold=True)
    s.text(x0 + 60, y0 - f(0) - 68, t['never'], BLUE, 'start', 15, True)
    s.text(x0 + 60, y0 - f(0) + 34, t['thin'], ORANGE, 'start', 15, True)
    # right: the marks from 0.96 to 1, to scale
    a, c, y = 420, 650, 180
    x, b = a + (c - a) / 2, a + (c - a) * 3 / 4
    s.line(390, y, 685, y, GREY, 2)
    s.line(a, y, c, y, BLUE, 7)
    for at, name in ((a, .96), (c, 1)):
        s.line(at, y - 9, at, y + 9, INK, 2)
        s.text(at, y + 30, num(name), size=15)
    s.dot(x, y, ORANGE, 7)
    s.text(x, y + 30, num(.98), size=15)
    s.text(x, y + 52, t['yours'], ORANGE, size=14, bold=True)
    s.line(b, y - 62, b, y + 9, INK, 4)
    s.text(b, y + 30, num(.99), size=15)
    s.text(b, y - 92, t['rope'], size=15, bold=True)
    s.text(b, y - 73, t['half'], size=14)
    s.text(c, y - 22, t['edge'], size=15, bold=True)
    return s


def fork(s, boxes, links, w=208, h=68, down=118, y=14):
    """Boxes at (column, row) and arrows between them. A box with several arrows below it is a question, and each arrow is one answer."""
    at = [(350 + c * 234, y + r * down) for c, r, *_ in boxes]
    for (x, top), (_, _, title, line, *fill) in zip(at, boxes, strict=True):
        s.rect(x - w / 2, top, w, h, fill[0] if fill else SAND, INK, r=9, opacity=.18 if fill else 1)
        s.text(x, top + 29, title, bold=True, size=15)
        s.text(x, top + 51, line, size=14)
    for a, ends in links:
        x, top = at[a]
        for b in ends:
            bx, below = at[b]
            if below == top:
                side = 1 if bx > x else -1
                s.arrow(x + side * (w / 2 + 3), top + h / 2, bx - side * (w / 2 + 3), top + h / 2, INK, 2)
                continue
            s.line(x, top + h + 3, x, top + h + 22, INK, 2)
            s.line(x, top + h + 22, bx, top + h + 22, INK, 2)
            s.arrow(bx, top + h + 22, bx, below - 3, INK, 2)
    return s


def road(t, num):
    a, b, c, d, e, f = t['road']
    return fork(Sheet(700, 332), [(0, 0, *a), (-1, 1, *b, ORANGE), (0, 1, *c, BLUE), (1, 1, *d), (0, 2, *e, BLUE), (1, 2, *f, BLUE)], [(0, [1, 2, 3]), (2, [4]), (4, [5])])


def draw(lang, t, num):
    for i, picture in enumerate((heights, needs, bet, band, shares, jump, road), 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
