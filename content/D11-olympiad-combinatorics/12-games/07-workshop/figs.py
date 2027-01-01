"""The six pictures of the workshop of D11 Chapter 12, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HEAPS, LAMPS, PAIRS, ROWS

DARK, PIN, BAND, STONE, WOOD, BRASS = '#39485a', '#fbf6ea', '#c8553d', '#9aa3a8', '#d9c3a0', '#c9a24a'
TEXT = {
    'en': dict(
        ruler='ruler', answer='answer', middle='middle', other='the other coin', heap='heap', chair='the empty chair', sea='sea', land='land', door='door',
        red='red', yellow='yellow', blue='blue', lever='ten levers, three lamps each', lit='lit',
        titles=['A round table of paper with two folds, a coin on the middle, the ruler through another coin and the middle, and a dashed circle on the opposite side',
                'Three heaps of 3, 4 and 5 pebbles on a table, and behind it the empty chair with the white jacket',
                'Skittles in two rows, one of four and one of seven',
                'Squared paper with three crosses at 0 and 0, 1 and 2, 2 and 1, and lines to the right, up and slanting from each of them',
                'The arcade from above: a long street with halls 1 to 11 on both sides, the door at the land end and the round room 12 at the sea end',
                'Twelve lamps with the colours red, yellow, blue in turn, number five is dark, and below them ten levers with three wires each']),
    'vi': dict(
        ruler='thước', answer='chỗ đáp lại', middle='tâm', other='xu của người kia', heap='đống', chair='chiếc ghế trống', sea='biển', land='đất liền', door='cửa',
        red='đỏ', yellow='vàng', blue='xanh', lever='mười cần gạt, mỗi cần ba ngọn', lit='sáng',
        titles=['Chiếc bàn tròn bằng giấy với hai nếp gấp, một đồng xu ở tâm, thước đi qua một đồng xu khác và qua tâm, phía đối diện có vòng tròn nét đứt',
                'Ba đống có 3, 4 và 5 viên sỏi trên bàn, phía sau là chiếc ghế trống vắt áo vest trắng',
                'Những con ky đứng thành hai hàng, một hàng bốn con và một hàng bảy con',
                'Giấy kẻ ô với ba dấu chéo ở 0 và 0, 1 và 2, 2 và 1, từ mỗi dấu có các đường sang phải, lên trên và chéo lên',
                'Phố Thách Đố nhìn từ trên xuống: lối đi dài, các gian 1 tới 11 ở hai bên, cửa ở đầu đất liền, căn phòng tròn số 12 ở đầu phía biển',
                'Mười hai ngọn đèn sơn lần lượt đỏ, vàng, xanh, ngọn số năm tắt, phía dưới là mười cần gạt, mỗi cần có ba sợi dây']),
}


def disc(s, x, y, r, fill, stroke=INK, width=1.6, extra=''):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>')


def stone(s, x, y, r=13):
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r * .8:.1f}" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>')


def pin(s, x, y, h=60):
    """A skittle that stands on the height y."""
    k = h / 44
    s.add(f'<g transform="translate({x:.1f} {y}) scale({k:.3f})"><path d="M-5 0C-10 -12 -7 -20 -3.6 -28C-3 -31 -5.6 -34 -5.6 -38C-5.6 -46 5.6 -46 5.6 -38C5.6 -34 3 -31 3.6 -28C7 -20 10 -12 5 0Z" '
          f'fill="{PIN}" stroke="{INK}" stroke-width="{1.5 / k:.2f}"/><path d="M-3.4 -29.5H3.4" stroke="{BAND}" stroke-width="3.4"/></g>')


def paper_table(t, num):
    s = Sheet(700, 330)
    cx, cy, r = 350, 165, 150
    c = r * 12 / 80
    disc(s, cx, cy, r, '#fffdf6', INK, 2)
    s.line(cx - r, cy, cx + r, cy, '#cfc8b8', 1.6, '7 5')
    s.line(cx, cy - r, cx, cy + r, '#cfc8b8', 1.6, '7 5')
    dx, dy = 88, -52
    k = 1.72
    nx, ny = -dy / 102.2, dx / 102.2        # the ruler lies with one edge on the line through the middle
    a, b = (cx - k * dx, cy - k * dy), (cx + k * dx, cy + k * dy)
    s.poly([a, b, (b[0] + 24 * nx, b[1] + 24 * ny), (a[0] + 24 * nx, a[1] + 24 * ny)], '#f2dfae', '#a5843b', 1.4, .75)
    for i in range(-16, 17):
        x, y = cx + i * dx / 9.6, cy + i * dy / 9.6
        q = 11 if i % 4 == 0 else 6
        s.line(x, y, x + q * nx, y + q * ny, '#a5843b', 1.2)
    disc(s, cx, cy, c, BRASS)
    disc(s, cx + dx, cy + dy, c, BLUE)
    disc(s, cx - dx, cy - dy, c, 'none', ORANGE, 3, 'stroke-dasharray="6 4"')
    for x, y, end, words, at in ((cx + dx + 16, cy + dy - 17, (512, 62), t['other'], 'start'), (cx - dx - 20, cy - dy - 12, (186, 176), t['answer'], 'end'), (cx - 15, cy - 17, (196, 84), t['middle'], 'end')):
        s.line(x, y, *end, GREY, 1.4)
        s.text(end[0] + (6 if at == 'start' else -6), end[1] + 5, words, at=at, size=17, bold=True)
    s.text(b[0] + 22, b[1] + 30, t['ruler'], '#8a6b2c', at='start', size=17, bold=True)
    return s


def three_heaps(t, num):
    s = Sheet(700, 300)
    # the chair behind the table, with the jacket over its back
    for x in (298, 394):
        s.rect(x, 12, 9, 130, '#a67c4e', INK, 1.6, r=4)
    s.rect(302, 20, 96, 14, '#a67c4e', INK, 1.6, r=4)
    s.path('M326 24C336 18 364 18 374 24L398 36L392 124H308L302 36Z', '#fdfcf8', '#77736a', 2)
    s.path('M302 36C286 42 284 70 290 112H306L310 62M398 36C414 42 416 70 410 112H394L390 62', '#fdfcf8', '#77736a', 2)
    s.path('M326 24L350 72L374 24M326 24L322 44L332 46L350 72L368 46L378 44L374 24M350 72V124', 'none', '#77736a', 1.6)
    for y in (88, 106):
        disc(s, 356, y, 2.4, '#77736a', 'none', 0)
    s.text(432, 66, t['chair'], at='start', size=17, bold=True)
    s.add(f'<ellipse cx="350" cy="196" rx="325" ry="76" fill="{WOOD}" stroke="#8a6b43" stroke-width="3"/>')
    for i, n in enumerate(HEAPS[0]):
        x, y = 150 + 200 * i, 196
        low = (n + 1) // 2 if n < 5 else 3
        for j in range(n):
            up = j >= low
            k = j - low if up else j
            m = n - low if up else low
            stone(s, x + 32 * (k - (m - 1) / 2), y - (24 if up else 0), 15)
        s.text(x, y + 42, n, size=22, bold=True)
    return s


def skittles(t, num):
    s = Sheet(700, 150)
    a, b = ROWS[0]
    x = 70
    for n in (a, b):
        for i in range(n):
            pin(s, x + 46 * i, 92, 66)
        s.line(x - 26, 93, x + 46 * n - 20, 93, '#8a6b43', 3)
        s.text(x + 23 * (n - 1), 128, n, size=21, bold=True)
        x += 46 * n + 64
    return s


def squared_paper(t, num):
    n, u = 14, 26
    s = Sheet(700, 406)
    x0, y0 = 168, 372

    def at(c, r):
        return x0 + u * (c + .5), y0 - u * (r + .5)
    crosses = [p for x, y in PAIRS[:2] for p in {(x, y), (y, x)}]
    good = {(x + a * k, y + b * k) for x, y in crosses for a, b in ((1, 0), (0, 1), (1, 1)) for k in range(1, n)}
    for c in range(n):
        for r in range(n):
            s.rect(x0 + u * c, y0 - u * (r + 1), u, u, DARK if (c, r) in crosses else SAND if (c, r) in good else '#ffffff', '#b9b2a2', 1)
    for (x, y), colour in zip(sorted(crosses), (GREY, BLUE, ORANGE), strict=True):
        for a, b in ((1, 0), (0, 1), (1, 1)):
            k = min(n - 1 - (x if a else 0), n - 1 - (y if b else 0))
            (x1, y1), (x2, y2) = at(x, y), at(x + a * k, y + b * k)
            s.line(x1 + 12 * a, y1 - 12 * b, x2 + 9 * a, y2 - 9 * b, colour, 2.2)
    for x, y in crosses:
        cx, cy = at(x, y)
        for d in (1, -1):
            s.line(cx - 7, cy - 7 * d, cx + 7, cy + 7 * d, '#ffffff', 3)
    for i in range(n):
        s.text(x0 + u * (i + .5), y0 + 24, i, GREY, size=17, bold=True)
        s.text(x0 - 16, y0 - u * (i + .5) + 6, i, GREY, size=17, bold=True)
    return s


def arcade(t, num):
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#cfe0ea', r=0)
    s.path('M0 0H78C64 40 86 80 72 125C86 170 66 210 80 250H0Z', '#d8c999')
    s.rect(40, 104, 590, 42, WOOD, '#8a6b43', 1.5)
    for x in range(100, 560, 20):
        s.line(x, 105, x, 145, '#c2a87e', 1)
    w = 74
    for k in range(1, 12):
        col, top = (k - 1) // 2, k % 2
        s.rect(112 + (w + 2) * col, 44 if top else 146, w, 60, '#f6efe0', '#8a6b43', 2, r=3)
        s.text(112 + (w + 2) * col + w / 2, 81 if top else 183, k, size=21, bold=True)
    disc(s, 610, 125, 52, '#f6efe0', '#8a6b43', 3)
    disc(s, 610, 125, 17, WOOD, '#8a6b43', 1.6)
    s.text(610, 104, 12, size=21, bold=True)
    s.rect(92, 98, 9, 54, '#7a4a33', INK, 1.4, r=1)
    for i in range(12):
        disc(s, 86, 100 + 4.5 * i, 2, DARK if i == 4 else '#ffd75e', '#8a6b43', .6)
    s.text(102, 88, t['door'], at='end', size=16, bold=True)
    s.text(38, 226, t['land'], size=16, bold=True)
    s.text(610, 214, t['sea'], '#2b5f80', size=17, bold=True)
    s.path('M95 125H556', 'none', ORANGE, 2.4, extra='stroke-dasharray="8 6"')
    s.arrow(150, 125, 112, 125, ORANGE, 2.6)
    return s


def lamps(t, num):
    s = Sheet(700, 300)
    s.rect(14, 14, 672, 250, '#7a4a33', INK, 2, r=6)
    colours = ('#c8553d', '#e3b23c', '#3f7fbf')
    x = [56 + 53.4 * i for i in range(12)]
    for k in range(10):
        lx = 110 + 53.4 * k
        for i in range(k, k + 3):
            s.line(lx, 204, x[i], 98, '#d9c3a0', 1.3)
    for i in range(12):
        dark = i == 4
        if not dark:
            disc(s, x[i], 66, 25, '#ffe89a', 'none', 0, 'fill-opacity=".45"')
        disc(s, x[i], 66, 17, DARK if dark else '#ffe89a', colours[i % 3], 6)
        s.text(x[i], 72, i + 1, '#ffffff' if dark else INK, size=16, bold=True)
    for k in range(10):
        lx = 110 + 53.4 * k
        s.line(lx, 204, lx, 226, '#cfcfcf', 5)
        disc(s, lx, 204, 7, BRASS)
    s.text(350, 252, t['lever'], '#fbf6ea', size=16)
    for c, (name, n) in enumerate(zip((t['red'], t['yellow'], t['blue']), LAMPS, strict=True)):
        a = 130 + 190 * c
        disc(s, a, 284, 7, '#ffe89a', colours[c], 4)
        s.text(a + 16, 290, f'{name}: {n} {t["lit"]}', at='start', size=16, bold=True)
    return s


PICTURES = [paper_table, three_heaps, skittles, squared_paper, arcade, lamps]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
