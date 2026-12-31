"""The seven pictures of F1 11.5: the rail, the diagonal, the start of the play, the rolling, two rows, two heaps, planks."""
from fractions import Fraction as F
from math import cos, pi, sin, sqrt

import kit
from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import rolls

GREEN, RED, ROOT = '#4d7c5a', '#b3261e', sqrt(2)
TEXT = {
    'en': dict(click='click', area='area 2', one='area 1', rect='area 2', square='larger by the corner', side='the middle', car='the car', partner='its partner', enlarged='from 1.39 to 1.43, enlarged',
               below1='all fractions below 1', below2='all with a square below 2', first='the least bound', none='no first bound', bounds='upper bounds', step='each lies nearer',
               planks=[[(60, 580, 'The gap', 'a heap with bounds, and none of them is the least')], [(60, 280, 'Bounds of a heap', 'and the stop at 1'), (360, 280, 'The rolling', 'always nearer, and never across')],
                       [(60, 280, 'Chapter 3', 'no fraction has the square 2'), (360, 280, 'Tale 11.4', 'the middle of two fractions')]],
               titles=['A rail from 1 to 2 with sleepers at the fractions whose lower number is at most 4. Alice and Oliver stand on a handcar, and the wheel clicks at one place between 1 and 2',
                       'A square with the side from 0 to 1 beside the rail. Its diagonal swings down to the rail. On the right, four such squares, and their diagonals make a square with the area 2',
                       'The rail from 1 to 2. The car stands at 2 and the partner at 1', 'A rectangle with the sides 3 halves and 4 thirds, and a square with the side 17 twelfths, which is larger by a small corner square',
                       'Fractions on both sides of the click: 1, 4 thirds and 24 seventeenths on the left, 2, 3 halves and 17 twelfths on the right. Below, the part near the click is enlarged',
                       'Two heaps on a line. For the first one the bounds begin at 1. For the second one there is a hollow circle where the bounds should begin',
                       'Planks: the gap lies on the bounds of a heap and on the rolling. These lie on Chapter 3 and on tale 11.4']),
    'vi': dict(click='cạch', area='diện tích 2', one='diện tích 1', rect='diện tích 2', square='lớn hơn một ô ở góc', side='chính giữa', car='xe', partner='số đi cặp', enlarged='từ 1,39 đến 1,43, phóng to',
               below1='mọi phân số nhỏ hơn 1', below2='mọi số có bình phương nhỏ hơn 2', first='cận trên nhỏ nhất', none='không có số đầu', bounds='các cận trên', step='càng lúc càng gần',
               planks=[[(60, 580, 'Khe hở', 'một đống có cận trên, nhưng không cận trên nào nhỏ nhất')], [(60, 280, 'Cận trên của một đống', 'và bến ở số 1'), (360, 280, 'Phép lăn', 'luôn gần hơn, không bao giờ vượt qua')],
                       [(60, 280, 'Chương 3', 'không phân số nào có bình phương 2'), (360, 280, 'Truyện 11.4', 'số chính giữa hai phân số')]],
               titles=['Đường ray từ 1 đến 2, có tà vẹt ở các phân số có mẫu số không vượt quá 4. Alice và Oliver đứng trên xe goòng, và bánh xe kêu ở một chỗ giữa 1 và 2',
                       'Một hình vuông có cạnh từ 0 đến 1 bên thanh ray. Đường chéo quay xuống thanh ray. Bên phải, bốn hình vuông như thế, các đường chéo làm thành một hình vuông có diện tích 2',
                       'Đường ray từ 1 đến 2. Xe đứng ở 2, số đi cặp ở 1', 'Một hình chữ nhật có hai cạnh 3 phần 2 và 4 phần 3, và một hình vuông có cạnh 17 phần 12, lớn hơn một ô vuông nhỏ ở góc',
                       'Các phân số ở hai bên chỗ kêu: 1, 4 phần 3 và 24 phần 17 ở bên trái, 2, 3 phần 2 và 17 phần 12 ở bên phải. Bên dưới, đoạn gần chỗ kêu được phóng to',
                       'Hai đống trên đường ray. Với đống thứ nhất, các cận trên bắt đầu từ 1. Với đống thứ hai, ở chỗ đáng lẽ bắt đầu chỉ có một vòng tròn rỗng',
                       'Những tấm ván: khe hở dựa trên cận trên của một đống và trên phép lăn. Hai tấm ấy dựa trên Chương 3 và truyện 11.4']),
}


