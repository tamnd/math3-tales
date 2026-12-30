"""The seven pictures of A1 1.7: the sofa, the cat of 64 numbers, three lists, an angle, the diagonals, two units, the way."""
from math import cos, radians, sin

import kit
from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import GRAMS, KILOS, MONDAY, SIZES, TUESDAY, WEDNESDAY, WEEK, angle, lean, size

WALL, RED, YELLOW, WHITE = '#e9e2ee', '#c0392b', '#e0b400', '#ffffff'
CAT = ('90999909', '90000009', '90000009', '90700709', '90000009', '90055009', '99000099', '44444444')
TEXT = {
    'en': dict(
        c=',', d='.', sheet=['1. 138', '2. 34', '3. 4', '4. 1', '5. 26'], more='up to 100', rows=['row 1', 'row 2'], key='0 is black and 9 is white', days=['Monday', 'Tuesday', 'Wednesday', 'together'],
        goods=['apples', 'loaves', 'cheeses', 'milk'], edge='edge', diagonal='diagonal', dims='dimensions', unit=['weight in grams', 'weight in kilograms'], far='distance from the apple', fruit=['another apple', 'lemon'],
        road=[('A list', 'n numbers in order'), ('Old rules', 'place by place'), ('Length, angle', 'without a picture'), ('Units', 'what is near?'), ('A hyperplane', 'one equation')],
        titles=['Oliver looks behind the sofa, where the cat sits, and Alice and the professor stand at the fire with a long sheet of numbers', 'The face of a cat in 8 rows of 8 dots, each with a number from 0 to 9, and the first two rows as a list',
                'The lists (4, 1, 2, 3), (6, 0, 1, 2) and (3, 2, 2, 5) are added to (13, 3, 5, 10)', 'Two arrows for Monday and Wednesday with an angle of 22 degrees', 'The angle between the diagonal and one edge is 45, 55, 60 and 84 degrees in 2, 3, 4 and 100 dimensions',
                'Distances from the apple: with grams 70 to another apple and 61 to a lemon, with kilograms 5 and 61', 'Five steps: a list, the old rules, length and angle, units, a hyperplane']),
    'vi': dict(
        c=';', d=',', sheet=['1. 138', '2. 34', '3. 4', '4. 1', '5. 26'], more='đến số 100', rows=['hàng 1', 'hàng 2'], key='0 là đen, 9 là trắng', days=['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'cộng lại'],
        goods=['táo', 'bánh mì', 'pho mát', 'sữa'], edge='cạnh', diagonal='đường chéo', dims='chiều', unit=['khối lượng tính bằng gam', 'khối lượng tính bằng kilôgam'], far='khoảng cách đến quả táo', fruit=['quả táo khác', 'chanh vàng'],
        road=[('Bộ số', 'n số theo thứ tự'), ('Quy tắc cũ', 'tính theo từng chỗ'), ('Độ dài, góc', 'không cần hình vẽ'), ('Đơn vị đo', 'thế nào là gần?'), ('Siêu phẳng', 'một phương trình')],
        titles=['Oliver tìm sau ghế sô pha, nơi có con mèo, còn Alice và giáo sư đứng bên lò sưởi với tờ giấy dài đầy số', 'Mặt con mèo gồm 8 hàng, mỗi hàng 8 chấm, mỗi chấm một số từ 0 đến 9, và hai hàng đầu viết thành bộ số',
                'Cộng ba bộ số (4; 1; 2; 3), (6; 0; 1; 2) và (3; 2; 2; 5) được (13; 3; 5; 10)', 'Hai mũi tên cho thứ Hai và thứ Tư, góc giữa chúng là 22 độ', 'Góc giữa đường chéo và một cạnh là 45, 55, 60 và 84 độ khi có 2, 3, 4 và 100 chiều',
                'Khoảng cách đến quả táo: theo gam là 70 với quả táo khác và 61 với quả chanh vàng, theo kilôgam là 5 và 61', 'Năm bước: bộ số, quy tắc cũ, độ dài và góc, đơn vị đo, siêu phẳng']),
}


def sofa(t, num):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, WALL)
    s.rect(0, 318, 700, 82, '#c9a26b')
    s.add(kit.cat(80, 322, .95, INK, 1))
    s.add('<clipPath id="behind"><rect x="80" y="40" width="300" height="178"/></clipPath>', f'<g clip-path="url(#behind)">{kit.person("oliver", 205, 262, 1.05, -1, -10)}</g>')
    s.rect(104, 206, 236, 120, '#a8492e', INK, 2, 14)
    s.rect(96, 270, 252, 66, '#bb5a3c', INK, 2, 10)
    for x in (84, 334):
        s.rect(x, 240, 28, 100, '#a8492e', INK, 2, 10)
    s.rect(100, 340, 10, 14, INK)
    s.rect(334, 340, 10, 14, INK)
    # the fire
    s.rect(560, 180, 122, 150, '#b9a58c', INK, 2)
    s.rect(548, 166, 146, 16, '#9a7b4f', INK, 2)
    s.rect(582, 216, 78, 114, '#33302b', INK, 2)
    s.path('M596 330Q590 288 612 262Q616 286 626 280Q632 256 624 238Q656 268 648 330Z', ORANGE)
    s.path('M608 330Q606 306 620 290Q636 306 634 330Z', '#f5c542')
    s.ring(621, 116, 36, 40, '#9a7b4f', 7, '')
    s.add('<ellipse cx="621" cy="116" rx="32" ry="36" fill="#dfeef7"/>', '<clipPath id="mirror"><ellipse cx="621" cy="116" rx="32" ry="36"/></clipPath>', f'<g clip-path="url(#mirror)">{kit.person("oliver", 621, 202, .85, -1, 10)}</g>')
    s.add(kit.person('alice', 408, 372, 1, 1, 22), kit.person('abel', 558, 372, 1, -1, 15))
    s.rect(442, 246, 86, 156, '#fffdf6', INK, 1.5)
    for i, words in enumerate(t['sheet']):
        s.text(454, 268 + 22 * i, words, at='start', size=14)
    s.text(485, 388, t['more'], size=14)
    return s


