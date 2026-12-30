"""The nine pictures of A1 14.3, drawn from the numbers of the tale."""

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import FIVE, LEAVES, PEAS, RING, SLIP, W1, W2, along, centred, cov, directions, mean, scores, unit

LEAF, PETAL = '#4f8a4c', '#7a5ea8'
TEXT = {
    'en': dict(
        plan='the bed from above', gate='gate', path='path', fromgate='from the gate', fromside='from the path at the side', width='along the width', length='along the length', slant='between the two',
        var='variance', angle='angle of the line', first='first', second='second', turned='turned', nine='9 times as long', one='just as before', before='arrow', after='S times arrow', moved='S times arrow, turned',
        size='first score: size', shape='second score: shape', old='width and length', new='size and shape', total='total 10', leaf='Leaf', flower='Flower', foot='its shadow on the line', point='leaf', score='score', recipe='the weights of the four features',
        f=['sepal length', 'sepal width', 'petal length', 'petal width'], ring='a ring', slip='a slip of the pen', peas='two rows of sweet peas', none='every line: 0.55', true='without the slip', wrong='14 in place of 4', long='along: 10.48', across='across: 1.05',
        bands=['weak', 'strong'], road=[('Centre', 'average at the origin'), ('Matrix S', 'variances, covariances'), ('Eigenvectors', 'arrows that do not turn'), ('Order', 'largest variance first'), ('Scores', 'new numbers'), ('Look', 'ring? slip? small gap?')],
        titles=['A bed of thirty-one irises in one row. From the gate one sees one flower, and from the side all of them', 'The shadows of five leaves on three lines. The variances are 5, 5 and 9',
                'The variance along a line that turns from 0 to 180 degrees. It is 9 at 45 degrees and 1 at 135 degrees',
                'The matrix S turns the arrow (1, 0) to (5, 4). It makes the arrow (1, 1) nine times as long, and it leaves the arrow (minus 1, 1) as it is',
                'The five leaves on a map with the size to the right and the shape upwards', 'Two bars of the same length: 5 and 5, and 9 and 1',
                'The five irises on one line, and the weights of the four features: 0.28, minus 0.04, 0.88 and 0.39',
                'Three clouds: a ring, the five leaves with one wrong number, and two rows of sweet peas', 'Six steps: centre, matrix S, eigenvectors, order, scores, look']),
    'vi': dict(
        plan='luống hoa nhìn từ trên xuống', gate='cổng', path='lối đi', fromgate='nhìn từ cổng', fromside='nhìn từ lối đi bên cạnh', width='dọc theo chiều rộng', length='dọc theo chiều dài', slant='nằm giữa hai chiều',
        var='phương sai', angle='góc của đường thẳng', first='thứ nhất', second='thứ hai', turned='bị xoay', nine='dài gấp 9 lần', one='giữ nguyên', before='mũi tên', after='S nhân mũi tên', moved='S nhân mũi tên, bị xoay',
        size='tọa độ thứ nhất: cỡ', shape='tọa độ thứ hai: dáng', old='rộng và dài', new='cỡ và dáng', total='tổng 10', leaf='Lá', flower='Bông', foot='bóng của lá trên đường thẳng', point='chiếc lá', score='tọa độ', recipe='hệ số của bốn đặc điểm',
        f=['chiều dài lá đài', 'chiều rộng lá đài', 'chiều dài cánh', 'chiều rộng cánh'], ring='một vòng tròn', slip='một lần lỡ bút', peas='hai hàng đậu thơm', none='đường nào cũng 0,55', true='khi không lỡ bút', wrong='14 chứ không phải 4', long='dọc: 10,48', across='ngang: 1,05',
        bands=['yếu', 'mạnh'], road=[('Định tâm', 'trung bình về gốc'), ('Ma trận S', 'bảng của mọi cặp'), ('Vector riêng', 'mũi tên không bị xoay'), ('Xếp thứ tự', 'lớn đứng trước'), ('Tọa độ mới', 'những con số mới'), ('Vẽ ra xem', 'có gì lạ không?')],
        titles=['Một luống ba mươi mốt bông diên vĩ xếp một hàng. Từ cổng chỉ thấy một bông, từ bên cạnh thấy đủ', 'Bóng của năm chiếc lá trên ba đường thẳng. Phương sai lần lượt là 5, 5 và 9',
                'Phương sai dọc theo một đường thẳng xoay từ 0 đến 180 độ, bằng 9 ở 45 độ và bằng 1 ở 135 độ',
                'Ma trận S xoay mũi tên (1; 0) thành (5; 4), kéo giãn mũi tên (1; 1) dài gấp chín lần và giữ nguyên mũi tên (âm 1; 1)',
                'Năm chiếc lá trên tấm bản đồ có cỡ lá nằm ngang và dáng lá thẳng đứng', 'Hai thanh dài bằng nhau: 5 và 5, 9 và 1',
                'Năm bông diên vĩ trên một đường thẳng, và hệ số của bốn đặc điểm: 0,28; âm 0,04; 0,88; 0,39',
                'Ba đám mây: một vòng tròn, năm chiếc lá có một số ghi sai, hai hàng đậu thơm', 'Sáu bước: định tâm, ma trận S, vector riêng, xếp thứ tự, tọa độ mới, vẽ ra xem']),
}


