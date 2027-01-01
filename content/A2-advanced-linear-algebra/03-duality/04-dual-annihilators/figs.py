"""The six pictures of A2 3.4: a shaft as wide as a pencil, the gauges that show 0 in it, and two planes that meet."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LIST, OTHER, ROOMS, SAME, SHAFT, read, times

GREEN = '#398d76'
NAMES = ['x − y', 'y − z', '3x − y − 2z', 'x + y']
TEXT = {
    'en': dict(
        axes=['x: to the right', 'y: into the rock', 'z: up'], corner='corner', shaft='shaft', ball='(1, 1, 1)', ball2='(2, 2, 2)', listed='on the list', off='not on the list',
        rooms=['the corner', 'the shaft', 'the plane x = y', 'the whole rock'], room='room', list='list', size='dimension',
        one='x − y = 0', two='y − z = 0', near='(1, 0, 0)', far='(3, 2, 2)', shadow='one shadow',
        road=[('The list', 'a + b + c = 0'), ('Room and list', '1 + 2 = 3, 2 + 1 = 3'), ('Two planes', 'x = y and y = z: the shaft'),
              ('One shadow', 'x − y shows 1 and 1'), ('Not perpendicular', '(1, 1) when 1 + 1 = 0'), ('Check digit', '111 gives 1, not 0')],
        titles=['A cube of two metres with its corner at the origin and the shaft on its diagonal, through (1, 1, 1) and (2, 2, 2)',
                'Four dials for the place (1, 1, 1). Three hands stand at 0, the hand of x + y stands at 2',
                'Four bars of length 3, divided between room and list: 0 and 3, 1 and 2, 2 and 1, 3 and 0',
                'In a cube the upright plane x = y and the slanting plane y = z cross in the diagonal, the shaft',
                'The shaft and a line parallel to it through (1, 0, 0) and (3, 2, 2), with the readings of x − y and x + y at both places',
                'Six steps with an example each: the list, room and list, two planes, one shadow, not perpendicular, check digit']),
    'vi': dict(
        axes=['x: sang phải', 'y: vào sâu', 'z: lên cao'], corner='góc vách', shaft='đường hầm', ball='(1; 1; 1)', ball2='(2; 2; 2)', listed='có trong danh sách', off='không vào danh sách',
        rooms=['cái góc', 'đường hầm', 'mặt phẳng x = y', 'cả khối đá'], room='phòng', list='danh sách', size='số chiều',
        one='x − y = 0', two='y − z = 0', near='(1; 0; 0)', far='(3; 2; 2)', shadow='một cái bóng',
        road=[('Danh sách', 'a + b + c = 0'), ('Phòng và danh sách', '1 + 2 = 3, 2 + 1 = 3'), ('Hai mặt phẳng', 'x = y và y = z: đường hầm'),
              ('Một cái bóng', 'x − y chỉ 1 và 1'), ('Khác vuông góc', '(1; 1) khi 1 + 1 = 0'), ('Chữ số kiểm tra', '111 cho 1, không phải 0')],
        titles=['Khối lập phương cạnh hai mét có một đỉnh ở gốc, đường hầm là đường chéo qua (1; 1; 1) và (2; 2; 2)',
                'Bốn mặt số cho điểm (1; 1; 1). Ba kim đứng ở 0, kim của x + y đứng ở 2',
                'Bốn thanh dài 3, chia cho phòng và danh sách: 0 và 3, 1 và 2, 2 và 1, 3 và 0',
                'Trong khối lập phương, mặt phẳng đứng x = y và mặt phẳng nghiêng y = z cắt nhau theo đường chéo, đó là đường hầm',
                'Đường hầm và một đường song song đi qua (1; 0; 0) và (3; 2; 2), kèm số chỉ của x − y và x + y tại hai điểm',
                'Sáu bước, mỗi bước một ví dụ: danh sách, phòng và danh sách, hai mặt phẳng, một cái bóng, khác vuông góc, chữ số kiểm tra']),
}


def space(x0, y0, u):
    """Places in space on the sheet: x to the right, y back, z up."""
    return lambda x, y, z: (x0 + u * (x + .5 * y), y0 - u * (z + .32 * y))


def cube(s, p, n, width=1.2):
    for a in (0, n):
        for b in (0, n):
            hidden = '5 5' if a == n and b == 0 else ''
            s.line(*p(0, a, b), *p(n, a, b), GREY, width, hidden)
            s.line(*p(a, 0, b), *p(a, n, b), GREY, width, '5 5' if a == 0 and b == 0 else '')
            s.line(*p(a, b, 0), *p(a, b, n), GREY, width, '5 5' if a == 0 and b == n else '')


def shaft(t, num):
    s = Sheet(700, 370)
    p = space(170, 320, 92)
    cube(s, p, 2)
    s.arrow(*p(0, 0, 0), *p(2.5, 0, 0), INK, 2)
    s.arrow(*p(0, 0, 0), *p(0, 2.5, 0), INK, 2)
    s.arrow(*p(0, 0, 0), *p(0, 0, 2.5), INK, 2)
    for i, (name, place, dx, dy) in enumerate((('x', (2.5, 0, 0), 12, 5), ('y', (0, 2.5, 0), 12, 2), ('z', (0, 0, 2.5), 0, -10))):
        x, y = p(*place)
        s.text(x + dx, y + dy, name, bold=True)
        s.text(520, 200 + 26 * i, t['axes'][i], at='start')
    s.line(*p(-.3, -.3, -.3), *p(2.4, 2.4, 2.4), ORANGE, 7)
    # the three metres that lead to (1, 1, 1)
    for a, b in (((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 1, 0)), ((1, 1, 0), (1, 1, 1))):
        s.line(*p(*a), *p(*b), BLUE, 3.5)
    for k, name in ((1, 'ball'), (2, 'ball2')):
        x, y = p(*times(k, SHAFT))
        s.dot(x, y, INK, 7)
        s.text(x + (14 if k == 2 else -12), y + (14 if k == 2 else -10), t[name], at='start' if k == 2 else 'end', bold=True)
    x, y = p(2.4, 2.4, 2.4)
    s.text(x + 12, y + 4, t['shaft'], at='start', bold=True)
    x, y = p(0, 0, 0)
    s.text(x - 14, y - 8, t['corner'], at='end')
    return s


def dials(t, num):
    s = Sheet(700, 240)
    for i, (gauge, name) in enumerate(zip([*LIST, OTHER], NAMES, strict=True)):
        x, y, r, shown = 95 + 170 * i, 110, 62, read(gauge, SHAFT)
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SAND}" stroke="#a9873a" stroke-width="6"/>')
        for k in range(-3, 4):
            a = radians(90 - 40 * k)
            s.text(x + (r - 17) * cos(a), y - (r - 17) * sin(a) + 5, num(k), size=14)
        a = radians(90 - 40 * shown)
        s.arrow(x, y, x + 30 * cos(a), y - 30 * sin(a), ORANGE if shown else BLUE, 4)
        s.dot(x, y, INK, 4)
        s.text(x, 30, name, bold=True)
        s.text(x, 204, t['off'] if shown else t['listed'], size=15)
    return s


def bars(t, num):
    s = Sheet(700, 270)
    for x, key, colour in ((300, 'room', ORANGE), (430, 'list', BLUE)):
        s.rect(x, 14, 20, 16, colour, r=3, opacity=.75)
        s.text(x + 28, 28, t[key], at='start', bold=True)
    for i, ((a, b), name) in enumerate(zip(ROOMS, t['rooms'], strict=True)):
        y = 50 + 46 * i
        s.text(218, y + 23, name, at='end')
        s.rect(236, y, 130 * a, 34, ORANGE, r=3, opacity=.75)
        s.rect(236 + 130 * a + (2 if a else 0), y, 130 * b, 34, BLUE, r=3, opacity=.75)
        for x, n in ((236 + 65 * a, a), (236 + 130 * a + 65 * b, b)):
            if n:
                s.text(x, y + 23, num(n), '#fff', bold=True)
    for k in range(4):
        s.text(236 + 130 * k, 254, num(k), GREY, size=14)
    s.text(218, 254, t['size'], GREY, at='end', size=14)
    return s


def planes(t, num):
    s = Sheet(700, 350)
    p = space(200, 305, 105)
    cube(s, p, 2)
    s.poly([p(0, 0, 0), p(2, 2, 0), p(2, 2, 2), p(0, 0, 2)], fill=BLUE, stroke=BLUE, width=2, opacity=.28)
    s.poly([p(0, 0, 0), p(2, 0, 0), p(2, 2, 2), p(0, 2, 2)], fill=GREEN, stroke=GREEN, width=2, opacity=.28)
    s.line(*p(0, 0, 0), *p(2, 2, 2), ORANGE, 7)
    x, y = p(0, 0, 1.2)
    s.text(x - 14, y, t['one'], at='end', bold=True)
    x, y = p(1.6, 0, 0)
    s.text(x, y + 26, t['two'], bold=True)
    x, y = p(2, 2, 2)
    s.text(x + 14, y + 5, t['shaft'], at='start', bold=True)
    return s


def shadow(t, num):
    s = Sheet(700, 410)
    p = space(110, 340, 82)
    s.arrow(*p(0, 0, 0), *p(4.2, 0, 0), GREY, 1.5)
    s.arrow(*p(0, 0, 0), *p(0, 3, 0), GREY, 1.5)
    s.arrow(*p(0, 0, 0), *p(0, 0, 3), GREY, 1.5)
    s.line(*p(-.2, -.2, -.2), *p(2.6, 2.6, 2.6), ORANGE, 6)
    s.line(*p(.9, -.1, -.1), *p(3.5, 2.5, 2.5), INK, 2.5, '8 5')
    x, y = p(2.6, 2.6, 2.6)
    s.text(x - 6, y - 10, t['shaft'], bold=True)
    x, y = p(3.5, 2.5, 2.5)
    s.text(x + 8, y + 4, t['shadow'], at='start', bold=True)
    for place, name in zip(SAME, ('near', 'far'), strict=True):
        x, y = p(*place)
        s.dot(x, y, BLUE, 8)
        y += 26 if name == 'near' else 20
        s.text(x + 18, y, t[name], at='start', bold=True)
        s.text(x + 18, y + 24, f'x − y = {num(read(LIST[0], place))}', at='start')
        s.text(x + 118, y + 24, f'x + y = {num(read(OTHER, place))}', at='start')
    for name, place, dx, dy in (('x', (4.2, 0, 0), 12, 5), ('y', (0, 3, 0), 12, 0), ('z', (0, 0, 3), 0, -10)):
        x, y = p(*place)
        s.text(x + dx, y + dy, name)
    return s


def way(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((shaft, dials, bars, planes, shadow, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
