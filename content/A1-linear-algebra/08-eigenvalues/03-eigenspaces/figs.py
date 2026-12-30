"""Pictures of A1 8.3: doors with numbers, dough that is pulled, a plane that is not the floor, and quiet axes."""
from math import cos, pi, radians, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import DOUGH, go

TEXT = {
    'en': dict(doors=['y = x', 'y = −x', 'nobody'], mat='the zero vector', before='before', after='after', candle='5 times', cinnamon='2 times on the floor',
               one='one family: 2 and 2', two='two families: 2 and 5', goes='goes in', out='comes out', floor='seen from above', side='seen from the side',
               plane='x + y + z = 0', p1='eigenvalue 1', one10='along (1, −1, 0)', one01='along (1, 0, −1)', line='line of (1, 1, 1)', p4='eigenvalue 4',
               plate='plate: 1 + 2', brick='brick: 1 + 1 + 1', upright='upright', inside='every line in the plate',
               road=[('A number λ', 'from the equation'), ('Solve', '(A − λI)v = 0'), ('More than zero?', 'if not, λ was wrong'),
                     ('Eigenspace', 'all solutions, with zero'), ('Dimension', 'count the directions')],
               titles=['Three doors with the numbers 3, 1 and 2, and Oliver with a clipboard', 'A cube of dough becomes a tower, twice as wide and five times as high',
                       'A sum in one family and a sum over two families', 'A plane through the origin and the line that stands on it',
                       'A round plate and a brick with their quiet axes', 'The road from an eigenvalue to its dimension']),
    'vi': dict(doors=['y = x', 'y = −x', 'không có ai'], mat='vector 0', before='trước', after='sau', candle='gấp 5', cinnamon='trên sàn: gấp 2',
               one='cùng nhà: 2 và 2', two='khác nhà: 2 và 5', goes='đi vào', out='đi ra', floor='nhìn từ trên xuống', side='nhìn từ bên cạnh',
               plane='x + y + z = 0', p1='trị riêng 1', one10='hướng (1; −1; 0)', one01='hướng (1; 0; −1)', line='đường thẳng chứa (1; 1; 1)', p4='trị riêng 4',
               plate='cái đĩa: 1 + 2', brick='viên gạch: 1 + 1 + 1', upright='vuông góc', inside='mọi đường trong mặt đĩa',
               road=[('Một số λ', 'lấy từ phương trình'), ('Giải hệ', '(A − λI)v = 0'), ('Khác vector 0?', 'nếu không, λ bị nhầm'),
                     ('Không gian riêng', 'cả vector 0 nữa'), ('Số chiều', 'đếm số hướng')],
               titles=['Ba cánh cửa mang số 3, 1, 2 và Oliver cầm tấm bìa kẹp giấy', 'Khối bột vuông thành cái tháp rộng gấp đôi, cao gấp năm',
                       'Một tổng trong cùng một nhà và một tổng của hai nhà', 'Một mặt phẳng qua gốc tọa độ và đường thẳng vuông góc với nó',
                       'Cái đĩa tròn và viên gạch cùng các trục quay êm', 'Con đường từ một trị riêng đến số chiều']),
}


def corridor(t, num):
    s = Sheet(700, 340)
    s.line(10, 290, 690, 290, INK, 2)
    s.add(person('oliver', 75, 290, 1.1))
    s.rect(98, 214, 30, 38, '#c9a36b', INK, r=2)
    s.rect(102, 220, 22, 29, '#fff')
    for k in range(4):
        s.line(105, 225 + 6 * k, 120, 225 + 6 * k, GREY, 1)
    crowd = [(-36, 24, 26), (0, 40, 30), (36, 22, -18), (-30, 84, -34), (8, 98, 24), (38, 74, 20), (-36, 150, 26), (2, 160, -24), (36, 132, 28), (30, 186, 18)]
    for i, (name, turn) in enumerate((('3', 1), ('1', -1), ('2', 0))):
        x = 235 + 178 * i
        s.rect(x - 62, 66, 124, 224, SAND, INK, 2, r=4)
        s.dot(x, 40, INK, 18, name)
        if turn:
            for dx, dy, size in crowd:
                c, y = size * .5, 80 + dy
                s.arrow(x + dx - c, y + turn * c, x + dx + c, y - turn * c, ORANGE if turn == 1 else BLUE, 3)
        else:
            s.poly([(x - 40, 284), (x + 40, 284), (x + 30, 262), (x - 30, 262)], fill='#c9b48a', stroke=INK, width=1)
            s.dot(x, 273, INK, 5)
            s.text(x, 246, t['mat'], size=14)
        s.text(x, 318, t['doors'][i], bold=True)
    return s


