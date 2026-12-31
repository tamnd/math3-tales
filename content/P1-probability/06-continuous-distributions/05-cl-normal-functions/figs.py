"""The seven pictures of P1 6.5, drawn from the curves and the drops in sums.py."""
from math import cos, exp, log10, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import averages, fine, lump, phi, steep, tray

GREEN, WALL, PURPLE, TEA, GOLD = '#398d76', '#eef2ea', '#7a5ba6', '#c98b3c', '#e3b93c'
TEXT = {
    'en': dict(
        error='steps', fine='fine', half='½', hill='error, in steps', coins='fine, in coins', low='683 of 1000',
        ring='square of the distance', drops='drops in the ring', says='the curve says',
        inside='between −1 and 1', steepness='steepness', cauchy='Cauchy', normal='the hill', side='sideways', ahead='forwards',
        count='drops so far', slope='average steepness', err='average error', median='median 1', mean='mean 1.65', gram='grams',
        road=[('The square', 'fines do not cancel'), ('Near zero', 'as high as you like'), ('Two squares', 'the law of the lamp'),
              ('One by the other', 'a law without a mean'), ('The middle line', 'the median still exists'), ('A power of e', 'mean above median')],
        titles=['The inspector sits at a table with a pair of scales and an empty cup. A page of his notebook shows the fines: half a step a quarter of a coin, one step 1 coin, two steps 4 coins, three steps 9 coins, laid out as squares',
                'On the left a hill from minus 3 to 3, on the right a curve that rises without limit near 0 and sinks to the right. The pieces up to one step and up to one coin have the same colour',
                'On the left 400 drops around a small flower, with eight rings of equal area. On the right eight bars with 163, 94, 53, 33, 18, 19, 12 and 3 drops, and a falling curve',
                'On the left a circle of directions. The two quarters at the left and at the right are coloured. On the right two curves: the hill is higher in the middle, the Cauchy curve is higher from about 2 on',
                'Two lines over the number of drops from 10 to 100,000. The blue line runs into 0. The orange line wanders and jumps up to about 4 after 60,000 drops',
                'A curve that rises quickly from 0 and sinks slowly. One line stands at 1 and one at 1.65',
                'Six steps: the square, near zero, two squares, one by the other, the middle line, a power of e']),
    'vi': dict(
        error='số bước', fine='tiền phạt', half='½', hill='sai số, tính bằng bước', coins='tiền phạt, tính bằng đồng xu', low='683 trong 1000',
        ring='bình phương khoảng cách', drops='số giọt trong vành', says='theo đường cong',
        inside='từ −1 đến 1', steepness='độ dốc', cauchy='Cauchy', normal='ngọn đồi', side='ngang', ahead='dọc',
        count='số giọt đã rơi', slope='trung bình độ dốc', err='trung bình sai số', median='trung vị 1', mean='kỳ vọng 1,65', gram='gam',
        road=[('Bình phương', 'tiền phạt không bù trừ'), ('Gần số 0', 'cao bao nhiêu cũng được'), ('Hai bình phương', 'phân phối của ngọn đèn'),
              ('Số này chia số kia', 'không có kỳ vọng'), ('Đường đứng giữa', 'trung vị thì vẫn có'), ('Lũy thừa của e', 'kỳ vọng cao hơn trung vị')],
        titles=['Ông thanh tra đứng bên bàn có cái cân và chiếc tách không. Một trang sổ ghi các khoản phạt: nửa bước một phần tư đồng xu, một bước 1 đồng xu, hai bước 4 đồng xu, ba bước 9 đồng xu, xếp thành hình vuông',
                'Bên trái là ngọn đồi từ trừ 3 đến 3, bên phải là đường cong cao vô hạn khi đến gần 0 rồi thấp dần. Phần đến một bước và phần đến một đồng xu cùng màu',
                'Bên trái là 400 giọt trà quanh một bông hoa nhỏ, với tám vành cùng diện tích. Bên phải là tám cột: 163, 94, 53, 33, 18, 19, 12 và 3 giọt, cùng một đường cong đi xuống',
                'Bên trái là một vòng tròn các hướng, hai phần tư ở hai bên được tô màu. Bên phải là hai đường cong: ở giữa ngọn đồi cao hơn, từ khoảng 2 trở ra đường Cauchy cao hơn',
                'Hai đường theo số giọt trà từ 10 đến 100 000. Đường xanh lắng về 0. Đường cam lang thang rồi nhảy lên gần 4 sau 60 000 giọt',
                'Một đường cong lên nhanh từ 0 rồi xuống chậm. Một vạch ở 1 và một vạch ở 1,65',
                'Sáu bước: bình phương, gần số 0, hai bình phương, số này chia số kia, đường đứng giữa, lũy thừa của e']),
}


