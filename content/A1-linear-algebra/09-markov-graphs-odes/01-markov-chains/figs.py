"""The nine pictures of A1 9.1, drawn from the chances of Arthur with his coin."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOOK, CLOCK, FOUNTAIN, HEADS, SUGAR, TAILS, P, walk

GREEN = '#398d76'  # the third square; each square also has its name or its icon
SQUARES = [BLUE, ORANGE, GREEN]
TEXT = {
    'en': dict(
        names=['Clock Square', 'Fountain Square', 'Book Square'], short=['Clock', 'Fountain', 'Book'], stay='stays', on='goes on',
        hour='hour {}', first='hour 0', ends='The road ends in', door='the door', from_='from', to='to', sum='sum', y='chance of Clock Square', x='hours',
        coins=['True coin', 'Two tails', 'Two heads'], start='start in',
        road=[('The coin', 'the rule of one hour'), ('Matrix P', 'columns add to 1'), ('Powers of P', 'k hours ahead'),
              ('A power without 0?', 'then the start is forgotten'), ('Steady state', 'out = in'), ('Where to wait', 'at the largest heap')],
        titles=['Three squares in a ring. From each square one half of the chance stays and one half goes on to the next',
                'A tree with two new branches at each tip, from one dot to 32 tips after five hours, and on through a door',
                'Three heaps of sugar after 0, 1, 2 and 5 hours: 32, 0, 0; then 16, 16, 0; then 8, 16, 8; then 11, 10, 11',
                'The matrix P with the first column in a frame. Each column adds up to 1',
                'Three squares with one third each, and three equal streams of one sixth between them',
                'Three charts of the chance of Clock Square for ten hours: the true coin goes to one third, two tails give 1, 0, 0 again and again, two heads stay at 1',
                'Three curves that start at 1, 0 and 0 and come together at one third',
                'Sunday: one quarter, one quarter and one half, and three equal streams of one eighth',
                'Six steps: coin, matrix, powers, a power without zeros, steady state, the place to wait']),
    'vi': dict(
        names=['Đồng Hồ', 'Đài Phun Nước', 'Sách'], short=['Đồng Hồ', 'Đài Phun Nước', 'Sách'], stay='ở lại', on='đi tiếp',
        hour='sau {} giờ', first='lúc đầu', ends='Nhánh kết thúc ở', door='cửa quán', from_='từ', to='đến', sum='tổng', y='khả năng ở Đồng Hồ', x='số giờ',
        coins=['Đồng xu thật', 'Hai mặt sấp', 'Hai mặt ngửa'], start='bắt đầu ở',
        road=[('Đồng xu', 'quy tắc của một giờ'), ('Ma trận P', 'mỗi cột có tổng 1'), ('Lũy thừa của P', 'nhìn trước k giờ'),
              ('Còn số 0 không?', 'hết thì quên nơi xuất phát'), ('Trạng thái dừng', 'ra = vào'), ('Chỗ đợi', 'nơi có đống to nhất')],
        titles=['Ba quảng trường nối thành vòng. Từ mỗi nơi, một nửa khả năng ở lại và một nửa sang nơi kế tiếp',
                'Một cái cây cứ mỗi đầu nhánh lại mọc hai nhánh, từ một chấm đến 32 đầu nhánh sau năm giờ, rồi chui qua cửa',
                'Ba đống đường sau 0, 1, 2 và 5 giờ: 32, 0, 0; rồi 16, 16, 0; rồi 8, 16, 8; rồi 11, 10, 11',
                'Ma trận P, cột thứ nhất được đóng khung. Mỗi cột có tổng bằng 1',
                'Ba quảng trường, mỗi nơi một phần ba, và ba dòng chảy một phần sáu bằng nhau',
                'Ba biểu đồ khả năng ở Đồng Hồ trong mười giờ: đồng xu thật tiến tới một phần ba, hai mặt sấp lặp lại 1, 0, 0, hai mặt ngửa ở mãi mức 1',
                'Ba đường xuất phát từ 1, 0 và 0 rồi nhập lại ở một phần ba',
                'Chủ nhật: một phần tư, một phần tư và một nửa, cùng ba dòng chảy một phần tám bằng nhau',
                'Sáu bước: đồng xu, ma trận, lũy thừa, lũy thừa không còn số 0, trạng thái dừng, chỗ đợi']),
}
CENTRES = [(350, 92), (556, 302), (144, 302)]


def icon(s, k, x, y):
    """A tower, a fountain or a row of books, about 50 wide, with its middle at (x, y)."""
    if k == 0:
        s.rect(x - 11, y - 12, 22, 38, '#c9b48f', INK, 1.5)
        s.poly([(x - 15, y - 12), (x, y - 30), (x + 15, y - 12)], '#8d5a43', INK, 1.5)
        s.add(f'<circle cx="{x}" cy="{y - 1}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        s.line(x, y - 1, x, y - 6, width=1.5)
        s.line(x, y - 1, x + 4, y + 1, width=1.5)
    elif k == 1:
        for d in (-22, -11, 11, 22):
            s.path(f'M{x} {y + 10}C{x} {y - 26} {x + d} {y - 26} {x + d} {y + 10}', stroke='#5b9bd1', width=2)
        s.path(f'M{x - 28} {y + 8}H{x + 28}Q{x + 24} {y + 24} {x + 10} {y + 24}H{x - 10}Q{x - 24} {y + 24} {x - 28} {y + 8}z', '#d9d6cf', INK, 1.5)
    else:
        for i, (c, h) in enumerate((('#9670b5', 38), ('#d9730d', 32), ('#2a6fbb', 42), ('#b58b45', 30), ('#398d76', 36))):
            s.rect(x - 26 + i * 10.5, y + 22 - h, 9.5, h, c, INK, 1)


def ring_map(s, t, heaps, streams, stays=None, radii=(56, 56, 56), centres=CENTRES):
    for k, (x, y) in enumerate(centres):
        r, c = radii[k], SQUARES[k]
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="2.5"/>')
        icon(s, k, x, y + (-10 if heaps else 0))
        if heaps:
            s.text(x, y + 36, heaps[k], size=18, bold=True)
        nx, ny = centres[(k + 1) % 3]
        d = ((nx - x) ** 2 + (ny - y) ** 2) ** .5
        ux, uy = (nx - x) / d, (ny - y) / d
        q = radii[(k + 1) % 3]
        s.arrow(x + ux * (r + 8), y + uy * (r + 8), nx - ux * (q + 8), ny - uy * (q + 8), INK, 3, head=14)
        mx, my = (x + ux * r + nx - ux * q) / 2, (y + uy * r + ny - uy * q) / 2
        dx, dy, at = [(16, -8, 'start'), (0, 30, 'middle'), (-16, -8, 'end')][k]
        s.text(mx + dx, my + dy, streams[k], at=at, size=18, bold=True)
        ty = y + r + 24 if k else y - r - 10
        s.text(x, ty, t['names'][k], bold=True)
        if stays:
            a = (0, 0, 180)[k]
            cx, cy = x + (r + 16) * cos(radians(a)), y - (r + 16) * sin(radians(a))
            s.arc(cx, cy, 20, a + 130, a - 118, INK, 2.5)
            e = radians(a - 118)
            ex, ey = cx + 20 * cos(e), cy - 20 * sin(e)
            s.arrow(ex + 9 * cos(e + 1.1), ey - 9 * sin(e + 1.1), ex - 4 * cos(radians(a)), ey - 1, INK, 2.5, head=10)
            s.text(cx + (30 if k < 2 else -30), cy + 6, stays[k], at='start' if k < 2 else 'end', size=18, bold=True)


def squares(t, num):
    s = Sheet(700, 400)
    ring_map(s, t, None, [f"1/2 {t['on']}"] * 3, ['1/2', '1/2', '1/2'])
    s.text(462, 98 - 26, t['stay'], at='start', size=14)
    return s


def tree(t, num):
    s = Sheet(700, 400)

    def at(level, i):
        return 40 + level * 98, 40 + (i + .5) * 300 / 2 ** level

    here = {(0, 0): 0}
    for level in range(5):
        for i in range(2 ** level):
            for tails in (0, 1):
                here[level + 1, 2 * i + tails] = (here[level, i] + tails) % 3
                s.line(*at(level, i), *at(level + 1, 2 * i + tails), GREY, 1.2)
    for i in range(32):
        x, y = at(5, i)
        s.line(x, y, x + 40, y - 4, PALE, 1)
        s.line(x, y, x + 40, y + 4, PALE, 1)
    for (level, i), k in here.items():
        s.dot(*at(level, i), SQUARES[k], (8, 7, 6, 5.5, 5, 4)[level])
    for level in range(6):
        s.text(40 + level * 98, 366, 2 ** level, bold=True)
        s.text(40 + level * 98, 386, t['hour'].format(level) if level else t['first'], size=14)
    s.rect(572, 34, 24, 312, '#c9a878', INK, 1.5)
    s.text(606, 196, t['door'], at='start', size=14)
    s.text(606, 366, '1024', at='start', bold=True)
    s.text(606, 386, t['hour'].format(10), at='start', size=14)
    s.text(40, 20, t['ends'] + ':', at='start', size=14)
    for k, x in enumerate((180, 290, 420)):
        s.dot(x, 15, SQUARES[k], 6)
        s.text(x + 12, 20, t['short'][k], at='start', size=14)
    return s


def sugar(t, num):
    s = Sheet(700, 250)
    for panel, hour in enumerate((0, 1, 2, 5)):
        x0 = 20 + panel * 172
        s.text(x0 + 72, 24, t['hour'].format(hour) if hour else t['first'], bold=True)
        for k in range(3):
            x = x0 + k * 50
            s.ring(x + 21, 190, 24, 9, SQUARES[k], 2, '')
            for n in range(SUGAR[hour][k]):
                s.rect(x + 1.5 + (n % 4) * 10, 178 - (n // 4) * 11, 9, 10, SQUARES[k], '#fff', 1, 1.5, .85)
            s.text(x + 21, 222, SUGAR[hour][k], bold=True)
        if panel:
            s.line(x0 - 14, 36, x0 - 14, 214, PALE, 1.5)
    for k, x in enumerate((180, 310, 470)):
        s.rect(x, 234, 11, 11, SQUARES[k], r=2)
        s.text(x + 17, 245, t['short'][k], at='start', size=14)
    return s


def matrix(t, num):
    s, x0, y0, w, h, g = Sheet(700, 310), 240, 82, 92, 46, 40
    s.text(x0 + 1.5 * w + g, y0 - 46, t['from_'], '#555', size=15, italic=True)
    s.text(x0 - 26, y0 - 18, t['to'], '#555', at='end', size=15, italic=True)
    for k in range(3):
        words = t['short'][k]
        s.text(x0 + k * (w + g) + w / 2, y0 - 18, words, bold=True, size=15)
        s.text(x0 - 26, y0 + k * (h + 8) + 29, words, at='end', bold=True, size=15)
        for i in range(3):
            v = P[i][k]
            s.cell(x0 + k * (w + g), y0 + i * (h + 8), w, h, '1/2' if v else '0', SQUARES[k] if v else SAND, .28 if v else 1)
        s.text(x0 + k * (w + g) + w / 2, y0 + 3 * (h + 8) + 28, f"{t['sum']} 1", size=15)
    high = 3 * (h + 8) - 8
    for side, turn in ((x0 - 14, 8), (x0 + 2 * (w + g) + w + 14, -8)):
        s.path(f'M{side + turn} {y0 - 6}H{side}V{y0 + high + 6}H{side + turn}', stroke=INK, width=2)
    s.rect(x0 - 5, y0 - 5, w + 10, high + 10, stroke=INK, width=2.5, r=7)
    s.text(x0 + 3 * (w + g) + 14, y0 + high / 2 + 6, 'P', size=20, bold=True, italic=True)
    return s


def rest(t, num):
    s = Sheet(700, 400)
    ring_map(s, t, ['1/3'] * 3, ['1/6'] * 3)
    return s


def sunday(t, num):
    s = Sheet(700, 430)
    ring_map(s, t, ['1/4', '1/4', '1/2'], ['1/8'] * 3, radii=(50, 50, 50 * 2 ** .5), centres=[(350, 86), (556, 310), (144, 310)])
    return s


def coins(t, num):
    s = Sheet(700, 300)
    for panel, m in enumerate((P, TAILS, HEADS)):
        x0, base, high = 46 + panel * 224, 210, 150
        s.text(x0 + 95, 26, t['coins'][panel], bold=True)
        for v in (0, 1):
            s.text(x0 - 8, base - v * high + 5, v, at='end', size=14)
        s.line(x0, base, x0 + 190, base, GREY, 1.5)
        for hour, x in enumerate(walk(m, CLOCK, 9)):
            if x[0]:
                s.rect(x0 + 3 + hour * 19, base - float(x[0]) * high, 14, float(x[0]) * high, BLUE, opacity=.75)
            if hour % 3 == 0:
                s.text(x0 + 10 + hour * 19, base + 20, hour, size=14)
        s.line(x0, base - high / 3, x0 + 190, base - high / 3, ORANGE, 2, '6 5')
        s.text(x0 + 95, base + 44, t['x'], size=14)
    s.rect(230, 277, 14, 14, BLUE, opacity=.75)
    s.text(252, 289, t['y'], at='start', size=14)
    s.line(440, 284, 468, 284, ORANGE, 2, '6 5')
    s.text(476, 289, '1/3', at='start', size=14)
    return s


def starts(t, num):
    s, x0, base, u, high = Sheet(700, 350), 70, 290, 46, 230
    for v, w in ((0, '0'), (.5, num(.5)), (1, '1')):
        s.line(x0, base - v * high, x0 + 10 * u, base - v * high, PALE, 1)
        s.text(x0 - 10, base - v * high + 5, w, at='end', size=14)
    s.line(x0, base - high / 3, x0 + 10 * u, base - high / 3, GREY, 1.5, '6 5')
    s.text(x0 + 10 * u + 10, base - high / 3 + 5, '1/3', at='start', size=16, bold=True)
    for hour in range(11):
        s.text(x0 + hour * u, base + 22, hour, size=14)
    s.text(x0 + 5 * u, base + 48, t['x'], size=15)
    s.text(x0 - 30, 32, t['y'], at='start', size=15)
    for k, first in enumerate((CLOCK, FOUNTAIN, BOOK)):
        points = [(x0 + h * u, base - float(x[0]) * high) for h, x in enumerate(walk(P, first, 10))]
        s.curve(points, SQUARES[k], 2.5)
        for p in points:
            if k == 0:
                s.dot(*p, SQUARES[k], 5)
            elif k == 1:
                s.rect(p[0] - 5, p[1] - 5, 10, 10, SQUARES[k])
            else:
                s.poly([(p[0] - 6, p[1] + 5), (p[0] + 6, p[1] + 5), (p[0], p[1] - 7)], SQUARES[k])
    s.text(400, 74, t['start'] + ':', at='start', size=15)
    for k in range(3):
        y = 98 + k * 24
        if k == 0:
            s.dot(410, y - 5, SQUARES[k], 5)
        elif k == 1:
            s.rect(405, y - 10, 10, 10, SQUARES[k])
        else:
            s.poly([(404, y), (416, y), (410, y - 12)], SQUARES[k])
        s.text(426, y, t['names'][k], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((squares, tree, sugar, matrix, rest, coins, starts, sunday, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