def dough(t, num):
    s, u = Sheet(700, 400), 52

    def block(x0, y0, m, words):
        def at(v):
            x, y, z = go(m, v)
            return x0 + (x + .5 * y) * u, y0 - (z + .32 * y) * u
        o, a, b, ab = at((0, 0, 0)), at((1, 0, 0)), at((0, 1, 0)), at((1, 1, 0))
        o2, a2, b2, ab2 = at((0, 0, 1)), at((1, 0, 1)), at((0, 1, 1)), at((1, 1, 1))
        s.poly([o, a, ab, b], fill='#e3cfa0')
        s.poly([o2, a2, ab2, b2], fill='#efe0bb', opacity=.55)
        s.poly([o, a, a2, o2], fill='#efe0bb', opacity=.45)
        s.poly([a, ab, ab2, a2], fill='#d9c08a', opacity=.45)
        for p, q in ((o, a), (a, ab), (o2, a2), (a2, ab2), (ab2, b2), (b2, o2), (a, a2), (ab, ab2)):
            s.line(*p, *q, INK, 1.4)
        for p, q in ((o, b), (b, ab), (b, b2)):
            s.line(*p, *q, GREY, 1.2, '4 4')
        for v in ((1, 0, 0), (0, 1, 0), (1, 1, 0)):
            s.arrow(*o, *at(v), BLUE, 3.5)
        s.arrow(*o, *o2, ORANGE, 3.5)
        s.text(x0 + .7 * u * (m[0][0]), y0 + 32, words, bold=True)
    block(90, 345, ((1, 0, 0), (0, 1, 0), (0, 0, 1)), t['before'])
    block(340, 345, DOUGH, t['after'])
    s.text(328, 215, t['candle'], at='end')
    s.text(512, 332, t['cinnamon'], at='start')
    s.arrow(205, 310, 300, 310, INK, 2)
    return s


def sums(t, num):
    s, u = Sheet(700, 370), 47
    for x0, k, how, view in ((110, 2, t['one'], t['floor']), (450, 5, t['two'], t['side'])):
        def at(x, y, x0=x0):
            return x0 + x * u, 290 - y * u
        s.line(*at(-.4, 0), *at(3, 0), GREY, 1.2)
        s.line(*at(0, -.4), *at(0, 5.2 if k == 5 else 3), GREY, 1.2)
        s.line(*at(0, 0), *at(2.9, 2.9), GREY, 1.2, '4 4')
        for v in ((1, 0), (0, 1), (1, 1)):
            s.arrow(*at(0, 0), *at(2 * v[0], k * v[1]), ORANGE, 5)
        for v in ((1, 0), (0, 1), (1, 1)):
            s.arrow(*at(0, 0), *at(*v), BLUE, 2.5)
        s.text(x0 + 60, 335, how, bold=True)
        s.text(x0 + 60, 357, view, size=14)
    s.arrow(250, 50, 295, 50, BLUE, 2.5)
    s.text(305, 55, t['goes'], at='start', size=15)
    s.arrow(250, 78, 295, 78, ORANGE, 5)
    s.text(305, 83, t['out'], at='start', size=15)
    return s


def view(x0, y0, u, a=70, e=22):
    """A parallel view of space. a turns the picture round the upright axis, e is the height of the eye."""
    a, e = radians(a), radians(e)

    def at(x, y, z):
        return x0 + u * (x * cos(a) + y * sin(a)), y0 - u * (-x * sin(a) * sin(e) + y * cos(a) * sin(e) + z * cos(e))
    return at


