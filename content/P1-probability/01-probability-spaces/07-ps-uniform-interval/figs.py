"""The six pictures of P1 1.7: a ribbon of an hour, four looks at a moment, the fractions, a needle, two areas."""
from math import cos, pi, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import VISITS, clock, fractions

TEXT = {
    'en': dict(
        eight='8.00', nine='9.00', stop='.', part='{} minutes', moment='8.23',
        looks=['an hour', '6 minutes', '36 seconds', '3.6 seconds'],
        crack='crack', rim='a quarter of a rim', radius='radius 1', yes='crosses', no='does not cross', x='distance', cover='width covered',
        alice='Alice: angles alike', oliver='Oliver: widths alike', dist='distance from the crack', cross='crosses',
        angle='angle', width='width covered',
        road=[('A ribbon', 'equal lengths alike'), ('Length', 'is the chance'), ('A moment', 'weighs 0'), ('A list', 'weighs 0 too'), ('An hour', 'fits on no list'), ('At random', 'say what is alike')],
        titles=['A ribbon from 8.00 to 9.00 with three blue stretches of 12, 3 and 9 minutes',
                'Four ribbons one below the other, each showing a tenth of the one above, with the same moment marked in all of them',
                'Many lines on a ribbon, one for each fraction with a denominator up to 12. The half is the tallest, then come the thirds and the quarters',
                'Floor planks with two needles. One lies across a crack, the other lies within a plank',
                'A rectangle with a hill and a square with a triangle, the parts below the lines coloured. Beside them a quarter of a rim in nine pieces, with their widths on the radius',
                'Six steps: a ribbon, length, a moment, a list, an hour, at random']),
    'vi': dict(
        eight='8:00', nine='9:00', stop=':', part='{} phút', moment='8:23',
        looks=['một giờ', '6 phút', '36 giây', '3,6 giây'],
        crack='khe', rim='một phần tư vành', radius='bán kính 1', yes='cắt khe', no='không cắt khe', x='khoảng cách', cover='bề ngang chiếm',
        alice='Alice: các góc như nhau', oliver='Oliver: các bề ngang như nhau', dist='khoảng cách đến khe', cross='cắt khe',
        angle='góc', width='bề ngang chiếm',
        road=[('Dải ruy băng', 'dài bằng nhau thì như nhau'), ('Độ dài', 'chính là xác suất'), ('Một khoảnh khắc', 'nặng 0'), ('Một danh sách', 'cũng nặng 0'), ('Cả một giờ', 'danh sách nào chứa nổi'), ('Ngẫu nhiên', 'cái gì như nhau?')],
        titles=['Dải ruy băng từ 8:00 đến 9:00 có ba quãng màu xanh dài 12, 3 và 9 phút',
                'Bốn dải ruy băng xếp chồng, mỗi dải phóng to một phần mười dải bên trên, cùng một khoảnh khắc được đánh dấu trên cả bốn',
                'Nhiều vạch trên dải ruy băng, mỗi vạch là một phân số có mẫu số đến 12. Vạch một nửa cao nhất, rồi đến các phần ba và phần tư',
                'Sàn gỗ với hai cây kim. Một cây nằm vắt qua khe, cây kia nằm gọn trong tấm ván',
                'Một hình chữ nhật có quả đồi và một hình vuông có hình tam giác, phần dưới các đường được tô màu. Bên cạnh là một phần tư vành đĩa cắt làm chín khúc, bề ngang của chúng nối nhau trên bán kính',
                'Sáu bước: dải ruy băng, độ dài, một khoảnh khắc, một danh sách, cả một giờ, ngẫu nhiên']),
}


def hour(part, stop):
    return f'8{stop}{round(clock(part)):02d}'


def ribbon(s, t, _):
    x0, w = 40, 620
    s.rect(x0, 50, w, 46, SAND, GREY)
    for a, b in ((float(a), float(b)) for a, b in VISITS):
        s.rect(x0 + w * a, 50, w * (b - a), 46, BLUE, opacity=.6)
        s.text(x0 + w * (a + b) / 2, 38, t['part'].format(round(clock(b - a))), BLUE, bold=True, size=15)
        for v in (a, b):
            s.line(x0 + w * v, 96, x0 + w * v, 104, INK, 1.5)
        if clock(b - a) > 5:
            s.text(x0 + w * a, 122, hour(a, t['stop']), size=14)
            s.text(x0 + w * b, 122, hour(b, t['stop']), size=14)
        else:
            s.text(x0 + w * a - 4, 122, hour(a, t['stop']), at='end', size=14)
            s.text(x0 + w * b + 4, 122, hour(b, t['stop']), at='start', size=14)
    s.text(x0, 144, t['eight'], GREY, size=14)
    s.text(x0 + w, 144, t['nine'], GREY, size=14)


def looks(s, t, _):
    x0, w = 160, 500
    here = 23 / 60
    for k, name in enumerate(t['looks']):
        y = 30 + 66 * k
        s.text(x0 - 14, y + 20, name, at='end', size=15)
        s.rect(x0, y, w, 30, SAND, GREY)
        spot = x0 + w * here
        if k < 3:
            half = w / 20
            s.rect(spot - half, y, 2 * half, 30, BLUE, opacity=.45)
            below = (x0, x0 + w)
            s.line(spot - half, y + 30, below[0], y + 66, GREY, 1, '4 4')
            s.line(spot + half, y + 30, below[1], y + 66, GREY, 1, '4 4')
        s.line(spot, y - 4, spot, y + 34, ORANGE, 2.5)
        if not k:
            s.text(spot, y - 10, t['moment'], ORANGE, bold=True, size=15)
        here = .5