def leaf(s, x, y, w, h):
    """A pumpkin leaf that is w wide and h long. (x, y) is the end of its stalk, and the leaf hangs from it."""
    a, b = w / 2, h
    s.path(f'M0 {b*.16:.1f}C{-a*.15:.1f} {-b*.06:.1f} {-a*.75:.1f} {-b*.04:.1f} {-a*.86:.1f} {b*.22:.1f}C{-a*1.04:.1f} {b*.42:.1f} {-a*1.04:.1f} {b*.56:.1f} {-a*.72:.1f} {b*.72:.1f}'
           f'C{-a*.45:.1f} {b*.82:.1f} {-a*.2:.1f} {b*.92:.1f} 0 {b:.1f}C{a*.2:.1f} {b*.92:.1f} {a*.45:.1f} {b*.82:.1f} {a*.72:.1f} {b*.72:.1f}'
           f'C{a*1.04:.1f} {b*.56:.1f} {a*1.04:.1f} {b*.42:.1f} {a*.86:.1f} {b*.22:.1f}C{a*.75:.1f} {-b*.04:.1f} {a*.15:.1f} {-b*.06:.1f} 0 {b*.16:.1f}z',
           LEAF, LEAF, width=1.5, opacity=.35, extra=f'transform="translate({x:.1f} {y:.1f})"')
    s.line(x, y + b * .14, x, y + b * .88, LEAF, 1.5)


def iris(s, x, y, h):
    """An iris that stands at (x, y) and is h high."""
    s.line(x, y, x, y - h * .62, LEAF, max(1.5, h * .03))
    s.path(f'M0 0C{h*.03:.1f} {-h*.2:.1f} {h*.1:.1f} {-h*.35:.1f} {h*.16:.1f} {-h*.42:.1f}C{h*.12:.1f} {-h*.2:.1f} {h*.06:.1f} {-h*.05:.1f} 0 0z', LEAF, opacity=.7, extra=f'transform="translate({x:.1f} {y:.1f})"')
    for side in (-1, 1):
        s.path(f'M0 {-h*.68:.1f}C{side*h*.16:.1f} {-h*.76:.1f} {side*h*.26:.1f} {-h*.62:.1f} {side*h*.2:.1f} {-h*.46:.1f}C{side*h*.1:.1f} {-h*.5:.1f} {side*h*.03:.1f} {-h*.58:.1f} 0 {-h*.68:.1f}z',
               PETAL, opacity=.75, extra=f'transform="translate({x:.1f} {y:.1f})"')
    s.path(f'M0 {-h*.62:.1f}C{-h*.16:.1f} {-h*.76:.1f} {-h*.1:.1f} {-h*.96:.1f} 0 {-h:.1f}C{h*.1:.1f} {-h*.96:.1f} {h*.16:.1f} {-h*.76:.1f} 0 {-h*.62:.1f}z', PETAL, opacity=.55, extra=f'transform="translate({x:.1f} {y:.1f})"')


def bed(t, num):
    s = Sheet(700, 370)
    s.text(410, 24, t['plan'], size=15)
    s.rect(180, 40, 470, 40, SAND, r=8)
    for i in range(31):
        s.dot(190 + 15 * i, 60, PETAL, 5)
    s.line(92, 38, 92, 82, INK, 4)
    s.text(92, 28, t['gate'], size=15)
    s.arrow(104, 60, 168, 60, ORANGE, 3)
    s.arrow(415, 124, 415, 88, BLUE, 3)
    s.text(430, 116, t['path'], at='start', size=15)
    s.line(210, 150, 210, 330, PALE, 2)
    s.line(30, 320, 180, 320, GREY, 1.5)
    s.line(230, 320, 680, 320, GREY, 1.5)
    iris(s, 105, 320, 130)
    for i in range(31):
        iris(s, 240 + 14 * i, 320, 46 + 5 * ((i * 7) % 4))
    s.text(105, 350, t['fromgate'], ORANGE, bold=True)
    s.text(455, 350, t['fromside'], BLUE, bold=True)
    return s


