"""The six pictures of the workshop of A1 chapter 14, drawn from the numbers of its sums.py."""

from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import AIMED, DRAWER, FORK, IRIS, KINDS, LEAVES, LONG, RIVER, STRAIGHT, WIDE, along, centred, cov, eaten, mean, on_line, scores, unit

GREEN = '#4f8a4c'
COLOURS = (BLUE, ORANGE, GREEN)
WATER, GRASS = '#d5e7ee', '#e3ead6'
TEXT = {
    'en': dict(
        variance='variance', angle='angle of the line', long='length', wide='width', first='first scores', second='second scores', fork='fork', kinds=['teaspoons', 'soup spoons', 'knives'], cm='1 cm',
        gone='part that has gone', guests='guests who have been served', small='smaller and smaller', equal='equal pieces', thousand='1,000', slong='sepal length (cm)', swide='sepal width (cm)', all='all 150 flowers',
        road=[('Arrows', 'ch. 1: add and stretch'), ('Machines', 'ch. 3: they move arrows'), ('Keys', 'ch. 5: other numbers'), ('Lines that stay', 'ch. 8: eigenvectors'), ('Right angles', 'ch. 10: the shadow'), ('Nearest answer', 'ch. 11: least error'), ('Symmetry', 'ch. 12: right-angled axes'), ('Three machines', 'ch. 13: every matrix'), ('The map', 'ch. 14: a garden, flat')],
        days=['the first day', 'the last evening'], oak='oak', reeds='reeds', landing='landing', north='north', oars='oars', river='river', way='boat',
        titles=['Five green points with a line at 20 degrees, five orange shadows on it, and below a scale of angles with nine dots', 'Nine things from a drawer in three groups, two arrows at right angles, and two number lines with the scores',
                'A curve that rises fast and reaches 95 per cent at 59, and a straight line that needs 950', 'The sepals of 150 irises in three kinds of marks, with a rising line through each kind and a nearly level line through all',
                'Nine steps: arrows, machines, keys, lines that stay, right angles, nearest answer, symmetry, three machines, the map', 'Two maps of the river. With the bow due north the boat lands in the reeds, and with the bow to the north-west side it lands at the oak']),
    'vi': dict(
        variance='phương sai', angle='góc của đường thẳng', long='chiều dài', wide='chiều rộng', first='tọa độ thứ nhất', second='tọa độ thứ hai', fork='nĩa', kinds=['thìa cà phê', 'thìa canh', 'dao ăn'], cm='1 cm',
        gone='phần bánh đã hết', guests='số khách đã lấy bánh', small='miếng sau nhỏ hơn miếng trước', equal='các miếng bằng nhau', thousand='1.000', slong='Đài: dài (cm)', swide='Đài: rộng (cm)', all='cả 150 bông',
        road=[('Mũi tên', 'ch. 1: cộng và kéo giãn'), ('Cỗ máy', 'ch. 3: biến đổi mũi tên'), ('Chìa khóa', 'ch. 5: đổi cách ghi số'), ('Đường đứng yên', 'ch. 8: vector riêng'), ('Góc vuông', 'ch. 10: cái bóng'), ('Đáp án gần nhất', 'ch. 11: sai số nhỏ nhất'), ('Đối xứng', 'ch. 12: trục vuông góc'), ('Ba cỗ máy', 'ch. 13: mọi ma trận'), ('Tấm bản đồ', 'ch. 14: khu vườn trên giấy')],
        days=['ngày đầu tiên', 'buổi tối cuối cùng'], oak='cây sồi', reeds='bụi lau', landing='bến thuyền', north='bắc', oars='mái chèo', river='dòng sông', way='thuyền',
        titles=['Năm điểm xanh với một đường thẳng ở góc 20 độ, năm cái bóng màu cam trên đường ấy, và bên dưới là thang góc có chín chấm', 'Chín món đồ trong ngăn kéo chia thành ba nhóm, hai mũi tên vuông góc, và hai trục số ghi các tọa độ',
                'Một đường cong lên nhanh, đạt 95 phần trăm ở số 59, và một đường thẳng phải tới 950', 'Đài hoa của 150 bông diên vĩ với ba loại dấu, mỗi loài có một đường đi lên, còn đường của cả ba loài thì gần như nằm ngang',
                'Chín bước: mũi tên, cỗ máy, chìa khóa, đường đứng yên, góc vuông, đáp án gần nhất, đối xứng, ba cỗ máy, tấm bản đồ', 'Hai bản đồ dòng sông. Mũi thuyền hướng thẳng về bắc thì thuyền vào bụi lau, mũi thuyền chếch về phía tây thì thuyền tới cây sồi']),
}


