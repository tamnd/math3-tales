"""The eight pictures of T1 6.5: four floors, Euler’s identity, chairs, halves, stairs and locked boxes."""
import kit
from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import WAY67, guests, largest_first, tiles

GREEN, LILAC = '#398d76', '#9670b5'
FOUR = [BLUE, ORANGE, GREEN, LILAC]
GRANDMOTHER = ('clara', dict(coat='#7a4a72', hair='#e9e6de'))
TEXT = {
    'en': dict(
        who=['dancers', 'band', 'cake', 'Grandmother'], greedy='the largest floor first: five floors', good='four floors', row='side',
        x='x', y='y', meet='two guests meet', half='half', total=['9 + 1 + 4 + 0 = 14', '4 + 1 + 1 + 1 = 7'],
        steps=['half', 'smaller r', 'smaller r', 'half'], box='the locked number', sides='four locked sides', check='The boxes fit together, so n is not negative.',
        road=[('Four floors', 'one may be empty'), ("Euler's identity", 'primes are enough'), ('Guests and chairs', 'some multiple of p'),
              ('Even m', 'halve it'), ('Odd m', 'smaller r, not 0'), ('Down to 1', 'p is laid')],
        titles=['Four floors with 4, 1, 1 and 1 tiles for the dancers, the band, a cake and Grandmother',
                'Twenty-three tiles, first as 16, 4, 1, 1 and 1, then as 9, 9, 4 and 1',
                'A table with four rows of four products each: the new sides in Euler’s identity with their signs',
                'Seven chairs from 0 to 6. The blue guests 0, 1, 2, 3 sit on 0, 1, 4, 2 and the orange ones on 6, 5, 2, 4. Two guests meet on chair 2 and two on chair 4',
                'Floors with the sides 3 and 1 become floors with the sides 2 and 1. The sides 2 and 0 become 1 and 1',
                'Stairs that go down from 18 to 9, 5, 2 and 1, with the four sides below each step',
                'A large locked box with n and four small locked boxes with the sides a, b, c and d',
                'Six steps: four floors, Euler’s identity, guests and chairs, even m, odd m, down to 1']),
    'vi': dict(
        who=['người nhảy', 'ban nhạc', 'cái bánh', 'Bà'], greedy='sàn lớn nhất trước: năm sàn', good='bốn sàn', row='cạnh',
        x='x', y='y', meet='hai khách gặp nhau', half='chia đôi', total=['9 + 1 + 4 + 0 = 14', '4 + 1 + 1 + 1 = 7'],
        steps=['chia đôi', 'r nhỏ hơn', 'r nhỏ hơn', 'chia đôi'], box='con số đã khóa', sides='bốn cạnh đã khóa', check='Các hộp khớp với nhau, nên n không âm.',
        road=[('Bốn sàn', 'có thể để trống'), ('Hằng đẳng thức Euler', 'chỉ cần số nguyên tố'), ('Khách và ghế', 'một bội của p'),
              ('Số m chẵn', 'chia đôi'), ('Số m lẻ', 'r nhỏ hơn, khác 0'), ('Xuống đến 1', 'lát được p')],
        titles=['Bốn sàn có 4, 1, 1 và 1 viên cho người nhảy, ban nhạc, cái bánh và Bà',
                'Hai mươi ba viên gạch, trước tiên là 16, 4, 1, 1 và 1, sau đó là 9, 9, 4 và 1',
                'Bảng bốn hàng, mỗi hàng bốn tích: các cạnh mới trong hằng đẳng thức Euler cùng với dấu',
                'Bảy chiếc ghế từ 0 đến 6. Khách màu xanh 0, 1, 2, 3 ngồi ở 0, 1, 4, 2, khách màu cam ngồi ở 6, 5, 2, 4. Ghế 2 và ghế 4 đều có hai khách',
                'Các sàn cạnh 3 và 1 thành các sàn cạnh 2 và 1. Các cạnh 2 và 0 thành 1 và 1',
                'Cầu thang đi xuống từ 18 đến 9, 5, 2 và 1, dưới mỗi bậc là bốn cạnh',
                'Một hộp lớn đã khóa chứa n và bốn hộp nhỏ đã khóa chứa các cạnh a, b, c và d',
                'Sáu bước: bốn sàn, hằng đẳng thức Euler, khách và ghế, số m chẵn, số m lẻ, xuống đến 1']),
}


def floor(s, x, bottom, side, k, colour):
    """A square floor whose lower edge is at the line bottom."""
    for i in range(side):
        for j in range(side):
            s.rect(x + i * k, bottom - (j + 1) * k, k - 2, k - 2, colour, colour, 1, 2, .38)


def village(t, num):
    s, k = Sheet(700, 250), 50
    for x, side, colour, who in zip((60, 235, 375, 530), (2, 1, 1, 1), FOUR, t['who'], strict=True):
        floor(s, x, 200, side, k, colour)
        s.text(x + side * k / 2 - 1, 228, who)
    s.add(kit.person('oliver', 95, 175, .78, 1), kit.person('alice', 128, 175, .78, -1))
    s.path('M252 178q-9 -26 6 -30q-7 -16 3 -18q10 2 3 18q15 4 6 30z', ORANGE, INK, 1.5)
    s.line(261, 130, 261, 96, INK, 3)
    s.path('M383 184v-20q16 -8 32 0v20z', '#fff', INK, 1.5)
    s.path('M383 168q8 9 16 0q8 9 16 0', stroke=GREEN, width=2.5)
    s.line(399, 160, 399, 147, INK, 2.5)
    s.dot(399, 143, ORANGE, 3.5)
    s.path('M574 128v68M548 196v-24h26', stroke=INK, width=3.5)
    s.add(kit.person(GRANDMOTHER, 556, 178, .82, -1))
    return s


