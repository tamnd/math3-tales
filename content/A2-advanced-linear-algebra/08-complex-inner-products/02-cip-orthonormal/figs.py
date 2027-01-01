"""The pictures of A2 8.2: shaving and rest, what the ruler shows, the triangle, four lengths, coordinates, the nearest point."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import A1, A2, CURL, FOUR, POWERS, REST, WRONG, I, dot, size2

TEXT = {
    'en': dict(
        whole='a₂ = (0, 1, 1)', curl='shaving', rest='rest', t1='The second box is the shaving plus the rest', before='before', right='right order', wrong='wrong order', t2='What the ruler shows between the clamped arrow and the other arrow',
        clamp='with a₂ itself', w1='with the rest', w2='with Oliver’s rest', lcurl='shaving √(1/2) ≈ 0.71', lrest='rest √(3/2) ≈ 1.22', lwhole='a₂: √2 ≈ 1.41', sq='1/2 + 3/2 = 2', t3='The triangle of the three lengths',
        turns=['u = 1', 'iu = i', '−u = −1', '−iu = −i'], sums=['1 + i', '2i', '−1 + i', '0'], v='v = i', square='square of the length', t4='The arrow u is turned by quarter turns and added to v',
        dials='on its two dials', rods='with two rods', d1='9', d2='1', r1='5', r2='5', ten='together 10', t5='The square of the length of (3, 1) counted in two ways',
        p='p', x='x', v2='v', plane='the plane of the two rods', near='rest v − p', sketch='sketch', t6='The projection is the nearest point of the plane',
        road=[('Take off a shaving', 'the rest: right angle'), ('Mind the order', 'clamped arrow left'), ('Lengths', 'no shaving is longer'), ('Four lengths', 'give the ruler back'), ('Rods', 'one look, one number'), ('Projection', 'the nearest point')], t7='The steps of the tale'),
    'vi': dict(
        whole='a₂ = (0, 1, 1)', curl='lớp phoi', rest='phần còn lại', t1='Chiếc hộp thứ hai bằng lớp phoi cộng với phần còn lại', before='trước khi bào', right='đúng thứ tự', wrong='sai thứ tự', t2='Số chỉ của thước giữa mũi tên trong kẹp và mũi tên kia',
        clamp='đo với chính a₂', w1='đo với phần còn lại', w2='đo với phần còn lại của Oliver', lcurl='lớp phoi √(1/2) ≈ 0,71', lrest='phần còn lại √(3/2) ≈ 1,22', lwhole='a₂: √2 ≈ 1,41', sq='1/2 + 3/2 = 2', t3='Tam giác tạo bởi ba độ dài',
        turns=['u = 1', 'iu = i', '−u = −1', '−iu = −i'], sums=['1 + i', '2i', '−1 + i', '0'], v='v = i', square='bình phương độ dài', t4='Mũi tên u được quay từng phần tư vòng rồi cộng với v',
        dials='trên hai mặt số', rods='bằng hai thanh đo', d1='9', d2='1', r1='5', r2='5', ten='tổng: 10', t5='Bình phương độ dài của (3, 1) tính bằng hai cách',
        p='p', x='x', v2='v', plane='mặt phẳng của hai thanh đo', near='phần còn lại v − p', sketch='hình vẽ phác', t6='Hình chiếu là điểm gần nhất của mặt phẳng',
        road=[('Bào đi một lớp', 'còn lại: góc vuông'), ('Giữ đúng thứ tự', 'trong kẹp: bên trái'), ('Độ dài', 'phoi không dài hơn gỗ'), ('Bốn độ dài', 'tìm lại số chỉ'), ('Các thanh đo', 'mỗi lần đo, một số'), ('Hình chiếu', 'điểm gần nhất')], t7='Các bước của câu chuyện'),
}


def dial(s, x, y, r, z, unit, colour=ORANGE):
    """A round dial with one hand. The hand is the complex number z, and unit is the length of 1 on the sheet."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.line(x - r, y, x + r, y, PALE, 1.5)
    s.line(x, y - r, x, y + r, PALE, 1.5)
    s.arrow(x, y, x + float(z.re) * unit, y - float(z.im) * unit, colour, 4, head=12)
    s.dot(x, y, INK, 3.5)


def says(z):
    """2 - 6i as words with a real minus sign."""
    re, im = z.re, z.im
    part = {1: 'i', -1: '−i'}.get(im, f'{im}i'.replace('-', '−'))
    if not im:
        return str(re).replace('-', '−')
    if not re:
        return part
    return f'{re} {"+" if im > 0 else "−"} {part.lstrip("−")}'.replace('-', '−')


def half(z):
    """0, 1, 1/2 or i/2 as words."""
    return {(0, 0): '0', (1, 0): '1', (.5, 0): '1/2', (0, .5): 'i/2', (0, -.5): '−i/2'}[float(z.re), float(z.im)]


