"""The eight pictures of A1 13.2: three machines on wheels, and a cat on a biscuit."""
from math import cos, hypot, pi, radians, sin, sqrt

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LAZY, OUT, SB, STEPS, UB, A, B, S, U, V, flip, go, mul

CRUST, DOUGH, VIOLET = '#8a5a24', '#f0d9ae', '#8a63b0'
ONE = ((1, 0), (0, 1))
BACK = flip(V)
TEXT = {
    'en': dict(
        comma=', ', first='First', second='Second', last='Last', turns='turns', pulls='stretches', left='to the left', right='to the right',
        biscuit='The biscuit', old='The lunch machine', lazy="Oliver's two machines", stage=['Goes in', 'After the first turn', 'After the stretch', 'After the last turn'],
        inn='the arrow goes in here', order=['3. turn', '2. stretch', '1. turn'], table='on the table', room='in the room', full='Full', thin='Reduced', out='comes out', height='height',
        nothing='multiplied by 0', zero='the number 0', two='After turn and stretch', road=[('The plate', 'the numbers of A'), ('Squared lengths', 'the table AᵀA'), ('V and Σ', 'its axes and the roots'),
                                         ('U', 'send v through, divide by σ'), ('Turn, stretch, turn', 'x meets Vᵀ first')],
        titles=['Three machines on wheels. The first turns 45 degrees to the right, the second stretches by 6.71 and 2.24, the last turns 71.6 degrees to the left',
                'The special cross in four stages: slanted, straight, stretched, and turned to its place',
                'A biscuit with a cat, the long leaning cat from the lunch machine, and the cat on his back from two machines, inside the same rim',
                'The arrow (1, 0) in four small planes: (1, 0), (0.71, −0.71), (4.74, −1.58) and (3, 4)',
                'The matrix 3 0 / 4 5 as a product of U, Sigma and V transposed with their numbers',
                'A disc on a table, a stretched disc on the table, and an ellipse that stands at a slant in the room',
                'Blocks of the sizes of U, Sigma and V transposed. In the full form a column of U and a row of Sigma are grey',
                'Five steps: the plate, squared lengths, V and Sigma, U, and the order turn, stretch, turn']),
    'vi': dict(
        comma='; ', first='Máy đầu', second='Máy giữa', last='Máy cuối', turns='xoay', pulls='kéo', left='sang trái', right='sang phải',
        biscuit='Chiếc bánh quy', old='Cỗ máy cũ', lazy='Hai máy của Oliver', stage=['Đi vào', 'Sau máy đầu', 'Sau máy giữa', 'Sau máy cuối'],
        inn='mũi tên đi vào từ đây', order=['3. xoay', '2. kéo', '1. xoay'], table='trên mặt bàn', room='trong không gian', full='Đầy đủ', thin='Rút gọn', out='đi ra', height='độ cao',
        nothing='bị nhân với 0', zero='số 0', two='Sau khi xoay và kéo', road=[('Tấm biển', 'các số của A'), ('Bình phương độ dài', 'bảng AᵀA'), ('V và Σ', 'trục và căn bậc hai'),
                                       ('U', 'cho v qua máy, chia cho σ'), ('Xoay, kéo, xoay', 'x gặp Vᵀ trước tiên')],
        titles=['Ba cỗ máy trên bánh xe. Máy đầu xoay 45 độ sang phải, máy giữa kéo 6,71 và 2,24, máy cuối xoay 71,6 độ sang trái',
                'Chữ thập đặc biệt qua bốn chặng: nghiêng, ngay ngắn, được kéo, và về đúng chỗ',
                'Chiếc bánh có hình con mèo, con mèo cao gầy từ cỗ máy cũ, và con mèo nằm ngửa từ hai cỗ máy, trong cùng một đường viền',
                'Mũi tên (1; 0) trên bốn mặt phẳng nhỏ: (1; 0), (0,71; −0,71), (4,74; −1,58) và (3; 4)',
                'Ma trận 3 0 / 4 5 là tích của U, Sigma và V chuyển vị, có ghi các con số',
                'Hình tròn trên mặt bàn, hình đã kéo trên mặt bàn, và một elip đứng nghiêng trong không gian',
                'Các khối theo kích thước của U, Sigma và V chuyển vị. Ở dạng đầy đủ, một cột của U và một hàng của Sigma có màu xám',
                'Năm bước: tấm biển, bình phương độ dài, V và Sigma, U, rồi thứ tự xoay, kéo, xoay']),
}


