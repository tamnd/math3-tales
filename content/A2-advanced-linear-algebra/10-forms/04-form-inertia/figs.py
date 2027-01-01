"""The pictures of A2 10.4: one plus and one minus, whoever clears the floor."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BELT, DAY, FLOOR, NIGHT, SPACE, corners, signature

SHEETS = [((2, 0, 0), 'x² + y²'), ((1, 1, 0), 'x² − y²'), ((0, 2, 0), '−x² − y²'), ((1, 0, 1), 'x²'), ((0, 1, 1), '−x²'), ((0, 0, 2), '0')]
TEXT = {
    'en': dict(
        day='day', night='night', plus='plus', minus='minus', cone='minus inside', plane='z = 0', kinds=['bowl', 'saddle', 'hill', 'gutter', 'roof', 'flat'],
        a='a = {}', count='signature {}',
        road=[('Two sums', 'one floor'), ('Sizes', 'are nobody’s'), ('Two pluses?', 'one arrow says no'),
              ('Dimensions', 'too little room'), ('Signature', 'plus, minus, zero'), ('Three ways', 'squares, eigenvalues, corners')],
        titles=['The plane divided by two lines into parts where the floor is high and parts where it is low, with the four rods',
                'A double cone around the z axis and the plane z = 0 through its point',
                'Six small floors: bowl, saddle, hill, gutter, roof and flat, with their signatures',
                'Three plates with frames around their corners and the determinants of the corners',
                'Three floors: a bowl, a gutter and a saddle',
                'Six steps from two sums to the signature']),
    'vi': dict(
        day='ngày', night='đêm', plus='cộng', minus='trừ', cone='bên trong là trừ', plane='z = 0', kinds=['cái bát', 'yên ngựa', 'ngọn đồi', 'lòng máng', 'mái nhà', 'phẳng'],
        a='a = {}', count='ký số {}',
        road=[('Hai dòng phấn', 'một cái nền'), ('Độ lớn', 'đổi được tùy ý'), ('Hai dấu cộng?', 'một mũi tên bác bỏ'),
              ('Đếm chiều', 'không đủ chỗ'), ('Ký số', 'cộng, trừ, số 0'), ('Ba cách đếm', 'bình phương, trị riêng, góc')],
        titles=['Mặt phẳng bị hai đường thẳng chia thành phần cao và phần thấp, cùng bốn cây thước',
                'Nón đôi quanh trục z và mặt phẳng z = 0 đi qua đỉnh',
                'Sáu cái nền nhỏ: cái bát, yên ngựa, ngọn đồi, lòng máng, mái nhà và phẳng, kèm ký số',
                'Ba tấm biển có khung quanh các góc và định thức của từng góc',
                'Ba cái nền: cái bát, lòng máng và yên ngựa',
                'Sáu bước từ hai dòng phấn đến ký số']),
}


def mix(a, b, t):
    p, q = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b))
    return '#' + ''.join(f'{round(u + (v - u) * t):02x}' for u, v in zip(p, q, strict=True))


def surface(s, f, ox, oy, unit, rise, reach=1.0, n=10, high=2.0, turn=45, tilt=.6):
    """The floor z = f(x, y) over a square, drawn from the back to the front. The eye goes round by the angle turn."""
    c0, s0 = cos(turn * pi / 180), sin(turn * pi / 180)

    def at(x, y):
        return ox + (x * c0 + y * s0) * unit * 1.23, oy + (x * s0 - y * c0) * unit * tilt - f(x, y) * rise
    d = 2 * reach / n
    for i, j in sorted(((i, j) for i in range(n) for j in range(n)), key=lambda c: c[0] * s0 - c[1] * c0):
        x, y = -reach + i * d, -reach + j * d
        t = max(0, min(1, f(x + d / 2, y + d / 2) / high / 2 + .5))
        fill = mix('#3f7fbf', '#f4efe6', 2 * t) if t < .5 else mix('#f4efe6', '#e58a2e', 2 * t - 1)
        s.poly([at(x, y), at(x + d, y), at(x + d, y + d), at(x, y + d)], fill, '#8a8a8a', .5)
    return at


def parts(t, num):
    s = Sheet(700, 370)
    x0, y0, u = 300, 185, 85
    k1, k2 = -2 + sqrt(3), -2 - sqrt(3)

    def p(x, y):
        return x0 + x * u, y0 - y * u
    top = 1.95
    for m in (1, -1):
        s.poly([p(0, 0), p(3 * m, 3 * m * k1), p(3 * m, m * top), p(m * top / k2, m * top)], ORANGE, None, opacity=.22)
    p = s.plane(x0, y0, u, (-3, 3), (-2, 2), num=num)
    for k in (k1, k2):
        a = min(3, top / abs(k))
        s.line(*p(-a, -a * k), *p(a, a * k), INK, 2, dash='6 5')
    for rods, colour, width, name in ((DAY, BLUE, 5, t['day']), (NIGHT, INK, 5, t['night'])):
        for (x, y), v in rods:
            s.arrow(*p(0, 0), *p(float(x), float(y)), colour, width, head=14)
            q = p(float(x), float(y))
            words = f'{num(v) if v.denominator == 1 else ("−" if v < 0 else "") + f"{abs(v.numerator)}/{v.denominator}"} ({name})'
            s.text(q[0] + (8 if x > 0 else -4), q[1] + (-10 if y >= 0 else 20), words, at='start' if x > 0 else 'middle', bold=True)
    s.rect(590, 60, 30, 22, ORANGE, opacity=.22)
    s.text(630, 77, t['plus'], at='start')
    s.rect(590, 100, 30, 22, 'none', GREY, 1.2)
    s.text(630, 117, t['minus'], at='start')
    return s


def cone(t, num):
    s = Sheet(700, 340)
    cx, cy, h, r, e = 320, 170, 125, 125, 34
    low = [(cx + r * cos(pi * k / 30), cy + h + e * sin(pi * k / 30)) for k in range(31)]
    s.poly([(cx, cy), *low], BLUE, None, opacity=.22)
    s.ring(cx, cy + h, r, e, BLUE, 2, dash='')
    s.poly([(150, cy + 48), (430, cy + 48), (540, cy - 48), (250, cy - 48)], ORANGE, INK, 1.2, opacity=.3)
    s.poly([(cx, cy), *((x, y - 2 * h) for x, y in low)], BLUE, None, opacity=.22)
    s.ring(cx, cy - h, r, e, BLUE, 2, dash='')
    for m in (1, -1):
        s.line(cx - r, cy - m * h, cx + r, cy + m * h, BLUE, 2)
    s.arrow(cx, cy, cx, cy - 84, INK, 3, head=12)
    s.arrow(cx, cy, cx + 95, cy - 12, INK, 3, head=12)
    s.arrow(cx, cy, cx - 70, cy + 30, INK, 3, head=12)
    s.text(cx + 11, cy - 62, '−1', bold=True, at='start')
    s.text(cx + 108, cy - 8, '1', bold=True, at='start')
    s.text(cx - 84, cy + 40, '1', bold=True)
    s.text(552, cy - 40, t['plane'], at='start', bold=True)
    s.text(462, 60, t['cone'], at='start')
    return s



def six(lang, t, num):
    s = Sheet(700, 430)
    f = [lambda x, y: x * x + y * y, lambda x, y: x * x - y * y, lambda x, y: -x * x - y * y, lambda x, y: x * x, lambda x, y: -x * x, lambda x, y: 0]
    for k, ((sig, words), g, name) in enumerate(zip(SHEETS, f, t['kinds'], strict=True)):
        x, y = 125 + 225 * (k % 3), 95 + 215 * (k // 3)
        surface(s, g, x, y + (20 if sig[0] == 2 else -32 if sig[1] == 2 else -22 if sig == (0, 1, 1) else 0), 55, 26, turn=22 if sig == (1, 1, 0) else 45)
        s.text(x, y + 80, f'{name}: {words}', bold=True)
        s.text(x, y + 101, '(' + (', ' if lang == 'en' else '; ').join(map(str, sig)) + ')')
    return s


def frames(t, num):
    s = Sheet(700, 250)
    for x, m in ((40, FLOOR), (240, BELT), (470, SPACE)):
        n, a = len(m), 48
        for i in range(n):
            for j in range(n):
                s.cell(x + j * a, 24 + i * a, a, a, num(m[i][j]), SAND)
        for k in range(n, 0, -1):
            s.rect(x - 1, 23, k * a, k * a, 'none', (ORANGE, BLUE, INK)[k - 1], 3.5 - .5 * k, 3)
        s.text(x + n * a / 2, 210, ',  '.join(num(v) for v in corners(m)) if num(1.5) == '1.5' else ';  '.join(num(v) for v in corners(m)), bold=True, size=18)
        assert signature(m)[2] == 0
    return s


def bend(lang, t, num):
    s = Sheet(700, 230)
    for x, a, name in ((125, .5, '1/2'), (350, 1, '1'), (575, 2, '2')):
        # u runs along x = y and v along x = -y, so the floor is (1 + a)u^2 + (1 - a)v^2
        at = surface(s, lambda u, v, a=a: (1 + a) * u * u + (1 - a) * v * v, x, 112, 60, 20, high=3, turn=22, tilt=.72)
        line = [at(0, k / 10) for k in range(-10, 11)]
        for p, q in zip(line, line[1:], strict=False):
            s.line(*p, *q, INK, 3.5)
        s.text(x, 196, t['a'].format(name), bold=True)
        sig = (2, 0, 0) if a < 1 else (1, 0, 1) if a == 1 else (1, 1, 0)
        s.text(x, 217, '(' + (', ' if lang == 'en' else '; ').join(map(str, sig)) + ')')
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    for k, picture in enumerate([parts(t, num), cone(t, num), six(lang, t, num), frames(t, num), bend(lang, t, num), road]):
        picture.save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
