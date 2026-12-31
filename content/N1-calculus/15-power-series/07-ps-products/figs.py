"""The pictures of N1 15.7: the window, the slanted lines, triangle and square, the rabbit lamp, a lamp that undoes another, and the road."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EDGE, RABBITS

TEXT = {
    'en': dict(spans='height, spans', first='wicks of the first lamp', second='wicks of the second lamp', line='line {}', wide='width 2', high='height 2', triangle='slanted lines 0 to N', rest='panes left over', upto='up to N', half='N/2',
               curve='the rabbit lamp', after='after wick {}', lamp='the lamp 1 − x', undo='the lamp 1/(1 − x)', product='their product',
               road=[('Pairs of wicks', 'an endless table'), ('Slanted lines', 'one power on each line'), ('The product', 'up to the smaller radius'), ('The fraction 1/g', 'line 0 gives 1, the others 0'), ('The rabbits', '1, 1, 2, 3, 5, 8, 13')],
               titles=['A square window cut into panes', 'A table of pairs with slanted lines', 'The square of the first wicks and the triangle in it', 'The curve 1/(1 − x − x²) and its first wicks', 'Two curves whose product is 1', 'From the table of pairs to products and fractions']),
    'vi': dict(spans='độ cao, gang', first='các sợi của đèn thứ nhất', second='các sợi của đèn thứ hai', line='đường số {}', wide='rộng 2', high='cao 2', triangle='đường xiên 0 đến N', rest='phần dôi ra', upto='đến N', half='N/2',
               curve='đèn thỏ', after='sau sợi số {}', lamp='đèn 1 − x', undo='đèn 1/(1 − x)', product='tích của chúng',
               road=[('Các cặp sợi bấc', 'một bảng vô hạn'), ('Các đường xiên', 'mỗi đường một lũy thừa'), ('Tích', 'đến bán kính nhỏ hơn'), ('Phân số 1/g', 'đường 0 cho 1, còn lại 0'), ('Đàn thỏ', '1, 1, 2, 3, 5, 8, 13')],
               titles=['Cửa sổ vuông chia thành ô kính', 'Bảng các cặp và các đường xiên', 'Hình vuông của các sợi đầu và tam giác bên trong', 'Đường cong 1/(1 − x − x²) và vài sợi bấc đầu', 'Hai đường cong có tích bằng 1', 'Từ bảng các cặp đến tích và phân số']),
}
SHADES = [(BLUE, .55), (ORANGE, .55), (GREY, .45), (BLUE, .25), (ORANGE, .25), (GREY, .2), (BLUE, .12), (ORANGE, .12), (GREY, .1)]
NAMES = ['1', '1/2', '1/4', '1/8']


def window(t, num):
    s = Sheet(700, 360)
    x0, y0, u = 210, 310, 135
    at = [0]
    for k in range(5):
        at.append(at[-1] + 2 ** -k)
    for i in range(5):
        for j in range(5):
            colour, o = SHADES[i + j]
            w, h = u * 2 ** -i, u * 2 ** -j
            s.rect(x0 + at[i] * u, y0 - at[j] * u - h, w, h, colour, INK, 1, opacity=o)
    s.rect(x0, y0 - 2 * u, 2 * u, 2 * u, stroke=INK, width=2.5)
    for k, name in enumerate(NAMES):
        s.text(x0 + (at[k] + 2 ** -k / 2) * u, y0 + 22, name, size=15 if k < 3 else 12)
        s.text(x0 - 12, y0 - (at[k] + 2 ** -k / 2) * u + 5, name, at='end', size=15 if k < 3 else 12)
    for i, j, name in ((0, 0, '1'), (1, 0, '1/2'), (0, 1, '1/2'), (1, 1, '1/4'), (2, 0, '1/4'), (0, 2, '1/4')):
        s.text(x0 + (at[i] + 2 ** -i / 2) * u, y0 - (at[j] + 2 ** -j / 2) * u + 6, name, size=17 if i + j < 2 else 13, bold=True)
    s.text(x0 + 2 * u + 18, y0 - u, t['high'], at='start', size=16, bold=True)
    s.text(x0 + u, 28, t['wide'], size=16, bold=True)
    return s


def slants(t, num):
    s = Sheet(700, 340)
    x0, y0, w, h = 130, 262, 84, 46
    for n in range(5):
        ends = [(x0 + (n + .32) * w, y0 + .3 * h), (x0 - .32 * w, y0 - (n + .3) * h)]
        s.poly([(x + dx, y + dy) for (x, y), side in zip(ends, (1, -1), strict=True) for dx, dy in ((8 * side, -15 * side), (-8 * side, 15 * side))], ORANGE if n == 3 else GREY, opacity=.3 if n == 3 else .13)
    for i in range(6):
        for j in range(5):
            on, colour = i + j == 3, INK if i + j <= 4 else GREY
            for dx, dy, sign, size in ((-14, 6, 'a', 20), (-4, 11, i, 14), (7, 6, 'b', 20), (17, 11, j, 14)):
                s.text(x0 + i * w + dx, y0 - j * h + dy, sign, colour, size=size, bold=on)
    for i in range(6):
        s.text(x0 + i * w, y0 + 40, i, size=14)
    for j in range(5):
        s.text(x0 - 58, y0 - j * h + 5, j, size=14)
    s.text(x0 + 2.5 * w, y0 + 64, t['first'], size=15)
    s.text(14, 28, t['second'], at='start', size=15)
    s.text(x0 - 58 + 3.9 * w, 28, t['line'].format(3), ORANGE, 'start', 16, True)
    for j in range(5):
        for d in (-7, 0, 7):
            s.dot(x0 + 5.55 * w + d, y0 - j * h, GREY, 1.8)
    return s


def square(t, num):
    s = Sheet(700, 340)
    x0, y0, a, n = 190, 290, 25, 10
    for i in range(n):
        for j in range(n):
            s.rect(x0 + i * a, y0 - (j + 1) * a, a, a, BLUE if i + j < n else ORANGE, INK, .7, opacity=.35)
    s.line(x0 + n * a / 2, y0 + 6, x0 + n * a / 2, y0 - n * a - 6, INK, 2, '6 5')
    s.line(x0 - 6, y0 - n * a / 2, x0 + n * a + 6, y0 - n * a / 2, INK, 2, '6 5')
    s.text(x0 + n * a / 2, y0 + 26, t['half'], size=15)
    s.text(x0 - 14, y0 - n * a / 2 + 5, t['half'], at='end', size=15)
    s.text(x0 + n * a, y0 + 26, t['upto'], size=15)
    s.text(x0 - 14, y0 - n * a + 10, t['upto'], at='end', size=15)
    s.rect(x0 + n * a + 34, y0 - 200, 18, 18, ORANGE, INK, 1, opacity=.35)
    s.text(x0 + n * a + 62, y0 - 186, t['rest'], at='start', size=16)
    s.rect(x0 + n * a + 34, y0 - 80, 18, 18, BLUE, INK, 1, opacity=.35)
    s.text(x0 + n * a + 62, y0 - 66, t['triangle'], at='start', size=16)
    return s


def rabbits(t, num):
    s = Sheet(700, 350)
    x0, y0, u, h = 300, 300, 400, 42
    for v in range(0, 7):
        s.line(60, y0 - v * h, 640, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        if v % 2 == 0:
            s.text(48, y0 - v * h + 5, v, at='end', size=14)
    s.rect(x0 - EDGE * u, y0 - 5, 2 * EDGE * u, 10, ORANGE, opacity=.35)
    for x in (-.5, 0, .5):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 25, num(x), size=15)
    s.line(x0 + EDGE * u, y0 + 6, x0 + EDGE * u, 40, GREY, 1.5, '6 5')
    s.text(x0 + EDGE * u, y0 + 25, num(.618, 3), GREY, size=15)
    for last in (2, 5):
        s.curve([(x0 + k / 200 * u, y0 - float(sum(RABBITS[n] * (k / 200) ** n for n in range(last + 1))) * h) for k in range(-118, 166) if sum(RABBITS[n] * (k / 200) ** n for n in range(last + 1)) < 6.2], ORANGE, 1.8)
    s.curve([(x0 + k / 200 * u, y0 - h / (1 - k / 200 - (k / 200) ** 2)) for k in range(-118, 107)], BLUE, 3.5)
    s.text(x0 + .43 * u, y0 - 5.4 * h, t['curve'], BLUE, 'end', 16, True)
    s.text(x0 + .72 * u, y0 - 2.05 * h, t['after'].format(2), ORANGE, 'start', 14, True)
    s.text(x0 + .72 * u, y0 - 5.1 * h, t['after'].format(5), ORANGE, 'start', 14, True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def undo(t, num):
    s = Sheet(700, 330)
    x0, y0, u, h = 300, 285, 230, 56
    for v in range(5):
        s.line(60, y0 - v * h, 560, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(48, y0 - v * h + 5, v, at='end', size=14)
    for x in (-1, -.5, 0, .5, 1):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 25, num(x), size=15)
    s.curve([(x0 - u + 6, y0 - h), (x0 + u - 6, y0 - h)], INK, 3)
    for x in (x0 - u, x0 + u):
        s.ring(x, y0 - h, 5, 5, INK, 2, '')
    s.curve([(x0 - u, y0 - 2 * h), (x0 + u, y0)], ORANGE, 3)
    s.curve([(x0 + k / 100 * u, y0 - h / (1 - k / 100)) for k in range(-100, 77)], BLUE, 3.5)
    s.text(x0 + .62 * u, y0 - 3.6 * h, t['undo'], BLUE, 'end', 16, True)
    s.text(x0 - .72 * u, y0 - 2.05 * h, t['lamp'], ORANGE, 'start', 16, True)
    s.text(x0 + u + 12, y0 - h - 8, t['product'], INK, 'start', 16, True)
    s.text(20, 24, t['spans'], at='start', size=15)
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
    return fork(Sheet(700, 332), [(-.5, 0, *a), (.5, 0, *b), (-.5, 1, *c, BLUE), (.5, 1, *d, BLUE), (.5, 2, *e, ORANGE)], [(0, [1]), (1, [2, 3]), (3, [4])])


def draw(lang, t, num):
    for i, picture in enumerate((window, slants, square, rabbits, undo, road), 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
