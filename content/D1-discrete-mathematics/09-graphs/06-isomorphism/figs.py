"""The seven pictures of D1 9.6: ring and star, four moves of the pins, three plates, two gases, and eight maps with names."""
from itertools import combinations
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BUTANE, HEXAGON, ISOBUTANE, PRISM, RING, STAR, WELLS, gas, triangles

TEXT = {
    'en': dict(
        ring='the ring', star='the pentagram', start='the ring', swap=['swap 2 and 3', 'swap 3 and 5', 'swap 4 and 5'], plates=['first', 'second', 'third'], two='first: two triangles', rows='third: two rows',
        gas=['butane', 'isobutane'], none='no line', one='one line', pair='two lines', full='three lines',
        road=[('Ring, pentagram', 'one map: 1, 3, 5, 2, 4'), ('First, second plate', '2 triangles and 0: two maps'), ('Three dots', '8 maps, 4 without names')],
        titles=['On the left five dots in a ring. On the right the same five dots with the lines 13, 24, 35, 14, 25, a pentagram',
                'Four plates with five pins. The threads 12, 23, 34, 45, 51 stay, and three exchanges of pins turn the ring into a pentagram',
                'Three plates with six pins and nine threads. The first and the third are drawn as rings of six with three more threads, the second in two rows',
                'The first plate as two orange triangles joined by three lines. The third plate with 1, 3, 5 above and 2, 4, 6 below, and all nine lines between',
                'Two molecules with four large and ten small dots. On the left the large dots are a path, on the right a star',
                'Eight small graphs on the dots 1, 2, 3 in four frames: one without lines, three with one line, three with two lines, one with three lines',
                'Three boxes. Ring and pentagram are one map, 1, 3, 5, 2, 4. The first and the second plate have 2 triangles and 0. Three dots give 8 maps with names, 4 without']),
    'vi': dict(
        ring='chiếc vòng', star='sao năm cánh', start='chiếc vòng', swap=['đổi 2 và 3', 'đổi 3 và 5', 'đổi 4 và 5'], plates=['thứ nhất', 'thứ hai', 'thứ ba'], two='thứ nhất: hai tam giác', rows='thứ ba: hai dãy',
        gas=['butan', 'isobutan'], none='không đường nào', one='một đường', pair='hai đường', full='ba đường',
        road=[('Vòng, sao năm cánh', 'một bản đồ: 1, 3, 5, 2, 4'), ('Tấm thứ nhất, thứ hai', '2 và 0 tam giác: khác'), ('Ba chấm', '8 bản đồ, bỏ tên còn 4')],
        titles=['Bên trái là năm chấm xếp thành vòng. Bên phải vẫn năm chấm ấy với các đường 13, 24, 35, 14, 25, hình sao năm cánh',
                'Bốn tấm gỗ với năm ghim. Các sợi chỉ 12, 23, 34, 45, 51 giữ nguyên, ba lần đổi chỗ ghim biến chiếc vòng thành sao năm cánh',
                'Ba tấm gỗ với sáu ghim và chín sợi chỉ. Tấm thứ nhất và thứ ba vẽ thành vòng sáu chấm thêm ba sợi, tấm thứ hai xếp thành hai dãy',
                'Tấm thứ nhất vẽ thành hai tam giác màu cam nối nhau bằng ba đường. Tấm thứ ba có 1, 3, 5 ở trên, 2, 4, 6 ở dưới, và đủ chín đường ở giữa',
                'Hai phân tử với bốn chấm lớn và mười chấm nhỏ. Bên trái các chấm lớn xếp thành đường đi, bên phải thành ngôi sao',
                'Tám đồ thị nhỏ trên các chấm 1, 2, 3 trong bốn khung: một không có đường, ba có một đường, ba có hai đường, một có ba đường',
                'Ba ô. Vòng và sao năm cánh là một bản đồ, 1, 3, 5, 2, 4. Tấm thứ nhất và thứ hai có 2 và 0 tam giác. Ba chấm có 8 bản đồ có tên, bỏ tên còn 4']),
}
WOOD, STRAW, CARBON = '#a87b4f', '#f4ead8', '#3b3a36'


def circle(x, y, r, names, turn=0):
    return {v: (x + r * sin(2 * pi * i / len(names) + turn), y - r * cos(2 * pi * i / len(names) + turn)) for i, v in enumerate(names)}


def graph(s, at, lines, r=16, width=3.5, mark=()):
    for a, b in lines:
        on = a + b in mark
        s.line(*at[a], *at[b], ORANGE if on else INK, width + 2 if on else width)
    for v, (x, y) in at.items():
        s.dot(x, y, BLUE, r, v)


def plate(s, x, y, w, h):
    """A wooden plate with a grid of holes."""
    s.rect(x, y, w, h, STRAW, WOOD, 2, r=6)
    nx, ny = round(w / 22), round(h / 22)
    for i in range(1, nx):
        for j in range(1, ny):
            s.dot(x + w * i / nx, y + h * j / ny, '#d9c6a4', 1.6)


def coin(s, x, y):
    s.dot(x, y, '#c3c9d0', 17)
    s.ring(x, y, 17, colour=INK, width=1.5, dash='')
    s.ring(x, y, 12, colour=GREY, width=1.2, dash='')


