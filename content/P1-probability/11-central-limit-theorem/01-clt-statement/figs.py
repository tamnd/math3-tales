"""Pictures of the tale "Sand over a Board with Pins"."""
from math import sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import COIN, DIE, WAYS, WHEEL, hill, mean, spread, total

TEXT = {
    'en': dict(right='to the right', left='to the left', boxes='number of the box', hoped='315 for each box', turn='1 turn', turns='{} turns', buns='buns',
               pins='12 rows of pins', wheel='25 turns of the wheel', dice='5 dice', steps='spreads from the middle', within=['68 of 100', '95 of 100', '99.7 of 100'],
               each='each customer turns', once='one turn for all', mean='mean 100', three=['3/5', '1/5', '1/5'],
               road=[('16 equal ways', 'but unequal boxes'), ('4096 ways', '924 to the middle'), ('A wheel with 0 and 4', 'and still a hill'),
                     ('A new ruler', 'one step, one spread'), ('One curve', '68, 95, 99.7'), ('One turn for all', 'no hill comes')],
               titles=['A board with four rows of pins and the path of one grain to box 3', 'Bars with the number of ways to each of the thirteen boxes',
                       'The chances of the total after 1, 5, 20 and 100 turns', 'Three sums on the ruler of spreads, each under the normal curve',
                       'Three bands under the normal curve', 'The total of a hundred turns beside the total of one turn for all', 'The road of this tale']),
    'vi': dict(right='rẽ phải', left='rẽ trái', boxes='số của ô', hoped='mỗi ô 315 hạt', turn='1 lượt', turns='{} lượt', buns='chiếc bánh',
               pins='12 tầng đinh', wheel='25 lượt quay', dice='5 con xúc xắc', steps='số độ lệch chuẩn tính từ điểm giữa', within=['68 phần trăm', '95 phần trăm', '99,7 phần trăm'],
               each='mỗi khách quay một lượt', once='một lượt cho tất cả', mean='trung bình 100', three=['3/5', '1/5', '1/5'],
               road=[('16 đường đều nhau', 'mà ô không đều'), ('4096 đường đi', '924 đường vào giữa'), ('Vòng quay có 0 và 4', 'vẫn ra ngọn đồi'),
                     ('Chiếc thước mới', 'nấc: độ lệch chuẩn'), ('Một đường cong', '68, 95, 99,7'), ('Một lượt cho tất cả', 'không có đồi')],
               titles=['Bàn đinh bốn tầng và đường đi của một hạt cát tới ô số 3', 'Các cột cho biết số đường dẫn tới từng ô trong mười ba ô',
                       'Xác suất của tổng sau 1, 5, 20 và 100 lượt quay', 'Ba tổng trên chiếc thước độ lệch chuẩn, mỗi tổng nằm dưới đường cong chuẩn',
                       'Ba dải dưới đường cong chuẩn', 'Tổng của một trăm lượt quay bên cạnh tổng khi quay một lượt cho tất cả', 'Con đường của câu chuyện này']),
}
WOOD, BRASS = '#ead9bd', '#a9812a'


def master(x, y, s=1.0, look=1):
    """The market master, with the chalk behind his ear."""
    man = kit.person(('edmund', dict(coat='#6d5a43', hair='#4a4038', h=134)), x, y, s, look)
    chalk = f'<g transform="translate({x} {y}) scale({s * look} {s})"><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#8a8a8a" stroke-width="5" stroke-linecap="round"/><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>'
    return man + chalk


