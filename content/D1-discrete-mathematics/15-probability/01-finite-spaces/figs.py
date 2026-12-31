"""The six pictures of D1 15.1, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOOK, DOUBLES, PAIRS, TEN, WAYS

TEXT = {
    'en': dict(names=['sun', 'cloud', 'fog', 'rain'], whole='1 kilogram = 1000 mornings', kg='kg', basket='basket: the rolls get damp', shelf='shelf: the rolls stay crisp',
               red='red die', blue='blue die', sum='sum', line='1/11 ≈ 3.27/36', weights='weight in 36ths', snow='snow', frogs='frogs', fog='fog',
               bell='6 doubles: bell', gong='6 sums from 10: gong', two='2 squares: both', all='6 + 6 − 2 = 10 squares',
               road=[('Outcomes', 'name all that can happen'), ('Weights', 'together they are 1'), ('Event', 'the bags in the basket'),
                     ('Not', '1 minus the basket'), ('Equal weights', 'it is enough to count'), ('Two baskets', 'add, subtract the overlap')],
               titles=['A bar of one kilogram in four parts: sun 0.4, cloud 0.3, fog 0.2, rain 0.1', 'Fog and rain lie in a basket of weight 0.3, sun and cloud stay on a shelf with 0.7',
                       'A table of 36 squares with the sums of two dice, six sevens are blue', 'Eleven bars of the weights of the sums from 2 to 12, highest at 7, and a dashed line at one eleventh',
                       'The 36 squares again: the doubles have a frame, sums from 10 are orange, two squares are both', 'Six boxes with arrows: outcomes, weights, event, not, equal weights, two baskets']),
    'vi': dict(names=['nắng', 'mây', 'sương', 'mưa'], whole='1 ki-lô-gam = 1000 buổi sáng', kg='kg', basket='trong giỏ: bánh mì bị ẩm', shelf='trên kệ: bánh mì còn giòn',
               red='xúc xắc đỏ', blue='xúc xắc xanh', sum='tổng', line='1/11 ≈ 3,27/36', weights='trọng lượng, đơn vị 1/36', snow='tuyết', frogs='ếch', fog='sương',
               bell='6 ô hai số giống nhau: chuông', gong='6 ô có tổng từ 10: chiêng', two='2 ô thuộc cả hai loại', all='6 + 6 − 2 = 10 ô',
               road=[('Kết quả', 'kể ra mọi điều có thể'), ('Trọng lượng', 'cộng lại bằng 1'), ('Biến cố', 'những túi trong giỏ'),
                     ('Phép "không"', '1 trừ đi chiếc giỏ'), ('Nặng bằng nhau', 'chỉ cần đếm là đủ'), ('Hai chiếc giỏ', 'cộng, trừ phần chung')],
               titles=['Một thanh một ki-lô-gam chia bốn phần: nắng 0,4, mây 0,3, sương 0,2, mưa 0,1', 'Sương và mưa nằm trong giỏ nặng 0,3, nắng và mây ở trên kệ nặng 0,7',
                       'Bảng 36 ô ghi tổng của hai con xúc xắc, sáu ô có số 7 màu xanh', 'Mười một cột trọng lượng của các tổng từ 2 đến 12, cao nhất ở 7, và đường nét đứt ở một phần mười một',
                       'Lại bảng 36 ô: các ô hai số giống nhau có khung, tổng từ 10 màu cam, hai ô thuộc cả hai', 'Sáu ô nối bằng mũi tên: kết quả, trọng lượng, biến cố, phép không, nặng bằng nhau, hai chiếc giỏ']),
}
SKY = [(ORANGE, .30), (GREY, .25), (BLUE, .22), (BLUE, .65)]


def bag(s, x, y, i, t, num):
    """A bag whose area grows with its weight; (x, y) is the middle of its base."""
    w = 120 * (BOOK[i] / 400) ** .5
    h = w * .8
    colour, opacity = SKY[i]
    s.path(f'M{x - w / 2:.1f} {y}Q{x - w * .62:.1f} {y - h * .7:.1f} {x - w * .16:.1f} {y - h:.1f}H{x + w * .16:.1f}Q{x + w * .62:.1f} {y - h * .7:.1f} {x + w / 2:.1f} {y}z', colour, INK, 1.5, opacity)
    s.line(x - w * .2, y - h, x + w * .2, y - h, INK, 3)
    s.text(x, y + 22, t['names'][i], bold=True)
    s.text(x, y + 42, f"{num(BOOK[i] / 1000)} {t['kg']}", size=15)


def four(t, num):
    s, x = Sheet(700, 190), 30
    for name, n, (colour, opacity) in zip(t['names'], BOOK, SKY, strict=True):
        w = 640 * n / 1000
        s.rect(x, 50, w, 70, colour, INK, 1.5, opacity=opacity)
        s.text(x + w / 2, 91, name, bold=True)
        s.text(x + w / 2, 30, num(n / 1000))
        x += w
    s.size(30, 142, 670, 142, t['whole'])
    return s


def basket(t, num):
    s = Sheet(700, 280)
    s.line(20, 190, 390, 190, INK, 5)
    bag(s, 120, 187, 0, t, num)
    bag(s, 290, 187, 1, t, num)
    s.path('M425 100L445 244H665L685 100', SAND, INK, 3)
    s.path('M432 98C470 36 640 36 678 98', stroke=INK, width=3)
    bag(s, 505, 190, 2, t, num)
    bag(s, 612, 190, 3, t, num)
    s.text(205, 26, t['shelf'], bold=True)
    s.text(205, 270, f'{num(.4)} + {num(.3)} = {num(.7)}')
    s.text(555, 26, t['basket'], bold=True)
    s.text(555, 270, f'{num(.2)} + {num(.1)} = {num(.3)}')
    return s


def grid(s, t, num, fill, frame=(), left=190):
    for k in range(1, 7):
        s.text(left + (k - 1) * 48 + 22, 52, num(k), bold=True)
        s.text(left - 18, 66 + (k - 1) * 44 + 26, num(k), bold=True)
    s.text(left + 142, 26, t['blue'], size=15)
    s.text(left - 40, 66 + 135, t['red'], at='end', size=15)
    for a, b in PAIRS:
        x, y = left + (b - 1) * 48, 66 + (a - 1) * 44
        colour, opacity = fill(a, b)
        s.cell(x, y, 44, 40, num(a + b), colour, opacity)
        if (a, b) in frame:
            s.rect(x + 1.5, y + 1.5, 41, 37, 'none', BLUE, 3.5, r=4)


def sums(t, num):
    s = Sheet(700, 345)
    grid(s, t, num, lambda a, b: (BLUE, .35) if a + b == 7 else (SAND, 1), left=220)
    return s


def bars(t, num):
    s = Sheet(700, 330)
    base, unit = 270, 34
    for k, (n, ways) in enumerate(WAYS.items()):
        x = 60 + k * 56
        s.rect(x, base - ways * unit, 40, ways * unit, BLUE, None, opacity=.75 if n == 7 else .4, r=3)
        s.text(x + 20, base + 22, num(n), bold=True)
        s.text(x + 20, base - ways * unit + 22, num(ways), size=15)
        for m, name in ((2, 'snow'), (7, 'fog'), (12, 'frogs')):
            if n == m:
                s.text(x + 20, base + 44, t[name], size=15)
    s.line(40, base, 680, base, INK, 1.5)
    y = base - 36 / 11 * unit
    s.line(40, y, 680, y, ORANGE, 2.5, '8 6')
    s.text(690, y - 10, t['line'], at='end', size=15)
    s.text(40, 26, t['weights'], at='start', size=15)
    s.text(30, base + 22, t['sum'], size=14)
    return s


def doubles(t, num):
    s = Sheet(700, 345)
    grid(s, t, num, lambda a, b: (ORANGE, .35) if (a, b) in TEN else (SAND, 1), DOUBLES, left=130)
    for y, colour, frame, words in ((90, SAND, True, t['bell']), (150, ORANGE, False, t['gong']), (210, ORANGE, True, t['two'])):
        s.rect(436, y - 22, 34, 32, colour, None, r=4, opacity=1 if colour == SAND else .35)
        if frame:
            s.rect(437.5, y - 20.5, 31, 29, 'none', BLUE, 3.5, r=4)
        s.text(478, y, words, at='start', size=15)
    s.line(436, 240, 680, 240, PALE, 2)
    s.text(436, 270, t['all'], at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 218)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((four, basket, sums, bars, doubles, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