def counter(t, num):
    s = Sheet(700, 300)
    for x, lines, name in ((180, RING, 'ring'), (520, STAR, 'star')):
        s.rect(x - 135, 14, 270, 236, '#fbf8f1', GREY, 1.2, r=4)
        graph(s, circle(x, 138, 92, '12345'), lines, 17)
        s.text(x, 280, t[name], bold=True)
    coin(s, 350, 132)
    return s


def moved(t, num):
    s = Sheet(700, 230)
    names = '12345'
    for k, words in enumerate([t['start'], *t['swap']]):
        if k:
            a, b = ('23', '35', '45')[k - 1]
            names = names.translate(str.maketrans(a + b, b + a))
        x = 90 + 173 * k
        plate(s, x - 80, 12, 160, 166)
        graph(s, circle(x, 100, 60, names), RING, 14, 3)
        s.text(x, 208, words, bold=True)
        if k:
            s.arrow(x - 92, 95, x - 81, 95, INK, 2, head=8)
    # the pins of the ring now stand where the star has its dots: pin i at the place of its partner
    assert [names.index(v) + 1 for v in '12345'] == [1, 3, 5, 2, 4]
    return s


def three(t, num):
    s = Sheet(700, 290)
    for k, (lines, words) in enumerate(zip((PRISM, WELLS, HEXAGON), t['plates'], strict=True)):
        x = 120 + 230 * k
        plate(s, x - 105, 12, 210, 226)
        if k == 1:
            at = {v: (x - 72 + 72 * (i % 3), 60 if i < 3 else 190) for i, v in enumerate('uvwxyz')}
        else:
            at = circle(x, 125, 84, '123654' if k == 0 else '123456')
        graph(s, at, lines, 16, 3)
        s.text(x, 268, words, bold=True)
    return s


def after(t, num):
    s = Sheet(700, 320)
    at = circle(180, 165, 128, '123') | circle(180, 165, 48, '456')
    mark = {a + b for tri in triangles(PRISM) for a, b in combinations(tri, 2)}
    assert len(mark) == 6
    graph(s, at, PRISM, 16, 3.5, mark)
    s.text(180, 300, t['two'], bold=True)
    at = {v: (430 + 90 * (int(v) - 1) // 2 if v in '135' else 430 + 90 * (int(v) - 2) // 2, 65 if v in '135' else 210) for v in '123456'}
    graph(s, at, HEXAGON, 16)
    s.text(520, 300, t['rows'], bold=True)
    return s


def gases(t, num):
    s = Sheet(700, 300)
    spots = {0: [(0, -60), (0, 60), (-60, 0)], 1: [(0, -60), (0, 60)], 2: [(0, -60), (0, 60)], 3: [(0, -60), (0, 60), (60, 0)]}
    draw_gas(s, [(80 + 72 * i, 130) for i in range(4)], spots, BUTANE)
    s.text(188, 275, t['gas'][0], bold=True)
    mid = (530, 150)
    ends = [(mid[0] + 85 * sin(a), mid[1] - 85 * cos(a)) for a in (0, 2 * pi / 3, 4 * pi / 3)]
    out = {0: [(0, 58)]}
    for i, a in enumerate((0, 2 * pi / 3, 4 * pi / 3), 1):
        out[i] = [(50 * sin(a + q), -50 * cos(a + q)) for q in (-1.35, 0, 1.35)]
    draw_gas(s, [mid, *ends], out, ISOBUTANE)
    s.text(530, 275, t['gas'][1], bold=True)
    return s


def draw_gas(s, carbons, spots, lines):
    at, top = dict(enumerate(carbons)), 4
    for c in range(4):
        for dx, dy in spots[c]:
            at[top] = (carbons[c][0] + dx, carbons[c][1] + dy)
            top += 1
    assert top == 14
    for a, b in gas(lines)[1]:
        s.line(*at[a], *at[b], ORANGE if b < 4 else INK, 5 if b < 4 else 2.5)
    for v, (x, y) in at.items():
        if v < 4:
            s.dot(x, y, CARBON, 16, 'C')
        else:
            s.dot(x, y, '#fff', 10)
            s.ring(x, y, 10, colour=INK, width=1.8, dash='')
            s.text(x, y + 5, 'H', size=14)


def eight(t, num):
    s = Sheet(700, 270)
    boxes = [(12, 14, 160, 116, [()], 'none'), (184, 14, 504, 116, [('12',), ('13',), ('23',)], 'one'),
             (12, 142, 504, 116, [('12', '13'), ('12', '23'), ('13', '23')], 'pair'), (528, 142, 160, 116, [('12', '13', '23')], 'full')]
    for x, y, w, h, maps, words in boxes:
        s.rect(x, y, w, h, '#fbf8f1', GREY, 1.5, r=8)
        s.text(x + w / 2, y + h - 8, t[words], size=15)
        for i, lines in enumerate(maps):
            mx = x + w / 2 + (i - (len(maps) - 1) / 2) * 160
            graph(s, {'1': (mx, y + 22), '2': (mx + 40, y + 72), '3': (mx - 40, y + 72)}, lines, 13, 3)
    return s


def road(t, num):
    s = Sheet(700, 96)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((counter, moved, three, after, gases, eight, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
