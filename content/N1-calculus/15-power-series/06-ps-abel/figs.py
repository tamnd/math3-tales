"""The pictures of N1 15.6: two ways to the edge, the weights, the band, three lamps at the edge, the endless hop, and the road."""
from math import atan, log, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import S, weight

TEXT = {
    'en': dict(spans='height, spans', alice='Alice walks', oliver='Oliver, at mark 1', at='mark {}', mark='mark', weight='weight', total='number of the total', goal='goal s', band='all later totals', early='finitely many early ones', after='after wick',
               names=('ln 2', 'π/4', '√2'), walk='Alice comes near 1/2',
               road=[('Sit on the edge', 'the totals come to rest at s'), ('The weighted mean', 'the early totals fade'), ('Walk to the edge', 'the light goes to s'), ('And back?', 'not always: 1, −1, 1, −1')],
               titles=['Totals at the edge and the walk to it', 'The weights of the totals at two marks', 'Early totals far away and later ones in a band', 'Three curves that reach their value at the edge', 'A walk to one half and a light that hops for ever',
                       'From the totals to the walk, and no way back']),
    'vi': dict(spans='độ cao, gang', alice='Alice đi tới', oliver='Oliver, tại vạch 1', at='vạch {}', mark='vạch', weight='trọng số', total='số thứ tự của tổng', goal='đích s', band='mọi tổng về sau', early='hữu hạn tổng đầu', after='sau sợi số',
               names=('ln 2', 'π/4', '√2'), walk='Alice tới gần 1/2',
               road=[('Ngồi trên mép', 'các tổng đứng yên ở s'), ('Trung bình có trọng số', 'các tổng đầu nhạt dần'), ('Đi tới mép', 'ánh sáng tiến về s'), ('Còn ngược lại?', 'không chắc: 1, −1, 1, −1')],
               titles=['Các tổng ở mép và đường đi tới đó', 'Trọng số của các tổng ở hai vạch', 'Các tổng đầu nằm xa, các tổng về sau trong một dải', 'Ba đường cong tới đúng giá trị của mình ở mép', 'Đi bộ tới một phần hai, và chấm sáng nhảy mãi',
                       'Từ các tổng đến đường đi bộ, và không có đường về']),
}


def edge(t, num, curve, totals, goal, start=0, top=1.):
    """Left: the curve inside the ring, up to the stroke at mark 1. Right, on an axis of its own: the totals at mark 1, one after the other."""
    s = Sheet(700, 350)
    x0, y0, u, h, right = 60, 290, 280, 215 / top, 410
    for v in (0, .5, 1):
        for a, b in ((x0, x0 + u + 5), (right, 684)):
            s.line(a, y0 - v * h, b, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 12, y0 - v * h + 5, num(v), at='end', size=14)
    s.line(x0, y0 - goal * h, 684, y0 - goal * h, GREY, 1.5, '6 5')
    s.rect(x0 + u - 5, 56, 10, y0 - 56, SAND, GREY)
    for x in (0, .5, 1):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 25, num(x), size=15)
    s.curve([(x0 + k / 200 * u, y0 - curve(k / 200) * h) for k in range(200)], BLUE, 3.5)
    pts = [(right + 12 + 28 * k, y0 - v * h) for k, v in enumerate(totals)]
    s.poly(pts, stroke=ORANGE, width=1.5, closed=False)
    for k, (x, y) in enumerate(pts):
        s.dot(x, y, ORANGE, 5)
        s.text(x, y0 + 25, k + start, ORANGE, size=14)
    s.text(x0 + u / 2, y0 + 48, t['mark'], size=14)
    s.text(right + 137, y0 + 48, t['after'], ORANGE, size=14)
    s.text(20, 24, t['spans'], at='start', size=15)
    s.text(right, 40, t['oliver'], ORANGE, 'start', 16, True)
    return s


def ways(t, num):
    s = edge(t, num, lambda x: log(1 + x), S[1:11], log(2), 1)
    s.text(60 + .52 * 280, 290 - .52 * 215, t['alice'], BLUE, 'end', 16, True)
    return s


