"""The seven pictures of tale 4.1: the plaster mountain, three cuts, the round d, the wheel of directions, and the box."""
import os
import sys
from math import hypot

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mountain import SNOW, STONE, Map, Space, compass, height, hut
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SLOPES, WHEEL, U

TEXT = {
    'en': dict(
        N='N', E='E', plaster='plaster, 40 cm by 40 cm', map='the map, in km', way='way to the east, in km', high='height, in m', climb='300 m', one='1 km',
        label='touches at A', sign=['the round d', 'only one variable moves'], what=['what changes?', 'the height h'], who=['who moves?', 'only x, and y waits'],
        where=['where?', 'at the hut (0, 0)'], result='the slope to the east, here', along='way along the cut, in km', east='to the east', third='along the arrow', length='length 1',
        unit='metres for a kilometre, at the hut', top='area 3 · 3 = 9', side='two plates, each 2 · 3 = 6', taller='the height grows', wider='the side grows', x='x = 2', y='y = 3',
        road=[('Gold sign', 'one number: 300'), ('Cut to the east', 'y waits, slope 300'), ('Cut to the north', 'x waits, slope 300'), ('Third cut', '(0.6, 0.8): slope 420'), ('Wheel', 'from −424 to 424')],
        titles=['A block of plaster with the mountain on it, seen from the southeast, and beside it the map with contour lines and the places A, B and C',
                'The height on the cut through the hut is a curve. A straight line with the slope 300 touches it at A',
                'The sign of the partial derivative of h with respect to x at the place (0, 0), with four remarks',
                'An arrow on the map with the sides 0.6, 0.8 and 1. Beside it two curves that start at the height 1200, and the one along the arrow is steeper',
                'Eight arrows from the hut with their slopes: east 300, northeast 424, north 300, northwest 0, west −300, southwest −424, south −300, southeast 0',
                'Two boxes. On the left a thin plate lies on the top. On the right two thin plates stand at two sides',
                'Five steps: gold sign, cut to the east, cut to the north, third cut, wheel']),
    'vi': dict(
        N='bắc', E='đông', plaster='thạch cao, 40 cm × 40 cm', map='bản đồ, tính bằng km', way='quãng đường về đông, km', high='độ cao, m', climb='300 m', one='1 km',
        label='tiếp xúc tại A', sign=['chữ d tròn', 'chỉ một biến thay đổi'], what=['cái gì thay đổi theo?', 'độ cao h'], who=['biến nào thay đổi?', 'chỉ x, còn y đứng yên'],
        where=['ở đâu?', 'tại nhà gỗ (0; 0)'], result='độ dốc về đông, tại đây', along='quãng đường dọc nhát cắt, km', east='về đông', third='theo mũi tên', length='dài 1',
        unit='mét trên một kilômét, tại nhà gỗ', top='diện tích 3 · 3 = 9', side='hai tấm, mỗi tấm 2 · 3 = 6', taller='chiều cao tăng', wider='cạnh đáy tăng', x='x = 2', y='y = 3',
        road=[('Biển thếp vàng', 'một con số: 300'), ('Cắt về đông', 'y đứng yên: 300'), ('Cắt về bắc', 'x đứng yên: 300'), ('Nhát cắt thứ ba', '(0,6; 0,8): dốc 420'), ('Vòng tám hướng', 'từ −424 đến 424')],
        titles=['Khối thạch cao hình ngọn núi nhìn từ phía đông nam, bên cạnh là bản đồ với các đường mức và ba chỗ A, B, C',
                'Độ cao trên nhát cắt qua căn nhà gỗ là một đường cong. Một đường thẳng có độ dốc 300 tiếp xúc với nó tại A',
                'Ký hiệu đạo hàm riêng của h theo x tại chỗ (0; 0), kèm bốn lời chú',
                'Một mũi tên trên bản đồ với các cạnh 0,6; 0,8 và 1. Bên cạnh là hai đường cong cùng bắt đầu ở độ cao 1200, đường theo mũi tên dốc hơn',
                'Tám mũi tên từ căn nhà gỗ cùng độ dốc: đông 300, đông bắc 424, bắc 300, tây bắc 0, tây −300, tây nam −424, nam −300, đông nam 0',
                'Hai chiếc hộp. Bên trái, một tấm mỏng nằm trên nắp. Bên phải, hai tấm mỏng đứng ở hai bên',
                'Năm bước: biển thếp vàng, cắt về đông, cắt về bắc, nhát cắt thứ ba, vòng tám hướng']),
}
LEVELS = [900, 1000, 1100, 1300, 1400, 1500]


def km(x, y):
    return height(x, y) / 1000