def path(x, y, high, g, a, b, n=180):
    return [(x(a + (b - a) * k / n), y - high * g(a + (b - a) * k / n)) for k in range(n + 1)]


def floor(s, x, y, marks, words, name=None, right=660, down=44):
    for v, w in zip(marks, words, strict=True):
        s.line(x(v), y, x(v), y + 5, GREY, 1.5)
        s.text(x(v), y + 22, w, size=14)
    if name:
        s.text(right, y + down, name, at='end', size=14)


def coin(s, x, y, r=11):
    s.dot(x, y, GOLD, r)
    s.ring(x, y, r, None, INK, 1.5, None)


def flower(s, x, y, k=1):
    for a in range(5):
        s.dot(x + 5 * k * cos(2 * pi * a / 5 - pi / 2), y + 5 * k * sin(2 * pi * a / 5 - pi / 2), '#d98aa6', 4 * k)
    s.dot(x, y, GOLD, 3 * k)


def rule(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, WALL)
    s.rect(0, 272, 700, 28, SAND)
    s.add(kit.person(('clara', dict(coat='#4f6d7a', hair='#5c4a42')), 46, 272, 1.1, 1), kit.person(('dealer', dict(coat='#4b5563', hair='#8d8a86')), 106, 272, 1.15, 1))
    s.rect(150, 200, 160, 12, '#8a6a4a', INK, 1.5, 2)
    for x in (162, 288):
        s.rect(x, 212, 9, 60, '#8a6a4a', INK, 1.5, 1)
    s.line(230, 200, 230, 140, INK, 4)
    s.line(186, 146, 274, 134, INK, 3)
    for x, y in ((186, 146), (274, 134)):
        s.line(x, y, x - 16, y + 34, GREY, 1.5)
        s.line(x, y, x + 16, y + 34, GREY, 1.5)
        s.line(x - 20, y + 34, x + 20, y + 34, INK, 3)
    s.path('M174 160L198 160C197 172 192 178 186 178C180 178 175 172 174 160Z', '#ffffff', INK, 2)
    s.rect(268, 156, 12, 12, '#8d8a86', INK, 1.5, 1)
    s.rect(350, 24, 326, 230, '#fffdf6', INK, 2, 6)
    for k, (word, n) in enumerate(((t['half'], 0), ('1', 1), ('2', 2), ('3', 3))):
        x = 394 + 72 * k + (6 if k == 3 else 0)
        s.text(x, 86, word, size=20, bold=True)
        if n:
            for a in range(n):
                for b in range(n):
                    coin(s, x + (a - (n - 1) / 2) * 25, 154 + (b - (n - 1) / 2) * 25)
        else:
            s.path(f'M{x} 154L{x} 143A11 11 0 0 1 {x + 11} 154Z', GOLD, INK, 1.5)
        s.text(x, 226, ('¼', '1', '4', '9')[k], size=18)
    s.text(364, 52, t['error'], at='start', size=15, bold=True)
    s.line(362, 98, 664, 98, PALE, 1.5)
    s.text(364, 118, t['fine'], at='start', size=15, bold=True)
    return s


