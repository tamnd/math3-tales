"""The pictures of D11 8.4. Sizes, places and areas are the data of sums.py, in metres."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CARPET, CORNER, HALF, HOLES, INSIDE, MILL, PIECES, STRIPS, WISH, along, areas, stretches

WOOL, DARK, PALE = '#e9cfc0', '#98a2ae', '#f6ebe4'
TEXT = {
    'en': dict(place='the empty place', tries=['first try', 'the mill', 'two more pieces'], bare='bare', black='black', white='white', metre='1 metre', half='0.5 m',
               count=['13 black squares', '12 white squares'], more='black has 0.25 more', off='whole metres off', corner='the corner',
               rug=['in the corner', 'moved by 0.25'], all='all black: 0.25 and 0', same='0.125 and 0.125',
               road=[('Five rolls', 'one side of each is whole'), ('A square place', '0.25 stays bare'), ('A metre of thread', 'half black, half white'),
                     ('The place has colours', '3.25 and 3: impossible'), ('The corner', 'a product, above zero'), ('The rule', 'one side must be whole')],
               titles=['Five rectangles of carpet with their sizes, and an empty rectangle of 3 by 2.5 metres',
                       'The five pieces fill the rectangle. Four of them go round in a ring and the fifth lies in the middle',
                       'Three square places with pieces of carpet. In each of them one rectangle stays bare',
                       'Three rows of black and white squares with a thread of one metre on each, beginning at three places',
                       'The carpet on a chessboard of six by five squares with the outlines of the five pieces',
                       'A chessboard of five by five squares, and below it the bare places of the three tries with their black and white areas',
                       'A rectangle of 1.7 by 2.6 metres with its corner, and the corner enlarged, in two black and two white rectangles',
                       'Two small chessboards. The rug lies on one black square, and then half on black and half on white',
                       'Six boxes: five rolls, a square place, a metre of thread, the colours, the corner, the rule']),
    'vi': dict(place='chỗ trống', tries=['lần thử đầu', 'cối xay', 'thêm hai mảnh'], bare='còn trống', black='đen', white='trắng', metre='1 mét', half='0,5 m',
               count=['13 ô đen', '12 ô trắng'], more='đen nhiều hơn 0,25', off='bỏ các mét nguyên', corner='góc nhỏ',
               rug=['trong góc', 'dịch đi 0,25'], all='toàn đen: 0,25 và 0', same='0,125 và 0,125',
               road=[('Năm cuộn thảm', 'đều có cạnh nguyên'), ('Chỗ hình vuông', 'còn trống 0,25'), ('Sợi chỉ một mét', 'nửa đen, nửa trắng'),
                     ('Chỗ ấy có màu', '3,25 và 3: không thể'), ('Góc nhỏ', 'một tích lớn hơn 0'), ('Quy tắc', 'phải có một cạnh nguyên')],
               titles=['Năm hình chữ nhật bằng thảm có ghi kích thước, và một hình chữ nhật trống dài 3 mét, rộng 2,5 mét',
                       'Năm mảnh lấp kín hình chữ nhật. Bốn mảnh nối nhau thành vòng, mảnh thứ năm ở giữa',
                       'Ba chỗ hình vuông với các mảnh thảm. Mỗi chỗ còn trống một hình chữ nhật',
                       'Ba hàng ô đen trắng, trên mỗi hàng có một sợi chỉ một mét bắt đầu ở ba chỗ khác nhau',
                       'Tấm thảm trên bàn cờ năm hàng sáu cột với đường viền của năm mảnh',
                       'Bàn cờ năm hàng năm cột, bên dưới là chỗ trống của ba lần thử với diện tích đen và trắng',
                       'Hình chữ nhật 1,7 nhân 2,6 mét cùng góc nhỏ của nó, và góc nhỏ phóng to gồm hai hình đen và hai hình trắng',
                       'Hai bàn cờ nhỏ. Tấm thảm con nằm trên một ô đen, rồi một nửa nằm trên ô đen, một nửa nằm trên ô trắng',
                       'Sáu khung: năm cuộn thảm, chỗ hình vuông, sợi chỉ một mét, các màu, góc nhỏ, quy tắc']),
}


def box(x, y, m, p):
    """Place and size on the sheet of a piece, if one metre has m points."""
    return x + float(p[0]) * m, y + float(p[1]) * m, float(p[2]) * m, float(p[3]) * m


def chess(s, x, y, m, w, h):
    """The chessboard of half metres, cut off at w x h metres."""
    top = 0
    for b, q in stretches(0, h):
        left = 0
        for a, p in stretches(0, w):
            s.rect(x + left * m, y + top * m, float(a) * m, float(b) * m, DARK if p == q else '#fff', INK, 1)
            left += float(a)
        top += float(b)


def inside(s, num, x, y, m, p, name=''):
    """The sizes in the piece: in one line, or one under the other if the piece is narrow."""
    px, py, w, h = box(x, y, m, p)
    a, b = num(float(p[2])), num(float(p[3]))
    cx, cy = px + w / 2, py + h / 2
    if w < 60:
        lines = [name] * bool(name) + [a, '×', b]
        for k, line in enumerate(lines):
            s.text(cx, cy + 6 + 17 * (k - (len(lines) - 1) / 2), line, size=18 if line == name else 14, bold=line == name)
    elif name and h < 60:
        s.text(cx - 32, cy + 6, name, size=18, bold=True)
        s.text(cx + 14, cy + 5, f'{a} × {b}', size=15)
    else:
        if name:
            s.text(cx, cy - 4, name, size=18, bold=True)
        s.text(cx, cy + (16 if name else 5), f'{a} × {b}', size=15 if name else 14)


def hatch(s, x, y, w, h):
    s.rect(x, y, w, h, '#fff', BLUE, 2)
    k = 12
    while k < w + h:
        s.line(x + max(0, k - h), y + min(k, h), x + min(k, w), y + max(0, k - w), BLUE, 1.2)
        k += 12


def draw(lang, t, num):
    titles = iter(t['titles'])
    # 1: five pieces and the empty place
    s, m = Sheet(700, 330), 76
    s.rect(50, 60, 3 * m, 2.5 * m, '#fff', INK, 2)
    s.size(50, 46, 50 + 3 * m, 46)
    s.text(50 + 1.5 * m, 36, '3', size=16)
    s.size(36, 60, 36, 60 + 2.5 * m)
    s.text(28, 60 + 1.25 * m + 5, num(2.5), at='end', size=16)
    s.text(50 + 1.5 * m, 60 + 1.25 * m + 5, t['place'], size=16)
    spots = {'C': (336, 26), 'E': (566, 26), 'A': (336, 138), 'B': (566, 138), 'D': (510, 138)}
    for name, (px, py) in spots.items():
        p = (0, 0, *PIECES[name][2:])
        s.rect(px, py, float(p[2]) * m, float(p[3]) * m, WOOL, INK, 2)
        inside(s, num, px, py, m, p, name)
    s.save('01', lang, next(titles))

    # 2: the carpet
    s, m = Sheet(700, 330), 112
    x, y = 200, 36
    for name, p in PIECES.items():
        s.rect(*box(x, y, m, p), PALE if name == 'E' else WOOL, INK, 2.5)
        inside(s, num, x, y, m, p, name)
    s.size(x, 22, x + 3 * m, 22)
    s.text(x + 3 * m + 16, 27, '3', size=17)
    s.size(x - 16, y, x - 16, y + 2.5 * m)
    s.text(x - 26, y + 1.25 * m + 5, num(2.5), at='end', size=17)
    s.save('02', lang, next(titles))

    # 3: three tries
    s, m = Sheet(700, 268), 80
    for k, (pieces, hole) in enumerate(zip((STRIPS, MILL, MILL + INSIDE), HOLES, strict=True)):
        x, y = 20 + 230 * k, 12
        for p in pieces:
            s.rect(*box(x, y, m, p), WOOL, INK, 2)
            inside(s, num, x, y, m, p)
        hatch(s, *box(x, y, m, hole))
        s.text(x + 1.25 * m, 234, t['tries'][k], size=16)
        s.text(x + 1.25 * m, 257, f"{t['bare']}: {num(float(hole[2]))} × {num(float(hole[3]))}", size=16, bold=True)
    s.save('03', lang, next(titles))

    # 4: a metre of thread
    s, u = Sheet(700, 300), 74
    for k, start in enumerate((0, 3 * HALF / 5, 7 * HALF / 5)):
        x, y = 20, 34 + 92 * k
        for j in range(6):
            s.rect(x + j * u, y, u, 44, DARK if j % 2 == 0 else '#fff', INK, 1)
        here = x + float(start) * 2 * u
        s.line(here, y + 22, here + 2 * u, y + 22, ORANGE, 6)
        for end in (here, here + 2 * u):
            s.dot(end, y + 22, ORANGE, 8)
        parts = {True: [], False: []}
        for length, dark in stretches(start, 1):
            wide = float(length) * 2 * u
            s.text(here + wide / 2, y - 7, num(float(length)), size=15)
            here += wide
            parts[dark].append(num(float(length)))
        for row, dark in enumerate((True, False)):
            words = ' + '.join(parts[dark]) + (f' = {num(0.5)}' if len(parts[dark]) > 1 else '')
            s.text(484, y + 16 + 23 * row, f"{t['black'] if dark else t['white']}: {words}", at='start', size=16)
    s.size(20, 274, 20 + u, 274)
    s.text(20 + u / 2, 295, t['half'], size=14)
    s.save('04', lang, next(titles))

    # 5: the carpet on the chessboard
    s, m = Sheet(700, 316), 116
    x, y = 176, 12
    chess(s, x, y, m, CARPET[2], CARPET[3])
    for name, p in PIECES.items():
        px, py, w, h = box(x, y, m, p)
        s.rect(px, py, w, h, 'none', ORANGE, 5)
        s.dot(px + w / 2, py + h / 2, INK, 14, name)
    s.save('05', lang, next(titles))

    # 6: the square place
    s, m = Sheet(700, 462), 84
    chess(s, 150, 12, m, WISH[2], WISH[3])
    for k, line in enumerate(t['count']):
        s.rect(396, 32 + 62 * k, 26, 26, '#fff' if k else DARK, INK, 1)
        s.text(434, 42 + 62 * k, line, at='start', size=16)
        s.text(434, 64 + 62 * k, num(float(areas(WISH)[k])), at='start', size=17, bold=True)
    s.text(396, 184, t['more'], at='start', size=17, bold=True)
    small = 62
    for k, hole in enumerate(HOLES):
        x, y = 42 + 230 * k, 252
        s.rect(x, y, 2.5 * small, 2.5 * small, WOOL, INK, 1.5)
        px, py, w, h = box(x, y, small, hole)
        for i in range(round(float(hole[2]) * 2)):
            for j in range(round(float(hole[3]) * 2)):
                dark = (i + j + round(float(hole[0] + hole[1]) * 2)) % 2 == 0
                s.rect(px + i * small / 2, py + j * small / 2, small / 2, small / 2, DARK if dark else '#fff', INK, 1)
        s.rect(px, py, w, h, 'none', ORANGE, 4)
        s.text(x + 1.25 * small, y + 2.5 * small + 22, t['tries'][k], size=16)
        black, white = (num(float(a)) for a in areas(hole))
        s.text(x + 1.25 * small, y + 2.5 * small + 45, f"{t['black']} {black}, {t['white']} {white}", size=16, bold=True)
    s.save('06', lang, next(titles))

    # 7: the corner
    s, m = Sheet(700, 330), 96
    chess(s, 34, 34, m, 1 + CORNER[0], 2 + CORNER[1])
    for a, b, w, h in ((0, 0, 1 + CORNER[0], 2), (0, 2, 1, CORNER[1])):
        s.rect(34 + a * m, 34 + b * m, float(w) * m, float(h) * m, '#fff', r=0, opacity=.62)
    cx, cy, cw, ch = 34 + m, 34 + 2 * m, float(CORNER[0]) * m, float(CORNER[1]) * m
    s.rect(cx, cy, cw, ch, 'none', ORANGE, 4)
    s.text(34 + .85 * m, 26, num(1.7), size=16)
    s.text(28, 34 + 1.3 * m, num(2.6), at='end', size=16)
    s.text(34 + .85 * m, 34 + 2.6 * m + 24, t['off'], size=15)
    s.arrow(cx + cw + 8, cy + ch / 2, 276, cy + ch / 2, GREY)
    x, y, g = 300, 52, 330
    (b, w), (c, v) = along(0, CORNER[0]), along(0, CORNER[1])
    for left, wide, p in ((0, b, 1), (b, w, 0)):
        for top, high, q in ((0, c, 1), (c, v, 0)):
            px, py, pw, ph = x + float(left) * g, y + float(top) * g, float(wide) * g, float(high) * g
            s.rect(px, py, pw, ph, DARK if p == q else '#fff', INK, 1.5)
            s.text(px + pw / 2, py + ph / 2 + 6, num(float(wide * high)), size=17, bold=True)
    s.rect(x, y, float(CORNER[0]) * g, float(CORNER[1]) * g, 'none', ORANGE, 4)
    for left, wide in ((0, b), (b, w)):
        s.text(x + float(left + wide / 2) * g, y - 10, num(float(wide)), size=16)
    for top, high in ((0, c), (c, v)):
        s.text(x - 9, y + float(top + high / 2) * g + 6, num(float(high)), at='end', size=16)
    black, white = areas((0, 0, *CORNER))
    for k, (name, parts, total) in enumerate(((t['black'], (b * c, w * v), black), (t['white'], (b * v, w * c), white))):
        s.text(548, 112 + 78 * k, name, at='start', size=17, bold=True)
        s.text(548, 136 + 78 * k, f'{num(float(parts[0]))} + {num(float(parts[1]))} = {num(float(total))}', at='start', size=16)
    s.text(x + .35 * g, y + .6 * g + 28, t['corner'], size=16)
    s.save('07', lang, next(titles))

    # 8: the rug at two places
    s, m = Sheet(700, 222), 150
    for k, shift in enumerate((0, .25)):
        x, y = 90 + 320 * k, 14
        chess(s, x, y, m, 3 * HALF, HALF * 2)
        s.rect(x + shift * m, y, .5 * m, .5 * m, ORANGE, ORANGE, 5, opacity=.28)
        s.text(x + .75 * m, 188, t['rug'][k], size=16)
        s.text(x + .75 * m, 211, (t['all'], t['same'])[k], size=16, bold=True)
    s.save('08', lang, next(titles))

    # 9: the road
    s = Sheet(700, 214)
    s.road(t['road'], w=212)
    s.save('09', lang, next(titles))


both(draw, TEXT)
