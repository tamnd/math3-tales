"""The six pictures of T1 11.5: the parcel, two walks, the room without a way out, three walks of 576 steps, the family of 10007 and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import TREE, WALK7, WALK9, walk

TEXT = {
    'en': dict(
        almost='Almost?', table='table with {} places', times='times {}', inside='multiples of 3', outside='the other places', stay='no number leads out', enter='only inwards',
        half='half', third='third', steps='steps', rounds={2: 'returns every 144 steps', 3: 'returns every 48 steps', 5: 'returns after 576 steps'},
        take='times {}', big='10,007',
        road=[('Almost?', 'the factory asks'), ('Walk', 'visit all places'), ('The trap', 'a divisor locks it in'),
              ('Three looks', 'end, half, third'), ('The letter', 'one step, a few primes'), ('Its own letter', 'one below a power of 2')],
        titles=['An open parcel with straw and the number 577 with its badge. On the lid stands the word Almost',
                'Two dials. On the dial with 7 places the walk 1, 3, 2, 6, 4, 5, 1. On the dial with 9 places the walk 1, 2, 4, 8, 7, 5, 1, and 3 and 6 are left out',
                'Two rooms. On the left 1, 2, 4, 5, 7, 8, on the right 0, 3, 6. An arrow leads from the left to the right, none leads back',
                'Three lines of 576 steps with dots for the returns to 1: step 2 every 144, step 3 every 48, step 5 at the end only',
                'A family tree: 10007 above 2 and 5003, 5003 above 2, 41 and 61, 41 above 2 and 5, 61 above 2, 3 and 5',
                'Six steps: Almost, walk, the trap, three looks, the letter, its own letter']),
    'vi': dict(
        almost='Gần chắc?', table='bàn {} chỗ', times='nhân {}', inside='bội của 3', outside='các chỗ khác', stay='nhân số nào cũng không ra', enter='chỉ mở vào trong',
        half='nửa đường', third='một phần ba', steps='bước', rounds={2: 'cứ 144 bước lại về 1', 3: 'cứ 48 bước lại về 1', 5: 'sau 576 bước mới về 1'},
        take='nhân {}', big='10 007',
        road=[('Gần chắc?', 'xưởng khóa hỏi'), ('Chuyến đi', 'ghé đủ mọi chỗ'), ('Cái bẫy', 'ước nhốt chuyến đi lại'),
              ('Ba lần nhìn', 'cuối, nửa, một phần ba'), ('Lá thư', 'một bước, vài thừa số'), ('Lá thư riêng', 'lũy thừa của 2 bớt 1')],
        titles=['Bưu kiện mở nắp, trong có rơm và số 577 còn huy hiệu. Trên nắp ghi hai chữ Gần chắc',
                'Hai mặt bàn. Bàn 7 chỗ có chuyến đi 1, 3, 2, 6, 4, 5, 1. Bàn 9 chỗ có chuyến đi 1, 2, 4, 8, 7, 5, 1, bỏ sót 3 và 6',
                'Hai căn phòng. Bên trái là 1, 2, 4, 5, 7, 8, bên phải là 0, 3, 6. Có mũi tên từ trái sang phải, không có mũi tên quay về',
                'Ba đường dài 576 bước, mỗi chấm là một lần về 1: bước 2 cứ 144, bước 3 cứ 48, bước 5 chỉ ở cuối',
                'Cây gia đình: 10007 ở trên 2 và 5003, 5003 ở trên 2, 41 và 61, 41 ở trên 2 và 5, 61 ở trên 2, 3 và 5',
                'Sáu bước: gần chắc, chuyến đi, cái bẫy, ba lần nhìn, lá thư, lá thư riêng']),
}


def seat(cx, cy, r, i, n):
    return cx + r * sin(2 * pi * i / n), cy - r * cos(2 * pi * i / n)


def parcel(t, num):
    s = Sheet(700, 300)
    s.poly([(230, 150), (260, 62), (520, 62), (490, 150)], fill='#d9bd8c', stroke='#8a6a3a', width=2)
    s.text(375, 116, t['almost'], '#b3261e', size=30, italic=True)
    s.rect(230, 150, 260, 126, '#caa86f', '#8a6a3a', 2)
    for i in range(26):
        x = 236 + i * 9.6
        s.line(x, 160, x + (14 if i % 2 else -10), 136 + i % 3 * 5, '#d8b440', 2.4)
    s.rect(296, 104 + 60, 128, 64, '#fff', INK, 2, 8)
    s.text(360, 206, 577, size=30, bold=True)
    s.dot(424, 166, ORANGE, 13)
    s.add('<path d="M417 166l5 6 9-12" fill="none" stroke="#fff" stroke-width="3"/>')
    s.add(kit.person('oliver', 120, 276, 1.35))
    s.add(kit.person('alice', 588, 276, 1.35, look=-1))
    return s


def dials(t, num):
    s = Sheet(700, 344)
    for cx, n, a, line in ((178, 7, 3, WALK7), (522, 9, 2, WALK9)):
        cy, r = 188, 112
        s.dot(cx, cy, PALE, r)
        s.ring(cx, cy, r, r, INK, 1.5, dash='')
        s.text(cx, 28, t['table'].format(n), bold=True)
        s.text(cx, 52, t['times'].format(a), size=15)
        seen = [1] + line
        for u, v in zip(seen, seen[1:], strict=False):
            x1, y1 = seat(cx, cy, r, u, n)
            x2, y2 = seat(cx, cy, r, v, n)
            d = ((x2 - x1)**2 + (y2 - y1)**2)**.5
            p, q = (x2 - x1) / d * 20, (y2 - y1) / d * 20
            s.arrow(x1 + p, y1 + q, x2 - p, y2 - q, BLUE, 2.2, head=9)
        for i in range(n):
            x, y = seat(cx, cy, r, i, n)
            missed = i and i not in line
            s.dot(x, y, ORANGE if missed else '#fff' if i else '#d5d5d5', 17)
            s.ring(x, y, 17, 17, INK, 1.5, dash='')
            s.text(x, y + 6, i, colour='#fff' if missed else INK, size=17, bold=True)
    return s


def room(t, num):
    s = Sheet(700, 290)
    s.rect(24, 48, 320, 190, BLUE, INK, 2, 8, .14)
    s.rect(410, 48, 266, 190, ORANGE, INK, 2, 8, .25)
    s.text(184, 32, t['outside'], bold=True)
    s.text(543, 32, t['inside'], bold=True)
    for i, k in enumerate((1, 2, 4, 5, 7, 8)):
        x, y = 90 + i % 3 * 88, 104 + i // 3 * 78
        s.dot(x, y, '#fff', 24)
        s.ring(x, y, 24, 24, INK, 1.5, dash='')
        s.text(x, y + 7, k, size=21, bold=True)
    for x, y, k in ((543, 90, 0), (478, 172, 3), (608, 172, 6)):
        s.dot(x, y, '#fff', 24)
        s.ring(x, y, 24, 24, INK, 1.5, dash='')
        s.text(x, y + 7, k, size=21, bold=True)
    s.arrow(506, 162, 580, 162, ORANGE, 2.4)
    s.arrow(580, 182, 506, 182, ORANGE, 2.4)
    s.text(543, 151, t['times'].format(2), size=14)
    s.arrow(488, 148, 522, 112, ORANGE, 2.4)
    s.text(496, 126, t['times'].format(3), at='end', size=14)
    s.text(543, 224, t['stay'], size=15)
    s.rect(338, 112, 78, 62, '#fff')
    s.arrow(330, 143, 424, 143, INK, 3.4)
    s.text(377, 266, t['enter'], size=15)
    return s


def looks(t, num):
    s = Sheet(700, 330)
    x0, w = 40, 620
    for e, words in ((192, t['third']), (288, t['half'])):
        x = x0 + w * e / 576
        s.line(x, 48, x, 292, ORANGE, 2, dash='6 5')
        s.text(x + (12 if e == 288 else -12), 22, words, bold=True)
        s.text(x, 41, e, size=15)
        s.text(x, 316, e, size=15)
    for i, a in enumerate((2, 3, 5)):
        y = 104 + 76 * i
        k = len(walk(a, 577))
        s.line(x0, y, x0 + w, y, INK, 2)
        for j in range(576 // k + 1):
            hit = j * k in (192, 288)
            s.dot(x0 + w * j * k / 576, y, ORANGE if hit else BLUE, 9 if hit else 6)
        words = f"{t['times'].format(a)}: {t['rounds'][a]}"
        s.text(x0 + w * 288 / 576 + 14, y - 18, words, at='start', size=15)
    s.text(x0, 316, 0, size=15)
    s.text(x0 + w, 316, 576, size=15)
    return s


def family(t, num):
    s = Sheet(700, 380)
    spots = {}

    def node(n, x, y, key=None):
        big = n in TREE and n > 5
        w = 74 if big else 40
        s.rect(x - w / 2, y - 20, w, 40, BLUE if big else SAND, INK, 1.5, 6, .3 if big else 1)
        s.text(x, y + 7, t['big'] if n > 9999 else n, size=19, bold=True)
        if n in TREE:
            s.text(x + w / 2 + 6, y - 4 if big else y + 6, t['take'].format(TREE[n][0]), at='start', size=14)
        spots[key or n] = (x, y)

    def link(a, b):
        (x1, y1), (x2, y2) = spots[a], spots[b]
        s.line(x1, y1 + 20, x2, y2 - 20, GREY, 1.6)

    node(10007, 330, 34)
    node(2, 160, 118, 'a')
    node(5003, 400, 118)
    node(2, 120, 206, 'b')
    node(41, 290, 206)
    node(61, 540, 206)
    node(2, 220, 290, 'c')
    node(5, 330, 290, 'd')
    node(2, 430, 290, 'e')
    node(3, 505, 290, 'f')
    node(5, 615, 290, 'g')
    node(2, 330, 356, 'h')
    node(2, 505, 356, 'i')
    node(2, 615, 356, 'j')
    for a, b in ((10007, 'a'), (10007, 5003), (5003, 'b'), (5003, 41), (5003, 61), (41, 'c'), (41, 'd'), (61, 'e'), (61, 'f'), (61, 'g'), ('d', 'h'), ('f', 'i'), ('g', 'j')):
        link(a, b)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((parcel, dials, room, looks, family, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