def draw(lang, t, num):
    # 1: the box = shaving + rest
    s = Sheet(700, 150)
    x, r = 12, 28
    for hands, label, sign, colour in ((A2, t['whole'], '=', INK), (CURL, t['curl'], '+', BLUE), (REST, t['rest'], '', ORANGE)):
        wide = 3 * (2 * r + 8) + 8
        s.rect(x, 40, wide, 2 * r + 40, SAND, INK, 2, r=8)
        for k, z in enumerate(hands):
            cx = x + 8 + r + k * (2 * r + 8)
            s.add(f'<circle cx="{cx}" cy="{50 + r}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
            s.line(cx - r, 50 + r, cx + r, 50 + r, PALE, 1.5)
            s.line(cx, 50, cx, 50 + 2 * r, PALE, 1.5)
            s.arrow(cx, 50 + r, cx + float(z.re) * 25, 50 + r - float(z.im) * 25, colour, 3.5, head=8)
            s.dot(cx, 50 + r, INK, 3)
            s.text(cx, 74 + 2 * r, half(z), size=14)
        s.text(x + wide / 2, 28, label, bold=True)
        if sign:
            s.text(x + wide + 19, 90, sign, size=24)
        x += wide + 38
    s.save('01', lang, t['t1'])

    # 2: what the ruler shows
    s = Sheet(700, 216)
    for k, (z, title, line) in enumerate(((dot(A1, A2), t['before'], t['clamp']), (dot(A1, REST), t['right'], t['w1']), (dot(A1, WRONG), t['wrong'], t['w2']))):
        x = 120 + k * 230
        s.text(x, 24, title, bold=True)
        dial(s, x, 94, 58, z, 25, ORANGE)
        s.text(x, 178, says(z), bold=True, size=18)
        s.text(x, 202, line, size=14)
    s.save('02', lang, t['t2'])

    # 3: the triangle of the lengths. The right angle is at (x0, y0)
    s = Sheet(700, 240)
    unit, x0, y0 = 200, 230, 196
    a, b = sqrt(.5) * unit, sqrt(1.5) * unit
    s.poly([(x0, y0), (x0 + b, y0), (x0, y0 - a)], fill=SAND, stroke=None)
    s.rect(x0, y0 - 16, 16, 16, stroke=INK)
    s.line(x0, y0, x0, y0 - a, BLUE, 5)
    s.line(x0, y0, x0 + b, y0, ORANGE, 5)
    s.line(x0, y0 - a, x0 + b, y0, INK, 4)
    s.text(x0 - 14, y0 - a / 2 + 5, t['lcurl'], at='end')
    s.text(x0 + b / 2, y0 + 28, t['lrest'])
    s.text(x0 + b / 2 + 14, y0 - a / 2 - 10, t['lwhole'], at='start')
    s.text(590, 60, t['sq'], bold=True, size=18)
    assert abs(a * a + b * b - 2 * unit * unit) < 1e-6
    s.save('03', lang, t['t3'])

    # 4: four turns
    s = Sheet(700, 264)
    for k, p in enumerate(POWERS):
        x, y, r, u = 94 + k * 172, 104, 72, 32
        s.text(x, 22, t['turns'][k], bold=True)
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{GREY}" stroke-width="1.5"/>')
        s.line(x - r, y, x + r, y, PALE, 1.5)
        s.line(x, y - r, x, y + r, PALE, 1.5)
        z = p + I
        assert size2(z) == FOUR[k]
        shift = 5 if k in (1, 3) else 0
        s.arrow(x + shift, y, x + shift + float(p.re) * u, y - float(p.im) * u, BLUE, 3, head=9)
        side = -shift if k == 3 else shift
        s.arrow(x + float(p.re) * u + side, y - float(p.im) * u, x + float(z.re) * u + side, y - float(z.im) * u, ORANGE, 3, head=9)
        if size2(z):
            s.arrow(x - shift, y, x - shift + float(z.re) * u, y - float(z.im) * u, INK, 3.5, head=10)
        s.dot(x, y, INK, 4)
        s.text(x, 202, t['sums'][k])
        s.text(x, 254, num(int(FOUR[k])), bold=True, size=20)
    s.line(24, 214, 676, 214, PALE, 1.5)
    s.text(350, 232, t['square'], size=14)
    s.save('04', lang, t['t4'])

    # 5: 9 + 1 and 5 + 5
    s = Sheet(700, 150)
    unit = 40
    for y, label, parts in ((24, t['dials'], (9, 1)), (84, t['rods'], (5, 5))):
        s.text(170, y + 28, label, at='end', bold=True)
        x = 186
        for q, colour in zip(parts, (BLUE, ORANGE), strict=False):
            s.rect(x, y, q * unit - 3, 42, colour, r=4, opacity=.3)
            s.text(x + q * unit / 2, y + 27, str(q), bold=True, size=18)
            x += q * unit
        s.text(x + 10, y + 27, t['ten'], at='start')
    s.save('05', lang, t['t5'])

    # 6: the nearest point, a sketch
    s = Sheet(700, 280)
    s.poly([(80, 230), (470, 230), (620, 130), (230, 130)], fill=SAND, stroke=GREY, width=1.5)
    p, v, x = (290, 188), (290, 40), (450, 170)
    s.line(*v, *p, ORANGE, 4)
    s.line(*v, *x, INK, 2.5, '7 5')
    s.line(*p, *x, BLUE, 3)
    s.poly([(290, 172), (306, 170.4), (306, 186.4)], stroke=INK, width=1.5, closed=False)
    for q, name, dx, dy in ((p, t['p'], -16, 14), (v, t['v2'], -16, 4), (x, t['x'], 16, 8)):
        s.dot(*q, INK, 6)
        s.text(q[0] + dx, q[1] + dy, name, bold=True, italic=True, size=18)
    s.text(274, 112, t['near'], at='end')
    s.text(270, 256, t['plane'], size=15)
    s.text(620, 40, t['sketch'], size=14, italic=True)
    s.save('06', lang, t['t6'])

    # 7: the road
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['t7'])


both(draw, TEXT)
