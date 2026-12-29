"""Pictures of A1 8.5: two crates, two crowns of arrows, chairs and guests, scissors, slow arrows and three doors."""
from math import cos, hypot, pi, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SLANT, TWICE, door, go, path

TEXT = {
    'en': dict(sep=',', whose=["the baker's machine", "the tailor's machine"], table='table 2', chairs='chairs: 2', guests=['guests: 2', 'guests: 1'],
               goes='goes in', out='comes out', all='ε = 0', passes='passes', time='time', angle='position', frame='the frame',
               doors=['weak brake', 'double number', 'strong brake'],
               road=[('The equation', 'factor (λ − 2)²'), ('Chairs', 'how often a root occurs'), ('Solve', '(A − λI)v = 0'),
                     ('Guests', 'the free directions'), ('All chairs taken?', 'then diagonalizable')],
               titles=['Two crates with the same label and a station master', 'The arrows of a circle before and after two machines',
                       'A table with two guests and a table with one guest and an empty chair', 'Two eigenvectors that close like scissors',
                       'An arrow that leans over more slowly in each pass', 'Three doors that close in three ways', 'The road from the equation to the guests']),
    'vi': dict(sep=';', whose=['máy của bác thợ bánh', 'máy của ông thợ may'], table='bàn số 2', chairs='ghế: 2', guests=['khách: 2', 'khách: 1'],
               goes='đi vào', out='đi ra', all='ε = 0', passes='lần', time='thời gian', angle='vị trí', frame='khung cửa',
               doors=['hãm yếu', 'trị riêng kép', 'hãm mạnh'],
               road=[('Phương trình', 'có thừa số (λ − 2)²'), ('Ghế', 'nghiệm lặp mấy lần'), ('Giải hệ', '(A − λI)v = 0'),
                     ('Khách', 'số hướng tự do'), ('Đủ khách?', 'thì chéo hóa được')],
               titles=['Hai thùng hàng cùng nhãn và ông trưởng ga', 'Các mũi tên của một đường tròn trước và sau khi qua hai cỗ máy',
                       'Một bàn có hai khách, một bàn có một khách và một ghế trống', 'Hai vector riêng khép lại như lưỡi kéo',
                       'Mũi tên mỗi lần qua máy lại ngả chậm hơn', 'Ba cánh cửa đóng theo ba kiểu', 'Con đường từ phương trình đến số khách']),
}


def crates(t, num):
    s = Sheet(700, 320)
    s.line(10, 285, 690, 285, INK, 2)
    s.add(person(('officer', dict(coat='#26365e', hair='#8d8a86')), 350, 285, 1.35, 1, 20))
    for x in (60, 460):
        s.rect(x, 95, 180, 190, '#d9b98a', INK, 2, r=3)
        for k in range(1, 5):
            s.line(x, 95 + 38 * k, x + 180, 95 + 38 * k, '#a97f47', 1.5)
        for y in (108, 272):
            for k in range(5):
                s.dot(x + 14 + 38 * k, y, INK, 2.5)
        s.rect(x + 62, 122, 56, 9, INK, r=3)
        s.rect(x + 22, 160, 136, 62, '#fffdf7', INK, 1.5, r=3)
        s.text(x + 90, 198, '(λ − 2)² = 0', bold=True, size=20)
    return s


def crowns(t, num):
    s, u = Sheet(700, 380), 62
    for x0, m, words in ((175, TWICE, t['whose'][0]), (525, SLANT, t['whose'][1])):
        for k in range(16):
            v = cos(k * pi / 8), sin(k * pi / 8)
            w = go(m, v)
            s.arrow(x0, 175, x0 + u * w[0], 175 - u * w[1], ORANGE, 2.2, head=9)
        for k in range(16):
            v = cos(k * pi / 8), sin(k * pi / 8)
            s.arrow(x0, 175, x0 + u * v[0], 175 - u * v[1], BLUE, 2.2, head=8)
        s.text(x0, 330, words, bold=True)
    s.arrow(215, 358, 255, 358, BLUE, 3)
    s.text(264, 363, t['goes'], at='start')
    s.arrow(375, 358, 415, 358, ORANGE, 3)
    s.text(424, 363, t['out'], at='start')
    return s


