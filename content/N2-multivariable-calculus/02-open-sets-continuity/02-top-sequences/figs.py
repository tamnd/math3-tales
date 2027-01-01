"""The eight pictures of N2 2.2: the rings of the bell, the circles of the shepherd, and the steps that never end, from sums.py."""
from math import atan2, cos, hypot, pi, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BUSH, EVENING, HOME, harmonic, ring, undecided

GRASS, WOOD, GREEN = '#dcebd0', '#8a6237', '#4d7c5a'
TEXT = {
    'en': dict(east='steps to the east', north='steps to the north', goat='post of the goat', bush='hazel bush', middle='middle post', alice='Alice: 40', oliver='Oliver: 70', circle='radius', ring='number of the ring', steps='steps',
               dist='distance 15.8', meast='east: 15 missing', mnorth='north: 5 missing', bell='ring 4', oak='oak', apple='apple tree', even='even rings', odd='odd rings', ten=['radius 10: two places in it', 'are less than 20 apart'],
               sixty=['from ring to ring', 'at least 60 steps'], panels=['meadow without its fence', 'closed set'], limit='the limit', rope='the rope of a', more='more than 1/2', one='1',
               road=[('Is it nearer each time?', 'that is not enough'), ('Each circle answered?', 'then it has this limit'), ('East and north', 'one number at a time'), ('Two subsequences', 'two limits: no limit'),
                     ('Closed set?', 'then the limit is in it'), ('Post unknown?', 'compare all late rings')],
               titles=['Alice on the path to the east and Oliver on the path to the north find the place of a ring. Six rings go towards the post of the goat', 'Two circles round the post of the goat and the rings 3 to 12',
                       'Two rows of points over the number of the ring: one goes to 60, the other goes to 80', 'A right-angled triangle with the sides 15 and 5', 'Rings that go to and fro between an oak and an apple tree',
                       'Rings in a meadow whose limit is on the fence, and a closed set with a place outside that has a rope', 'Steps of the lengths 1, 1/2, 1/3 up to 1/16 on a line, in five bundles', 'Six questions about a bell, joined by arrows']),
    'vi': dict(east='số bước về phía đông', north='số bước về phía bắc', goat='cọc của con dê', bush='bụi phỉ', middle='cọc giữa', alice='Alice: 40', oliver='Oliver: 70', circle='bán kính', ring='số thứ tự của tiếng chuông', steps='bước',
               dist='khoảng cách 15,8', meast='phía đông: thiếu 15', mnorth='phía bắc: thiếu 5', bell='tiếng 4', oak='cây sồi', apple='cây táo', even='tiếng số chẵn', odd='tiếng số lẻ', ten=['bán kính 10: hai chỗ trong vòng', 'cách nhau chưa đến 20'],
               sixty=['từ tiếng này đến tiếng sau', 'ít nhất 60 bước'], panels=['đồng cỏ không kể rào', 'tập đóng'], limit='giới hạn', rope='vòng dây của a', more='hơn 1/2', one='1',
               road=[('Mỗi lúc một gần?', 'thế thì chưa đủ'), ('Đáp được mọi vòng?', 'vậy đó là giới hạn'), ('Phía đông, phía bắc', 'xét từng con số'), ('Hai dãy con', 'hai giới hạn: phân kỳ'),
                     ('Tập đóng?', 'giới hạn ở trong'), ('Không biết cây cọc?', 'so mọi tiếng về sau')],
               titles=['Alice trên lối phía đông và Oliver trên lối phía bắc tìm chỗ của một tiếng chuông. Sáu tiếng chuông đi về phía cọc của con dê', 'Hai vòng tròn quanh cọc của con dê và các tiếng chuông từ 3 đến 12',
                       'Hai hàng điểm theo số thứ tự của tiếng chuông: một hàng tiến đến 60, hàng kia tiến đến 80', 'Tam giác vuông có hai cạnh 15 và 5', 'Tiếng chuông qua lại giữa cây sồi và cây táo',
                       'Các tiếng chuông trong đồng cỏ có giới hạn nằm trên rào, và một tập đóng với một chỗ ở ngoài có vòng dây', 'Các quãng dài 1, 1/2, 1/3 đến 1/16 trên một đường thẳng, gộp thành năm bó', 'Sáu câu hỏi về một dãy tiếng chuông, nối bằng mũi tên']),
}


