"""The pictures of N1 15.3: the lath, four wicks, sinking waves, the layers of an area, lamp and slope lamp, and the road."""
from math import pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both

TEXT = {
    'en': dict(spans='height, spans', mark='mark', lath='the lath', curve='1/(1 − x)', wick='wick {}', slope='slope {}', wave='wave {}', rest='the later wicks', height='slope 1',
               lamps=[('the lamp', 'c₀,  c₁x,  c₂x²,  c₃x³'), ('the slope lamp', 'c₁,  2c₂x,  3c₃x²'), 'slope of each wick', 'area of each wick'],
               road=[('One rope, a thin band', 'the last tale'), ('Areas wick by wick', 'a strip a hair high'), ('Slopes wick by wick', 'the edge of the area moves'), ('A number', '0.6931 from ten wicks'), ('The labels', 'read off at mark 0')],
               titles=['A straight lath touches the curve at mark 0.5', 'The curves of the wicks 1 to 4 with their slopes', 'Three waves that sink and stay steep at mark 0', 'The area from mark 0 to 0.5 in layers',
                       'The lamp and the slope lamp', 'From the band to areas and slopes']),
    'vi': dict(spans='độ cao, gang', mark='vạch', lath='thanh gỗ', curve='1/(1 − x)', wick='sợi số {}', slope='độ dốc {}', wave='sóng số {}', rest='các sợi về sau', height='độ dốc 1',
               lamps=[('ngọn đèn', 'c₀,  c₁x,  c₂x²,  c₃x³'), ('đèn độ dốc', 'c₁,  2c₂x,  3c₃x²'), 'độ dốc của từng sợi', 'diện tích của từng sợi'],
               road=[('Dây thừng, dải hẹp', 'từ câu chuyện trước'), ('Diện tích từng sợi', 'dải cao một sợi tóc'), ('Độ dốc từng sợi', 'cho mép diện tích chạy'), ('Một con số', '0,6931 từ mười sợi'), ('Các nhãn', 'đọc được ở vạch 0')],
               titles=['Thanh gỗ thẳng chạm đường cong ở vạch 0,5', 'Đường cong của các sợi số 1 đến 4 và độ dốc của chúng', 'Ba làn sóng thấp dần mà vẫn dốc ở vạch 0', 'Diện tích từ vạch 0 đến vạch 0,5 xếp thành lớp',
                       'Ngọn đèn và đèn độ dốc', 'Từ dải hẹp đến diện tích và độ dốc']),
}


