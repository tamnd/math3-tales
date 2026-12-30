"""The six pictures of T1 7.3, drawn from the convergents of the root of 2."""


from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GOLD, ROOT, WHEELS

GREEN, BRASS = '#398d76', '#b58b45'
TEXT = {
    'en': dict(
        cut='cut edge', side='short edge', bits=['first bit', 'second bit', 'third bit'], two='2 times', once='1 time', **{'and': '+'}, little='Too Little', much='Too Much', floor='floor',
        again='the same shape again', long='long side √2 + 1', short='1', here='√2', gap='gap', rest='φ − 1/2', gold='side φ', steps=['whole square without a strip: 1', 'the corner is taken away twice: + 1/4', 'blue square: 1 + 1/4 = 5/4', 'φ = 1/2 + √5/2'],
        road=[('Half a tile', 'the cut edge is √2'), ('The same bit', 'comes back for ever'), ('Two bells', 'little, much, little'), ('The gap', '1 / (29 · 70)'), ('Any list', 'makes one number'), ('Only ones', 'the slowest tower')],
        titles=['A square tile cut from corner to corner, and three strips: the short edge fits once in the cut edge, and each bit twice in the one before',
                'A rectangle with sides 1 and root of 2 plus 1. Two squares are cut off, and the piece that remains has the same shape',
                'Points that jump below and above a level line and come nearer to it: 1, 3/2, 7/5, 17/12, 41/29',
                'Three number lines, each one enlarged from the one above, with the root of 2 between two neighbours',
                'A square with the side φ. A half strip on the right and one below are taken away, and a blue square with the side φ − 1/2 remains',
                'Six steps: half a tile, the same bit, two bells, the gap, any list, only ones']),
    'vi': dict(
        cut='đường cắt', side='cạnh ngắn', bits=['mẩu thứ nhất', 'mẩu thứ hai', 'mẩu thứ ba'], two='2 lần', once='1 lần', **{'and': 'và'}, little='Thiếu', much='Thừa', floor='tầng',
        again='lại đúng hình dáng ấy', long='cạnh dài √2 + 1', short='1', here='√2', gap='khe', rest='φ − 1/2', gold='cạnh φ', steps=['hình vuông lớn bớt một dải: 1', 'góc bị cắt hai lần: + 1/4', 'hình vuông xanh: 1 + 1/4 = 5/4', 'φ = 1/2 + √5/2'],
        road=[('Nửa viên gạch', 'đường cắt dài √2'), ('Mẩu thừa cũ', 'cứ quay trở lại'), ('Hai quả chuông', 'thiếu, thừa, thiếu'), ('Cái khe', '1 / (29 · 70)'), ('Danh sách bất kỳ', 'cho đúng một số'), ('Toàn số một', 'tháp chậm nhất')],
        titles=['Viên gạch vuông cắt theo đường chéo, và ba dải: cạnh ngắn đặt được một lần trong đường cắt, mỗi mẩu đặt được hai lần trong mẩu trước',
                'Hình chữ nhật có hai cạnh 1 và căn bậc hai của 2 cộng 1. Cắt đi hai hình vuông, miếng còn lại có cùng hình dáng',
                'Các điểm nhảy xuống dưới rồi lên trên một đường ngang và tiến gần đường ấy: 1, 3/2, 7/5, 17/12, 41/29',
                'Ba trục số, trục sau phóng to từ trục trước, căn bậc hai của 2 nằm giữa hai giản phân cạnh nhau',
                'Hình vuông cạnh φ. Cắt nửa dải bên phải và nửa dải phía dưới, còn lại hình vuông xanh cạnh φ − 1/2',
                'Sáu bước: nửa viên gạch, mẩu thừa cũ, hai quả chuông, cái khe, danh sách bất kỳ, toàn số một']),
}


def tile(t, num):
    s, a, x, y = Sheet(700, 300), 180, 20, 40
    s.poly([(x, y), (x + a, y), (x + a, y + a)], 'none', GREY, 1.5)
    s.poly([(x, y), (x, y + a), (x + a, y + a)], BRASS, INK, 2, .3)
    s.line(x, y, x + a, y + a, ORANGE, 5)
    s.text(x + a / 2, y + a + 24, t['side'])
    s.text(x + a / 2 + 8, y + a / 2 - 16, t['cut'], at='start')
    x0, k = 300, 220
    bit = ROOT - 1
    rows = [(ROOT, 1, 1, ORANGE, t['cut'], t['side'], t['once'], t['bits'][0]), (1, bit, 2, BLUE, t['side'], t['bits'][0], t['two'], t['bits'][1]), (bit, bit * bit, 2, GREEN, t['bits'][0], t['bits'][1], t['two'], t['bits'][2])]
    next_colour = [BLUE, GREEN, BRASS]
    for i, (whole, part, times, colour, _, _, word, rest) in enumerate(rows):
        y0 = 40 + 86 * i
        s.rect(x0, y0, whole * k, 20, colour, INK, 1.2, opacity=.55)
        s.text(x0, y0 - 7, rows[i][4], at='start', size=15)
        for j in range(times):
            s.rect(x0 + j * part * k, y0 + 24, part * k, 20, next_colour[i], INK, 1.2, opacity=.4)
        left = whole - times * part
        s.rect(x0 + times * part * k, y0 + 24, left * k, 20, SAND, INK, 1.2)
        s.text(x0 + whole * k + 14, y0 + 40, f"{word} {t['and']} {rest}", at='start', size=15) if whole < 1.2 else s.text(x0 + whole * k, y0 + 62, f"{word} {t['and']} {rest}", at='end', size=15)
    return s


