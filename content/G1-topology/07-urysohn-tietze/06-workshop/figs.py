from fractions import Fraction

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import gap, glasses

TEXT = {
    'en': dict(near='the place round the beetle, enlarged', start='start', round='round {}', tea='tea', water='water', glass='glass', down='downwards', mid='neither', up='upwards', then='then at most 2/3 is missing', add=['take 1/3 away', 'do nothing', 'add 1/3'],
               sugar='sugar', minute='minute', cm='cm to the sugar',
               titles=['A strip from black to white with four outlines after round 2, and a beetle at the shade 1/3', 'Nine glasses in four rows with the number of spoons', 'The numbers from -1 to 1 in three thirds, and an arrow from each third towards 0', 'An ant and the places after 1, 2, 3 and 4 minutes on its way to the sugar']),
    'vi': dict(near='chỗ quanh con bọ, phóng to', start='lúc đầu', round='lượt {}', tea='trà', water='nước', glass='ly', down='bớt', mid='để nguyên', up='cộng', then='sau đó còn thiếu nhiều nhất 2/3', add=['lấy tổng trừ 1/3', 'tổng giữ nguyên', 'lấy tổng cộng 1/3'],
               sugar='đường cát', minute='phút', cm='cm tới chỗ đường cát',
               titles=['Dải màu từ đen đến trắng với các đường viền sau lượt 2, và một con bọ ở sắc độ 1/3', 'Chín cái ly trong bốn hàng với số thìa', 'Các số từ -1 đến 1 chia ba phần, mỗi phần có mũi tên về phía 0', 'Con kiến và các chỗ sau 1, 2, 3 và 4 phút khi bò tới chỗ đường cát']),
}


def shade(v):
    return f'#{round(255 * v):02x}' + f'{round(255 * v):02x}' * 2


def strip(s, x0, y, wide, h, a, b):
    for k in range(150):
        s.rect(x0 + wide * k / 150, y, wide / 150 + .6, h, shade(a + (b - a) * (k + .5) / 150))
    s.rect(x0, y, wide, h, stroke=INK)


def beetle(s, x, y):
    s.add(f'<circle cx="{x:.1f}" cy="{y}" r="12" fill="{ORANGE}" stroke="#fff" stroke-width="2"/>')
    s.line(x, y - 11, x, y + 11, INK, 2)
    s.dot(x - 6, y, INK, 2.2)
    s.dot(x + 6, y, INK, 2.2)


def still(t, num):
    s = Sheet(700, 330)
    x0, wide, v = 60, 580, 1 / 3
    a, b = (float(g) for g in gap(Fraction(1, 3), 2))
    strip(s, x0, 44, wide, 56, 0, 1)
    for k, name in ((0, '0'), (1, '1/4'), (2, '1/2'), (3, '3/4'), (4, '1')):
        x = x0 + wide * k / 4
        if 0 < k < 4:
            s.line(x, 40, x, 104, BLUE, 4)
        s.text(x, 30, name)
    beetle(s, x0 + wide * v, 72)
    s.line(x0 + wide * a, 106, x0, 176, GREY, 1.5, '4 5')
    s.line(x0 + wide * b, 106, x0 + wide, 176, GREY, 1.5, '4 5')
    strip(s, x0, 180, wide, 76, a, b)
    for x, name in ((x0, '1/4'), (x0 + wide, '1/2')):
        s.line(x, 174, x, 262, BLUE, 6)
        s.text(x, 286, name, bold=True)
    beetle(s, x0 + wide * (v - a) / (b - a), 218)
    s.text(350, 316, t['near'], size=15)
    return s


def row(t, num):
    s = Sheet(700, 462)
    top = (0xa8, 0x48, 0x1c)
    for n, (full, water) in enumerate(glasses()):
        y = 120 + 104 * n
        s.text(24, y - 20, t['round'].format(n) if n else t['start'], at='start', size=15)
        for k in range(1, 10):
            x = 100 + 62 * k
            if k in full:
                h, w = full[k] * 1.75, float(water[k])
                s.rect(x - 19, y - h, 38, h, '#' + ''.join(f'{round(p + (q - p) * w):02x}' for p, q in zip(top, (0xe6, 0xf1, 0xfb), strict=True)))
                s.text(x, y - h - 7, num(full[k]), size=14)
            s.poly([(x - 20, y - 66), (x - 20, y), (x + 20, y), (x + 20, y - 66)], 'none', INK if k in full else GREY, 2, closed=False)
    for k in range(1, 10):
        s.text(100 + 62 * k, 454, num(k), bold=True, size=15)
    s.text(24, 454, t['glass'], at='start', size=15)
    s.text(162, 22, t['tea'], size=15)
    s.text(658, 22, t['water'], size=15)
    return s


def three(t, num):
    s = Sheet(700, 230)

    def at(v):
        return 350 + 290 * v
    for a, b, colour, name, what in ((-1, -1 / 3, BLUE, 'down', 0), (-1 / 3, 1 / 3, GREY, 'mid', 1), (1 / 3, 1, ORANGE, 'up', 2)):
        s.rect(at(a), 60, at(b) - at(a), 34, colour, opacity=.3)
        s.text(at((a + b) / 2), 82, t[name], bold=True, size=15)
        s.text(at((a + b) / 2), 48, t['add'][what], size=14)
    for v, name in ((-1, '\u22121'), (-1 / 3, '\u22121/3'), (0, '0'), (1 / 3, '1/3'), (1, '1')):
        s.line(at(v), 94, at(v), 102, INK, 1.5)
        s.text(at(v), 120, name, size=15)
    s.line(at(-1), 94, at(1), 94, INK, 2)
    s.arrow(at(1), 138, at(2 / 3), 138, ORANGE)
    s.arrow(at(-1), 138, at(-2 / 3), 138, BLUE)
    s.line(at(-2 / 3), 170, at(2 / 3), 170, INK, 5)
    for v, name in ((-2 / 3, '\u22122/3'), (2 / 3, '2/3')):
        s.line(at(v), 162, at(v), 178, INK, 2)
        s.text(at(v), 200, name, size=15)
    s.text(350, 200, t['then'], size=15)
    return s


def ant(t, num):
    s = Sheet(700, 220)

    def at(cm):
        return 610 - 62 * cm
    s.line(60, 120, 610, 120, PALE, 6)
    for k, cm in enumerate((8, 4, 2, 1), 1):
        s.dot(at(cm), 120, BLUE, 13, str(k))
        s.text(at(cm), 162, num(cm), size=15)
    s.text(at(8) - 30, 80, t['minute'], at='start', size=15)
    s.line(at(8), 88, at(8), 104, GREY, 1.5)
    s.text(at(8) - 30, 190, t['cm'], at='start', size=15)
    for dx, dy in ((-9, 7), (-3, 1), (2, 8), (8, 2), (12, 9), (-1, -6), (5, -5), (17, 5)):
        s.rect(610 + dx, 116 + dy, 5, 5, '#fff', INK, r=1)
    s.text(610, 92, t['sugar'], size=15)
    x = at(6)
    for dx, r in ((-15, 9), (0, 6), (12, 7)):
        s.dot(x + dx, 108, INK, r)
    for dx in (-8, 0, 8):
        s.line(x + dx, 110, x + dx - 5, 121, INK, 1.8)
    s.line(x + 15, 103, x + 25, 94, INK, 1.8)
    s.line(x + 13, 102, x + 19, 91, INK, 1.8)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((still, row, three, ant), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