def lath(t, num):
    s = Sheet(700, 350)
    x0, y0, u, h = 200, 300, 460, 58
    for v in range(5):
        s.line(x0 - 110, y0 - v * h, x0 + 420, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 120, y0 - v * h + 5, v, at='end', size=14)
    for k in range(-2, 10):
        s.line(x0 + k * u / 10, y0 - 4, x0 + k * u / 10, y0 + 4, INK, 1.2)
    for x in (0, .5):
        s.text(x0 + x * u, y0 + 26, num(x), size=15, bold=True)
    s.text(x0 + .8 * u, y0 + 26, t['mark'], size=14)
    s.line(x0, y0, x0 + .9 * u, y0 - 3.6 * h, ORANGE, 6)
    s.curve([(x0 + k / 200 * u, y0 - h / (1 - k / 200)) for k in range(-46, 157)], BLUE, 3.5)
    s.line(x0 + .5 * u, y0, x0 + .5 * u, y0 - 2 * h, INK, 1.5, '6 5')
    s.dot(x0 + .5 * u, y0 - 2 * h, INK, 6)
    s.text(x0 + .5 * u + 12, y0 - h + 5, num(2), at='start', size=16, bold=True)
    s.text(x0 + .9 * u + 8, y0 - 3.6 * h + 4, t['lath'], ORANGE, 'start', 15, True)
    s.text(x0 + .74 * u, y0 - 4.05 * h, t['curve'], BLUE, 'end', 17, True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def wicks(t, num):
    s = Sheet(700, 250)
    u, y0 = 130, 200
    for i, value in enumerate((1, 1, .75, .5)):
        n, x0 = i + 1, 28 + 168 * i
        s.line(x0, y0, x0 + u, y0, INK, 1.5)
        s.line(x0, y0, x0, y0 - u, INK, 1.5)
        s.curve([(x0 + k / 60 * u, y0 - (k / 60) ** n * u) for k in range(61)], BLUE, 3)
        h = .5 ** n
        s.line(x0 + .2 * u, y0 - (h - .3 * value) * u, x0 + .8 * u, y0 - (h + .3 * value) * u, ORANGE, 3)
        s.dot(x0 + .5 * u, y0 - h * u, INK, 5)
        s.line(x0 + .5 * u, y0 - 4, x0 + .5 * u, y0 + 4, INK, 1.5)
        s.text(x0 + .5 * u, y0 + 22, num(.5), size=14)
        s.text(x0 - 6, y0 - u + 5, 1, at='end', size=14)
        s.text(x0 - 6, y0 + 5, 0, at='end', size=14)
        s.text(x0 + .5 * u, 30, t['wick'].format(n), size=15, bold=True)
        s.text(x0 + .5 * u, 50, t['slope'].format(('1', '1', '3/4', '1/2')[i]), ORANGE, size=15)
    return s


def waves(t, num):
    s = Sheet(700, 300)
    x0, y0, u, h = 50, 150, 92, 92
    s.line(x0 - 20, y0, x0 + 2 * pi * u + 10, y0, INK, 1.5)
    for v in (-1, 1):
        s.line(x0, y0 - v * h, x0 + 2 * pi * u, y0 - v * h, PALE, 1)
        s.text(x0 - 10, y0 - v * h + 5, num(v), at='end', size=14)
    for n, colour, w in ((1, GREY, 2), (3, BLUE, 2.5), (9, ORANGE, 3)):
        s.curve([(x0 + k / 600 * 2 * pi * u, y0 - sin(n * k / 600 * 2 * pi) / n * h) for k in range(601)], colour, w)
    s.line(x0, y0, x0 + .95 * u, y0 - .95 * h, INK, 1.8, '6 5')
    s.text(x0 + .62 * u, y0 - .95 * h - 14, t['height'], at='middle', size=15, bold=True)
    s.text(x0 + 2.7 * u, y0 - .75 * h, t['wave'].format(1), GREY, 'start', 15, True)
    s.text(x0 + pi / 2 * u, y0 + h / 3 + 20, t['wave'].format(3), BLUE, size=15, bold=True)
    s.text(x0 + 5.4 * u, y0 - 26, t['wave'].format(9), ORANGE, size=15, bold=True)
    s.dot(x0, y0, INK, 5)
    s.text(x0, y0 + 24, 0, size=14)
    return s


def layers(t, num):
    s = Sheet(700, 360)
    x0, y0, u, h = 90, 310, 620, 125
    xs = [k / 100 for k in range(51)]

    def top(x, k):
        return y0 - float(sum(x ** n for n in range(k))) * h

    for k in range(4):
        s.poly([(x0 + x * u, top(x, k)) for x in xs] + [(x0 + x * u, top(x, k + 1)) for x in reversed(xs)], (BLUE, ORANGE)[k % 2], '#ffffff', 1, opacity=.75 - .09 * k)
        y = y0 - (sum(.5 ** n for n in range(k)) + .5 ** (k + 1)) * h
        s.text(x0 + .5 * u + 14, y + 5, t['wick'].format(k) + ':  ' + ('1/2', '1/8', '1/24', '1/64')[k], at='start', size=15)
    s.poly([(x0 + x * u, top(x, 4)) for x in xs] + [(x0 + x * u, y0 - h / (1 - x)) for x in reversed(xs)], INK, opacity=.8)
    s.curve([(x0 + x * u, y0 - h / (1 - x)) for x in xs], INK, 2.5)
    s.text(x0 + .5 * u + 14, y0 - 2 * h - 2, t['rest'], at='start', size=15)
    s.line(x0, y0, x0 + .5 * u + 40, y0, INK, 1.5)
    for v in (0, 1, 2):
        s.text(x0 - 12, y0 - v * h + 5, v, at='end', size=14)
    for x in (0, .5):
        s.text(x0 + x * u, y0 + 24, num(x), size=15)
    s.text(x0 + .25 * u, y0 + 40, t['mark'], size=14)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def lamps(t, num):
    s = Sheet(700, 250)
    (a, a2), (b, b2), down, up = t['lamps']
    for x, title, line, colour in ((150, a, a2, BLUE), (550, b, b2, ORANGE)):
        s.rect(x - 130, 85, 260, 80, colour, INK, r=10, opacity=.18)
        s.text(x, 116, title, size=17, bold=True)
        s.text(x, 145, line, size=17)
    s.line(150, 82, 150, 45, INK, 2)
    s.line(150, 45, 550, 45, INK, 2)
    s.arrow(550, 45, 550, 81, INK, 2)
    s.text(350, 34, down, size=16)
    s.line(550, 168, 550, 205, INK, 2)
    s.line(550, 205, 150, 205, INK, 2)
    s.arrow(150, 205, 150, 169, INK, 2)
    s.text(350, 230, up, size=16)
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
    a, b, c, d, e = t['road']
    return fork(Sheet(700, 214), [(-1, 0, *a), (0, 0, *b, BLUE), (1, 0, *c, BLUE), (0, 1, *d, ORANGE), (1, 1, *e, ORANGE)], [(0, [1]), (1, [2, 3]), (2, [4])])


def draw(lang, t, num):
    for i, picture in enumerate((lath, wicks, waves, layers, lamps, road), 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