def square(t, num):
    s = Sheet(700, 330)
    x, y, high = lambda v: 170 + v * 44, 262, 470
    for a, b, colour in ((-1, 1, '#f3b98a'), (-2, -1, '#a9cbe8'), (1, 2, '#a9cbe8')):
        s.poly([(x(a), y)] + path(x, y, high, phi, a, b, 50) + [(x(b), y)], colour)
    s.curve(path(x, y, high, phi, -3.2, 3.2), INK, 3)
    s.line(x(-3.3), y, x(3.3), y, GREY, 2)
    s.text(x(0), 200, '683', size=17, bold=True)
    floor(s, x, y, (-2, -1, 0, 1, 2), ('−2', '−1', 0, 1, 2), t['hill'], x(3.3))
    s.arrow(330, 150, 376, 150, INK, 3)
    x, high = lambda v: 410 + v * 50, 190
    for a, b, colour in ((.0295, 1, '#f3b98a'), (1, 4, '#a9cbe8')):
        s.poly([(x(a if a > .5 else 0), y)] + ([(x(0), y - high * fine(a))] if a < .5 else []) + path(x, y, high, fine, a, b, 200) + [(x(b), y)], colour)
    s.curve(path(x, y, high, fine, .0295, 5.1, 400), INK, 3)
    s.line(x(0), y, x(5.2), y, GREY, 2)
    s.line(x(0), y, x(0), 20, GREY, 1.5)
    s.text(x(.5), 232, '683', size=17, bold=True)
    floor(s, x, y, (0, 1, 2, 3, 4, 5), (0, 1, 2, 3, 4, 5), t['coins'], x(5.2))
    return s


def rings(t, num):
    s = Sheet(700, 340)
    cx, cy, u, n = 172, 166, 52, 8
    for k in range(n, 0, -1):
        s.dot(cx, cy, ('#ffffff', '#f3ead9')[k % 2], u * sqrt(k))
        s.ring(cx, cy, u * sqrt(k), None, GREY, 1.2, None)
    drops = tray()
    for a, b in drops:
        if a * a + b * b < n:
            s.dot(cx + u * a, cy - u * b, TEA, 2.6)
    flower(s, cx, cy, 1.2)
    x, y, high = lambda v: 372 + v * 37, 262, 1.05
    for k in range(n):
        c = sum(k <= a * a + b * b < k + 1 for a, b in drops)
        s.rect(x(k) + 1, y - c * high, 35, c * high, '#e8c493', TEA, 1.5)
        s.text(x(k + .5), y - (120 if k == 0 else max(c, 200 * exp(-k / 2)) * high + 9), c, size=14, bold=True)
    s.curve(path(x, y, high, lambda v: 200 * exp(-v / 2), 0, n), BLUE, 3)
    s.line(x(0), y, x(n), y, GREY, 2)
    s.text(x(8), 34, t['drops'], at='end', size=15, bold=True)
    s.text(x(8), 58, t['says'], BLUE, 'end', 15, True)
    floor(s, x, y, range(0, 9), range(0, 9), t['ring'], x(8))
    return s


