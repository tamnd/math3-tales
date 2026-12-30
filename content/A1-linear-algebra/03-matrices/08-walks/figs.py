"""The seven pictures of A1 3.8: the map, a path and a walk, the last stop, the numbers for each length, the triangles, the slide, the road."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import M2, M3, M4, M5, ROADS, WITH_SLIDE, M

GREEN = '#4d7c5a'
TEXT = {
    'en': dict(
        places=['square', 'wood', 'bridge', 'castle'], path='path, length 3', walk='walk, length 4', after='after 3 roads', then='after 4 roads', last='the last road', five='5 walks',
        length='length of the walk', number='walks', turns='rounds of three roads', slide='slide', start='from', to='to', only='only from D to A',
        road=[('Map', 'places and roads'), ('Table M', '1 for a road'), ('Walk or path', 'twice or not'), ('One road before', 'row times column'),
              ('Powers', 'walks of each length'), ('Diagonals', 'roads and triangles')],
        titles=['The four places A, B, C, D and the five roads AB, AC, BC, BD, CD',
                'On the left the path A, B, C, D with three arrows. On the right the walk A, B, A, B, D with four arrows',
                'Five walks lead to the wood and five to the bridge. From there one road leads to the castle, which makes ten',
                'Bars for the lengths 1 to 5 with the heights 0, 2, 2, 10 and 18',
                'The triangles ABC and BCD in two colours. At the places stand the numbers 2, 4, 4, 2',
                'The map with a slide from D to A, and beside it the table with a new 1 in row D and column A',
                'Six steps: map, table, walk or path, one road before, powers, diagonals']),
    'vi': dict(
        places=['quảng trường', 'rừng', 'cầu', 'lâu đài'], path='đường đi sơ cấp, độ dài 3', walk='hành trình, độ dài 4', after='sau 3 đoạn', then='sau 4 đoạn', last='đoạn cuối', five='5 hành trình',
        length='độ dài hành trình', number='số hành trình', turns='số vòng khép kín gồm ba đoạn', slide='đường trượt', start='từ', to='đến', only='chỉ từ D đến A',
        road=[('Bản đồ', 'nơi chốn, đoạn đường'), ('Bảng M', 'có đường thì ghi 1'), ('Hai cách đi', 'có trở lại hay không'), ('Trước một đoạn', 'hàng nhân cột'),
              ('Lũy thừa', 'từng độ dài'), ('Đường chéo chính', 'đếm đoạn đường, tam giác')],
        titles=['Bốn nơi A, B, C, D và năm đoạn đường AB, AC, BC, BD, CD',
                'Bên trái là đường đi sơ cấp A, B, C, D với ba mũi tên. Bên phải là hành trình A, B, A, B, D với bốn mũi tên',
                'Có năm hành trình đến rừng và năm hành trình đến cầu. Từ mỗi nơi có một đoạn đường lên lâu đài, cả thảy là mười',
                'Các cột cho độ dài từ 1 đến 5, cao 0, 2, 2, 10 và 18',
                'Hai tam giác ABC và BCD tô hai màu. Ở các nơi có ghi các số 2, 4, 4, 2',
                'Bản đồ có đường trượt từ D đến A, bên cạnh là bảng có thêm số 1 ở hàng D, cột A',
                'Sáu bước: bản đồ, bảng, hai cách đi, trước một đoạn, lũy thừa, đường chéo chính']),
}
NAMES = 'ABCD'


def spots(x, y, w, h):
    return {'A': (x, y + h / 2), 'B': (x + w / 2, y), 'C': (x + w / 2, y + h), 'D': (x + w, y + h / 2)}


def roads(s, at, colour='#cbbf9f', width=9):
    for a, b in ROADS:
        s.line(*at[a], *at[b], colour, width)


def places(s, at, r=21, words=None):
    for c, (x, y) in at.items():
        s.dot(x, y, INK, r)
        s.dot(x, y, '#ffffff', r - 2)
        s.text(x, y + 7, c, size=20, bold=True)
        if words:
            up = y < max(p[1] for p in at.values()) and c != 'C'
            s.text(x, y - r - 9 if up else y + r + 21, words[NAMES.index(c)], size=15)


def go(s, at, a, b, colour, side=0, r=25):
    """An arrow along the road from a to b, moved to its side."""
    (x1, y1), (x2, y2) = at[a], at[b]
    d = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    s.arrow(x1 + r * ux + side * uy, y1 + r * uy - side * ux, x2 - r * ux + side * uy, y2 - r * uy - side * ux, colour, 3)
    return (x1 + x2) / 2 + side * uy, (y1 + y2) / 2 - side * ux


def town(t, num):
    s = Sheet(700, 270)
    at = spots(140, 62, 420, 150)
    roads(s, at)
    places(s, at, words=t['places'])
    return s


def two_walks(t, num):
    s = Sheet(700, 290)
    for x, way, word, c in ((40, 'ABCD', t['path'], BLUE), (392, 'ABABD', t['walk'], ORANGE)):
        at = spots(x, 54, 268, 160)
        roads(s, at, PALE, 9)
        for k, (a, b) in enumerate(zip(way, way[1:], strict=False), 1):
            back = way == 'ABABD' and k == 2
            # the first and the third time on the road AB stand on the two sides of the second
            side = {1: 20, 3: -20}.get(k, 0) if way == 'ABABD' and {a, b} == {'A', 'B'} else 0
            mx, my = go(s, at, a, b, c, side)
            if back:
                s.dot(mx, my, '#ffffff', 10)
            dx, dy = (0, 6) if back else (16, 20) if side < 0 else {'AB': (-14, -10), 'BC': (18, 6), 'CD': (14, 24), 'BD': (16, -10)}[a + b]
            s.text(mx + dx, my + dy, num(k), c, size=17, bold=True)
        places(s, at)
        s.text(x + 134, 270, word, c, bold=True)
    s.line(350, 20, 350, 272, PALE, 2)
    return s


def last_stop(t, num):
    s = Sheet(700, 250)
    for y, k in ((64, 1), (182, 2)):
        s.rect(150, y - 30, 190, 60, SAND, INK, r=8)
        s.text(176, y + 8, NAMES[k], size=22, bold=True)
        s.text(236, y + 6, t['places'][k])
        s.text(312, y + 9, num(M3[0][k]), BLUE, size=26, bold=True)
        s.arrow(344, y, 476, 123 + (-14 if k == 1 else 14), ORANGE, 3)
    s.rect(484, 93, 190, 60, SAND, INK, r=8)
    s.text(510, 131, 'D', size=22, bold=True)
    s.text(572, 129, t['places'][3])
    s.text(644, 132, num(M4[0][3]), BLUE, size=26, bold=True)
    s.dot(46, 123, INK, 21)
    s.dot(46, 123, '#ffffff', 19)
    s.text(46, 130, 'A', size=20, bold=True)
    s.arrow(70, 112, 142, 74, GREY, 2.5, dash='6 5')
    s.arrow(70, 134, 142, 172, GREY, 2.5, dash='6 5')
    for y in (60, 200):
        s.text(94, y, t['five'], '#666', size=14)
    s.text(245, 22, t['after'], '#666', size=15)
    s.text(579, 80, t['then'], '#666', size=15)
    s.text(420, 236, t['last'], ORANGE, size=15, bold=True)
    s.line(420, 218, 420, 146, ORANGE, 1.2, dash='3 4')
    return s


def counts(t, num):
    s = Sheet(700, 290)
    s.arrow(130, 236, 610, 236, INK, 1.8)
    s.arrow(130, 236, 130, 26, INK, 1.8)
    s.text(140, 24, t['number'], at='start', size=15, bold=True)
    s.text(610, 276, t['length'], at='end', size=15, bold=True)
    for k, m in enumerate((M, M2, M3, M4, M5)):
        x, v = 170 + k * 84, m[0][3]
        s.rect(x, 236 - v * 10, 50, v * 10, ORANGE, opacity=.75)
        s.text(x + 25, 228 - v * 10, num(v), ORANGE, size=19, bold=True)
        s.text(x + 25, 257, num(k + 1), size=16)
    return s


def triangles(t, num):
    s = Sheet(700, 270)
    at = spots(140, 50, 420, 160)
    s.poly([at[c] for c in 'ABC'], BLUE, None, opacity=.25)
    s.poly([at[c] for c in 'BCD'], ORANGE, None, opacity=.28)
    roads(s, at)
    places(s, at)
    for c, dx, dy in (('A', -52, 8), ('B', 46, -4), ('C', 46, 16), ('D', 52, 8)):
        k = NAMES.index(c)
        s.text(at[c][0] + dx, at[c][1] + dy, num(M3[k][k]), GREEN, size=26, bold=True)
    s.text(350, 262, t['turns'], GREEN, size=15, bold=True)
    return s


def slide(t, num):
    s = Sheet(700, 290)
    at = spots(46, 66, 290, 120)
    roads(s, at)
    (x1, y1), (x2, y2) = at['D'], at['A']
    s.path(f'M {x1 - 6} {y1 + 26} C {x1 - 30} 262 {x2 + 40} 262 {x2 + 10} {y2 + 40}', stroke=ORANGE, width=3)
    s.arrow(x2 + 12, y2 + 46, x2 + 6, y2 + 27, ORANGE, 3)
    places(s, at)
    s.text(191, 274, t['slide'], ORANGE, bold=True)
    x, y = 462, 72
    for k, c in enumerate(NAMES):
        s.text(x + k * 50 + 23, y - 12, c, bold=True)
        s.text(x - 18, y + k * 44 + 27, c, bold=True)
        for j in range(4):
            new = WITH_SLIDE[k][j] != M[k][j]
            s.cell(x + j * 50, y + k * 44, 46, 40, num(WITH_SLIDE[k][j]), ORANGE if new else SAND, .4 if new else 1, bold=new)
    s.text(x + 96, 34, t['to'], '#666', size=15, italic=True)
    s.text(x - 56, y + 92, t['start'], '#666', size=15, italic=True)
    s.text(x + 23, 270, t['only'], ORANGE, size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [town, two_walks, last_stop, counts, triangles, slide, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
