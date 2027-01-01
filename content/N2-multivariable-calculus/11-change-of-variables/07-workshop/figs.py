"""The five pictures of the workshop of N2 Chapter 11. The mesh, the rings of coins and the ring of the globe come from sums.py."""
from math import asin, atan2, cos, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import coins, place

ICE, WOOD, PALEWOOD, COIN, GRASS = '#dcebf5', '#d9b384', '#f0dcc0', '#e9c46a', '#e3ecdc'
TEXT = {
    'en': dict(
        paper='paper', ice='ice (metres)', eight='8 times as large', rings=['6 coins', '12 coins', 'how many?'],
        names=['marble', 'candle', 'cardboard', 'can'], ruler='ruler', axis='axis of the hole', r='r', hole='hole', high='8', edge='3', radius='5',
        half='half the height: 4', wind='wind', loops=['against', 'with', 'from the side'],
        titles=['On the left a small paper net with an orange square at (1, 1). On the right the curved net on the ice with the much larger mesh of this square',
                'A coin in the middle, 6 coins round it, 12 coins round these, and a dashed circle with one coin on it',
                'A sloping board with a ruler across it. Behind the ruler stand a glass marble, a candle, a cardboard ring and a can with liquid',
                'A circle with the radius 5 and a vertical white band for the hole. What remains on both sides is 8 high at the hole',
                'A path in loops down a slope. Arrows of the wind all point in the same direction. Three walkers and a cat are on the path']),
    'vi': dict(
        paper='tờ giấy', ice='mặt băng (mét)', eight='diện tích gấp 8 lần', rings=['6 đồng', '12 đồng', 'mấy đồng?'],
        names=['viên bi', 'cây nến', 'vòng bìa', 'cái lon'], ruler='thước kẻ', axis='trục của lỗ khoan', r='r', hole='lỗ khoan', high='8', edge='3', radius='5',
        half='nửa chiều cao: 4', wind='gió', loops=['gió ngược', 'gió xuôi', 'gió ngang'],
        titles=['Bên trái là lưới nhỏ trên giấy với ô vuông màu cam ở (1; 1). Bên phải là lưới cong trên băng với mắt lưới to hơn nhiều của ô vuông ấy',
                'Một đồng xu ở giữa, 6 đồng quanh nó, 12 đồng quanh vòng ấy, và một đường tròn đứt nét có một đồng xu',
                'Một tấm thớt dốc có thước kẻ đặt ngang. Sau thước là viên bi thủy tinh, cây nến, vòng bìa và cái lon chứa nước',
                'Một hình tròn bán kính 5 có một dải trắng thẳng đứng là lỗ khoan. Phần còn lại ở hai bên cao 8 ở sát lỗ',
                'Một con đường lượn vòng xuống dốc. Các mũi tên chỉ gió đều cùng một hướng. Ba người và con mèo đi trên đường']),
}


def square(t, num):
    s, u, x0, y0, xi = Sheet(700, 400), 78, 40, 352, 440
    paper, ice = lambda a, b: (x0 + u * a, y0 - u * b), lambda a, b: (xi + u * place(a, b)[0], y0 - u * place(a, b)[1])
    top, steps = 1.8, [i / 20 for i in range(37)]
    s.rect(x0, y0 - u * top, u * top, u * top, SAND)
    rim = [ice(top, q) for q in steps] + [ice(q, top) for q in steps[::-1]]
    low = lambda run: [p for p in run if p[1] >= 44]
    s.poly(low(rim[:37]) + low(rim[37:]), ICE)
    for k in range(10):
        c, w = k / 5, 1.6 if k % 5 == 0 else .8
        s.line(*paper(c, 0), *paper(c, top), GREY, w)
        s.line(*paper(0, c), *paper(top, c), GREY, w)
        for run in ([ice(c, q) for q in steps], [ice(q, c) for q in steps]):
            if len(low(run)) > 1:
                s.curve(low(run), GREY, w)
    edge = [(.9 + i / 50, .9) for i in range(10)] + [(1.1, .9 + i / 50) for i in range(10)]
    edge += [(1.1 - i / 50, 1.1) for i in range(10)] + [(.9, 1.1 - i / 50) for i in range(10)]
    for to in (paper, ice):
        s.poly([to(*p) for p in edge], ORANGE, INK, 2, .85)
    s.rect(0, 0, 700, 54, '#fff')
    for name, x, y in (('1', x0 + u, y0 + 20), ('1', x0 - 13, y0 - u + 5), ('u', x0 + u * top - 8, y0 + 20), ('v', x0 - 13, y0 - u * top + 8)):
        s.text(x, y, name)
    for k in range(-3, 4):
        s.text(xi + u * k, y0 + 20, num(k, 0))
    s.text(x0 + u * .9, 392, t['paper'], bold=True)
    s.text(xi, 392, t['ice'], bold=True)
    s.line(ice(1.1, 1.1)[0] + 16, ice(1, 1)[1] - 8, 510, 40, INK, 1.2)
    s.text(516, 36, t['eight'], at='start', bold=True)
    return s


