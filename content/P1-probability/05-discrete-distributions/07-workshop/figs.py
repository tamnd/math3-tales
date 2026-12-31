"""The pictures of the workshop of P1 5."""
from kit import cat
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOARDS, EVENING, SQUARES, WAITS, counts, poisson, tally

TEXT = {
    'en': dict(
        squares='squares', grains='grains in the square', law='mean by the law', rolls='rolls', six='after 6 rolls', letters='letters', mean='mean 2.5', hooks='6 hooks', floor='on the floor', more='5 or more',
        count='How many?', time='How long?', minutes='minutes',
        titles=['A board of six by six squares with 54 grains, and bars that count the squares', 'Three boards with 54 grains each', 'Bars of the 36 waits, cut by a line after six rolls',
                'Bars of the law with mean 2.5, dark from seven letters on', 'Six numbered boxes, and a line with a kettle and a lamp']),
    'vi': dict(
        squares='số ô', grains='số hạt trong ô', law='trung bình theo phân phối', rolls='số lần gieo', six='sau 6 lần', letters='số thư', mean='trung bình 2,5', hooks='6 cái móc', floor='rơi xuống sàn', more='từ 5 trở lên',
        count='Bao nhiêu?', time='Bao lâu?', minutes='phút',
        titles=['Bảng sáu nhân sáu ô với 54 hạt gạo, và các cột đếm số ô', 'Ba bảng ô, mỗi bảng 54 hạt gạo', 'Các thanh của 36 quãng đợi, cắt bởi một vạch sau sáu lần gieo',
                'Các cột của phân phối có trung bình 2,5; đậm màu từ bảy bức thư', 'Sáu chiếc hộp đánh số, và một trục có chiếc ấm và ngọn đèn']),
}


def board(s, x0, y0, unit, grains, empty=False):
    count = counts(grains)
    for i in range(SQUARES):
        s.rect(x0 + i % 6 * unit, y0 + i // 6 * unit, unit, unit, SAND if empty and not count[i] else '#fff', GREY, 1)
    s.rect(x0, y0, 6 * unit, 6 * unit, 'none', INK, 2)
    for j, (x, y) in enumerate(grains):
        a, b, r = x0 + x * unit, y0 + y * unit, unit * .085
        s.add(f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{1.7 * r:.1f}" ry="{r:.1f}" fill="{INK}" transform="rotate({j * 67 % 180} {a:.1f} {b:.1f})"/>')


def rice_board(t, num):
    s = Sheet(700, 330)
    board(s, 24, 18, 49, EVENING, True)
    x0, base, up = 380, 262, 17
    s.line(x0 - 8, base, 676, base, GREY, 1.5)
    for k, n in enumerate(tally(counts(EVENING))):
        x, law = x0 + k * 46 + (16 if k == 5 else 0), SQUARES * poisson(1.5, k)
        if k == 5:
            law = SQUARES * (1 - sum(poisson(1.5, j) for j in range(5)))
        s.rect(x, base - n * up, 36, n * up, ORANGE, r=1, opacity=.7)
        s.line(x - 3, base - law * up, x + 39, base - law * up, INK, 2.5)
        s.text(x + 18, base + 20, t['more'] if k == 5 else num(k), size=14)
        if n:
            s.text(x + 18, base - 8, num(n), bold=True, size=14)
    s.text(x0 - 8, 30, t['squares'], at='start', size=15)
    s.text(676, base + 44, t['grains'], at='end', size=15)
    s.line(500, 25, 524, 25, INK, 2.5)
    s.text(532, 30, t['law'], at='start', size=14)
    return s


def three(t, num):
    s = Sheet(700, 270)
    for k, name in enumerate('ABC'):
        x = 20 + k * 228
        board(s, x, 44, 34, BOARDS[name])
        s.text(x + 102, 32, name, bold=True, size=20)
    return s


def rests(t, num):
    s = Sheet(700, 372)
    x0, top, u, h = 40, 34, 26, 8
    for n in range(0, 25, 3):
        s.line(x0 + n * u, top, x0 + n * u, top + 36 * h, PALE, 1)
        s.text(x0 + n * u, top + 36 * h + 20, num(n), size=14)
    for i, w in enumerate(sorted(WAITS)):
        y = top + i * h + 1
        s.rect(x0, y, min(w, 6) * u, h - 2, BLUE, opacity=.45)
        if w > 6:
            s.rect(x0 + 6 * u, y, (w - 6) * u, h - 2, ORANGE, opacity=.8)
    s.line(x0 + 6 * u, top - 8, x0 + 6 * u, top + 36 * h, INK, 2.5)
    s.text(x0 + 6 * u + 8, top - 8, t['six'], at='start', size=15)
    s.text(x0 + 24 * u, top + 36 * h + 42, t['rolls'], at='end', size=15)
    return s


def enough(t, num):
    s = Sheet(700, 300)
    x0, base, up, w = 40, 240, 700, 44
    s.line(x0 - 8, base, 670, base, GREY, 1.5)
    for k in range(13):
        h = poisson(2.5, k) * up
        s.rect(x0 + k * 48, base - h, w, max(h, 1.2), ORANGE if k > 6 else BLUE, r=1, opacity=1 if k > 6 else .4)
        s.text(x0 + k * 48 + w / 2, base + 22, num(k), size=14)
    cut = x0 + 7 * 48 - 2
    s.line(cut, 60, cut, base, INK, 2, dash='6 5')
    s.text(cut - 10, 76, t['hooks'], at='end', bold=True)
    s.text(cut + 10, 76, t['floor'], ORANGE, at='start', bold=True)
    s.text(670, 32, t['mean'], at='end', bold=True)
    s.text(670, base + 48, t['letters'], at='end', size=15)
    return s


def kettle(s, x, y):
    """(x, y) is the middle of the bottom."""
    s.path(f'M{x - 40} {y} C{x - 58} {y - 26} {x - 40} {y - 58} {x} {y - 60} C{x + 40} {y - 58} {x + 58} {y - 26} {x + 40} {y} Z', ORANGE, INK, 2, .75)
    s.path(f'M{x + 47} {y - 22} C{x + 66} {y - 26} {x + 62} {y - 48} {x + 80} {y - 54}', stroke=INK, width=6)
    s.path(f'M{x - 26} {y - 56} C{x - 22} {y - 96} {x + 22} {y - 96} {x + 26} {y - 56}', stroke=INK, width=4)
    s.dot(x, y - 64, INK, 5)


def door(t, num):
    s = Sheet(700, 270)
    s.text(150, 34, t['count'], bold=True, size=18)
    s.text(510, 34, t['time'], bold=True, size=18)
    for k in range(6):
        s.cell(22 + k * 44, 178, 38, 38, num(k), SAND, 1)
    s.add(cat(150, 176, 1.1))
    kettle(s, 440, 160)
    s.rect(580, 126, 36, 34, SAND, INK, 2, r=4)
    s.path('M598 122 C584 106 598 100 598 82 C612 100 612 106 598 122 Z', ORANGE, INK, 1.5)
    s.arrow(330, 196, 680, 196, INK, 2)
    for k in range(6):
        s.line(340 + k * 60, 189, 340 + k * 60, 203, INK, 2)
        s.text(340 + k * 60, 224, num(k), size=15)
    s.text(676, 250, t['minutes'], at='end', size=15)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((rice_board, three, rests, enough, door), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
