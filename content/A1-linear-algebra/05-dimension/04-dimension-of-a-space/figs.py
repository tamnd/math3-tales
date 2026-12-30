"""The six pictures of A1 5.4, drawn from the numbers in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HANDLES, ROOF, curve

GREEN = '#398d76'
BRASS = '#a8811f'
TEXT = {
    'en': dict(
        his='the basis of the rival: m keys', mine="Edmund's basis: n keys", down='orange: independent, blue: span, so m ≤ n', up='blue: independent, orange: span, so n ≤ m', so='m = n',
        price=['railway line: 1', 'table top: 2', 'broom cupboard: 3'], home='home', east='east', north='north', high='up',
        handles=['handle a', 'handle b', 'handle c'], x='x', y='y', kinds=['the zero vector', 'a line', 'a plane', 'the whole space'], home_dot='brown dot = home',
        road=['dim V', 'the number of keys in each basis', ('Choices', 'how many numbers are free?'), ('Limit', 'more than n vectors are dependent'),
              ('Spaces inside', 'not larger, and equal only if the whole'), ('Shortcut', 'n vectors need only one test')],
        titles=['Two rows of keys, with an arrow in each direction. It follows that m is equal to n',
                'A line with one arrow, a table top with two arrows and a cupboard with three arrows',
                'A tilted roof above a floor, with the arrows p and q. Each point of the floor has one height of the roof',
                'Three small graphs. The first shows a curve that moves up, the second a curve that crosses the y axis less steeply, the third a curve that bends more',
                'Four pictures: a dot, a line through it, a plane through it, and a box filled completely',
                'The dimension in the middle, with four uses round it']),
    'vi': dict(
        his='cơ sở của ông thợ: m chìa', mine='cơ sở của bác Edmund: n chìa', down='cam: độc lập; xanh: hệ sinh; vậy m ≤ n', up='xanh: độc lập; cam: hệ sinh; vậy n ≤ m', so='m = n',
        price=['đường tàu: 1', 'mặt bàn: 2', 'tủ chổi: 3'], home='nhà', east='đông', north='bắc', high='cao',
        handles=['tay quay a', 'tay quay b', 'tay quay c'], x='x', y='y', kinds=['vector 0', 'đường thẳng', 'mặt phẳng', 'cả không gian'], home_dot='chấm nâu = nhà của cái chốt',
        road=['dim V', 'số chìa trong mỗi cơ sở', ('Số được tự do chọn', 'có mấy số như thế?'), ('Giới hạn', 'nhiều hơn n vector thì phụ thuộc'),
              ('Không gian con', 'không lớn hơn; bằng thì là cả không gian'), ('Đường tắt', 'n vector chỉ cần một phép thử')],
        titles=['Hai hàng chìa, có mũi tên theo cả hai chiều. Từ đó suy ra m bằng n',
                'Một đường thẳng với một mũi tên, một mặt bàn với hai mũi tên, một cái tủ với ba mũi tên',
                'Mái nghiêng phía trên nền nhà, có hai mũi tên p và q. Mỗi điểm của nền chỉ có một độ cao của mái',
                'Ba đồ thị nhỏ: đường cong đi lên, đường cong cắt trục y bớt dốc, và đường cong cong thêm',
                'Bốn hình: một chấm, một đường qua chấm ấy, một mặt phẳng qua chấm ấy, và một khối hộp kín',
                'Số chiều ở giữa, bốn cách dùng ở xung quanh']),
}


def key(s, x, y, colour, size=1.0):
    """A key that hangs from the hook at (x, y)."""
    s.line(x, y - 16 * size, x, y - 6 * size, INK, 3)
    s.ring(x, y + 8 * size, 13 * size, colour=colour, width=6 * size, dash='')
    s.line(x, y + 21 * size, x, y + 66 * size, colour, 7 * size)
    s.line(x, y + 62 * size, x + 17 * size, y + 62 * size, colour, 7 * size)
    s.line(x, y + 48 * size, x + 12 * size, y + 48 * size, colour, 6 * size)


def go(s, a, b, colour):
    s.arrow(*a, *b, colour, 4, head=13)


def bargain(t, num):
    s = Sheet(700, 316)
    for y, words, colour in ((16, t['his'], ORANGE), (212, t['mine'], BLUE)):
        s.rect(20, y, 660, 88, SAND, INK, r=8)
        s.text(40, y + 50, words, at='start', bold=True)
        for i in range(2):
            key(s, 420 + 90 * i, y + 22, colour, .85)
        s.text(588, y + 52, '. . .', size=20, bold=True)
    s.arrow(150, 108, 150, 208, ORANGE, 3)
    s.text(166, 142, t['down'], at='start', size=15)
    s.arrow(550, 208, 550, 108, BLUE, 3)
    s.text(534, 188, t['up'], at='end', size=15)
    s.text(630, 166, t['so'], bold=True, size=20)
    return s


def price(t, num):
    s = Sheet(700, 250)
    for x, words in zip((110, 344, 580), t['price'], strict=True):
        s.text(x, 238, words, bold=True)
    s.line(10, 150, 216, 150, INK, 2)
    for x in range(20, 216, 14):
        s.line(x, 145, x, 155, GREY, 1.5)
    go(s, (70, 150), (140, 150), BLUE)
    s.dot(70, 150, BRASS, 8)
    s.poly([(246, 190), (394, 190), (446, 110), (298, 110)], SAND, INK)
    go(s, (300, 168), (366, 168), BLUE)
    go(s, (300, 168), (330, 122), GREEN)
    s.dot(300, 168, BRASS, 8)
    x, y, w, h, d = 530, 60, 80, 146, 30
    s.poly([(x, y), (x + w, y), (x + w + d, y - 26), (x + d, y - 26)], '#fff', INK)
    s.poly([(x + w, y), (x + w + d, y - 26), (x + w + d, y + h - 26), (x + w, y + h)], '#fff', INK)
    s.rect(x, y, w, h, SAND, INK, 2)
    go(s, (x + 18, y + h - 18), (x + 66, y + h - 18), BLUE)
    go(s, (x + 18, y + h - 18), (x + 48, y + h - 48), GREEN)
    go(s, (x + 18, y + h - 18), (x + 18, y + h - 74), ORANGE)
    s.dot(x + 18, y + h - 18, BRASS, 8)
    return s


def space(x, y, a, b, c, d):
    """An oblique view. The function gives the place on the sheet of the point (east, north, up)."""
    def p(e, n, u=0):
        return x + e * a + n * b, y - n * c - u * d
    return p


def roof(t, num):
    s = Sheet(700, 348)
    p = space(96, 296, 96, 56, 36, 62)
    s.poly([p(0, 0), p(4, 0), p(4, 2), p(0, 2)], SAND, GREY, 1.5)
    s.poly([p(0, 0), p(4, 0, 2), p(4, 2, 3), p(0, 2, 1)], '#dbe6f3', INK, 2, opacity=.75)
    s.line(*p(0, 0), *p(4, 0), INK, 1.5)
    a, b = ROOF
    go(s, p(0, 0), p(*a), BLUE)
    go(s, p(0, 0), p(*b), ORANGE)
    s.text(p(1.4, 0, .7)[0] + 6, p(1.4, 0, .7)[1] + 24, 'p', bold=True, size=18)
    s.text(p(0, 1, .5)[0] - 16, p(0, 1, .5)[1] - 4, 'q', bold=True, size=18)
    s.dot(*p(0, 0), BRASS, 8)
    s.text(p(0, 0)[0] - 16, p(0, 0)[1] + 5, t['home'], at='end', bold=True)
    s.dot(*p(3, 1), INK, 5)
    s.line(*p(3, 1), *p(3, 1, 2), INK, 2, dash='5 4')
    s.dot(*p(3, 1, 2), INK, 6)
    s.text(p(3, 1, 2)[0] - 8, p(3, 1, 2)[1] - 14, '(3, 1, 2)', bold=True, size=15)
    s.text(p(3, 1)[0] + 14, p(3, 1)[1] + 6, '(3, 1)', at='start', size=15)
    for (dx, dy), word, at, (ox, oy) in (((44, 0), t['east'], 'start', (6, 5)), ((40, -31), t['north'], 'start', (6, 2)), ((0, -52), t['high'], 'middle', (0, -7))):
        s.arrow(604, 330, 604 + dx, 330 + dy, GREY, 1.5, head=8)
        s.text(604 + dx + ox, 330 + dy + oy, word, at=at, size=14)
    return s


def handles(t, num):
    s = Sheet(700, 262)
    a, b, c = (float(v) for v in HANDLES)
    for k, words in enumerate(t['handles']):
        x0, y0, u = 82 + 232 * k, 200, 40
        s.text(x0 + 32, 24, words, bold=True)
        s.arrow(x0 - 62, y0, x0 + 138, y0, INK, 1.5, head=8)
        s.arrow(x0, y0 + 34, x0, 40, INK, 1.5, head=8)
        s.text(x0 + 136, y0 + 20, t['x'], size=15)
        s.text(x0 - 14, 50, t['y'], size=15)
        for step, colour in ((0, BLUE), (1, '#e8b27c'), (2, ORANGE)):
            v = [a, b, c]
            v[k] += step * (.8, .45, .5)[k]
            pts = [(x / 20, curve(x / 20, *v)) for x in range(-30, 66)]
            s.curve([(x0 + x * u, y0 - y * u) for x, y in pts if -.7 < y < 3.7], colour, 3)
            if k == 1:                             # the slope at x = 0 is b
                s.line(x0 - .5 * u, y0 - (v[0] - .5 * v[1]) * u, x0 + .5 * u, y0 - (v[0] + .5 * v[1]) * u, INK, 2)
    return s


def kinds(t, num):
    s = Sheet(700, 232)
    for k, words in enumerate(t['kinds']):
        x = 14 + 172 * k
        p = space(x + 14, 152, 84, 36, 30, 84)
        for a, b in (((0, 1, 0), (0, 1, 1)), ((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 0, 0))):
            s.line(*p(*a), *p(*b), PALE if k < 3 else GREY, 1.5)
        mid = p(.5, .5, .5)
        if k == 3:
            for face in (((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)), ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1))):
                s.poly([p(*v) for v in face], ORANGE, '', opacity=.3)
        if k == 2:
            s.poly([p(0, 0, .2), p(1, 0, .5), p(1, 1, .8), p(0, 1, .5)], BLUE, BLUE, 1.5, opacity=.35)
        if k == 1:
            s.line(*p(0, .1, .15), *p(1, .9, .85), BLUE, 4)
        for a, b in (((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 1, 0)), ((0, 0, 1), (1, 0, 1)), ((1, 0, 1), (1, 1, 1)), ((1, 1, 1), (0, 1, 1)), ((0, 1, 1), (0, 0, 1)),
                     ((0, 0, 0), (0, 0, 1)), ((1, 0, 0), (1, 0, 1)), ((1, 1, 0), (1, 1, 1))):
            s.line(*p(*a), *p(*b), GREY, 1.5)
        s.dot(*mid, BRASS, 7)
        s.text(x + 74, 182, f'dim = {k}', bold=True)
        s.text(x + 74, 202, words, size=15)
    s.text(350, 226, t['home_dot'], size=14)
    return s


def road(t, num):
    s, r = Sheet(700, 288), t['road']
    for k, (x, y) in enumerate(((12, 14), (398, 14), (12, 206), (398, 206))):
        s.rect(x, y, 290, 68, SAND, INK, r=9)
        s.text(x + 145, y + 29, r[2 + k][0], bold=True, size=15)
        s.text(x + 145, y + 51, r[2 + k][1], size=14)
    s.rect(226, 108, 248, 72, '#fff', INK, 2.5, r=9)
    s.text(350, 138, r[0], bold=True, size=20)
    s.text(350, 164, r[1], size=15)
    for a, b in (((280, 106), (236, 86)), ((420, 106), (464, 86)), ((280, 182), (236, 202)), ((420, 182), (464, 202))):
        s.arrow(*a, *b, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((bargain, price, roof, handles, kinds, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
