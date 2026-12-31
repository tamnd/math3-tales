"""The pictures of P1 5.3."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BACK, SEVEN, SEVEN_BACK, SMALL, SPREAD, SPREAD_BACK, TOWNS, share

TEXT = {
    'en': dict(
        front='this way', lamp='a lantern of the street', two='two lanterns: 3', one='one lantern: 15', none='no lantern: 10', how=['A square is made of the lot', 'at its left and the lot below it.'], first='first lot', second='second lot',
        a='First lot: 21 of 56', b='Second lot: 21 of 56', out='lots stay outside', back='lots go back', lanterns='lanterns in the hand', drawn='lots drawn', var='variance',
        exact='exact law', binom='binomial law', ask=['100 people asked', '400 people asked'], towns=['500 people', '5000 people', '5,000,000 people'],
        road=[('The handful', 'count the hands, not the rows'), ('First and last', 'exchange the two places'), ('The mean', 'as if lots went back'),
              ('The variance', 'smaller than with return'), ('The large urn', 'nearly binomial'), ('The spoon', 'the sample counts')],
        titles=['A small litter with a crown and seven numbered handles', 'Twenty-eight squares for the handfuls of two lots', 'Two boards of 56 squares, with three rows and three columns in orange',
                'Bars for no, one and two lanterns, with and without return', 'A straight line and an arch for the variance of the count', 'Two nearly equal groups of bars',
                'Six bands around one half', 'The steps of the tale']),
    'vi': dict(
        front='hướng đi', lamp='chiếc đèn của phố', two='hai đèn: 3', one='một đèn: 15', none='không đèn: 10', how=['Mỗi ô gồm lá ở đầu hàng bên trái', 'và lá ở chân cột bên dưới.'], first='lá thứ nhất', second='lá thứ hai',
        a='Lá thứ nhất: 21 trên 56', b='Lá thứ hai: 21 trên 56', out='thăm nằm lại bên ngoài', back='thăm được thả lại', lanterns='số đèn trong tay', drawn='số lá đã rút', var='phương sai',
        exact='phân phối đúng', binom='phân phối nhị thức', ask=['hỏi 100 người', 'hỏi 400 người'], towns=['500 người', '5000 người', '5 000 000 người'],
        road=[('Nắm thăm', 'đếm nắm, không đếm hàng'), ('Đầu và cuối', 'đổi hai chỗ cho nhau'), ('Trung bình', 'như khi thả thăm lại'),
              ('Phương sai', 'nhỏ hơn khi thả lại'), ('Chiếc bình lớn', 'gần như nhị thức'), ('Chiếc thìa', 'cỡ mẫu mới quan trọng')],
        titles=['Chiếc kiệu nhỏ có vương miện và bảy tay cầm đánh số', 'Hai mươi tám ô vuông cho các nắm hai lá thăm', 'Hai bảng 56 ô, một bảng có ba hàng màu cam, một bảng có ba cột màu cam',
                'Các cột cho không, một và hai đèn, khi trả lại và khi không trả lại', 'Một đường thẳng và một đường vòng cung cho phương sai', 'Hai nhóm cột gần bằng nhau',
                'Sáu dải quanh một nửa', 'Các bước của truyện']),
}


def lantern(s, x, y, colour=ORANGE):
    s.line(x, y - 22, x, y - 14, INK, 1.5)
    s.rect(x - 9, y - 14, 18, 24, colour, INK, 1.2, r=7)
    s.line(x - 6, y - 14, x + 6, y - 14, INK, 2)
    s.line(x - 6, y + 10, x + 6, y + 10, INK, 2)


def litter(t, num):
    s = Sheet(700, 270)
    s.rect(210, 80, 280, 110, SAND, INK, r=10)
    spots = [(270, 80, 40, 1), (350, 80, 40, 2), (430, 80, 40, 3), (270, 190, 230, 4), (350, 190, 230, 5), (430, 190, 230, 6), (210, 135, 0, 7)]
    for x, y, end, n in spots:
        if n == 7:
            s.line(210, 135, 160, 135, INK, 6)
            s.ring(140, 135, 19, INK, 1.5, '#fff')
            s.text(140, 141, num(n))
        else:
            s.line(x, y, x, end + (6 if y == 80 else -6), INK, 6)
            at = end - 14 if y == 80 else end + 14
            s.ring(x, at, 19, INK, 1.5, '#fff')
            s.text(x, at + 6, num({1: 3, 2: 2, 3: 1, 4: 6, 5: 5, 6: 4}[n]))
    x, y = 350, 158
    s.poly([(x - 40, y), (x - 40, y - 30), (x - 20, y - 14), (x, y - 44), (x + 20, y - 14), (x + 40, y - 30), (x + 40, y)], ORANGE)
    lantern(s, 472, 34)
    lantern(s, 96, 141)
    s.arrow(520, 135, 590, 135, GREY, 2)
    s.text(600, 140, t['front'], GREY, at='start', size=15)
    lantern(s, 526, 210)
    s.text(546, 215, t['lamp'], at='start', size=14)
    return s


def handfuls(t, num):
    s = Sheet(700, 292)
    w = 32
    mark = [True] * 3 + [False] * 5
    for i in range(8):
        for x, y in ((60 + i * w + w / 2, 272), (42, 14 + (7 - i) * w + w / 2)):
            s.dot(x, y, ORANGE if mark[i] else BLUE, 7)
        for j in range(i + 1, 8):
            k = mark[i] + mark[j]
            s.rect(60 + i * w + 1, 14 + (7 - j) * w + 1, w - 2, w - 2, (BLUE, ORANGE, ORANGE)[k], r=3, opacity=(.3, .4, 1)[k])
    for n, (key, colour, o) in enumerate((('two', ORANGE, 1), ('one', ORANGE, .4), ('none', BLUE, .3))):
        s.rect(400, 70 + n * 44, 26, 26, colour, r=3, opacity=o)
        s.text(440, 89 + n * 44, t[key], at='start')
    for n, line in enumerate(t['how']):
        s.text(400, 228 + n * 22, line, at='start', size=15)
    return s


def grids(t, num):
    s = Sheet(700, 330)
    w = 28
    for k in range(2):
        x0, y0 = 70 + k * 340, 62
        s.text(x0 + 4 * w, 26, t['ab'[k]], bold=True)
        s.text(x0 + 4 * w, 50, t['second'], size=14)
        for i in range(8):
            for j in range(8):
                hot = (j if k else i) < 3
                if i == j:
                    s.rect(x0 + j * w + 1, y0 + i * w + 1, w - 2, w - 2, 'none', GREY, 1, r=3)
                else:
                    s.rect(x0 + j * w + 1, y0 + i * w + 1, w - 2, w - 2, ORANGE if hot else BLUE, r=3, opacity=.85 if hot else .25)
        s.text(x0 - 24, y0 + 8 * w + 24, t['first'], at='start', size=14)
        s.line(x0 - 10, y0, x0 - 10, y0 + 8 * w, GREY, 2)
        s.line(x0, y0 - 6, x0 + 8 * w, y0 - 6, GREY, 2)
    return s


def pairs(t, num, left, right, names, scale, digits, below, high=290):
    """Two bars for each number of lanterns."""
    s = Sheet(700, high)
    base = high - 62
    step = 560 / len(left)
    s.line(50, base, 650, base, GREY, 1.5)
    for k, (a, b) in enumerate(zip(left, right, strict=True)):
        mid = 70 + step * (k + .5)
        for h, x, o in ((float(a), mid - 62, .35), (float(b), mid + 4, .9)):
            s.rect(x, base - h * scale, 58, h * scale, ORANGE, r=2, opacity=o)
            s.text(x + 29, base - h * scale - 8, num(h, digits), size=14)
        s.text(mid, base + 22, num(k))
    s.text(350, base + 48, t[below], size=15)
    for i, (name, o) in enumerate(zip(names, (.35, .9), strict=True)):
        s.rect(440, 22 + i * 27, 16, 16, ORANGE, r=3, opacity=o)
        s.text(466, 36 + i * 27, name, at='start', size=15)
    return s


def two_ways(t, num):
    return pairs(t, num, BACK, SMALL, (t['back'], t['out']), 300, 3, 'lanterns', 300)


def seven(t, num):
    return pairs(t, num, SEVEN_BACK, SEVEN, (t['binom'], t['exact']), 220, 4, 'lanterns', 300)


def arch(t, num):
    s = Sheet(700, 320)
    x0, y0, u, v = 90, 262, 62, 118
    for j in range(3):
        s.line(x0, y0 - j * v * .9, x0 + 8 * u, y0 - j * v * .9, PALE if j else GREY, 1 if j else 1.5)
        s.text(x0 - 12, y0 - j * v * .9 + 5, num(j), GREY, at='end', size=14)
    for n in range(9):
        s.text(x0 + n * u, y0 + 22, num(n), GREY, size=14)
    s.line(x0, y0, x0 + 8 * u, y0 - float(SPREAD_BACK[8]) * v * .9, GREY, 2, dash='6 5')
    s.curve([(x0 + n / 20 * u, y0 - 15 / 64 * (n / 20) * (8 - n / 20) / 7 * v * .9) for n in range(161)], ORANGE)
    for n in range(1, 9):
        s.dot(x0 + n * u, y0 - float(SPREAD_BACK[n]) * v * .9, GREY, 5)
        s.dot(x0 + n * u, y0 - float(SPREAD[n]) * v * .9, ORANGE, 6)
    s.text(x0 + 5 * u, y0 - 162, t['back'], GREY, at='end')
    s.text(x0 + 4 * u, y0 - 26, t['out'], ORANGE)
    s.text(x0 - 40, 26, t['var'], at='start', size=15)
    s.text(x0 + 8 * u, y0 + 46, t['drawn'], at='end', size=15)
    return s


def bands(t, num):
    s = Sheet(700, 300)
    for k, n in enumerate((100, 400)):
        x0 = 310 + k * 220
        s.text(x0, 28, t['ask'][k], bold=True, size=15)
        s.line(x0, 44, x0, 246, GREY, 1.5, dash='4 4')
        for i, town in enumerate(TOWNS):
            y, d = 72 + i * 62, share(town, n) * 1800
            s.rect(x0 - d, y - 15, 2 * d, 30, (ORANGE, BLUE)[k], r=3, opacity=.55)
            if k == 0:
                s.text(30, y + 6, t['towns'][i], at='start')
        s.line(x0 - 95, 250, x0 + 95, 250, GREY, 1.5)
        for q in (.45, .5, .55):
            s.line(x0 + (q - .5) * 1800, 246, x0 + (q - .5) * 1800, 254, GREY, 1.5)
            s.text(x0 + (q - .5) * 1800, 274, num(q, 2), GREY, size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    pictures = [litter, handfuls, grids, two_ways, arch, seven, bands, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