def money(t, num):
    s, d, cx, cy = Sheet(700, 370), 48, 230, 185
    for k in (1, 2, 3):
        s.ring(cx, cy, d * k, d * k, GREY, 1.3, '5 5')
    for k in range(4):
        n = coins(k) if k < 3 else 1
        for i in range(n):
            a = pi / 3 + 2 * pi * i / n if k < 3 else .35
            s.dot(cx + d * k * cos(a), cy - d * k * sin(a), ORANGE if k == 0 else COIN, d / 2 - .6)
            s.ring(cx + d * k * cos(a), cy - d * k * sin(a), d / 2 - .6, d / 2 - .6, INK, 1.5, '')
    for k, (y, words) in enumerate(zip((92, 185, 278), t['rings'], strict=True), 1):
        s.text(480, y + 5, words, at='start', bold=True)
        a = {1: 0, 2: -pi / 6, 3: -.62}[k]
        far = d * k + (d / 2 if k < 3 else 0)
        s.line(472, y, cx + far * cos(a if k > 1 else pi / 3), cy - far * sin(a if k > 1 else pi / 3), INK, 1.2)
    return s


def runners(t, num):
    s, slope = Sheet(700, 350), .2
    # the board is seen from the side and a little from above: along, across, up
    at = lambda a, b, c=0: (80 + 440 * a + 140 * b, 44 + 440 * slope * a + 180 * (1 - b) - c)
    down = lambda p, h=12: (p[0], p[1] + h)
    s.poly([at(0, 0), at(1, 0), at(1, 1), at(0, 1)], PALEWOOD, INK, 2)
    s.poly([at(0, 0), at(1, 0), down(at(1, 0)), down(at(0, 0))], WOOD, INK, 2)
    s.poly([at(1, 0), at(1, 1), down(at(1, 1)), down(at(1, 0))], WOOD, INK, 2)
    x, y = at(0, 0)
    s.rect(x - 4, y + 18, 90, 66, '#8fa9bf', INK, 2, 3)
    s.rect(x - 4, y + 70, 90, 8, '#fff', INK, 1.2)
    far, r0, r1 = sqrt(140 ** 2 + 180 ** 2), .36, .39
    for b, name, r, w, fill in zip((.9, .63, .36, .05), t['names'], (11, 11, 15, 18), (0, 22, 9, 34), ('#9cc7e6', '#f7f1dd', '#c89f6c', '#b9bec4'), strict=True):
        x, y = at(r0, b)
        x, y, dx, dy, n = x - r - 2, y - r + 2, w * 140 / far, w * 180 / far, atan2(140, 180)
        if w:
            side = [(x + r * cos(n + pi + pi * i / 16) + dx, y + r * sin(n + pi + pi * i / 16) - dy) for i in range(17)]
            s.poly(side + [(x + r * cos(n + pi * i / 16), y + r * sin(n + pi * i / 16)) for i in range(17)], fill, INK, 1.8)
        s.dot(x, y, fill, r)
        s.ring(x, y, r, r, INK, 1.8, '')
        if name == t['names'][2]:
            s.dot(x, y, PALEWOOD, r - 4)
            s.ring(x, y, r - 4, r - 4, INK, 1.2, '')
        if name == t['names'][3]:
            s.dot(x, y, BLUE, r - 5)
        s.text(x - r - 8, y + 5, name, at='end', size=15, bold=True)
    s.poly([at(r0, -.05, 14), at(r1, -.05, 14), at(r1, 1.05, 14), at(r0, 1.05, 14)], '#f3cfa9', INK, 1.5)
    s.poly([at(r1, -.05), at(r1, 1.05), at(r1, 1.05, 14), at(r1, -.05, 14)], ORANGE, INK, 1.5)
    s.poly([at(r0, -.05), at(r1, -.05), at(r1, -.05, 14), at(r0, -.05, 14)], ORANGE, INK, 1.5)
    s.text(at(r1, 1.05)[0] + 12, at(r1, 1.05)[1] - 14, t['ruler'], at='start')
    s.arrow(*at(.55, .5), *at(.85, .5), GREY, 3, head=13)
    return s