def board(t, num):
    s = Sheet(700, 400)
    cx, top, dx, dy, floor = 350, 78, 62, 52, 366
    s.rect(cx - 180, 14, 360, 372, WOOD, INK, 2, r=6)
    s.poly([(cx - 52, 22), (cx + 52, 22), (cx + 9, 58), (cx - 9, 58)], '#fff', INK, 2)
    s.poly([(cx - 34, 32), (cx + 34, 32), (cx + 5, 56), (cx - 5, 56)], BRASS, opacity=.55)
    for row in range(4):
        for k in range(row + 1):
            s.dot(cx + (2 * k - row) * dx / 2, top + row * dy, BRASS, 6)
    for k in range(6):
        x = cx + (k - 2.5) * dx
        s.line(x, 262, x, floor, INK, 3)
    s.line(cx - 2.5 * dx, floor, cx + 2.5 * dx, floor, INK, 3)
    for k in range(5):
        s.text(cx + (k - 2) * dx, floor + 16, k, bold=True, size=15)
    # the way of the grain: right, left, right, right
    at, points = 0, [(cx, 60), (cx, top - 9)]
    for row, step in enumerate((1, -1, 1, 1)):
        x, y = cx + at * dx / 2, top + row * dy
        points += [(x + step * 13, y - 4), (x + step * dx / 2, y + dy - 11 if row < 3 else y + dy)]
        at += step
    points.append((cx + dx, floor - 14))
    s.curve(points, ORANGE, 3.5)
    s.dot(cx + dx, floor - 9, ORANGE, 8)
    s.arrow(cx - 200, 180, cx - 280, 180, GREY, 2)
    s.text(cx - 240, 168, t['left'])
    s.arrow(cx + 200, 180, cx + 280, 180, ORANGE, 2)
    s.text(cx + 240, 168, t['right'])
    s.add(master(80, 388, 1.1))
    s.add(kit.person('alice', 622, 388, 1.1, -1, 20))
    return s


def ways(t, num):
    s = Sheet(700, 330)
    x0, y0, w, k = 40, 280, 48, 230 / 924
    s.line(x0 - 6, y0, x0 + 13 * w + 6, y0, INK, 2)
    for i, n in enumerate(WAYS):
        s.rect(x0 + i * w + 4, y0 - n * k, w - 8, max(n * k, 1.5), BLUE, r=2, opacity=.8)
        s.text(x0 + i * w + w / 2, y0 - n * k - 7, n, size=15, bold=i in (6, 12))
        s.text(x0 + i * w + w / 2, y0 + 20, i, size=15)
    s.line(x0, y0 - 315 * k, x0 + 13 * w, y0 - 315 * k, ORANGE, 2.5, '9 6')
    s.text(x0 + 2, y0 - 315 * k - 10, t['hoped'], at='start')
    s.text(350, y0 + 42, t['boxes'], size=15)
    return s


def bars(s, x0, y0, px, law, first, last, high, colour=BLUE):
    """Bars for the numbers first to last of a law; px is the width of one number."""
    top = max(law)
    gap = px * .12 if px > 6 else 0
    for k in range(first, min(last + 1, len(law))):
        if law[k] > 0:
            h = max(law[k] / top * high, .4)
            s.rect(x0 + (k - first) * px + gap, y0 - h, px - 2 * gap + (.3 if not gap else 0), h, colour, opacity=.8)