def fraction(s, x, y, q, colour=INK, size=17):
    q = F(q)
    if q.denominator == 1:
        return s.text(x, y + 6, q.numerator, colour, size=size + 1, bold=True)
    w = 9 + 4 * (len(str(q.numerator)) - 1)
    s.text(x, y - 5, q.numerator, colour, size=size, bold=True)
    s.line(x - w, y, x + w, y, colour, 1.8)
    s.text(x, y + size, q.denominator, colour, size=size, bold=True)


def burst(s, x, y, r=15):
    for k in range(8):
        a = k * pi / 4 + pi / 8
        s.line(x + r * .55 * cos(a), y + r * .55 * sin(a), x + r * cos(a), y + r * sin(a), RED, 2.2)


def wagon(s, x, y, w=120):
    s.rect(x - w / 2, y - 34, w, 16, '#b08a5b', INK, 2, r=3)
    for dx in (-w / 2 + 22, w / 2 - 22):
        s.add(f'<circle cx="{x + dx}" cy="{y - 11}" r="11" fill="{SAND}" stroke="{INK}" stroke-width="2.4"/><circle cx="{x + dx}" cy="{y - 11}" r="2.6" fill="{INK}"/>')


def rail(t, num):
    s, at = Sheet(700, 270), lambda q: 70 + 560 * (float(q) - 1)
    x = at(ROOT)
    s.add(kit.person('oliver', x + 24, 118, .74, -1, 50), kit.person('alice', x + 74, 118, .74, -1))
    wagon(s, x + 49, 152, 142)
    s.line(20, 154, 680, 154, INK, 5)
    for q in sorted({F(a, b) for b in range(1, 5) for a in range(b, 2 * b + 1)}):
        s.rect(at(q) - 3, 158, 6, 20, '#b08a5b')
        fraction(s, at(q), 206, q)
    burst(s, x, 154)
    s.text(x - 34, 136, t['click'], RED, at='end', italic=True, size=20)
    return s


def diagonal(t, num):
    s, u = Sheet(700, 300), 170
    x0, y0 = 50, 232
    s.rect(x0, y0 - u, u, u, SAND, INK, 2)
    s.line(x0, y0, x0 + u, y0 - u, ORANGE, 3)
    s.path(f'M{x0 + u} {y0 - u}A{u * ROOT:.1f} {u * ROOT:.1f} 0 0 1 {x0 + u * ROOT:.1f} {y0}', None, ORANGE, 2, extra='stroke-dasharray="6 5"')
    s.line(x0 - 20, y0, x0 + 2 * u + 14, y0, INK, 4)
    for v in (0, 1, 2):
        s.line(x0 + v * u, y0, x0 + v * u, y0 + 10, INK, 2)
        s.text(x0 + v * u, y0 + 30, v, bold=True)
    burst(s, x0 + u * ROOT, y0)
    s.text(x0 + u * ROOT, y0 + 32, t['click'], RED, italic=True)
    a, x1, y1 = 100, 470, 42
    for i in (0, 1):
        for j in (0, 1):
            s.rect(x1 + i * a, y1 + j * a, a, a, '#fff', INK, 1.6)
    s.poly([(x1 + a, y1), (x1 + 2 * a, y1 + a), (x1 + a, y1 + 2 * a), (x1, y1 + a)], '#f3cfa6', ORANGE, 3, opacity=.75)
    s.line(x1 + a, y1, x1 + a, y1 + 2 * a, INK, 1.2)
    s.line(x1, y1 + a, x1 + 2 * a, y1 + a, INK, 1.2)
    s.text(x1 + a, y1 + 2 * a + 32, t['area'], ORANGE, bold=True)
    return s


def start(t, num):
    s, at = Sheet(700, 190), lambda q: 90 + 520 * (float(q) - 1)
    s.line(30, 124, 670, 124, INK, 5)
    wagon(s, at(2), 122, 84)
    s.text(at(2), 74, t['car'], BLUE, bold=True)
    s.arrow(at(1), 84, at(1), 114, ORANGE, 2.5)
    s.text(at(1), 74, t['partner'], ORANGE, bold=True)
    for v, colour in ((1, ORANGE), (2, BLUE)):
        s.line(at(v), 124, at(v), 136, INK, 2)
        s.text(at(v), 160, v, colour, bold=True, size=18)
    return s