def mark(s, kind, x, y, r=5):
    """A disc, an open square or a triangle, so that the kinds do not depend on colour alone."""
    c = COLOURS[kind]
    if kind == 0:
        s.dot(x, y, c, r)
    elif kind == 1:
        s.rect(x - r + .5, y - r + .5, 2 * r - 1, 2 * r - 1, '#fff', c, 2)
    else:
        s.poly([(x, y - r - 1), (x + r + 1, y + r), (x - r - 1, y + r)], c)


def widest(t, num):
    s, w = Sheet(700, 400), unit(20)
    p = Plane(350, 132, 29)
    s.line(*p(*(-9 * a for a in w)), *p(*(9 * a for a in w)), INK, 2)
    s.arc(*p(0, 0), 95, 0, 20)
    s.line(*p(0, 0), *p(4.2, 0), GREY, 1.5, '4 4')
    s.text(p(3.75, 0)[0], p(0, .42)[1], '20°', size=15)
    for q, d in zip(centred(LEAVES), scores(LEAVES, w), strict=True):
        s.line(*p(*q), *p(d * w[0], d * w[1]), GREY, 1.6, '5 4')
        s.dot(*p(*q), GREEN, 7)
        s.dot(*p(d * w[0], d * w[1]), ORANGE, 6)
    x, y = lambda a: 90 + a * 3, lambda v: 358 - 9 * v
    s.arrow(x(0), 358, x(0), 262, GREY, 1.5, head=8)
    s.arrow(x(0), 358, 662, 358, GREY, 1.5, head=8)
    for a in (0, 45, 90, 135, 180):
        s.line(x(a), 358, x(a), 363, GREY, 1.5)
        s.text(x(a), 379, f'{a}°', size=14)
    s.text(82, 363, 0, at='end', size=14)
    s.line(x(0) - 5, y(9), x(0), y(9), GREY, 1.5)
    s.text(82, y(9) + 5, 9, at='end', size=14)
    s.text(102, 270, t['variance'], at='start', size=15)
    s.text(690, 397, t['angle'], at='end', size=15)
    for a in (0, 20, 35, 50, 65, 90, 120, 150, 170):
        s.dot(x(a), y(along(cov(LEAVES), unit(a))), ORANGE if a == 20 else BLUE, 5)
    return s