def first(s, t, num):
    q = Space(s, 178, 262, 62, 62, turn=-28, lean=34)
    q.hill(km, (-2, 2), (-2, 2), 22)
    q.wall(km, ((-2, -2), (2, -2)), 0)
    q.wall(km, ((2, -2), (2, 2)), 0, '#c5cace')
    for name, x, y, dx in (('B', 1, 1, 0), ('C', -1, -1, 0)):
        q.dot(x, y, km(x, y), ORANGE if name == 'B' else BLUE, 5)
        q.text((x, y, km(x, y)), name, dx, -10, bold=True)
    q.dot(0, 0, km(0, 0), '#b3261e', 6)
    q.text((0, 0, km(0, 0)), 'A', 0, -12, bold=True)
    s.text(178, 372, t['plaster'], GREY, size=14)
    m = Map(s, 520, 178, 72)
    m.contours(height, LEVELS)
    m.middle()
    for level, x, y in ((1400, 1, 0), (1500, 1, .38), (1200, -1.3, 1.3), (1200, 1.3, -1.3), (1000, -1, 0), (900, -1, -.38)):
        a, b = m.at(x, y)
        s.rect(a - 18, b - 9, 36, 18, SNOW, r=3)
        s.text(a, b + 5, num(level), GREY, size=14)
    m.numbers(range(-2, 3), range(-2, 3), num)
    for name, x, y, c in (('A', 0, 0, '#b3261e'), ('B', 1, 1, ORANGE), ('C', -1, -1, BLUE)):
        m.dot(x, y, c)
        m.text(x, y, name, 13, -8, bold=True)
    compass(s, 627, 364, t, 14)
    s.text(500, 372, t['map'], GREY, size=14)


def axes(s, num, t, x0, y0, unit, v, base, xs, hs, name):
    """Axes for a cut: the way to the right and the height in metres. Returns at(way, height)."""
    def at(x, h):
        return x0 + x * unit, y0 - (h - base) * v
    for h in hs:
        s.line(*at(xs[0], h), *at(xs[-1], h), '#e5e9ec', 1)
        s.text(at(xs[0], h)[0] - 8, at(0, h)[1] + 5, num(h), GREY, at='end', size=14)
    for x in xs:
        s.text(at(x, 0)[0], y0 + 20, num(x), GREY, size=14)
    s.line(*at(xs[0], base), *at(xs[-1], base), GREY, 1.5)
    s.text((at(xs[0], 0)[0] + at(xs[-1], 0)[0]) / 2, y0 + 42, name, size=14)
    return at


def second(s, t, num):
    # 130 points for a kilometre, and three times as much for a height
    at = axes(s, num, t, 360, 330, 130, .39, 900, [-2, -1, 0, 1, 2], [1000, 1200, 1400], t['way'])
    edge = [(x / 50, height(x / 50, 0)) for x in range(-100, 101)]
    s.poly([at(-2, 900), *(at(*q) for q in edge), at(2, 900)], STONE, opacity=.75)
    s.curve([at(*q) for q in edge], INK, 3)
    s.line(*at(-.9, 930), *at(1.2, 1560), BLUE, 2.5)
    s.line(*at(0, 1200), *at(1, 1200), ORANGE, 2, '5 4')
    s.line(*at(1, 1200), *at(1, 1500), ORANGE, 2, '5 4')
    s.text(at(.5, 0)[0], at(0, 1200)[1] + 20, t['one'], size=15)
    s.text(at(1, 0)[0] + 10, at(0, 1440)[1], t['climb'], at='start', size=15, bold=True)
    s.dot(*at(0, 1200), '#b3261e', 6)
    s.text(at(0, 0)[0] - 12, at(0, 1200)[1] - 14, 'A', bold=True)
    s.text(at(0, 0)[0] + 60, at(0, 1480)[1], t['label'], BLUE, at='end', size=15)
    s.text(at(-2, 0)[0] - 8, 54, t['high'], size=14)


def third(s, t, num):
    x, y = 350, 128
    s.text(x - 46, y - 18, '∂h', size=44)
    s.line(x - 82, y, x - 10, y, INK, 2.5)
    s.text(x - 46, y + 44, '∂x', size=44)
    s.text(x + 52, y + 12, '(0; 0)' if t['N'] == 'bắc' else '(0, 0)', size=32)
    notes = [(20, 40, t['sign'], 'start', (190, 48, x - 76, y - 36)), (20, 180, t['who'], 'start', (190, 178, x - 82, y + 34)),
             (680, 40, t['what'], 'end', (500, 44, x - 10, y - 34)), (680, 180, t['where'], 'end', (510, 176, x + 64, y + 24))]
    for a, b, (head, line), side, tip in notes:
        s.text(a, b, head, at=side, bold=True)
        s.text(a, b + 22, line, at=side, size=15)
        s.arrow(*tip, GREY, 1.5, head=8)
    s.text(x, 232, f"= 300: {t['result']}", size=17)


