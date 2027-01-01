"""The pictures of A2 7.2, drawn from the numbers of sums.py."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import RABBIT, READ, SPREAD, THREE, beats, rank

GREEN = '#2e7d4f'
TEXT = {
    'en': dict(
        dial=['dial 1', 'dial 2'], oliver='Oliver knocks (1, 0)', alice='Alice knocks (1, 1)', whole='the room is a line', plane='the room is the plane',
        five='5 copies of (2, 3)', six='6 copies of (1, 1), backwards', recipe='recipe', passes='1: go on to the next arrow', signs='last column: −6 and 5, the signs turned round',
        beat='beat', dims='dimensions', knocks=['Oliver: (1, 1, 0)', 'Alice: (1, 1, 1)'], old='mixture', new='new', knock='knock', dial2='dial 2',
        same='all drawn with the same length',
        road=[('One knock', '(1, 1), (2, 3): the plane'), ('First mixture', '(4, 9) = −6 (1, 1) + 5 (2, 3)'), ('Companion', 'x² − 5x + 6: column −6, 5'), ('Three dials', '(1, 1, 1): one knock will do'), ('Both doubled', '(1, 3) → (2, 6): a line'), ('Made to order', 'x² = x + 1: 1, 1, 2, 3, 5, 8')],
        titles=['Left the beats (1, 0), (2, 0), (4, 0) on one axis, right the beats (1, 1), (2, 3), (4, 9) in the plane',
                'The arrow (4, 9) as five copies of (2, 3) and six copies of (1, 1) backwards',
                'The companion matrix 0, −6 over 1, 5 with the recipe x² − 5x + 6 above it',
                'Two rows of boxes for the beats 0 to 3 with the number of dimensions: 1, 2, 2, 2 for Oliver and 1, 2, 3, 3 for Alice',
                'Three knocks (1, 1), (1, 3) and (5, −2) with their first beats, each on its own line through 0',
                'The plate 0, 1 over 1, 1 and the beats (1, 0), (0, 1), (1, 1), (1, 2), (2, 3), (3, 5), (5, 8)',
                'A fan of six arrows of one length, which close up on the axis of dial 2',
                'The steps of the tale, each with its example: one knock, first mixture, companion, three dials, both doubled, made to order']),
    'vi': dict(
        dial=['mặt số 1', 'mặt số 2'], oliver='Oliver gõ (1, 0)', alice='Alice gõ (1, 1)', whole='căn phòng: một đường thẳng', plane='căn phòng: cả mặt phẳng',
        five='5 bản của (2, 3)', six='6 bản của (1, 1), ngược chiều', recipe='công thức', passes='số 1: sang mũi tên kế tiếp', signs='cột cuối: −6 và 5, đã đổi dấu',
        beat='nhịp', dims='số chiều', knocks=['Oliver: (1, 1, 0)', 'Alice: (1, 1, 1)'], old='tổ hợp', new='mới', knock='cú gõ', dial2='mặt số 2',
        same='tất cả vẽ dài bằng nhau',
        road=[('Một cú gõ', '(1, 1), (2, 3): cả mặt phẳng'), ('Tổ hợp đầu tiên', '(4, 9) = −6 (1, 1) + 5 (2, 3)'), ('Đồng hành', 'x² − 5x + 6: cột −6, 5'), ('Ba mặt số', '(1, 1, 1): một cú gõ đủ'), ('Cùng nhân đôi', '(1, 3) → (2, 6): đường thẳng'), ('Đặt làm biển', 'x² = x + 1: 1, 1, 2, 3, 5, 8')],
        titles=['Bên trái là các nhịp (1, 0), (2, 0), (4, 0) trên một trục, bên phải là các nhịp (1, 1), (2, 3), (4, 9) trong mặt phẳng',
                'Mũi tên (4, 9) ghép từ năm bản của (2, 3) và sáu bản ngược chiều của (1, 1)',
                'Ma trận đồng hành với hàng 0, −6 và hàng 1, 5, phía trên là công thức x² − 5x + 6',
                'Hai hàng ô cho các nhịp từ 0 tới 3 với số chiều: 1, 2, 2, 2 của Oliver và 1, 2, 3, 3 của Alice',
                'Ba cú gõ (1, 1), (1, 3) và (5, −2) cùng nhịp đầu của chúng, mỗi cú gõ nằm trên một đường thẳng riêng qua gốc',
                'Tấm biển với hàng 0, 1 và hàng 1, 1 cùng các nhịp (1, 0), (0, 1), (1, 1), (1, 2), (2, 3), (3, 5), (5, 8)',
                'Sáu mũi tên dài bằng nhau xòe ra như nan quạt rồi khép dần về trục của mặt số 2',
                'Các bước của truyện, mỗi bước một ví dụ: một cú gõ, tổ hợp đầu tiên, đồng hành, ba mặt số, cùng nhân đôi, đặt làm biển']),
}


def pt(v):
    return f'({", ".join(str(x) for x in v)})'.replace('-', '−')


def knocks(t, num):
    s = Sheet(700, 350)
    for x0, v, name, room, colour in ((60, (1, 0), t['oliver'], t['whole'], ORANGE), (410, (1, 1), t['alice'], t['plane'], BLUE)):
        p = s.plane(x0, 270, 25 if v[1] else 47, (0, 6) if v[1] else (0, 5), (0, 9) if v[1] else (0, 4), num=num)
        for k, w in enumerate(beats(SPREAD, v, 2)[::-1]):
            s.arrow(*p(0, 0), *p(*w), colour, 3 + 1.5 * k, head=12)
            if v[1]:
                s.text(p(*w)[0] + 10, p(*w)[1] + 6, pt(w), colour, at='start', size=16, bold=True)
            else:
                s.text(p(*w)[0], p(*w)[1] - 14, pt(w), colour, size=16, bold=True)
        s.text(x0 + 100, 318, name, size=16, bold=True)
        s.text(x0 + 100, 340, room, colour, size=15)
    return s


def mixture(t, num):
    s = Sheet(700, 420)
    p = s.plane(130, 385, 23, (0, 11), (0, 15), num=num, numbers=False)
    for k in (5, 10):
        s.text(p(k, 0)[0], 405, num(k), GREY, size=14)
    for k in (5, 10, 15):
        s.text(p(0, k)[0] - 14, p(0, k)[1] + 5, num(k), GREY, at='end', size=14)
    a = (0, 0)
    for _ in range(5):
        b = (a[0] + 2, a[1] + 3)
        s.arrow(*p(*a), *p(*b), BLUE, 3.5, head=10)
        a = b
    for _ in range(6):
        b = (a[0] - 1, a[1] - 1)
        s.arrow(*p(*a), *p(*b), ORANGE, 3.5, head=9)
        a = b
    assert a == (4, 9)
    s.arrow(*p(0, 0), *p(4, 9), INK, 3, dash='8 6', head=13)
    s.text(p(4, 9)[0] - 14, p(4, 9)[1] - 8, '(4, 9)', at='end', size=18, bold=True)
    s.text(p(10, 15)[0] + 12, p(10, 15)[1] + 5, '(10, 15)', GREY, at='start', size=16)
    s.text(p(7, 9.5)[0], p(7, 9.5)[1], t['five'], BLUE, at='start', size=17, bold=True)
    s.text(p(9, 12.6)[0], p(9, 12.6)[1], t['six'], ORANGE, at='start', size=17, bold=True)
    s.text(500, 330, '(4, 9) = −6 (1, 1) + 5 (2, 3)', size=18, bold=True)
    return s


def reading(t, num):
    s = Sheet(700, 270)
    s.text(350, 40, f"{t['recipe']}: x² − 5x + 6", size=20, bold=True)
    s.matrix(270, 80, [[str(x).replace('-', '−') for x in row] for row in READ], w=80, h=56, fill=lambda i, j: (ORANGE, .3) if j else ((BLUE, .3) if i else ('none', 1)))
    s.arrow(210, 164, 262, 164, BLUE, 2.5)
    s.text(204, 160 - 12, t['passes'].split(': ')[0] + ':', BLUE, at='end', size=16, bold=True)
    s.text(204, 160 + 10, t['passes'].split(': ')[1], BLUE, at='end', size=16)
    s.arrow(398, 50, 352 + 40, 74, ORANGE, 2.5)
    s.text(350, 240, t['signs'], ORANGE, size=17, bold=True)
    return s


def growth(t, num):
    s = Sheet(700, 330)
    for k in range(4):
        s.text(262 + 124 * k, 28, f"{t['beat']} {k}", size=16, bold=True)
    for r, (v, name, colour) in enumerate((((1, 1, 0), t['knocks'][0], ORANGE), ((1, 1, 1), t['knocks'][1], BLUE))):
        y = 48 + 144 * r
        s.text(20, y + 40, name.split(': ')[0], colour, at='start', size=17, bold=True)
        s.text(20, y + 62, name.split(': ')[1], colour, at='start', size=16)
        s.text(20, y + 94, t['dims'], GREY, at='start', size=15)
        b, last = beats(THREE, v, 3), 0
        for k in range(4):
            d = rank(b[:k + 1])
            x = 204 + 124 * k
            s.rect(x, y, 116, 72, colour if d > last else SAND, INK, r=8, opacity=.3 if d > last else 1)
            s.text(x + 58, y + 30, pt(b[k]), size=16, bold=True)
            s.text(x + 58, y + 56, t['new'] if d > last else t['old'], colour if d > last else GREY, size=15)
            for i in range(d):
                s.rect(x + 58 - 13 * d + 26 * i + 2, y + 82, 22, 16, colour, INK, 1, r=2)
            s.text(x + 58, y + 122, num(d), size=16, bold=True)
            last = d
    return s


def lines(t, num):
    s = Sheet(700, 392)
    p = s.plane(300, 230, 32, (-6, 11), (-4, 6), num=num, numbers=False)
    for k in (-6, -4, 4, 8):
        s.text(p(k, 0)[0], p(k, 0)[1] + 18, num(k), GREY, size=14)
    for k in (-4, -2, 2, 4, 6):
        s.text(p(0, k)[0] - (8 if k > 0 else -8), p(0, k)[1] + 5, num(k), GREY, at='end' if k > 0 else 'start', size=14)
    for v, colour, k, dx, dy in (((1, 1), BLUE, 5.6, 14, 8), ((1, 3), ORANGE, 2, 14, 6), ((5, -2), GREEN, 2, 0, 24)):
        back = 3.6 if v[0] == 1 and v[1] == 1 else 1.1
        s.line(*p(-back * v[0], -back * v[1]), *p(k * v[0], k * v[1]), colour, 1.5, dash='5 5')
        w = (2 * v[0], 2 * v[1])
        s.arrow(*p(0, 0), *p(*w), colour, 2.5, head=12)
        s.arrow(*p(0, 0), *p(*v), colour, 6, head=15)
        at = 'start' if dx else 'middle'
        s.text(p(*v)[0] + dx, p(*v)[1] + dy, pt(v), colour, at=at, size=16, bold=True)
        s.text(p(*w)[0] + dx, p(*w)[1] + dy, pt(w), colour, at=at, size=16, bold=True)
    return s


def rabbit(t, num):
    s = Sheet(700, 230)
    s.text(110, 34, 'x² = x + 1', size=19, bold=True)
    s.matrix(50, 60, [[str(x) for x in row] for row in RABBIT], w=60, h=48, fill=lambda i, j: (ORANGE, .3) if j else ((BLUE, .3) if i else ('none', 1)))
    b = beats(RABBIT, (1, 0), 6)
    for k, v in enumerate(b):
        x = 226 + 66 * k
        s.text(x + 28, 40, t['knock'] if not k else f"{k}", GREY, size=14)
        for i in range(2):
            s.cell(x, 54 + 58 * i, 56, 48, num(v[i]), fill=ORANGE if i and k else SAND, opacity=.3 if i and k else 1)
    s.text(110, 200, 'x² − x − 1', size=18, bold=True)
    s.text(226 + 230, 200, f"{t['dial2']}: 1, 1, 2, 3, 5, 8", ORANGE, size=17, bold=True)
    return s


def crowd(t, num):
    s = Sheet(700, 330)
    x0, y0, r = 130, 290, 230
    s.arrow(x0, y0, x0 + 280, y0, GREY, 1.5)
    s.arrow(x0, y0, x0, 24, GREY, 1.5)
    s.text(x0 + 286, y0 + 5, t['dial'][0], GREY, at='start', size=15)
    s.text(x0 - 10, 34, t['dial'][1], GREY, at='end', size=15)
    b = beats(SPREAD, (1, 1), 5)
    for k, v in enumerate(b):
        d = hypot(*v)
        x, y = x0 + r * v[0] / d, y0 - r * v[1] / d
        s.arrow(x0, y0, x, y, BLUE if k < 2 else ORANGE, 3.5, head=11)
        if k < 3:
            s.text(x + 14, y + 2, pt(v), BLUE if k < 2 else ORANGE, at='start', size=16, bold=True)
    for k in (3, 4, 5):
        d = hypot(*b[k])
        s.text(x0 + (r + 12) * b[k][0] / d, y0 - (r + 12) * b[k][1] / d, num(k), ORANGE, size=14, bold=True)
        s.text(470, 74 + 26 * (k - 3), f"{t['beat']} {k}: {pt(b[k])}", ORANGE, at='start', size=16, bold=True)
    s.text(470, 200, t['same'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [knocks, mixture, reading, growth, lines, rabbit, crowd, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
