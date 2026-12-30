"""The seven pictures of N1 6.4, drawn from the path, the wall and the ropes in sums.py."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import good, height, near, wall

TEXT = {
    'en': dict(
        m='metres from the bridge', y='height (m)', rope='rope {} m', km='kilometres from the end', r='longest good rope (m)', path='the path of the hut', nap='the wall on the napkin', least='31.25', steep='steepest piece',
        gone='missing', apart='{} m apart', up='100 m', root='√x: one box fits everywhere', square='x²: far out it does not fit', x='x', gap='less than 1/n m', stretch='stretch around c', plus='5 m up', minus='5 m down', level='height at c', first='1st', second='2nd',
        board='{} m', comma=',',
        road=[('The order form', 'one rope for all'), ('Each place', 'has its own rope'), ('Rope first', 'then the place'), ('The wall', 'two walkers win'),
              ('Both ends', 'the pairs crowd'), ('c has a rope', 'so there is one'), ('Still open', 'how long is it?')]),
    'vi': dict(
        m='khoảng cách từ cây cầu (m)', y='độ cao (m)', rope='dây {} m', km='khoảng cách đến đầu tường (km)', r='dây dài nhất dùng được (m)', path='đường lên lều', nap='bức tường trên khăn giấy', least='31,25', steep='khúc dốc nhất',
        gone='bị thiếu', apart='cách nhau {} m', up='100 m', root='√x: khung nào cũng vừa', square='x²: đi xa thì không vừa', x='x', gap='chưa đến 1/n m', stretch='quãng quanh c', plus='lên 5 m', minus='xuống 5 m', level='độ cao tại c', first='1', second='2',
        board='{} m', comma='',
        road=[('Tờ đơn', 'một dây cho tất cả'), ('Mỗi chỗ', 'có dây của mình'), ('Cắt dây trước', 'chỉ chỗ sau'), ('Bức tường', 'hai người đi bộ thắng'),
              ('Đủ hai đầu', 'các cặp dồn đông'), ('c có dây', 'nên có dây chung'), ('Còn để ngỏ', 'dây dài bao nhiêu?')]),
}
TEXT['en']['titles'] = ['Three small graphs of the path with boxes. At 1,300 metres the box is wide, at 2,200 narrower, at 2,800 only 31 metres to each side',
                        'A row of boards that touch each other, each with 800 m on it, on a path that hardly rises',
                        'Left: the longest good rope along the path of the hut, never under 31.25 metres. Right: the longest good rope on the wall, which falls to 0 at the missing end',
                        'The wall with three pairs of points. Each pair has the same step of 100 metres upwards, and the steps to the side become shorter',
                        'Left: the square root with four boxes of the same size, and the curve stays in each. Right: x squared, and it leaves the last boxes through the top and the bottom',
                        'A band of 5 metres above and below the height at c. Two walkers stand close together inside it',
                        'Seven boxes from the order form to the open question']
TEXT['vi']['titles'] = ['Ba đồ thị nhỏ của con đường có khung. Tại 1300 mét khung rộng, tại 2200 hẹp hơn, tại 2800 chỉ 31 mét về mỗi phía',
                        'Một dãy biển chạm nhau, tấm nào cũng ghi 800 m, trên một con đường gần như bằng phẳng',
                        'Bên trái: dây dài nhất dùng được dọc đường lên lều, không bao giờ dưới 31,25 mét. Bên phải: dây dài nhất dùng được trên bức tường, tụt về 0 ở đầu tường bị thiếu',
                        'Bức tường có ba cặp điểm. Cặp nào cũng có bậc lên 100 mét, còn bước sang ngang thì ngắn dần',
                        'Bên trái: căn bậc hai với bốn khung bằng nhau, đường cong nằm trọn trong từng khung. Bên phải: x bình phương, đường cong vượt ra khỏi cạnh trên và cạnh dưới của các khung cuối',
                        'Một dải 5 mét ở trên và dưới độ cao tại c. Hai người đi bộ đứng sát nhau trong dải',
                        'Bảy ô từ tờ đơn đặt hàng đến câu hỏi còn để ngỏ']


def big(t, n):
    """1,249.75 in English and 1249,75 in Vietnamese."""
    words = f'{n:,}'
    return words if t['comma'] else words.replace(',', '').replace('.', ',')


def frame(s, t, box, xs, ys, xname, ynum=True):
    """A small graph in the box (left, top, width, height). It returns the function from values to places."""
    (x0, y0, w, h), (a, b), (c, d) = box, (xs[0], xs[-1]), (ys[0], ys[-1])

    def at(x, y):
        return x0 + float(x - a) / float(b - a) * w, y0 + h - float(y - c) / float(d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), PALE, 1)
        if ynum:
            s.text(x0 - 8, at(a, v)[1] + 5, big(t, v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, big(t, v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.line(x0, y0 + h, x0, y0 - 8, GREY, 1.5)
    s.text(x0 + w / 2, y0 + h + 44, xname, size=15)
    return at


def around(s, at, x, y, dx, dy):
    """The box of a bet: dx to each side, dy up and down."""
    (a, b), (c, d) = at(x - dx, y + dy), at(x + dx, y - dy)
    s.rect(a, b, c - a, d - b, ORANGE, opacity=.16)
    s.poly([(a, b), (c, b), (c, d), (a, d)], stroke=ORANGE, width=2)


def boxes(t, num):
    s = Sheet(700, 300)
    for i, x in enumerate((1300, 2200, 2800)):
        h, r = height(x), good(x)
        low = int(h) // 10 * 10 - 30
        at = frame(s, t, (72 + 222 * i, 56, 148, 170), (x - 150, x, x + 150), tuple(low + 20 * k for k in range(4)) if i else (990, 1010, 1030, 1050), t['m'] if i == 1 else '')
        around(s, at, x, h, r, 10)
        c, d = (low, low + 60) if i else (990, 1050)
        s.curve([at(x - 150 + 2 * k, height(x - 150 + 2 * k)) for k in range(151) if c <= height(x - 150 + 2 * k) <= d], BLUE, 3)
        s.dot(*at(x, h), INK, 6)
        s.text(146 + 222 * i, 40, t['rope'].format(num(float(r), 0) if i < 2 else t['least']), ORANGE, bold=True)
    s.text(20, 20, t['y'], at='start', size=15)
    return s


def fence(t, num):
    s = Sheet(700, 214)
    wide = 78
    for i in range(8):
        x, y = 40 + wide * i, 52 - 1.2 * i
        s.line(x + wide / 2, y + 66, x + wide / 2, y + 116, INK, 6)
        s.rect(x, y, wide, 66, SAND, INK, 2, 3)
        s.text(x + wide / 2, y + 40, t['board'].format(800), size=18, bold=True)
    s.line(20, 168, 680, 158, BLUE, 4)
    s.dot(674, 78, INK, 3)
    s.dot(684, 78, INK, 3)
    s.dot(694, 78, INK, 3)
    s.size(40, 192, 40 + wide, 191, '30 cm', gap=4)
    return s


def ropes(t, num):
    s = Sheet(700, 340)
    s.text(195, 24, t['path'], bold=True)
    at = frame(s, t, (70, 76, 250, 194), (0, 1600, 3200), (0, 50, 100, 150), t['m'])
    s.curve([at(x, good(x)) for x in range(0, 3201, 25)], BLUE, 3)
    s.line(*at(0, 31.25), *at(3200, 31.25), ORANGE, 2, '7 6')
    s.text(at(200, 0)[0], at(0, 31.25)[1] + 20, t['least'], ORANGE, at='start', bold=True)
    s.text(545, 24, t['nap'], bold=True)
    at = frame(s, t, (430, 76, 250, 194), (0, .25, .5, .75, 1), (0, 25, 50, 75, 100), t['km'])
    s.curve([at(k / 50, near(k / 50) * 1000) for k in range(51)], BLUE, 3)
    s.dot(*at(0, 0), '#fff', 6)
    s.ring(*at(0, 0), 6, colour=BLUE, width=2.5, dash='')
    s.arrow(at(.17, 0)[0], at(0, 34)[1], at(.025, 0)[0], at(0, 6)[1], INK, 1.8)
    s.text(at(.18, 0)[0], at(0, 37)[1], t['gone'], at='start', size=15)
    s.text(20, 52, t['r'], at='start', size=15)
    return s


def pairs(t, num):
    s = Sheet(700, 400)
    at = frame(s, t, (80, 56, 590, 280), (0, .1, .2, .3, .4, .5), (0, 200, 400, 600, 800, 1000), t['km'])
    s.curve([at(k / 500, wall(k / 500)) for k in range(50, 251)], BLUE, 3)
    for n in (2, 4, 7):
        a, b = at(1 / n, wall(1 / n)), at(1 / (n + 1), wall(1 / (n + 1)))
        s.line(*a, b[0], a[1], ORANGE, 2.5)
        s.line(b[0], a[1], *b, ORANGE, 2.5)
        s.dot(*a, INK, 6)
        s.dot(*b, INK, 6)
        s.text(b[0] - 8, (a[1] + b[1]) / 2 + 5, t['up'], ORANGE, at='end', size=15, bold=True)
        words = t['apart'].format(num(1000 / n / (n + 1), 0))
        if n == 2:
            s.text((a[0] + b[0]) / 2, a[1] + 22, words, size=15)
        else:
            s.text(a[0] + 14, a[1] - 4, words, at='start', size=15)
    s.text(20, 26, t['y'], at='start', size=15)
    return s


def slopes(t, num):
    s = Sheet(700, 340)
    s.text(195, 24, t['root'], bold=True)
    at = frame(s, t, (70, 60, 240, 210), (0, .5, 1), (0, .5, 1), t['x'])
    for a in (0, .25, .55, .9):
        x, y = max(a, 0), sqrt(a)
        left, right = max(x - .04, 0), x + .04
        (p, q), (u, v) = at(left, y + .2), at(right, max(y - .2, 0))
        s.rect(p, q, u - p, v - q, ORANGE, opacity=.18)
        s.poly([(p, q), (u, q), (u, v), (p, v)], stroke=ORANGE, width=1.8)
    s.curve([at((k / 60)**2, k / 60) for k in range(61)], BLUE, 3)
    s.text(545, 24, t['square'], bold=True)
    at = frame(s, t, (430, 60, 240, 210), (0, 1, 2, 3, 4), (0, 4, 8, 12, 16), t['x'])
    for a in (.75, 2, 3.4):
        around(s, at, a, a * a, .25, 1)
    s.curve([at(k / 15, (k / 15)**2) for k in range(61)], BLUE, 3)
    return s


def crowd(t, num):
    s = Sheet(700, 340)

    def at(x, h):                                                                # x is a place on the sheet, h is metres above the height at c
        return x, 164 - h * 17

    def path(x):
        u = (x - 350) / 150
        return 4.2 * u - 1.3 * u * u * (1 if u > 0 else -1) + .9 * u**3
    s.rect(170, at(0, 5)[1], 360, 170, BLUE, opacity=.12)
    s.line(60, 164, 640, 164, GREY, 1.5, '5 5')
    s.curve([at(x, path(x)) for x in range(90, 612, 6)], INK, 3)
    s.dot(*at(350, 0), INK, 7)
    s.text(350, 190, 'c', italic=True, bold=True)
    s.text(66, 154, t['level'], at='start', size=15)
    s.text(162, at(0, 5)[1] + 5, t['plus'], at='end', size=15)
    s.text(538, at(0, -5)[1] + 5, t['minus'], at='start', size=15)
    for x, words in ((408, '1'), (446, '2')):
        s.dot(*at(x, path(x)), ORANGE, 12, words)
        s.line(x, at(x, path(x))[1] + 13, x, 258, ORANGE, 1.4, '4 4')
        s.dot(x, 262, ORANGE, 4)
    s.text(427, 286, t['gap'], ORANGE, size=15, bold=True)
    s.size(170, 306, 530, 306, t['stretch'], gap=4)
    return s


def road(t, num):
    s = Sheet(700, 320)
    s.road(t['road'])
    return s


PICTURES = [boxes, fence, ropes, pairs, slopes, crowd, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
