"""The nine pictures of A2 1.1: the passage, the clocks with five, six and seven hours, the products, the book number."""
from math import cos, pi, sin

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BOOK, CLOCKS, is_field, turns, witness

FORSOLK = ('boris', dict(coat='#5d6b52', hair='#4a4038'))
TEXT = {
    'en': dict(
        endless='endless', store='store', tea='tea', lamp='a lamp', five='five hours', six='six hours', hour='hour', double='double',
        good='a field', no='no field', after='after {} turns', one='1 is here', less='one hour before 0', place='place', digit='digit', product='product', total='sum 207 = 18 · 11 + 9', last='last sign: 9',
        frac='fractions: no way back', back='back at 0 after five steps', start='start',
        road=[('Two locks', 'only one finds the 1'), ('Doubling', 'arrows to walk back'), ('Field', 'all but 0 have an inverse'),
              ('Prime clocks', 'the hand visits all hours'), ('No crank', '7 = 2 · 3 + 1'), ('Characteristic', 'how often until 0')],
        titles=['A dark passage with a lamp, three doors with the labels endless, 8 and 3, the door of the store and a cupboard with a clock each, and Forsolk on his stool between two cranks',
                'Two clocks. With five hours the hand goes 2, 4, 1. With six hours it goes 2, 4, 0',
                'Arrows from each hour to its double. With five hours no two arrows meet, with six hours they meet in pairs',
                'The tables of all products with five and with six hours. The ones are orange, the zeros blue',
                'Eleven clocks with 2 to 12 hours. The clocks with 2, 3, 5, 7 and 11 hours are fields',
                'A clock with seven hours. Steps of three lead to 3, 6, 2, 5 and 1',
                'Nine digits, their places from 1 to 9, and the products 0, 16, 12, 36, 15, 54, 42, 32 and 0',
                'A ring of five steps that comes back to 0, and a line of steps that never comes back',
                'Six steps: two locks, doubling, field, prime clocks, no crank, characteristic']),
    'vi': dict(
        endless='vô tận', store='kho', tea='trà', lamp='đèn', five='năm giờ', six='sáu giờ', hour='giờ', double='gấp đôi',
        good='là trường', no='không là trường', after='sau {} lượt', one='đây là số 1', less='còn một giờ thì tới 0', place='vị trí', digit='chữ số', product='tích', total='tổng 207 = 18 · 11 + 9', last='ký tự cuối: 9',
        frac='số hữu tỉ: không có đường về', back='sau năm bước về lại 0', start='bắt đầu',
        road=[('Hai ổ khóa', 'một khóa tìm được số 1'), ('Nhân đôi', 'mũi tên đi ngược được'), ('Trường', 'số khác 0 có nghịch đảo'),
              ('Số giờ nguyên tố', 'kim ghé qua mọi giờ'), ('Khỏi quay', '7 = 2 · 3 + 1'), ('Đặc số', 'bao lâu thì về lại 0')],
        titles=['Một lối đi tối có ngọn đèn, ba cánh cửa ghi vô tận, 8 và 3, cửa kho và chiếc tủ đều gắn đồng hồ, và ông Forsolk ngồi trên ghế đẩu giữa hai tay quay',
                'Hai chiếc đồng hồ. Với năm giờ, kim đi 2, 4, 1. Với sáu giờ, kim đi 2, 4, 0',
                'Mũi tên từ mỗi giờ tới giờ gấp đôi. Với năm giờ, không có hai mũi tên nào gặp nhau. Với sáu giờ, chúng gặp nhau từng đôi',
                'Bảng mọi tích trên đồng hồ năm giờ và sáu giờ. Các số 1 màu cam, các số 0 màu xanh',
                'Mười một chiếc đồng hồ từ 2 đến 12 giờ. Các đồng hồ có 2, 3, 5, 7 và 11 giờ là trường',
                'Đồng hồ bảy giờ. Các bước nhảy ba giờ dẫn tới 3, 6, 2, 5 và 1',
                'Chín chữ số, vị trí từ 1 đến 9, và các tích 0, 16, 12, 36, 15, 54, 42, 32 và 0',
                'Một vòng năm bước quay về 0, và một đường thẳng các bước không bao giờ quay về',
                'Sáu bước: hai ổ khóa, nhân đôi, trường, số giờ nguyên tố, khỏi quay, đặc số']),
}


def at(x, y, r, hours, h):
    a = pi / 2 - 2 * pi * h / hours
    return x + r * cos(a), y - r * sin(a)