def blob(s, m, cx, cy, u, fill=SAND, stroke=INK):
    points = [go(m, (cos(i * pi / 90), sin(i * pi / 90))) for i in range(180)]
    s.poly([(cx + x * u, cy - y * u) for x, y in points], fill, stroke, 2)


def ray(s, p, cx, cy, u, colour, width=3):
    s.arrow(cx, cy, cx + p[0] * u, cy - p[1] * u, colour, width)


def square(s, p, q, cx, cy, d=10):
    a, b = ((v[0] / hypot(*v) * d, -v[1] / hypot(*v) * d) for v in (p, q))
    s.poly([(cx + a[0], cy + a[1]), (cx + a[0] + b[0], cy + a[1] + b[1]), (cx + b[0], cy + b[1])], stroke=INK, width=1.5, closed=False)


def biscuit(s, m, cx, cy, u):
    """The round biscuit with the cat, after the machine m."""
    blob(s, m, cx, cy, u, DOUGH, CRUST)
    (a, b), (c, d) = m
    k = u / 40
    s.add(f'<g transform="matrix({a*k:.4f} {-c*k:.4f} {-b*k:.4f} {d*k:.4f} {cx} {cy})">{cat(5, 30, .95, INK)}</g>')


def wheels(t, num):
    s, y, w, h = Sheet(700, 290), 70, 138, 150
    s.add(person('alice', 32, 268, 1.1, 1, 20))
    s.dot(76, 145, DOUGH, 13)
    s.ring(76, 145, 13, 13, CRUST, 2, '')
    for k, x in enumerate((112, 278, 444)):
        s.rect(x, y, w, h, (BLUE, ORANGE, BLUE)[k], INK, 2, 10, .13)
        for dx in (28, w - 28):
            s.dot(x + dx, y + h + 14, INK, 14)
            s.dot(x + dx, y + h + 14, '#fff', 5)
        s.text(x + w / 2, 30, t[('first', 'second', 'last')[k]], bold=True, size=17)
        s.text(x + w / 2, 54, t['pulls' if k == 1 else 'turns'], size=15)
        cx, cy = x + w / 2, y + 58
        if k == 1:
            s.arrow(cx - 40, cy + 26, cx + 44, cy + 26, ORANGE, 4)
            s.arrow(cx - 40, cy + 26, cx - 40, cy - 22, BLUE, 4)
            s.text(cx + 4, cy + 16, num(S[0][0], 2), size=16, bold=True)
            s.text(cx - 30, cy - 14, num(S[1][1], 2), at='start', size=16, bold=True)
            s.text(cx, y + 130, 'Σ', size=20, bold=True)
        else:
            s.ring(cx, cy, 34, 34, INK, 2, '')
            for a in range(0, 360, 30):
                c, d = cos(radians(a)), sin(radians(a))
                s.line(cx + 29 * c, cy + 29 * d, cx + 34 * c, cy + 29 * d + 5 * d, GREY, 1.5)
            angle = -45 if k == 0 else OUT
            s.line(cx, cy, cx + 30, cy, GREY, 1.5, '4 4')
            s.arrow(cx, cy, cx + 30 * cos(radians(angle)), cy - 30 * sin(radians(angle)), INK, 3)
            s.arc(cx, cy, 16, 0, angle, ORANGE, 2.5)
            s.text(cx + 42, cy + (32 if k == 0 else -24), num(abs(angle), 1 if k else None) + '°', size=15, bold=True)
            s.text(cx, y + 130, 'Vᵀ' if k == 0 else 'U', size=20, bold=True)
        if k != 1:
            s.text(cx, y + h + 54, t['right' if k == 0 else 'left'], size=15)
        if k < 2:
            s.arrow(x + w + 4, y + 75, x + 162, y + 75, INK, 2.5)
    s.arrow(94, 145, 109, 145, INK, 2.5)
    s.arrow(586, 145, 606, 145, INK, 2.5)
    blob(s, A, 650, 145, 11, DOUGH, CRUST)
    s.line(10, y + h + 28, 690, y + h + 28, GREY, 1.5)
    return s