def twenty_three(t, num):
    s, k = Sheet(700, 270), 24
    for x0, sides, words, colours in ((40, largest_first(23), t['greedy'], [*FOUR, INK]), (400, [3, 3, 2, 1], t['good'], FOUR)):
        x = x0
        for side, colour in zip(sides, colours, strict=True):
            floor(s, x, 160, side, k, colour)
            s.text(x + side * k / 2 - 1, 186, side * side, bold=True)
            x += side * k + 14
        s.text(x0, 226, words, at='start')
    return s


ROWS = [['aw', 'bx', 'cy', 'dz'], ['ax', '−bw', 'cz', '−dy'], ['ay', '−bz', '−cw', 'dx'], ['az', 'by', '−cx', '−dw']]


def euler_table(t, num):
    s = Sheet(700, 250)
    for i, row in enumerate(ROWS):
        y = 20 + i * 54
        s.text(150, y + 28, f"{t['row']} {i + 1}", at='end', bold=True)
        for j, words in enumerate(row):
            minus = words.startswith('−')
            s.cell(172 + j * 104, y, 96, 46, words if minus else '+' + words, ORANGE if minus else BLUE, .32 if minus else .16, bold=True)
    return s


def seven_chairs(t, num):
    s = Sheet(700, 260)
    xs, ys = guests(7)
    for c in range(7):
        x = 60 + c * 90
        s.path(f'M{x - 28} 196v-34h56v34M{x - 28} 162v-46', stroke=INK, width=3)
        s.text(x, 226, c, bold=True)
        sit = [(BLUE, 'x', xs.index(c))] if c in xs else []
        sit += [(ORANGE, 'y', ys.index(c))] if c in ys else []
        for n, (colour, letter, v) in enumerate(sit):
            y = 136 - n * 50
            s.add(f'<circle cx="{x + 2}" cy="{y}" r="23" fill="{colour}" fill-opacity=".3" stroke="{colour}" stroke-width="2"/>')
            s.text(x + 2, y + 5, f'{letter} = {v}', size=14, bold=True)
    for c in (2, 4):
        s.text(62 + c * 90, 44, t['meet'], bold=True, size=15)
    return s


def halves(t, num):
    s, k = Sheet(700, 260), 34
    for x, side, colour in ((30, 3, BLUE), (144, 1, ORANGE), (212, 2, GREEN)):
        floor(s, x, 160, side, k, colour)
        s.text(x + side * k / 2 - 1, 188, side, bold=True)
    s.rect(296, 156, 32, 3, LILAC, r=1)
    s.text(312, 188, 0, bold=True)
    for x, side, colour in ((440, 2, BLUE), (520, 1, ORANGE), (588, 1, GREEN), (634, 1, LILAC)):
        floor(s, x, 160, side, k, colour)
        s.text(x + side * k / 2 - 1, 188, side, bold=True)
    s.arrow(348, 130, 422, 130, INK, 2.5)
    s.text(385, 114, t['half'])
    s.text(180, 226, t['total'][0], bold=True)
    s.text(554, 226, t['total'][1], bold=True)
    return s


def stairs(t, num):
    s = Sheet(700, 330)
    for i, sides in enumerate(WAY67):
        x, y = 22 + i * 132, 60 + i * 42
        s.rect(x, y, 128, 262 - y, BLUE if i < 4 else ORANGE, r=3, opacity=.2 if i < 4 else .5)
        m = tiles(sides) // 67
        s.text(x + 64, y + 28, f'{m} · 67', size=18, bold=True)
        s.text(x + 64, 288, ', '.join(map(str, sides)), size=15)
        if i < 4:
            s.path(f'M{x + 84} {y - 7}q46 -26 78 28', stroke=INK, width=2)
            s.arrow(x + 160, y + 17, x + 163, y + 27, INK, 2)
            s.text(x + 126, y - 24, t['steps'][i], size=15)
    return s


def lock(s, x, y, w, h, words, colour):
    s.rect(x, y, w, h, colour, INK, 2, 6, .28)
    s.path(f'M{x + w / 2 - 9} {y}v-9a9 9 0 0 1 18 0v9', stroke=INK, width=3.5)
    s.text(x + w / 2, y + h / 2 + 7, words, size=20, bold=True)


def boxes(t, num):
    s = Sheet(700, 230)
    lock(s, 40, 50, 120, 90, 'n', SAND)
    s.text(100, 170, t['box'])
    s.text(198, 104, '=', size=26, bold=True)
    for i, letter in enumerate('abcd'):
        x = 236 + i * 114
        lock(s, x, 66, 68, 60, letter, FOUR[i])
        s.text(x + 76, 74, 2, size=17, bold=True)
        if i < 3:
            s.text(x + 97, 103, '+', size=24, bold=True)
    s.text(446, 170, t['sides'])
    s.text(350, 212, t['check'], bold=True)
    return s


def map_of_steps(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (village, twenty_three, euler_table, seven_chairs, halves, stairs, boxes, map_of_steps)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