def weights(t, num):
    s = Sheet(700, 330)
    for x0, x, top, count in ((50, .5, .5, 11), (390, .9, .1, 26)):
        y0, h, w = 270, 190, 286 / count
        s.line(x0 - 6, y0, x0 + 292, y0, INK, 1.5)
        for n in range(count):
            s.rect(x0 + n * w + 1, y0 - weight(x, n) / top * h, w - 2, weight(x, n) / top * h, BLUE if n < 10 else ORANGE, opacity=.65)
            if n % 5 == 0:
                s.text(x0 + (n + .5) * w, y0 + 20, n, size=14)
        s.text(x0 - 8, y0 - h + 5, num(top), at='end', size=14)
        s.line(x0 - 4, y0 - h, x0 + 4, y0 - h, INK, 1.5)
        s.text(x0 + 150, 40, t['at'].format(num(x)), size=17, bold=True)
        s.text(x0 + 150, y0 + 44, t['total'], size=14)
    s.text(20, 40, t['weight'], at='start', size=14)
    return s


def band(t, num):
    s = Sheet(700, 320)
    x0, y0, u, h = 60, 280, 20, 215
    goal, eps, cut = log(2), .09, 6
    s.rect(x0 + cut * u - 9, y0 - (goal + eps) * h, 620 - cut * u + 9, 2 * eps * h, BLUE, opacity=.2)
    s.line(x0, y0 - goal * h, 680, y0 - goal * h, GREY, 1.5, '6 5')
    s.line(x0 - 10, y0, 680, y0, INK, 1.5)
    for v in (0, .5, 1):
        s.text(x0 - 22, y0 - v * h + 5, num(v), at='end', size=14)
        s.line(x0 - 16, y0 - v * h, x0 - 10, y0 - v * h, INK, 1.5)
    s.poly([(x0 + n * u, y0 - v * h) for n, v in enumerate(S[:31])], stroke=PALE, width=1.5, closed=False)
    for n, v in enumerate(S[:31]):
        s.dot(x0 + n * u, y0 - v * h, ORANGE if n < cut else BLUE, 5)
        if n % 5 == 0:
            s.text(x0 + n * u, y0 + 22, n, size=14)
    s.text(x0 + 8.5 * u, y0 - .22 * h, t['early'], ORANGE, 'start', 16, True)
    s.text(x0 + 18 * u, y0 - (goal + eps) * h - 12, t['band'], BLUE, size=16, bold=True)
    s.text(676, y0 - goal * h + 36, t['goal'], GREY, 'end', 14, True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def three(t, num):
    s = Sheet(700, 340)
    x0, y0, u, h = 90, 290, 440, 155
    for v in (0, .5, 1, 1.5):
        s.line(x0, y0 - v * h, 590, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 12, y0 - v * h + 5, num(v), at='end', size=14)
    s.rect(x0 + u - 5, 30, 10, y0 - 30, SAND, GREY)
    for x in (0, .5, 1):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 25, num(x), size=15)
    for curve, name, colour, dy in ((lambda x: log(1 + x), 0, BLUE, 16), (atan, 1, ORANGE, -6), (lambda x: sqrt(1 + x), 2, INK, 6)):
        s.curve([(x0 + k / 100 * u, y0 - curve(k / 100) * h) for k in range(101)], colour, 3)
        s.dot(x0 + u, y0 - curve(1) * h, colour, 7)
        s.text(x0 + u + 18, y0 - curve(1) * h + dy, t['names'][name], colour, 'start', 18, True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def hop(t, num):
    s = edge(t, num, lambda x: 1 / (1 + x), [1, 0] * 5, .5)
    s.text(60 + .4 * 280, 290 - .4 * 215, t['walk'], BLUE, size=16, bold=True)
    s.ring(340, 290 - .5 * 215, 8, 8, BLUE, 2.5, '')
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
    a, b, c, d = t['road']
    return fork(Sheet(700, 214), [(-1, 0, *a, BLUE), (0, 0, *b), (1, 0, *c, BLUE), (0, 1, *d, ORANGE)], [(0, [1]), (1, [2]), (2, [3])])


def draw(lang, t, num):
    for i, picture in enumerate((ways, weights, band, three, hop, road), 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
