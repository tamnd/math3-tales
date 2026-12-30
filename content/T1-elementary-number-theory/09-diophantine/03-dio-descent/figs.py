"""The six pictures of T1 9.3."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FIELDS, STAIR, fold

TEXT = {
    'en': dict(
        floor='floor', whole='whole numbers', half='halves of halves', on='and so on', hits='The ninth step is the last.', never='No step is the last.',
        before='the paper triangle', after='after the fold', side='side', brace='brace', miss=lambda k: f'p² − 2q² = {k}'.replace('-', '−'),
        first='legs x² and y², both squares', second='a frame inside', third='legs u² and v², both squares', smaller='smaller', again='and again', area='area',
        road=[('A floor', 'whole stairs must end'), ('Suppose', 'there is one answer'), ('Fold', 'a smaller one, same kind'),
              ('No stair, no answer', 'infinite descent'), ('Two square legs', 'x⁴ + y⁴ = z² has none'), ('Fields', '5, 6, 7 yes, and 1 no')],
        titles=['Two stairs: the heights 40, 33, 27, 22, 16, 11, 7, 4, 1 down to the floor, and the heights 1, 1/2, 1/4, 1/8, 1/16 that never reach it',
                'A right triangle with two legs q and the long side p, and the same triangle with one leg folded onto the long side',
                'Five doors that become smaller: 12 and 17, 5 and 7, 2 and 3, 1 and 1, 0 and 1',
                'Three frames, each inside the one before: x², y², z, then x, n, m, then u², v², w',
                'Three right triangles with the areas 5, 6 and 7',
                'The road: a floor, suppose, fold, no stair no answer, two square legs, fields']),
    'vi': dict(
        floor='sàn', whole='số nguyên', half='mỗi bậc bằng nửa bậc trước', on='còn nữa', hits='Bậc thứ chín là bậc cuối.', never='Không có bậc cuối.',
        before='tam giác giấy', after='sau khi gập', side='cạnh', brace='thanh chéo', miss=lambda k: f'p² − 2q² = {k}'.replace('-', '−'),
        first='x², y² đều là bình phương', second='một khung bên trong', third='u², v² đều là bình phương', smaller='nhỏ hơn', again='rồi lại thế', area='diện tích',
        road=[('Cái sàn', 'thang số nguyên phải hết'), ('Giả sử', 'có một đáp số'), ('Gập lại', 'ra cái nhỏ hơn, cùng loại'),
              ('Không có thang ấy', 'phép xuống thang vô hạn'), ('Hai cạnh bình phương', 'x⁴ + y⁴ = z²: không có'), ('Thửa ruộng', '5, 6, 7 được, còn 1 không')],
        titles=['Hai cầu thang: độ cao 40, 33, 27, 22, 16, 11, 7, 4, 1 xuống đến sàn, và độ cao 1, 1/2, 1/4, 1/8, 1/16 không bao giờ chạm sàn',
                'Tam giác vuông có hai cạnh q và cạnh dài p, và tam giác ấy khi một cạnh q đã gập đè lên cạnh dài',
                'Năm cánh cửa nhỏ dần: 12 và 17, 5 và 7, 2 và 3, 1 và 1, 0 và 1',
                'Ba cái khung, khung sau nằm trong khung trước: x², y², z, rồi x, n, m, rồi u², v², w',
                'Ba tam giác vuông có diện tích 5, 6 và 7',
                'Con đường: cái sàn, giả sử, gập lại, không có thang ấy, hai cạnh bình phương, thửa ruộng']),
}


def stairs(t, num):
    s = Sheet(700, 270)
    base = 216
    for x0, heights, w, unit, labels in ((20, STAIR, 34, 4, [num(h) for h in STAIR]), (380, [2.0 ** -k for k in range(7)], 38, 160, ['1', '1/2', '1/4', '1/8', '1/16', '', ''])):
        for i, h in enumerate(heights):
            s.rect(x0 + i * w, base - h * unit, w - 2, h * unit, BLUE if x0 < 100 else ORANGE, opacity=.4)
            if labels[i]:
                s.text(x0 + i * w + w / 2 - 1, base - h * unit - 7, labels[i], size=15, bold=True)
        s.line(x0 - 8, base, x0 + 306, base, INK, 3)
    s.text(332, base + 5, t['floor'], at='start', size=15)
    s.text(676, base - 10, t['floor'], at='end', size=15)
    s.text(676, base - 34, t['on'], at='end', size=15, italic=True)
    s.text(170, 242, t['whole'], bold=True)
    s.text(528, 242, t['half'], bold=True)
    s.text(170, 263, t['hits'], size=15)
    s.text(528, 263, t['never'], size=15)
    return s


def folded(t, num):
    s = Sheet(700, 292)
    q = 200
    p = q * sqrt(2)
    for x0, done in ((60, False), (400, True)):
        A, C, B = (x0, 34), (x0, 34 + q), (x0 + q, 34 + q)
        D = (x0 + q / sqrt(2), 34 + q / sqrt(2))
        E = (x0 + p - q, 34 + q)
        if not done:
            s.poly([A, C, B], SAND, INK, 2.5)
            s.path(f'M{C[0]} {C[1] - 14}h14v14', stroke=INK, width=1.5)
            s.line(*A, *E, GREY, 2, '6 5')
            s.text(x0 - 14, 34 + q / 2, 'q', size=18, bold=True)
            s.text(x0 + q / 2, 34 + q + 24, 'q', size=18, bold=True)
            s.text(x0 + q / 2 + 16, 34 + q / 2 - 8, 'p', size=18, bold=True)
        else:
            s.line(*A, *C, GREY, 2, '5 5')
            s.line(*C, *E, GREY, 2, '5 5')
            s.poly([D, E, B], ORANGE, INK, 2.5, opacity=.45)
            s.poly([A, E, D], BLUE, INK, 2.5, opacity=.35)
            k = 14 / sqrt(2)
            s.path(f'M{D[0] + k} {D[1] + k}l{-k} {k}l{-k} {-k}', stroke=INK, width=1.5)
            s.text(x0 + q / sqrt(2) / 2 + 14, 34 + q / sqrt(2) / 2 - 6, 'q', size=18, bold=True)
            s.text((D[0] + B[0]) / 2 + 10, (D[1] + B[1]) / 2 - 8, 'p − q', at='start', bold=True)
            s.text(x0 + (p - q) / 2, 34 + q + 22, 'p − q', size=15)
            s.text((E[0] + B[0]) / 2, 34 + q + 22, '2q − p', bold=True)
        s.text(x0 + q / 2, 284, t['after' if done else 'before'], size=15)
    return s


def misses(t, num):
    s = Sheet(700, 268)
    door, x, u, base = (12, 17), 16, 11, 176
    for i in range(5):
        q, p = door
        w = q * u
        if q:
            s.rect(x, base - w, w, w, SAND, INK, 2, r=0)
            s.line(x, base, x + w, base - w, ORANGE, 4)
        else:
            s.line(x + 8, base, x + 8 + u * .7, base - u * .7, ORANGE, 4)
        col = (82, 256, 400, 520, 640)[i]
        s.text(col, 204, f'q = {q},  p = {p}', bold=True, size=15)
        s.text(col, 226, t['miss'](p * p - 2 * q * q), size=15)
        if i < 4:
            s.arrow((170, 312, 442, 556)[i], 120, (210, 352, 482, 596)[i], 120, GREY)
        door = fold(q, p)
        x = (228, 389, 514, 626, 0)[i]
    s.line(16, base, 684, base, INK, 1.5)
    s.line(20, 252, 44, 252, ORANGE, 4)
    s.text(52, 257, t['brace'] + ' p', at='start', size=15)
    s.rect(170, 243, 16, 16, SAND, INK, 2, r=0)
    s.text(196, 257, t['side'] + ' q', at='start', size=15)
    return s


def nested(t, num):
    s = Sheet(700, 300)
    for x0, k, names, colour in ((20, 1.0, ('x²', 'y²', 'z'), ORANGE), (330, .68, ('n', 'x', 'm'), SAND), (545, .42, ('u²', 'v²', 'w'), ORANGE)):
        h, w, base = 190 * k, 240 * k, 230
        s.poly([(x0, base), (x0, base - h), (x0 + w, base)], colour, INK, 2.5, opacity=.35 if colour == ORANGE else 1)
        s.text(x0 + 16 + 4 * k, base - h / 2 + 12, names[0], bold=True)
        s.text(x0 + w / 2, base + 22, names[1], bold=True)
        s.text(x0 + w / 2 + 14, base - h / 2 - 8, names[2], bold=True)
    s.text(130, 278, t['first'], size=15)
    s.text(410, 278, t['second'], size=15)
    s.text(690, 278, t['third'], size=15, at='end')
    s.arrow(236, 120, 320, 150, GREY)
    s.arrow(470, 150, 536, 172, GREY)
    s.text(284, 112, t['smaller'], size=15)
    s.text(512, 142, t['smaller'], size=15)
    s.arrow(622, 168, 672, 186, GREY)
    s.text(690, 160, t['again'], at='end', size=15, italic=True)
    return s


def fields(t, num):
    s = Sheet(700, 306)
    u, base = 32, 252
    for x0, (area, a, b, c) in zip((56, 200, 430), FIELDS, strict=True):
        up, right = (b, a) if area == 5 else (a, b)
        w, h = float(right) * u, float(up) * u
        s.poly([(x0, base), (x0, base - h), (x0 + w, base)], BLUE, INK, 2.5, opacity=.3)
        s.text(x0 - 8, base - h / 2, up, at='end', bold=True)
        s.text(x0 + w / 2, base + 21, right, bold=True)
        s.text(x0 + w / 2 + 12, base - h / 2 - 8, c, at='start', bold=True)
        s.text(x0 + w / 2, base + 46, f'{t["area"]} {area}', size=17, bold=True, colour=ORANGE)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((stairs, folded, misses, nested, fields, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
