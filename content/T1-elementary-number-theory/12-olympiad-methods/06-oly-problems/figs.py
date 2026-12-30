"""The eight pictures of T1 12.6: the room of the ropes, the dial of 7, the lasso, three slices, the neighbours of 23, the two sides, the map and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import HALF, MAP, SIXTH, START, THIRD, WAYS

TEXT = {
    'en': dict(
        never='6 is never reached', tail='tail: 2 steps', loop=['the loop:', '100 steps'], step='step', same=['step 103 =', 'step 3'], sum='4 + 5 + 6 = 15 = 2 · 7 + 1', whole='one whole cake', dial='on the dial of 7', two='one two', three='three twos',
        left='1 + m', right='m² − 8', ways=['return', 'depth', 'stair', 'new face', 'wheel', 'factors'],
        road=[('The first question', 'where is the unknown?'), ('When is it back?', '2, 4, 1: never 6'), ('A tail and a loop', '3 + 103 = 106'), ('A half on a dial', '4 + 5 + 6 stops at 1'), ('A square less one', '22 · 24 = 16 · 33'), ('All twelve', 'six with one, six with two')],
        titles=['An old woman with a scarf, twelve ropes with locks, a boy who holds a toothed wheel to a bag, and a cat in front of it',
                'A dial with the places 0 to 6. Arrows go from 2 to 4, from 4 to 1 and from 1 to 2. The place 6 is empty',
                'A path with two single steps, 978 and 484, that runs into a large loop at 352',
                'A cake cut into a half, a third and a sixth, and beside it the numbers 4, 5 and 6 as steps on a line with marks at 7 and 14',
                'The number 22 as 2 times 11 and the number 24 as 2 times 2 times 2 times 3, with 23 between them',
                'Pairs of bars for m = 1, 3 and 5: 2 and minus 7, 4 and 1, 6 and 17',
                'A table with twelve rows for the years and six columns for the tools. Six rows have two marks',
                'Six steps from the first question to all twelve ropes']),
    'vi': dict(
        never='không bao giờ đến 6', tail='đuôi: 2 bước', loop=['cái vòng:', '100 bước'], step='bước', same=['bước 103 =', 'bước 3'], sum='4 + 5 + 6 = 15 = 2 · 7 + 1', whole='tròn một cái bánh', dial='trên mặt số 7', two='một thừa số 2', three='ba thừa số 2',
        left='1 + m', right='m² − 8', ways=['quay về', 'độ sâu', 'cầu thang', 'mặt mới', 'bánh xe', 'thừa số'],
        road=[('Câu hỏi đầu tiên', 'số chưa biết ở đâu?'), ('Khi nào quay về?', '2, 4, 1: không có 6'), ('Cái đuôi và cái vòng', '3 + 103 = 106'), ('Một nửa trên mặt số', '4 + 5 + 6 dừng ở 1'), ('Bình phương bớt một', '22 · 24 = 16 · 33'), ('Đủ cả mười hai', 'sáu câu một, sáu câu hai')],
        titles=['Bà cụ trùm khăn, mười hai sợi dây có khóa, cậu bé áp bánh xe răng vào cái túi, trước túi là con mèo',
                'Mặt số có các chỗ từ 0 đến 6. Mũi tên đi từ 2 sang 4, từ 4 sang 1, từ 1 sang 2. Chỗ số 6 bỏ trống',
                'Con đường có hai bước lẻ, 978 và 484, rồi đi vào một vòng lớn ở số 352',
                'Cái bánh cắt thành một nửa, một phần ba và một phần sáu, bên cạnh là các số 4, 5, 6 thành từng bước trên đường thẳng có vạch 7 và 14',
                'Số 22 bằng 2 nhân 11 và số 24 bằng 2 nhân 2 nhân 2 nhân 3, giữa chúng là 23',
                'Các cặp cột cho m = 1, 3 và 5: 2 và âm 7, 4 và 1, 6 và 17',
                'Bảng mười hai hàng theo năm và sáu cột theo dụng cụ. Sáu hàng có hai dấu',
                'Sáu bước từ câu hỏi đầu tiên đến đủ mười hai sợi dây']),
}
BRASS, SCARF = '#d9a93f', '#7c4a78'


def gear(s, x, y, r, n=7):
    pts = []
    for k in range(n):
        for a, q in ((-.22, r), (-.12, r * 1.24), (.12, r * 1.24), (.22, r)):
            w = 2 * pi * (k + a) / n
            pts.append((x + q * sin(w), y - q * cos(w)))
    s.poly(pts, fill=BRASS, stroke=INK, width=1.5)
    s.dot(x, y, INK, 4)


def room(t, num):
    s, floor = Sheet(700, 300), 274
    s.rect(0, floor, 700, 18, '#c9a36f')
    s.poly([(0, 0), (700, 0), (700, 14), (0, 14)], fill='#a97b4b')
    for i in range(12):
        x = 236 + 40 * i
        s.line(x, 14, x, 106, '#b08a5b', 4)
        s.path(f'M{x - 6} 72V64a6 6 0 0 1 12 0V72', 'none', INK, 2)
        s.rect(x - 9, 71, 18, 15, BRASS, INK, 1.2, r=2)
        s.dot(x, 78, INK, 2)
    s.add(kit.person(('nell', dict(h=126, coat='#5d7391', hair='#c9c5bb')), 96, floor, 1.4, 1, -14))
    # the scarf lies over the hair and is knotted under the chin
    hx, hy = 96, floor - 109 * 1.4
    s.path(f'M{hx + 12} {hy - 21}C{hx - 8} {hy - 33} {hx - 31} {hy - 20} {hx - 27} {hy + 6}C{hx - 26} {hy + 18} {hx - 16} {hy + 28} {hx - 1} {hy + 28}C{hx - 10} {hy + 14} {hx - 8} {hy - 8} {hx + 12} {hy - 21}Z', SCARF, INK, 1.2)
    s.add(kit.person('oliver', 330, floor, 1.35, 1, 4))
    gear(s, 398, 184, 25)
    s.path('M438 274C420 236 436 190 456 172L446 156H512L502 172C526 192 538 238 520 274Z', '#8a5a2b', INK, 1.5)
    s.line(454, 172, 504, 172, INK, 3)
    s.add(kit.cat(596, 272, 1.25, look=-1))
    return s


def dial(t, num):
    s, cx, cy, r = Sheet(700, 290), 250, 146, 104

    def at(v, q):
        return cx + q * sin(2 * pi * v / 7), cy - q * cos(2 * pi * v / 7)
    s.ring(cx, cy, r, r, GREY, 2, dash='')
    for a, b in ((2, 4), (4, 1), (1, 2)):
        (x, y), (u, v) = at(a, r), at(b, r)
        d = ((u - x)**2 + (v - y)**2)**.5
        k = 25 / d
        s.arrow(x + (u - x) * k, y + (v - y) * k, u - (u - x) * k, v - (v - y) * k, ORANGE, 3)
    for v in range(7):
        x, y = at(v, r)
        good = v in (1, 2, 4)
        s.dot(x, y, INK if good else GREY, 21)
        s.dot(x, y, '#f4c9a4' if good else '#fff', 19.5)
        s.text(x, y + 6, v, INK if good else GREY, bold=good, size=19)
    x, y = at(6, r)
    s.ring(x, y, 28, 28, INK, 2)
    s.text(430, 74, '2 · 2 = 4', at='start', size=18)
    s.text(430, 106, '2 · 4 = 8 = 7 + 1', at='start', size=18)
    s.text(430, 138, '2 · 1 = 2', at='start', size=18)
    s.text(430, 196, t['never'], INK, at='start', size=17, bold=True)
    return s


def lasso(t, num):
    s, cx, cy, r = Sheet(700, 300), 440, 150, 112
    pts = [(60, 236), (184, 194)]
    a0 = -2.62

    def at(a):
        return cx + 1.45 * r * cos(a), cy - r * sin(a)
    beads = [at(a0 + .5 * i) for i in range(4)]
    s.path(''.join(f'{"M" if i == 0 else "L"}{at(2 * pi * i / 90)[0]:.1f} {at(2 * pi * i / 90)[1]:.1f}' for i in range(91)), 'none', '#b08a5b', 5)
    ends = pts + beads[:1]
    for (x, y), (u, v) in zip(ends[:2], ends[1:], strict=True):
        s.line(x, y, u, v, '#b08a5b', 5)
        s.arrow(x + (u - x) * .4, y + (v - y) * .4, x + (u - x) * .62, y + (v - y) * .62, INK, 2.5)
    for a in (-1.87, -1.37, .3, 1.6, 2.7):
        (x, y), (u, v) = at(a - .04), at(a + .04)
        s.arrow(x, y, u, v, INK, 2.5)
    for i, (x, y) in enumerate(pts + beads):
        home = i == 2
        s.rect(x - 25, y - 15, 50, 30, '#f4c9a4' if home else '#fff', ORANGE if home else INK, 2.5 if home else 1.5, r=8)
        s.text(x, y + 6, START[i], bold=home, size=17)
    s.text(60, 212, f"{t['step']} 1", size=15)
    s.text(184, 170, f"{t['step']} 2", size=15)
    s.text(118, 276, t['tail'], size=17, bold=True)
    for k, words in enumerate(t['loop']):
        s.text(cx + 34, cy - 34 + 22 * k, words, size=18, bold=True)
    for k, words in enumerate(t['same']):
        s.text(beads[0][0] + 32, beads[0][1] - 26 + 20 * k, words, ORANGE, at='start', size=15, bold=True)
    return s


def slices(t, num):
    s, cx, cy, r = Sheet(700, 262), 134, 118, 92
    parts, a = ((1 / 2, '½', HALF, '#a9c8ea'), (1 / 3, '⅓', THIRD, '#f2b27a'), (1 / 6, '⅙', SIXTH, '#f3e6c4')), -pi / 2
    for size, name, _, colour in parts:
        b = a + 2 * pi * size
        x1, y1, x2, y2, m = cx + r * cos(a), cy + r * sin(a), cx + r * cos(b), cy + r * sin(b), (a + b) / 2
        s.path(f'M{cx} {cy}L{x1:.1f} {y1:.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}Z', colour, INK, 2)
        s.text(cx + r * .58 * cos(m), cy + r * .58 * sin(m) + 9, name, size=28)
        a = b
    s.text(cx, 244, t['whole'], size=16, bold=True)
    x0, u, y, v = 280, 26, 120, 0
    for _, name, step, colour in parts:
        s.rect(x0 + v * u, y - 40, step * u, 40, colour, INK, 1.5)
        s.text(x0 + (v + step / 2) * u, y - 13, step, size=20, bold=True)
        s.text(x0 + (v + step / 2) * u, y - 50, name, size=22)
        v += step
    s.line(x0, y, x0 + 15 * u, y, INK, 2)
    for k in range(16):
        turn = k % 7 == 0
        s.line(x0 + k * u, y, x0 + k * u, y + (12 if turn else 6), INK, 3 if turn else 1.2)
        s.text(x0 + k * u, y + 32, k % 7, INK if turn or k == 15 else GREY, size=18 if turn or k == 15 else 14, bold=turn or k == 15)
    s.ring(x0 + 15 * u, y + 26, 14, 16, ORANGE, 2.5, dash='')
    s.text(x0 + 7.5 * u, 190, t['sum'], size=18, bold=True)
    s.text(x0 + 7.5 * u, 244, t['dial'], size=16)
    return s


def neighbours(t, num):
    s, y = Sheet(700, 210), 26
    for x, value, parts, words in ((60, 22, (2, 11), t['two']), (430, 24, (2, 2, 2, 3), t['three'])):
        wide = 200
        s.cell(x, y, wide, 44, value, BLUE, .14, bold=True)
        w = wide / len(parts)
        for i, q in enumerate(parts):
            s.arrow(x + w * (i + .5), y + 48, x + w * (i + .5), y + 78, GREY, 1.8, head=8)
            s.cell(x + w * i + 4, y + 82, w - 8, 44, q, ORANGE if q == 2 else GREY, .55 if q == 2 else .12, bold=q == 2)
        s.text(x + wide / 2, y + 158, words, size=17, bold=True)
    s.cell(312, y, 66, 44, '23', PALE, 1, GREY)
    s.text(286, y + 29, '<', GREY, size=22)
    s.text(404, y + 29, '<', GREY, size=22)
    return s


def sides(t, num):
    s, y, u = Sheet(700, 292), 180, 9
    for i, m in enumerate((1, 3, 5)):
        x = 60 + i * 172
        a, b = 1 + m, m * m - 8
        s.rect(x, y - a * u, 46, a * u, BLUE, INK, 1.2, opacity=.55)
        s.text(x + 23, y - a * u - 8, a, bold=True, size=17)
        s.rect(x + 56, y - max(b, 0) * u, 46, abs(b) * u, ORANGE, INK, 1.2, opacity=.7)
        s.text(x + 79, y - b * u - 8 if b > 0 else y - b * u + 20, str(b).replace('-', '−'), bold=True, size=17)
        s.text(x + 51, 282, f'm = {m}', size=18, bold=m == 3)
    s.line(40, y, 530, y, INK, 2)
    for k, (colour, op, words) in enumerate(((BLUE, .55, t['left']), (ORANGE, .7, t['right']))):
        s.rect(568, 40 + 40 * k, 26, 22, colour, INK, 1, r=3, opacity=op)
        s.text(604, 57 + 40 * k, words, at='start', size=17)
    return s


def chart(t, num):
    s, x0, y0, w, h = Sheet(700, 424), 96, 44, 98, 30
    for j, words in enumerate(t['ways']):
        s.text(x0 + w * (j + .5), 28, words, size=17, bold=True)
    for i, (year, ways) in enumerate(MAP.items()):
        y = y0 + i * h
        double = len(ways) == 2
        s.text(82, y + 21, year, at='end', size=17, bold=double)
        for j, way in enumerate(WAYS):
            on = way in ways
            s.rect(x0 + j * w, y, w - 5, h - 5, (ORANGE if double else BLUE) if on else GREY, r=4, opacity=.75 if on else .09)
            if on:
                s.text(x0 + (j + .5) * w - 2, y + 19, len(ways), '#fff', size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (room, dial, lasso, slices, neighbours, sides, chart, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