def clock(s, x, y, r, hours, hand=None, size=16, marked=(1,)):
    """A dial with its hours, the hour 1 in orange, and a hand if one is wanted."""
    s.ring(x, y, r, colour=INK, width=2, dash='')
    for h in range(hours):
        u, v = at(x, y, r - size * .95, hours, h)
        s.text(u, v + size * .35, h, ORANGE if h in marked else INK, size=size, bold=h in marked)
    if hand is not None:
        s.arrow(x, y, *at(x, y, r - size * 1.9, hours, hand), BLUE, 3)
        s.dot(x, y, INK, 3.5)


def hop(s, x, y, r, hours, a, b, label=None, colour=BLUE):
    """A bow outside of the dial from the hour a on to the hour b, with the count of the turn beside it."""
    steps, span = 24, (b - a) % hours
    points = []
    for i in range(steps + 1):
        q = i / steps
        points.append(at(x, y, r + 5 + 26 * sin(pi * q), hours, a + span * (.06 + .88 * q)))
    s.curve(points[:-2], colour, 2)
    s.arrow(*points[-4], *points[-1], colour, 2, head=9)
    if label:
        u, v = at(x, y, r + 45, hours, a + span / 2)
        s.text(u, v + 5, label, colour, size=15, bold=True)


def place(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#2f3040')
    s.path('M470 26L250 270H690Z', fill='#f6e7b8')
    s.path('M470 26L300 270H640Z', fill='#fdf6de')
    s.rect(0, 270, 700, 30, '#4a4438')
    s.line(470, 0, 470, 16, '#d8d2c2', 3)
    s.path('M450 28L462 14H478L490 28Z', fill='#d8d2c2')
    for x, label in ((14, t['endless']), (96, '8'), (178, '3')):
        s.rect(x, 118, 74, 152, '#5b5348', '#8b8172', 2, 4)
        s.rect(x + 5, 132, 64, 28, SAND, r=3)
        s.text(x + 37, 152, label, size=15 if len(label) > 2 else 17, bold=True)
        s.dot(x + 64, 204, '#8b8172', 4)
    s.path('M16 276q12 -5 24 0t24 0t24 0', stroke='#cfe0e8', width=2)
    # the store door and the cupboard, both within reach
    s.rect(330, 84, 92, 186, '#8a6a45', INK, 2, 4)
    s.rect(340, 94, 72, 28, SAND, r=3)
    s.text(376, 114, t['store'], bold=True)
    clock(s, 376, 158, 27, 5, 0, 14)
    s.rect(536, 130, 84, 140, '#7b4b2a', INK, 2, 4)
    s.text(578, 153, t['tea'], '#fff', size=15)
    clock(s, 578, 190, 27, 6, 0, 14)
    for x, y in ((376, 216), (578, 246)):
        s.line(x, y, x + 20, y, '#d8d2c2', 4)
        s.line(x + 20, y, x + 20, y - 14, '#d8d2c2', 4)
        s.dot(x, y, '#d8d2c2', 5)
    s.rect(446, 236, 66, 7, '#6b4a2c', INK, 1.5, 2)
    for x in (452, 506):
        s.line(x, 243, x, 269, '#6b4a2c', 5)
    s.line(462, 158, 404, 198, '#fffdf8', 14)
    s.line(462, 158, 404, 198, '#5d6b52', 11)
    s.dot(402, 200, '#f0c8a0', 6)
    s.add(person(FORSOLK, 478, 262, .92, 1, 12))
    s.add(person('oliver', 278, 280, .8, 1), person('alice', 306, 286, .8, 1, 35), cat(656, 282, .55, INK, -1))
    return s


def hops(t, num):
    s = Sheet(700, 304)
    for x, hours, label in ((180, 5, t['five']), (520, 6, t['six'])):
        stops = [0] + turns(hours, 2, 3)
        clock(s, x, 140, 78, hours, stops[-1], 18)
        for k, (a, b) in enumerate(zip(stops, stops[1:], strict=False), 1):
            hop(s, x, 140, 78, hours, a, b, str(k))
        s.text(x, 294, f'{label}: 0, 2, 4, {stops[-1]}', bold=True)
    return s


def doubles(t, num):
    s = Sheet(700, 330)
    for x, hours in ((70, 5), (400, 6)):
        s.text(x + 15, 26, t['hour'], GREY, size=15)
        s.text(x + 215, 26, t['double'], GREY, size=15)
        for h in range(hours):
            y = 56 + 46 * h
            met = sum(2 * g % hours == h for g in range(hours))
            s.dot(x + 15, y, INK, 15, str(h))
            s.arrow(x + 34, y, x + 192, 56 + 46 * (2 * h % hours), BLUE, 2)
            s.dot(x + 215, y, {0: '#b9b3a6', 1: BLUE, 2: ORANGE}[met], 15, str(h))
    s.text(185, 322, t['five'], bold=True)
    s.text(515, 322, t['six'], bold=True)
    return s


def products(t, num):
    s = Sheet(700, 330)
    for x, hours in ((40, 5), (370, 6)):
        w = 38
        s.text(x + 18, 45, '×', GREY, size=18)
        for a in range(hours):
            s.text(x + 60 + a * (w + 4), 45, a, GREY, bold=True)
            s.text(x + 18, 82 + a * (w + 4), a, GREY, bold=True)
            for b in range(hours):
                p = a * b % hours
                fill = (ORANGE, .45) if p == 1 else (BLUE, .4) if p == 0 and a and b else (SAND, 1)
                s.cell(x + 41 + b * (w + 4), 57 + a * (w + 4), w, w, p, *fill, bold=p == 1 or p == 0 and bool(a and b))
        s.text(x + 41 + hours * 21, 20, t['five'] if hours == 5 else t['six'], bold=True)
    return s


def dials(t, num):
    s = Sheet(700, 250)
    for i, hours in enumerate(CLOCKS):
        x, y = 62 + (i % 6) * 115, 58 + (i // 6) * 122
        x += 57 if i > 5 else 0
        ok = is_field(hours)
        s.ring(x, y, 36, colour=ORANGE if ok else '#b9b3a6', width=5 if ok else 2.5, dash='')
        for h in range(hours):
            s.line(*at(x, y, 26, hours, h), *at(x, y, 31, hours, h), INK, 2)
        s.text(x, y + 8, hours, bold=True, size=22)
        s.text(x, y + 60, t['good'] if ok else f'{witness(hours)[0]} · {witness(hours)[1]} = 0', ORANGE if ok else GREY, size=15, bold=ok)
    return s


def seven(t, num):
    s = Sheet(700, 270)
    stops = [0] + turns(7, 3, 5)
    clock(s, 190, 135, 92, 7, None, 18, (1, 6))
    for k, (a, b) in enumerate(zip(stops, stops[1:], strict=False), 1):
        s.arrow(*at(190, 135, 58, 7, a), *at(190, 135, 58, 7, b), BLUE if k < 3 else GREY, 3 if k < 3 else 2)
    for i, h in enumerate(stops[1:]):
        x = 360 + i * 66
        s.cell(x, 90, 52, 44, h, ORANGE if h in (1, 6) else SAND, .4 if h in (1, 6) else 1, bold=h in (1, 6))
        s.text(x + 26, 78, i + 1, GREY, size=15)
    s.text(360, 52, t['after'].format('1, 2, 3, 4, 5'), GREY, at='start', size=15)
    s.text(452, 164, t['less'], size=15)
    s.text(640, 190, t['one'], size=15)
    s.line(650, 174, 650, 140, GREY, 1.5)
    s.text(410, 236, '2 · 3 = 7 − 1', bold=True)
    s.text(610, 236, '5 · 3 = 2 · 7 + 1', bold=True)
    return s


def book(t, num):
    s = Sheet(700, 230)
    for label, y in ((t['digit'], 56), (t['place'], 102), (t['product'], 148)):
        s.text(98, y, label, GREY, at='end', size=15)
    for k, d in enumerate(BOOK, 1):
        x = 112 + (k - 1) * 64
        s.cell(x, 30, 54, 40, d, SAND, 1, bold=True)
        s.text(x + 27, 102, f'× {k}', GREY)
        s.cell(x, 122, 54, 40, k * d, BLUE, .15)
    s.text(300, 206, t['total'], bold=True)
    s.text(590, 206, t['last'], ORANGE, bold=True)
    return s


def ones(t, num):
    s = Sheet(700, 230)
    for h in range(5):
        a, b = at(140, 105, 74, 5, h + .17), at(140, 105, 74, 5, h + .83)
        s.arrow(*a, *b, BLUE, 2)
        s.dot(*at(140, 105, 74, 5, h), ORANGE if h == 0 else INK, 15, str(h))
    s.text(140, 110, '+1', BLUE, bold=True)
    s.text(140, 218, t['back'], size=15)
    for h in range(6):
        x = 310 + h * 62
        s.dot(x, 105, ORANGE if h == 0 else INK, 15, str(h))
        s.arrow(x + 18, 105, x + 44, 105, BLUE, 2)
    s.text(690, 110, '...', at='end', size=18)
    s.text(495, 218, t['frac'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (place, hops, doubles, products, dials, seven, book, ones, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
