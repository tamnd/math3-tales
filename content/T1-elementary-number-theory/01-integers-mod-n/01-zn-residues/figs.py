"""The pictures of T1 1.1."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import image, times_table


def seat(cx, cy, r, k, n):
    """The place of chair k of n: chair 0 at the top, then clockwise."""
    a = 2 * pi * k / n
    return cx + r * sin(a), cy - r * cos(a)


def table(s, cx, cy, r, n, size=17, fill=None):
    """A round table with n chairs. fill(k) gives the colour of a chair."""
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r - size - 8}" fill="{SAND}" stroke="{GREY}" stroke-width="1.5"/>')
    for k in range(n):
        x, y = seat(cx, cy, r, k, n)
        c = fill(k) if fill else '#fff'
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size}" fill="{c}" stroke="{INK}" stroke-width="1.8"/>')
        s.text(x, y + 6, k, '#fff' if c in (BLUE, ORANGE) else INK, bold=True, size=17)


def sweep(s, cx, cy, r, a, b, n, colour, width):
    """An arrow along a circle, clockwise from place a to place b of n."""
    pts = [seat(cx, cy, r, a + (b - a) * i / 60, n) for i in range(61)]
    s.curve(pts[:-3], colour, width)
    s.arrow(*pts[-5], *pts[-1], colour, width, head=15)


TEXT = {
    'en': dict(rounds='11 whole rounds', r2='77 steps, back at chair 0', six='6 steps more', end='ends on chair 6', t1='The walk of ticket 83',
               c6='chair 6', t2='The whole numbers in rows of seven', chair='chair',
               t3='83 rows of 47 dumplings, cut at whole rounds', whole='whole dishes', corner='the corner: 6 rows of 5', dish='4 dishes of 7', left='2 left over',
               rows='rows', t4='A full table and a table with gaps', times3='7 chairs, times 3', times2='6 chairs, times 2', full='one guest on each chair', gaps='chairs 1, 3 and 5 are empty',
               guest='old tickets', t5='Products at 7 and at 12 chairs', s7='7 chairs', s12='12 chairs', zero='product on chair 0',
               road=[('Ticket and chair', 'whole rounds fall away'), ('Class', 'one column, one chair'), ('Sum and product', 'any member will do'),
                     ('Full table', 'one guest on each chair'), ('Times a number', 'full if no common divisor'), ('Zero divisors', 'two that make 0')], t6='The road of this tale'),
    'vi': dict(rounds='11 vòng trọn', r2='77 bước, về lại ghế 0', six='thêm 6 bước', end='dừng ở ghế 6', t1='Đường đi của tấm vé 83',
               c6='ghế 6', t2='Các số nguyên xếp thành từng hàng bảy số', chair='ghế',
               t3='83 hàng, mỗi hàng 47 cái bánh, cắt theo số vòng trọn', whole='đầy đĩa', corner='góc nhỏ: 6 hàng, mỗi hàng 5', dish='4 đĩa bảy cái', left='lẻ 2 cái',
               rows='hàng', t4='Bàn đủ khách và bàn có ghế trống', times3='7 ghế, nhân 3', times2='6 ghế, nhân 2', full='mỗi ghế một khách', gaps='ghế 1, 3 và 5 bỏ trống',
               guest='vé cũ', t5='Các tích ở bàn 7 ghế và bàn 12 ghế', s7='7 ghế', s12='12 ghế', zero='tích ngồi ghế 0',
               road=[('Vé và ghế', 'bỏ hết các vòng trọn'), ('Lớp đồng dư', 'một cột, một ghế'), ('Tổng và tích', 'cử ai trong lớp cũng được'),
                     ('Bàn đủ khách', 'mỗi ghế một người'), ('Nhân với một số', 'đủ nếu ước chung là 1'), ('Ước của 0', 'hai số nhân ra 0')], t6='Con đường của truyện này'),
}


def draw(lang, t, num):
    s = Sheet(700, 320)
    for i, cx in enumerate((180, 520)):
        table(s, cx, 165, 88, 7, fill=lambda k, i=i: ORANGE if k == 6 * i else '#fff')
    sweep(s, 180, 165, 118, 0.25, 6.8, 7, BLUE, 3)
    s.text(180, 160, '× 11', bold=True, size=20)
    s.text(180, 304, t['rounds'] + ': ' + t['r2'], size=15)
    sweep(s, 520, 165, 118, 0, 6, 7, ORANGE, 5)
    s.arrow(318, 165, 382, 165, INK, 2)
    s.text(520, 160, '+ 6', bold=True, size=20)
    s.text(520, 304, t['six'] + ': ' + t['end'], size=15)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 330)
    rows = [-7, 0, 7, 14, None, 77, 84]
    s.text(96, 34, t['chair'], at='end', size=15)
    for k in range(7):
        s.text(150 + 80 * k, 34, k, bold=True, colour=ORANGE if k == 6 else INK)
    s.rect(150 + 480 - 34, 14, 68, 300, ORANGE, ORANGE, 2, 8, .14)
    for i, first in enumerate(rows):
        y = 70 + 38 * i
        s.line(116, y - 27, 664, y - 27, PALE, 1)
        for k in range(7):
            v = '...' if first is None else num(first + k)
            s.text(150 + 80 * k, y, v, GREY if first is None else INK, size=18, bold=first is not None and first + k in (6, 83))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 400)
    u, x0, y0 = 4, 92, 44
    w, h = 47 * u, 83 * u
    s.rect(x0, y0, w, 77 * u, BLUE, BLUE, 1.5, opacity=.16)
    s.rect(x0, y0 + 77 * u, 42 * u, 6 * u, GREY, GREY, 1.5, opacity=.3)
    s.rect(x0 + 42 * u, y0 + 77 * u, 5 * u, 6 * u, ORANGE, INK, 1.5)
    s.text(x0 + w / 2, y0 + 140, '77 × 47', bold=True)
    s.text(x0 + w / 2, y0 + 164, t['whole'], size=15)
    s.text(x0 + 21 * u, y0 + 77 * u + 18, '6 × 42: ' + t['whole'], size=14)
    s.size(x0 - 16, y0, x0 - 16, y0 + 77 * u)
    s.text(x0 - 26, y0 + 38 * u, '77', at='end', size=15)
    s.text(x0 - 26, y0 + 80 * u + 5, '6', at='end', size=15)
    s.size(x0, y0 - 16, x0 + 42 * u, y0 - 16)
    s.text(x0 + 21 * u, y0 - 24, '42', size=15)
    s.text(x0 + 44.5 * u, y0 - 12, '5', size=15)
    # the corner, much larger: dishes of seven and what is left
    s.line(x0 + w, y0 + 77 * u, 400, 96, GREY, 1.5, '5 5')
    s.line(x0 + w, y0 + h, 400, 326, GREY, 1.5, '5 5')
    s.rect(400, 96, 200, 230, '#fff', INK, 1.5, 8)
    s.text(500, 78, t['corner'], bold=True)
    for i in range(30):
        r, c = divmod(i, 5)
        x, y = 428 + 36 * c, 118 + 37 * r
        if i < 28:
            s.dot(x, y, (BLUE, GREY)[i // 7 % 2], 13, i // 7 + 1)
        else:
            s.dot(x, y, ORANGE, 13)
    s.text(500, 352, t['dish'] + ' (1, 2, 3, 4)', size=15)
    s.text(500, 376, t['left'], size=15, bold=True)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 340)
    for cx, a, n, head, foot in ((180, 3, 7, t['times3'], t['full']), (520, 2, 6, t['times2'], t['gaps'])):
        to = image(a, n)
        s.text(cx, 24, head, bold=True)
        table(s, cx, 170, 84, n, fill=lambda k, to=to: BLUE if k in to else '#fff')
        for k in range(n):
            x, y = seat(cx, 170, 120, k, n)
            who = [j for j in range(n) if to[j] == k]
            s.text(x, y + 5, ', '.join(map(str, who)) if who else '×', INK if who else GREY, size=15)
        s.text(cx, 176, t['guest'], size=14, colour=GREY)
        s.arrow(cx, 156, cx, 134, GREY, 1.5, head=8)
        s.text(cx, 326, foot, size=15)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 400)
    for x0, n, w, name in ((22, 7, 35, t['s7']), (282, 12, 35, t['s12'])):
        s.text(x0 + n * w / 2, 20, name, bold=True)
        g = times_table(n)
        for k in range(1, n):
            s.text(x0 + w * k + w / 2 - 6, 50, k, BLUE, size=15, bold=True)
            s.text(x0 + 14, 50 + 29 * k, k, BLUE, size=15, bold=True)
        for i, row in enumerate(g):
            for j, v in enumerate(row):
                x, y = x0 + w * (j + 1) - 6, 59 + 29 * i
                s.rect(x, y, w - 3, 26, ORANGE if v == 0 else SAND, INK if v == 0 else None, 1.5, 3)
                s.text(x + (w - 3) / 2, y + 19, v, '#fff' if v == 0 else INK, size=15, bold=v == 0)
    s.rect(40, 290, 32, 26, ORANGE, INK, 1.5, 3)
    s.text(56, 309, 0, '#fff', size=15, bold=True)
    s.text(82, 309, t['zero'], at='start', size=15)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['t6'])


both(draw, TEXT)