def spiral(s, x, y, w, h, times, n, colours):
    """Cut squares from a rectangle, n rounds, turning from left to top to right to bottom."""
    s.rect(x, y, w, h, SAND, INK, 2)
    for r in range(n):
        a = min(w, h)
        for _ in range(times):
            c = colours[r % len(colours)]
            if w > h:
                s.rect(x, y, a, a, c, INK, 1.4, opacity=.45)
                x, w = x + a, w - a
            else:
                s.rect(x, y, a, a, c, INK, 1.4, opacity=.45)
                y, h = y + a, h - a
    return x, y, w, h


def silver(t, num):
    s, h, x, y = Sheet(700, 310), 230, 60, 36
    w = h * (ROOT + 1)
    spiral(s, x, y, w, h, 2, 4, (BLUE, ORANGE, GREEN))
    s.text(x + h / 2, y + h / 2 + 6, '1', size=22, bold=True)
    s.text(x + 1.5 * h, y + h / 2 + 6, '2', size=22, bold=True)
    s.rect(x + 2 * h, y, w - 2 * h, h, 'none', ORANGE, 4)
    s.text(x + w / 2 - 40, y + h + 28, t['long'])
    s.text(x - 16, y + h / 2 + 6, t['short'])
    s.text(x + w, y - 12, t['again'], at='end')
    return s


def zigzag(t, num):
    s, x0, k, y0 = Sheet(700, 330), 130, 112, 170
    def y(v):  # the cube root of the distance, so that the small ones are seen
        e = v - ROOT
        return y0 - 150 * abs(e) ** (1 / 3) * (1 if e > 0 else -1)
    s.line(60, y0, 680, y0, ORANGE, 2.5)
    s.text(48, y0 + 6, t['here'], at='end', bold=True)
    pts = [(x0 + k * i, y(p / q)) for i, (p, q) in enumerate(WHEELS[:5])]
    s.curve(pts, GREY, 1.5)
    for i, ((x, yy), (p, q)) in enumerate(zip(pts, WHEELS[:5], strict=True)):
        low = i % 2 == 0
        s.dot(x, yy, BLUE if low else GREEN, 7)
        if i == 0:
            s.text(x + 18, yy - 2, f'{p}/{q}', at='start', bold=True)
        else:
            s.text(x, max(yy, y0) + 26 if low else min(yy, y0) - 14, f'{p}/{q}', bold=True)
    s.text(690, 250, t['little'], BLUE, 'end', bold=True)
    s.text(690, 100, t['much'], GREEN, 'end', bold=True)
    for i in range(5):
        s.text(x0 + k * i, 30, f"{t['floor']} {i}", size=15)
    return s


def glass(t, num):
    s, x0, w = Sheet(700, 320), 90, 520
    ends = [(0, 1), (1, 2), (2, 3)]
    for r, (i, j) in enumerate(ends):
        y = 60 + 104 * r
        (p, q), (p2, q2) = WHEELS[i], WHEELS[j]
        lo, hi = sorted((p / q, p2 / q2))
        def at(v, lo=lo, hi=hi):
            return x0 + (v - lo) / (hi - lo) * w
        s.line(x0 - 40, y, x0 + w + 40, y, INK, 2)
        s.rect(x0, y - 9, w, 18, BLUE, opacity=.14)
        for a, b in ((p, q), (p2, q2)):
            s.dot(at(a / b), y, BLUE if a / b < ROOT else GREEN, 7)
            s.text(at(a / b), y - 18, f'{a}/{b}', bold=True)
        s.dot(at(ROOT), y, ORANGE, 6)
        s.text(at(ROOT), y - 18, t['here'], bold=True)
        s.text(690, y + 28, f"{t['gap']} 1/{q * q2}", at='end', size=15)
        if r < 2:
            a, b = WHEELS[ends[r + 1][0]], WHEELS[ends[r + 1][1]]
            u, v = sorted((at(a[0] / a[1]), at(b[0] / b[1])))
            s.poly([(u, y), (v, y), (x0 + w, y + 104), (x0, y + 104)], GREY, None, 0, .13)
    return s


def gold(t, num):
    """The square on the golden number: half a strip away on the right, half a strip away below."""
    s, k, x, y = Sheet(700, 310), 150, 60, 24
    side, half = GOLD * k, k / 2
    s.rect(x, y, side, side, 'none', INK, 2)
    s.rect(x, y, side - half, side - half, BLUE, INK, 1.5, opacity=.45)
    s.rect(x + side - half, y, half, side - half, ORANGE, INK, 1.2, opacity=.35)
    s.rect(x, y + side - half, side - half, half, ORANGE, INK, 1.2, opacity=.35)
    s.rect(x + side - half, y + side - half, half, half, ORANGE, INK, 1.2, opacity=.8)
    s.text(x + (side - half) / 2, y + (side - half) / 2 + 6, t['rest'], bold=True)
    s.text(x + side - half / 2, y + (side - half) / 2 + 6, '1/2')
    s.text(x + (side - half) / 2, y + side - half / 2 + 6, '1/2')
    s.text(x + side - half / 2, y + side - half / 2 + 6, '1/4', bold=True)
    s.text(x + side / 2, y + side + 26, t['gold'])
    x1 = x + side + 40
    for n, line in enumerate(t['steps']):
        s.text(x1, y + 40 + 44 * n, line, at='start', bold=n == 3)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s



def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((tile, silver, zigzag, glass, gold, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
