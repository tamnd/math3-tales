"""The seven pictures of A2 13.4: discs, a push, and a grain of dust, calculated from the plates in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import CIRCLE, DUST, SHAKE, UNITS, VECTOR, A, discs, roots3, shrunk, units

TEXT = {
    'en': dict(
        rows=['row 1', 'row 2', 'row 3'], string='string', voices=['push', 'row 2 multiplies by', 'parts'], most='at most 2 · 4 from the others', own='5 · 4',
        first='first disc, empty', second='second disc', levels=['at 0', 'at one half', 'at full strength'], axes=['real part', 'imaginary part'],
        ring='circle with radius 0.1', grain=['the grain', '0.001'],
        road=[('A bet', 'a finger and a string'), ('Discs', 'one for each row'), ('The loudest voice', 'why nobody escapes'),
              ('Separate discs', 'one counts'), ('0 lies outside', 'there is an inverse'), ('A grain on a stair', '0.001 becomes 0.1')],
        titles=['A number line from 0 to 12 with circles round 10, 5 and 1, with the radii 2, 2 and 1. They do not touch',
                'Three bars of height -1, 4 and 1 for the push, and below them the products -1, 20 and 1, with the sum 20',
                'The complex plane with a disc round 1 of radius 1 and a disc round -1 of radius 2. The points i and -i are in the large disc only',
                'Three number lines. Above there are only the points 1, 5 and 10. Below the discs are half as large, and then full, with an eigenvalue in each',
                'A number line from 0 to 13 with circles round 10, 5 and 1, with the radii 3, 3 and one half',
                'Three orange points at equal distances on a circle of radius 0.1 round 0',
                'Six steps: a bet, discs, the loudest voice, separate discs, 0 lies outside, a grain on a stair']),
    'vi': dict(
        rows=['hàng 1', 'hàng 2', 'hàng 3'], string='sợi dây', voices=['cú đẩy', 'hàng 2 nhân với', 'từng phần'], most='hai số kia góp nhiều nhất 2 · 4', own='5 · 4',
        first='đĩa thứ nhất, trống', second='đĩa thứ hai', levels=['ở mức 0', 'một nửa', 'đầy đủ'], axes=['phần thực', 'phần ảo'],
        ring='đường tròn bán kính 0,1', grain=['hạt bụi', '0,001'],
        road=[('Đánh cược', 'ngón tay và sợi dây'), ('Các đĩa', 'mỗi hàng một đĩa'), ('Giọng to nhất', 'không ai thoát'),
              ('Đĩa rời nhau', 'đếm được trị riêng'), ('Số 0 ở ngoài', 'có nghịch đảo'), ('Bụi trên cầu thang', '0,001 thành 0,1')],
        titles=['Đường thẳng số từ 0 đến 12 với các đường tròn quanh 10, 5 và 1, bán kính 2, 2 và 1, không chạm nhau',
                'Ba thanh cao -1, 4 và 1 của cú đẩy, bên dưới là ba tích -1, 20 và 1, tổng bằng 20',
                'Mặt phẳng phức với đĩa tâm 1 bán kính 1 và đĩa tâm -1 bán kính 2. Hai điểm i và -i chỉ nằm trong đĩa lớn',
                'Ba đường thẳng số. Trên cùng chỉ có các điểm 1, 5 và 10. Bên dưới các đĩa to bằng một nửa, rồi to đầy đủ, mỗi đĩa có một trị riêng',
                'Đường thẳng số từ 0 đến 13 với các đường tròn quanh 10, 5 và 1, bán kính 3, 3 và một nửa',
                'Ba điểm màu cam cách đều nhau trên đường tròn bán kính 0,1 quanh số 0',
                'Sáu bước: đánh cược, các đĩa, giọng to nhất, đĩa rời nhau, số 0 ở ngoài, bụi trên cầu thang']),
}


def line(s, y, x0, u, last, num):
    s.arrow(x0 - 14, y, x0 + last * u + 22, y, GREY, 1.5, head=8)
    for k in range(last + 1):
        s.line(x0 + k * u, y - 4, x0 + k * u, y + 4, GREY, 1.5)


def disc(s, x, y, r, colour, opacity=.16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="2.5"/>')


def floor(m, last, h):
    def picture(t, num):
        s, x0, u, y = Sheet(700, h), 44, 620 / (last + .4), h / 2 - 12
        found = discs(m)
        for c, r in found:
            disc(s, x0 + c * u, y, float(r) * u, BLUE)
        line(s, y, x0, u, last, num)
        for k in range(last + 1):
            s.text(x0 + k * u, h - 12, num(k), GREY, size=15)
        low = h - 30
        for i, (c, r) in enumerate(found):
            x, r = x0 + c * u, float(r) * u
            s.line(x, y, x, y - r, ORANGE, 4)
            s.dot(x, y, INK, 6)
            s.line(x, low, x, low - 6, GREY, 1)
            s.text(x, y - r - 8, t['rows'][i], size=15, bold=True)
            if r > 60:
                s.text(x + 8, y - r / 2 + 2, num(float(found[i][1])), at='start', size=16, bold=True)
            else:
                s.text(x, y + r + 20, num(float(found[i][1])), size=16, bold=True)
        return s
    return picture


def voices(t, num):
    s, xs, y0 = Sheet(700, 330), (300, 420, 540), 138
    s.line(250, y0, 590, y0, GREY, 1.5)
    for x, v in zip(xs, VECTOR, strict=True):
        hot = abs(v) == 4
        s.rect(x - 22, y0 - max(v, 0) * 26, 44, abs(v) * 26, ORANGE if hot else BLUE, r=2, opacity=.85)
        s.text(x, y0 - v * 26 - 8 if v > 0 else y0 + 26 + 18, num(v), size=18, bold=True)
    for name, y in zip(t['voices'], (y0 - 20, 213, 262), strict=True):
        s.text(220, y, name, at='end', size=16, bold=True)
    for x, a in zip(xs, A[1], strict=True):
        s.text(x, 213, f'· {num(a)}', size=18)
    for k, (x, a, v) in enumerate(zip(xs, A[1], VECTOR, strict=True)):
        s.rect(x - 34, 238, 68, 36, ORANGE if k == 1 else BLUE, r=5, opacity=.25)
        s.text(x, 262, num(a * v), size=18, bold=True)
        if k:
            s.text(x - 60, 262, '+', size=18)
    s.text(620, 262, '= ' + num(sum(a * v for a, v in zip(A[1], VECTOR, strict=True))), size=18, bold=True)
    s.text(420, 308, t['most'], size=15)
    s.line(300, 276, 380, 293, GREY, 1.5)
    s.line(540, 276, 460, 293, GREY, 1.5)
    return s


def empty(t, num):
    s = Sheet(700, 380)
    u, x0, y0 = 72, 350, 188
    for k in range(-4, 5):
        s.line(x0 + k * u, 30, x0 + k * u, 344, PALE, 1)
    for k in range(-2, 3):
        s.line(x0 - 4.3 * u, y0 - k * u, x0 + 4.3 * u, y0 - k * u, PALE, 1)
    (c1, r1), (c2, r2) = discs(SHAKE)
    disc(s, x0 + c2 * u, y0, r2 * u, BLUE)
    disc(s, x0 + c1 * u, y0, r1 * u, GREY, .25)
    s.arrow(x0 - 4.4 * u, y0, x0 + 4.5 * u, y0, GREY, 1.5, head=8)
    s.arrow(x0, 356, x0, 16, GREY, 1.5, head=8)
    for k in (-3, -2, -1, 1, 2, 3):
        s.text(x0 + k * u + {-3: -16, 1: 14, 2: 12}.get(k, 0), y0 + 20, num(k), GREY, size=14)
    s.dot(x0 + c1 * u, y0, INK, 5)
    s.dot(x0 + c2 * u, y0, INK, 5)
    for y, name in ((1, 'i'), (-1, '−i')):
        s.dot(x0, y0 - y * u, ORANGE, 8)
        s.text(x0 - 14, y0 - y * u + (-8 if y > 0 else 20), name, at='end', size=19, bold=True, italic=True)
    s.text(x0 + 2 * u + 14, y0 - 46, t['first'], at='start', size=15, bold=True)
    s.text(x0 - 3 * u - 4, y0 - 100, t['second'], at='end', size=15, bold=True)
    s.text(x0 + 4.5 * u, y0 + 40, t['axes'][0], GREY, 'end', 14)
    s.text(x0 + 12, 24, t['axes'][1], GREY, 'start', 14)
    return s


def growing(t, num):
    s, x0, u = Sheet(700, 400), 150, 42
    for k, (level, y) in enumerate(zip((0, .5, 1), (48, 150, 290), strict=True)):
        m = shrunk(A, level)
        for c, r in discs(m):
            if r:
                disc(s, x0 + c * u, y, r * u, BLUE)
        line(s, y, x0, u, 12, num)
        s.text(118, y + 5, t['levels'][k], at='end', size=15, bold=True)
        for c, _ in discs(m):
            s.dot(x0 + c * u, y, INK, 4)
        for x in roots3(m):
            s.dot(x0 + x * u, y, ORANGE, 6)
    for k in range(13):
        s.text(x0 + k * u, 390, num(k), GREY, size=14)
    return s


def spread(t, num):
    s, x0, y0, r = Sheet(700, 330), 350, 168, 128
    s.arrow(x0 - 210, y0, x0 + 220, y0, GREY, 1.5, head=8)
    s.arrow(x0, 322, x0, 14, GREY, 1.5, head=8)
    s.ring(x0, y0, r, colour=INK, width=1.5)
    for z in CIRCLE:
        x, y = x0 + z.real * 10 * r, y0 - z.imag * 10 * r
        s.arrow(x0 + (x - x0) * .16, y0 + (y - y0) * .16, x0 + (x - x0) * .9, y0 + (y - y0) * .9, ORANGE, 2)
        s.dot(x, y, ORANGE, 9)
    s.add(f'<circle cx="{x0}" cy="{y0}" r="14" fill="#fff"/>')
    s.dot(x0, y0, INK, float(DUST) * 10 * r)
    s.text(x0 + r + 12, y0 + 24, num(.1), at='start', bold=True)
    s.text(x0 + 104, y0 - 96, t['ring'], at='start', size=15)
    s.line(x0 + 3, y0 + 4, x0 + 26, y0 + 36, GREY, 1)
    for k, word in enumerate(t['grain']):
        s.text(x0 + 24, y0 + 52 + 19 * k, word, at='start', size=15)
    s.text(x0 + 222, y0 - 10, t['axes'][0], GREY, 'start', 14)
    s.text(x0 + 12, 22, t['axes'][1], GREY, 'start', 14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (floor(A, 12, 270), voices, empty, growing, floor(units(A, UNITS), 13, 350), spread, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