def stages(t, num):
    s, u, y = Sheet(700, 400), 21, 190
    a, b = (sqrt(.5), sqrt(.5)), (-sqrt(.5), sqrt(.5))
    for k, (m, x, scale) in enumerate(((ONE, 55, u), (BACK, 180, u), (mul(S, BACK), 375, u), (A, 615, u))):
        s.text((62, 193, 385, 612)[k], 28, t['stage'][k], size=15, bold=True)
        blob(s, m, x, y, scale)
        p, q = go(m, a), go(m, b)
        ray(s, p, x, y, scale, ORANGE, 4)
        ray(s, q, x, y, scale, BLUE, 4)
        square(s, p, q, x, y)
    s.text(375 + 66, y + 24, num(S[0][0], 2), size=16, bold=True)
    s.text(375 - 10, y - 14, num(S[1][1], 2), size=16, bold=True, at='end')
    s.text(180, y + 60, '45° ↻', size=16)
    s.text(55, y + 60, '45°', size=16)
    s.text(500, y + 100, num(OUT, 1) + '° ↺', size=16)
    for x1, x2 in ((86, 148), (208, 228), (522, 554)):
        s.arrow(x1, y, x2, y, INK, 2.5)
    for x, c, w in ((190, ORANGE, 'v₁ → σ₁u₁'), (380, BLUE, 'v₂ → σ₂u₂')):
        s.arrow(x, 380, x + 30, 380, c, 4)
        s.text(x + 40, 385, w, at='start', size=15)
    return s


def cats(t, num):
    s, y = Sheet(700, 400), 210
    biscuit(s, ONE, 80, y, 40)
    s.text(80, 28, t['biscuit'], bold=True)
    s.arrow(135, y, 190, y, INK, 2.5)
    biscuit(s, A, 300, y, 25)
    s.text(300, 28, t['old'], bold=True)
    s.line(422, 45, 422, 385, PALE, 2)
    biscuit(s, LAZY, 555, y, 25)
    s.text(555, 28, t['lazy'], bold=True)
    return s


def one_arrow(t, num):
    s, u = Sheet(700, 250), 24
    names = []
    for k, (x, low, high, right) in enumerate(((30, -2, 4, 2), (150, -2, 4, 2), (290, -2, 4, 5), (520, -2, 4, 4))):
        y = 150
        for i in range(0, right + 1):
            s.line(x + i * u, y - high * u, x + i * u, y - low * u, PALE, 1)
        for j in range(low, high + 1):
            s.line(x, y - j * u, x + right * u, y - j * u, PALE, 1)
        s.line(x, y, x + right * u + 6, y, GREY, 1.5)
        s.line(x, y - high * u - 6, x, y - low * u, GREY, 1.5)
        p = STEPS[1, 0][k]
        ray(s, p, x, y, u, ORANGE, 4)
        words = f"({num(p[0], None if k in (0, 3) else 2)}{t['comma']}{num(p[1], None if k in (0, 3) else 2)})"
        s.text(x + right * u / 2, 226, words, bold=True)
        s.text(x + right * u / 2, 24, t['stage'][k], size=14)
        names.append(x + right * u)
    for a, b in ((names[0], 150), (names[1], 290), (names[2], 520)):
        s.arrow(a + 16, 176, b - 12, 176, INK, 2.5)
    return s


def numbers(t, num):
    s, y, w, h = Sheet(700, 230), 66, 58, 42

    def two(m):
        return [[num(v, 2) if v else '0' for v in row] for row in m]

    s.matrix(22, y, A, 34, h)
    s.text(116, y + 52, '=', size=22)
    arms = (ORANGE, BLUE)
    s.matrix(146, y, two(U), w, h, lambda i, j: (arms[j], .22))
    s.matrix(292, y, two(S), w, h, lambda i, j: (arms[i], .5) if i == j else (SAND, 1))
    s.matrix(438, y, two(BACK), w, h, lambda i, j: (arms[i], .22))
    s.matrix(640, y, [['x'], ['y']], 34, h)
    s.arrow(622, y + 45, 574, y + 45, INK, 2.5)
    for x, a, b in ((206, 'U', 0), (352, 'Σ', 1), (498, 'Vᵀ', 2)):
        s.text(x, 40, a, size=20, bold=True)
        s.text(x, y + 124, t['order'][b], size=15)
    s.text(60, 40, 'A', size=20, bold=True)
    s.text(690, y + 150, t['inn'], at='end', size=15)
    return s


