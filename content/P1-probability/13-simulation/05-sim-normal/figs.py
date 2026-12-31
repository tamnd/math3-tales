"""The pictures of P1 13.5: a cup on its saucer, two hills and a cloud, rings of one area, one cup, 500 cups, two mistakes, a pair, the road."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MIXED, OLIVER, PAIRS, RINGS, SAUCER, SPIRAL, cup, hill

TEXT = {
    'en': dict(
        right='to the right', ahead='ahead', middle='middle', ring='of 1000', rest='outside', distance='distance', turn='angle', even='distance spread evenly',
        same='one number for both', first='first cup', second='second cup', loose='two trays', tied='one tray', height='fair number u',
        titles=['A saucer from above with a cup that stands 1.5 to the right of the middle and 1 behind it',
                'A round cloud, dark in the middle, with a hill below it and a hill at its left side',
                'A disc and three rings with the radii 1, 1.414, 1.732 and 2. They hold 393, 239, 145 and 88 of 1000 cups, and 135 are outside',
                'On the left the curve of the distance, where the height 0.7712 leads to 1.72. On the right the cup at the distance 1.72 and the angle 59.5 degrees',
                'A round cloud of 500 dots with two circles of radius 1 and 2',
                'Two clouds. On the left the dots crowd in the middle and end at 3, on the right they lie on a spiral',
                'Two clouds of 500 dots. The left one is round, the right one is slanting upwards',
                'The road of the tale in six steps'],
        road=[('Two errors', 'multiply the hills'), ('Round cloud', 'only the distance counts'), ('Rings of one area', 'each 0.607 of the last'),
              ('Tea again', 'read it backwards'), ('One turn', 'read right and ahead'), ('Mix them', 'each correlation')]),
    'vi': dict(
        right='sang phải', ahead='về trước', middle='tâm', ring='trong 1000', rest='bên ngoài', distance='khoảng cách', turn='góc', even='khoảng cách trải đều',
        same='một số cho cả hai', first='tách thứ nhất', second='tách thứ hai', loose='hai khay', tied='một khay', height='số công bằng u',
        titles=['Đĩa lót nhìn từ trên xuống, tách trà lệch sang phải 1,5 và lùi về sau 1 so với tâm',
                'Một đám mây tròn, đậm ở giữa, có một ngọn đồi phía dưới và một ngọn đồi bên trái',
                'Một hình tròn và ba vành với các bán kính 1, 1,414, 1,732 và 2. Trên đó có 393, 239, 145 và 88 tách trong 1000, còn 135 tách ở bên ngoài',
                'Bên trái là đường cong của khoảng cách, độ cao 0,7712 dẫn đến 1,72. Bên phải là tách trà ở khoảng cách 1,72 và góc 59,5 độ',
                'Đám mây tròn gồm 500 chấm với hai vòng tròn bán kính 1 và 2',
                'Hai đám mây. Bên trái các chấm chen chúc ở giữa và dừng ở 3, bên phải chúng nằm trên một đường xoắn ốc',
                'Hai đám mây, mỗi đám 500 chấm. Đám bên trái tròn, đám bên phải nằm xiên đi lên',
                'Con đường của truyện qua sáu bước'],
        road=[('Hai độ lệch', 'nhân hai ngọn đồi'), ('Đám mây tròn', 'chỉ còn khoảng cách'), ('Vành cùng diện tích', '0,607 vành trước'),
              ('Lại là trà', 'đọc ngược được'), ('Một vòng xoay', 'đọc ngang và dọc'), ('Pha trộn', 'mọi hệ số tương quan')]),
}


def cross(s, x, y, u, t, reach=3, names=True):
    """Two axes through the middle, in millimetres, with the names of the two directions."""
    s.line(x - reach * u, y, x + reach * u, y, GREY, 1.3)
    s.line(x, y + reach * u, x, y - reach * u, GREY, 1.3)
    for k in range(-int(reach), int(reach) + 1):
        if k:
            s.line(x + k * u, y - 4, x + k * u, y + 4, GREY, 1.3)
            s.line(x - 4, y + k * u, x + 4, y + k * u, GREY, 1.3)
    if names:
        s.text(x + reach * u + 8, y + 5, t['right'], at='start', size=15)
        s.text(x, y - reach * u - 9, t['ahead'], size=15)


def dots(s, x, y, u, pairs, reach=3.4, r=2.4):
    for a, b in pairs:
        if max(abs(a), abs(b)) <= reach:
            s.add(f'<circle cx="{x + a * u:.1f}" cy="{y - b * u:.1f}" r="{r}" fill="{BLUE}" opacity=".75"/>')


def circle(s, x, y, r, stroke=INK, fill='none', width=1.5, opacity=1.0):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{width}"/>')


def saucer(t, num):
    s = Sheet(700, 370)
    x, y, u = 320, 188, 42
    circle(s, x, y, 160, GREY, SAND, 2)
    circle(s, x, y, 105, GREY, 'none', 1)
    px, py = x + 1.5 * u, y + u
    circle(s, px, py, 62, INK, '#fff', 2, .8)
    circle(s, px, py, 50, ORANGE, ORANGE, 1, .22)
    s.path(f'M{px + 60:.0f},{py - 14:.0f} C{px + 98:.0f},{py - 30:.0f} {px + 98:.0f},{py + 30:.0f} {px + 60:.0f},{py + 14:.0f}', stroke=INK, width=5)
    s.line(x - 150, y, x + 150, y, GREY, 1.2)
    s.line(x, y + 150, x, y - 150, GREY, 1.2)
    s.dot(x, y, INK, 5)
    s.text(x - 10, y - 10, t['middle'], at='end', size=15)
    s.arrow(x, y, px, y, BLUE, 3)
    s.arrow(px, y, px, py - 3, BLUE, 3)
    s.dot(px, py, ORANGE, 6)
    s.text(x + 40, y + 21, num(1.5), bold=True)
    s.text(px + 9, y + 27, num(-1), at='start', bold=True)
    s.text(500, y + 5, t['right'], at='start', size=15)
    s.text(x, 20, t['ahead'], size=15)
    return s


def cloud(t, num):
    s = Sheet(700, 430)
    x, y, u = 385, 175, 50
    for k in range(24, 0, -1):
        r = k / 8
        circle(s, x, y, r * u, 'none', BLUE, 0, .012 + .11 * hill(r) / hill(0))
    circle(s, x, y, u, INK, 'none', 1.2)
    circle(s, x, y, 2 * u, INK, 'none', 1.2)
    cross(s, x, y, u, t)
    base, side = 415, 180
    s.curve([(x + (k / 20 - 3) * u, base - 160 * hill(k / 20 - 3)) for k in range(121)], ORANGE, 3)
    s.line(x - 3 * u, base, x + 3 * u, base, GREY, 1.5)
    s.curve([(side - 160 * hill(k / 20 - 3), y - (k / 20 - 3) * u) for k in range(121)], ORANGE, 3)
    s.line(side, y - 3 * u, side, y + 3 * u, GREY, 1.5)
    return s


def rings(t, num):
    s = Sheet(700, 410)
    x, y, u = 270, 205, 94
    for k in range(4, 0, -1):
        circle(s, x, y, sqrt(k) * u, INK, '#fff', 1.4)
        circle(s, x, y, sqrt(k) * u, INK, BLUE, 1.4, (.62, .4, .25, .15)[k - 1])
    s.text(x, y + 6, 393, bold=True, size=20)
    where = [(0, 0), (90, 1.2), (90, 1.57), (90, 1.87)]
    for k in (1, 2, 3):
        s.text(x, y - where[k][1] * u + 6, round(1000 * RINGS[k]), bold=True, size=16)
    for k in (1, 2, 3, 4):
        r = sqrt(k)
        s.line(x + r * u * cos(.35), y + r * u * sin(.35), 520, y + (k - 2.5) * 44 + 42, GREY, 1)
        s.text(528, y + (k - 2.5) * 44 + 47, f'r = {num(round(r, 3))}', at='start', size=15)
    s.text(490, 60, f'{t["rest"]}: 135', at='start', bold=True)
    s.text(490, 84, t['ring'], at='start', size=15)
    return s


def second(t, num):
    s = Sheet(700, 370)
    x0, y0, ux, uy = 70, 310, 78, 250
    s.line(x0, y0, x0 + 3.2 * ux, y0, GREY, 1.5)
    s.line(x0, y0, x0, y0 - uy - 10, GREY, 1.5)
    for k in range(4):
        s.line(x0 + k * ux, y0, x0 + k * ux, y0 + 5, GREY, 1.5)
        s.text(x0 + k * ux, y0 + 22, k, GREY, size=14)
    for h in (.5, 1):
        s.line(x0, y0 - h * uy, x0 + 3.2 * ux, y0 - h * uy, PALE, 1)
        s.text(x0 - 10, y0 - h * uy + 5, num(h), GREY, at='end', size=14)
    s.curve([(x0 + r / 40 * ux, y0 - (1 - 2.718281828 ** (-(r / 40) ** 2 / 2)) * uy) for r in range(129)], BLUE, 3)
    u, v = PAIRS[1]
    _, r, a, right, ahead = cup(u, v)
    s.arrow(x0, y0 - u * uy, x0 + r * ux - 4, y0 - u * uy, ORANGE, 2.5)
    s.arrow(x0 + r * ux, y0 - u * uy, x0 + r * ux, y0 - 3, ORANGE, 2.5)
    s.text(x0 + 12, y0 - u * uy - 10, num(.7712, 4), at='start', bold=True, size=15)
    s.text(x0 + r * ux + 9, y0 - 14, num(r, 2), at='start', bold=True, size=15)
    s.text(x0 + 1.6 * ux, y0 + 46, t['distance'], size=15)
    s.text(x0 - 40, 24, t['height'], at='start', size=15)
    x, y, w = 476, 230, 78
    cross(s, x, y, w, t, 1.45, names=False)
    s.line(x, y, x + 2.1 * w, y, GREY, 1.3)
    s.line(x, y, x, y - 2.2 * w, GREY, 1.3)
    circle(s, x, y, r * w, GREY, 'none', 1)
    px, py = x + right * w, y - ahead * w
    s.line(px, py, px, y, INK, 1.5, '5 4')
    s.line(px, py, x, py, INK, 1.5, '5 4')
    s.arrow(x, y, px - 4, py + 6, ORANGE, 3)
    s.curve([(x + 34 * cos(2 * pi * v * k / 20), y - 34 * sin(2 * pi * v * k / 20)) for k in range(21)], INK, 2)
    s.dot(px, py, BLUE, 8)
    s.text(x - 9, y - 14, f'{num(round(a, 1))}°', at='end', bold=True, size=14)
    s.text(px, y + 21, num(right, 2), bold=True, size=15)
    s.text(x - 9, py + 5, num(ahead, 2), at='end', bold=True, size=15)
    s.text(x + r * w + 8, y + 20, t['right'], at='start', size=14)
    s.text(x, y - 2.2 * w - 8, t['ahead'], size=14)
    return s


def many(t, num):
    s = Sheet(700, 420)
    x, y, u = 330, 218, 56
    cross(s, x, y, u, t, 3.2)
    dots(s, x, y, u, SAUCER)
    for r in (1, 2):
        circle(s, x, y, r * u, ORANGE, 'none', 2.5)
    return s


def wrong(t, num):
    s = Sheet(700, 370)
    for x, pairs, head in ((180, OLIVER, 'even'), (520, SPIRAL, 'same')):
        s.text(x, 26, t[head], bold=True, size=16)
        cross(s, x, 200, 46, t, 3.3, names=False)
        dots(s, x, 200, 46, pairs)
        circle(s, x, 200, 46, ORANGE, 'none', 1.8)
        circle(s, x, 200, 92, ORANGE, 'none', 1.8)
    return s


def pair(t, num):
    s = Sheet(700, 410)
    for x, pairs, head in ((180, SAUCER, 'loose'), (520, MIXED, 'tied')):
        s.text(x, 24, t[head], bold=True, size=16)
        cross(s, x, 205, 46, t, 3.3, names=False)
        dots(s, x, 205, 46, pairs)
        s.text(x, 386, t['first'], size=15)
        s.add(f'<text x="{x - 162}" y="205" text-anchor="middle" font-size="15" fill="{INK}" transform="rotate(-90 {x - 162} 205)">{t["second"]}</text>')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((saucer, cloud, rings, second, many, wrong, pair, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
