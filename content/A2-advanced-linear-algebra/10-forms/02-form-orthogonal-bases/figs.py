"""The pictures of A2 10.2: two bent sheets instead of a cross term."""
from sheet import BLUE, INK, ORANGE, PALE, SAND, Sheet, both
from sums import N, floor, steps

TEXT = {
    'en': dict(
        floor='the order', up='(x + 2y)²', down='−3y²', a='(1, 1): 6', b='(1, −1): −2', have='in the order', owe='borrowed',
        judge='the set square: 153°', dial='the dial', first='(1, 0)', second='(−2, 1)', gutter='x + 2y = 0',
        s1='rows and columns\n2 and 3 cleared', s2='row 3 clears\nrow and column 2',
        road=[('Cross term', 'asleep on the rods'), ('Square', 'x + 2y takes 4xy in'), ('Debt', '3y² go back'),
              ('New rods', '(1, 0) and (−2, 1)'), ('No square?', 'walk along the diagonal'), ('Always', 'if 1 + 1 is not 0')],
        titles=['A saddle floor with a high place at (1, 1) and a low place at (1, -1)',
                'A square of side x + 2y cut into x², 2xy twice and four pieces y², three of them borrowed',
                'A sheet bent up plus a sheet bent down makes the saddle floor',
                'The rods (1, 0) and (-2, 1) with an angle of 153 degrees and a dial that shows 0',
                'Three plates: 1 2 3, 2 4 5, 3 5 6, then with cleared first row, then diagonal with 1, 1/3, -3',
                'Six steps from a cross term to a floor without one']),
    'vi': dict(
        floor='đơn đặt hàng', up='(x + 2y)²', down='−3y²', a='(1; 1): 6', b='(1; −1): −2', have='có trong đơn', owe='đi vay',
        judge='ê-ke nói: 153°', dial='máy đo', first='(1; 0)', second='(−2; 1)', gutter='x + 2y = 0',
        s1='dọn các hàng, cột\n2 và 3', s2='hàng 3 dọn\nhàng 2 và cột 2',
        road=[('Số hạng chéo', 'nằm yên trên thước'), ('Bình phương', 'x + 2y ôm trọn 4xy'), ('Món nợ', 'trả lại 3y²'),
              ('Đôi thước mới', '(1; 0) và (−2; 1)'), ('Hết bình phương?', 'đi theo đường chéo'), ('Luôn làm được', 'nếu 1 + 1 khác 0')],
        titles=['Cái nền hình yên ngựa, cao ở (1; 1) và thấp ở (1; -1)',
                'Hình vuông cạnh x + 2y chia thành x², hai mảnh 2xy và bốn mảnh y², ba mảnh trong đó là đi vay',
                'Một tấm uốn lên cộng một tấm uốn xuống thành cái nền hình yên ngựa',
                'Hai cây thước (1; 0) và (-2; 1) làm thành góc 153 độ, và một mặt số chỉ 0',
                'Ba tấm biển: 1 2 3, 2 4 5, 3 5 6, rồi hàng đầu đã dọn, rồi chỉ còn đường chéo 1, 1/3, -3',
                'Sáu bước từ số hạng chéo đến cái nền không còn số hạng chéo']),
}


def mix(a, b, t):
    p, q = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b))
    return '#' + ''.join(f'{round(u + (v - u) * t):02x}' for u, v in zip(p, q, strict=True))


def surface(s, f, ox, oy, unit, rise, reach=N, n=14, low=-8, high=8):
    """The floor z = f(x, y) over a square, drawn from the back to the front. It returns the map to the page."""
    def at(x, y, z=None):
        z = f(x, y) if z is None else z
        return ox + (x + y) * unit * .87, oy + (x - y) * unit * .42 - z * rise
    d = 2 * reach / n
    for i, j in sorted(((i, j) for i in range(n) for j in range(n)), key=lambda c: c[0] - c[1]):
        x, y = -reach + i * d, -reach + j * d
        z = f(x + d / 2, y + d / 2)
        t = max(0, min(1, (z - low) / (high - low)))
        fill = mix('#3f7fbf', '#f4efe6', 2 * t) if t < .5 else mix('#f4efe6', '#e58a2e', 2 * t - 1)
        s.poly([at(x, y), at(x + d, y), at(x + d, y + d), at(x, y + d)], fill, '#8a8a8a', .5)
    return at