def drilled(t, num):
    s, u, cx, cy = Sheet(700, 350), 29, 260, 180
    half = asin(4 / 5)
    for side in (1, -1):
        part = [(cx + side * u * 5 * cos(-half + 2 * half * i / 40), cy + u * 5 * sin(-half + 2 * half * i / 40)) for i in range(41)]
        s.poly(part, WOOD, INK, 2)
    s.ring(cx, cy, 5 * u, 5 * u, GREY, 1.5, '5 5')
    s.line(cx, 14, cx, 346, GREY, 1.5, '6 5')
    s.text(cx + 10, 22, t['axis'], at='start', size=15)
    s.line(cx, cy, cx + 3 * u, cy, INK, 2.5)
    s.line(cx, cy, cx + 3 * u, cy - 4 * u, INK, 2.5)
    s.line(cx + 3 * u, cy, cx + 3 * u, cy - 4 * u, BLUE, 4)
    s.dot(cx, cy, INK, 5)
    s.text(cx + 1.5 * u, cy + 21, t['edge'], bold=True)
    s.text(cx + 1.2 * u, cy - 2.2 * u, t['radius'], at='end', bold=True)
    s.size(cx - 5 * u - 26, cy - 4 * u, cx - 5 * u - 26, cy + 4 * u, t['high'])
    for k in (-4, 4):
        s.line(cx - 5 * u - 30, cy + k * u, cx - 3 * u, cy + k * u, GREY, 1, '4 4')
    s.line(cx + 3 * u + 4, cy - 2.4 * u, 440, cy - 2.4 * u, INK, 1.2)
    s.text(446, cy - 2.4 * u + 5, t['half'], at='start', bold=True)
    s.line(cx - 1.5 * u, cy + 2 * u, 440, cy + 3.9 * u, INK, 1.2)
    s.text(446, cy + 3.9 * u + 5, t['hole'], at='start')
    return s


def road(t, num):
    s = Sheet(700, 380)
    s.poly([(0, 50), (700, 92), (700, 380), (0, 380)], GRASS)
    # three long stretches with two bends
    way = [(700, 130), (210, 150)]
    way += [(210 - 48 * sin(pi * i / 24), 198 - 48 * cos(pi * i / 24)) for i in range(1, 25)]
    way += [(520, 246)] + [(520 + 42 * sin(pi * i / 48), 288 - 42 * cos(pi * i / 48)) for i in range(1, 25)] + [(562, 372)]
    s.curve(way, '#b79f78', 30)
    s.curve(way, '#f2e6cf', 25)
    for x, y in ((90, 105), (330, 90), (590, 92), (60, 235), (460, 196), (640, 210), (130, 325), (290, 320), (650, 320)):
        s.arrow(x - 38, y, x + 38, y, BLUE, 3, head=12)
    s.text(90, 94, t['wind'], BLUE, bold=True)
    for (x, y), words, at in zip(((480, 118), (370, 282), (532, 352)), t['loops'], ('middle', 'middle', 'end'), strict=True):
        s.text(x, y, words, at=at, bold=True)
    for who, x in (('alice', 262), ('oliver', 300), ('abel', 345)):
        s.add(kit.person(who, x, 250, .42))
    s.add(kit.cat(228, 252, .42))
    return s


def draw(lang, t, num):
    for i, (picture, title) in enumerate(zip((square, money, runners, drilled, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{i:02}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