def tall(q):
    """The height of the line of a fraction with the denominator q."""
    return 300 / q + 6 if q > 1 else 172


def crowd(s, t, _):
    x0, w, y0 = 40, 620, 200
    for f in fractions(12):
        x, q = x0 + w * float(f), f.denominator
        s.line(x, y0, x, y0 - tall(q), BLUE if q < 5 else GREY, 2.5 if q < 5 else 1.5)
    s.rect(x0, y0, w, 16, SAND, GREY)
    for p, q in ((0, 1), (1, 1), (1, 2), (1, 3), (2, 3), (1, 4), (3, 4)):
        s.text(x0 + w * p / q, y0 - tall(q) - 8, f'{p}/{q}' if q > 1 else str(p), BLUE, bold=True, size=15)
    s.text(x0, y0 + 36, t['eight'], GREY, size=14)
    s.text(x0 + w, y0 + 36, t['nine'], GREY, size=14)


def needles(s, t, _):
    unit = 92                                              # one inch, the length of the needle
    ys = (34, 34 + 2 * unit)
    s.rect(20, ys[0], 660, 2 * unit, SAND)
    s.line(20, ys[0], 680, ys[0], INK, 3)
    s.line(20, ys[1], 680, ys[1], INK, 3)
    s.text(676, ys[0] - 10, t['crack'], at='end', size=15)
    s.text(676, ys[1] + 22, t['crack'], at='end', size=15)
    for x, d, deg, colour, word in ((150, .3, 60, ORANGE, t['yes']), (470, .72, 40, BLUE, t['no'])):
        y = ys[0] + d * unit
        dx, dy = unit / 2 * cos(radians(deg)), unit / 2 * sin(radians(deg))
        s.line(x - dx, y + dy, x + dx, y - dy, colour, 5)
        s.dot(x, y, INK, 4)
        s.arrow(x, y, x, ys[0] + 2, GREY, 1.5)
        s.line(x + unit * .95, y - dy, x + unit * .95, y + dy, colour, 2)
        for v in (y - dy, y + dy):
            s.line(x + unit * .95 - 5, v, x + unit * .95 + 5, v, colour, 2)
        s.text(x + unit * .95 + 10, y + 5, t['cover'], colour, at='start', size=14)
        s.text(x - 12, (y if d > .5 else y + 60) - (40 if d > .5 else 0) + 5, t['x'], GREY, at='end', size=14)
        s.text(x, ys[1] - 22, word, colour, bold=True)


def areas(s, t, num):
    h, y0 = 130, 186
    for x0, w, name, colour, ends, below in ((48, 204, t['alice'], ORANGE, ('0°', '90°'), t['angle']), (338, 130, t['oliver'], BLUE, ('0', '1'), t['width'])):
        s.rect(x0, y0 - h, w, h, SAND, GREY)
        if colour == ORANGE:
            top = [(x0 + w * i / 60, y0 - h / 2 * sin(pi / 2 * i / 60)) for i in range(61)]
        else:
            top = [(x0, y0), (x0 + w, y0 - h / 2)]
        s.poly([*top, (x0 + w, y0), (x0, y0)], colour, opacity=.45)
        s.curve(top, colour, 3)
        s.text(x0 + w / 2, y0 - h - 18, name, colour, bold=True, size=14)
        s.text(x0 + w * .74, y0 - 16, '1/π' if colour == ORANGE else '1/4', bold=True)
        s.text(x0, y0 + 20, ends[0], size=14)
        s.text(x0 + w, y0 + 20, ends[1], size=14)
        s.text(x0 + w / 2, y0 + 20, below, GREY, size=14)
        for v in (0, .5, 1):
            s.text(x0 - 8, y0 - h * v + (0 if not v else 5), num(v), at='end', size=14)
        if colour == ORANGE:
            s.text(x0 + 10, y0 - h + 22, t['dist'], GREY, at='start', size=14)
    x0, n = 552, 9                                         # the rim in equal steps, and the height of each step on the radius
    spots = [(x0 + h * sin(pi / 2 * i / n), y0 - h * cos(pi / 2 * i / n)) for i in range(n + 1)]
    for i, ((xa, ya), (xb, yb)) in enumerate(zip(spots, spots[1:], strict=False)):
        colour = BLUE if i % 2 else ORANGE
        s.line(x0, yb, xb, yb, GREY, 1, '3 4')
        s.line(xa, ya, xb, yb, colour, 4)
        s.line(x0, ya, x0, yb, colour, 6)
    s.text(x0 + h / 2, y0 - h - 18, t['rim'], bold=True, size=14)
    s.text(x0 + h / 2, y0 + 20, t['radius'], GREY, size=14)


def draw(lang, t, num):
    for i, (make, height) in enumerate([(ribbon, 158), (looks, 270), (crowd, 248), (needles, 246), (areas, 220)]):
        s = Sheet(700, height)
        make(s, t, num)
        s.save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