def goat(s, x, y, k=1.0, look=1):
    """The goat sits on her post; (x, y) is the top of the post."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})"><rect x="-3" y="0" width="6" height="17" rx="1.5" fill="{WOOD}"/>'
          '<path d="M-10 0C-12 -12 -4 -17 4 -16L9 -25C12 -28 18 -25 20 -20L13 -16C12 -8 11 -3 9 0Z" fill="#cfc4ae" stroke="#5a5147" stroke-width="1.3"/>'
          '<path d="M10 -26C8 -32 4 -34 1 -33M13 -27C12 -33 9 -36 6 -37" fill="none" stroke="#5a5147" stroke-width="1.8" stroke-linecap="round"/>'
          '<path d="M17 -18l-1 6" stroke="#5a5147" stroke-width="1.6"/><circle cx="14" cy="-22" r="1.2" fill="#3b3a36"/><path d="M7 -11l6 1-1 6h-6z" fill="#d6a531" stroke="#5a5147" stroke-width=".8"/></g>')


def tree(s, x, y, colour=GREEN, k=1.0):
    s.line(x, y, x, y + 16 * k, WOOD, 4 * k)
    s.dot(x, y - 6 * k, colour, 12 * k)


def post(s, x, y, colour=WOOD):
    s.rect(x - 3, y - 7, 6, 14, colour, r=1)


def fence(at, start, end, radius=100):
    return [at(radius * cos(v * pi / 720), radius * sin(v * pi / 720)) for v in range(start * 4, end * 4 + 1)]


def two_ears(t, num):
    s, u, x0, y0 = Sheet(700, 450), 3.75, 190, 395

    def at(x, y):
        return x0 + float(x) * u, y0 - float(y) * u
    bow = fence(at, 0, 90)
    s.poly([(x0, y0), *bow], GRASS)
    s.curve(bow, '#fff', 6)
    for a, b in zip(bow[::8], bow[4::8], strict=False):
        s.line(*a, *b, WOOD, 3)
    s.arrow(x0, y0, at(107, 0)[0], y0, WOOD, 3)
    s.arrow(x0, y0, x0, 18, WOOD, 3)
    for v in (20, 40, 60):
        s.text(at(v, 0)[0], y0 + 22, num(v), '#555', size=14)
    for v in (20, 40, 60, 80):
        s.line(x0 - 4, at(0, v)[1], x0 + 4, at(0, v)[1], WOOD, 2)
        s.text(x0 - 12, at(0, v)[1] + 5, num(v), '#555', at='end', size=14)
    for v in (20, 40, 60):
        s.line(at(v, 0)[0], y0 - 4, at(v, 0)[0], y0 + 4, WOOD, 2)
    s.text(x0 + 200, y0 + 46, t['east'], size=14)
    s.text(x0 - 12, 20, t['north'], at='end', size=14)
    s.line(*at(40, 0), *at(40, 70), ORANGE, 2, '5 5')
    s.line(*at(0, 70), *at(40, 70), BLUE, 2, '5 5')
    s.add(person('alice', at(40, 0)[0], y0 - 2, .55, 1, 30), person('oliver', at(0, 70)[0] - 72, at(0, 70)[1] + 38, .55, 1, 20))
    s.text(at(40, 0)[0] + 24, y0 - 24, t['alice'], ORANGE, at='start', size=15, bold=True)
    s.text(at(0, 70)[0] - 74, at(0, 70)[1] + 58, t['oliver'], BLUE, size=15, bold=True)
    beside = {1: (14, 5), 2: (14, 8), 3: (-9, -8), 4: (-9, -6), 5: (-3, -11), 6: (5, -11)}
    for k in range(1, EVENING + 1):
        s.dot(*at(*ring(k)), INK, 4)
        x, y = at(*ring(k))
        s.text(x + beside[k][0], y + beside[k][1], k, size=14, bold=True)
    goat(s, *at(*HOME), .9)
    tree(s, *at(*BUSH), GREEN, .6)
    s.line(at(*HOME)[0] + 20, at(*HOME)[1], 505, 86, GREY, 1.2)
    s.text(511, 91, t['goat'], at='start', size=15)
    s.text(at(*BUSH)[0] + 16, at(*BUSH)[1], t['bush'], at='start', size=15)
    post(s, x0, y0)
    s.text(x0 - 12, y0 + 22, t['middle'], at='end', size=14)
    return s


def circles(t, num):
    s, u, cx, cy = Sheet(700, 410), 9.5, 320, 200

    def at(x, y):
        return cx + (float(x) - HOME[0]) * u, cy - (float(y) - HOME[1]) * u
    for r, colour in ((20, BLUE), (10, ORANGE)):
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r * u}" fill="{colour}" fill-opacity=".08"/>')
        s.ring(cx, cy, r * u, colour=colour, width=2.2, dash='')
    for k in range(3, 13):
        s.dot(*at(*ring(k)), GREY if k == 3 else BLUE if k < 7 else ORANGE, 5)
    beside = {3: (-14, 5), 4: (-10, 18), 5: (-2, 20), 6: (0, 21), 7: (4, -12)}
    for k, (a, b) in beside.items():
        x, y = at(*ring(k))
        s.text(x + a, y + b, k, size=15, bold=True)
    goat(s, cx, cy, 1.1)
    s.line(cx + 200 * cos(.45), cy - 190 * sin(.45), 545, 90, GREY, 1.2)
    s.text(552, 95, f"{t['circle']} 20", BLUE, at='start', bold=True)
    s.line(cx + 95 * cos(-.2), cy + 95 * sin(.2), 545, 240, GREY, 1.2)
    s.text(552, 245, f"{t['circle']} 10", ORANGE, at='start', bold=True)
    return s


def two_numbers(t, num):
    s, x0, y0, w, v = Sheet(700, 350), 66, 285, 46, 2.9
    s.arrow(x0, y0, x0 + 12.9 * w, y0, GREY, 1.5, head=9)
    s.arrow(x0, y0, x0, 22, GREY, 1.5, head=9)
    for k in range(1, 13):
        s.text(x0 + k * w, y0 + 21, k, '#555', size=14)
    for j in (0, 20, 40, 60, 80):
        s.text(x0 - 10, y0 - j * v + 5, num(j), '#555', at='end', size=14)
    s.text(x0 + 6 * w, y0 + 48, t['ring'], size=15)
    s.text(x0 + 10, 26, t['steps'], at='start', size=15)
    for end, i, colour in ((60, 0, ORANGE), (80, 1, BLUE)):
        s.line(x0, y0 - end * v, x0 + 12.5 * w, y0 - end * v, colour, 1.5, '7 6')
        s.curve([(x0 + k * w, y0 - float(ring(k)[i]) * v) for k in range(1, 13)], colour, 1.2)
        for k in range(1, 13):
            s.dot(x0 + k * w, y0 - float(ring(k)[i]) * v, colour, 5)
    s.text(x0 + 2 * w + 22, y0 - 36 * v + 30, 'Alice', ORANGE, at='start', bold=True)
    s.text(x0 + 5 * w, y0 - 66 * v, 'Oliver', BLUE, at='start', bold=True)
    return s


def triangle(t, num):
    s, u, x0, y0 = Sheet(700, 250), 24, 160, 190
    end = (x0 + 15 * u, y0 - 5 * u)
    s.line(x0, y0, end[0], y0, ORANGE, 4)
    s.line(end[0], y0, *end, BLUE, 4)
    s.line(x0, y0, *end, INK, 3, '9 6')
    s.path(f'M{end[0] - 14} {y0}v-14h14', stroke=GREY, width=1.5)
    s.text(x0 + 7.5 * u, y0 + 28, t['meast'], ORANGE, bold=True)
    s.text(end[0] + 12, y0 - 45, t['mnorth'], BLUE, at='start', bold=True)
    s.text(x0 + 6.2 * u, y0 - 76, t['dist'], bold=True)
    s.dot(x0, y0, INK, 6)
    s.text(x0 - 14, y0 + 6, t['bell'], at='end', bold=True)
    goat(s, *end)
    s.text(end[0] + 26, end[1] - 8, t['goat'], at='start', size=15)
    return s


def to_and_fro(t, num):
    s, u, x0, y0 = Sheet(700, 360), 4.3, 130, 180

    def at(x, y):
        return x0 + float(x) * u, y0 - float(y) * u
    s.arrow(x0 - 20, y0, x0 + 70 * u, y0, GREY, 1.5, head=9)
    for v in (20, 40, 60):
        s.line(at(v, 0)[0], y0 - 4, at(v, 0)[0], y0 + 4, GREY, 1.5)
        s.text(at(v, 0)[0], y0 + 21, num(v), '#555', size=14)
    s.text(x0 + 70 * u + 8, y0 + 5, t['east'], at='start', size=14)
    s.curve([at(*undecided(k)) for k in range(1, 9)], '#b9b3a4', 1.5)
    tree(s, x0, at(0, 30)[1] + 6)
    tree(s, x0, at(0, -30)[1] + 6, '#b5523c')
    for k in range(1, 40):
        x, y = at(*undecided(k))
        s.dot(x, y, BLUE if k % 2 == 0 else ORANGE, 5 if k < 9 else 3)
        if k < 7:
            s.text(x + (13 if k == 6 else 0), y + (20 if k == 6 else -12 if k % 2 == 0 else 22), k, size=14, bold=True)
    s.text(x0 - 52, at(0, 30)[1], t['oak'], at='end', size=15, bold=True)
    s.text(x0 - 30, at(0, -30)[1], t['apple'], at='end', size=15, bold=True)
    s.ring(*at(0, 30), 10 * u, colour=INK, width=1.8, dash='5 5')
    s.line(x0 + 30, at(0, 30)[1] - 31, 400, 26, GREY, 1.2)
    for i, word in enumerate(t['ten']):
        s.text(408, 32 + 20 * i, word, at='start', size=15)
    for i, word in enumerate(t['sixty']):
        s.text(420, 262 + 20 * i, word, at='start', size=15)
    s.text(300, at(0, 30)[1] + 5, t['even'], BLUE, at='start', size=15, bold=True)
    s.text(420, at(0, -30)[1] + 5, t['odd'], ORANGE, at='start', size=15, bold=True)
    return s


def slipping_out(t, num):
    s, u = Sheet(700, 330), 3.6

    def at(x, y):
        return 30 + float(x) * u, 325 - float(y) * u
    bow = [p for p in fence(at, 18, 74) if p[1] > 14 and p[0] > 30]
    s.poly([(30, bow[-1][1]), (30, 280), (bow[0][0], 280), *bow], GRASS)
    for a, b in zip(bow[::8], bow[4::8], strict=False):
        s.line(*a, *b, WOOD, 3)
    for k in range(1, 16):
        s.dot(*at(*ring(k)), INK, 4 if k < 7 else 3)
    x, y = at(*HOME)
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>')
    s.text(x + 14, y - 2, t['limit'], ORANGE, at='start', bold=True)
    s.text(190, 314, t['panels'][0], bold=True)
    s.path('M400 200C390 110 470 60 540 90S580 180 570 210S520 280 470 272S405 250 400 200z', GRASS, WOOD, 3.5)
    for k in range(1, 12):
        s.dot(556 - 130 / k ** .9, 150 + 70 / k, INK, 4)
    x, y = 632, 150
    s.ring(x, y, 44, colour=ORANGE, width=2.2, dash='')
    s.dot(x, y, ORANGE, 6)
    s.text(x + 12, y + 6, 'a', italic=True, size=17)
    s.text(x, y - 56, t['rope'], ORANGE, size=15, bold=True)
    s.text(490, 314, t['panels'][1], bold=True)
    return s


def steps_without_end(t, num):
    s, u, x0, y0 = Sheet(700, 210), 185, 34, 120
    s.arrow(x0, y0, 690, y0, GREY, 1.5, head=9)
    for v in range(4):
        s.line(x0 + v * u, y0 - 5, x0 + v * u, y0 + 5, INK, 2)
        s.text(x0 + v * u, y0 + 26, num(v), '#555', size=14)
    for n, (a, b) in enumerate(((0, 1), (1, 2), (2, 4), (4, 8), (8, 16))):
        colour = BLUE if n % 2 == 0 else ORANGE
        for k in range(a + 1, b + 1):
            p, q = x0 + float(harmonic(k - 1)) * u, x0 + float(harmonic(k)) * u
            s.path(f'M{p:.1f} {y0}Q{(p + q) / 2:.1f} {y0 - (q - p) * .5:.1f} {q:.1f} {y0}', stroke=colour, width=2)
        p, q = x0 + float(harmonic(a)) * u, x0 + float(harmonic(b)) * u
        words = ['1', '1/2', '1/3 + 1/4', '1/5 + ... + 1/8', '1/9 + ... + 1/16'][n]
        s.text((p + q) / 2, 24, words, colour, size=14, bold=True)
        if n > 1:
            s.text((p + q) / 2, 44, t['more'], colour, size=14)
        s.line(p + 3, y0 + 42, q - 3, y0 + 42, colour, 5)
    s.text(350, 200, t['steps'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    pictures = (two_ears, circles, two_numbers, triangle, to_and_fro, slipping_out, steps_without_end, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert hypot(*HOME) == 100 and atan2(*HOME[::-1]) > 0
both(draw, TEXT)
