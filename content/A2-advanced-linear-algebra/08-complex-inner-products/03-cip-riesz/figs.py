"""The pictures of A2 8.3: the opened gauge, knocking with rods, the lines of 2x + y, value at 0, and the short recipes."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ARROW, HIDDEN, PRODUCT, SHORT, Z, dot, gauge, value

TEXT = {
    'en': dict(
        glass='behind the glass', bring='you bring', shows='the gauge shows', t1='The opened gauge: a hidden arrow, a ruler and the box that is brought', rod='rod', reading='reading', mirrored='mirrored', entry1='first entry of u', entry2='second entry of u',
        t2='Two knocks give two readings, and their mirror images are the entries of the hidden arrow', u='u = (2, 1)', unit='length 1', best='largest: √5 ≈ 2.24', reads='gauge shows', t3='The lines of equal reading of the gauge 2x + y', p='1 + x', prod='(4 − 6x)(1 + x)', up='area 44/27', down='area 17/27',
        t4='The graph of the product 4 − 2x − 6x²', square='square of the length', short='(1 − x)', t5='Three recipes that have the value 1 at 0 and become shorter',
        road=[('A gauge', 'arrow in, number out'), ('Behind the glass', 'one arrow, one ruler'), ('Knock with rods', 'mirror the readings'), ('One and only one', 'theorem of Riesz'), ('Its direction', 'where it rises fastest'), ('Endless shelf', 'no arrow for all')], t6='The steps of the tale'),
    'vi': dict(
        glass='sau mặt kính', bring='mang tới', shows='đồng hồ chỉ', t1='Chiếc đồng hồ đo đã mở: mũi tên giấu bên trong, cây thước và chiếc hộp mang tới', rod='thanh đo', reading='số chỉ', mirrored='soi gương', entry1='số đầu của u', entry2='số sau của u',
        t2='Hai lần gõ cho hai số chỉ, soi gương chúng thì được hai số của mũi tên giấu bên trong', u='u = (2, 1)', unit='độ dài 1', best='lớn nhất: √5 ≈ 2,24', reads='đồng hồ chỉ', t3='Các đường cùng số chỉ của đồng hồ 2x + y', p='1 + x', prod='(4 − 6x)(1 + x)', up='diện tích 44/27', down='diện tích 17/27',
        t4='Đồ thị của tích 4 − 2x − 6x²', square='bình phương độ dài', short='(1 − x)', t5='Ba đa thức có giá trị 1 tại 0 và ngắn dần',
        road=[('Đồng hồ đo', 'vào mũi tên, ra số'), ('Sau mặt kính', 'mũi tên và cây thước'), ('Gõ bằng thanh đo', 'soi gương số chỉ'), ('Có đúng một', 'định lý Riesz'), ('Hướng của mũi tên', 'số chỉ tăng nhanh nhất'), ('Chiếc kệ vô hạn', 'không mũi tên nào đủ')], t6='Các bước của câu chuyện'),
}


def dial(s, x, y, r, z, unit, colour=ORANGE):
    """A round dial with one hand. The hand is the complex number z, and unit is the length of 1 on the sheet."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.line(x - r, y, x + r, y, PALE, 1.5)
    s.line(x, y - r, x, y + r, PALE, 1.5)
    s.arrow(x, y, x + float(z.re) * unit, y - float(z.im) * unit, colour, 4, head=12)
    s.dot(x, y, INK, 3.5)


def box(s, x, y, hands, r=40, unit=28, colour=ORANGE):
    """The flat box with its dials. (x, y) is the left upper corner. It returns the width."""
    wide = len(hands) * (2 * r + 14) + 14
    s.rect(x, y, wide, 2 * r + 28, SAND, INK, 2, r=8)
    for k, z in enumerate(hands):
        dial(s, x + 14 + r + k * (2 * r + 14), y + 14 + r, r, z, unit, colour)
    return wide


