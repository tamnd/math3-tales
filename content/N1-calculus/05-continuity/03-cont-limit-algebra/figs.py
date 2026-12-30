"""The seven pictures of N1 5.3: three pens, a lock, a gate, a channel."""
from math import pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import left, lock_left, lock_right, right

BRASS, GREEN = '#b8892b', '#398d76'
TEXT = {
    'en': dict(
        one='left arm', two='right arm', three='sum', well='well', cords='cords and wheels', full='each within 1', half='each within 0.5', wrong='wrong by up to', time='hours after noon', height='height (cm)', window='window: 6 minutes',
        lock='the lock opens', width='width 3', depth='depth 2', area='6 square metres', a='strip', corner='corner', before='hours before noon', bank1='240 + 10s', bank2='240 − 10s',
        road=[('Look at the parts', 'has each one a limit?'), ('Sum, product', 'share the closeness'), ('Quotient', "bottom's limit not 0"), ('0/0', 'find another form'), ('No limit?', 'try to squeeze it')],
        titles=['Two pens with floats in their wells. Between them a third pen without a float hangs from a beam, and cords over wheels join the beam to the two others',
                'Two pairs of bars. Two mistakes of nearly 1 make nearly 2. Two mistakes of nearly a half make nearly 1',
                'The heights of the left arm, the right arm and the sum around noon, with the same window of 6 minutes and their bands',
                'The left arm falls from 140 to 135, the right arm rises from 96 to 101, and the sum stays at 236',
                'A rectangle of 3 by 2 with a thin strip on the top, a thin strip on the right side and a small corner',
                'A quick wave whose height goes to 0 between two straight lines that meet at 240 at noon',
                'Look at the parts first. Then there are four cases: sum and product, quotient, zero over zero, and a part without a limit']),
    'vi': dict(
        one='nhánh trái', two='nhánh phải', three='tổng', well='giếng', cords='dây và ròng rọc', full='mỗi bút lệch dưới 1', half='mỗi bút lệch dưới 0,5', wrong='lệch nhiều nhất gần', time='số giờ sau trưa', height='mực nước (cm)', window='khoảng: 6 phút',
        lock='mở cống', width='rộng 3', depth='sâu 2', area='6 mét vuông', a='dải', corner='góc', before='số giờ trước trưa', bank1='240 + 10s', bank2='240 − 10s',
        road=[('Nhìn từng phần', 'mọi phần có giới hạn?'), ('Tổng, tích', 'chia sai số ra'), ('Thương', 'giới hạn của mẫu khác 0'), ('0/0', 'tìm dạng viết khác'), ('Không giới hạn?', 'thử kẹp lại')],
        titles=['Hai cây bút có phao trong giếng. Ở giữa, cây bút thứ ba không có phao, treo dưới một thanh ngang nối với hai cây kia bằng dây qua ròng rọc',
                'Hai cặp thanh. Hai độ lệch gần 1 cộng lại gần 2. Hai độ lệch gần một nửa cộng lại gần 1',
                'Mực nước nhánh trái, nhánh phải và tổng quanh giữa trưa, cùng một khoảng 6 phút và các dải của chúng',
                'Nhánh trái tụt từ 140 xuống 135, nhánh phải lên từ 96 đến 101, còn tổng đứng yên ở 236',
                'Hình chữ nhật 3 nhân 2 có thêm một dải mỏng ở trên, một dải mỏng bên phải và một góc nhỏ',
                'Làn sóng nhanh có độ cao tiến đến 0, nằm giữa hai đường thẳng gặp nhau ở 240 lúc trưa',
                'Trước hết nhìn từng phần. Sau đó có bốn trường hợp: tổng và tích, thương, không trên không, và phần không có giới hạn']),
}


