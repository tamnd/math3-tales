"""The pictures of A2 10.1: one plate in two trades."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import A, P, W, meter, meter_plate, mover_plate

TEXT = {
    'en': dict(
        mover='The mover', meter='The meter', arrow1='one arrow in', arrow2='one arrow out', left='left arrow', right='right arrow', number='one number out',
        held='held on the left', reading='reading', old='Old rods', new='New rods', olds='numbers 2 and 1', news='numbers 1 and 1',
        lf='left foot', rf='right foot', enter='in', exit='out', none='needs no dictionary', back='back', d='dictionary P',
        nn='new numbers', numb='the number',
        road=[('Two soles, one dial', 'two arrows, one number'), ('Bilinear form', 'linear in each place'), ('New rods', 'the arrow stays'),
              ('Four readings', 'rod i left, rod j right'), ('Two rules', 'an exit that is a number'), ('What stays', 'rank and symmetry')],
        titles=['Two boxes with the plate 2 1 over 1 2. The upper one turns one arrow into one arrow, the lower one turns two arrows into a number',
                'Parallel lines of right arrows that give the readings 0 to 5 with the left arrow (1, 0)',
                'The arrow (2, 1) in a square grid and in a slanted grid',
                'Four pairs of feet on the new rods with the readings 2, 3, 3 and 6, and the plate made of them',
                'The way of the numbers through a mover with a dictionary in and out, and through a meter with two dictionaries in and none out',
                'Six steps from two soles and a dial to what stays']),
    'vi': dict(
        mover='Máy chuyển', meter='Máy đo', arrow1='một mũi tên vào', arrow2='một mũi tên ra', left='mũi tên trái', right='mũi tên phải', number='một con số ra',
        held='giữ yên bên trái', reading='số chỉ', old='Thước cũ', new='Thước mới', olds='hai số là 2 và 1', news='hai số là 1 và 1',
        lf='chân trái', rf='chân phải', enter='vào', exit='ra', none='không cần dịch', back='ngược', d='từ điển P',
        nn='số mới', numb='con số',
        road=[('Hai đế, một mặt số', 'hai mũi tên, một số'), ('Dạng song tuyến tính', 'tuyến tính ở mỗi chỗ'), ('Đổi thước', 'mũi tên vẫn thế'),
              ('Bốn lần đọc', 'thước i trái, thước j phải'), ('Hai luật', 'cửa ra là một con số'), ('Những gì ở lại', 'hạng và đối xứng')],
        titles=['Hai chiếc hộp cùng mang tấm biển 2 1 trên 1 2. Hộp trên biến một mũi tên thành một mũi tên, hộp dưới biến hai mũi tên thành một con số',
                'Các đường song song gồm những mũi tên bên phải cho số chỉ từ 0 đến 5 với mũi tên trái (1; 0)',
                'Mũi tên (2; 1) trên lưới ô vuông và trên lưới chéo',
                'Bốn cặp bàn chân đứng trên thước mới với số chỉ 2, 3, 3, 6 và tấm biển ghép từ bốn số ấy',
                'Đường đi của các số qua máy chuyển, có từ điển ở cửa vào và cửa ra, và qua máy đo, có hai từ điển ở cửa vào, cửa ra không có',
                'Sáu bước từ hai tấm đế và một mặt số đến những gì ở lại']),
}


def plate(s, x, y, m, num, w=40, h=32, c=SAND, o=1):
    return s.matrix(x, y, [[num(v) for v in r] for r in m], w, h, lambda i, j: (c, o))


def dial(s, x, y, r, words):
    s.ring(x, y, r, colour=INK, width=2, dash='')
    s.text(x, y + 7, words, size=20, bold=True)


def trades(t, num):
    s = Sheet(700, 330)
    for y, name in ((20, t['mover']), (180, t['meter'])):
        s.rect(270, y, 160, 130, SAND, INK, r=10)
        s.text(350, y + 27, name, bold=True, size=17)
        plate(s, 307, y + 42, A, num, c=BLUE, o=.15)
    s.arrow(150, 108, 194, 86, ORANGE, 4, head=14)
    s.arrow(222, 92, 262, 92, GREY)
    s.text(130, 58, t['arrow1'])
    s.arrow(438, 92, 478, 92, GREY)
    s.arrow(500, 142, 610, 54, BLUE, 4, head=14)
    s.text(570, 38, t['arrow2'])
    s.arrow(140, 222, 190, 222, ORANGE, 4, head=14)
    s.text(130, 204, t['left'])
    s.arrow(140, 298, 190, 262, BLUE, 4, head=14)
    s.text(130, 322, t['right'])
    s.arrow(222, 222, 262, 232, GREY)
    s.arrow(222, 276, 262, 266, GREY)
    s.arrow(438, 249, 478, 249, GREY)
    dial(s, 530, 249, 30, num(3))
    s.text(580, 310, t['number'])
    return s


def lines(t, num):
    s = Sheet(700, 400)
    p = s.plane(300, 300, 62, (-3, 4), (-1, 4), num=num)
    for k in range(6):  # 2x + y = k
        a, b = (k - 4.1) / 2, (k + 1) / 2
        s.line(*p(a, 4.1), *p(b, -1), BLUE, 2.5)
        x, y = p(b, -1)
        s.text(x + 4, y + 20, num(k), bold=True, size=17)
    s.text(p(3.4, 0)[0], 382, t['reading'], at='start')
    s.arrow(*p(0, 0), *p(1, 0), ORANGE, 5, head=15)
    s.text(p(3.1, 3.4)[0], p(0, 3.4)[1], '(1, 0)' if t is TEXT['en'] else '(1; 0)', at='start', bold=True)
    s.text(p(3.1, 3)[0], p(0, 3)[1], t['held'], at='start')
    s.arrow(p(3.1, 3.4)[0] - 60, p(0, 3.25)[1], p(3.1, 3.4)[0] - 10, p(0, 3.25)[1], ORANGE, 5, head=15)
    return s


def two_grids(t, num):
    s, u = Sheet(700, 300), 66
    for ox, slant, name, line in ((70, 0, t['old'], t['olds']), (400, 1, t['new'], t['news'])):
        p = Plane(ox, 220, u)
        for i in range(4 if not slant else 3):
            s.line(*p(i, 0), *p(i + 2 * slant, 2), PALE, 2)
        for j in range(3):
            s.line(*p(slant * j, j), *p(slant * j + (3 if not slant else 2), j), PALE, 2)
        s.line(*p(0, 0), *p(1, 0), INK, 7)
        s.line(*p(0, 0), *p(slant, 1), INK, 7)
        s.arrow(*p(0, 0), *p(*W), ORANGE, 4, head=15)
        s.text(ox + 100, 32, name, bold=True, size=18)
        s.text(ox + 100, 270, line, size=17)
    x, y = Plane(400, 220, u)(1, 0)
    s.text(x - 14, y + 22, 'r₁', bold=True)
    s.text(Plane(400, 220, u)(1, 1)[0] - 24, 220 - u + 2, 'r₂', bold=True)
    return s


def readings(t, num):
    s = Sheet(700, 300)
    r = [(1, 0), (1, 1)]
    c = ['(1, 0)', '(1, 1)'] if t is TEXT['en'] else ['(1; 0)', '(1; 1)']
    for k in range(4):
        i, j = divmod(k, 2)
        x, y = 20 + j * 205, 20 + i * 135
        s.rect(x, y, 190, 120, SAND, r=9)
        s.arrow(x + 28, y + 62, x + 28 + 34 * r[i][0], y + 62 - 34 * r[i][1], ORANGE, 4, head=12)
        s.arrow(x + 124, y + 62, x + 124 + 34 * r[j][0], y + 62 - 34 * r[j][1], BLUE, 4, head=12)
        s.text(x + 45, y + 86, c[i], size=15)
        s.text(x + 141, y + 86, c[j], size=15)
        s.text(x + 45, y + 107, t['lf'], size=14)
        s.text(x + 141, y + 107, t['rf'], size=14)
        s.text(x + 95, y + 66, num(meter(A, r[i], r[j])), size=24, bold=True)
    s.arrow(430, 150, 480, 150, INK, 3)
    m = meter_plate(A, P)
    plate(s, 505, 88, m, num, 72, 60, BLUE, .18)
    return s


def ways(t, num):
    s = Sheet(700, 330)

    def box(x, y, words, w=84, fill=SAND):
        s.rect(x, y, w, 46, fill, INK, r=8)
        s.text(x + w / 2, y + 30, words, bold=True, size=18)
    s.text(350, 26, t['mover'], bold=True, size=17)
    s.text(16, 77, t['nn'], at='start')
    s.arrow(122, 72, 158, 72, ORANGE, 3)
    box(166, 49, 'P', fill='#f6dcc2')
    s.arrow(256, 72, 298, 72, INK, 2.5)
    box(306, 49, 'A')
    s.arrow(396, 72, 438, 72, INK, 2.5)
    box(446, 49, 'P⁻¹', fill='#f6dcc2')
    s.arrow(536, 72, 588, 72, ORANGE, 3)
    s.text(596, 77, t['nn'], at='start')
    s.text(208, 116, t['d'], size=14)
    s.text(488, 116, t['d'] + ', ' + t['back'], size=14)
    s.line(20, 140, 680, 140, PALE, 2)
    s.text(350, 170, t['meter'], bold=True, size=17)
    for y in (185, 263):
        s.text(16, y + 28, t['nn'], at='start')
        s.arrow(122, y + 23, 158, y + 23, ORANGE, 3)
        box(166, y, 'P', fill='#f6dcc2')
    s.arrow(256, 208, 298, 228, INK, 2.5)
    s.arrow(256, 286, 298, 266, INK, 2.5)
    box(306, 224, 'A')
    s.arrow(396, 247, 588, 247, INK, 2.5)
    s.text(596, 252, t['numb'], at='start')
    s.text(488, 236, t['none'], size=15)
    return s


def draw(lang, t, num):
    assert mover_plate(A, P) == [[1, 0], [1, 3]]
    pictures = [trades(t, num), lines(t, num), two_grids(t, num), readings(t, num), ways(t, num)]
    s = Sheet(700, 210)
    s.road(t['road'])
    for k, s in enumerate([*pictures, s]):
        s.save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
