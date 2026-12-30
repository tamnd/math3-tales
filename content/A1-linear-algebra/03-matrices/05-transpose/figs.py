"""The seven pictures of A1 3.5: the mirror, the wrong way back, the two bills, the number 19, the roads, two parcels as arrows."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ANGLE, CARD, GOODS, GRAM, LENGTHS, ORDER, PARCEL_PRICES, PRICES, ROADS, WRONG, K, product, turned

GREEN = '#4d7c5a'
COLOURS = (BLUE, ORANGE, GREEN)
TEXT = {
    'en': dict(
        goods=['tea', 'sugar', 'candles'], parcels=['small', 'large'], mirror='main diagonal', order='order', things='goods', home='not (5, 2)', ask='parcels?',
        through=['through K', 'through Kᵀ'], order_l='parcels', goods_l='goods', price_g='price of goods', price_p='price of parcels',
        bill='bill: 100 coins', cosine='cosine ≈ 0.66', both=['K', 'Kᵀ'], price='price', large='large', before='before', after='after the turn', places=['village', 'mill', 'harbour'], km='km',
        small_a='small parcel', large_a='large parcel',
        road=[('Two books', 'rows become columns'), ('Not a way back', '41 small parcels'), ('Goods and prices', 'one bill, two ways'),
              ('A product', 'the order turns'), ('Symmetric', 'its own mirror image'), ('KᵀK', 'lengths and angles')],
        titles=['A table with the rows tea, sugar and candles, and beside it the turned table in which these rows are columns',
                'The order 5, 2 becomes the goods 9, 16, 8, and the turned table makes 41, 98 from them and not 5, 2',
                'Goods run from left to right and prices run from right to left, and both bills are 100',
                'The number 25 comes from a row of C and a column of K, and after the turn from a row of K turned and a column of C turned',
                'A triangle of roads with 3, 5 and 4 kilometres and the symmetric table of the same numbers',
                'Two arrows with the lengths root of 5 and root of 29 and the cosine 0.66 for the angle between them',
                'Six steps: two books, not a way back, goods and prices, a product, symmetric, K turned times K']),
    'vi': dict(
        goods=['trà', 'đường', 'nến'], parcels=['nhỏ', 'lớn'], mirror='đường chéo chính', order='đơn hàng', things='món hàng', home='không phải (5, 2)', ask='số gói?',
        through=['qua K', 'qua Kᵀ'], order_l='số gói', goods_l='số món hàng', price_g='giá món hàng', price_p='giá gói',
        bill='hóa đơn: 100 đồng xu', cosine='cô-sin ≈ 0,66', both=['K', 'Kᵀ'], price='giá tiền', large='gói lớn', before='trước', after='sau khi chuyển vị', places=['làng', 'cối xay', 'bến cảng'], km='km',
        small_a='gói nhỏ', large_a='gói lớn',
        road=[('Hai cuốn sổ', 'hàng thành cột'), ('Không phải đường về', '41 gói nhỏ'), ('Hàng và giá', 'một hóa đơn, hai cách'),
              ('Chuyển vị một tích', 'thứ tự đảo ngược'), ('Đối xứng', 'giống ảnh trong gương'), ('KᵀK', 'độ dài và góc')],
        titles=['Bảng có các hàng trà, đường, nến, và bên cạnh là bảng chuyển vị, trong đó các hàng này thành cột',
                'Đơn hàng 5, 2 thành món hàng 9, 16, 8, rồi bảng chuyển vị cho ra 41, 98 chứ không phải 5, 2',
                'Món hàng đi từ trái sang phải, giá tiền đi từ phải sang trái, hai hóa đơn đều là 100',
                'Số 25 do một hàng của C nhân một cột của K, sau khi chuyển vị thì do một hàng của K chuyển vị nhân một cột của C chuyển vị',
                'Tam giác đường đi dài 3, 5 và 4 ki-lô-mét cùng bảng đối xứng ghi các số ấy',
                'Hai mũi tên có độ dài căn 5 và căn 29, cô-sin của góc ở giữa là 0,66',
                'Sáu bước: hai cuốn sổ, không phải đường về, hàng và giá, chuyển vị một tích, đối xứng, K chuyển vị nhân K']),
}


def words(m, num):
    return [[num(v) for v in row] for row in m]


def slant(s, x, y, first, step, n, last):
    """The diagonal of a matrix at (x, y). It leaves the numbers free. first is the middle of the first cell."""
    stops = [-6] + [v for k in range(n) for v in (first[0] + k * step[0] - 13, first[0] + k * step[0] + 13)] + [last]
    for a, b in zip(stops[::2], stops[1::2], strict=True):
        slope = step[1] / step[0]
        s.line(x + a, y + first[1] + (a - first[0]) * slope, x + b, y + first[1] + (b - first[0]) * slope, INK, 2.5)


def mirror(t, num):
    s, c = Sheet(700, 250), 48
    x, y = 130, 62
    s.matrix(x, y, words(K, num), c, c, fill=lambda i, j: (COLOURS[i], .28))
    for i, word in enumerate(t['goods']):
        s.text(x - 14, y + 30 + i * 53, word, COLOURS[i], at='end', bold=True)
    for j, word in enumerate(t['parcels']):
        s.text(x + 30 + j * 53, y - 16, word, size=15)
    slant(s, x, y, (30, 30), (53, 53), 2, 124)
    s.text(x + 124, y + 142, t['mirror'], at='start', size=15, italic=True)
    s.arrow(300, 124, 372, 124, INK, 2.5)
    x2, y2 = 470, 88
    s.matrix(x2, y2, words(turned(K), num), c, c, fill=lambda i, j: (COLOURS[j], .28))
    for j, word in enumerate(t['goods']):
        s.text(x2 + 30 + j * 53, y2 - 16, word, COLOURS[j], size=15, bold=True)
    for i, word in enumerate(t['parcels']):
        s.text(x2 - 14, y2 + 30 + i * 53, word, at='end', size=15)
    slant(s, x2, y2, (30, 30), (53, 53), 2, 124)
    return s


def wrong(t, num):
    s = Sheet(700, 210)
    for x, m, word in ((40, ORDER, t['order']), (300, GOODS, t['things']), (560, WRONG, t['ask'])):
        high = 40 * len(m)
        s.matrix(x, 116 - high / 2, words(m, num), 60, 38, fill=lambda i, j, w=word: (ORANGE, .4) if w == t['ask'] else (SAND, 1))
        s.text(x + 36, 34, word, bold=True)
    for n, x in enumerate((122, 382)):
        s.arrow(x, 120, x + 160, 120, INK, 3)
        s.text(x + 76, 106, t['through'][n], BLUE, bold=True)
    s.text(596, 198, t['home'], ORANGE, bold=True)
    return s


def bills(t, num):
    s = Sheet(700, 290)

    def slip(x, y, m, word, colour):
        s.rect(x, y, 176, 62, colour, colour, 1.5, r=6, opacity=.18)
        s.text(x + 88, y + 25, word, size=15, bold=True)
        s.text(x + 88, y + 50, '(' + ', '.join(num(v[0]) for v in m) + ')', size=18)

    slip(24, 30, ORDER, t['order_l'], BLUE)
    slip(500, 30, GOODS, t['goods_l'], BLUE)
    slip(24, 198, PARCEL_PRICES, t['price_p'], ORANGE)
    slip(500, 198, PRICES, t['price_g'], ORANGE)
    s.arrow(212, 61, 488, 61, BLUE, 3)
    s.text(350, 49, t['both'][0], BLUE, bold=True, size=19)
    s.arrow(488, 229, 212, 229, ORANGE, 3)
    s.text(350, 217, t['both'][1], ORANGE, bold=True, size=19)
    for x in (112, 588):
        s.line(x, 96, x, 194, GREY, 2, dash='3 5')
    s.rect(200, 118, 300, 48, SAND, INK, 1.5, r=6)
    s.text(350, 148, t['bill'], bold=True, size=18)
    s.line(116, 142, 198, 142, GREY, 2)
    s.line(502, 142, 584, 142, GREY, 2)
    return s


def nineteen(t, num):
    s = Sheet(700, 400)
    c = product(CARD, K)

    def line(y, parts, marks, names, word):
        x = 60
        s.text(24, y - 30, word, at='start', bold=True)
        for k, (m, mark, name) in enumerate(zip(parts, marks, names, strict=True)):
            high = len(m) * 40
            wide = s.matrix(x, y + 62 - high / 2, words(m, num), 46, 36, fill=lambda i, j, mark=mark: (mark[2], .38) if (mark[0] in (i, None) and mark[1] in (j, None)) else (SAND, 1))[0]
            s.text(x + wide / 2, y + 62 - high / 2 - 14, name, bold=True, size=18)
            x += wide + 46
            if k < 2:
                s.text(x - 26, y + 70, '×' if k == 0 else '=', size=22)

    line(60, (CARD, K, c), ((1, None, BLUE), (None, 1, ORANGE), (1, 1, GREEN)), ('C', 'K', 'CK'), t['before'])
    line(250, (turned(K), turned(CARD), turned(c)), ((1, None, ORANGE), (None, 1, BLUE), (1, 1, GREEN)), ('Kᵀ', 'Cᵀ', '(CK)ᵀ'), t['after'])
    for i, (colour, word) in enumerate(((BLUE, t['price']), (ORANGE, t['large']), (GREEN, num(c[1][1])))):
        s.rect(566, 160 + i * 34, 22, 22, colour, colour, 1, r=4, opacity=.38)
        s.text(598, 177 + i * 34, word, at='start', size=17)
    return s


def roads(t, num):
    s = Sheet(700, 270)
    places = ((70, 210), (70 + 105, 70), (70 + 260, 180))
    # the triangle has the sides 3, 5 and 4 and so a right angle at the mill
    u = 52
    a = (60, 200)
    th = radians(53)
    b = (a[0] + 3 * u * cos(th), a[1] - 3 * u * sin(th))
    c = (a[0] + 5 * u, a[1])
    places = (a, b, c)
    pairs = ((0, 1, BLUE), (1, 2, GREEN), (0, 2, ORANGE))
    for i, j, colour in pairs:
        s.line(*places[i], *places[j], colour, 5)
    for (x, y), word, dy in zip(places, t['places'], (30, -16, 30), strict=True):
        s.dot(x, y, INK, 7)
        s.text(x, y + dy, word, bold=True, size=16)
    for i, j, colour in pairs:
        x, y = (places[i][0] + places[j][0]) / 2, (places[i][1] + places[j][1]) / 2
        dx, dy = {(0, 1): (-34, -4), (1, 2): (30, -8), (0, 2): (0, 24)}[i, j]
        s.text(x + dx, y + dy, f'{num(ROADS[i][j])} {t["km"]}', colour, bold=True, size=16)
    x, y = 458, 72
    colour = {frozenset((i, j)): k for i, j, k in pairs}
    s.matrix(x, y, words(ROADS, num), 54, 44, fill=lambda i, j: (SAND, 1) if i == j else (colour[frozenset((i, j))], .32))
    slant(s, x, y, (33, 27), (59, 49), 3, 182)
    for i, word in enumerate(t['places']):
        s.text(x + 34 + i * 59, y - 18, word, size=14)
        s.text(x - 14, y + 28 + i * 49, word, at='end', size=14)
    return s


def arrows(t, num):
    s, u = Sheet(700, 220), 62
    x, y = 40, 175
    a = radians(ANGLE)
    s.arrow(x, y, x + LENGTHS[1] * u, y, ORANGE, 4)
    s.arrow(x, y, x + LENGTHS[0] * u * cos(a), y - LENGTHS[0] * u * sin(a), BLUE, 4)
    s.arc(x, y, 48, 0, ANGLE, INK, 2)
    s.dot(x, y, INK, 5)
    s.text(x + 62, y - 20, t['cosine'], at='start', bold=True)
    s.text(x + LENGTHS[0] * u * cos(a) + 12, y - LENGTHS[0] * u * sin(a) + 4, t['small_a'] + ', √5', BLUE, at='start', bold=True)
    s.text(x + 250, y + 28, t['large_a'] + ', √29', ORANGE, bold=True)
    s.text(560, 40, 'KᵀK', bold=True, size=18)
    s.matrix(490, 56, words(GRAM, num), 64, 50, fill=lambda i, j: ((BLUE, ORANGE)[i], .3) if i == j else (PALE, .8))
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [mirror, wrong, bills, nineteen, roads, arrows, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
