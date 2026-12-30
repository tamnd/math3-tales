"""The six pictures of T1 11.7: the box with a number round its lid, the round of ten, the way on, two boxes with a common prime, three speeds and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import RING33

# the part of the number that one sees from the front; the rows go on round the corners
DIGITS = str(3**400)[7:115]

TEXT = {
    'en': dict(
        number='a number with 617 digits', slip='power 65537', letter='letter', letter7='the letter: step 1 and step 21', locked='locked: step 3', table='10 steps are a full round',
        all='everybody', only='only with 61 and 53', open='opened', big='3233, power 17', back='power 2753', common='gcd = 61', boxes='box',
        speed=[('Is it prime?', 'the guard asks', 'quick'), ('Multiply two primes', 'one line of work', 'quick'), ('Find the two again', 'nobody knows a quick way', 'slow')],
        road=[('The price', 'a power is cheap'), ('The window', 'quick questions'), ('The certificate', 'a proof one can check'),
              ('The door', 'three ways to a part'), ('The box', 'large primes by chance'), ('RSA', 'all may lock, one opens')],
        titles=['An iron box. Three rows of small digits run round the edge of its lid. It has a slit, and on its front a slip with the power 65537. Alice and Oliver stand beside it with a letter',
                'Ten places in a circle: 7, 16, 13, 25, 10, 4, 28, 31, 19, 1. The 7 is orange, the 13 is blue',
                'An arrow from 65 to 2790 for everybody, and an arrow from 2790 on to 65 for the owner only',
                'Two boxes with the numbers 3233 and 4087. In the overlap stands 61, outside stand 53 and 67',
                'Three rows: asking for a prime is quick, multiplying is quick, finding the two primes again is slow',
                'Six steps: the price, the window, the certificate, the door, the box, RSA']),
    'vi': dict(
        number='một số dài 617 chữ số', slip='lũy thừa 65537', letter='thư', letter7='lá thư: bước 1 và bước 21', locked='đã khóa: bước 3', table='10 bước là hết một vòng',
        all='ai cũng làm được', only='phải có 61 và 53', open='đã mở', big='3233, số mũ 17', back='số mũ 2753', common='gcd = 61', boxes='hộp',
        speed=[('Có nguyên tố không?', 'bác gác cửa hỏi', 'nhanh'), ('Nhân hai số nguyên tố', 'viết một dòng', 'nhanh'), ('Tìm lại hai số ấy', 'chưa ai biết cách nhanh', 'chậm')],
        road=[('Bảng giá', 'lũy thừa thì rẻ'), ('Ô cửa sổ', 'câu hỏi nhanh'), ('Chứng chỉ', 'chứng minh kiểm được'),
              ('Cánh cửa', 'ba lối tới một ước'), ('Chiếc hộp', 'số nguyên tố lớn, bốc thăm'), ('RSA', 'chỉ một người mở được')],
        titles=['Chiếc hộp sắt. Ba hàng chữ số nhỏ chạy quanh mép nắp. Hộp có khe bỏ thư, và mặt trước dán tờ giấy ghi lũy thừa 65537. Alice và Oliver đứng cạnh, tay cầm thư',
                'Mười chỗ trên vòng tròn: 7, 16, 13, 25, 10, 4, 28, 31, 19, 1. Số 7 màu cam, số 13 màu xanh',
                'Mũi tên từ 65 đến 2790 cho mọi người, và mũi tên từ 2790 đi tiếp về 65 chỉ cho chủ nhân',
                'Hai chiếc hộp mang số 3233 và 4087. Phần chồng lên nhau ghi 61, phần riêng ghi 53 và 67',
                'Ba dòng: hỏi số nguyên tố thì nhanh, nhân thì nhanh, tìm lại hai số nguyên tố thì chậm',
                'Sáu bước: bảng giá, ô cửa sổ, chứng chỉ, cánh cửa, chiếc hộp, RSA']),
}


def box(t, num):
    s = Sheet(700, 310)
    s.rect(150, 262, 400, 14, '#8a5a33', INK, 1.5)
    s.rect(176, 276, 18, 30, '#8a5a33', INK, 1.5)
    s.rect(506, 276, 18, 30, '#8a5a33', INK, 1.5)
    s.rect(220, 130, 260, 132, '#8d949c', INK, 2, 6)
    s.rect(208, 84, 284, 48, '#a9b0b8', INK, 2, 6)
    s.path('M 208 86 L 236 58 L 464 58 L 492 86 Z', '#c3c9cf', INK, 2)
    s.rect(300, 68, 100, 8, INK, INK, 1, 3)
    for i in range(3):
        s.text(350, 99 + 14 * i, DIGITS[36 * i:36 * i + 36], size=12.5, bold=True)
    s.text(506, 74, t['number'], at='start', size=15)
    s.path('M 560 84 Q 548 106 499 108', 'none', GREY, 1.5)
    for x in (236, 464):
        for y in (146, 246):
            s.dot(x, y, '#5d646c', 4)
    s.rect(270, 166, 160, 56, '#f4ecd8', INK, 1.2, 3)
    s.text(350, 200, t['slip'], size=17)
    s.rect(312, 4, 76, 40, '#fff', INK, 1.5, 3)
    s.line(312, 4, 350, 28, INK, 1.2)
    s.line(388, 4, 350, 28, INK, 1.2)
    s.text(404, 30, t['letter'], at='start', size=15)
    s.arrow(350, 46, 350, 67, INK, 2, head=8)
    s.add(kit.person('alice', 92, 306, 1.35))
    s.add(kit.person('oliver', 610, 306, 1.35, look=-1))
    return s


def round10(t, num):
    s = Sheet(700, 340)
    cx, cy, r = 300, 172, 122
    pts = [(cx + r * sin(2 * pi * i / 10), cy - r * cos(2 * pi * i / 10)) for i in range(10)]
    for i in range(10):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % 10]
        d = ((x2 - x1)**2 + (y2 - y1)**2)**.5
        p, q = (x2 - x1) / d * 23, (y2 - y1) / d * 23
        s.arrow(x1 + p, y1 + q, x2 - p, y2 - q, GREY, 2, head=9)
    for (x, y), k in zip(pts, RING33, strict=True):
        colour = {7: ORANGE, 13: BLUE}.get(k, '#fff')
        s.dot(x, y, colour, 21)
        s.ring(x, y, 21, 21, INK, 1.5, dash='')
        s.text(x, y + 7, k, colour=INK if colour == '#fff' else '#fff', size=19, bold=True)
    s.text(cx, cy + 6, t['table'], size=15)
    s.text(338, 44, t['letter7'], at='start', bold=True)
    s.text(446, 142, t['locked'], at='start', bold=True)
    return s


def way(t, num):
    s = Sheet(700, 270)
    for x, k, colour, words in ((90, 65, ORANGE, t['letter']), (350, 2790, BLUE, ''), (610, 65, ORANGE, t['open'])):
        s.rect(x - 60, 90, 120, 72, colour, INK, 1.8, 8, .35)
        s.text(x, 136, k, size=28, bold=True)
        s.text(x, 188, words, size=16)
    s.arrow(156, 126, 284, 126, INK, 3)
    s.arrow(416, 126, 544, 126, INK, 3, dash='7 5')
    s.text(220, 72, t['big'], size=16, bold=True)
    s.text(480, 72, t['back'], size=16, bold=True)
    s.text(220, 228, t['all'], size=16)
    s.text(480, 228, t['only'], size=16)
    s.arrow(220, 208, 220, 140, GREY, 1.5, head=8)
    s.arrow(480, 208, 480, 140, GREY, 1.5, head=8)
    return s


def common(t, num):
    s = Sheet(700, 260)
    s.rect(80, 56, 330, 140, BLUE, INK, 2, 12, .22)
    s.rect(290, 56, 330, 140, ORANGE, INK, 2, 12, .3)
    s.text(185, 40, f"{t['boxes']} 3233", size=18, bold=True)
    s.text(515, 40, f"{t['boxes']} 4087", size=18, bold=True)
    for x, k in ((185, 53), (350, 61), (515, 67)):
        s.text(x, 138, k, size=34, bold=True)
    s.text(350, 236, t['common'], size=19, bold=True)
    s.arrow(350, 216, 350, 156, INK, 1.8, head=9)
    return s


def speeds(t, num):
    s = Sheet(700, 250)
    for i, (a, b, c) in enumerate(t['speed']):
        y = 18 + 76 * i
        slow = i == 2
        s.rect(20, y, 660, 62, ORANGE if slow else BLUE, INK, 1.5, 8, .32 if slow else .18)
        s.text(40, y + 38, a, at='start', size=18, bold=True)
        s.text(300, y + 38, b, at='start', size=16)
        s.text(660, y + 39, c, at='end', size=19, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((box, round10, way, common, speeds, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
