"""The seven pictures of T1 9.6."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HELPERS, NINE, YEARS

TEXT = {
    'en': dict(
        barn='barn: 729 places', free='one place free', first='first pile', second='second pile', leaves='remainder of the sum by 9',
        settled='settled by {}', open='needs its own proof', years={4: 'the margin, and n = 4', 3: 'Euler, n = 3', 5: 'n = 5', 7: 'Lamé, n = 7', 'p': 'Kummer, many primes', 'all': 'Wiles, all n'},
        chain=[('An answer', 'a, b, c with the exponent p'), ('Its curve', 'written with a, b, c'), ('Not in the catalogue', 'Frey, Ribet'), ('In the catalogue', 'Wiles, Taylor')],
        clash='both at once: impossible', so='so there is no answer',
        road=[('A full barn?', 'sometimes only one box off'), ('All exponents', '3, 4, 5, 6, 7, ...'), ('4 and odd primes', 'the others follow'),
              ('New numbers', 'one splitting, repaired'), ('A curve', 'that cannot exist'), ('Other exponents', 'proof announced, Dec. 2026')],
        titles=['Two cubic piles with 216 and 512 boxes and a cubic barn with one free place in which Oliver sits',
                'Three cubes with the edges 3, 4 and 5, and a cube with the edge 6',
                'The exponents from 3 to 20 in cells, coloured by the exponent 3, 4, 5 or 7 that settles them',
                'An addition table for the remainders 0, 1 and 8 of cubes divided by 9; two cells are crossed',
                'A time line from 1637 to 1995 with six marks', 'A diagram: an answer, its curve, and two statements that exclude each other',
                'The road: a full barn, all exponents, 4 and odd primes, new numbers, a curve, other exponents']),
    'vi': dict(
        barn='nhà kho: 729 chỗ', free='trống một chỗ', first='chồng thứ nhất', second='chồng thứ hai', leaves='số dư của tổng khi chia cho 9',
        settled='theo số {}', open='cần chứng minh riêng', years={4: 'lề sách, và n = 4', 3: 'Euler, n = 3', 5: 'n = 5', 7: 'Lamé, n = 7', 'p': 'Kummer, nhiều số nguyên tố', 'all': 'Wiles, mọi n'},
        chain=[('Một nghiệm', 'a, b, c với số mũ p'), ('Đường cong của nó', 'viết từ a, b, c'), ('Ngoài danh mục', 'Frey, Ribet'), ('Có tên trong danh mục', 'Wiles, Taylor')],
        clash='cả hai cùng lúc: không thể', so='vậy không có nghiệm',
        road=[('Kho đầy chăng?', 'có khi chỉ lệch một thùng'), ('Mọi số mũ', '3, 4, 5, 6, 7, ...'), ('4 và nguyên tố lẻ', 'các số khác theo sau'),
              ('Số mới', 'chữa lại cách phân tích'), ('Một đường cong', 'không thể tồn tại'), ('Số mũ khác nhau', 'công bố chứng minh, 12/2026')],
        titles=['Hai chồng lập phương gồm 216 và 512 thùng, và nhà kho lập phương còn một chỗ trống nơi Oliver ngồi',
                'Ba khối lập phương cạnh 3, 4, 5 và một khối lập phương cạnh 6',
                'Các số mũ từ 3 đến 20 trong từng ô, tô màu theo số 3, 4, 5 hoặc 7 giải quyết nó',
                'Bảng cộng các số dư 0, 1 và 8 của lập phương khi chia cho 9; hai ô bị gạch',
                'Trục thời gian từ 1637 đến 1995 với sáu mốc', 'Sơ đồ: một nghiệm, đường cong của nó, và hai khẳng định loại trừ nhau',
                'Con đường: kho đầy chăng, mọi số mũ, 4 và nguyên tố lẻ, số mới, một đường cong, số mũ khác nhau']),
}
WOOD = ('#ecdcb8', '#d9c08c', '#c4a66c')
RUST = ('#f6c5a2', '#eaa071', '#d07f4c')
SKY = ('#c5d6f2', '#9db8e4', '#7e9dd2')


def cube(s, x, y, n, u, colours=WOOD, corner=False):
    """A cube of n by n by n boxes; (x, y) is its lowest corner. With corner, the box at the front top corner is missing."""
    a, b = u * .866, u * .5

    def at(i, j, k):  # steps to the right, to the left, up
        return x + (i - j) * a, y - (i + j) * b - k * u
    top, right, left = colours
    for i in range(n):
        for k in range(n):
            if corner and i == 0 and k == n - 1:
                continue
            s.poly([at(i, 0, k), at(i + 1, 0, k), at(i + 1, 0, k + 1), at(i, 0, k + 1)], right, INK, .7)
            s.poly([at(0, i, k), at(0, i + 1, k), at(0, i + 1, k + 1), at(0, i, k + 1)], left, INK, .7)
        for j in range(n):
            if not (corner and i == j == 0):
                s.poly([at(i, j, n), at(i + 1, j, n), at(i + 1, j + 1, n), at(i, j + 1, n)], top, INK, .7)
    if corner:
        s.poly([at(0, 0, n - 1), at(1, 0, n - 1), at(1, 1, n - 1), at(0, 1, n - 1)], '#fff8e6', INK, .9)
        s.poly([at(1, 0, n - 1), at(1, 1, n - 1), at(1, 1, n), at(1, 0, n)], '#f1e4c4', INK, .9)
        s.poly([at(0, 1, n - 1), at(1, 1, n - 1), at(1, 1, n), at(0, 1, n)], '#e6d5ab', INK, .9)
    return at


def barn(t, num):
    s = Sheet(700, 330)
    cube(s, 86, 284, 6, 14, SKY)
    s.text(182, 230, '+', size=24, bold=True)
    cube(s, 300, 284, 8, 14, RUST)
    s.arrow(410, 226, 450, 226, INK, 3)
    at = cube(s, 572, 284, 9, 14, corner=True)
    x, y = at(.5, .5, 8)
    s.add(kit.person('oliver', round(x, 1), round(y + 2, 1), .19))
    s.line(x + 7, y - 16, 640, 28, INK, 1.2)
    s.text(692, 20, t['free'], at='end', bold=True)
    s.text(86, 314, '6 · 6 · 6 = 216')
    s.text(300, 314, '8 · 8 · 8 = 512')
    s.text(572, 314, t['barn'], bold=True)
    return s


def three(t, num):
    s = Sheet(700, 226)
    for x, n, colours in ((70, 3, SKY), (208, 4, RUST), (372, 5, WOOD), (588, 6, SAND)):
        cube(s, x, 180, n, 14 if n < 7 else 12, colours if n < 6 else (SAND, '#ddd5c0', '#c9bfa4'))
        s.text(x, 210, f'{n}³ = {n ** 3}', bold=True)
    for x, sign in ((138, '+'), (288, '+'), (482, '=')):
        s.text(x, 152, sign, size=24, bold=True)
    return s


def exponents(t, num):
    s = Sheet(700, 208)
    look = {3: (BLUE, .3), 4: (ORANGE, .4), 5: ('#4d7c5a', .35), 7: (GREY, .35)}
    w, h = 74, 52
    for i, (n, by) in enumerate(HELPERS.items()):
        x, y = 18 + i % 9 * w, 12 + i // 9 * (h + 8)
        fill, dark = look.get(by, ('#fff', 1))
        s.rect(x, y, w - 6, h, fill, None, opacity=dark, r=4)
        s.rect(x, y, w - 6, h, 'none', INK if n == by else PALE, 3 if n == by and by in look else 1.5, r=4)
        s.text(x + w / 2 - 3, y + 25, n, size=20, bold=n == by)
        s.text(x + w / 2 - 3, y + 44, f'{n // by} · {by}' if n != by else '', size=14)
    x = 18
    for by, (fill, dark) in look.items():
        s.rect(x, 152, 26, 20, fill, INK, 1, opacity=dark, r=3)
        s.text(x + 34, 168, t['settled'].format(by), at='start', size=15)
        x += 134
    s.rect(18, 180, 26, 20, '#fff', GREY, 1.5, r=3)
    s.text(52, 196, t['open'], at='start', size=15)
    return s


def nine(t, num):
    s = Sheet(700, 236)
    x0, y0, w, h = 262, 60, 92, 46
    s.text(x0 + 1.5 * w, 20, t['second'], bold=True)
    s.text(x0 - 60, y0 + 1.5 * h + 5, t['first'], at='end', bold=True)
    for r, a in enumerate((0, 1, 8)):
        s.text(x0 - 26, y0 + r * h + 28, a, size=18, bold=True)
        s.text(x0 + r * w + w / 2 - 2, 48, a, size=18, bold=True)
        for c, b in enumerate((0, 1, 8)):
            v = NINE[a, b]
            good = v in (0, 1, 8)
            x, y = x0 + c * w, y0 + r * h
            s.cell(x, y, w - 4, h - 4, '', BLUE if good else ORANGE, .2 if good else .4)
            s.text(x + w / 2 - 2, y + 27, v, size=18, bold=good)
            if not good:
                s.line(x + 6, y + 5, x + w - 10, y + h - 9, INK, 1.8)
                s.line(x + 6, y + h - 9, x + w - 10, y + 5, INK, 1.8)
    s.text(x0 + 1.5 * w, y0 + 3 * h + 26, t['leaves'], size=15)
    return s


def years(t, num):
    s = Sheet(700, 214)
    x0, w, y = 46, 604, 112

    def at(year):
        return x0 + (year - 1637) * w / 358
    s.line(x0, y, x0 + w, y, INK, 3)
    for c in (1700, 1800, 1900):
        s.line(at(c), y - 7, at(c), y + 7, GREY, 1.5)
        s.text(at(c), y + 24, c, size=14, colour=GREY)
    place = {1637: (-1, 34, 'start'), 1770: (-1, 34, 'middle'), 1825: (1, 50, 'end'), 1839: (-1, 34, 'middle'), 1850: (1, 50, 'start'), 1995: (-1, 34, 'end')}
    for year, who in YEARS:
        side, far, how = place[year]
        x = at(year)
        s.line(x, y, x, y + side * (far - 6), GREY, 1.2)
        s.dot(x, y, ORANGE, 7)
        dx = {'start': -8, 'end': 8, 'middle': 0}[how]
        ty = y - far - 18 if side < 0 else y + far + 10
        s.text(x + dx, ty, year, at=how, bold=True)
        s.text(x + dx, ty + 19, t['years'][who], at=how, size=15)
    return s


def chain(t, num):
    s = Sheet(700, 262)

    def box(x, y, w, k, fill, dark):
        s.rect(x, y, w, 62, fill, INK, 1.5, r=8, opacity=1)
        s.rect(x, y, w, 62, dark, None, r=8, opacity=.22)
        s.text(x + w / 2, y + 27, t['chain'][k][0], bold=True)
        s.text(x + w / 2, y + 48, t['chain'][k][1], size=15)
    box(14, 90, 196, 0, '#fff', GREY)
    s.arrow(214, 121, 246, 121, INK, 3)
    box(250, 90, 184, 1, '#fff', GREY)
    s.arrow(438, 108, 476, 60, INK, 3)
    s.arrow(438, 134, 476, 182, INK, 3)
    box(480, 20, 206, 2, '#fff', ORANGE)
    box(480, 160, 206, 3, '#fff', BLUE)
    s.line(583, 88, 583, 106, INK, 2)
    s.line(583, 136, 583, 154, INK, 2)
    s.text(583, 126, t['clash'], bold=True, size=15)
    s.path('M476 238H112V160', stroke=INK, width=2)
    s.arrow(112, 176, 112, 158, INK, 2.5)
    s.text(294, 230, t['so'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((barn, three, exponents, nine, years, chain, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