def fan(t, num):
    s = Sheet(700, 330)
    cx, cy, r = 146, 164, 118
    h = r / sqrt(2)
    s.dot(cx, cy, '#ffffff', r)
    for d in (1, -1):
        s.path(f'M{cx} {cy}L{cx + d * h} {cy - d * h}A{r} {r} 0 0 1 {cx + d * h} {cy + d * h}Z', '#f3b98a')
    for k in range(12):
        a = pi * (k + .5) / 12
        s.line(cx - r * cos(a), cy - r * sin(a), cx + r * cos(a), cy + r * sin(a), GREY, 1)
    s.ring(cx, cy, r, None, INK, 2, None)
    flower(s, cx, cy, 1.4)
    s.arrow(cx + r + 6, cy, cx + r + 34, cy, INK, 2)
    s.text(cx + r + 14, cy + 24, t['side'], at='start', size=14)
    s.arrow(cx, cy - r - 4, cx, cy - r - 30, INK, 2)
    s.text(cx + 10, cy - r - 14, t['ahead'], at='start', size=14)
    s.text(cx, 306, t['inside'], ORANGE, size=15, bold=True)
    x, y, high = lambda v: 516 + v * 27, 262, 500
    s.poly([(x(-1), y)] + path(x, y, high, steep, -1, 1, 60) + [(x(1), y)], '#f3b98a')
    s.curve(path(x, y, high, phi, -6, 6), BLUE, 3)
    s.curve(path(x, y, high, steep, -6, 6), ORANGE, 3.5)
    s.line(x(-6.2), y, x(6.2), y, GREY, 2)
    s.text(x(1.1), 82, t['normal'], BLUE, 'start', 15, True)
    s.text(x(2.3), 212, t['cauchy'], ORANGE, 'start', 15, True)
    floor(s, x, y, (-5, -3, -1, 1, 3, 5), ('−5', '−3', '−1', 1, 3, 5), t['steepness'], x(6.2))
    return s


def settle(t, num):
    s = Sheet(700, 320)
    x, y = lambda k: 70 + (log10(k) - 1) * 145, lambda v: 150 - v * 28
    for v in range(-4, 5, 2):
        s.line(x(10), y(v), x(100000), y(v), PALE if v else GREY, 1.5)
        s.text(60, y(v) + 5, str(v).replace('-', '−'), at='end', size=14)
    one, two, last = [], [], 0
    for k, a, b in averages():
        if k >= 10 and (x(k) > last + .8 or k in (61469, 61470, 100000)):
            last = x(k)
            one.append((last, y(a)))
            two.append((last, y(b)))
    s.curve(two, BLUE, 3)
    s.curve(one, ORANGE, 3)
    s.text(x(12000), 32, t['slope'], ORANGE, 'end', 16, True)
    s.text(x(12000), 188, t['err'], BLUE, 'start', 16, True)
    for k in (10, 100, 1000, 10000, 100000):
        s.line(x(k), 276, x(k), 281, GREY, 1.5)
        s.text(x(k), 296, f'{k:,}'.replace(',', ',' if t is TEXT['en'] else ' ') if k > 9999 else k, size=14)
    s.line(x(10), 276, x(100000), 276, GREY, 1.5)
    s.text(x(100000), 314, t['count'], at='end', size=14)
    return s


def sugar(t, num):
    s = Sheet(700, 310)
    x, y, high = lambda v: 60 + v * 84, 244, 300
    s.poly([(x(0), y)] + path(x, y, high, lump, .01, 1, 120) + [(x(1), y)], '#a9cbe8')
    s.curve([(x(0), y)] + path(x, y, high, lump, .01, 7.1, 400), INK, 3.5)
    s.line(x(0), y, x(7.2), y, GREY, 2)
    s.line(x(1), y, x(1), 60, BLUE, 2.5)
    s.text(x(1) + 8, 74, t['median'], BLUE, 'start', 16, True)
    s.line(x(1.65), y, x(1.65), 112, ORANGE, 2.5)
    s.text(x(1.65) + 8, 126, t['mean'], ORANGE, 'start', 16, True)
    s.text(x(.56), 190, '½', size=20, bold=True)
    for v, k in ((3.4, 11), (4.7, 14), (6.2, 18)):
        s.rect(x(v) - k, y - 34 - 2 * k, 2 * k, 1.7 * k, '#fdfdfd', INK, 1.8, 3)
        s.line(x(v) - k, y - 34 - 1.4 * k, x(v) + k, y - 34 - 1.4 * k, GREY, 1)
    floor(s, x, y, range(8), range(8), t['gram'], x(7.2))
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=208)
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((rule, square, rings, fan, settle, sugar, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
