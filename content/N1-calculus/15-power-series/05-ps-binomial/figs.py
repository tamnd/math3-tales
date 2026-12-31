"""The pictures of N1 15.5: the carpet, two rows of labels, the flat line, the lamp of the root, scaling, and the road."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import side

TEXT = {
    'en': dict(spans='height, spans', small='side 1, area 1', strip='x/2', hole='missing', cut='cut off: x²/8 wide', ring='the ring of light', power='exponent {}', stop='here it stops', on='and so on',
               light='the light B', square='its square', ratio='the square divided by 1 + x', side='the side', after='wick {}', dark='dark', area='area {}', times='read here, then times {}',
               road=[('Strips and corners', 'one label at each step'), ('The labels', '1, 1/2, −1/8, 1/16'), ('The rule', 'times (a − n)/(n + 1)'), ('A flat line', 'the square is 1 + x'), ('The light is the side', 'inside the ring'), ('Never at height 0', 'so it stays above the floor')],
               titles=['A square carpet with two strips and a missing corner, and two thin strips cut off', 'Two rows of labels, one that stops and one that goes on', 'The light, its square and a flat line', 'The square root of 1 + x and its lamp',
                       'Areas far away are read near the lamp', 'From strips and rule to the side of the carpet']),
    'vi': dict(spans='độ cao, gang', small='cạnh 1, diện tích 1', strip='x/2', hole='còn hở', cut='cắt bớt: rộng x²/8', ring='vòng sáng', power='số mũ {}', stop='dừng ở đây', on='và cứ thế',
               light='ánh sáng B', square='bình phương của nó', ratio='bình phương chia cho 1 + x', side='cạnh tấm thảm', after='sợi số {}', dark='tối', area='diện tích {}', times='đọc ở đây, rồi nhân {}',
               road=[('Dải vải và góc', 'mỗi bước được một nhãn'), ('Các nhãn', '1, 1/2, −1/8, 1/16'), ('Quy tắc', 'nhân với (a − n)/(n + 1)'), ('Đường nằm ngang', 'bình phương là 1 + x'), ('Ánh sáng là cạnh', 'ở trong vòng sáng'), ('Không chạm độ cao 0', 'nên luôn ở trên sàn')],
               titles=['Tấm thảm vuông có thêm hai dải và một góc hở, rồi hai dải mảnh bị cắt bớt', 'Hai hàng nhãn, một hàng dừng và một hàng đi mãi', 'Ánh sáng, bình phương của nó và một đường nằm ngang', 'Căn bậc hai của 1 + x và ngọn đèn của nó',
                       'Những diện tích ở xa được đọc gần đèn', 'Từ dải vải và quy tắc đến cạnh tấm thảm']),
}


def carpet(t, num):
    s = Sheet(700, 330)
    x, y, a, b = 50, 76, 200, 60                       # x/2 = 0.3, so x^2/8 = 0.045
    s.rect(x, y, a, a, BLUE, INK, opacity=.18)
    s.rect(x + a, y, b, a, ORANGE, INK, opacity=.4)
    s.rect(x, y - b, a, b, ORANGE, INK, opacity=.4)
    s.line(x + a, y - b, x + a + b, y - b, GREY, 2, '6 5')
    s.line(x + a + b, y - b, x + a + b, y, GREY, 2, '6 5')
    s.text(x + a / 2, y + a / 2 + 6, t['small'], size=16, bold=True)
    s.text(x + a / 2, y - b / 2 + 6, t['strip'], size=16, bold=True)
    s.text(x + a + b / 2, y + a / 2 + 6, t['strip'], size=16, bold=True)
    s.text(x + a + b / 2, y - b / 2 + 6, 'x²/4', size=16, bold=True)
    s.text(x + a + b + 10, y - b / 2 + 6, t['hole'], at='start', size=15)
    s.text(x + a / 2, y + a + 24, num(1), size=16)
    s.text(x + a + b / 2, y + a + 24, t['strip'], size=16)
    s.text(x - 16, y + a / 2 + 6, num(1), size=16)
    x, y, a, b = 415, 16, 260, 9
    s.rect(x, y + b, a - b, a - b, BLUE, INK, opacity=.18)
    s.rect(x, y, a, b, GREY, INK, opacity=.5)
    s.rect(x + a - b, y, b, a, GREY, INK, opacity=.5)
    s.line(x + a / 2, y + 40, x + a / 2, y + b + 3, INK, 1.5)
    s.text(x + a / 2, y + 58, t['cut'], size=15, bold=True)
    s.line(x + a - 60, y + 70, x + a - b - 3, y + 92, INK, 1.5)
    s.text(x + a / 2, y + a + 24, '1 + x/2', size=16)
    return s


def rows(t, num):
    s = Sheet(700, 250)
    for y, name, labels, steps in ((74, '3', ('1', '3', '3', '1', '0'), ('3/1', '2/2', '1/3', '0/4')), (178, '1/2', ('1', '1/2', '−1/8', '1/16', '−5/128'), ('(1/2)/1', '(−1/2)/2', '(−3/2)/3', '(−5/2)/4'))):
        s.text(20, y - 44, t['power'].format(name), at='start', size=16, bold=True)
        for k, c in enumerate(labels):
            x = 20 + k * 122
            s.rect(x, y - 24, 62, 42, BLUE if c != '0' else GREY, INK, r=7, opacity=.18)
            s.text(x + 31, y + 3, c, size=16, bold=True)
            if k:
                s.arrow(x - 57, y - 3, x - 4, y - 3, ORANGE, 2)
                s.text(x - 30, y + 36, '× ' + steps[k - 1], ORANGE, size=13)
    s.text(584, 78, t['stop'], at='start', size=15)
    s.arrow(574, 175, 612, 175, ORANGE, 2)
    s.text(618, 180, t['on'], at='start', size=15)
    return s


def three(t, num):
    s = Sheet(700, 320)
    x0, y0, u, h = 250, 280, 190, 115
    for v in (0, 1, 2):
        s.line(x0 - u - 10, y0 - v * h, x0 + u + 10, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - u - 20, y0 - v * h + 5, v, at='end', size=14)
    for x in (-1, 0, 1):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 25, num(x), size=15)
    xs = [k / 200 for k in range(-199, 200)]
    s.curve([(x0 + x * u, y0 - h) for x in xs], INK, 3)
    s.curve([(x0 + x * u, y0 - (1 + x) * h) for x in xs], ORANGE, 3)
    s.curve([(x0 - u * .9999, y0)] + [(x0 + x * u, y0 - sqrt(1 + x) * h) for x in xs], BLUE, 3.5)
    s.text(x0 + u + 16, y0 - 2 * h + 5, t['square'], ORANGE, 'start', 16, True)
    s.text(x0 + u + 16, y0 - 1.414 * h + 5, t['light'], BLUE, 'start', 16, True)
    s.text(x0 + u + 16, y0 - h + 5, t['ratio'], INK, 'start', 16, True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def root(t, num):
    s = Sheet(700, 370)
    x0, y0, u, h = 235, 310, 175, 125
    for v in (0, 1, 2):
        s.line(x0 - u - 10, y0 - v * h, 620, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - u - 18, y0 - v * h + 5, v, at='end', size=14)
    s.rect(x0 - u, y0 - 5, 2 * u, 10, ORANGE, opacity=.35)
    for x in (-1, 0, 1, 2):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 25, num(x), size=15)
    s.line(x0 + u, y0, x0 + u, 40, GREY, 1.5, '6 5')
    for last, dx, dy, at in ((1, 8, 5, 'start'), (2, 8, 5, 'start'), (5, 0, -8, 'middle'), (10, 12, -12, 'start')):
        pts = []
        for k in range(-100, 216):
            y = float(side(k / 100, last))
            if not 0 <= y <= 2.12:
                break
            pts.append((k / 100, y))
        s.curve([(x0 + x * u, y0 - y * h) for x, y in pts], ORANGE, 1.8)
        x, y = pts[-1]
        s.text(x0 + x * u + dx, y0 - y * h + dy, t['after'].format(last), ORANGE, at, 14, True)
    s.curve([(x0 - u, y0)] + [(x0 + k / 200 * u, y0 - sqrt(1 + k / 200) * h) for k in range(-199, 426)], BLUE, 3.5)
    s.text(x0 + .1 * u, y0 - 1.05 * h - 26, t['side'], BLUE, 'end', 16, True)
    s.text(x0 + 1.35 * u, y0 - .35 * h, t['dark'], ORANGE, size=16, bold=True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def scaling(t, num):
    s = Sheet(700, 270)
    for y, area, far, near, at, by in ((70, 10, '9', '1/9', 1 / 9, '3'), (190, 2, '1', '1/49', 1 / 49, '7/5')):
        x0, u = 90, 250
        s.line(x0, y, 660, y, INK, 2)
        s.rect(x0, y - 6, u, 12, ORANGE, opacity=.35)
        for x, name in ((0, '0'), (1, '1')):
            s.line(x0 + x * u, y - 6, x0 + x * u, y + 6, INK, 1.5)
            if name != far:
                s.text(x0 + x * u, y + 26, name, size=15)
        fx = 630 if far == '9' else x0 + u
        if far == '9':
            for k in (0, 7):
                s.line(480 + k, y + 8, 486 + k, y - 8, INK, 2)
        s.dot(fx, y, GREY, 6)
        s.text(fx, y + 26, far, size=15, bold=True)
        s.text(fx, y - 34, t['area'].format(area), GREY, size=16, bold=True)
        s.dot(x0 + at * u, y, BLUE, 7)
        s.path(f'M {fx - 8} {y - 14} Q {(fx + x0) / 2} {y - 62} {x0 + at * u + 14} {y - 16}', stroke=BLUE, width=2)
        s.arrow(x0 + at * u + 22, y - 20, x0 + at * u + 8, y - 11, BLUE, 2)
        s.text(x0 + at * u + (6 if far == '9' else 28), y + 26, near, BLUE, size=15, bold=True)
        s.text(x0 + at * u + 6, y + 48, t['times'].format(by), BLUE, 'start', 15)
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
    a, b, c, d, e, g = t['road']
    return fork(Sheet(700, 214), [(-1, 0, *a), (0, 0, *b), (1, 0, *c), (-1, 1, *d), (0, 1, *e, BLUE), (1, 1, *g)], [(0, [1]), (2, [1]), (1, [3, 5]), (3, [4]), (5, [4])])


def draw(lang, t, num):
    for i, picture in enumerate((carpet, rows, three, root, scaling, road), 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