def graph(s, x0, y0, w, h, xs, ys, xticks, yticks, num, names=('', '')):
    """A frame with its lower left corner at (x0, y0). It returns the map from a point (x, y) to its place on the sheet."""
    def p(x, y):
        return x0 + w * float(x - xs[0]) / (xs[1] - xs[0]), y0 - h * float(y - ys[0]) / (ys[1] - ys[0])
    for x in xticks:
        s.line(p(x, ys[0])[0], y0, p(x, ys[0])[0], y0 - h, PALE, 1)
        s.text(p(x, ys[0])[0], y0 + 20, num(abs(x)) if xs[1] <= .2 and xs[0] == -1 else num(x), size=14)
    for y in yticks:
        s.line(x0, p(xs[0], y)[1], x0 + w, p(xs[0], y)[1], PALE, 1)
        s.text(x0 - 8, p(xs[0], y)[1] + 5, num(y), at='end', size=14)
    s.line(x0, y0, x0 + w, y0, INK, 1.6)
    s.line(x0, y0, x0, y0 - h, INK, 1.6)
    s.text(x0 + w / 2, y0 + 42, names[0], size=15)
    s.text(x0 - 8, y0 - h - 12, names[1], at='start', size=15)
    return p


def ring(s, xy, colour=BLUE):
    s.dot(*xy, colour, 7)
    s.dot(*xy, '#fff', 4.5)


def room(t, num):
    s = Sheet(700, 360)
    s.line(30, 230, 670, 230, INK, 2.5)
    for x, word, height in ((130, t['one'], 140), (570, t['two'], 96), (350, t['three'], 236)):
        s.rect(x - 55, 100, 110, 110, SAND, INK, 2, r=6)
        s.line(x + 22, 100, x + 22, 210, BRASS, 4)
        s.text(x, 66 if x == 350 else 90, word, bold=True)
        s.line(x - 55, 175 - height / 6, x + (0 if x == 350 else 55), 170 - height / 6, BLUE, 2.5)
        s.text(x - 18, 200, str(height), size=15)
    for x, side in ((130, -1), (570, 1)):
        a = x + side * 82
        s.rect(a - 28, 230, 56, 110, '#fff', INK, 2)
        s.rect(a - 27, 290, 54, 49, BLUE, opacity=.3)
        s.rect(a - 18, 280, 36, 13, ORANGE, INK, 1.2, r=4)
        y = 172 - (140 if side < 0 else 96) / 6
        s.line(a, 280, a, y, INK, 3)
        s.line(a, y, x + side * 57, y, INK, 3)
        s.text(a - side * 62, 320, t['well'], size=15)
        s.dot(x - side * 110, 40, GREY, 9)
        s.dot(x - side * 110, 40, '#fff', 5)
        s.line(a, y, a, 32, INK, 1.4)
        s.line(a, 32, x - side * 110, 32, INK, 1.4)
        s.line(x - side * 110 + (9 if side < 0 else -9), 40, 350 + side * 62, 82, INK, 1.4)
    s.line(286, 82, 414, 82, INK, 4)
    s.line(350, 82, 350, 131, INK, 3)
    s.dot(350, 131, ORANGE, 4.5)
    s.text(350, 28, t['cords'], size=15)
    s.add(kit.person('alice', 300, 346, .8), kit.person('oliver', 410, 346, .8, -1))
    return s


def shares(t, num):
    s = Sheet(700, 250)
    k = 230
    for i, (word, e) in enumerate(((t['full'], .9), (t['half'], .45))):
        y = 50 + i * 104
        s.text(40, y - 12, word, at='start', bold=True)
        s.rect(40, y, e * k, 30, BLUE, opacity=.65)
        s.rect(40 + e * k, y, e * k, 30, ORANGE, opacity=.65)
        s.text(40 + e * k / 2, y + 21, num(e), size=15)
        s.text(40 + 1.5 * e * k, y + 21, num(e), size=15)
        s.text(56 + max(2 * e, 1) * k, y + 21, f'{num(e)} + {num(e)} = {num(2 * e)}', at='start', size=16, bold=True)
    s.line(40 + k, 26, 40 + k, 206, INK, 1.8, '6 5')
    s.text(40 + k, 226, '1 cm', size=15)
    return s


def windows(t, num):
    s = Sheet(700, 330)
    d = .1
    for i, (word, f, m, e) in enumerate(((t['one'], left, 140, .5), (t['two'], right, 96, .5), (t['three'], lambda x: left(x) + right(x), 236, 1))):
        ys = (m - 2, m + 2)
        p = graph(s, 58 + i * 224, 260, 170, 190, (-.25, .25), ys, (-.1, .1), (m - e, m, m + e), num, (t['time'], ''))
        a, b = p(-d, m + e), p(d, m - e)
        s.rect(p(-.25, m)[0], a[1], 170, b[1] - a[1], ORANGE, opacity=.17)
        s.rect(a[0], 70, b[0] - a[0], 190, BLUE, opacity=.14)
        s.line(*p(-.25, f(-.25)), *p(.25, f(.25)), BLUE, 2.8)
        ring(s, p(0, m))
        s.text(143 + i * 224, 54, word, bold=True)
    s.text(350, 24, t['window'], size=15)
    return s


