"""The six pictures of N1 12.3, drawn from the functions in sums.py."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import lid

WOOD, HOLE = '#e0c49a', '#4a4a4a'
TEXT = {
    'en': dict(square='square lid: falls', round='round lid: stays', side='side', corner='longer', quarter='a quarter of the lid', x='x', rim='√(1 − x²)', step='equal steps', wide='wide strip', thin='thin strip', t='t', top='height cos t', dist='x = sin t',
               cos='cos²t', sin='sin²t', half='area π/4', board='the board: π/2 long, 1 high', start='start, t = 0', end='t = π', right='t = π/2', plus='+ π/4', minus='− π/4', walk='the walk', strips='the strips, one after the other',
               tri=[('1 − x²', 'x = sin t'), ('1 + x²', 'x = tan t'), ('x² − 1', 'x = cosh t, root = sinh t')],
               road={'q': ('What stands on the slip?', ''), 'a': ('1 − x²', 'x = sin t'), 'b': ('1 + x²', 'x = tan t'), 'c': ('x² − 1', 'x = cosh t'), 'd': ('eˣ sin x', 'by parts, twice'),
                     'w': ('powers of sine and cosine', 'is one of the powers odd?'), 'yes': ('yes', 'set one factor aside'), 'no': ('no', 'use cos 2t'), 'e': ('eᵗ and e⁻ᵗ', 'the top drawer'), 'back': ('I = ... − I', 'it comes back')},
               titles=['A square lid turned to its corner over a square hole, and a round lid over a round hole. Below, a quarter of a disk with the height √(1 − x²)',
                       'A quarter of a disk cut into six strips by equal steps along the rim. The strips are wide on the left and thin on the right',
                       'A board with two crossing curves, cos²t from 1 down to 0 and sin²t from 0 up to 1',
                       'On the left a walk half round a disk, on the right a curve that is above the axis first and below it after π/2',
                       'Three right triangles with the sides 1, x and a root',
                       'A choice of four slips. Two lead to powers of sine and cosine, which have two ways, the third to exponentials, and the fourth to an integral that comes back']),
    'vi': dict(square='nắp vuông: rơi', round='nắp tròn: ở lại', side='cạnh', corner='dài hơn', quarter='một phần tư cái nắp', x='x', rim='√(1 − x²)', step='các bước đều nhau', wide='dải rộng', thin='dải hẹp', t='t', top='độ cao cos t', dist='x = sin t',
               cos='cos²t', sin='sin²t', half='diện tích π/4', board='tấm ván: dài π/2, cao 1', start='xuất phát, t = 0', end='t = π', right='t = π/2', plus='+ π/4', minus='− π/4', walk='chuyến đi', strips='các dải, lần lượt từng dải',
               tri=[('1 − x²', 'x = sin t'), ('1 + x²', 'x = tan t'), ('x² − 1', 'x = cosh t, căn = sinh t')],
               road={'q': ('Trên phiếu có gì?', ''), 'a': ('1 − x²', 'x = sin t'), 'b': ('1 + x²', 'x = tan t'), 'c': ('x² − 1', 'x = cosh t'), 'd': ('eˣ sin x', 'từng phần, hai lượt'),
                     'w': ('lũy thừa của sin và cosin', 'có số mũ nào lẻ không?'), 'yes': ('có', 'tách một thừa số'), 'no': ('không', 'dùng cos 2t'), 'e': ('eᵗ và e⁻ᵗ', 'ngăn trên cùng'), 'back': ('I = ... − I', 'bài toán quay về')},
               titles=['Nắp vuông xoay chéo góc trên lỗ vuông, và nắp tròn trên lỗ tròn. Bên dưới là một phần tư hình tròn có độ cao √(1 − x²)',
                       'Một phần tư hình tròn cắt thành sáu dải bằng những bước đều nhau dọc vành. Dải bên trái rộng, dải bên phải hẹp',
                       'Tấm ván với hai đường cong cắt nhau, cos²t từ 1 xuống 0 và sin²t từ 0 lên 1',
                       'Bên trái là chuyến đi nửa vòng nắp, bên phải là đường cong lúc đầu nằm trên trục, qua π/2 thì nằm dưới',
                       'Ba tam giác vuông với các cạnh 1, x và một dấu căn',
                       'Bốn loại tờ phiếu. Hai loại đầu dẫn đến lũy thừa của sin và cosin, có hai lối đi tiếp, loại thứ ba dẫn đến hàm mũ, loại thứ tư dẫn đến một tích phân quay về']),
}


def lids(t, num):
    s = Sheet(700, 480)
    a = 110
    x, y = 90, 50
    s.rect(x, y, a, a, HOLE, INK, 1.5)
    s.text(x + a / 2, y + a + 24, t['side'], size=14)
    s.line(x, y + a + 6, x + a, y + a + 6, GREY, 2)
    s.line(x + 6, y + 6, x + a - 6, y + a - 6, WOOD, 9)
    s.line(x, y + a, x + a, y, ORANGE, 2, '6 4')
    s.text(x + a + 12, y + 14, t['corner'], ORANGE, 'start', 15, True)
    s.text(x + a / 2, 28, t['square'], bold=True)
    cx, cy = 490, y + a / 2
    s.ring(cx, cy, 58, 58, INK, 1.5)
    s.path(f'M{cx - 52} {cy}a52 52 0 1 0 104 0a52 52 0 1 0 -104 0Z', HOLE)
    s.path(f'M{cx - 58} {cy}a58 58 0 1 0 116 0a58 58 0 1 0 -116 0Z', WOOD, INK, 1.5, .88)
    for ang in (0, pi / 3, 2 * pi / 3):
        s.line(cx - 58 * cos(ang), cy - 58 * sin(ang), cx + 58 * cos(ang), cy + 58 * sin(ang), ORANGE, 2, '6 4')
    s.text(cx, 28, t['round'], bold=True)
    x0, y0, r = 240, 440, 190
    s.poly([(x0, y0), *((x0 + r * sin(i * pi / 120), y0 - r * cos(i * pi / 120)) for i in range(61))], WOOD, INK, 2)
    s.arrow(x0, y0, x0 + r + 40, y0, INK, 1.5, head=8)
    X = x0 + .6 * r
    s.line(X, y0, X, y0 - lid(.6) * r, BLUE, 3)
    s.text(X - 10, y0 - 60, t['rim'], at='end', bold=True)
    s.text(X, y0 + 22, 'x', bold=True)
    s.text(x0, y0 + 22, '0')
    s.text(x0 + r, y0 + 22, '1')
    s.text(x0 - 10, y0 - r + 8, '1', at='end')
    s.text(x0 + r * .85, y0 - r * .82, t['quarter'], at='start', size=15)
    return s


def rim(t, num):
    s = Sheet(700, 360)
    x0, y0, r, n = 130, 310, 270, 6
    for k in range(n):
        a, b = k * pi / 2 / n, (k + 1) * pi / 2 / n
        arc = [(x0 + r * sin(a + (b - a) * i / 12), y0 - r * cos(a + (b - a) * i / 12)) for i in range(13)]
        s.poly([(arc[0][0], y0), *arc, (arc[-1][0], y0)], BLUE if k % 2 else ORANGE, INK, 1.2, opacity=.28)
    s.curve([(x0 + r * sin(i * pi / 120), y0 - r * cos(i * pi / 120)) for i in range(61)], INK, 3)
    for k in range(n + 1):
        a = k * pi / 2 / n
        s.dot(x0 + r * sin(a), y0 - r * cos(a), INK, 4)
    a = 3 * pi / 2 / n
    s.line(x0, y0, x0 + r * sin(a), y0 - r * cos(a), GREY, 1.6, '5 4')
    s.path(f'M{x0} {y0 - 60}A60 60 0 0 1 {x0 + 60 * sin(a):.1f} {y0 - 60 * cos(a):.1f}', stroke=ORANGE, width=2.5)
    s.text(x0 + 20, y0 - 72, 't', ORANGE, size=18, bold=True)
    s.text(x0 + r * sin(a) + 16, y0 - r * cos(a) - 14, t['step'], at='start')
    s.text(500, 170, t['dist'], at='start', size=18)
    s.text(500, 200, t['top'], at='start', size=18)
    s.text(x0 + r * sin(pi / 24), y0 + 24, t['wide'], size=15)
    s.text(x0 + r - 4, y0 + 24, t['thin'], at='start', size=15)
    s.text(x0 - 12, y0 - r + 6, '1', at='end')
    s.text(x0 - 12, y0 + 5, '0', at='end')
    return s


def waves(t, num):
    s = Sheet(700, 300)
    x0, y0, w, h = 110, 245, 480, 190
    s.rect(x0, y0 - h, w, h, '#ffffff', INK, 2)
    c = [(x0 + w * i / 80, y0 - h * cos(i * pi / 160) ** 2) for i in range(81)]
    d = [(x0 + w * i / 80, y0 - h * sin(i * pi / 160) ** 2) for i in range(81)]
    s.poly([(x0, y0), *c], BLUE, opacity=.22)
    s.curve(c, BLUE, 3)
    s.curve(d, ORANGE, 3)
    s.line(x0 + w / 2, y0 - h, x0 + w / 2, y0, GREY, 1.4, '6 5')
    s.text(x0 + 62, y0 - h * .45, t['half'], at='middle', bold=True)
    s.text(x0 + w * .3, y0 - h * .87, t['cos'], at='start', size=18, bold=True)
    s.text(x0 + w * .7, y0 - h * .87, t['sin'], at='end', size=18, bold=True)
    s.text(x0 + w / 2, 30, t['board'], size=15)
    for x, k in ((0, '0'), (w / 2, 'π/4'), (w, 'π/2')):
        s.text(x0 + x, y0 + 22, k, size=15)
    s.text(x0 + w / 2, y0 + 46, 't', size=15)
    s.text(x0 - 10, y0 + 5, '0', at='end', size=15)
    s.text(x0 - 10, y0 - h + 6, '1', at='end', size=15)
    return s


def past(t, num):
    s = Sheet(700, 340)
    cx, cy, r = 120, 180, 100
    s.path(f'M{cx} {cy - r}A{r} {r} 0 0 1 {cx} {cy + r}Z', WOOD, INK, 1.5, .8)
    s.line(cx, cy, cx + r, cy, GREY, 1.5, '5 4')
    R = r + 16
    s.path(f'M{cx + 4} {cy - R}A{R} {R} 0 0 1 {cx + R} {cy}', stroke=BLUE, width=3)
    s.path(f'M{cx + R} {cy}A{R} {R} 0 0 1 {cx + 12} {cy + R}', stroke=ORANGE, width=3)
    s.arrow(cx + 24, cy + R - 2, cx + 4, cy + R, ORANGE, 3)
    s.dot(cx, cy - r, BLUE, 6)
    s.dot(cx, cy + r, ORANGE, 6)
    s.text(cx, cy - r - 34, t['start'], size=15)
    s.text(cx, cy + r + 44, t['end'], size=15)
    s.text(cx + R + 8, cy + 5, t['right'], at='start', size=15)
    x0, y0, w, h = 340, 180, 310, 110
    s.arrow(x0, y0, x0 + w + 22, y0, INK, 1.5, head=8)
    s.line(x0, y0 - h - 8, x0, y0 + h + 8, INK, 1.5)
    for k, c in ((0, BLUE), (1, ORANGE)):
        pts = [(x0 + w * (k + i / 40) / 2, y0 - h * abs(cos((k + i / 40) * pi / 2)) * cos((k + i / 40) * pi / 2)) for i in range(41)]
        s.poly([(pts[0][0], y0), *pts, (pts[-1][0], y0)], c, opacity=.25)
        s.curve(pts, c, 3)
    s.text(x0 + w * .14, y0 - 28, t['plus'], bold=True)
    s.text(x0 + w * .86, y0 + 38, t['minus'], bold=True)
    s.text(x0 + w / 2, y0 + 24, 'π/2', at='end', size=15)
    s.text(x0 + w * .3, y0 - h * .74, '|cos t| · cos t', at='start', size=17, bold=True)
    s.text(x0 + w, y0 - 10, 'π', size=15)
    s.text(x0 - 9, y0 - h + 6, '1', at='end', size=15)
    s.text(x0 - 9, y0 + h + 5, '−1', at='end', size=15)
    s.text(x0 + w / 2 + 20, 40, t['strips'], size=15)
    return s


def triangles(t, num):
    s = Sheet(700, 270)
    y0 = 190
    shapes = ((40, 104, 138, '√(1 − x²)', 'x', '1'), (290, 120, 110, '1', 'x', '√(1 + x²)'), (530, 90, 134, '1', '√(x² − 1)', 'x'))
    for k, (x, w, h, a, b, c) in enumerate(shapes):
        s.poly([(x, y0), (x + w, y0), (x + w, y0 - h)], (BLUE, ORANGE, BLUE)[k], INK, 2, .18)
        s.poly([(x, y0), (x + w, y0), (x + w, y0 - h)], stroke=INK, width=2)
        s.rect(x + w - 12, y0 - 12, 12, 12, 'none', INK, 1.2)
        s.text(x + w / 2, y0 + 22, a, size=17, bold='√' in a)
        s.text(x + w + 8, y0 - h / 2 + 5, b, at='start', size=17, bold='√' in b)
        s.text(x + w / 2 - 12, y0 - h / 2 - 10, c, at='end', size=17, bold='√' in c)
        if k < 2:
            u = sqrt(w * w + h * h)
            s.path(f'M{x + 32} {y0}A32 32 0 0 0 {x + 32 * w / u:.1f} {y0 - 32 * h / u:.1f}', stroke=ORANGE, width=2)
            s.text(x + 42, y0 - 12, 't', ORANGE, 'start', 16, True)
        s.text(x + w / 2 + 6, y0 + 52, t['tri'][k][1], size=16)
        s.text(x + w / 2 + 6, 28, t['tri'][k][0], size=18, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 420)
    place = {'q': (225, 10, 250, 46, SAND), 'a': (15, 104, 150, 66, BLUE), 'b': (185, 104, 150, 66, BLUE), 'c': (355, 104, 150, 66, BLUE), 'd': (525, 104, 160, 66, ORANGE),
             'w': (15, 220, 320, 66, SAND), 'yes': (15, 336, 154, 66, BLUE), 'no': (181, 336, 154, 66, BLUE), 'e': (355, 220, 150, 66, ORANGE), 'back': (525, 220, 160, 66, ORANGE)}
    for k, (x, y, w, h, c) in place.items():
        s.rect(x, y, w, h, c, INK, 1.5, r=9, opacity=1 if c == SAND else .16)
        s.text(x + w / 2, y + 28, t['road'][k][0], bold=True)
        s.text(x + w / 2, y + 50, t['road'][k][1], size=14)
    for a, b in ((270, 95), (325, 260), (385, 430), (440, 595)):
        s.arrow(a, 58, b, 100, INK, 2)
    for a, b in ((90, 110), (260, 240), (430, 430)):
        s.arrow(a, 172, b, 216, INK, 2)
    s.arrow(605, 172, 605, 216, INK, 2)
    s.arrow(130, 288, 96, 332, INK, 2)
    s.arrow(220, 288, 254, 332, INK, 2)
    return s


def draw(lang, t, num):
    for i, make in enumerate((lids, rim, waves, past, triangles, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
