"""The seven pictures of T1 6.4: a village with streets and lanes, tilted grids, the Gaussian primes and the pieces of 65."""
from math import atan2, cos, degrees, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import TURNS, gauss_prime, mul

GREEN = '#398d76'
TEXT = {
    'en': dict(
        street='the street', lane='the lane', turn='times i: a quarter turn', sister='the sister', well='well',
        area='each tile: area 5', on='5 is on a corner', off='3 is on no corner', house='5 + 3i', corner='6 + 3i = 3 (2 + i)', rest='remainder −1', worst='worst place',
        square='square blocks', long='long blocks', gap='a gap round it', key=['norm 2', 'a prime that leaves 1', 'a prime that leaves 3'], streetline='street', laneline='lane',
        times='4 addresses × 4 turns = 16', five='one piece of 5', thirteen='one piece of 13',
        road=[('Street and lane', 'times i: a turn'), ('Norm', 'norms multiply'), ('Nearest corner', 'the remainder is small'),
              ('Euclid’s algorithm', 'one factorization'), ('p at (a + i)(a − i)', 'so p breaks'), ('A piece of p', 'gives two squares')],
        titles=['A village of square blocks with a well in the middle. Four houses at 2 + i, −1 + 2i, −2 − i and 1 − 2i are joined by quarter turns',
                'A tilted grid on squared paper. The house 5 is a corner of the grid, the house 3 is not',
                'The house 5 + 3i in one tilted tile, with its nearest corner 6 + 3i and the middle of a tile marked as the worst place',
                'Circles round the four corners of a square block cover it. Round the corners of a long block they leave a gap in the middle',
                'The 316 Gaussian primes with norm below 400 as points in the plane. The figure looks the same after each quarter turn',
                'A table of two by two choices for 65: 4 + 7i, 8 − i, 8 + i and 4 − 7i',
                'Six steps: street and lane, norm, nearest corner, Euclid, p at a product, a piece of p']),
    'vi': dict(
        street='đường', lane='ngõ', turn='nhân với i: quay một góc vuông', sister='nhà bà chị', well='giếng',
        area='mỗi viên: diện tích 5', on='5 nằm ở một góc lưới', off='3 không ở góc nào', house='5 + 3i', corner='6 + 3i = 3 (2 + i)', rest='số dư −1', worst='chỗ bất lợi nhất',
        square='ô vuông', long='ô dài', gap='chỗ hở ở quanh', key=['chuẩn 2', 'từ số nguyên tố dư 1', 'số nguyên tố dư 3'], streetline='đường', laneline='ngõ',
        times='4 địa chỉ × 4 lần quay = 16', five='một mảnh của 5', thirteen='một mảnh của 13',
        road=[('Đường và ngõ', 'nhân i: quay'), ('Chuẩn', 'nhân được với nhau'), ('Góc gần nhất', 'nên số dư nhỏ'),
              ('Thuật toán Euclid', 'phân tích duy nhất'), ('p gặp (a + i)(a − i)', 'nên p vỡ ra'), ('Một mảnh của p', 'cho hai bình phương')],
        titles=['Ngôi làng gồm các ô vuông với cái giếng ở giữa. Bốn nhà 2 + i, −1 + 2i, −2 − i và 1 − 2i nối với nhau bằng những góc vuông',
                'Lưới nghiêng trên giấy kẻ ô. Nhà 5 là một góc của lưới, nhà 3 thì không',
                'Nhà 5 + 3i trong một viên gạch nghiêng, góc gần nhất là 6 + 3i; điểm giữa của viên gạch là chỗ bất lợi nhất',
                'Các hình tròn quanh bốn góc của ô vuông phủ kín ô. Quanh các góc của ô dài, chúng để hở ở giữa',
                '316 số nguyên tố Gauss có chuẩn nhỏ hơn 400 là các điểm trên mặt phẳng. Hình không đổi sau mỗi lần quay một góc vuông',
                'Bảng hai nhân hai cách chọn cho 65: 4 + 7i, 8 − i, 8 + i và 4 − 7i',
                'Sáu bước: đường và ngõ, chuẩn, góc gần nhất, Euclid, p gặp một tích, một mảnh của p']),
}


def name(z):
    """An address in letters: 2 + i, −1 + 2i."""
    a, b = z
    lane = ('' if abs(b) == 1 else str(abs(b))) + 'i'
    if a == 0:
        return ('−' if b < 0 else '') + lane
    return f'{a}'.replace('-', '−') + ('' if b == 0 else f" {'+' if b > 0 else '−'} {lane}")