def order(t, num):
    s = Sheet(700, 330)
    at = surface(s, floor, 340, 150, 100, 9, high=11, low=-5)
    for dx, dy, name in ((1, 0, 'x'), (0, 1, 'y')):
        s.curve([at(dx * k / 10, dy * k / 10) for k in range(11)], INK, 2)
        x, y = at(1.13 * dx, 1.13 * dy, 1)
        s.text(x + 4, y + 6, name, italic=True, bold=True, size=18)
    for p, name in (((1, 1), t['a']), ((1, -1), t['b'])):
        x, y = at(*p)
        s.dot(x, y, INK, 5)
        end, down = (430, 275) if p[1] < 0 else (560, 200)
        s.line(x, y, end, down, INK, 1.2)
        s.text(end + 6, down + 5, name, at='start', bold=True)
    return s


def square(t, num):
    s, x, y, a, b = Sheet(700, 330), 210, 40, 120, 70
    s.cell(x, y, a, a, 'x²', BLUE, .3)
    for i in range(2):
        s.cell(x + a + i * b, y, b, a, 'xy', BLUE, .16)
        s.cell(x, y + a + i * b, a, b, 'xy', BLUE, .16)
        for j in range(2):
            u, v = x + a + i * b, y + a + j * b
            if i + j == 0:
                s.cell(u, v, b, b, 'y²', BLUE, .3)
            else:
                s.rect(u + 4, v + 4, b - 8, b - 8, 'none', ORANGE, 2.5, 3)
                s.line(u + 8, v + b - 8, u + b - 8, v + 8, ORANGE, 1)
                s.text(u + b / 2 - 12, v + b / 2 - 4, 'y²')
    s.size(x, 30, x + a, 30, '', 0)
    s.text(x + a / 2, 20, 'x')
    s.size(x + a, 30, x + a + 2 * b, 30, '', 0)
    s.text(x + a + b, 20, '2y')
    s.cell(510, 90, 34, 34, '', BLUE, .3)
    s.text(556, 113, t['have'], at='start')
    s.rect(512, 142, 30, 30, 'none', ORANGE, 2.5, 3)
    s.line(516, 168, 538, 146, ORANGE, 1)
    s.text(556, 163, t['owe'], at='start')
    return s


def sheets(t, num):
    s = Sheet(700, 270)
    look = dict(unit=38, rise=3.6, n=10, low=-9, high=16)
    surface(s, lambda x, y: (x + 2 * y) ** 2, 115, 155, **look)
    surface(s, lambda x, y: -3 * y * y, 352, 130, **look)
    surface(s, floor, 585, 145, **look)
    s.text(234, 145, '+', size=28, bold=True)
    s.text(470, 145, '=', size=28, bold=True)
    for x, name in ((115, t['up']), (352, t['down']), (585, t['floor'])):
        s.text(x, 255, name, bold=True, size=17)
    return s


def rods(t, num):
    s = Sheet(700, 270)
    p = s.plane(240, 180, 66, (-3, 2), (-1, 2), num=num)
    s.line(*p(-3, 1.5), *p(2, -1), PALE, 5)
    s.arrow(*p(0, 0), *p(1, 0), ORANGE, 5, head=15)
    s.arrow(*p(0, 0), *p(-2, 1), BLUE, 5, head=15)
    s.arc(*p(0, 0), 34, 0, 153.4, INK, 2)
    s.text(p(1, 0)[0] - 6, p(0, 0)[1] - 14, t['first'], bold=True, at='start')
    s.text(p(-2, 1)[0] + 14, p(0, 1)[1] - 12, t['second'], bold=True, at='start')
    s.text(470, 70, t['judge'], at='start')
    s.ring(496, 130, 26, colour=INK, width=2, dash='')
    s.text(496, 137, num(0), size=20, bold=True)
    s.text(534, 136, t['dial'], at='start', bold=True)
    return s


def plates(t, num):
    s = Sheet(700, 205)
    for k, m in enumerate(steps()):
        s.matrix(24 + 250 * k, 55, [[num(v) if v.denominator == 1 else f'{v.numerator}/{v.denominator}' for v in r] for r in m], 48, 40,
                 lambda i, j, k=k: ((BLUE, .32) if i == j else (SAND, 1)) if k == 2 else ((ORANGE, .3) if min(i, j) == 0 and k == 0 else (SAND, 1)))
        if k:
            x = 250 * k - 76
            s.arrow(x + 12, 115, x + 74, 115, INK, 2.5)
            for i, line in enumerate(t[f's{k}'].split('\n')):
                s.text(x + 44, 20 + 18 * i, line, size=14)
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    for k, picture in enumerate([order(t, num), square(t, num), sheets(t, num), rods(t, num), plates(t, num), road]):
        picture.save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
