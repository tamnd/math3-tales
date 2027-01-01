"""The pictures of A2 8.5: lengths before and after, columns on the ruler, circle and ellipse, eigenvalues on the circle, and dials that come back."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LETTER, PLAIN, QUARTER, SQUARES, TESTED, THIRD, VALUES, U, Z, act, beats, column, dot, square

TEXT = {
    'en': dict(
        before='before', old='after L', new='after U', one='first dial', two='second dial', t1='Squares of the lengths before and after two machines', first='first column', second='second column', shows='the ruler shows', good='the new machine', cheap='the cheap copy', t2='The ruler between the two columns, for two plates',
        start='before', quarter='a quarter turn', letter='the old machine L', t3='What two machines make of the circle of all arrows of length 1', size='size 1', t4='Eigenvalues on the circle of the numbers of size 1', pair1='dials 5 and 6', pair2='dials 7 and 8', square='square of the length', beat='beat', t5='Squares of the lengths during four beats of Number Eight',
        road=[('A complaint', '1 became √2'), ('Three measurements', 'columns tell it all'), ('The ruler agrees', 'lengths, then angles'), ('The way back', 'the partner undoes it'), ('Factors of size 1', 'they turn the hands'), ('Dials that come back', 'and yet not unitary')], t6='The steps of the tale'),
    'vi': dict(
        before='lúc đi', old='sau L', new='sau U', one='mặt số thứ nhất', two='mặt số thứ hai', t1='Bình phương độ dài lúc đi và sau hai cỗ máy', first='cột thứ nhất', second='cột thứ hai', shows='cây thước chỉ', good='máy mới', cheap='bản sao rẻ tiền', t2='Cây thước đo giữa hai cột của hai tấm biển',
        start='lúc đi', quarter='quay một phần tư vòng', letter='máy cũ L', t3='Hai cỗ máy làm gì với đường tròn gồm mọi mũi tên dài 1', size='độ lớn 1', t4='Các trị riêng trên đường tròn gồm các số có độ lớn 1', pair1='mặt 5 và mặt 6', pair2='mặt 7 và mặt 8', square='bình phương độ dài', beat='nhịp', t5='Bình phương độ dài trong bốn nhịp của Số Tám',
        road=[('Lá thư phàn nàn', '1 thành √2'), ('Ba phép đo', 'hỏi các cột là đủ'), ('Cây thước đồng ý', 'độ dài, rồi góc'), ('Đường trở về', 'máy bạn gỡ hết'), ('Hệ số độ lớn 1', 'chỉ quay các kim'), ('Mặt số quay về', 'mà vẫn chưa unita')], t6='Các bước của câu chuyện'),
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
    # 1: squares of the lengths
    s = Sheet(700, 292)
    unit, floor = 34, 232
    for k in range(0, 7, 2):
        s.line(40, floor - k * unit, 690, floor - k * unit, PALE, 1.5)
        s.text(32, floor - k * unit + 5, num(k), GREY, at='end', size=14)
    for g, v in enumerate(TESTED):
        x0 = 56 + g * 162
        for b, (a, key) in enumerate(((None, 'before'), (LETTER, 'letter'), (U, 'U'))):
            out = v if a is None else act(a, v)
            parts = [float(square((z,))) for z in out]
            assert abs(sum(parts) - SQUARES[key][g]) < 1e-9
            x, y = x0 + b * 46, floor
            for part, colour, strength in zip(parts, (BLUE, ORANGE), (.75, .75), strict=False):
                if part:
                    s.rect(x, y - part * unit, 38, part * unit, colour, opacity=strength)
                    y -= part * unit
            s.text(x + 19, y - 7, num(SQUARES[key][g]), bold=True)
            s.text(x + 19, floor + 18, (t['before'], 'L', 'U')[b], size=14)
        s.text(x0 + 65, floor + 42, f'({says(v[0])}, {says(v[1])})', bold=True)
    s.line(40, floor, 690, floor, INK, 2)
    s.rect(60, 12, 14, 14, BLUE, opacity=.75)
    s.text(80, 24, t['one'], at='start', size=15)
    s.rect(220, 12, 14, 14, ORANGE, opacity=.75)
    s.text(240, 24, t['two'], at='start', size=15)
    s.save('01', lang, t['t1'])

    # 2: the columns
    s = Sheet(700, 322)
    for k, (words, plate, colour) in enumerate(((t['good'], U, BLUE), (t['cheap'], PLAIN, ORANGE))):
        y = 48 + k * 144
        s.text(14, y + 40, words, at='start', bold=True) if len(words) < 12 else [s.text(14, y + 32 + 20 * j, part, at='start', bold=True) for j, part in enumerate((' '.join(words.split()[:2]), ' '.join(words.split()[2:])))]
        for j in (0, 1):
            x = 142 + j * 192
            box(s, x, y, column(plate, j), 32, 26, colour)
            s.text(x + 85, y + 114, '1/5 · (' + ', '.join(says(z * Z(5)) for z in column(plate, j)) + ')', size=15)
            if not k:
                s.text(x + 85, 28, t['first'] if j == 0 else t['second'], bold=True)
        s.text(324, y + 54, ',', size=26, bold=True)
        s.text(526, y + 52, '=', size=22)
        z = dot(column(plate, 0), column(plate, 1))
        dial(s, 602, y + 46, 42, z, 32, colour)
        s.text(602, y + 114, says(z), bold=True)
        if not k:
            s.text(602, 28, t['shows'], bold=True)
    s.save('02', lang, t['t2'])

    # 3: circle and ellipse
    s = Sheet(700, 240)
    u = 52
    for k, (words, plate) in enumerate(((t['start'], None), (t['quarter'], QUARTER), (t['letter'], LETTER))):
        x0, y0 = 104 + k * 238, 140
        s.line(x0 - 96, y0, x0 + 96, y0, PALE, 2)
        s.line(x0, y0 - 84, x0, y0 + 84, PALE, 2)

        def at(v, plate=plate, x0=x0):
            a, b = v if plate is None else [float(sum(r.re * c for r, c in zip(row, v, strict=False))) for row in plate]
            return x0 + a * u, 140 - b * u
        ring = [at((cos(2 * pi * j / 80), sin(2 * pi * j / 80))) for j in range(81)]
        s.ring(x0, y0, u, colour=GREY)
        s.poly(ring[:-1], BLUE, opacity=.14)
        s.curve(ring, BLUE, 3)
        s.arrow(x0, y0, *at((1, 0)), INK, 3.5)
        s.arrow(x0, y0, *at((0, 1)), ORANGE, 3.5)
        s.text(x0, 28, words, bold=True)
    s.save('03', lang, t['t3'])

    # 4: eigenvalues on the circle
    s = Sheet(700, 316)
    p = s.plane(350, 158, 118, (-1, 1), (-1, 1), numbers=False, grid=False)
    s.ring(*p(0, 0), 118, colour=INK, width=2, dash='')
    for z, words, colour in ((VALUES[0], '(3 + 4i)/5', BLUE), (VALUES[1], '(3 − 4i)/5', BLUE), (Z(0, 1), 'i', ORANGE), (Z(0, -1), '−i', ORANGE)):
        x, y = p(float(z.re), float(z.im))
        s.line(*p(0, 0), x, y, colour, 2)
        s.dot(x, y, colour, 7)
        s.text(x + (14 if colour == BLUE else -14), y + (-6 if z.im > 0 else 18), words, at='start' if colour == BLUE else 'end', bold=True, size=17)
    s.text(p(1, 0)[0] + 18, p(0, 0)[1] - 10, '1', at='start')
    s.text(p(-1, 0)[0] - 14, p(0, 0)[1] + 22, '−1', at='end')
    s.line(p(-.8, .6)[0], p(-.8, .6)[1], 210, 70, GREY, 1.5)
    s.text(204, 74, t['size'], at='end')
    s.text(p(0, 0)[0] - 12, p(0, 0)[1] + 19, '0', size=14)
    s.save('04', lang, t['t4'])

    # 5: dials 5 to 8
    s = Sheet(700, 258)
    s.text(350, 22, t['square'], GREY, size=15)
    for k, (words, plate, colour) in enumerate(((t['pair1'], QUARTER, BLUE), (t['pair2'], THIRD, ORANGE))):
        x0 = 14 + k * 348
        s.text(x0 + 162, 52, words, bold=True)
        s.line(x0, 196, x0 + 324, 196, INK, 2)
        v = (Z(1), Z(1))
        for b, value in enumerate(beats(plate, v, 4)):
            x = x0 + 13 + b * 64
            s.text(x + 21, 238, f'({says(v[0])}, {says(v[1])})', size=14, bold=v == (Z(1), Z(1)))
            v = act(plate, v)
            s.rect(x, 196 - float(value) * 52, 42, float(value) * 52, colour, opacity=.7)
            s.text(x + 21, 196 - float(value) * 52 - 7, num(value), bold=True)
            s.text(x + 21, 216, f"{t['beat']} {b}", size=14)
    s.save('05', lang, t['t5'])

    # 6: the road
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['t6'])


both(draw, TEXT)
