"""The seven pictures of G1 1.4, drawn from the tiles in sums.py."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CORNER, COVER, round_tiles

GREEN = '#398d76'
TEXT = {
    'en': dict(
        tile=['1 tile', '9 tiles, 1 large and 8 small', 'one corner, enlarged'], part='of the floor', gap='a gap at the tip each time', key='dashed edge: it does not belong to the tile or to the floor',
        lens='overlap: no tile', small='a tile that fits', left='with both ends', right='without ends', share='shared: only 1', room='shared: room enough', none='shared: nothing',
        sq='square tile in a round one', ro='round tile in a square one', point='any point',
        walk=['from the left: never on the tile', 'from the right: on the tile from the first step on'], tile01='the tile from 0 to 1 with 0',
        tops=['indiscrete', 'cofinite', 'usual', 'Sorgenfrey', 'discrete', 'cocountable'], coarse='coarser', fine='finer',
        road=[('Round tiles', 'fill a square floor'), ('A basis', 'two demands'), ('Another box', 'the same districts'),
              ('A register', 'fractions at both ends'), ('Finite towns', 'one tile for each house'), ('One edge', 'a finer list')],
        titles=['A square with one and with nine round tiles in it, a corner of it with four tiles that get smaller towards the tip, and the builder',
                'Two dashed discs cross. In the lens a small dashed disc round a point',
                'Three pairs of pieces on a line. The pieces with both ends meet in 1. The pieces without ends share nothing in one case and a whole piece in the other',
                'Left: a round tile, a point near its edge and a small square tile round the point. Right: a square tile, a point near its corner and a small round tile',
                'A line with the tile from 0 to 1. The dot at 0 is full, the dot at 1 is empty. Steps of a walk from the right lie on the tile, steps of a walk from the left do not',
                'A ladder of boxes: indiscrete, cofinite, usual, Sorgenfrey, discrete. The box cocountable stands beside it, between cofinite and discrete',
                'Six steps: round tiles, a basis, another box, a register, finite towns, one edge']),
    'vi': dict(
        tile=['1 viên', '9 viên, 1 lớn và 8 nhỏ', 'một góc, phóng to'], part='cái nền', gap='lần nào cũng hở ở đỉnh', key='nét đứt: mép không thuộc viên gạch, cũng không thuộc nền',
        lens='phần chung: không phải viên gạch', small='một viên vừa chỗ', left='kể cả hai đầu', right='không kể hai đầu', share='chung: chỉ có số 1', room='chung: còn đủ chỗ', none='chung: không có gì',
        sq='viên vuông trong viên tròn', ro='viên tròn trong viên vuông', point='một điểm tùy ý',
        walk=['từ bên trái: không bao giờ lên viên gạch', 'từ bên phải: ở trên viên gạch ngay từ bước đầu'], tile01='viên gạch từ 0 đến 1, kể cả 0',
        tops=['tầm thường', 'đối hữu hạn', 'thông thường', 'Sorgenfrey', 'rời rạc', 'đối đếm được'], coarse='thô hơn', fine='mịn hơn',
        road=[('Gạch tròn', 'lát kín nền vuông'), ('Cơ sở', 'hai yêu cầu'), ('Thùng khác', 'vẫn những khu phố ấy'),
              ('Cuốn sổ', 'hai đầu là phân số'), ('Thị trấn hữu hạn', 'mỗi nhà một viên gạch'), ('Một mép', 'danh sách mịn hơn')],
        titles=['Một hình vuông với một và với chín viên gạch tròn bên trong, một góc của hình vuông với bốn viên nhỏ dần về phía đỉnh, và bác thợ',
                'Hai hình tròn nét đứt cắt nhau. Trong phần chung hình thấu kính có một hình tròn nhỏ nét đứt quanh một điểm',
                'Ba cặp đoạn trên một đường thẳng. Hai đoạn kể cả hai đầu gặp nhau ở số 1. Hai đoạn không kể đầu thì một lần không có gì chung, một lần có chung cả một đoạn',
                'Bên trái: một viên tròn, một điểm gần mép và một viên vuông nhỏ quanh điểm ấy. Bên phải: một viên vuông, một điểm gần góc và một viên tròn nhỏ',
                'Đường thẳng với viên gạch từ 0 đến 1. Chấm ở số 0 đặc, chấm ở số 1 rỗng. Các bước của chuyến đi từ bên phải nằm trên viên gạch, của chuyến đi từ bên trái thì không',
                'Một cái thang gồm các ô: tầm thường, đối hữu hạn, thông thường, Sorgenfrey, rời rạc. Ô đối đếm được đứng bên cạnh, giữa đối hữu hạn và rời rạc',
                'Sáu bước: gạch tròn, cơ sở, thùng khác, cuốn sổ, thị trấn hữu hạn, một mép']),
}


def patch(s, x, y, r, colour, opacity=.22, width=2.2):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="{width}" stroke-dasharray="6 5"/>')


def slab(s, x, y, w, h, colour, dash='8 6', opacity=.16, width=2.4):
    s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" '
          f'stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def end(s, x, y, full, colour=BLUE, r=6.5):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour if full else "#ffffff"}" stroke="{colour}" stroke-width="2.6"/>')


def floor(t, num):
    s, side = Sheet(700, 286), 176
    for i, (k, part) in enumerate(COVER.items()):
        x0 = 24 + 206 * i
        slab(s, x0, 24, side, side, INK, opacity=.03, width=2)
        for x, y, r in round_tiles(k):
            patch(s, x0 + side * x, 24 + side * y, side * r, ORANGE, .3, 1.8)
        s.text(x0 + side / 2, 226, t['tile'][i], bold=True, size=15)
        s.text(x0 + side / 2, 248, f'{part} % {t["part"]}', size=15)
    # the upper right corner, about three times as large
    x1, y0, size = 612, 24, side / .34
    s.add(f'<rect x="{x1 - side}" y="{y0}" width="{side}" height="{side}" fill="{INK}" fill-opacity=".03"/>')
    s.path(f'M{x1 - side} {y0}H{x1}V{y0 + side}', stroke=INK, width=2, extra='stroke-dasharray="8 6"')
    for r in CORNER:
        patch(s, x1 - size * r, y0 + size * r, size * r, ORANGE, .3, 1.8)
    s.text(x1 - side / 2, 226, t['tile'][2], bold=True, size=15)
    s.text(x1 - side / 2, 248, t['gap'], size=15)
    s.add(person(('bernard', dict(coat='#8d6b3f', hair='#6b5a4a')), 660, 200, .9, -1, 20))
    s.line(24, 272, 64, 272, INK, 2.2, '8 6')
    s.text(74, 277, t['key'], at='start', size=15)
    return s


def lens(t, num):
    s = Sheet(700, 300)
    patch(s, 280, 146, 122, BLUE, .14)
    patch(s, 410, 146, 122, GREEN, .14)
    patch(s, 352, 118, 34, ORANGE, .5)
    s.dot(352, 118, INK, 5)
    s.text(364, 113, 'x', italic=True, bold=True)
    s.line(388, 118, 552, 92, GREY, 1.3)
    s.text(558, 96, t['small'], at='start', size=15)
    s.text(345, 292, t['lens'], size=15)
    s.line(345, 274, 345, 204, GREY, 1.3)
    s.text(210, 150, 'B₁', bold=True, colour=BLUE)
    s.text(482, 150, 'B₂', bold=True, colour=GREEN)
    return s


def ends(t, num):
    s = Sheet(700, 300)
    x = lambda v: 60 + 160 * v
    rows = [(56, (0, 1), (1, 2), True, 'left', 'share'), (146, (0, 1), (1, 2), False, 'right', 'none'), (236, (0, 1.25), (.75, 2), False, 'right', 'room')]
    for y, a, b, full, sort, word in rows:
        s.line(x(-.2), y + 26, x(2.2), y + 26, GREY, 1.4)
        for v in (0, 1, 2):
            s.line(x(v), y + 21, x(v), y + 31, GREY, 1.4)
            s.text(x(v), y + 48, num(v), size=15)
        for (p, q), colour, up in ((a, BLUE, 0), (b, GREEN, 13)):
            s.line(x(p), y - 8 + up, x(q), y - 8 + up, colour, 5)
            for v in (p, q):
                end(s, x(v), y - 8 + up, full, colour, 5.5)
        s.text(450, y - 2, t[sort], at='start', bold=True)
        s.text(450, y + 20, t[word], at='start', size=15)
    return s


def boxes(t, num):
    s = Sheet(700, 300)
    patch(s, 175, 136, 112, BLUE, .14)
    slab(s, 226, 66, 40, 40, ORANGE, '6 5', .4)
    s.dot(246, 86, INK, 4.5)
    slab(s, 414, 24, 224, 224, BLUE, opacity=.14)
    patch(s, 612, 50, 21, ORANGE, .45)
    s.dot(612, 50, INK, 4.5)
    s.text(175, 284, t['sq'], bold=True, size=16)
    s.text(526, 284, t['ro'], bold=True, size=16)
    s.text(150, 160, t['point'], size=15)
    s.line(186, 142, 238, 93, GREY, 1.3)
    s.text(500, 130, t['point'], size=15)
    s.line(540, 114, 604, 57, GREY, 1.3)
    return s


def half(t, num):
    s = Sheet(700, 184)
    x, y = (lambda v: 350 + 270 * v), 130
    s.line(20, y, 684, y, GREY, 1.6)
    s.line(x(0), y, x(1), y, BLUE, 8)
    for v in (-1, 1):
        for n in range(2, 13):
            s.dot(x(v / n), y - 26, GREEN if v > 0 else ORANGE, 5)
    end(s, x(0), y, True, r=8)
    end(s, x(1), y, False, r=8)
    for v in (-1, 0, 1):
        if v < 0:
            s.line(x(v), y - 7, x(v), y + 7, GREY, 1.6)
        s.text(x(v), y + 34, num(v))
    s.text(x(.5), y + 34, t['tile01'], size=15, colour=BLUE, bold=True)
    s.arrow(x(-.55), y - 50, x(-.06), y - 50, ORANGE, 2.2)
    s.arrow(x(.55), y - 50, x(.06), y - 50, GREEN, 2.2)
    s.text(20, 52, t['walk'][0], at='start', size=15, colour=ORANGE, bold=True)
    s.text(684, 28, t['walk'][1], at='end', size=15, colour=GREEN, bold=True)
    for v, words in ((-.5, '−1/2'), (.5, '1/2')):
        s.text(x(v) + (-24 if v < 0 else 24), y - 21, words, size=14)
    return s


def ladder(t, num):
    s = Sheet(700, 400)
    names, w, h = t['tops'], 170, 42
    spot = {0: (230, 352), 1: (230, 276), 2: (230, 200), 3: (230, 124), 4: (230, 48), 5: (500, 162)}
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 4)):
        s.arrow(230, spot[a][1] - h / 2 - 2, 230, spot[b][1] + h / 2 + 4, INK, 2.4)
    s.arrow(230 + w / 2, 268, 500 - 44, 162 + h / 2 + 5, INK, 2.4)
    s.arrow(500 - 44, 162 - h / 2 - 2, 230 + w / 2 + 5, 56, INK, 2.4)
    for i, (x, y) in spot.items():
        s.rect(x - w / 2, y - h / 2, w, h, '#fdf1df' if i == 5 else '#e9f0f7', ORANGE if i == 5 else BLUE, 2.2, 8)
        s.text(x, y + 6, names[i], bold=True)
    s.arrow(66, 372, 66, 30, GREY, 1.8)
    s.text(78, 384, t['coarse'], at='middle', size=15)
    s.text(78, 22, t['fine'], at='middle', size=15)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((floor, lens, ends, boxes, half, ladder, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