def shadows(t, num):
    s, k = Sheet(700, 354), 21
    for i, (name, w) in enumerate(((t['width'], (1, 0)), (t['length'], (0, 1)), (t['slant'], W1))):
        p = Plane(118 + 232 * i, 165, k)
        reach = 4.9
        s.line(*p(-reach * w[0], -reach * w[1]), *p(reach * w[0], reach * w[1]), INK, 2)
        at = scores(LEAVES, w)
        for z, a in zip(centred(LEAVES), at, strict=True):
            s.line(*p(*z), *p(a * w[0], a * w[1]), GREY, 1.3, '3 4')
        for a in at:
            s.dot(*p(a * w[0], a * w[1]), ORANGE, 6)
        for z in centred(LEAVES):
            s.dot(*p(*z), LEAF, 4)
        s.text(118 + 232 * i, 28, name, bold=True)
        s.text(118 + 232 * i, 296, f"{t['var']} {num(round(along(cov(LEAVES), w), 9), 0)}")
    s.dot(190, 334, LEAF, 4)
    s.text(202, 339, t['point'], at='start', size=15)
    s.dot(330, 334, ORANGE, 6)
    s.text(344, 339, t['foot'], at='start', size=15)
    return s


def curve(t, num):
    s = Sheet(700, 330)
    x0, y0 = 90, 270
    X, Y = lambda a: x0 + a * 3, lambda v: y0 - v * 23
    for v in range(1, 11, 2):
        s.line(x0, Y(v), X(180), Y(v), PALE, 1)
        s.text(x0 - 10, Y(v) + 5, num(v), GREY, at='end', size=14)
    for a in (0, 45, 90, 135, 180):
        s.line(X(a), y0, X(a), y0 + 5, GREY, 1.5)
        s.text(X(a), y0 + 22, f'{a}°', GREY, size=14)
    s.arrow(x0, y0, X(180) + 18, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, Y(10.4), GREY, 1.5, head=8)
    s.text(x0, Y(10.4) - 8, t['var'], size=15)
    s.text(X(90), y0 + 46, t['angle'], size=15)
    s.curve([(X(a), Y(along(cov(LEAVES), unit(a)))) for a in range(0, 181, 2)], BLUE)
    for a, v, dy in ((45, 9, -14), (135, 1, -14)):
        s.dot(X(a), Y(v), ORANGE, 7)
        s.text(X(a), Y(v) + dy, num(v), ORANGE, bold=True, size=18)
    for a in (0, 90, 180):
        s.dot(X(a), Y(5), GREY, 5)
    return s


def arrows(t, num):
    s, k = Sheet(700, 330), 17
    sep = '; ' if num(.5) == '0,5' else ', '
    for i, (v, name, colour) in enumerate((((1, 0), t['turned'], GREY), ((1, 1), t['nine'], ORANGE), ((-1, 1), t['one'], ORANGE))):
        x0 = (60, 280, 570)[i]
        p = Plane(x0, 225, k)
        w = tuple(sum(a * b for a, b in zip(r, v, strict=True)) for r in cov(LEAVES))
        lo = -3 if i == 2 else 0
        s.arrow(*p(lo, 0), *p(10, 0) if i == 1 else p(6 if i == 0 else 3, 0), GREY, 1.2, head=8)
        s.arrow(*p(0, 0), *p(0, 9.8 if i == 1 else 6), GREY, 1.2, head=8)
        s.arrow(*p(0, 0), *p(*w), colour if i else BLUE, 5 if i == 2 else 3)
        s.arrow(*p(0, 0), *p(*v), INK, 2.5, head=8)
        mid = (110, 365, 570)[i]
        s.text(mid, 262, name, bold=True)
        show = lambda q: '(' + sep.join(num(x) for x in q) + ')'
        s.text(mid, 286, f'{show(v)} → {show(w)}')
    for x, colour, word in ((40, INK, t['before']), (180, BLUE, t['moved']), (450, ORANGE, t['after'])):
        s.arrow(x, 314, x + 34, 314, colour, 3)
        s.text(x + 44, 319, word, at='start', size=15)
    return s


