"""The eight pictures of A1 7.4, drawn from the six orders and the grain store."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FAR, ORDERS, STORE, SWAPPED, back, sign, term, wrong

DARK = '#4a4a55'
GOLD = '#f0c75e'
SURVEYOR = ('officer', dict(coat='#6b4a34', hair='#5a3a22', legs='#3b3a36'))  # a brown coat and a cap, so that nobody takes him for the baker of 7.2
TEXT = {
    'en': dict(names=['Alice', 'the surveyor', 'Oliver'], chair='chair', coin='the coin', chairs='guests', numbers='chairs', cross='crossings', start='at the start', step='exchange', one='passes to the right', four='passes to the left',
               row1='row 1 chooses column', row2='row 2', row3='row 3', flat='flat: 21 boxes', left='upright: 6 boxes', turned='upside down', good='size 3: all 6 products', bad='size 4: only 8 of 24 products', plus='plus', minus='minus',
               road=[('Order', 'who sits where'), ('Crossings', 'count wrong pairs'), ('Sign', 'even + and odd −'), ('Products', 'one per row, column'), ('Add all', 'this is det A')],
               titles=['A table with the chairs 1, 2, 3. Alice, Oliver and the surveyor sit in order, and a coin shows plus',
                       'Six orders as strings with 0, 1, 1, 2, 2 and 3 crossings', 'Five exchanges of neighbours lead from 1 2 3 4 to 4 2 3 1',
                       'Three tables with 9 choices each. 6 of the 27 are coloured, 21 are grey', 'Six copies of the matrix with three marked numbers each: 24, -12, -16, 6, 8, -6',
                       'The strings of 2 3 1 and the same strings upside down, which belong to 3 1 2', 'Diagonals through a matrix of size 3 and of size 4. The four ones of the second matrix are on no common diagonal',
                       'Five steps: order, crossings, sign, products, add all']),
    'vi': dict(names=['Alice', 'bác đo đất', 'Oliver'], chair='ghế', coin='đồng xu', chairs='khách', numbers='ghế', cross='chỗ cắt', start='lúc đầu', step='lần', one='đi sang phải', four='đi sang trái',
               row1='hàng 1 chọn cột', row2='hàng 2', row3='hàng 3', flat='bẹp: 21 hộp', left='đứng thẳng: 6 hộp', turned='lộn ngược', good='cỡ 3: đủ cả 6 tích', bad='cỡ 4: chỉ được 8 trên 24 tích', plus='cộng', minus='trừ',
               road=[('Thứ tự', 'ai ngồi ghế nào'), ('Chỗ cắt', 'đếm cặp ngồi ngược'), ('Dấu', 'chẵn + và lẻ −'), ('Tích', 'mỗi hàng, mỗi cột 1 số'), ('Cộng hết', 'được det A')],
               titles=['Bàn tiệc có ba ghế 1, 2, 3. Alice, Oliver và bác đo đất ngồi đúng thứ tự, đồng xu hiện dấu cộng',
                       'Sáu thứ tự vẽ bằng dây, có 0, 1, 1, 2, 2 và 3 chỗ cắt', 'Năm lần đổi chỗ cạnh nhau đưa 1 2 3 4 thành 4 2 3 1',
                       'Ba bảng, mỗi bảng 9 cách chọn. Trong 27 cách có 6 ô tô màu và 21 ô xám', 'Sáu bản của ma trận, mỗi bản đánh dấu ba số: 24, -12, -16, 6, 8, -6',
                       'Chùm dây của 2 3 1 và chính chùm dây ấy lộn ngược, thành của 3 1 2', 'Các đường chéo trong ma trận cỡ 3 và cỡ 4. Bốn số 1 của ma trận thứ hai không cùng nằm trên một đường chéo',
                       'Năm bước: thứ tự, chỗ cắt, dấu, tích, cộng hết']),
}


def coin(s, x, y, r, way):
    s.dot(x, y, INK, r + 2)
    s.dot(x, y, GOLD if way > 0 else DARK, r)
    s.text(x, y + r * .42, '+' if way > 0 else '−', INK if way > 0 else '#ffffff', size=max(14, 1.35 * r), bold=True)


def strings(s, x, y, order, w=52, h=78, size=16):
    """Strings from the chairs above to the numbers below."""
    for i, c in enumerate(order):
        a, b, colour = x + i * w, x + (c - 1) * w, (BLUE, ORANGE, '#4f8a3c', INK)[c - 1]
        if order == (3, 2, 1) and c == 2:
            s.path(f'M{a} {y} C{a + 34} {y + h * .4} {a + 34} {y + h * .6} {b} {y + h}', 'none', colour, 3.5)
        else:
            s.line(a, y, b, y + h, colour, 3.5)
    for i, c in enumerate(order):
        s.text(x + i * w, y - 9, str(c), size=size, bold=True)
        s.text(x + i * w, y + h + 19, str(i + 1), GREY, size=size)


def table(t, num):
    s = Sheet(700, 320)
    for i, (who, name) in enumerate((('alice', t['names'][0]), ('oliver', t['names'][2]), (SURVEYOR, t['names'][1]))):
        x = 130 + 220 * i
        s.rect(x - 36, 78, 72, 140, SAND, kit.WOOD, 4, 10)
        s.add(kit.person(who, x, 226, 1.3, 1 if i < 2 else -1))
        s.text(x, 28, name, bold=True)
        s.text(x, 306, f"{t['chair']} {i + 1}", size=16)
    s.rect(52, 214, 596, 66, '#ffffff', INK, 1.5)
    s.rect(40, 200, 620, 22, SAND, INK, 2, 6)
    for i in range(3):
        x = 130 + 220 * i
        s.rect(x - 15, 206, 30, 26, '#ffffff', INK, 1.5, 3)
        s.text(x, 225, str(i + 1), bold=True, size=17)
    coin(s, 240, 180, 16, 1)
    s.text(240, 152, t['coin'], size=15)
    return s


def six(t, num):
    s = Sheet(700, 350)
    for n, p in enumerate(ORDERS):
        x, y = 76 + (n % 3) * 222, 36 + (n // 3) * 170
        strings(s, x, y, p, 44)
        coin(s, x + 134, y + 26, 14, sign(p))
        s.text(x + 134, y + 66, f"{len(wrong(p))} {t['cross']}" if len(wrong(p)) != 1 or t['cross'] != 'crossings' else '1 crossing', size=14)
    s.text(8, 14, t['chairs'], at='start', size=14, colour=GREY)
    s.text(8, 152, t['numbers'], at='start', size=14, colour=GREY)
    return s


def far(t, num):
    s = Sheet(700, 330)
    for n, p in enumerate(FAR):
        y = 12 + n * 52
        s.text(150, y + 25, t['start'] if n == 0 else f"{t['step']} {n}", at='end', size=15)
        for i, c in enumerate(p):
            s.cell(180 + i * 70, y, 52, 36, str(c), *((BLUE, .45) if c == 1 else (ORANGE, .45) if c == 4 else (PALE, 1)), bold=c in (1, 4))
        if n:
            coin(s, 490, y + 18, 13, (-1) ** n)
        else:
            coin(s, 490, y + 18, 13, 1)
    s.line(520, 70, 520, 206, BLUE, 3)
    s.text(530, 143, f"1 {t['one']}", at='start', size=15)
    s.line(520, 226, 520, 310, ORANGE, 3)
    s.text(530, 273, f"4 {t['four']}", at='start', size=15)
    return s


def boxes(t, num):
    s = Sheet(700, 330)
    for a in (1, 2, 3):
        x0 = 78 + (a - 1) * 212
        s.text(x0 + 87, 24, f"{t['row1']} {a}", bold=True, size=15)
        for c in (1, 2, 3):
            s.text(x0 + (c - 1) * 58 + 29, 50, str(c), size=15, colour=GREY)
        for b in (1, 2, 3):
            if a == 1:
                s.text(66, 58 + (b - 1) * 58 + 34, str(b), size=15, colour=GREY, at='end')
            for c in (1, 2, 3):
                order = (a, b, c)
                alive = len({a, b, c}) == 3
                s.cell(x0 + (c - 1) * 58, 58 + (b - 1) * 58, 54, 54, f'{a} {b} {c}', (GOLD if sign(order) > 0 else DARK) if alive else GREY, (1 if sign(order) > 0 else .85) if alive else .18,
                       '#ffffff' if alive and sign(order) < 0 else INK if alive else GREY, alive)
    s.text(34, 50, t['row2'] + ' ↓', size=14, colour=GREY)
    s.text(690, 254, t['row3'] + ' →', size=14, colour=GREY, at='end')
    for x, colour, o, word in ((78, GREY, .3, t['flat']), (270, GOLD, 1, t['left'] + ', ' + t['plus']), (510, DARK, .85, t['minus'])):
        s.rect(x, 292, 18, 18, colour, opacity=o)
        s.text(x + 26, 307, word, at='start', size=15)
    return s


def products(t, num):
    s = Sheet(700, 380)
    for n, p in enumerate(ORDERS):
        x, y = 40 + (n % 3) * 230, 42 + (n // 3) * 188
        s.matrix(x, y, [[str(c) for c in r] for r in STORE], 42, 34, lambda i, j, p=p: ((GOLD, .9) if sign(p) > 0 else (DARK, .35)) if p[i] == j + 1 else ('#ffffff', 0))
        s.text(x + 63, y - 14, ' '.join(map(str, p)), bold=True, size=16)
        a, b, c = (STORE[i][p[i] - 1] for i in range(3))
        s.text(x + 60, y + 134, f'{a} × {b} × {c} = {term(STORE, p)}', size=15)
        coin(s, x + 166, y + 51, 15, sign(p))
    return s


def upside(t, num):
    s = Sheet(700, 200)
    p = (2, 3, 1)
    strings(s, 110, 45, p, 60, 95, 18)
    q = back(p)
    x0 = 470
    for i, c in enumerate(q):
        s.line(x0 + i * 60, 45, x0 + (c - 1) * 60, 140, (BLUE, ORANGE, '#4f8a3c')[i], 3.5)
        s.text(x0 + i * 60, 36, str(c), bold=True, size=18)
        s.text(x0 + i * 60, 160, str(i + 1), GREY, size=18)
    s.arrow(285, 92, 410, 92, INK, 4, head=14)
    s.text(347, 78, t['turned'], size=16)
    for x in (170, 530):
        s.text(x, 188, f"2 {t['cross']}", size=16)
    s.text(48, 36, t['chairs'], size=14, colour=GREY)
    s.text(48, 160, t['numbers'], size=14, colour=GREY)
    return s


def rule(t, num):
    s, w = Sheet(700, 330), 44
    for x0, n, m, word in ((20, 3, STORE, t['good']), (345, 4, SWAPPED, t['bad'])):
        y0 = 60 if n == 3 else 40
        for d in range(n):
            for y1, y2, colour in ((y0 + .1 * w, y0 + (n - .1) * w, ORANGE), (y0 + (n - .1) * w, y0 + .1 * w, BLUE)):
                s.path(f'M{x0 + (d + .1) * w:.1f} {y1:.1f} L{x0 + (d + n - .1) * w:.1f} {y2:.1f}', 'none', colour, 9, 1, 'stroke-opacity=".28"')
        for i in range(n):
            for j in range(2 * n - 1):
                one = n == 4 and j < 4 and m[i][j] == 1
                s.text(x0 + (j + .5) * w, y0 + (i + .5) * w + 6, str(m[i][j % n]), INK if j < n else GREY, bold=one, size=18)
                if one:
                    s.ring(x0 + (j + .5) * w, y0 + (i + .5) * w, 17, 17, INK, 2.5, None)
        s.line(x0 + n * w, y0, x0 + n * w, y0 + n * w, GREY, 1.5, '2 4')
        s.text(x0 + (n - .5) * w, y0 + n * w + 36, word, bold=True, size=16)
    for x, colour in ((200, ORANGE), (380, BLUE)):
        s.path(f'M{x} 300 L{x + 36} 300', 'none', colour, 9, 1, 'stroke-opacity=".28"')
    s.text(246, 305, t['plus'], at='start')
    s.text(426, 305, t['minus'], at='start')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (table, six, far, boxes, products, upside, rule, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
