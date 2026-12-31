"""The seven pictures of F1 8.3: the slips, the row of rests, the debt, the number line, the drawers, a square and the map."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CART, RESTS, SLIPS, STONES

STONE = '#cfc8b8'
TEXT = {
    'en': dict(
        who=['Alice', 'Oliver', 'the mason'], one='1 borrowed', carts='carts:', left='left over:', strip='the strip from 0 to 5', load='−6',
        goes='8 carts go to the bridge: 48 stones', back='1 stone comes back', debt='debt: 47', multiples='multiples of 6',
        drawer='remainder', group='3 · 3', piece=['9 stones', '6 stones', '6 stones', '4 = 3 + 1'], three='3', two='2', lone='1 left over: 25 = 3 · 8 + 1',
        boxes=['Rule 8', 'a smallest rest exists', 'No integer in the gap', 'no multiple of b between 0 and b', 'a = q · b + r with 0 ≤ r < b', 'one pair, and only one',
               'Rest 0', 'the same as "b divides a"', 'Below 0', 'pay in full loads, then go on', 'Drawers', 'even and odd, squares by 3'],
        titles=['Three rows of carts with six stones each: seven carts and five stones, six carts and eleven stones, eight carts with one borrowed stone',
                'The numbers 47, 41 and so on down to 5 and −1 with arrows of six. Below them an orange strip with the six places 0 to 5. Only the 5 falls into it',
                'A debt of 47 stones, eight carts of six stones that go to the bridge, and one stone that comes back',
                'Two number lines: from 42 it is five steps to 47, and from −48 it is one step to −47',
                'Six drawers with the integers from −12 to 17, sorted by the remainder on division by 6',
                'A square of 25 stones, cut into pieces of 9, 6, 6 and 4 stones',
                'A map: Rule 8 and the empty gap lead to the theorem, and from it come three facts']),
    'vi': dict(
        who=['Alice', 'Oliver', 'bác thợ đá'], one='1 viên mượn', carts='số xe:', left='còn lại:', strip='dải từ 0 đến 5', load='−6',
        goes='8 xe đi ra cầu: 48 viên', back='1 viên quay về', debt='nợ: 47', multiples='bội của 6',
        drawer='số dư', group='3 · 3', piece=['9 viên', '6 viên', '6 viên', '4 = 3 + 1'], three='3', two='2', lone='lẻ ra 1: 25 = 3 · 8 + 1',
        boxes=['Điều 8', 'có số viên còn lại nhỏ nhất', 'Khoảng trống', 'giữa 0 và b không có bội của b', 'a = q · b + r với 0 ≤ r < b', 'có một cặp, và chỉ một',
               'Số dư 0', 'cũng là "b chia hết a"', 'Số âm', 'trả vào từng xe đầy, rồi làm tiếp', 'Ngăn kéo', 'chẵn lẻ, số dư của bình phương'],
        titles=['Ba hàng xe, mỗi xe sáu viên: bảy xe và năm viên, sáu xe và mười một viên, tám xe có một viên đi mượn',
                'Các số 47, 41 và tiếp tục xuống đến 5 và −1, mỗi mũi tên bớt sáu. Bên dưới là dải màu cam có sáu ô từ 0 đến 5. Chỉ số 5 rơi vào dải',
                'Món nợ 47 viên, tám xe chở sáu viên đi ra cầu, và một viên quay về',
                'Hai trục số: từ 42 đến 47 là năm bước, từ −48 đến −47 là một bước',
                'Sáu ngăn kéo với các số nguyên từ −12 đến 17, xếp theo số dư khi chia cho 6',
                'Hình vuông 25 viên đá cắt thành các mảnh 9, 6, 6 và 4 viên',
                'Sơ đồ: Điều 8 và khoảng trống dẫn đến định lý, từ định lý ra ba điều']),
}


def cart(s, x, y, n=6, borrowed=False, u=11):
    """A small cart with six places for stones."""
    for k in range(CART):
        i, j = k % 3, k // 3
        if k < n or borrowed:
            guest = borrowed and k >= n
            s.rect(x + 2 + i * (u + 2), y - (j + 1) * (u + 2), u, u, '#fff' if guest else STONE, ORANGE if guest else INK, 1.8 if guest else 1, r=1)
    s.line(x - 1, y + 2, x + 3 * (u + 2) + 3, y + 2, '#8a6b45', 4)
    for i in (9, 31):
        s.add(f'<circle cx="{x + i}" cy="{y + 9}" r="5" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')


def slips(t, num):
    s = Sheet(700, 300)
    for i, (q, r) in enumerate(SLIPS):
        y = 70 + i * 92
        s.text(14, y - 4, t['who'][i], at='start', bold=True)
        full = min(q, 7)
        for k in range(full):
            cart(s, 112 + k * 54, y)
        x = 112 + full * 54
        if r < 0:
            cart(s, x, y, CART + r, True)
            s.text(x + 48, y - 6, t['one'], at='start', size=15)
        else:
            for k in range(r):
                s.rect(x + 8 + (k % 6) * 14, y - 5 - (k // 6) * 14, 12, 12, ORANGE, INK, 1, r=1, opacity=.6)
            s.text(x + 104, y + 3, num(r), at='start', bold=True, size=18)
    return s


def row(t, num):
    s, w = Sheet(700, 250), 66
    x0 = 700 - 6 - len(RESTS) * w
    s.text(8, 30, t['carts'], at='start', size=15)
    s.text(8, 78, t['left'], at='start', size=15)
    s.line(8, 42, 692, 42, PALE, 1)
    for i, r in enumerate(RESTS):
        x = x0 + (i + .5) * w
        s.text(x, 30, i)
        s.cell(x - 21, 52, 42, 42, num(r), BLUE if r >= 0 else GREY, .22, bold=i == 7)
        if i:
            s.arrow(x - w + 23, 73, x - 23, 73, INK, 2, head=8)
            s.text(x - w / 2, 114, t['load'], size=14)
    u, at = 50, x0 + 7.5 * w
    left = at - 5.5 * u
    s.rect(left - 5, 181, 6 * u + 10, 54, ORANGE, ORANGE, 2, r=6, opacity=.3)
    for v in range(CART):
        s.rect(left + v * u, 186, u, 44, ORANGE if v == 5 else '#fff', INK, 1.2, opacity=.55 if v == 5 else 1)
        s.text(left + v * u + u / 2, 214, v, bold=v == 5, size=18)
    s.arrow(at, 98, at, 176, ORANGE, 3)
    s.text(left - 16, 214, t['strip'], at='end', bold=True)
    return s


def debt(t, num):
    s = Sheet(700, 250)
    s.rect(14, 60, 110, 70, '#fff', INK, r=6)
    s.text(69, 101, t['debt'], bold=True)
    for k in range(8):
        cart(s, 206 + k * 58, 96)
    s.arrow(206, 126, 676, 126, BLUE, 3)
    s.text(440, 46, t['goes'], bold=True)
    s.rect(640, 180, 22, 22, ORANGE, INK, r=2, opacity=.6)
    s.arrow(626, 191, 206, 191, ORANGE, 3)
    s.text(416, 222, t['back'], bold=True)
    return s


def lines(t, num):
    s, w = Sheet(700, 290), 70
    for y, start, value in ((100, 41, STONES), (230, -49, -STONES)):
        s.arrow(40, y, 676, y, GREY, 2)
        for i in range(8 + 1):
            v = start + i
            x = 70 + i * w
            big = v % CART == 0
            s.line(x, y - (12 if big else 6), x, y + (12 if big else 6), BLUE if big else GREY, 4 if big else 2)
            s.text(x, y + 32, num(v), bold=big or v == value, size=17 if big or v == value else 15)
        low = value - value % CART
        a, b = 70 + (low - start) * w, 70 + (value - start) * w
        s.arrow(a, y - 28, b, y - 28, ORANGE, 3)
        s.text((a + b) / 2, y - 40, num(value - low), bold=True, size=18)
        s.dot(b, y, ORANGE, 8)
    s.rect(500, 18, 6, 24, BLUE)
    s.text(516, 36, t['multiples'], at='start', size=15)
    return s


def drawers(t, num):
    s, w = Sheet(700, 290), 112
    for r in range(CART):
        x = 14 + r * w
        s.rect(x, 38, w - 8, 240, SAND, INK, r=6)
        s.text(x + (w - 8) / 2, 28, f"{t['drawer']} {r}", size=15, bold=True)
        for y in (56, 264):
            s.text(x + (w - 8) / 2, y, '...', size=18, bold=True)
        for k in range(-2, 3):
            s.text(x + (w - 8) / 2, 90 + (k + 2) * 37, num(k * CART + r), size=18)
    return s


def square(t, num):
    s, u, x0, y0 = Sheet(700, 330), 46, 90, 60
    for i in range(5):
        for j in range(5):
            corner = i > 2 and j > 2
            last = i == 4 and j == 4
            s.rect(x0 + j * u + (8 if j > 2 else 0), y0 + i * u + (8 if i > 2 else 0), u - 4, u - 4, ORANGE if last else STONE if i < 3 and j < 3 else BLUE,
                   INK, 1.2, r=3, opacity=.75 if last else .45 if corner else 1 if i < 3 and j < 3 else .22)
    s.size(x0, 44, x0 + 3 * u - 4, 44)
    s.text(x0 + 1.5 * u, 32, t['three'], bold=True)
    s.size(x0 + 3 * u + 8, 44, x0 + 5 * u + 4, 44)
    s.text(x0 + 4 * u + 6, 32, t['two'], bold=True)
    s.size(66, y0, 66, y0 + 3 * u - 4)
    s.text(50, y0 + 1.5 * u + 4, t['three'], bold=True)
    s.size(66, y0 + 3 * u + 8, 66, y0 + 5 * u + 4)
    s.text(50, y0 + 4 * u + 12, t['two'], bold=True)
    for k, (colour, opacity, words, note) in enumerate(((STONE, 1, t['piece'][0], '3 · 3'), (BLUE, .22, t['piece'][1], '3 · 2'), (BLUE, .22, t['piece'][2], '3 · 2'),
                                                        (BLUE, .45, t['piece'][3], ''))):
        y = 78 + k * 48
        s.rect(390, y, 26, 26, colour, INK, 1.2, r=3, opacity=opacity)
        s.text(430, y + 19, words + (f' = {note}' if note else ''), at='start', size=17)
    s.rect(390, 270, 26, 26, ORANGE, INK, 1.2, r=3, opacity=.75)
    s.text(430, 289, t['lone'], at='start', size=17, bold=True)
    return s


def lies_on(t, num):
    s, b = Sheet(700, 350), t['boxes']

    def box(x, y, w, k, fill='#fff'):
        s.rect(x, y, w, 66, fill, INK, r=9)
        s.text(x + w / 2, y + 28, b[2 * k], bold=True)
        s.text(x + w / 2, y + 51, b[2 * k + 1], size=14)

    box(60, 12, 250, 0, SAND)
    box(390, 12, 250, 1, SAND)
    box(200, 138, 300, 2, '#fbe3cf')
    box(10, 268, 220, 3)
    box(240, 268, 220, 4)
    box(470, 268, 220, 5)
    for x1, y1, x2, y2 in ((200, 82, 290, 134), (500, 82, 410, 134), (270, 208, 140, 264), (350, 208, 350, 264), (430, 208, 560, 264)):
        s.arrow(x1, y1, x2, y2, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((slips, row, debt, lines, drawers, square, lies_on), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
