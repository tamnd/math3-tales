"""Pictures of A1 8.1: a town on rubber, arrows that lean, and lines that stay."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import MIRROR, PUSH, SHADOW, TOWN, TURN, A, circle, go

TEXT = {
    'en': dict(sep=',', true='The true town', rubber='The rubber map', hall='town hall', places=['bakery', 'post office', 'duck pond', 'station', 'old bridge'],
               east='east', north='north', before='true arrow', after='arrow on the rubber map', pull='direction of the pull',
               names=['longer', 'the same', 'shorter', 'gone', 'turned about', 'both'], goes='goes in', out='comes out',
               inn='before: all the same length', outt='after the machine', back='the other side', hatter='hatter',
               machines=['Mirror', 'Shadow at noon', 'Sideways push', 'Quarter turn'], stay=['2 lines stay', '2 lines stay', '1 line stays', 'no line stays'],
               axle='along the axle', town='a town', later='after the turn', keep='λ = 1',
               road=[('An arrow v', 'not zero'), ('Machine', 'work out Av'), ('Same line?', 'one factor for all entries'),
                     ('Eigenvector', 'with its whole line'), ('Eigenvalue λ', 'the factor')],
               titles=['A square town and the same town stretched along one diagonal', 'Five arrows before and after the machine',
                       'Twelve arrows of a circle and their images on an ellipse', 'One arrow and what six eigenvalues do to it',
                       'Houses on one line, each moved three times as far out', 'Four machines and the lines that they keep',
                       'A globe that turns about its axle', 'The road from an arrow to an eigenvalue']),
    'vi': dict(sep=';', true='Thị trấn thật', rubber='Bản đồ cao su', hall='tòa thị chính', places=['tiệm bánh', 'bưu điện', 'ao vịt', 'nhà ga', 'cầu cũ'],
               east='đông', north='bắc', before='mũi tên thật', after='mũi tên trên cao su', pull='hướng của sức kéo',
               names=['dài ra', 'như cũ', 'ngắn lại', 'mất hẳn', 'quay ngược', 'cả hai'], goes='đi vào', out='đi ra',
               inn='trước: dài bằng nhau', outt='sau khi qua máy', back='phía bên kia', hatter='tiệm mũ',
               machines=['Tấm gương', 'Bóng giữa trưa', 'Xô nghiêng', 'Quay 1/4 vòng'], stay=['giữ 2 đường', 'giữ 2 đường', 'giữ 1 đường', 'không đường nào'],
               axle='dọc theo trục', town='một thành phố', later='sau khi xoay', keep='λ = 1',
               road=[('Mũi tên v', 'khác vector 0'), ('Cỗ máy', 'tính Av'), ('Còn thẳng hàng?', 'các số cùng gấp λ lần'),
                     ('Vector riêng', 'cùng cả đường thẳng'), ('Trị riêng λ', 'số lần gấp lên')],
               titles=['Một thị trấn vuông và chính nó khi bị kéo dài theo đường chéo', 'Năm mũi tên trước và sau khi qua máy',
                       'Mười hai mũi tên trên đường tròn và ảnh của chúng trên elip', 'Một mũi tên và việc sáu trị riêng làm với nó',
                       'Các nhà trên một đường thẳng, nhà nào cũng dời xa gấp ba', 'Bốn cỗ máy và những đường thẳng chúng giữ nguyên',
                       'Quả địa cầu xoay quanh trục', 'Con đường từ một mũi tên đến trị riêng']),
}
PLACES = list(TOWN.values())


def at(x0, y0, u):
    return lambda p: (x0 + p[0] * u, y0 - p[1] * u)


def town_map(t, num):
    s, u = Sheet(700, 480), 38
    for x0, y0, m, title in ((90, 238, ((1, 0), (0, 1)), t['true']), (400, 300, A, t['rubber'])):
        p = at(x0, y0, u)
        s.poly([p(go(m, c)) for c in ((-1, -1), (2, -1), (2, 2), (-1, 2))], fill=SAND, stroke=INK, width=1.5)
        lo, hi = (-1, 2) if m != A else (-3, 6)  # the squares of the ruler, the same on both maps
        for k in range(lo, hi + 1):
            s.line(*p((k, lo)), *p((k, hi)), GREY, 1, '1 4')
            s.line(*p((lo, k)), *p((hi, k)), GREY, 1, '1 4')
        for k in (0, 1):
            s.line(*p(go(m, (k, -1))), *p(go(m, (k, 2))), GREY, 1)
            s.line(*p(go(m, (-1, k))), *p(go(m, (2, k))), GREY, 1)
        for i, place in enumerate(PLACES):
            s.dot(*p(go(m, place)), BLUE if m != A else ORANGE, 11, str(i + 1))
        s.rect(p((0, 0))[0] - 8, p((0, 0))[1] - 8, 16, 16, INK)
        s.text(x0 + (19 if m != A else -70), 40 if m == A else 130, title, bold=True)
    for i, name in enumerate(t['places']):
        s.dot(30, 320 + 27 * i, BLUE, 11, str(i + 1))
        s.text(50, 325 + 27 * i, name, at='start')
    s.rect(22, 446, 16, 16, INK)
    s.text(50, 460, t['hall'], at='start')
    s.arrow(620, 440, 660, 440, INK, 2)
    s.text(666, 445, t['east'], at='start', size=14)
    s.arrow(620, 440, 620, 400, INK, 2)
    s.text(620, 392, t['north'], size=14)
    return s


def leaning(t, num):
    s = Sheet(700, 420)
    p = s.plane(110, 310, 52, xs=(-1, 6), ys=(-1, 5), num=num)
    for i, v in enumerate(PLACES):
        w = go(A, v)
        s.arrow(*p(0, 0), *p(*w), ORANGE, 3.5)
        dx, dy, how = ((10, 18, 'start'), (4, -12, 'middle'), (12, 6, 'start'), (-10, -8, 'end'), (10, 24, 'start'))[i]
        s.text(p(*w)[0] + dx, p(*w)[1] + dy, t['places'][i], at=how)
    for v in PLACES:  # the true arrows lie on top, so no rubber arrow hides one
        s.line(*p(0, 0), *p(*v), BLUE, 3, '5 5')
        s.dot(*p(*v), BLUE, 4.5)
    s.line(464, 60, 504, 60, BLUE, 3, '5 5')
    s.dot(504, 60, BLUE, 4.5)
    s.text(516, 65, t['before'], at='start', size=14)
    s.arrow(464, 88, 508, 88, ORANGE, 3.5)
    s.text(516, 93, t['after'], at='start', size=14)
    s.arrow(500, 330, 545, 285, INK, 1.5, '4 4')
    s.arrow(500, 330, 455, 375, INK, 1.5, '4 4')
    s.text(530, 345, t['pull'], at='start', size=14)
    return s


def twelve(t, num):
    s, u = Sheet(700, 400), 52
    for x0, m, title in ((140, ((1, 0), (0, 1)), t['inn']), (480, A, t['outt'])):
        p = at(x0, 215, u)
        far = 1.6 if m != A else 3.35
        for d in ((1, 1), (1, -1)):
            k = far / 2 ** .5 if d == (1, 1) or m != A else 1.7 / 2 ** .5
            s.line(*p((-d[0] * k, -d[1] * k)), *p((d[0] * k, d[1] * k)), INK, 1.5, '6 5')
        s.poly([p(q) for q in circle(m, 120)], stroke=GREY, width=1.2)
        for k in range(12):
            v = cos(radians(15 + 30 * k)), sin(radians(15 + 30 * k))
            s.arrow(*p((0, 0)), *p(go(m, v)), ORANGE if k in (1, 4, 7, 10) else BLUE, 3 if k in (1, 4, 7, 10) else 2)
        s.text(x0, 390, title)
    s.text(620, 60, 'λ = ' + num(3), bold=True)
    s.text(590, 292, 'λ = ' + num(1), bold=True)
    return s


def numbers(t, num):
    s, x0, u = Sheet(700, 330), 345, 58
    names = [t['names'][0], t['names'][1], t['names'][2], t['names'][3], t['names'][4], '']
    s.line(x0, 40, x0, 312, GREY, 1.2, '4 4')
    for i, (lam, name) in enumerate(zip((3, 1, .5, 0, -1, -2), names, strict=True)):
        y = 62 + 47 * i
        s.text(30, y + 5, 'λ = ' + num(lam), at='start', bold=True)
        s.text(105, y + 5, name or t['names'][4], at='start')
        s.line(x0 - 2.05 * u, y, x0 + 3.3 * u, y, '#d0d0d0', 1)
        s.arrow(x0, y - 7, x0 + u, y - 7, BLUE, 4)
        s.arrow(x0, y + 7, x0 + lam * u, y + 7, ORANGE, 4)
    s.arrow(565, 40, 605, 40, BLUE, 4)
    s.text(614, 45, t['goes'], at='start', size=14)
    s.arrow(565, 66, 605, 66, ORANGE, 4)
    s.text(614, 71, t['out'], at='start', size=14)
    return s


def street(t, num):
    s, x0, u = Sheet(700, 250), 250, 62
    for y, m in ((80, 1), (180, 3)):
        s.line(30, y, 670, y, GREY, 1.5)
        s.rect(x0 - 8, y - 8, 16, 16, INK)
        for c, name in ((-1, t['back']), (1, t['places'][3]), (2, t['hatter'])):
            s.dot(x0 + c * m * u, y, BLUE if m == 1 else ORANGE, 8)
            if m == 1:
                s.text(x0 + c * u + (0 if c > 0 else -20), y - 18, name, size=14)
            s.text(x0 + c * m * u, y + 28, f'({num(c * m)}{t["sep"]} {num(c * m)})', size=14)
    for c in (-1, 1, 2):
        s.line(x0 + c * u, 114, x0 + 3 * c * u + (4 if c < 0 else -4), 170, GREY, 1.2, '4 4')
    s.text(x0, 208, t['hall'], size=14)
    s.text(40, 40, t['true'], at='start', bold=True)
    s.text(40, 240, t['rubber'], at='start', bold=True)
    return s


def four(t, num):
    s, u = Sheet(700, 300), 58
    keep = [((1, 0), (0, 1)), ((1, 0), (0, 1)), ((1, 0),), ()]
    for i, m in enumerate((MIRROR, SHADOW, PUSH, TURN)):
        p = at(88 + 175 * i, 150, u)
        s.text(p((0, 0))[0], 32, t['machines'][i], bold=True)
        for d in keep[i]:
            s.line(*p((-1.25 * d[0], -1.25 * d[1])), *p((1.25 * d[0], 1.25 * d[1])), INK, 1.5, '6 5')
        for v in ((1, 0), (0, 1), (.7, .7)):
            w = go(m, v)
            s.arrow(*p((0, 0)), *p(w), ORANGE, 5)
            s.arrow(*p((0, 0)), *p(v), BLUE, 2)
        s.text(p((0, 0))[0], 262, t['stay'][i])
        if i:
            s.line(175 * i, 20, 175 * i, 270, '#d0d0d0', 1)
    s.arrow(200, 288, 240, 288, BLUE, 2)
    s.text(248, 293, t['goes'], at='start', size=14)
    s.arrow(380, 288, 420, 288, ORANGE, 5)
    s.text(428, 293, t['out'], at='start', size=14)
    return s


def globe(t, num):
    s = Sheet(700, 340)
    x, y, r = 300, 185, 110
    s.dot(x, y, SAND, r)
    s.ring(x, y, r, r, INK, 1.5, '')
    s.ring(x, y, r, 30, GREY, 1.2, '5 5')
    s.line(x, 30, x, y, GREY, 1.5, '5 5')
    s.line(x, y, x, 325, GREY, 1.5, '5 5')
    s.arrow(x, y, x, y - r, ORANGE, 4)
    s.dot(x, y, INK, 5)
    e = 40  # both towns stand on the circle of the same latitude
    ry = 24
    s.ring(x, y - e, 102, ry, GREY, 1.2, '5 5')
    a, b = (x + 102 * cos(radians(-15)), y - e + ry * .26), (x + 102 * cos(radians(-125)), y - e + ry * .82)
    s.arrow(x, y, *a, BLUE, 3, '6 5')
    s.arrow(x, y, *b, BLUE, 3)
    s.text(a[0] + 18, a[1] + 5, t['town'], at='start')
    s.text(b[0] - 60, b[1] + 6, t['later'], at='end')
    s.line(b[0] - 54, b[1], b[0] - 8, b[1], GREY, 1)
    s.path(f'M{x - 32} 46A34 11 0 1 0 {x + 32} 44', stroke=INK, width=2)
    s.arrow(x + 32, 48, x + 28, 39, INK, 2)
    s.text(x + 60, 72, t['axle'] + ': ' + t['keep'], at='start', bold=True)
    s.line(x + 54, 72, x + 5, 92, GREY, 1)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = town_map, leaning, twelve, numbers, street, four, globe, road
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