def cat(t, num):
    s, k, x0, y0 = Sheet(700, 350), 38, 30, 18
    for i, row in enumerate(CAT):
        for j, v in enumerate(row):
            g = round(34 + int(v) / 9 * 221)
            s.cell(x0 + k * j, y0 + k * i, k, k, v, f'#{g:02x}{g:02x}{g:02x}', 1, colour=WHITE if int(v) < 5 else INK)
    # the first two rows, one after the other
    for i in range(2):
        y = 70 + 96 * i
        s.text(374, y - 12, t['rows'][i], at='start', bold=True, size=15)
        for j, v in enumerate(CAT[i]):
            s.cell(374 + 34 * j, y, 34, 34, v, SAND, 1)
    s.text(374 + 4 * 34, 246, '⋮', size=28, bold=True)
    s.text(374, 300, t['key'], at='start', size=15)
    return s


def lists(t, num):
    s = Sheet(700, 290)
    w, h, x0 = 92, 40, 200
    for j, word in enumerate(t['goods']):
        s.text(x0 + w * j + w / 2, 26, word, bold=True, size=15)
    for i, (day, word) in enumerate(zip((MONDAY, TUESDAY, WEDNESDAY, WEEK), t['days'], strict=True)):
        y = 40 + 54 * i + (18 if i == 3 else 0)
        s.text(x0 - 34, y + 26, word, BLUE if i < 3 else ORANGE, at='end', bold=True)
        if i in (1, 2):
            s.text(x0 - 16, y + 27, '+', size=20, bold=True)
        for j, v in enumerate(day):
            s.cell(x0 + w * j, y, w, h, v, SAND if i < 3 else '#f6d9bd', 1, bold=i == 3)
    s.line(x0 - 26, 40 + 54 * 3 + 2, x0 + 4 * w, 40 + 54 * 3 + 2, INK, 2)
    return s


def two(t, num):
    s, k, x, y = Sheet(700, 260), 74, 60, 220
    a = angle(MONDAY, WEDNESDAY)
    long, short = size(WEDNESDAY), size(MONDAY)
    p = (x + k * long, y)
    q = (x + k * short * cos(radians(a)), y - k * short * sin(radians(a)))
    s.arrow(x, y, *p, ORANGE, 5, head=16)
    s.arrow(x, y, *q, BLUE, 5, head=16)
    s.arc(x, y, 120, 0, a, INK, 2)
    s.dot(x, y, INK, 6)
    s.text(x + 134, y - 18, f'{round(a)}°', at='start', bold=True, size=18)

    def pair(v):
        return '(' + (t['c'] + ' ').join(map(str, v)) + ')'
    s.text(q[0] - 10, q[1] - 14, f"{t['days'][0]} {pair(MONDAY)}", BLUE, at='middle', bold=True)
    s.text(p[0], y - 20, f"{t['days'][2]} {pair(WEDNESDAY)}", ORANGE, at='middle', bold=True)
    return s


def diagonals(t, num):
    s = Sheet(700, 240)
    for i, n in enumerate(SIZES):
        x, y, a = 34 + 170 * i, 180, lean(n)
        s.arrow(x, y, x + 60, y, BLUE, 4, head=13)
        long = 60 * n**.5 if n < 100 else 132
        end = x + long * cos(radians(a)), y - long * sin(radians(a))
        if n < 100:
            s.arrow(x, y, *end, ORANGE, 4, head=13)
        else:
            s.line(x, y, x + 100 * cos(radians(a)), y - 100 * sin(radians(a)), ORANGE, 4)
            s.arrow(x + 106 * cos(radians(a)), y - 106 * sin(radians(a)), *end, ORANGE, 4, head=13)
        s.text(end[0] + 12, end[1] + 8, f'{n**.5:.2g}'.replace('.', t['d']), ORANGE, at='start', bold=True)
        s.arc(x, y, 34, 0, a, INK, 1.6)
        s.text(x + 42, y - 22, f'{round(a)}°', at='start', bold=True, size=18)
        s.text(x + 56, 212, f"{n} {t['dims']}", bold=True, size=15)
    s.line(210, 24, 240, 24, BLUE, 4)
    s.text(248, 29, t['edge'], BLUE, at='start', size=15)
    s.line(370, 24, 400, 24, ORANGE, 4)
    s.text(408, 29, t['diagonal'], ORANGE, at='start', size=15)
    return s


def units(t, num):
    s, k, x0 = Sheet(700, 290), 6.2, 170
    s.text(x0, 28, t['far'], at='start', bold=True)
    for i, (word, values) in enumerate(zip(t['unit'], (GRAMS, KILOS), strict=True)):
        y = 50 + 120 * i
        s.text(x0, y + 14, word, at='start', size=15)
        s.line(x0, y + 22, x0, y + 92, INK, 2)
        for j, v in enumerate(values):
            s.rect(x0, y + 28 + 30 * j, k * v, 24, RED if j == 0 else YELLOW)
            s.text(x0 - 12, y + 46 + 30 * j, t['fruit'][j], at='end', size=15)
            s.text(x0 + k * v + 10, y + 46 + 30 * j, round(v), at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (sofa, cat, lists, two, diagonals, units, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
