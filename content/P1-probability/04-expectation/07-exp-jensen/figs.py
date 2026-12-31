"""The six pictures of P1 4.7, drawn from the panes, the wind and the curves in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import square, stick

GLASS = '#cfe6f2'
TEXT = {
    'en': dict(
        real='what really broke', dream='calculated by the first clerk', sums=['1 + 9 = 10 pennies', '4 + 4 = 8 pennies'],
        mean='mean of the prices: 5', curve='on the curve: 4', side='side', price='price',
        stick='the stick', bowl='the bowl', touch='touches at the mean',
        speed='speed in kilometres an hour', time='hours', times=['mean time 3 h', 'at the mean speed 2 h 40 min'],
        cube=['a hill: the line runs below', 'a bowl: the line runs above'],
        road=[('Two clerks', 'four pennies or five?'), ('Up and down', '5 more, 3 less'), ('A curved price', 'the line runs above'),
              ('A stick below', 'no weight lies below it'), ('Bowl or hill', 'the direction turns'), ('Mean last', 'calculate first, then weigh')],
        titles=['The glazier with a pane of side 1 and a pane of side 3, and below two panes of side 2',
                'The curve of the square with the points (1, 1) and (3, 9). The middle of their line is at 5, the curve at 4',
                'The curve of the square and the line 4x minus 4, which touches it at 2. At 1 and 3 the curve is higher',
                'The curve 12/x with the points (3, 4) and (6, 2). At 4.5 the line has the height 3, the curve 2.67',
                'Twice the curve of the cube. From -3 to -1 the line lies below the curve, from 1 to 3 above it',
                'Six steps from two clerks to the rule: mean last']),
    'vi': dict(
        real='kính vỡ thật', dream='kính theo người thư ký thứ nhất', sums=['1 + 9 = 10 xu', '4 + 4 = 8 xu'],
        mean='trung bình của hai giá: 5', curve='trên đường cong: 4', side='cạnh', price='giá',
        stick='chiếc gậy', bowl='cái bát', touch='chạm ở chỗ trung bình',
        speed='tốc độ, ki-lô-mét một giờ', time='giờ', times=['thời gian trung bình: 3 giờ', '2 giờ 40 phút ở tốc độ 4,5'],
        cube=['ngọn đồi: đoạn thẳng nằm dưới', 'cái bát: đoạn thẳng nằm trên'],
        road=[('Hai thư ký', 'bốn xu hay năm xu?'), ('Lên và xuống', 'thêm 5, bớt 3'), ('Đường cong giá', 'đoạn thẳng nằm trên'),
              ('Gậy ở dưới', 'không quả cân nào thấp hơn'), ('Bát hay đồi', 'dấu đổi chiều'), ('Trung bình để sau', 'tính trước rồi mới cân')],
        titles=['Bác thợ lắp kính với tấm cạnh 1 và tấm cạnh 3, bên dưới là hai tấm cạnh 2',
                'Đường cong bình phương với các điểm (1; 1) và (3; 9). Điểm giữa đoạn thẳng cao 5, đường cong cao 4',
                'Đường cong bình phương và đường thẳng 4x trừ 4 chạm nó tại 2. Tại 1 và 3 đường cong cao hơn',
                'Đường cong 12/x với các điểm (3; 4) và (6; 2). Tại 4,5 đoạn thẳng cao 3, đường cong cao 2,67',
                'Hai lần đường cong lập phương. Từ -3 đến -1 đoạn thẳng nằm dưới, từ 1 đến 3 nằm trên',
                'Sáu bước, từ hai người thư ký tới quy tắc: trung bình để sau cùng']),
}


def pane(s, x, y, side, u, dash=False):
    """A square pane with its square spans; (x, y) is its lower left corner."""
    w = side * u
    s.rect(x, y - w, w, w, GLASS, None, opacity=.45 if dash else .9)
    for k in range(1, side):
        s.line(x + k * u, y - w, x + k * u, y, '#ffffff', 2)
        s.line(x, y - k * u, x + w, y - k * u, '#ffffff', 2)
    for a, b, c, d in ((x, y, x + w, y), (x + w, y, x + w, y - w), (x + w, y - w, x, y - w), (x, y - w, x, y)):
        s.line(a, b, c, d, GREY if dash else INK, 1.8, '6 5' if dash else '')


def panes(t, num):
    s = Sheet(700, 330)
    s.add(kit.person(('bernard', dict(coat='#7a5230', hair='#c9c2b4')), 78, 292, 1.35, 1, 10))
    u = 44
    pane(s, 200, 170, 1, u)
    pane(s, 290, 170, 3, u)
    pane(s, 200, 305, 2, u, True)
    pane(s, 330, 305, 2, u, True)
    for y, name, total, colour in ((92, t['real'], t['sums'][0], BLUE), (250, t['dream'], t['sums'][1], ORANGE)):
        s.text(450, y, name, at='start', size=15)
        s.text(450, y + 26, total, colour, at='start', bold=True)
    return s


def axes(s, x0, y0, ux, uy, xs, ys, num, names):
    s.line(x0 - 8, y0, x0 + max(xs) * ux + 34, y0, INK, 1.8)
    s.line(x0, y0 + 8, x0, y0 - max(ys) * uy - 24, INK, 1.8)
    for v in xs:
        s.line(x0 + v * ux, y0 - 4, x0 + v * ux, y0 + 4, INK, 1.4)
        s.text(x0 + v * ux, y0 + 23, num(v), size=15)
    for v in ys:
        s.line(x0 - 4, y0 - v * uy, x0 + 4, y0 - v * uy, INK, 1.4)
        s.text(x0 - 10, y0 - v * uy + 5, num(v), at='end', size=15)
    s.text(x0 + max(xs) * ux + 42, y0 + 5, names[0], GREY, at='start', size=15)
    s.text(x0 + 10, y0 - max(ys) * uy - 14, names[1], GREY, at='start', size=15)
    return lambda x, y: (x0 + x * ux, y0 - y * uy)


def line2(t, num):
    s = Sheet(700, 370)
    p = axes(s, 130, 320, 130, 28, (1, 2, 3), (1, 4, 5, 9), num, (t['side'], t['price']))
    for h in (4, 5):
        s.line(*p(0, h), *p(2, h), PALE, 1.5)
    s.line(*p(2, 0), *p(2, 5), GREY, 1.4, '5 5')
    s.curve([p(k / 20, square(k / 20)) for k in range(65)], BLUE, 3)
    s.line(*p(1, 1), *p(3, 9), ORANGE, 2.5)
    for x in (1, 3):
        s.dot(*p(x, square(x)), BLUE, 7)
    s.dot(*p(2, 5), ORANGE, 7)
    s.dot(*p(2, 4), BLUE, 7)
    x, y = p(2, 5)
    s.text(x - 14, y - 12, t['mean'], ORANGE, at='end', bold=True)
    x, y = p(2, 4)
    s.text(x + 16, y + 16, t['curve'], BLUE, at='start', bold=True)
    return s


def below(t, num):
    s = Sheet(700, 370)
    p = axes(s, 130, 320, 130, 28, (1, 2, 3), (1, 4, 8, 9), num, (t['side'], t['price']))
    s.curve([p(k / 20, square(k / 20)) for k in range(65)], BLUE, 3)
    s.line(*p(.8, stick(.8)), *p(3.25, stick(3.25)), '#8a5a2b', 3)
    for x in (1, 3):
        s.line(*p(x, stick(x)), *p(x, square(x)), GREY, 2, '4 3')
        s.dot(*p(x, square(x)), BLUE, 7)
        s.dot(*p(x, stick(x)), '#8a5a2b', 6)
    s.dot(*p(2, 4), ORANGE, 5)
    x, y = p(2, 4)
    s.text(x - 16, y - 14, t['touch'], ORANGE, at='end', bold=True)
    s.text(p(2.5, 0)[0] + 16, p(0, 5.4)[1], t['stick'], '#8a5a2b', at='start', bold=True)
    s.text(p(.45, 0)[0], p(0, 1.05)[1], t['bowl'], BLUE, bold=True)
    return s


def postman(t, num):
    s = Sheet(700, 360)
    p = axes(s, 90, 300, 72, 52, (3, 4.5, 6), (2, 3, 4), num, ('', t['time']))
    s.text(p(4.5, 0)[0], 346, t['speed'], GREY, size=15)
    s.curve([p(k / 10, 120 / k) for k in range(26, 72)], BLUE, 3)
    s.line(*p(3, 4), *p(6, 2), ORANGE, 2.5)
    s.line(*p(4.5, 0), *p(4.5, 3), GREY, 1.4, '5 5')
    s.line(*p(0, 3), *p(4.5, 3), PALE, 1.5)
    for v in (3, 6):
        s.dot(*p(v, 12 / v), BLUE, 7)
    s.dot(*p(4.5, 3), ORANGE, 7)
    s.dot(*p(4.5, 12 / 4.5), BLUE, 7)
    x, y = p(4.5, 3)
    s.text(x + 14, y - 12, t['times'][0], ORANGE, at='start', bold=True)
    s.line(x + 5, p(0, 12 / 4.5)[1] + 5, x + 42, 226, BLUE, 1.2)
    s.text(x + 14, 243, t['times'][1], BLUE, at='start', bold=True, size=15)
    return s


def cube(t, num):
    s = Sheet(700, 350)
    for x0, xs, k in ((290, (-3, -2, -1), 0), (400, (1, 2, 3), 1)):
        y0 = 60 if k == 0 else 280
        u, h = 80, 8

        def p(x, y, x0=x0, y0=y0):
            return x0 + x * 80, y0 - y * 8
        s.line(x0 + (min(xs) - .3) * u if k == 0 else x0 - 10, y0, x0 + (10 if k == 0 else 3.3 * u), y0, INK, 1.8)
        s.line(x0, y0 - (12 if k == 0 else 27 * h), x0, y0 + (27 * h if k == 0 else 12), INK, 1.8)
        for v in xs:
            s.line(x0 + v * u, y0 - 4, x0 + v * u, y0 + 4, INK, 1.4)
            s.text(x0 + v * u, y0 + (-12 if k == 0 else 23), num(v), size=15)
        for v in (10, 20):                                                       # a scale on the upright axis
            w = v if k else -v
            s.line(p(0, w)[0] - 4, p(0, w)[1], p(0, w)[0] + 4, p(0, w)[1], INK, 1.4)
            s.text(p(0, w)[0] + (-10 if k else 10), p(0, w)[1] + 5, num(w), at='end' if k else 'start', size=15)
        s.curve([p(j / 20 * (1 if k else -1), (j / 20) ** 3 * (1 if k else -1)) for j in range(61)], BLUE, 3)
        a, b = xs[0], xs[2]
        s.line(*p(a, a ** 3), *p(b, b ** 3), ORANGE, 2.5)
        m = xs[1]
        for v in (a, b):
            s.dot(*p(v, v ** 3), BLUE, 6)
        s.dot(*p(m, (a ** 3 + b ** 3) / 2), ORANGE, 7)
        s.dot(*p(m, m ** 3), BLUE, 7)
        x, y = p(m, m ** 3)
        s.text(x + (12 if k else -12), y + (20 if k else -6), num(m ** 3), BLUE, at='start' if k else 'end', bold=True)
        x, y = p(m, (a ** 3 + b ** 3) / 2)
        s.text(x - 14 if k else x + 14, y + (-6 if k else 16), num((a ** 3 + b ** 3) / 2), ORANGE, at='end' if k else 'start', bold=True)
        s.text(175 if k == 0 else 530, 334, t['cube'][k], size=15)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((panes, line2, below, postman, cube, way)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
