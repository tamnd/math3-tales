"""The six pictures of T1 8.7. The numbers come from sums.py. Orange is the brown herd in the first two pictures and a second side that is a multiple of 5 in the ring."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import D0, DOTS, RING, SMALL_BULLS, seed

TEXT = {
    'en': dict(sep=', ', names=('white', 'black', 'dappled'), brown='brown bulls', parts=('5/6 of the black', '9/20 of the dappled', '13/42 of the white'),
               square='white and black', triangle='dappled and brown', floors='floors', digits='digits', rule='half a digit for each floor', power='power', step='each arrow: times (3, 2)',
               pages='47 pages, 206,545 digits', card='a postcard', side=('large side of the seed', 'small side of the seed'), root='with the root of 4,729,494', do='to the power 2329', first='The large side of this power is h.',
               titles=['Three bars. 2226 white bulls are 1335 and 891, 1602 black bulls are 711 and 891, 1580 dappled bulls are 689 and 891.',
                       'A square of 6 by 6 dots in two colours beside a triangle with 8 rows of dots in two colours.',
                       'A cloud of dots with floors from 0 to 74 and digits from 0 to 34, close to a straight line.',
                       'A ring of six stations with the remainders 3 2, 2 2, 4 0, 2 3, 3 3, 1 0. The third and the sixth are orange.',
                       '47 small pages on the left. On the right a card with a number of 45 digits, a number of 41 digits and the power 2329.',
                       'Six boxes: seven rules, whole cows, square and triangle, Pell again, half a digit for each floor, a short name.'],
               road=[('Seven rules', 'only the ratios'), ('Whole cows', 'times 4657'), ('Square, triangle', 'two small wishes'),
                     ('Pell again', 'so the herd exists'), ('Half a digit', 'for each floor'), ('A short name', 'a power of the seed')]),
    'vi': dict(sep='; ', names=('trắng', 'đen', 'đốm'), brown='bò đực nâu', parts=('5/6 số bò đực đen', '9/20 số bò đực đốm', '13/42 số bò đực trắng'),
               square='trắng và đen', triangle='đốm và nâu', floors='số tầng', digits='số chữ số', rule='nửa chữ số mỗi tầng', power='bậc', step='mỗi mũi tên: nhân với (3; 2)',
               pages='47 trang, 206\u2009545 chữ số', card='một tấm bưu thiếp', side=('cạnh lớn của hạt giống', 'cạnh nhỏ của hạt giống'), root='đi với căn của 4\u2009729\u2009494', do='lũy thừa bậc 2329', first='Cạnh lớn của lũy thừa này là h.',
               titles=['Ba thanh. 2226 bò đực trắng gồm 1335 và 891, 1602 bò đực đen gồm 711 và 891, 1580 bò đực đốm gồm 689 và 891.',
                       'Hình vuông 6 nhân 6 chấm hai màu cạnh hình tam giác 8 hàng chấm hai màu.',
                       'Một đám chấm với số tầng từ 0 đến 74 và số chữ số từ 0 đến 34, nằm gần một đường thẳng.',
                       'Vòng sáu trạm với các số dư 3 2, 2 2, 4 0, 2 3, 3 3, 1 0. Trạm thứ ba và thứ sáu màu cam.',
                       'Bên trái 47 trang giấy nhỏ. Bên phải một tấm thiếp ghi một số 45 chữ số, một số 41 chữ số và số mũ 2329.',
                       'Sáu ô: bảy quy tắc, bò nguyên con, vuông và tam giác, lại là Pell, mỗi tầng nửa chữ số, tên ngắn.'],
               road=[('Bảy quy tắc', 'chỉ có tỉ lệ'), ('Bò nguyên con', 'gấp 4657 lần'), ('Vuông, tam giác', 'hai điều kiện nhỏ'),
                     ('Lại là Pell', 'nên đàn bò tồn tại'), ('Nửa chữ số', 'cho mỗi tầng'), ('Tên ngắn', 'lũy thừa của hạt giống')]),
}


def bars(t, num):
    s = Sheet(700, 250)
    u, brown = .235, SMALL_BULLS[3]
    for row, (name, part, total) in enumerate(zip(t['names'], t['parts'], SMALL_BULLS[:3], strict=True)):
        y, cut = 20 + row * 74, (total - brown) * u
        s.text(76, y + 30, name, at='end', bold=True)
        s.rect(90, y, cut, 46, PALE, INK, 1.5)
        s.text(90 + cut / 2, y + 20, str(total - brown), bold=True)
        s.text(90 + cut / 2, y + 38, part, size=14)
        s.rect(90 + cut, y, brown * u, 46, ORANGE, INK, 1.5, opacity=.45)
        s.text(90 + cut + brown * u / 2, y + 20, str(brown), bold=True)
        s.text(90 + cut + brown * u / 2, y + 38, t['brown'], size=14)
        s.text(90 + total * u + 10, y + 30, f'= {total}', at='start', bold=True)
    return s


def shapes(t, num):
    s = Sheet(700, 290)
    for i in range(6):
        for j in range(6):
            white = i * 6 + j < 21
            s.dot(90 + j * 34, 40 + i * 34, INK, 13)
            if white:
                s.dot(90 + j * 34, 40 + i * 34, '#fff', 11)
    s.text(175, 268, t['square'], bold=True)
    for row in range(8):
        for k in range(row + 1):
            brown = row >= 6
            x, y = 520 + (k - row / 2) * 32, 28 + row * 28
            s.dot(x, y, ORANGE if brown else INK, 12)
            if not brown:
                s.dot(x, y, PALE, 10)
                s.dot(x - 3, y - 2, INK, 2.5)
                s.dot(x + 4, y + 3, INK, 2.5)
    s.text(520, 268, t['triangle'], bold=True)
    return s


def cloud(t, num):
    s = Sheet(700, 380)
    x0, y0, u, v = 70, 330, 8.1, 8.1
    s.arrow(x0, y0, 690, y0, INK, 2)
    s.arrow(x0, y0, x0, 14, INK, 2)
    for k in range(10, 71, 10):
        s.line(x0 + k * u, y0, x0 + k * u, y0 + 6, INK, 1.5)
        s.text(x0 + k * u, y0 + 24, str(k), size=15)
    for k in range(5, 36, 5):
        s.line(x0 - 6, y0 - k * v, x0, y0 - k * v, INK, 1.5)
        s.text(x0 - 12, y0 - k * v + 5, str(k), at='end', size=15)
    s.line(x0, y0, x0 + 74 * u, y0 - 37 * v, ORANGE, 2.5, dash='8 5')
    for n, k in sorted(set(DOTS.values())):
        s.dot(x0 + n * u, y0 - k * v, BLUE, 3.5)
    s.text(690, y0 + 44, t['floors'], at='end', size=15)
    s.text(x0 + 12, 26, t['digits'], at='start', size=15)
    s.text(x0 + 250, 70, t['rule'], ORANGE, size=16, bold=True)
    return s


def ring(t, num):
    s = Sheet(700, 370)
    cx, cy = 350, 185
    spots = [(cx + 215 * cos(-pi / 2 + (k + 1) * pi / 3), cy + 128 * sin(-pi / 2 + (k + 1) * pi / 3)) for k in range(6)]
    for k, (x, y) in enumerate(spots):
        a, b = spots[k - 1]
        s.arrow(a + (x - a) * .34, b + (y - b) * .34, a + (x - a) * .66, b + (y - b) * .66, INK, 2.5)
    for k, ((x, y), (p, q)) in enumerate(zip(spots, RING, strict=True)):
        s.rect(x - 46, y - 32, 92, 60, ORANGE if q == 0 else PALE, INK, 3 if q == 0 else 1.5, r=10, opacity=.5 if q == 0 else 1)
        s.text(x, y - 10, f'{t["power"]} {k + 1}', size=14)
        s.text(x, y + 16, f'({p}{t["sep"]}{q})', size=19, bold=True)
    s.text(cx, cy + 5, t['step'], size=16)
    return s


def names(t, num):
    s = Sheet(700, 330)
    for k in range(47):
        row, col = divmod(k, 8)
        x, y = 14 + col * 33, 12 + row * 45
        s.rect(x, y, 27, 39, '#fff', GREY, 1)
        for i in range(6):
            s.line(x + 4, y + 6 + i * 5.4, x + 23, y + 6 + i * 5.4, GREY, 1.2)
    s.text(146, 308, t['pages'], bold=True)
    s.rect(302, 44, 390, 228, SAND, INK, 2, r=8, opacity=.6)
    big, small = seed(D0)[1]
    for y, name, value in ((70, t['side'][0], big), (126, t['side'][1], small)):
        s.text(497, y, name, size=14)
        s.text(497, y + 22, str(value), size=14, bold=True)
    s.text(497, 172, t['root'], size=14)
    s.text(497, 216, t['do'], BLUE, size=20, bold=True)
    s.text(497, 252, t['first'], size=14)
    s.text(497, 308, t['card'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((bars, shapes, cloud, ring, names, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