def growing(t, num):
    s = Sheet(700, 440)
    for i, (n, first, last, step) in enumerate(((1, 0, 5, 1), (5, 0, 20, 5), (20, 0, 50, 10), (100, 40, 170, 20))):
        x0, y0 = 28 + (i % 2) * 344, 170 + (i // 2) * 210
        wide, count = 300, last - first + 1
        px = wide / count
        law = total(WHEEL, n)
        bars(s, x0, y0, px, law, first, last, 118)
        s.line(x0 - 4, y0, x0 + wide + 4, y0, INK, 2)
        for k in range(first, last + 1, step):
            s.text(x0 + (k - first + .5) * px, y0 + 19, k, size=14)
        s.text(x0 + wide, y0 - 128, t['turn'] if n == 1 else t['turns'].format(n), at='end', bold=True)
        s.text(x0 + wide, y0 + 37, t['buns'], at='end', size=14)
    return s


def three(t, num):
    s = Sheet(700, 270)
    y0, u, v = 212, 30, 400
    for i, (law, n, name) in enumerate(((COIN, 12, 'pins'), (WHEEL, 25, 'wheel'), (DIE, 5, 'dice'))):
        cx = 118 + i * 232
        m, sd = n * mean(law), spread(law) * sqrt(n)
        for k, p in enumerate(total(law, n)):
            z = float(k - m) / sd
            if abs(z) <= 3.2 and p:
                s.rect(cx + (z - .5 / sd) * u, y0 - p * sd * v, u / sd + .2, p * sd * v, BLUE, opacity=.5)
                s.line(cx + (z - .5 / sd) * u, y0, cx + (z - .5 / sd) * u, y0 - p * sd * v, '#fff', 1)
        s.curve([(cx + x / 20 * u, y0 - hill(x / 20) * v) for x in range(-66, 67)], ORANGE, 2.5)
        s.line(cx - 104, y0, cx + 104, y0, INK, 2)
        for x in range(-3, 4):
            s.line(cx + x * u, y0, cx + x * u, y0 + 5, INK, 1.5)
            s.text(cx + x * u, y0 + 21, num(x), size=14)
        s.text(cx, 32, t[name], bold=True)
    s.text(350, y0 + 46, t['steps'], size=15)
    return s


def bands(t, num):
    s = Sheet(700, 360)
    cx, y0, u, v = 350, 210, 88, 440
    p = lambda x: (cx + x * u, y0 - hill(x) * v)
    for c, tint in ((3, .16), (2, .28), (1, .5)):
        for a, b in ((-c, -c + 1), (c - 1, c)) if c > 1 else ((-1, 1),):
            s.poly([(p(a)[0], y0)] + [p(a + (b - a) * i / 40) for i in range(41)] + [(p(b)[0], y0)], BLUE, opacity=tint)
    s.curve([p(x / 20) for x in range(-72, 73)], ORANGE, 3)
    s.line(cx - 330, y0, cx + 330, y0, INK, 2)
    for x in range(-3, 4):
        s.line(cx + x * u, y0, cx + x * u, y0 + 6, INK, 1.5)
        s.text(cx + x * u, y0 + 23, num(x), size=15)
    for c, words in zip((1, 2, 3), t['within'], strict=True):
        y = y0 + 32 + 28 * (c - 1) + 8
        s.arrow(cx - 66, y, cx - c * u, y, GREY, 1.6, head=8)
        s.arrow(cx + 66, y, cx + c * u, y, GREY, 1.6, head=8)
        s.text(cx, y + 5, words, size=15, bold=True)
    s.text(350, y0 + 134, t['steps'], size=15)
    return s


def lazy(t, num):
    s = Sheet(700, 290)
    y0, high = 226, 150
    for i, name in enumerate(('each', 'once')):
        x0, px = 36 + i * 344, .72
        s.line(x0 - 10, y0, x0 + 305, y0, INK, 2)
        for k in (0, 100, 200, 300, 400):
            s.line(x0 + k * px, y0, x0 + k * px, y0 + 6, INK, 1.5)
            s.text(x0 + k * px, y0 + 23, k, size=15)
        s.text(x0 + 145, 26, t[name], bold=True)
        s.text(x0 + 290, y0 + 44, t['buns'], at='end', size=14)
        if i == 0:
            law = total(WHEEL, 100)
            top = max(law)
            s.poly([(x0 + 40 * px, y0)] + [(x0 + k * px, y0 - law[k] / top * high) for k in range(40, 171)] + [(x0 + 170 * px, y0)], BLUE, opacity=.8)
        else:
            for k, p, words in zip((0, 100, 400), (.6, .2, .2), t['three'], strict=True):
                s.rect(x0 + k * px - 6, y0 - p / .6 * high, 12, p / .6 * high, BLUE, opacity=.8)
                s.text(x0 + k * px + (13 if k < 400 else -13), y0 - p / .6 * high + 14, words, at='start' if k < 400 else 'end')
        s.line(x0 + 100 * px, y0, x0 + 100 * px, 60 if i == 0 else y0 - 72, ORANGE, 2, '7 5')
        s.text(x0 + 100 * px, 52 if i == 0 else y0 - 80, t['mean'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (board, ways, growing, three, bands, lazy, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