def purse(t, num):
    s = Sheet(700, 400)
    at = view(320, 235, 62)
    for v, name in (((3.1, 0, 0), 'x'), ((0, 2.9, 0), 'y'), ((0, 0, 2.7), 'z')):
        s.arrow(*at(0, 0, 0), *at(*v), GREY, 1.5, head=9)
        s.text(at(*v)[0] + (12 if name != 'x' else -12), at(*v)[1] + (5 if name != 'x' else 12), name, italic=True)
    e1, e2 = (1 / 2 ** .5, -1 / 2 ** .5, 0), (1 / 6 ** .5, 1 / 6 ** .5, -2 / 6 ** .5)
    r = 2.6
    ring = [at(*(r * (cos(k * pi / 36) * a + sin(k * pi / 36) * b) for a, b in zip(e1, e2, strict=True))) for k in range(72)]
    s.line(*at(-1.7, -1.7, -1.7), *at(0, 0, 0), ORANGE, 2.5, '7 5')
    s.poly(ring, fill=BLUE, stroke=BLUE, width=1.5, opacity=.2)
    for v, name, x, y, how in (((1, -1, 0), t['one10'], 150, 352, 'end'), ((1, 0, -1), t['one01'], 470, 352, 'start')):
        tip = at(*(1.35 * c for c in v))
        s.arrow(*at(0, 0, 0), *tip, BLUE, 3.5)
        s.text(x, y, name, at=how)
        s.line(x + (6 if how == 'end' else -6), y - 6, tip[0] + (-4 if how == 'end' else 7), tip[1] + 3, GREY, 1)
    s.arrow(*at(0, 0, 0), *at(1.75, 1.75, 1.75), ORANGE, 3.5)
    s.dot(*at(0, 0, 0), INK, 4.5)
    x, y = at(1.75, 1.75, 1.75)
    s.text(x + 16, y + 2, t['line'], at='start', bold=True)
    s.text(x + 16, y + 24, t['p4'], at='start')
    s.text(30, 60, t['plane'], at='start', bold=True)
    s.text(30, 82, t['p1'], at='start')
    s.line(95, 92, 222, 210, GREY, 1)
    return s


def bodies(t, num):
    s = Sheet(700, 360)
    at = view(170, 185, 100, 70, 28)
    ring = [at(cos(k * pi / 36), sin(k * pi / 36), 0) for k in range(72)]
    s.line(*at(0, 0, -1.1), *at(0, 0, 0), ORANGE, 3)
    s.poly(ring, fill='#dfe6ee', stroke=INK, width=1.5)
    for k in range(6):
        c, d = 1.25 * cos(k * pi / 6 + .3), 1.25 * sin(k * pi / 6 + .3)
        s.line(*at(-c, -d, 0), *at(c, d, 0), BLUE, 2)
    s.line(*at(0, 0, 0), *at(0, 0, 1.45), ORANGE, 3)
    s.dot(*at(0, 0, 0), INK, 4.5)
    s.text(at(0, 0, 1.45)[0] + 12, at(0, 0, 1.45)[1] + 12, t['upright'], at='start')
    s.text(170, 312, t['inside'])
    s.text(170, 340, t['plate'], bold=True)
    at = view(520, 175, 62, 70, 28)
    a, b, c = 1, 1.5, .5  # half of the edges 2, 3 and 1

    def corner(i, j, k):
        return at(a * i, b * j, c * k)
    for v in ((2.3, 0, 0), (0, 2.4, 0), (0, 0, 1.9)):
        s.line(*at(*(-x for x in v)), *at(*v), ORANGE, 3, '7 5')
    s.poly([corner(1, -1, -1), corner(1, 1, -1), corner(1, 1, 1), corner(1, -1, 1)], fill='#d58f6c', stroke=INK, width=1.4)
    s.poly([corner(1, -1, 1), corner(1, 1, 1), corner(-1, 1, 1), corner(-1, -1, 1)], fill='#e6ae90', stroke=INK, width=1.4)
    s.poly([corner(1, -1, -1), corner(1, -1, 1), corner(-1, -1, 1), corner(-1, -1, -1)], fill='#b9714f', stroke=INK, width=1.4)
    for p, q in (((a, 0, 0), (2.3, 0, 0)), ((0, -b, 0), (0, -2.4, 0)), ((0, 0, c), (0, 0, 1.9))):
        s.line(*at(*p), *at(*q), ORANGE, 3)
        s.dot(*at(*p), ORANGE, 4)
    s.text(520, 340, t['brick'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = corridor, dough, sums, purse, bodies, road
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
