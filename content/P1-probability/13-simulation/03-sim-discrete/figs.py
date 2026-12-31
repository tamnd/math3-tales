"""The pictures of P1 13.3: the tray, five bars and five sticks, the line that becomes sticks, the beds of the cat, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CUTS, EUCLID, STEP, TIGER

TEXT = {
    'en': dict(
        places=['garden', 'tea house', 'kite loft', 'orchard', 'ferry'], beds=['basket', 'stove', 'piano', 'suitcase', 'hat'],
        stay='stays: 1/2', length='length', need='needed', sticks='on the sticks', stick='stick', start='at the start', cut='cut {}', key='1 basket, 2 stove, 3 piano, 4 suitcase, 5 hat',
        titles=['A tray with the garden in the middle and four places round it. Four arrows with 1/8 lead out of the garden, and one arrow leads back to it with 1/2',
                'Five steps of a staircase with the tops 0.5, 0.625, 0.75, 0.875 and 1. A line at the height 0.7712 meets the step of the orchard',
                'On the left five bars of the lengths 2.5 and four times 0.625. On the right five full sticks: the first has one colour, the others have the colour of the garden above 0.625',
                'A line from 0 to 1 in five pieces. The piece from 0.6 to 0.8 is stretched to a stick, and 0.7712 falls on it at the height 0.856',
                'Five groups of bars. At the start the lengths are 1.4, 1.4, 1.4, 0.4, 0.4, and after four cuts all five are 1 with at most two colours',
                'The road of the tale in six steps'],
        road=[('The tray', 'chances 1/2 and 1/8'), ('Staircase', 'right, but one climbs'), ('Five sticks', 'at most two colours'),
              ('Times 5', 'stick and height'), ('Average 1', 'a longer one is there'), ('Saw once', 'if the chances stay')]),
    'vi': dict(
        places=['khu vườn', 'quán trà', 'gác diều', 'vườn quả', 'bến phà'], beds=['giỏ', 'bếp lò', 'piano', 'va li', 'mũ'],
        stay='ở lại: 1/2', length='độ dài', need='phần cần có', sticks='trên các cây gậy', stick='gậy', start='lúc đầu', cut='nhát cưa {}', key='1 giỏ, 2 bếp lò, 3 đàn piano, 4 va li, 5 mũ',
        titles=['Cái khay với khu vườn ở giữa và bốn chốn chung quanh. Bốn mũi tên ghi 1/8 rời khu vườn, một mũi tên ghi 1/2 quay lại khu vườn',
                'Năm bậc cầu thang với các đỉnh 0,5, 0,625, 0,75, 0,875 và 1. Đường ngang ở độ cao 0,7712 gặp bậc của vườn quả',
                'Bên trái là năm cột dài 2,5 và bốn lần 0,625. Bên phải là năm cây gậy đầy: cây đầu một màu, các cây kia có màu của khu vườn ở phía trên 0,625',
                'Đoạn từ 0 đến 1 chia thành năm khúc. Khúc từ 0,6 đến 0,8 được kéo giãn thành một cây gậy, và 0,7712 rơi vào độ cao 0,856',
                'Năm nhóm cột. Lúc đầu các độ dài là 1,4, 1,4, 1,4, 0,4, 0,4, sau bốn nhát cưa cả năm cây đều dài 1 với nhiều nhất hai màu',
                'Con đường của truyện qua sáu bước'],
        road=[('Cái khay', 'xác suất 1/2 và 1/8'), ('Cầu thang', 'đúng, nhưng phải leo'), ('Năm cây gậy', 'nhiều nhất hai màu'),
              ('Nhân 5', 'cây gậy và độ cao'), ('Trung bình 1', 'có hụt thì có dư'), ('Cưa một lần', 'nếu xác suất giữ nguyên')]),
}
COLOURS = [ORANGE, BLUE, '#4d7c5a', '#8a6d1f', '#6b5b8c']


def block(s, x, y, w, h, i, label=True):
    """A piece of colour i whose upper left corner is (x, y), with its number in it."""
    s.rect(x, y, w, h, COLOURS[i], '#fff', 1.2)
    if label and h > 17:
        s.text(x + w / 2, y + h / 2 + 5, i + label if label is not True else i, '#fff', bold=True, size=14)


def tiger(s, x, y, k=1.0):
    s.add(kit.cat(x, y, k, ORANGE))
    for d in (-10, -17, -24):
        s.line(x - 7 * k, y + d * k, x + 7 * k, y + (d - 2) * k, INK, 1.8)


def tray(t, num):
    s = Sheet(700, 380)
    s.rect(60, 16, 580, 348, SAND, INK, 2, r=26)
    at = [(350, 190), (170, 82), (530, 82), (530, 298), (170, 298)]
    for (x, y), name in zip(at, t['places'], strict=True):
        s.rect(x - 62, y - 24, 124, 48, '#fff', INK, r=10)
        s.text(x, y + 5, name, bold=True, size=16)
    for x, y in at[1:]:
        side, up = (1 if x > 350 else -1), (1 if y > 190 else -1)
        x1, y1, x2, y2 = 350 + 50 * side, 190 + 27 * up, x - 40 * side, y - 28 * up
        s.arrow(x1, y1, x2, y2, BLUE, 3)
        s.text((x1 + x2) / 2 + 24 * side, (y1 + y2) / 2 - 16 * up + 6, '1/8', bold=True, size=16)
    s.path('M322 166C290 96 410 96 380 162', stroke=ORANGE, width=3)
    s.poly([(378, 166), (375, 152), (387, 156)], fill=ORANGE)
    s.text(350, 100, t['stay'], bold=True, size=16)
    tiger(s, 350, 268, .8)
    return s


def staircase(t, num):
    s = Sheet(700, 370)
    x0, y0, h, w, low = 90, 340, 300, 92, 0.0
    for i, p in enumerate(STEP):
        high = low + float(p)
        x = x0 + w * i
        s.rect(x, y0 - high * h, w, float(p) * h, COLOURS[i], '#fff', 1.2)
        s.text(x + w / 2, y0 - (low + high) / 2 * h + 5, t['places'][i], '#fff', bold=True, size=15)
        s.text(x + w + 8, y0 - high * h + 16, num(high, 3).rstrip('0').rstrip('.,'), at='start', size=14)
        low = high
    s.line(x0, y0, x0, y0 - h, INK, 2)
    s.text(x0 - 10, y0 + 5, 0, at='end', size=14)
    s.text(x0 - 10, y0 - h + 5, 1, at='end', size=14)
    u = .7712
    s.arrow(x0, y0 - u * h, x0 + 3 * w - 2, y0 - u * h, INK, 2.5)
    s.text(x0 - 10, y0 - u * h + 5, num(u, 4), at='end', bold=True, size=15)
    return s


def bars(t, num):
    s = Sheet(700, 400)
    y0, u = 330, 100
    for x0, w, word in ((58, 46, t['need']), (380, 52, t['sticks'])):
        s.text(x0 + 2.5 * (w + 10), 30, word, bold=True)
        s.line(x0 - 6, y0, x0 + 5 * (w + 10), y0, INK, 2)
        s.line(x0 - 10, y0 - u, x0 + 5 * (w + 10), y0 - u, GREY, 1.5, '6 5')
        s.text(x0 - 14, y0 - u + 5, 1, at='end', size=15)
    for i, p in enumerate(STEP):
        h = float(5 * p) * u
        x = 58 + 56 * i
        block(s, x, y0 - h, 46, h, i)
        s.text(x + 23, y0 - h - 8, num(float(5 * p), 1 if i == 0 else 3), bold=True, size=15)
        s.text(x + 23, y0 + 20 + 18 * (i % 2), t['places'][i], size=14)
        own, other = TIGER[i]
        x = 380 + 62 * i
        block(s, x, y0 - float(own) * u, 52, float(own) * u, i)
        if own < 1:
            block(s, x, y0 - u, 52, (1 - float(own)) * u, other)
        s.text(x + 26, y0 + 20 + 18 * (i % 2), t['places'][i], size=14)
    return s


def line(t, num):
    s = Sheet(700, 330)
    x0, w, y = 50, 600, 76
    for i in range(5):
        s.rect(x0 + w * i / 5, y - 17, w / 5, 34, COLOURS[i], '#fff', 1.2)
        s.text(x0 + w * (i + .5) / 5 - (18 if i == 3 else 0), y + 5, f'{t["stick"]} {i}', '#fff', bold=True, size=15)
    for k in range(6):
        s.text(x0 + w * k / 5, y + 38, num(k / 5), size=14)
    u, own = .7712, float(TIGER[3][0])
    s.arrow(x0 + w * u, y - 44, x0 + w * u, y - 19, INK, 2.5)
    s.text(x0 + w * u, y - 52, num(u, 4), bold=True)
    a, b, x1, long, top = x0 + w * 3 / 5, x0 + w * 4 / 5, 90, 520, 226
    s.line(a, y + 46, x1, top - 4, GREY, 1.5, '6 5')
    s.line(b, y + 46, x1 + long, top - 4, GREY, 1.5, '6 5')
    s.rect(x1, top, own * long, 44, COLOURS[3], '#fff', 1.2)
    s.rect(x1 + own * long, top, (1 - own) * long, 44, COLOURS[0], '#fff', 1.2)
    s.text(x1 + own * long / 2, top + 28, t['places'][3], '#fff', bold=True)
    s.text(x1 + own * long + 55, top + 28, t['places'][0], '#fff', bold=True)
    for val in (0, own, 1):
        s.text(x1 + val * long, top + 66, num(val, 3 if val == own else 0), size=14)
    v = 5 * u - 3
    s.arrow(x1 + v * long, top - 30, x1 + v * long, top - 2, INK, 2.5)
    s.text(x1 + v * long, top - 38, num(v, 3), bold=True)
    return s


def beds(t, num):
    s = Sheet(700, 445)
    u, done = 90, {}
    states = [(CUTS[0], None)] + [(line_[3], line_) for line_ in CUTS[1:]]
    for n, (high, cut) in enumerate(states):
        x0, y0 = 40 + 225 * (n % 3), 205 + 215 * (n // 3)
        if cut:
            done[cut[0]] = EUCLID[cut[0]]
        s.text(x0 + 92, y0 - 158, t['start'] if n == 0 else t['cut'].format(n), bold=True, size=15)
        s.line(x0 - 6, y0, x0 + 190, y0, INK, 2)
        s.line(x0 - 6, y0 - u, x0 + 190, y0 - u, GREY, 1.3, '5 4')
        for i in range(5):
            x = x0 + 37 * i
            if i in done:
                own, other = done[i]
                block(s, x, y0 - float(own) * u, 33, float(own) * u, i, 1)
                block(s, x, y0 - u, 33, (1 - float(own)) * u, other, 1)
            else:
                block(s, x, y0 - float(high[i]) * u, 33, float(high[i]) * u, i, 1)
                s.text(x + 16, y0 - float(high[i]) * u - 6, num(float(high[i]), 1), size=14)
    s.rect(478, 300, 196, 108, SAND, INK, r=9)
    for k, part in enumerate(t['key'].split(', ')):
        s.text(496 + 92 * (k // 3), 330 + 27 * (k % 3), part, at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((tray, staircase, bars, line, beds, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