def drawer(t, num):
    s, m = Sheet(700, 420), mean(DRAWER)
    p = Plane(365, 105, 50)
    s.arrow(*p(0, 0), *p(4 * LONG[0], 4 * LONG[1]), INK, 2.5)
    s.arrow(*p(0, 0), *p(1.6 * WIDE[0], 1.6 * WIDE[1]), INK, 2.5)
    s.text(p(3.4, 0)[0], p(0, .05)[1], '1', bold=True)
    s.text(p(.35, 0)[0], p(0, 1.35)[1], '2', bold=True)
    for i, q in enumerate(DRAWER):
        mark(s, i // 3, *p(q[0] - m[0], q[1] - m[1]), 7)
    fork = p(FORK[0] - m[0], FORK[1] - m[1])
    s.ring(*fork, 8, 8, INK, 2, '')
    s.text(fork[0] + 14, fork[1] + 14, t['fork'], at='start', size=15)
    s.size(40, 40, 90, 40)
    s.text(65, 28, t['cm'], size=14)
    s.arrow(40, 182, 90, 182, GREY, 1.5, head=8)
    s.arrow(40, 182, 40, 134, GREY, 1.5, head=8)
    s.text(96, 187, t['long'], at='start', size=14, colour=GREY)
    s.text(50, 145, t['wide'], at='start', size=14, colour=GREY)
    for y, w, name, u, step in ((245, LONG, t['first'], 50, 2), (330, WIDE, t['second'], 150, .5)):
        s.text(40, y - 30, name, at='start', bold=True, size=15)
        s.line(40, y, 680, y, GREY, 1.5)
        for k in range(-2, 3):
            s.line(365 + k * step * u, y, 365 + k * step * u, y + 6, GREY, 1.5)
            s.text(365 + k * step * u, y + 23, num(k * step), size=14)
        for i, d in enumerate(scores(DRAWER, w)):
            mark(s, i // 3, 365 + u * d, y - 9, 6)
        s.ring(365 + u * on_line(FORK, w, DRAWER), y - 9, 7, 7, INK, 2, '')
    for x, k in ((110, 0), (260, 1), (400, 2)):
        mark(s, k, x, 395, 6)
        s.text(x + 14, 400, t['kinds'][k], at='start', size=15)
    s.ring(515, 395, 7, 7, INK, 2, '')
    s.text(530, 400, t['fork'], at='start', size=15)
    return s


def cake(t, num):
    s = Sheet(700, 340)
    x, y = lambda k: 80 + .56 * k, lambda part: 270 - 215 * part
    s.arrow(80, 270, 690, 270, GREY, 1.5, head=8)
    s.arrow(80, 270, 80, 34, GREY, 1.5, head=8)
    s.text(90, 26, t['gone'], at='start', size=15)
    s.text(690, 325, t['guests'], at='end', size=15)
    for part in (0, .5, .95):
        s.text(72, y(part) + 5, f'{num(100 * part)}%', at='end', size=14)
    s.line(80, y(.95), x(1000), y(.95), ORANGE, 1.5, '5 4')
    s.line(75, y(.5), 80, y(.5), GREY, 1.5)
    s.line(80, y(0), x(1000), y(1), GREY, 2.5)
    s.curve([(x(k), y(eaten(k))) for k in range(0, 1001, 4)], BLUE, 3)
    for k, word in ((59, 59), (500, 500), (950, 950)):
        s.line(x(k), 270, x(k), 275, GREY, 1.5)
        s.text(x(k), 292, word, size=14, bold=k != 500)
    for k in (59, 950):
        s.line(x(k), 270, x(k), y(.95), ORANGE, 1.5, '5 4')
        s.dot(x(k), y(.95), ORANGE, 6)
    s.text(x(130), y(.86), t['small'], BLUE, at='start', bold=True, size=15)
    s.text(x(560), y(.42), t['equal'], '#5c6672', at='start', bold=True, size=15)
    return s


def sepals(t, num):
    s = Sheet(700, 400)
    p = Plane(-504, 540, 140, 104)
    x0, y0 = p(4.1, 1.8)
    s.arrow(x0, y0, 672, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, 30, GREY, 1.5, head=8)
    for v in (5, 6, 7, 8):
        s.line(p(v, 0)[0], y0, p(v, 0)[0], y0 + 5, GREY, 1.5)
        s.text(p(v, 0)[0], y0 + 21, v, size=14)
    for v in (2, 3, 4):
        s.line(x0 - 5, p(0, v)[1], x0, p(0, v)[1], GREY, 1.5)
        s.text(x0 - 10, p(0, v)[1] + 5, v, at='end', size=14)
    s.text(x0 + 10, 28, t['swide'], at='start', size=15)
    s.text(690, y0 - 9, t['slong'], at='end', size=15)
    rows = [f[:2] for f in IRIS]
    for k, kind in enumerate(KINDS):
        for i in kind:
            mark(s, k, *p(*rows[i]), 4)

    def trend(points, reach, colour, dash=''):
        """The straight line of the trend: through the average, with the slope covariance / variance."""
        (a, b), ((v, c), _) = mean(points), cov(points)
        s.line(*p(a - reach, b - reach * c / v), *p(a + reach, b + reach * c / v), '#fff', 6)
        s.line(*p(a - reach, b - reach * c / v), *p(a + reach, b + reach * c / v), colour, 3, dash)
    for k, kind in enumerate(KINDS):
        trend([rows[i] for i in kind], .75, COLOURS[k])
    trend(rows, 1.7, INK, '9 6')
    for x, k, name in ((40, 0, 'setosa'), (150, 1, 'versicolor'), (290, 2, 'virginica')):
        mark(s, k, x, 387, 5)
        s.text(x + 13, 392, name, at='start', size=15)
    s.line(420, 387, 462, 387, INK, 3, '9 6')
    s.text(472, 392, t['all'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 335)
    s.road(t['road'])
    return s


def tree(s, x, y):
    s.rect(x - 4, y - 26, 8, 26, '#8a6a48')
    for dx, dy, r in ((-12, -34, 13), (12, -34, 13), (0, -46, 15)):
        s.dot(x + dx, y + dy, '#6f9458', r)


def river(t, num):
    s = Sheet(700, 420)
    for left, day, oars in ((10, t['days'][0], STRAIGHT), (360, t['days'][1], AIMED)):
        p = Plane(left + 130, 330, 2.1)
        s.rect(left, 60, 330, 60, GRASS)
        s.rect(left, 120, 330, 210, WATER)
        s.rect(left, 330, 330, 50, GRASS)
        s.text(left + 165, 24, day, bold=True)
        tree(s, *p(0, 101))
        s.text(p(0, 0)[0] - 34, 92, t['oak'], at='end', size=15)
        for k in range(7):
            x = p(50, 0)[0] + 4 * k - 12
            s.line(x, 124, x + (k % 3 - 1) * 3, 98 - 5 * (k % 2), '#7d8f4e', 2.5)
        s.text(p(50, 0)[0] + 22, 108, t['reeds'], at='start', size=15)
        s.rect(p(0, 0)[0] - 16, 328, 32, 12, '#a5815a')
        s.text(p(0, 0)[0], 360, t['landing'], size=15)
        k = 100 / (oars[1] + RIVER[1])
        bow, end = (k * oars[0], k * oars[1]), (k * (oars[0] + RIVER[0]), 100)
        s.arrow(*p(0, 0), *p(*bow), BLUE, 3)
        s.arrow(*p(*bow), *p(*end), ORANGE, 3)
        s.arrow(*p(0, 0), *p(*end), INK, 3)
        if oars is STRAIGHT:
            s.text(p(0, 0)[0] - 10, 235, t['oars'], BLUE, at='end', bold=True, size=15)
            s.text(p(24, 0)[0], 140, t['river'], ORANGE, bold=True, size=15)
            s.text(p(31, 0)[0], 235, t['way'], at='start', bold=True, size=15)
        else:
            s.text(p(-21, 0)[0], 285, t['oars'], BLUE, at='end', bold=True, size=15)
            s.text(p(-28, 0)[0], 140, t['river'], ORANGE, bold=True, size=15)
            s.text(p(5, 0)[0], 235, t['way'], at='start', bold=True, size=15)
            s.arc(*p(0, 0), 70, 90, 120)
            s.text(p(0, 0)[0] - 22, 252, '30°', size=14)
        s.arrow(left + 296, 210, left + 296, 170, GREY, 1.5, head=8)
        s.text(left + 296, 164, t['north'], size=14)
        s.size(*p(0, -28), *p(50, -28))
        s.text(p(50, 0)[0] + 10, 394, '50 m', at='start', size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((widest, drawer, cake, sepals, road, river), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