def fourth(s, t, num):
    m = Map(s, 62, 262, 190, (0, 1.1), (0, 1.1))
    m.line((0, 0), (.6, 0), GREY, 2, '5 4')
    m.line((.6, 0), (.6, .8), GREY, 2, '5 4')
    m.arrow((0, 0), (.6, .8), ORANGE, 3.5)
    m.text(.3, 0, num(.6), 0, -8)
    m.text(.6, .4, num(.8), 8, 5, at='start')
    m.text(.05, .64, t['length'], at='start', bold=True)
    m.dot(0, 0, '#b3261e', 6)
    m.text(0, 0, 'A', 12, 22, bold=True)
    m.numbers([0, 1], [1], num)
    compass(s, 300, 92, t, 16)
    at = axes(s, num, t, 420, 290, 200, .6, 1200, [0, .5, 1], [1200, 1300, 1400, 1500], t['along'])
    for f, colour, name, dy, r0 in ((lambda r: height(r, 0), BLUE, t['east'], 34, .68), (lambda r: height(U[0] * r, U[1] * r), ORANGE, t['third'], -14, .55)):
        s.curve([at(r / 40, float(f(r / 40))) for r in range(41)], colour, 3)
        a, b = at(r0, float(f(r0)))
        s.text(a + (8 if dy > 0 else -6), b + dy, name, INK, at='start' if dy > 0 else 'end', size=15)
        s.line(a + (4 if dy > 0 else -4), b + (20 if dy > 0 else -10), a, b + (4 if dy > 0 else -4), colour, 1.5)
    s.text(420, 84, t['high'], size=14)


def fifth(s, t, num):
    x, y, r = 350, 190, 112
    s.ring(x, y, r, r, '#d5dbe0', 1.5)
    for key, (u, v) in WHEEL.items():
        size = hypot(u, v)
        a, b = u / size, -v / size
        slope = SLOPES[key]
        colour = ORANGE if slope > 0 else BLUE if slope < 0 else GREY
        s.arrow(x + 16 * a, y + 16 * b, x + r * a, y + r * b, colour, 2 + abs(slope) / 140, head=13)
        s.text(x + (r + 32) * a, y + (r + 24) * b + 6, num(slope), size=18, bold=True)
    s.dot(x, y, '#b3261e', 7)
    hut(s, 130, 200, 2.2)
    s.text(130, 226, 'A', bold=True)
    compass(s, 590, 190, t, 26)
    s.text(350, 368, t['unit'], GREY, size=15)


def sixth(s, t, num):
    unit, k = 46, .42

    def block(x0, y0, w, d, h, tones, dash=''):
        """A box with the front corner at the lower left. w goes to the right, d to the back, h up."""
        def at(a, b, c):
            return x0 + unit * (a + k * b), y0 - unit * (c + k * .8 * b)
        s.poly([at(0, 0, 0), at(w, 0, 0), at(w, 0, h), at(0, 0, h)], tones[0], INK, 1.5)
        s.poly([at(w, 0, 0), at(w, d, 0), at(w, d, h), at(w, 0, h)], tones[1], INK, 1.5)
        s.poly([at(0, 0, h), at(w, 0, h), at(w, d, h), at(0, d, h)], tones[2], INK, 1.5)
        return at
    plain, bright = (SAND, '#ddd0b8', '#f8f2e6'), ('#f3b27d', '#e89a5c', '#f7c79f')
    # the growth is drawn as 0.25, much thicker than in the text, so that one can see it
    block(50, 206, 3, 3, 2, plain)
    x, y = 50, 206 - 2 * unit
    block(x, y - 12, 3, 3, .25, bright)
    s.text(50 + 1.5 * unit, 228, t['y'], size=15)
    s.text(50 + 1.5 * unit, 206 - unit + 5, t['x'], size=15)
    s.text(150, 256, t['taller'], bold=True)
    s.text(150, 278, t['top'], size=15)
    x0 = 400
    at = block(x0, 206, 3, 3, 2, plain)
    # the plate at the right side and the plate at the front
    a = at(3, 0, 0)
    block(a[0] + 12, a[1], .25, 3, 2, bright)
    block(x0 - 20, 220, 3, .25, 2, bright)
    s.text(x0 - 20 + 1.5 * unit, 220 - unit + 5, t['x'], size=15)
    s.text(x0 - 20 + 1.5 * unit, 240, t['y'], size=15)
    s.text(500, 266, t['wider'], bold=True)
    s.text(500, 288, t['side'], size=15)


def draw(lang, t, num):
    for name, size, picture in (('01', 388, first), ('02', 384, second), ('03', 250, third), ('04', 346, fourth), ('05', 384, fifth), ('06', 306, sixth)):
        s = Sheet(700, size)
        picture(s, t, num)
        s.save(name, lang, t['titles'][int(name) - 1])
    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