def middle(t, num):
    s, u, y0 = Sheet(700, 320), 160, 262
    w, h, m = u * 3 / 2, u * 4 / 3, u * 17 / 12
    x0 = 80
    s.rect(x0, y0 - h, w, h, '#cfe0d4', INK, 2)
    s.rect(x0 + m, y0 - h, w - m, h, '#8fb59c', INK, 1.5)
    s.text(x0 + w / 2, y0 - h / 2 + 6, t['rect'], bold=True)
    fraction(s, x0 + w - 7, y0 - h - 26, F(1, 12), size=15)
    fraction(s, x0 + w / 2, y0 + 24, F(3, 2))
    fraction(s, x0 - 22, y0 - h / 2, F(4, 3))
    x1, c = 420, u / 12
    s.rect(x1, y0 - m, m, m, '#cfe0d4', INK, 2)
    s.rect(x1, y0 - m, h, m - h, '#8fb59c', INK, 1.5)
    s.rect(x1 + m - c, y0 - m, c, c, ORANGE, INK, 1.5)
    s.text(x1 + m / 2, y0 - m / 2 + 6, t['square'], bold=True)
    s.line(x1 + m / 2 + 40, y0 - m / 2 - 20, x1 + m - c - 4, y0 - m + c + 6, ORANGE, 1.6)
    fraction(s, x1 + m / 2, y0 + 24, F(17, 12))
    fraction(s, x1 - 24, y0 - m / 2, F(17, 12))
    fraction(s, x1 + m + 24, y0 - m + 8, F(1, 12), ORANGE)
    return s


def rows(t, num):
    s, at = Sheet(700, 370), lambda q: 60 + 580 * (float(q) - 1)
    zoom, lo, hi = (lambda q: 60 + 580 * (float(q) - 1.39) / .04), at(1.39), at(1.43)
    s.poly([(lo, 97), (hi, 97), (640, 240), (60, 240)], '#f1e7d0', None, opacity=.55)
    s.line(30, 90, 670, 90, INK, 4)
    run = rolls(2)
    for i, b in enumerate(run):
        s.dot(at(b), 90, BLUE, 7)
        s.dot(at(2 / b), 90, ORANGE, 7)
        if i < 2:
            fraction(s, at(b), 124, b, BLUE)
            fraction(s, at(2 / b), 124, 2 / b, ORANGE)
    burst(s, at(ROOT), 58, 11)
    s.text(at(ROOT), 38, t['click'], RED, italic=True)
    s.line(60, 246, 640, 246, INK, 4)
    s.text(350, 176, t['enlarged'], size=15)
    for x, words in ((60, 1.39), (640, 1.43)):
        s.line(x, 238, x, 254, INK, 2)
        s.text(x, 276, num(words, 2), size=15)
    for q, colour in ((run[2], BLUE), (2 / run[2], ORANGE)):
        s.dot(zoom(q), 246, colour, 7)
        fraction(s, zoom(q), 284, q, colour)
    s.add(f'<circle cx="{zoom(ROOT):.1f}" cy="246" r="8" fill="#fffdf7" stroke="{RED}" stroke-width="2.6"/>')
    s.arrow(596, 336, 486, 336, BLUE, 2)
    s.arrow(165, 336, 275, 336, ORANGE, 2)
    s.text(350, 341, t['step'], size=15)
    return s


def heaps(t, num):
    s, at = Sheet(700, 300), lambda q: 60 + 270 * float(q)
    for y, edge, words, note, colour in ((74, 1, 'below1', 'first', GREEN), (214, ROOT, 'below2', 'none', RED)):
        s.rect(30, y - 14, at(edge) - 30, 28, '#e8c9a0')
        s.rect(at(edge), y - 14, 664 - at(edge), 28, '#cfdcf5')
        s.line(30, y, 664, y, INK, 3)
        s.text(40, y - 26, t[words], ORANGE, at='start', bold=True)
        s.text(660, y - 26, t['bounds'], BLUE, at='end', bold=True)
        for v in (0, 1, 2):
            s.line(at(v), y - 7, at(v), y + 7, INK, 2)
            s.text(at(v), y + 36, v, bold=True)
        if edge == 1:
            s.dot(at(1), y, GREEN, 8)
        else:
            s.add(f'<circle cx="{at(edge):.1f}" cy="{y}" r="8" fill="#fffdf7" stroke="{RED}" stroke-width="2.8"/>')
        s.text(at(edge) + (14 if edge == 1 else 0), y + 36, t[note], colour, at='start' if edge == 1 else 'middle', bold=True)
    return s


def planks(t, num):
    """Each plank lies on the planks that it touches."""
    s, rows = Sheet(700, 14 + 74 * len(t['planks'])), t['planks']
    for i, row in enumerate(rows):
        for x, w, title, line in row:
            s.rect(x, 8 + i * 74, w, 72, SAND, INK, r=5)
            s.text(x + w / 2, 38 + i * 74, title, bold=True)
            s.text(x + w / 2, 61 + i * 74, line, size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((rail, diagonal, start, middle, rows, heaps, planks), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