def flat(p):
    """A point of the room on the paper: two directions on the floor, and the height."""
    x, y, z = p
    return .86 * x - .62 * y, -.34 * x - .42 * y + z


def room(t, num):
    s = Sheet(700, 310)

    def shape(cx, cy, u, m, colour, table=True):
        if table:
            s.poly([(cx + flat((a, b, 0))[0] * u, cy - flat((a, b, 0))[1] * u) for a, b in ((-1.95, -1.25), (1.95, -1.25), (1.95, 1.25), (-1.95, 1.25))], '#e9dfcc', '#b9a27e', 1.5, .6)
        ring = [go(m, (cos(i * pi / 90), sin(i * pi / 90))) for i in range(180)]
        s.poly([(cx + flat(p)[0] * u, cy - flat(p)[1] * u) for p in ring], colour, INK, 2, .55)
        for p, c in (((1, 0), ORANGE), ((0, 1), BLUE)):
            q = flat(go(m, p))
            s.arrow(cx, cy, cx + q[0] * u, cy - q[1] * u, c, 3.5)

    shape(100, 170, 36, ((1, 0), (0, 1), (0, 0)), DOUGH)
    s.arrow(194, 170, 230, 170, INK, 2.5)
    shape(325, 170, 36, mul(SB, BACK), DOUGH)
    s.arrow(420, 170, 462, 170, INK, 2.5)
    cx, cy, u = 580, 175, 58
    for end in ((1.7, 0, 0), (0, 1.7, 0), (0, 0, 1.9)):
        q = flat(end)
        s.arrow(cx - q[0] * u * .3, cy + q[1] * u * .3, cx + q[0] * u, cy - q[1] * u, GREY, 1.5, head=8)
    s.text(cx + 10, cy - 1.9 * u + 6, t['height'], at='start', size=14)
    shape(cx, cy, u, B, DOUGH, False)
    for x, a, b in ((100, t['stage'][0], t['table']), (325, t['two'], t['table']), (580, t['stage'][3], t['room'])):
        s.text(x, 28, a, bold=True, size=15)
        s.text(x, 296, b, size=15)
    return s


def sizes(t, num):
    s, c = Sheet(700, 362), 30

    def block(x, y, m, grey=lambda i, j: False, colour=BLUE):
        for i, row in enumerate(m):
            for j, v in enumerate(row):
                off = grey(i, j)
                s.rect(x + j * (c + 4), y + i * (c + 4), c, c, GREY if off else colour, r=4, opacity=.35 if off else .3 if v else .1)
        return x + len(m[0]) * (c + 4)

    for y, name, full in ((26, 'full', True), (186, 'thin', False)):
        s.text(20, y + 54, t[name], at='start', bold=True)
        block(140, y, B, colour=VIOLET)
        s.text(236, y + 54, '=', size=22)
        block(270, y, UB if full else [r[:2] for r in UB], lambda i, j, f=full: f and j == 2)
        block(410, y, SB if full else SB[:2], lambda i, j, f=full: f and i == 2, ORANGE)
        block(516, y, BACK)
        for x, w in ((172, '3 × 2'), (319 if full else 302, '3 × 3' if full else '3 × 2'), (442, '3 × 2' if full else '2 × 2'), (548, '2 × 2')):
            s.text(x, y + 122, w, size=14)
    for x, w in ((172, 'B'), (319, 'U'), (442, 'Σ'), (548, 'Vᵀ')):
        s.text(x if x != 319 else 319, 18, w, bold=True)
    for k, (c, o, w) in enumerate(((GREY, .35, t['nothing']), (BLUE, .1, t['zero']))):
        s.rect(200 + 190 * k, 332, 18, 18, c, r=3, opacity=o)
        s.text(226 + 190 * k, 346, w, at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    pictures = (wheels, stages, cats, one_arrow, numbers, room, sizes, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
