"""The pictures of D1 13.6: the meadow with three houses and three wells, eight paths, and the two maps that cannot be drawn."""
from itertools import combinations
from math import cos, radians, sin

import kit
from sheet import BLUE, INK, ORANGE, Sheet, both
from sums import EIGHT, HOUSES, LINES, MEADOW, NINE, PATHS, WELLS, painter, pull

GRASS, PATH, STONE, WALL = '#dcebd0', '#c9a55c', '#c9ced6', '#f7e3c8'
TEXT = {
    'en': dict(
        steps=['2 steps', '3 steps', '4 steps'], why=['the same path back', 'no path between houses', 'it works'], full='five islands, all joined', wells='houses and wells',
        road=[('Eight paths', 'the ninth is missing'), ('Suppose it is done', 'five patches of grass'), ('At least four', 'house, well, house, well'), ('Count the sides', '20 needed, 18 there'), ('3v − 6 and 2v − 4', 'too many bridges'), ('Two troublemakers', 'and no others')],
        titles=['A green meadow with the houses A, C and E and the wells 1, 2 and 3. The painter holds a stick, Oliver a bag of sand, Alice stands beside them, and the cat looks on',
                'Three houses, three wells and eight paths. Four patches of grass have the numbers I to IV. A dashed line starts at E and ends with a cross at a path',
                'Three small drawings. Two steps go out and back on one path. Three steps would need a path from house to house. Four steps go house, well, house, well',
                'Five islands with nine lines that do not cross. A dashed line from the middle island down stops at another line',
                'On the left five islands in a ring, all joined, on the right three houses over three wells, each house joined to each well. Small islands lie on some of the lines',
                'Six boxes: eight paths, suppose it is done, at least four, count the sides, two limits, two troublemakers']),
    'vi': dict(
        steps=['2 bước', '3 bước', '4 bước'], why=['quay về cùng một lối', 'không có lối nhà sang nhà', 'được'], full='năm đảo đôi một nối với nhau', wells='nhà và giếng',
        road=[('Tám lối đi', 'thiếu lối thứ chín'), ('Cứ cho là đã xong', 'năm khoảnh cỏ'), ('Ít nhất là bốn', 'nhà, giếng, nhà, giếng'), ('Đếm các bên', 'cần 20, có 18'), ('3v − 6 và 2v − 4', 'quá nhiều cầu'), ('Hai kẻ gây rối', 'và không còn ai khác')],
        titles=['Bãi cỏ xanh có ba nhà A, C, E và ba giếng 1, 2, 3. Bác thợ sơn cầm que, Oliver xách túi cát, Alice đứng bên cạnh, con mèo ngồi nhìn',
                'Ba nhà, ba giếng và tám lối đi. Bốn khoảnh cỏ mang số từ I đến IV. Một đường đứt nét đi từ E và dừng ở dấu chéo bên một lối đi',
                'Ba hình nhỏ. Hai bước là đi ra rồi quay về trên cùng một lối. Ba bước thì phải có lối từ nhà sang nhà. Bốn bước là nhà, giếng, nhà, giếng',
                'Năm đảo với chín đường không cắt nhau. Một đường đứt nét đi từ đảo ở giữa xuống dưới thì dừng ở một đường khác',
                'Bên trái là năm đảo xếp vòng, đôi một nối với nhau, bên phải là ba nhà ở trên và ba giếng ở dưới, nhà nào cũng có lối đến giếng nào. Có những đảo nhỏ nằm trên vài đường',
                'Sáu ô: tám lối đi, cứ cho là đã xong, ít nhất là bốn, đếm các bên, hai chặn trên, hai kẻ gây rối']),
}


def house(s, x, y, name, k=1.0):
    s.rect(x - 19 * k, y - 10 * k, 38 * k, 28 * k, WALL, INK, 1.8)
    s.poly([(x - 25 * k, y - 10 * k), (x, y - 31 * k), (x + 25 * k, y - 10 * k)], '#b5533c', INK, 1.8)
    s.text(x, y + 10 * k, name, bold=True, size=18)


def well(s, x, y, name, k=1.0):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{18 * k:.1f}" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{12.5 * k:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
    s.text(x, y + 6, name, BLUE, bold=True, size=18)


def place(s, at, k=1.0):
    for d, (x, y) in at.items():
        (house if d in HOUSES else well)(s, x, y, d, k)


def cross(s, x, y, r=9):
    s.line(x - r, y - r, x + r, y + r, ORANGE, 4)
    s.line(x - r, y + r, x + r, y - r, ORANGE, 4)