def dinner(t, num):
    s = Sheet(700, 350)
    s.line(10, 270, 690, 270, INK, 2)
    for x, taken, words, count in ((175, 2, t['whose'][0], t['guests'][0]), (525, 1, t['whose'][1], t['guests'][1])):
        for side in (-1, 1):
            cx = x + side * 118
            s.line(cx + side * 20, 130, cx + side * 20, 270, '#8a6a3b', 5)
            s.line(cx - side * 20, 205, cx + side * 20, 205, '#8a6a3b', 6)
            s.line(cx - side * 20, 205, cx - side * 20, 270, '#8a6a3b', 5)
            if side == -1:
                s.arrow(cx - 12, 194, cx + 34, 194, ORANGE, 5, head=14)
                s.text(cx + 11, 178, f'(1{t["sep"]} 0)', bold=True)
            elif taken == 2:
                s.arrow(cx, 200, cx, 134, ORANGE, 5, head=14)
                s.text(cx, 122, f'(0{t["sep"]} 1)', bold=True)
        s.rect(x - 78, 186, 156, 10, '#c9a36b', INK, r=3)
        s.line(x, 196, x, 262, '#8a6a3b', 8)
        s.line(x - 30, 267, x + 30, 267, '#8a6a3b', 6)
        for side in (-1, 1):
            s.ring(x + side * 45, 183, 18, 4, INK, 1.5, dash='')
        s.rect(x - 38, 60, 76, 30, SAND, INK, r=5)
        s.text(x, 80, t['table'], size=15)
        s.text(x, 40, words, bold=True)
        s.text(x - 60, 300, t['chairs'])
        s.text(x + 60, 300, count, bold=True)
    return s


def scissors(t, num):
    s, u = Sheet(700, 260), 125
    for i, e in enumerate((1, .5, .1, 0)):
        x0 = 30 + 170 * i
        s.arrow(x0, 185, x0 + u, 185, BLUE, 4)
        if e:
            s.arrow(x0, 185, x0 + u, 185 - u * e, ORANGE, 4)
            s.text(x0 + u + 4 - (0 if e < 1 else 10), 185 - u * e - 12, f'(1{t["sep"]} {num(e)})', at='middle' if e < 1 else 'end')
        s.text(x0 + u / 2, 215, f'(1{t["sep"]} 0)')
        s.text(x0 + u / 2, 244, f'ε = {num(e)}', bold=True)
    return s


def slow(t, num):
    s, r = Sheet(700, 330), 250
    x0, y0 = 215, 290
    s.line(x0, y0, x0 + 330, y0, GREY, 1.5)
    for k in range(9):
        a, b = path(k)
        n = hypot(a, b)
        x, y = x0 + r * a / n, y0 - r * b / n
        s.arrow(x0, y0, x, y, ORANGE if k else BLUE, 2.8, head=10)
        if k < 5 or k == 8:
            s.text(x0 + (r + 16) * a / n, y0 - (r + 16) * b / n + 5, num(k), bold=True, size=15)
    s.text(x0 + 335, y0 + 5, f'(1{t["sep"]} 0)', at='start')
    return s


def doors(t, num):
    s = Sheet(700, 340)
    q = s.plane(70, 230, 46, xs=(0, 11), ys=(0, 1), unit_y=170, names=(t['time'], t['angle']), numbers=False, grid=False)
    s.line(*q(0, 0), *q(0, -.45), GREY, 1.5)
    for c, colour in ((.4, BLUE), (5, GREY), (2, ORANGE)):
        s.curve([q(k / 10, door(c, k / 10, 1e-2)) for k in range(109)], colour, 3 if c == 2 else 2.2)
    s.text(58, q(0, 1)[1] + 5, '1', GREY, at='end')
    s.text(58, q(0, 0)[1] + 5, '0', GREY, at='end')
    x, y = q(5.8, .3)
    s.text(x, y - 14, t['doors'][2], GREY, at='start', bold=True)
    s.text(*q(4.35, -.42), t['doors'][0], BLUE, at='start', bold=True)
    s.text(q(1.0, 1)[0], q(1, 1)[1], t['doors'][1], ORANGE, at='start', bold=True)
    s.line(q(1.75, .97)[0], q(1, .97)[1], *q(1.32, .66), GREY, 1)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = crates, crowns, dinner, scissors, slow, doors, road
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