def chart(t, num):
    s = Sheet(700, 370)
    p = Plane(390, 170, 62)
    s.arrow(*p(-5.4, 0), *p(4.5, 0), GREY, 1.5, head=9)
    s.arrow(*p(0, -2.4), *p(0, 2.5), GREY, 1.5, head=9)
    for i, (a, b, (w, h)) in enumerate(zip(scores(LEAVES, W1), scores(LEAVES, W2), LEAVES, strict=True)):
        x, y = p(a, b)
        leaf(s, x, y - h * 5.5, w * 11, h * 11)
        s.text(x if i != 2 else x - 34, y - h * 5.5 - 8 if i != 2 else y + 46, f"{t['leaf']} {i + 1}", size=15)
    s.text(p(4.5, 0)[0], 194, t['size'] + ' →', at='end', size=15)
    s.text(p(0, 2.5)[0] - 10, 24, t['shape'] + ' ↑', at='end', size=15)
    return s


def shares(t, num):
    s = Sheet(700, 190)
    for i, (name, (a, b), colours) in enumerate(((t['old'], (5, 5), (GREY, GREY)), (t['new'], (9, 1), (ORANGE, BLUE)))):
        y = 30 + 66 * i
        s.text(180, y + 26, name, at='end')
        s.rect(200, y, a * 44, 40, colours[0], opacity=.45, stroke='#fff')
        s.rect(200 + a * 44, y, b * 44, 40, colours[1], opacity=.45, stroke='#fff')
        s.text(200 + a * 22, y + 26, num(a), bold=True)
        s.text(200 + a * 44 + b * 22, y + 26, num(b), bold=True)
    s.size(200, 160, 640, 160)
    s.text(420, 182, t['total'], size=15)
    return s


def irises(t, num):
    s = Sheet(700, 330)
    w = directions(cov(FIVE))[0][1]
    X = lambda v: 350 + v * 105
    s.arrow(X(-3.2), 90, X(3.1), 90, GREY, 1.5, head=8)
    s.line(X(0), 84, X(0), 96, GREY, 1.5)
    s.text(X(0), 116, '0', GREY, size=14)
    for i, v in enumerate(scores(FIVE, w)):
        s.dot(X(v), 90, BLUE if i < 2 else ORANGE, 6)
        up = i not in (1, 4)
        s.text(X(v), 58 if up else 120, f"{t['flower']} {i + 1}", bold=True, size=15)
        s.text(X(v), 76 if up else 138, num(v, 2), size=15)
    s.text(X(3.1), 122, t['score'], at='end', size=15)
    s.text(350, 178, t['recipe'], bold=True)
    for j, v in enumerate(w):
        y = 188 + 32 * j
        s.text(240, y + 17, t['f'][j], at='end', size=15)
        s.rect(290 if v > 0 else 290 + v * 280, y, abs(v) * 280, 22, ORANGE if v > 0 else BLUE, opacity=.7)
        s.text(300 + max(v, 0) * 280, y + 17, num(v, 2), at='start', size=15)
    s.line(290, 184, 290, 314, INK, 1.5)
    return s


def failures(t, num):
    s = Sheet(700, 330)
    for i, name in enumerate((t['ring'], t['slip'], t['peas'])):
        s.text((110, 345, 582)[i], 28, name, bold=True)
    for x, y in RING:
        s.dot(110 + 72 * x, 150 - 72 * y, BLUE, 6)
    s.text(110, 290, t['none'], size=15)
    m, k = mean(SLIP), 14
    p = Plane(250, 220, k)
    a = directions(cov(SLIP))[0][1]
    s.line(*p(4 - 4.2, 5 - 4.2), *p(4 + 5, 5 + 5), GREY, 2, '6 5')
    s.line(*p(m[0] - 6.5 * a[0], m[1] - 6.5 * a[1]), *p(m[0] + 9 * a[0], m[1] + 9 * a[1]), ORANGE, 2.5)
    for j, q in enumerate(SLIP):
        s.dot(*p(*q), ORANGE if j == 2 else BLUE, 6)
    s.ring(*p(14, 5), 13, colour=ORANGE)
    s.line(262, 270, 290, 270, GREY, 2, '6 5')
    s.text(298, 275, t['true'], at='start', size=15)
    s.line(262, 296, 290, 296, ORANGE, 2.5)
    s.text(298, 301, t['wrong'], at='start', size=15)
    for x, y in PEAS:
        if y > 0:
            s.dot(582 + 17 * x, 150 - 17 * y, '#c0392b', 6)
        else:
            s.add(f'<circle cx="{582 + 17 * x}" cy="{150 - 17 * y}" r="5.3" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
    s.arrow(490, 200, 676, 200, ORANGE, 3)
    s.arrow(582, 118, 582, 78, GREY, 2)
    s.text(582, 228, t['long'], ORANGE, size=15)
    s.text(582, 68, t['across'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((bed, shadows, curve, arrows, chart, shares, irises, failures, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