def village(t, num):
    s, k = Sheet(700, 390), 54
    x0, y0 = 280, 194
    def at(x, y): return x0 + x * k, y0 - y * k
    for i in range(-3, 3):
        for j in range(-3, 3):
            x, y = at(i, j + 1)
            s.rect(x + 5, y + 5, k - 10, k - 10, SAND, r=4)
    s.arrow(*at(-3.2, 0), *at(3.4, 0), GREY, 1.5, head=8)
    s.arrow(*at(0, -3.2), *at(0, 3.4), GREY, 1.5, head=8)
    s.text(at(3.5, 0)[0], y0 + 5, t['street'], at='start')
    s.text(x0 + 12, at(0, 3.25)[1] + 4, t['lane'], at='start')
    r = sqrt(5) * k
    for u in TURNS:
        a = degrees(atan2(*reversed(mul((2, 1), u))))
        s.arc(x0, y0, r, a + 9, a + 78, ORANGE, 2.5)
        e, d = radians(a + 78), radians(a + 82)
        s.arrow(x0 + r * cos(e), y0 - r * sin(e), x0 + r * cos(d), y0 - r * sin(d), ORANGE, 2.5)
    for n, u in enumerate(TURNS):
        z = mul((2, 1), u)
        x, y = at(*z)
        s.path(f'M{x - 13} {y + 11}v-15l13 -11l13 11v15z', BLUE if n else ORANGE, INK, 1.5)
        words = name(z)
        w = 10 * len(words) + 6
        side = 1 if z[0] > 0 else -1
        xt = x + side * (22 + w / 2)
        s.rect(xt - w / 2, y - 27, w, 23, '#fff', r=5, opacity=.92)
        s.text(xt, y - 10, words, bold=True)
    s.add(f'<circle cx="{x0}" cy="{y0}" r="10" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    s.rect(x0 + 13, y0 + 9, 52, 22, '#fff', r=5, opacity=.92)
    s.text(x0 + 39, y0 + 26, t['well'], size=15)
    s.text(at(2, 1)[0] + 26, at(2, 1)[1] + 11, t['sister'], at='start', size=15)
    s.text(x0, 384, t['turn'], ORANGE)
    return s


def grid(s, at, xs, ys, z, steps, colour=BLUE):
    """Squared paper, and on it the multiples of z as a tilted grid."""
    (a, b), (c, d) = xs, ys
    for x in range(a, b + 1):
        s.line(*at(x, c), *at(x, d), PALE, 1)
    for y in range(c, d + 1):
        s.line(*at(a, y), *at(b, y), PALE, 1)
    corners = {mul((i, j), z) for i in range(-steps, steps + 1) for j in range(-steps, steps + 1)}
    inside = {p for p in corners if a <= p[0] <= b and c <= p[1] <= d}
    for p in inside:
        for u in TURNS[:2]:
            q = p[0] + mul(u, z)[0], p[1] + mul(u, z)[1]
            if q in inside:
                s.line(*at(*p), *at(*q), colour, 2)
    for p in inside:
        s.dot(*at(*p), colour, 4.5)


def tilted(t, num):
    s, k = Sheet(700, 340), 36
    x0, y0 = 90, 250
    def at(x, y): return x0 + x * k, y0 - y * k
    s.poly([at(0, 0), at(2, 1), at(1, 3), at(-1, 2)], BLUE, opacity=.2)
    grid(s, at, (-1, 10), (-2, 6), (2, 1), 9)
    s.line(*at(-1, 0), *at(10, 0), GREY, 1.5)
    s.dot(*at(0, 0), INK, 7)
    s.text(at(0, 0)[0] - 14, y0 + 20, '0', bold=True)
    s.dot(*at(5, 0), ORANGE, 9)
    s.text(at(5, 0)[0] + 25, y0 + 19, '5', bold=True)
    s.dot(*at(3, 0), GREEN, 9)
    s.text(at(3, 0)[0] + 17, y0 + 18, '3', bold=True)
    x, y = at(2, 1)
    s.rect(x + 9, y - 9, 46, 22, '#fff', r=5, opacity=.92)
    s.text(x + 32, y + 7, '2 + i', bold=True)
    s.text(476, 130, t['area'], at='start', bold=True)
    for yy, colour, words in ((166, ORANGE, t['on']), (198, GREEN, t['off'])):
        s.dot(485, yy - 5, colour, 8)
        s.text(502, yy, words, at='start')
    return s


def nearest(t, num):
    s, k = Sheet(700, 290), 52
    x0, y0 = -50, 326
    def at(x, y): return x0 + x * k, y0 - y * k
    grid(s, at, (2, 9), (1, 6), (2, 1), 9)
    s.poly([at(6, 3), at(4, 2), at(3, 4), at(5, 5)], BLUE, opacity=.18)
    m = at(4.5, 3.5)
    for c in ((6, 3), (4, 2), (3, 4), (5, 5)):
        s.line(*m, *at(*c), GREY, 1.5, '5 5')
    s.dot(*m, GREY, 6)
    s.arrow(*at(6, 3), *at(5.13, 3), ORANGE, 3.5)
    s.dot(*at(5, 3), ORANGE, 8)
    s.dot(*at(6, 3), INK, 7)
    for yy, colour, words in ((110, ORANGE, t['house']), (146, INK, t['corner']), (218, GREY, t['worst'])):
        s.dot(465, yy - 5, colour, 7)
        s.text(482, yy, words, at='start')
    s.arrow(474, 177, 456, 177, ORANGE, 3.5)
    s.text(482, 182, t['rest'], at='start')
    return s


def blocks(t, num):
    s, k = Sheet(700, 370), 96
    for x0, high, words in ((150, 1, t['square']), (440, sqrt(5), t['long'])):
        y0 = 300
        top = y0 - high * k
        s.add(f'<clipPath id="b{int(x0)}"><rect x="{x0}" y="{top:.1f}" width="{k}" height="{high * k:.1f}"/></clipPath>')
        inner = ''.join(f'<circle cx="{x}" cy="{y:.1f}" r="{k}" fill="{BLUE}" fill-opacity=".22" stroke="{BLUE}" stroke-width="2"/>'
                        for x in (x0, x0 + k) for y in (y0, top))
        s.rect(x0, top, k, high * k, ORANGE, opacity=.75)
        s.add(f'<g clip-path="url(#b{int(x0)})">'
              + ''.join(f'<circle cx="{x}" cy="{y:.1f}" r="{k}" fill="#fff"/>' for x in (x0, x0 + k) for y in (y0, top)) + inner + '</g>')
        s.rect(x0, top, k, high * k, 'none', INK, 2.5)
        for x in (x0, x0 + k):
            for y in (y0, top):
                s.dot(x, y, INK, 6)
        s.dot(x0 + k / 2, (y0 + top) / 2, INK, 5)
        s.text(x0 + k / 2, 338, words, bold=True)
        s.text(x0 + k / 2, top - 14, '2')
        s.text(x0 - 14, (y0 + top) / 2 + 5, '2' if high == 1 else '2√5', at='end')
        m = (y0 + top) / 2
        s.line(x0 + k / 2 + 8, m, x0 + k + 24, m, INK, 1.5)
        s.text(x0 + k + 31, m + 5, '1 + i' if high == 1 else '1 + w', at='start', bold=True)
    s.text(567, 300 - sqrt(5) * k / 2 + 27, t['gap'], at='start', size=15)
    return s


def primes(t, num):
    s, k = Sheet(700, 390), 8.8
    x0, y0 = 210, 196
    s.line(x0 - 20.6 * k, y0, x0 + 20.6 * k, y0, GREY, 1)
    s.line(x0, y0 - 20.6 * k, x0, y0 + 20.6 * k, GREY, 1)
    for a in range(-20, 21):
        for b in range(-20, 21):
            if a * a + b * b < 400 and gauss_prime((a, b)):
                colour = ORANGE if 0 in (a, b) else GREEN if a * a + b * b == 2 else BLUE
                s.dot(x0 + a * k, y0 - b * k, colour, 6 if colour == GREEN else 3.8)
    s.text(x0 + 21.2 * k, y0 + 5, t['streetline'], at='start', size=15)
    s.text(x0 + 10, 17, t['laneline'], at='start', size=15)
    for y, colour, words in ((110, GREEN, t['key'][0]), (142, BLUE, t['key'][1]), (300, ORANGE, t['key'][2])):
        s.dot(465, y - 5, colour, 6)
        s.text(480, y, words, at='start')
    return s


def pieces(t, num):
    s = Sheet(700, 270)
    left, top = ((2, 1), (2, -1)), ((3, 2), (3, -2))
    s.text(395, 24, t['thirteen'], bold=True)
    s.text(110, 80, t['five'], bold=True)
    for j, w in enumerate(top):
        s.cell(230 + j * 170, 40, 160, 44, name(w), ORANGE, .28, bold=True)
    for i, z in enumerate(left):
        s.cell(50, 92 + i * 62, 170, 54, name(z), BLUE, .22, bold=True)
        for j, w in enumerate(top):
            s.cell(230 + j * 170, 92 + i * 62, 160, 54, name(mul(z, w)), GREEN, .18, bold=True)
    s.text(395, 246, t['times'], bold=True)
    return s


def map_of_steps(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (village, tilted, nearest, blocks, primes, pieces, map_of_steps)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
