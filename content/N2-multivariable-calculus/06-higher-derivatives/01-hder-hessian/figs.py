"""The seven pictures of N2 6.1, drawn from the slope x^3 y + y^2 and from the twist xy."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import bends, corners, east, f, north

WOOD = '#b9a27e'
TEXT = {
    'en': dict(
        east='EAST', north='NORTH', rope='1 rope = 100 m', m='m', to_east='to the east', to_north='to the north', ropes_east='ropes to the east', ropes_north='ropes to the north',
        first='first piece', second='second piece', climbs='climbs', rest='12 cm more', post='post', ten='10 m', bowl='bend +2: bowl', line='bend 0: straight', hat='bend −2: hat', same='the same slope here',
        slope='slope', old='old board good to within 1', sheet='straight planks', plan='map', level='level', road=[('Height', 'f at each place'), ('Two slopes', 'EAST and NORTH'), ('One step more', 'both slopes change'), ('Four bends', '2 slopes, 2 ways'), ('Hessian matrix', 'four small numbers'), ('New board', 'old + bends × step')],
        titles=['A signpost with the lines EAST 6 and NORTH 5, and beside it two rising lines: 6 metres on one rope to the east, 5 metres on one rope to the north',
                'A map with three signposts: EAST 6 NORTH 5 at (1, 2), EAST 24 NORTH 12 at (2, 2), EAST 9 NORTH 7 at (1, 3)',
                'The ground from ten metres before the post to ten metres behind it. It climbs 0.542 metres and then 0.662 metres, 12 centimetres more',
                'Three curves with the same slope in the middle: one bends up like a bowl, one is straight, one bends down like a hat',
                'The twisted ground of height xy, made of straight planks, and its map with the slopes 0, 1 and 2',
                'A narrow grey field around the post on a map, 17 metres wide from west to east',
                'Six steps: height, two slopes, one step more, four bends, Hessian matrix, new board']),
    'vi': dict(
        east='ĐÔNG', north='BẮC', rope='1 dây = 100 m', m='m', to_east='đi về đông', to_north='đi về bắc', ropes_east='số dây về đông', ropes_north='số dây về bắc',
        first='đoạn đầu', second='đoạn sau', climbs='cao thêm', rest='thêm 12 cm', post='cột', ten='10 m', bowl='độ cong +2: lòng bát', line='độ cong 0: thẳng', hat='độ cong −2: chóp mũ', same='độ dốc ở đây như nhau',
        slope='độ dốc', old='biển cũ sai không quá 1', sheet='những thanh gỗ thẳng', plan='bản đồ', level='nằm ngang', road=[('Độ cao', 'f tại mỗi chỗ'), ('Hai độ dốc', 'ĐÔNG và BẮC'), ('Đi thêm một bước', 'cả hai độ dốc đổi'), ('Bốn độ cong', '2 độ dốc, 2 hướng đi'), ('Ma trận Hesse', 'bốn con số bé'), ('Tấm biển mới', 'cũ + độ cong × bước')],
        titles=['Cột biển ghi ĐÔNG 6 và BẮC 5, bên cạnh là hai đường dốc: cao thêm 6 mét trên một dây về đông, cao thêm 5 mét trên một dây về bắc',
                'Bản đồ với ba tấm biển: ĐÔNG 6 BẮC 5 tại (1; 2), ĐÔNG 24 BẮC 12 tại (2; 2), ĐÔNG 9 BẮC 7 tại (1; 3)',
                'Mặt đất từ mười mét trước cột đến mười mét sau cột. Đoạn đầu cao thêm 0,542 mét, đoạn sau cao thêm 0,662 mét, hơn 12 xentimét',
                'Ba đường có cùng độ dốc ở giữa: một đường cong lên như lòng bát, một đường thẳng, một đường cong xuống như chóp mũ',
                'Mặt đất vặn có độ cao xy dựng bằng những thanh gỗ thẳng, và bản đồ ghi các độ dốc 0, 1 và 2',
                'Một vùng xám hẹp quanh cột trên bản đồ, rộng 17 mét theo chiều đông tây',
                'Sáu bước: độ cao, hai độ dốc, đi thêm một bước, bốn độ cong, ma trận Hesse, tấm biển mới']),
}


def board(s, t, num, x, y, e, n, w=104):
    """A signpost whose foot is at (x, y)."""
    s.rect(x - 4, y - 92, 8, 92, WOOD)
    s.rect(x - w / 2, y - 100, w, 52, SAND, INK, 1.5, 4)
    for k, (word, value) in enumerate(((t['east'], e), (t['north'], n))):
        s.text(x - w / 2 + 9, y - 80 + 22 * k, word, at='start', size=14)
        s.text(x + w / 2 - 9, y - 80 + 22 * k, num(value), at='end', bold=True)


def post(t, num):
    s = Sheet(700, 250)
    board(s, t, num, 95, 215, 6, 5)
    s.line(20, 215, 170, 215, GREY, 1.5)
    for x0, climb, colour, word in ((215, 6, ORANGE, t['to_east']), (460, 5, BLUE, t['to_north'])):
        unit = 170  # one rope; one metre of height is 8 * 170 / 100
        top = 170 - climb * 8 * unit / 100
        s.line(x0, 170, x0 + unit, 170, GREY, 1.5, '5 5')
        s.line(x0, 170, x0 + unit, top, colour, 4)
        s.dot(x0, 170, INK, 5)
        s.size(x0 + unit + 12, 170, x0 + unit + 12, top, f"{climb} {t['m']}")
        s.size(x0, 192, x0 + unit, 192, t['rope'])
        s.text(x0 + unit / 2, 46, word, bold=True)
    return s


def three_boards(t, num):
    s = Sheet(700, 430)
    u, x0, y0 = 170, 90, 370

    def p(x, y):
        return x0 + x * u, y0 - (y - 1) * 130
    for i in range(4):
        s.line(*p(i, 1), *p(i, 3.1), PALE, 1)
        s.text(p(i, 1)[0], y0 + 22, i, '#666', size=14)
    for j in (1, 2, 3):
        s.line(*p(0, j), *p(3, j), PALE, 1)
        s.text(x0 - 14, p(0, j)[1] + 5, j, '#666', at='end', size=14)
    s.text(p(3, 1)[0], y0 + 42, t['ropes_east'], at='end', size=14)
    s.text(40, 66, t['ropes_north'], at='start', size=14)
    s.arrow(*p(1, 2), *(a + b for a, b in zip(p(2, 2), (-10, 0), strict=True)), GREY, 2, '6 5')
    s.arrow(*p(1, 2), *(a + b for a, b in zip(p(1, 3), (0, 10), strict=True)), GREY, 2, '6 5')
    for a, b in ((1, 2), (2, 2), (1, 3)):
        x, y = p(a, b)
        s.dot(x, y, ORANGE if (a, b) == (1, 2) else INK, 6)
        s.rect(x + 14, y - 62, 112, 52, SAND, INK, 1.5, 4)
        for k, (word, value) in enumerate(((t['east'], east(a, b)), (t['north'], north(a, b)))):
            s.text(x + 23, y - 42 + 22 * k, word, at='start', size=14)
            s.text(x + 117, y - 42 + 22 * k, num(value), at='end', bold=True)
    return s


def two_pieces(t, num):
    s = Sheet(700, 330)
    u, v, ox, oy = 2300, 170, 300, 170

    def at(x):
        return ox + (x - 1) * u, oy - (f(x, 2) - 6) * v
    left, mid, right = at(.9), at(1.0), at(1.1)
    on = (right[0], 2 * mid[1] - left[1])
    s.line(*mid, *on, GREY, 1.8, '6 5')
    s.curve([at(.9 + .2 * k / 80) for k in range(81)], BLUE, 4)
    s.line(left[0], left[1], mid[0], left[1], GREY, 1.3, '3 4')
    s.line(mid[0], mid[1], right[0], mid[1], GREY, 1.3, '3 4')
    s.size(mid[0], left[1], *mid)
    s.text(mid[0] + 12, (left[1] + mid[1]) / 2 + 6, f"{t['climbs']} {num(.542, 3)} m", at='start')
    s.size(right[0] + 14, mid[1], right[0] + 14, right[1])
    s.text(right[0] + 26, mid[1] - 18, f"{t['climbs']}", at='start')
    s.text(right[0] + 26, mid[1] + 2, f'{num(.662, 3)} m', at='start')
    s.text(right[0] - 20, right[1] - 12, t['rest'], at='end', bold=True)
    s.line(right[0], right[1], *on, ORANGE, 5)
    for q in (left, mid, right):
        s.dot(*q, INK, 5)
    s.text(mid[0] - 10, mid[1] - 14, t['post'], at='end', bold=True)
    for a, b, word in ((left, mid, t['first']), (mid, right, t['second'])):
        s.size(a[0], 284, b[0], 284, f"{word}, {t['ten']}")
    return s


def shapes(t, num):
    s = Sheet(700, 270)
    for k, (bend, word) in enumerate(((2, t['bowl']), (0, t['line']), (-2, t['hat']))):
        cx, cy, u = 120 + 230 * k, 135, 62
        s.line(cx - 1.45 * u, cy + .75 * u, cx + 1.45 * u, cy - .75 * u, GREY, 1.8, '6 5')
        points = []
        for i in range(61):
            x = -1.2 + 2.4 * i / 60
            points.append((cx + x * u, cy - (.5 * x + bend * x * x / 2 * .5) * u))
        s.curve(points, BLUE if bend >= 0 else ORANGE, 4)
        s.dot(cx, cy, INK, 6)
        s.text(cx, 245, word, bold=True)
    return s


def twist(t, num):
    s = Sheet(700, 360)
    a, b = radians(20), radians(38)

    def at(x, y, z):
        """A drawing in space: x to the right and down, y to the right and up, z up."""
        return 42 + 92 * x * cos(a) + 72 * y * cos(b), 250 + 92 * x * sin(a) - 72 * y * sin(b) - 44 * z
    for j in range(8, -1, -1):
        y = j / 4
        heavy = j % 4 == 0
        s.line(*at(0, y, 0), *at(2, y, 2 * y), ORANGE if heavy else WOOD, 4 if heavy else 2)
    s.line(*at(0, 0, 0), *at(0, 2, 0), INK, 1.5)
    s.line(*at(2, 0, 0), *at(2, 2, 4), INK, 1.5)
    s.line(*at(2, 0, 0), *at(2, 2, 0), GREY, 1.3, '5 5')
    s.line(*at(2, 2, 0), *at(2, 2, 4), GREY, 1.3, '5 5')
    s.line(*at(0, 2, 0), *at(2, 2, 0), GREY, 1.3, '5 5')
    s.text(170, 30, t['sheet'], bold=True)
    x, y = at(1, 0, 0)
    s.text(x - 8, y + 26, t['to_east'], at='end', size=14)
    x, y = at(0, 1.2, 0)
    s.text(x - 6, y - 12, t['to_north'], at='end', size=14)
    x0, y0, u = 395, 290, 105
    s.text(x0 + u, 30, t['plan'], bold=True)
    s.rect(x0, y0 - 2 * u, 2 * u, 2 * u, SAND)
    for j in range(9):
        y = y0 - j * u / 4
        s.line(x0, y, x0 + 2 * u, y, ORANGE if j % 4 == 0 else WOOD, 4 if j % 4 == 0 else 2)
        if j % 4 == 0:
            s.text(x0 + 2 * u + 10, y + 5, f"{t['slope']} {j // 4}", at='start', size=15)
            s.text(x0 - 10, y + 5, j // 4, '#666', at='end', size=14)
    for i in range(3):
        s.text(x0 + i * u, y0 + 22, i, '#666', size=14)
    s.text(x0 + u, y0 + 46, t['ropes_east'], size=14)
    s.text(x0 - 30, 54, t['ropes_north'], at='start', size=14)
    return s


def field(t, num):
    s = Sheet(700, 425)
    u, ox, oy = 170, 250, 200

    def at(x, y):
        return ox + x * u, oy - y * u
    for i in range(-6, 7, 2):
        s.line(*at(i / 5, -1), *at(i / 5, 1), PALE, 1)
    for j in range(-4, 5, 2):
        s.line(*at(-1.2, j / 5), *at(1.2, j / 5), PALE, 1)
    s.poly([at(float(a), float(b)) for a, b in corners()], '#bdbdbd', GREY, 1.5, .8)
    s.line(*at(-1.2, 0), *at(1.2, 0), GREY, 1.5)
    s.line(*at(0, -1), *at(0, 1), GREY, 1.5)
    s.size(*at(-.9, -1.06), *at(.1, -1.06), '100 m')
    s.arrow(*at(1.1, .6), *at(1.1, .95), INK, 2)
    s.text(at(1.1, .6)[0], at(1.1, .6)[1] + 20, t['to_north'], size=14)
    s.dot(*at(0, 0), ORANGE, 7)
    s.text(at(0, 0)[0] + 62, at(0, 0)[1] - 12, t['post'], bold=True)
    a, b, c, d = bends(1, 2)
    s.rect(495, 40, 18, 18, '#bdbdbd', GREY, opacity=.8)
    s.text(520, 55, t['old'], at='start', size=14)
    s.text(590, 120, 'H(1, 2)' if t['m'] and t['east'] == 'EAST' else 'H(1; 2)', bold=True)
    s.matrix(530, 140, [[a, b], [c, d]])
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (post, three_boards, two_pieces, shapes, twist, field, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
