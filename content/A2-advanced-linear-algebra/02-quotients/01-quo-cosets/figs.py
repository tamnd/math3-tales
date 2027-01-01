"""The pictures of A2 2.1: the floor of the gallery from above, the light, and the slats of the blind."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import BUCKETS, CAT, LIGHT, NEAR, STOOL, slat

LAMP = '#f2d98b'
TEXT = {
    'en': dict(blind='blind', lamp='lamp', nail='nail', cat='cat', stool='stool', bucket='buckets', slats='slat', one='less than 1 slat', far='1.2 slats: too far', sum='sum',
               road=[('One shadow', 'three buckets'), ('W', 'what we do not see'), ('Coset v + W', 'all with one shadow'),
                     ('Test', 'is u − v in W?'), ('Partition', 'no gap, no crossing'), ('Solutions', 'one plus all of W')],
               titles=['The floor from above: the light of the lamp passes three buckets and ends on slat 1 of the blind',
                       'One line of light with three labels, and the differences (2, 1) and (4, 2)',
                       'Many parallel lines on the floor, each with the number of its slat. The line through the nail is dark. The blind is on the left',
                       'Three shadows at 0, 0.6 and 1.2 on a line of slats',
                       'Three parallel planes in space, with the sums 1, 2 and 3, and the difference of two points of the third',
                       'Six steps: one shadow, W, coset, test, partition, solutions']),
    'vi': dict(blind='mành', lamp='đèn', nail='đinh', cat='mèo', stool='ghế', bucket='ba cái xô', slats='nan', one='chưa tới 1 nan', far='1,2 nan: quá xa', sum='tổng',
               road=[('Một cái bóng', 'ba cái xô'), ('W', 'thứ ta bỏ qua'), ('Lớp kề v + W', 'mọi thứ chung một bóng'),
                     ('Phép thử', 'u − v thuộc W?'), ('Phân hoạch', 'không hở, không cắt'), ('Tập nghiệm', 'một nghiệm cộng cả W')],
               titles=['Sàn nhà nhìn từ trên xuống: ánh đèn đi qua ba cái xô và kết thúc ở nan 1 của tấm mành',
                       'Một vệt sáng mang ba tấm nhãn, và hai hiệu (2, 1), (4, 2)',
                       'Nhiều đường song song trên sàn, mỗi đường mang số nan của mình. Đường qua chiếc đinh tô đậm. Tấm mành ở bên trái',
                       'Ba cái bóng ở 0, ở 0,6 và ở 1,2 trên một hàng nan',
                       'Ba mặt phẳng song song trong không gian, có tổng 1, 2 và 3, và hiệu của hai điểm trên mặt thứ ba',
                       'Sáu bước: một cái bóng, W, lớp kề, phép thử, phân hoạch, tập nghiệm']),
}


def grid(s, p, xs, ys):
    for x in range(xs[0], xs[1] + 1):
        s.line(*p(x, ys[0]), *p(x, ys[1]), PALE, 1)
    for y in range(ys[0], ys[1] + 1):
        s.line(*p(xs[0], y), *p(xs[1], y), PALE, 1)


def beam(n, xs, ys):
    """The part of the line 2y - x = n inside a window."""
    ends = []
    for x, y in ((xs[0], (n + xs[0]) / 2), (xs[1], (n + xs[1]) / 2), (2 * ys[0] - n, ys[0]), (2 * ys[1] - n, ys[1])):
        if xs[0] <= x <= xs[1] and ys[0] <= y <= ys[1] and (x, y) not in ends:
            ends.append((x, y))
    return sorted(ends)[0], sorted(ends)[-1]


def label(s, x, y, words, colour=INK, wide=62):
    s.rect(x, y - 19, wide, 26, '#fff', colour, 1.5, r=5)
    s.text(x + wide / 2, y - 1, words, colour, size=15, bold=True)


def floor(t, num):
    s, p = Sheet(700, 420), Plane(110, 370, 68)
    grid(s, p, (0, 7), (0, 5))
    for n in range(-6, 11):
        a, b = beam(n, (0, 7), (0, 5))
        s.line(*p(*a), *p(*b), LAMP, 2)
    a, b = beam(1, (0, 7), (0, 5))
    s.arrow(*p(*b), *p(*a), ORANGE, 3.5, head=14)
    s.rect(100, 28, 9, 344, INK)
    for n in range(11):
        x, y = p(0, n / 2)
        s.line(x - 14, y, x - 1, y, INK, 3)
        s.text(x - 22, y + 5, n, ORANGE if n == 1 else INK, 'end', 18 if n == 1 else 14, bold=n == 1)
    s.text(104, 18, t['blind'], size=15, bold=True)
    for k, q in enumerate(BUCKETS):
        s.dot(*p(*q), INK, 12, k + 1)
    s.text(p(3, 2)[0] + 16, p(3, 2)[1] + 24, t['bucket'], at='start', size=15, bold=True)
    for q, word, dx, dy in ((CAT, t['cat'], 14, -10), (STOOL, t['stool'], 14, -8)):
        s.dot(*p(*q), BLUE, 7)
        s.text(p(*q)[0] + dx, p(*q)[1] + dy, word, BLUE, 'start', 15, bold=True)
    s.dot(*p(0, 0), '#b58b45', 7)
    s.text(p(0, 0)[0] + 12, p(0, 0)[1] + 20, t['nail'], at='start', size=15)
    x, y = p(7, 5)
    s.dot(x + 62, y - 6, '#e8b93c', 16)
    s.text(x + 62, y + 32, t['lamp'], size=15, bold=True)
    s.arrow(x + 44, y + 3, x + 12, y + 19, '#c99a1e', 3)
    for k in range(1, 8):
        s.text(p(k, 0)[0], 392, k, GREY, size=14)
    s.text(p(7, 0)[0] + 22, 392, 'x', size=15, italic=True)
    return s


def three_names(t, num):
    s, p = Sheet(700, 330), Plane(70, 285, 80)
    grid(s, p, (0, 7), (0, 3))
    a, b = beam(1, (0, 6), (0, 3))
    s.line(*p(-.4, .3), *p(5.7, 3.35), ORANGE, 3)
    for q in BUCKETS:
        s.dot(*p(*q), INK, 7)
    for q, dx, dy in ((BUCKETS[0], -56, -22), (BUCKETS[1], -78, -20), (BUCKETS[2], -112, -12)):
        x, y = p(*q)
        label(s, x + dx, y + dy, f'({q[0]}, {q[1]}) + W', wide=96)
    for q, d, lift in ((BUCKETS[0], LIGHT, 32), (BUCKETS[0], (4, 2), 78)):
        x1, y1 = p(*q)
        x2, y2 = p(q[0] + d[0], q[1] + d[1])
        ox, oy = lift * .447, lift * .894  # a shift at a right angle to the light, so the arrow does not cover the line
        s.line(x1, y1, x1 + ox, y1 + oy, GREY, 1.2, '3 4')
        s.line(x2, y2, x2 + ox, y2 + oy, GREY, 1.2, '3 4')
        s.arrow(x1 + ox, y1 + oy, x2 + ox, y2 + oy, BLUE, 3)
        s.text(x2 + ox + 8, y2 + oy + 8, f'({d[0]}, {d[1]})', BLUE, 'start', 16, bold=True)
    s.dot(*p(0, 0), '#b58b45', 6)
    s.text(p(0, 0)[0], p(0, 0)[1] + 24, t['nail'], size=15)
    return s


def ruled(t, num):
    xs, ys = (0, 8), (-2, 4)
    s, p = Sheet(700, 440), Plane(130, 300, 62)
    grid(s, p, xs, ys)
    for n in range(2 * ys[0] - xs[1] + 1, 2 * ys[1]):
        a, b = beam(n, xs, ys)
        s.line(*p(*a), *p(*b), INK if n == 0 else ORANGE, 4 if n == 0 else 1.8)
    left = p(0, 0)[0]
    s.rect(left - 9, p(0, ys[1])[1] - 8, 9, 62 * 6 + 16, INK)
    for n in range(2 * ys[0], 2 * ys[1] + 1):
        y = p(0, n / 2)[1]
        s.line(left - 15, y, left - 1, y, INK, 3)
        s.text(left - 24, y + 5, num(n), at='end', size=18 if n == 0 else 15, bold=n == 0)
    s.text(p(8, 4)[0] + 10, p(8, 4)[1] + 6, 'W', at='start', size=19, bold=True)
    s.dot(*p(0, 0), '#b58b45', 7)
    s.rect(left + 8, p(0, 0)[1] + 10, 52, 22, '#fff')
    s.text(left + 34, p(0, 0)[1] + 26, t['nail'], size=15, bold=True)
    for q in BUCKETS:
        s.dot(*p(*q), INK, 6)
    s.dot(*p(*CAT), BLUE, 6)
    s.text(left - 38, p(0, 4)[1] - 18, t['slats'], size=15, bold=True)
    return s


def nearly(t, num):
    s, x0, u = Sheet(700, 210), 130, 330
    s.line(x0 - 60, 120, x0 + 1.4 * u, 120, INK, 2)
    for k in range(-1, 8):
        s.line(x0 + k * u / 5, 114, x0 + k * u / 5, 126, INK, 1.2)
    for v in NEAR:
        x = x0 + float(v) * u
        s.dot(x, 120, ORANGE, 11)
        s.text(x, 154, num(float(v)), bold=True)
    for a, b in ((0, 1), (1, 2)):
        x1, x2 = (x0 + float(NEAR[k]) * u for k in (a, b))
        s.path(f'M{x1} 104 Q{(x1 + x2) / 2} 50 {x2} 104', stroke=BLUE, width=2.5)
        s.text((x1 + x2) / 2, 66, t['one'], BLUE, size=15, bold=True)
    x2 = x0 + float(NEAR[2]) * u
    s.size(x0, 176, x2, 176)
    s.text((x0 + x2) / 2, 200, t['far'], size=15, bold=True)
    return s


def pad(t, num):
    """Space, seen at a slant: the point (x, y, z) goes to a place on the sheet."""
    s, x0, y0 = Sheet(700, 420), 300, 285

    def at(x, y, z):
        return x0 - 62 * x + 88 * y, y0 + 32 * x + 14 * y - 74 * z

    for end, name in (((3.35, 0, 0), 'x'), ((0, 3.6, 0), 'y'), ((0, 0, 3.35), 'z')):
        s.arrow(*at(0, 0, 0), *at(*end), GREY, 1.5, head=9)
        x, y = at(*(1.07 * v for v in end))
        s.text(x, y + 5, name, size=16, italic=True)
    for total, colour, shade in ((1, BLUE, .30), (2, BLUE, .22), (3, ORANGE, .20)):
        s.poly([at(total, 0, 0), at(0, total, 0), at(0, 0, total)], colour, colour, 2, shade)
        x, y = at(0, 0, total)
        s.text(x + 14, y + 6, f"{t['sum']} {total}", colour, 'start', 16, bold=True)
    a, b = at(1, 1, 1), at(3, 0, 0)
    s.arrow(*a, *b, INK, 3)
    s.dot(*a, INK, 6)
    s.dot(*b, INK, 6)
    for x, y, words in ((a[0] + 46, a[1] + 1, '(1, 1, 1)'), ((a[0] + b[0]) / 2 - 20, (a[1] + b[1]) / 2 - 20, '(2, \u22121, \u22121)')):
        s.rect(x - 38, y - 12, 76, 24, '#fff', INK, 1, r=5)
        s.text(x, y + 5, words, size=15, bold=True)
    s.text(b[0] - 12, b[1] - 8, '(3, 0, 0)', at='end', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert slat(CAT) == 2 and slat(STOOL) == 4
    for n, (picture, title) in enumerate(zip((floor, three_names, ruled, nearly, pad, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
