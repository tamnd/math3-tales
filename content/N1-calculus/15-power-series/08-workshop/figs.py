"""The pictures of the workshop of N1 Chapter 15: rows of biscuits, areas under the hill, the lamp with handles, and four taps."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import rows

TEXT = {
    'en': dict(count=['3 biscuits: 3 rows', '4 biscuits: 4 rows', '5 biscuits: 1 row'], spans='height, spans', hill='the hill 1/(1 + x²)', four='four times this area', whole='the whole area is π/4', thin='minus the strip from 0 to 1/239', light='the light for 1, 0, −1', half='half a span', labels='1, 1, 1/2, 1/6, 1/24',
               titles=['The eight rows of the length 5', 'The area under the hill, near mark 0 and up to mark 1', 'The hill and the light of the labels 1, 0, −1', 'Four old taps on a wall']),
    'vi': dict(count=['3 chiếc bánh: 3 hàng', '4 chiếc bánh: 4 hàng', '5 chiếc bánh: 1 hàng'], spans='độ cao, gang', hill='ngọn đồi 1/(1 + x²)', four='bốn lần diện tích này', whole='cả diện tích là π/4', thin='trừ dải từ 0 đến 1/239', light='ánh sáng với nhãn 1, 0, −1', half='nửa gang', labels='1, 1, 1/2, 1/6, 1/24',
               titles=['Tám hàng bánh dài 5', 'Diện tích dưới ngọn đồi, gần vạch 0 và đến vạch 1', 'Ngọn đồi và ánh sáng của các nhãn 1, 0, −1', 'Bốn vòi nước cũ trên tường']),
}


def hill(x):
    return 1 / (1 + x * x)


def biscuits(t, num):
    s = Sheet(700, 300)
    for i, (count, words) in enumerate(zip((3, 4, 5), t['count'], strict=True)):
        x0 = 30 + i * 226
        s.text(x0 + 95, 34, words, size=16, bold=True)
        for j, row in enumerate(sorted((r for r in rows(5) if len(r) == count), reverse=True)):
            at = x0
            for k in row:
                s.rect(at + 2, 56 + j * 56, 38 * k - 4, 34, BLUE if k == 1 else ORANGE, INK, 1.5, 8, .55)
                s.text(at + 19 * k, 79 + j * 56, k, size=16)
                at += 38 * k
    return s


def areas(t, num):
    s = Sheet(700, 320)
    x0, y0, u, h = 90, 270, 400, 200
    under = lambda a, b: [(x0 + a * u, y0)] + [(x0 + (a + (b - a) * k / 60) * u, y0 - hill(a + (b - a) * k / 60) * h) for k in range(61)] + [(x0 + b * u, y0)]
    s.poly(under(0, 1), SAND)
    s.poly(under(0, .2), BLUE, opacity=.6)
    s.line(x0, y0, x0 + 1.4 * u, y0, INK, 1.5)
    s.curve([(x0 + k / 50 * u, y0 - hill(k / 50) * h) for k in range(71)], INK, 3)
    s.line(x0 + 1 / 239 * u, y0, x0 + 1 / 239 * u, y0 - h, ORANGE, 3)
    s.line(x0 + u, y0, x0 + u, y0 - h / 2, INK, 1.5)
    for x, name in ((0, '0'), (.2, '1/5'), (1, '1')):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 26, name, size=16)
    s.text(x0 - 14, y0 - h + 6, '1', at='end', size=16)
    s.text(x0 + .6 * u, y0 - 60, t['whole'], size=16, bold=True)
    s.text(x0 + 110, 34, t['four'], BLUE, 'start', 16, True)
    s.arrow(x0 + 104, 32, x0 + 48, y0 - h + 46, BLUE, 2)
    s.text(x0 + .62 * u, 66, t['thin'], ORANGE, 'start', 16, True)
    s.arrow(x0 + .61 * u, 62, x0 + 4, y0 - h - 2, ORANGE, 2)
    s.text(x0 + 1.4 * u, y0 - hill(1.2) * h - 24, t['hill'], INK, 'end', 16, True)
    return s


def handles(t, num):
    s = Sheet(700, 340)
    x0, y0, u, h = 330, 290, 240, 215
    for v in (0, .5, 1):
        s.line(x0 - u, y0 - v * h, x0 + u, y0 - v * h, INK if v == 0 else PALE, 1.5)
        s.text(x0 - u - 14, y0 - v * h + 5, num(v), at='end', size=15)
    for x in (-1, -.5, 0, .5, 1):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 26, num(x), size=15)
    s.curve([(x0 + k / 40 * u, y0 - (1 - (k / 40) ** 2) * h) for k in range(-40, 41)], ORANGE, 3.5)
    for k in range(-40, 40, 4):
        s.curve([(x0 + (k + j / 2) / 40 * u, y0 - hill((k + j / 2) / 40) * h) for j in range(5)], INK, 3)
    s.line(x0 + u, y0 - 3, x0 + u, y0 - h / 2, BLUE, 4)
    s.text(x0 + u + 12, y0 - h / 4 + 5, t['half'], BLUE, 'start', 16, True)
    s.text(x0 + .62 * u, y0 - .84 * h, t['hill'], INK, 'start', 16, True)
    s.text(x0, y0 - .3 * h, t['light'], ORANGE, size=16, bold=True)
    s.text(20, 26, t['spans'], at='start', size=15)
    return s


def taps(t, num):
    s = Sheet(700, 300)
    for r in range(6):
        cuts = [10] + [x for x in range(10 + 45 * (r % 2), 690, 90) if x > 10] + [690]
        for a, b in zip(cuts, cuts[1:], strict=False):
            s.rect(a, 14 + r * 45, b - a, 45, SAND, 'white', 3)
    s.line(40, 90, 660, 90, GREY, 12)
    for i in range(4):
        x = 115 + i * 156
        s.line(x, 84, x, 122, GREY, 12)
        s.path(f'M{x} 118H{x + 30}Q{x + 42} 118 {x + 42} 132V150', stroke=GREY, width=14)
        s.line(x - 22, 66, x + 22, 66, BLUE, 8)
        s.line(x, 66, x, 90, BLUE, 6)
    s.line(115, 126, 115, 176, INK, 1.5)
    s.rect(32, 176, 176, 38, 'white', INK, 1.5, 6)
    s.text(120, 201, t['labels'], size=17, bold=True)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((biscuits, areas, handles, taps), 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