def draw(lang, t, num):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#e8f1f7')
    s.path('M0 110Q180 70 360 104T700 92V360H0Z', GRASS)
    for x, y in ((40, 150), (250, 175), (330, 330), (520, 200), (600, 330), (150, 260), (660, 180), (90, 330)):
        s.path(f'M{x - 6} {y}l-3 -9M{x} {y}v-12M{x + 6} {y}l3 -9', stroke='#7da05f', width=2)
    place(s, {'A': (110, 130), 'C': (350, 140), 'E': (590, 130), '1': (150, 210), '2': (640, 240), '3': (458, 196)}, 1.25)
    s.add(painter(240, 340, 1.05, 1, -30), kit.person('oliver', 390, 342, 1.0, -1, -10), kit.person('alice', 485, 342, 1.0, -1, 20), kit.cat(560, 340, .85))
    s.line(284, 274, 316, 338, '#7a5a34', 5)
    s.poly([(340, 290), (362, 290), (368, 322), (334, 322)], '#fff', INK, 1.6)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 370)
    s.rect(10, 10, 680, 350, GRASS, r=8)
    at = pull(MEADOW, 1.3, 155, 60)
    for a, b in EIGHT:
        s.line(*at[a], *at[b], PATH, 8)
    (x1, y1), (x2, y2) = at['A'], at['2']
    x, y = x1 + .45 * (x2 - x1), y1 + .45 * (y2 - y1)
    s.line(*at['E'], x + 8, y + 12, ORANGE, 4, '9 7')
    cross(s, x, y)
    place(s, at)
    for n, (a, b) in enumerate([(300, 125), (215, 235), (400, 280), (625, 185)]):
        s.text(a, b, ('I', 'II', 'III', 'IV')[n], size=26, bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 270)
    for i in range(3):
        s.rect(10 + 230 * i, 10, 220, 200, GRASS, r=8)
        s.text(120 + 230 * i, 234, t['steps'][i], bold=True)
        s.text(120 + 230 * i, 256, t['why'][i], size=15)
    s.line(60, 110, 180, 110, PATH, 8)
    s.path('M84 92H152M152 128H84', stroke=ORANGE, width=3, extra='stroke-dasharray="7 6"')
    s.arrow(140, 92, 156, 92, ORANGE, 3)
    s.arrow(100, 128, 84, 128, ORANGE, 3)
    place(s, {'A': (56, 114), '1': (184, 110)})
    s.line(290, 160, 350, 60, PATH, 8)
    s.line(410, 160, 350, 60, PATH, 8)
    s.line(290, 160, 410, 160, ORANGE, 4, '9 7')
    cross(s, 350, 160)
    place(s, {'A': (290, 164), 'C': (410, 164), '1': (350, 60)})
    s.poly([(520, 60), (640, 60), (640, 160), (520, 160)], 'none', PATH, 8)
    place(s, {'A': (520, 64), '1': (640, 60), 'C': (640, 164), '2': (520, 160)})
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 340)
    at = pull(NINE, 1.05, 245, 40)
    for a, b in LINES:
        if (a, b) != ('c', 'e'):
            s.line(*at[a], *at[b], '#8a6a42', 4)
    (x, y), (u, v) = at['c'], at['e']
    s.path(f'M{x} {y}C{x + 200} {y - 40} {x + 210} {v + 30} {u} {v}', stroke='#8a6a42', width=4)
    (x1, y1), (y2) = at['d'], at['a'][1]
    s.line(x1, y1, x1, y2 - 14, ORANGE, 4, '8 6')
    cross(s, x1, y2)
    for x, y in at.values():
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#e9dfc4" stroke="{INK}" stroke-width="1.8"/>')
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 300)
    five = [(170 + 105 * cos(radians(72 * i - 90)), 132 + 105 * sin(radians(72 * i - 90))) for i in range(5)]
    for a, b in combinations(five, 2):
        s.line(*a, *b, '#8a6a42', 3)
    small = [(five[a], five[b], part) for a, b, part in ((0, 1, .5), (0, 2, .2), (3, 4, .35), (3, 4, .65), (1, 3, .5))]
    for x, y in five:
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#e9dfc4" stroke="{INK}" stroke-width="1.8"/>')
    at = {h: (410 + 110 * i, 55) for i, h in enumerate(HOUSES)} | {w: (410 + 110 * i, 220) for i, w in enumerate(WELLS)}
    for a, b in PATHS:
        s.line(*at[a], *at[b], '#8a6a42', 3)
    small += [(at[a], at[b], part) for a, b, part in (('A', '1', .5), ('E', '3', .4), ('E', '3', .65), ('A', '3', .42))]
    for p, q, part in small:
        x, y = (p[i] + part * (q[i] - p[i]) for i in (0, 1))
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#e9dfc4" stroke="{INK}" stroke-width="1.8"/>')
    place(s, at)
    s.text(170, 284, t['full'], bold=True)
    s.text(520, 284, t['wells'], bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