def lock(t, num):
    s = Sheet(700, 330)
    p = graph(s, 80, 270, 470, 220, (-1, 1), (80, 250), (-1, 0, 1), (96, 140, 236), num, (t['time'], t['height']))
    x = p(0, 80)[0]
    s.line(x, 270, x, 60, INK, 1.6, '6 5')
    s.text(x, 40, t['lock'], size=15)
    for f, colour, word in ((lock_left, BLUE, t['one']), (lock_right, GREEN, t['two'])):
        for a, b in ((-1, 0), (0, 1)):
            y = f((a + b) / 2)
            s.line(*p(a, y), *p(b, y), colour, 3)
            ring(s, p(0, y), colour)
        s.text(560, p(1, f(1))[1] + 5, f'{num(f(1))} {word}', at='start', size=15)
    s.line(*p(-1, 236), *p(1, 236), ORANGE, 3.5)
    ring(s, p(0, 236), ORANGE)
    s.text(560, p(1, 236)[1] + 5, f'236 {t["three"]}', at='start', size=15, bold=True)
    return s


def gate(t, num):
    s = Sheet(700, 320)
    x, y, k = 190, 60, 100
    s.rect(x, y + 22, 3 * k, 2 * k, BLUE, INK, 2, opacity=.3)
    s.rect(x, y, 3 * k, 22, ORANGE, INK, 1.5, opacity=.45)
    s.rect(x + 3 * k, y + 22, 22, 2 * k, ORANGE, INK, 1.5, opacity=.45)
    s.rect(x + 3 * k, y, 22, 22, ORANGE, INK, 1.5, opacity=.9)
    s.text(x + 1.5 * k, y + 22 + k + 5, t['area'], bold=True, size=18)
    s.text(x + 1.5 * k, y + 22 + 2 * k + 26, t['width'])
    s.text(x - 12, y + 22 + k + 5, t['depth'], at='end')
    s.text(x + 1.5 * k, y - 12, t['a'], size=15)
    s.text(x + 3 * k + 32, y + 22 + k + 5, t['a'], at='start', size=15)
    s.text(x + 3 * k + 32, y + 10, t['corner'], at='start', size=15)
    return s


def channel(t, num):
    s = Sheet(700, 330)
    p = graph(s, 80, 270, 590, 210, (-1, .12), (228, 252), (-1, -.5, -.25, 0), (230, 240, 250), num, (t['before'], t['height']))
    s.poly([p(-1, 250), p(0, 240), p(-1, 230)], ORANGE, None, opacity=.12)
    s.line(*p(-1, 250), *p(0, 240), ORANGE, 2.5)
    s.line(*p(-1, 230), *p(0, 240), ORANGE, 2.5)
    s.curve([p(-1 / u, 240 + 10 / u * sin(pi * u)) for u in (1 + k / 24 for k in range(24 * 60))], BLUE, 2)
    ring(s, p(0, 240))
    (x, y), (_, z) = p(-.72, 247.2), p(-.72, 232.8)
    s.text(x, y - 12, t['bank1'], at='start', size=15)
    s.text(x, z + 24, t['bank2'], at='start', size=15)
    return s


def road(t, num):
    """One box above, and an arrow from it to each of the four cases."""
    s = Sheet(700, 215)
    for i, (title, line) in enumerate(t['road']):
        x, y, w = (250, 12, 200) if i == 0 else (6 + (i - 1) * 174, 134, 166)
        s.rect(x, y, w, 68, SAND, INK, r=9)
        s.text(x + w / 2, y + 29, title, bold=True)
        s.text(x + w / 2, y + 51, line, size=14)
        if i:
            s.arrow(350 + (i - 2.5) * 40, 84, x + w / 2, 130, INK, 2)
    return s


def draw(lang, t, num):
    pictures = (room, shares, windows, lock, gate, channel, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
