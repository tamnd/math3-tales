"""The pictures of N1 3.1: the lock, the free space, wet and dry heights, the band, three waters, the cloth."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CLOTH, POUR, mark

STONE = '#d9d2c3'
KOLUMM = ('edmund', dict(h=154, coat='#33473f', hair='#2f2a28', legs='#33302e'))

TEXT = {
    'en': dict(titles=['Lock one with the marks of five bells', 'What may be used and what is let in, for four bells', 'Wet and dry heights with the border s',
                       'The marks and the band below s', 'Three waters side by side', 'Three rectangles of two square metres', 'The steps of the tale'],
               edge='edge, 2 m', bell='bell', may='may be used', inn='let in', step='from bell {} to bell {}', wet='wet: some mark gets above it', dry='dry: no mark ever gets above it',
               lowest='s, the lowest dry height', shoes=['wet at bell 7', 'wet at bell 22'], bells='bells', height='height (m)', band='the band from s − ε to s', first='bell N',
               three=['Lock one', 'Half a metre each bell', 'Up and down'], end=['comes to rest', 'passes every height', 'never comes to rest'], m='m', area='2 m²',
               road=[('Marks', 'one number for each bell'), ('One direction', 'the sequence is monotone'), ('A bound', 'free wall after each bell'),
                     ('A lowest bound', 's, the supremum'), ('The bet', 'so near from bell N on'), ('Then the place', 'L = f(L)')]),
    'vi': dict(titles=['Âu thứ nhất với vạch phấn của năm hồi chuông', 'Phần được phép dùng và phần cho vào, ở bốn hồi chuông', 'Độ cao ướt và độ cao khô, ranh giới là s',
                       'Các vạch và dải ngay dưới s', 'Ba kiểu nước cạnh nhau', 'Ba hình chữ nhật hai mét vuông', 'Các bước của câu chuyện'],
               edge='mép tường, 2 m', bell='hồi', may='được phép dùng', inn='cho vào', step='từ hồi {} sang hồi {}', wet='ướt: có vạch vượt lên trên', dry='khô: không vạch nào vượt lên trên',
               lowest='s, độ cao khô thấp nhất', shoes=['ướt ở hồi 7', 'ướt ở hồi 22'], bells='hồi chuông', height='độ cao (m)', band='dải từ s − ε đến s', first='hồi N',
               three=['Âu thứ nhất', 'Mỗi hồi nửa mét', 'Lên rồi xuống'], end=['dừng lại', 'vượt mọi độ cao', 'không bao giờ dừng'], m='m', area='2 m²',
               road=[('Vạch phấn', 'mỗi hồi chuông một số'), ('Một chiều', 'dãy đơn điệu'), ('Một cận trên', 'tường luôn còn khoảng trống'),
                     ('Cận trên đúng', 'chỗ khô thấp nhất, s'), ('Đánh cược', 'từ hồi N, gần đến thế'), ('Rồi mới tìm chỗ', 'L = f(L)')]),
}


def lock(s, lang, t, num):
    base, unit = 290, 120
    y = lambda h: base - h * unit
    s.rect(130, 20, 60, 290, STONE)
    s.rect(480, 20, 60, 290, STONE)
    s.rect(130, 290, 410, 20, STONE)
    s.rect(130, 20, 60, y(2) - 20, '#fff')
    s.rect(480, 20, 60, y(2) - 20, '#fff')
    s.rect(190, y(mark(5)), 290, base - y(mark(5)), BLUE, opacity=.22)
    s.line(190, y(mark(5)), 480, y(mark(5)), BLUE, 3)
    s.line(110, y(2), 560, y(2), INK, 1.5, '6 5')
    s.text(568, y(2) + 5, t['edge'], at='start')
    for n in range(1, 6):
        s.line(190, y(mark(n)), 226, y(mark(n)), ORANGE if n == 5 else INK, 3)
        s.line(228, y(mark(n)), 250, (189, 169, 149, 129, 99)[n - 1], GREY, 1)
        s.text(255, (194, 174, 154, 134, 104)[n - 1], f"{t['bell']} {n}: {num(mark(n), 3)}", at='start', size=15)
    s.add(kit.person(KOLUMM, 82, 310, 1, 1, 10), kit.boat(420, y(mark(5)) - 2, '#8a5a2b', 1.0))
    for h in (0, 1):
        s.text(568, y(h) + 5, f'{h} m', GREY, at='start', size=14)


def promise(s, lang, t, num):
    for i, n in enumerate((2, 3, 4, 5)):
        y = 24 + 62 * i
        s.text(14, y + 26, t['step'].format(n - 1, n), at='start', size=15)
        may, use = 1 / (n - 1) - 1 / n, float(POUR[n - 1])
        s.bar(200, y, 760 * may, 20, BLUE, .75)
        s.bar(200, y + 23, 760 * use, 20, ORANGE)
        s.text(208 + 760 * may, y + 16, f'{"1" if n == 2 else f"1/{n - 1}"} − 1/{n} = 1/{n * (n - 1)}', at='start', size=15)
        s.text(208 + 760 * use, y + 39, f'1/{n * n}', at='start', size=15)
    s.line(200, 16, 200, 262, GREY, 1.5)
    s.rect(200, 280, 16, 16, BLUE, opacity=.75)
    s.text(224, 294, t['may'], at='start')
    s.rect(400, 280, 16, 16, ORANGE)
    s.text(424, 294, t['inn'], at='start')


def shoes(s, lang, t, num):
    y = lambda h: 300 - (h - 1.4) * 420
    s.rect(120, y(1.645), 90, y(1.4) - y(1.645), BLUE, opacity=.3)
    s.rect(120, y(2.05), 90, y(1.645) - y(2.05), SAND)
    s.rect(120, y(2.05), 90, y(1.4) - y(2.05), stroke=INK)
    s.line(100, y(1.645), 330, y(1.645), ORANGE, 3)
    for h in (1.5, 1.6, 2):
        s.line(112, y(h), 218, y(h), INK, 2)
        s.text(102, y(h) + 5, num(h) + ' m', at='end')
    s.text(228, y(1.5) + 5, t['shoes'][0], at='start')
    s.text(228, y(1.6) + 12, t['shoes'][1], at='start')
    s.text(338, y(1.645) + 5, t['lowest'], at='start', bold=True)
    s.text(228, y(1.86), t['dry'], at='start')
    s.text(400, y(1.5) + 5, t['wet'], at='start')


def band(s, lang, t, num):
    x, y = (lambda n: 60 + 24 * n), (lambda h: 270 - (h - .95) * 310)
    rest = 1.6449
    s.rect(60, y(rest), 505, .1 * 310, ORANGE, opacity=.22)
    s.line(60, y(rest), 565, y(rest), ORANGE, 2.5)
    s.line(60, y(rest - .1), 565, y(rest - .1), ORANGE, 1.5, '6 5')
    s.text(572, y(rest) + 3, 's', at='start', bold=True)
    s.text(572, y(rest - .1) + 8, 's − ε', at='start')
    s.arrow(60, 285, 590, 285, GREY, 1.5, head=8)
    s.text(604, 290, t['bells'], at='start', size=15)
    n0 = next(n for n in range(1, 30) if mark(n) > rest - .1)
    for n in range(1, 21):
        s.dot(x(n), y(mark(n)), BLUE if n < n0 else INK, 5)
    for n in (1, 5, 15, 20):
        s.text(x(n), 305, n, GREY, size=14)
    s.line(x(n0), y(mark(n0)) + 8, x(n0), 285, INK, 1.5, '4 4')
    s.text(x(n0), 305, t['first'], bold=True, size=15)
    s.text(310, y(rest) - 12, t['band'])


def three(s, lang, t, num):
    rows = [[mark(n) for n in range(1, 9)], [.5 * n for n in range(1, 9)], [2 if n % 2 else 1 for n in range(1, 9)]]
    for i, row in enumerate(rows):
        x0 = 34 + 226 * i
        y = lambda h: 235 - 55 * h
        s.text(x0 + 95, 26, t['three'][i], bold=True)
        s.line(x0, 235, x0 + 196, 235, GREY)
        s.line(x0, 235, x0, 46, GREY)
        if i != 1:
            s.line(x0, y(2), x0 + 196, y(2), INK, 1.5, '6 5')
        for n, h in enumerate(row, 1):
            if h <= 3:
                s.dot(x0 + 22 * n, y(h), ORANGE if i == 0 else BLUE, 5)
        if i == 1:
            s.arrow(x0 + 22 * 6 + 8, y(3) - 4, x0 + 22 * 6 + 20, y(3) - 24, BLUE)
        for h in (1, 2):
            s.text(x0 - 6, y(h) + 5, h, GREY, at='end', size=14)
        s.text(x0 + 95, 275, t['end'][i])
    s.text(6, 44, t['m'], GREY, at='start', size=14)


def cloths(s, lang, t, num):
    x = 16
    for i, side in enumerate(CLOTH[:3]):
        w, h = float(side) * 84, float(2 / side) * 84
        top = 200 - h
        s.rect(x, top, w, h, ORANGE if i == 2 else BLUE, stroke=INK, opacity=.25)
        s.text(x + w / 2, top + h / 2 + 6, t['area'], bold=True)
        d = 0 if i == 0 else 3
        s.size(x, 212, x + w, 212, num(float(side), d if i == 2 else None) + ' m')
        s.size(x + w + 12, top, x + w + 12, 200, num(float(2 / side), d if i else None) + ' m', gap=8)
        x += w + 84


def road(s, lang, t, num):
    s.road(t['road'])


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((lock, 320), (promise, 310), (shoes, 320), (band, 320), (three, 295), (cloths, 255), (road, 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
