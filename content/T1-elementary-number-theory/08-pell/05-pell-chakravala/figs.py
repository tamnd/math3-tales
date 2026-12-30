"""The seven pictures of T1 8.5. The numbers come from sums.py. Orange is the handle and its good places, blue is what stands in the windows."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FLOORS, SIXTY_ONE, STOPS, THIRTEEN, turn

TEXT = {
    'en': dict(sep=', ', before='before', after='after one turn', miss_word='miss', root='√61', miss='new miss', handle='handle m', best='taken',
               second='second window', third='third window', first='first window', divides='3 divides', times='y² is taken away', start='start', turns='turn', floor='floor', good='the third window for 13 fields',
               titles=['A wheel with a handle and three windows, twice. Before the turn the windows show 8, 1 and 3, and after it 39, 5 and −4.',
                       'The places 1 to 11 on the handle. 1, 4, 7 and 10 are orange, with the new misses −20, −15, −4 and 13. The root of 61 stands between 7 and 8.',
                       'Three boxes with arrows: 8 + 7 = 15 and 49 − 61 = −12 and 8 · 7 + 61 = 117, each a multiple of 3.',
                       'A ring with six stations for the misses 3, −3, −1, −3, 3 and 1, with arrows that lead round and back to 3.',
                       'Fourteen dots for the misses 3, −4, −5, 5, 4, −3, −1, −3, 4, 5, −5, −4, 3 and 1. The −1 stands in the middle.',
                       'Twenty-two floors in two rows. Each has its number, and each floor before a 1 is white.',
                       'Six boxes: a wrong pair, marry it, make it smaller, ask window two, turn again, the pair for 61.'],
               road=[('A wrong pair', '8, 1 and the miss 3'), ('Marry it to (m, 1)', 'the handle says m'), ('Make it smaller', 'divide by the old miss'),
                     ('Ask window two', 'if it is whole, all are'), ('Turn again', 'm near the root'), ('The giant for 61', '13 turns, not 22 floors')]),
    'vi': dict(sep='; ', before='trước khi quay', after='sau một lượt', miss_word='độ lệch', root='√61', miss='độ lệch mới', handle='tay quay m', best='ta lấy',
               second='ô thứ hai', third='ô thứ ba', first='ô thứ nhất', divides='chia hết cho 3', times='bỏ y² đi', start='đầu', turns='lượt', floor='tầng', good='ô thứ ba khi có 13 thửa ruộng',
               titles=['Bánh xe có tay quay và ba ô cửa sổ, vẽ hai lần. Trước khi quay, ba ô hiện 8, 1 và 3, sau khi quay hiện 39, 5 và −4.',
                       'Các chỗ từ 1 đến 11 của tay quay. 1, 4, 7 và 10 màu cam, với độ lệch mới −20, −15, −4 và 13. Căn của 61 nằm giữa 7 và 8.',
                       'Ba khung nối bằng mũi tên: 8 + 7 = 15, 49 − 61 = −12 và 8 · 7 + 61 = 117, số nào cũng chia hết cho 3.',
                       'Vòng tròn có sáu trạm ứng với các độ lệch 3, −3, −1, −3, 3 và 1, mũi tên đi hết vòng rồi về số 3.',
                       'Mười bốn chấm cho các độ lệch 3, −4, −5, 5, 4, −3, −1, −3, 4, 5, −5, −4, 3 và 1. Số −1 ở giữa.',
                       'Hai mươi hai tầng xếp thành hai hàng. Mỗi tầng có số của mình, tầng nào đứng trước số 1 thì màu trắng.',
                       'Sáu ô: một cặp sai, đem cưới, rút gọn, hỏi ô thứ hai, quay tiếp, cặp số cho 61.'],
               road=[('Một cặp sai', '8, 1 và độ lệch 3'), ('Cưới với (m; 1)', 'tay quay chọn m'), ('Rút gọn', 'chia cho độ lệch cũ'),
                     ('Hỏi ô thứ hai', 'nó nguyên thì cả ba nguyên'), ('Quay tiếp', 'm gần căn nhất'), ('Số khổng lồ của 61', '13 lượt, không phải 22 tầng')]),
}


def minus(v):
    return str(v).replace('-', '−')


def machine(s, x, t, words, values, m, show):
    s.dot(x, 150, INK, 120)
    s.dot(x, 150, '#fff', 117)
    s.dot(x, 150, PALE, 88)
    for i, (w, v) in enumerate(zip(('x', 'y', t['miss_word']), values, strict=True)):
        cx = x + (i - 1) * 53
        s.rect(cx - 25, 126, 50, 44, '#fff', INK, 2, r=5)
        s.text(cx, 156, minus(v), BLUE, size=22, bold=True)
        s.text(cx, 190, w, size=14, italic=i < 2)
    for n in range(1, 13):
        a = -pi / 2 + n * pi / 6
        good = show and n == m
        s.text(x + 102 * cos(a), 155 + 102 * sin(a), str(n), ORANGE if good else INK, size=20 if good else 14, bold=good)
    s.text(x, 298, words)


def windows(t, num):
    s = Sheet(700, 316)
    machine(s, 170, t, t['before'], SIXTY_ONE[0][1:], 7, False)
    machine(s, 530, t, t['after'], SIXTY_ONE[1][1:], 7, True)
    s.arrow(306, 150, 392, 150, ORANGE)
    s.text(349, 134, 'm = 7', ORANGE, bold=True)
    return s


def places(t, num):
    s = Sheet(700, 220)
    def at(m):
        return 60 + (m - 1) * 56
    s.line(30, 90, 650, 90, INK, 2)
    for m in range(1, 12):
        good = (8 + m) % 3 == 0
        s.dot(at(m), 90, ORANGE if good else GREY, 15 if good else 11, str(m))
        if good:
            s.line(at(m), 108, at(m), 138, ORANGE, 2)
            s.text(at(m), 160, minus(int(turn(61, 8, 1, 3, m)[2])), size=20, bold=True)
    r = at(sqrt(61))
    s.arrow(r, 44, r, 76, BLUE)
    s.text(r, 34, t['root'], BLUE, bold=True)
    s.text(at(7), 194, t['best'], ORANGE, bold=True)
    s.rect(at(7) - 34, 138, 68, 32, 'none', ORANGE, 2, r=6)
    s.text(at(10) + 40, 160, t['miss'], at='start', size=14)
    s.text(30, 50, t['handle'], at='start', size=15)
    return s


def news(t, num):
    s = Sheet(700, 210)
    boxes = ((t['second'], 'x + ym', '8 + 7 = 15'), (t['third'], 'm² − d', '49 − 61 = −12'), (t['first'], 'xm + dy', '56 + 61 = 117'))
    for i, (name, rule, value) in enumerate(boxes):
        x = 20 + i * 235
        s.rect(x, 40, 190, 130, ORANGE if i == 0 else SAND, INK, 1.5, r=8, opacity=.3 if i == 0 else 1)
        s.text(x + 95, 28, name)
        s.text(x + 95, 76, rule, size=20, bold=True)
        s.text(x + 95, 112, value, size=18)
        s.text(x + 95, 148, t['divides'], BLUE, size=15)
        if i < 2:
            s.arrow(x + 194, 105, x + 231, 105, INK)
    s.text(350, 198, t['times'], size=15, italic=True)
    return s


def ring(t, num):
    s = Sheet(700, 350)
    cx, cy, r = 350, 178, 118
    s.text(cx, cy - 4, t['good'], size=14)
    s.text(cx, cy + 18, 'x² − 13y²', bold=True)
    for i, (_, x, y, k) in enumerate(THIRTEEN):
        a = -pi / 2 + i * pi / 3
        px, py = cx + r * 1.25 * cos(a), cy + r * sin(a)
        b = a + pi / 3
        qx, qy = cx + r * 1.25 * cos(b), cy + r * sin(b)
        dx, dy = qx - px, qy - py
        n = (dx * dx + dy * dy) ** .5
        s.arrow(px + 30 * dx / n, py + 30 * dy / n, qx - 28 * dx / n, qy - 28 * dy / n, INK)
        s.dot(px, py, ORANGE if k == 1 else BLUE, 24)
        s.text(px, py + 7, minus(k), '#fff', size=20, bold=True)
        side = 0 if abs(cos(a)) < .1 else (1 if cos(a) > 0 else -1)
        label = f'({x}{t["sep"]}{y})'
        if side:
            s.text(px + side * 34, py + 6, label, at='start' if side > 0 else 'end')
        else:
            s.text(px + 34, py + (-8 if i == 0 else 20), label, at='start')
    return s


def mirror(t, num):
    s = Sheet(700, 344)
    x0, u, y0, v = 58, 46, 160, 24
    for k in range(-5, 6):
        s.line(x0 - 20, y0 - k * v, x0 + 13 * u + 14, y0 - k * v, INK if k == 0 else PALE, 1.5 if k == 0 else 1)
        if k in (-5, 0, 5):
            s.text(x0 - 28, y0 - k * v + 5, minus(k), at='end', size=14)
    pts = [(x0 + i * u, y0 - k * v) for i, (*_, k) in enumerate(SIXTY_ONE)]
    for (a, b), (c, d) in zip(pts, pts[1:], strict=False):
        s.line(a, b, c, d, GREY, 1.5)
    for i, ((x, y), (*_, k)) in enumerate(zip(pts, SIXTY_ONE, strict=True)):
        s.dot(x, y, ORANGE if k in (1, -1) else BLUE, 14)
        s.text(x, y + 5, minus(k), '#fff', size=14, bold=True)
        s.text(x, 318, str(i) if i else t['start'], size=14)
    s.text(x0 + 6.5 * u, 338, t['turns'], size=14)
    return s


def floors(t, num):
    s = Sheet(700, 250)
    for i, (a, x, y, _) in enumerate(FLOORS):
        row, col = divmod(i, 11)
        px, py = 25 + col * 60, 30 + row * 108
        stop = (x, y) in STOPS
        s.rect(px, py, 50, 50, BLUE if stop else '#fff', INK if stop else GREY, 1.5, r=5, opacity=.35 if stop else 1)
        s.text(px + 25, py + 33, str(a), size=20, bold=stop)
        s.text(px + 25, py + 70, str(i + 1), GREY, size=14)
    return s


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((windows, places, news, ring, mirror, floors, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