def says(z):
    """2 - 6i as words with a real minus sign."""
    re, im = z.re, z.im
    part = {1: 'i', -1: '−i'}.get(im, f'{im}i'.replace('-', '−'))
    if not im:
        return str(re).replace('-', '−')
    if not re:
        return part
    return f'{re} {"+" if im > 0 else "−"} {part.lstrip("−")}'.replace('-', '−')


def draw(lang, t, num):
    # 1: the opened gauge
    s = Sheet(700, 230)
    s.path('M22 84L10 124L22 164', stroke=INK, width=2.5)
    s.rect(32, 44, 226, 160, '#fff', INK, 3, r=16)
    s.text(145, 30, t['glass'], bold=True)
    box(s, 48, 66, HIDDEN, 40, 30, BLUE)
    s.text(145, 196, 'u = (1, −i)')
    s.text(270, 130, ',', size=26, bold=True)
    s.text(384, 30, t['bring'], bold=True)
    box(s, 286, 66, ARROW, 40, 24)
    s.text(384, 196, 'z = (2, 1 + i)')
    s.path('M496 84L508 124L496 164', stroke=INK, width=2.5)
    s.text(530, 132, '=', size=24)
    s.text(612, 30, t['shows'], bold=True)
    dial(s, 612, 120, 54, gauge(ARROW), 30, INK)
    s.text(612, 200, says(dot(HIDDEN, ARROW)), bold=True, size=18)
    s.save('01', lang, t['t1'])

    # 2: knocking
    s = Sheet(700, 256)
    for x, words in ((104, t['rod']), (330, t['reading']), (510, t['mirrored'])):
        s.text(x, 24, words, bold=True)
    for k, rod in enumerate(((Z(1), Z(0)), (Z(0), Z(1)))):
        y = 40 + k * 108
        box(s, 14, y, rod, 36, 26)
        s.arrow(208, y + 50, 272, y + 50, INK, 2)
        z = gauge(rod)
        dial(s, 330, y + 50, 40, z, 30, INK)
        s.text(330 + 50, y + 56, says(z), at='start', bold=True)
        s.arrow(416, y + 50, 458, y + 50, INK, 2)
        dial(s, 510, y + 50, 40, z.conj(), 30, BLUE)
        assert z.conj() == HIDDEN[k]
        s.text(560, y + 46, says(z.conj()), at='start', bold=True)
        s.text(560, y + 68, t[f'entry{k + 1}'], at='start', size=14)
    s.save('02', lang, t['t2'])

    # 3: lines of 2x + y
    s = Sheet(700, 350)
    p = s.plane(300, 262, 74, (-2, 3), (-1, 3), numbers=False)
    for c in range(-1, 7):
        low, high = -1.0, 3.0
        a, b = ((c - low) / 2, low), ((c - high) / 2, high)
        if b[0] < -2:
            b = (-2.0, c + 4.0)
        s.line(*p(*a), *p(*b), GREY, 1.5)
    for x, y, words, side in [(k, 0, num(k), 'x') for k in (-2, -1, 1, 2, 3)] + [(0, k, num(k), 'y') for k in (-1, 1, 2, 3)] + [(0, 0, '0', 'x')]:
        a, b = (p(x, y)[0] - 11, p(x, y)[1] + 19) if side == 'x' else (p(x, y)[0] - 13, p(x, y)[1] - 8)
        if x or y:
            s.line(p(x, y)[0] - 4 * (side == 'y'), p(x, y)[1] - 4 * (side == 'x'), p(x, y)[0] + 4 * (side == 'y'), p(x, y)[1] + 4 * (side == 'x'), INK, 1.5)
        s.rect(a - 9, b - 13, 18, 17, '#fff', opacity=.9)
        s.text(a, b, words, size=14)
    s.ring(*p(0, 0), 74, colour=INK, width=2, dash='')
    s.arrow(*p(0, 0), *p(2, 1), BLUE, 4)
    q = (2 / sqrt(5), 1 / sqrt(5))
    s.dot(*p(*q), ORANGE, 6)
    s.rect(p(2, 1)[0] + 8, p(2, 1)[1] - 20, 84, 22, '#fff', opacity=.95)
    s.text(p(2, 1)[0] + 12, p(2, 1)[1] - 4, t['u'], at='start', bold=True)
    for c in range(-1, 7):
        x, y = p((c - 2.5) / 2, 2.5)
        s.rect(x - 10, y - 10, 20, 20, '#fff')
        s.text(x, y + 5, num(c), size=15, bold=True)
    s.rect(p(-1, 0)[0] - 74, p(0, .55)[1] - 15, 70, 21, '#fff', opacity=.9)
    s.text(p(-1, 0)[0] - 8, p(0, .55)[1], t['unit'], at='end', size=15)
    s.line(p(*q)[0] + 5, p(*q)[1] - 6, 548, 96, ORANGE, 1.5)
    s.text(552, 92, t['best'], at='start', size=14)
    s.text(p((-1 - 2.5) / 2, 0)[0] - 18, p(0, 2.5)[1] + 5, t['reads'], at='end', size=14)
    s.save('03', lang, t['t3'])

    # 4: the product and its two areas
    s = Sheet(700, 328)
    p = s.plane(150, 176, 380, (0, 1), (-4, 4), unit_y=34, num=num, step=1, numbers=False)
    for k in (-4, -2, 2, 4):
        s.text(140, p(0, k)[1] + 5, num(k), GREY, at='end', size=14)
    zero = 2 / 3
    pts = [(k / 60, float(value(PRODUCT, 1) if k == 60 else 4 - 2 * k / 60 - 6 * (k / 60) ** 2)) for k in range(61)]
    left, right = [q for q in pts if q[0] <= zero], [q for q in pts if q[0] >= zero]
    s.poly([p(0, 0)] + [p(*q) for q in left] + [p(zero, 0)], BLUE, opacity=.22)
    s.poly([p(zero, 0)] + [p(*q) for q in right] + [p(1, 0)], ORANGE, opacity=.28)
    s.curve([p(*q) for q in pts], INK, 3)
    for x, words in ((zero, '2/3'), (1, '1')):
        s.dot(*p(x, 0), INK, 4)
        s.text(p(x, 0)[0] + (16 if x == 1 else 22), 168, words, size=15)
    s.text(140, 181, '0', GREY, at='end', size=14)
    s.text(270, 138, '+ ' + t['up'], bold=True)
    s.text(p(1, 0)[0] + 16, 252, '− ' + t['down'], at='start', bold=True)
    s.text(p(.42, 0)[0], 60, t['prod'], at='start')
    s.save('04', lang, t['t4'])

    # 5: short recipes
    s = Sheet(700, 210)
    for k, n in enumerate((1, 4, 12)):
        x0, u = 34 + k * 232, 130
        pts = [(x0 + j / 60 * u, 156 - (1 - j / 60) ** n * 110) for j in range(61)]
        s.poly([(x0, 156)] + pts, BLUE, opacity=.2)
        s.curve(pts, BLUE, 3)
        s.line(x0, 156, x0 + u + 10, 156, GREY, 1.5)
        s.line(x0, 156, x0, 36, GREY, 1.5)
        s.dot(x0, 46, ORANGE, 5)
        s.text(x0 - 8, 51, '1', at='end', size=14)
        s.text(x0, 174, '0', size=14)
        s.text(x0 + u, 174, '1', size=14)
        s.add(f'<text x="{x0 + 50}" y="58" fill="{INK}" font-size="17" font-weight="600">1 − x</text>' if n == 1 else f'<text x="{x0 + 50}" y="58" fill="{INK}" font-size="17" font-weight="600">(1 − x)<tspan dy="-7" font-size="14">{n}</tspan></text>')
        s.text(x0 + u / 2 + 6, 200, f"{t['square']}: {SHORT[n]}", size=14)
    s.save('05', lang, t['t5'])

    # 6: the road
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['t6'])


both(draw, TEXT)
