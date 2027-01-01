"""The seven pictures of A2 12.7, drawn from the bags, the rows of rolls and the two parts of a table in sums.py."""
from itertools import product
from random import Random

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import M, bags, parts, row, sheets, split

COPPER, GREEN, RED = '#d98a5b', '#398d76', '#b5482e'
PORTER = ('edmund', dict(coat='#5f7565', hair='#8c8c8c'))
TEXT = {
    'en': dict(
        kinds=['plain', 'salt', 'sesame'], first='first roll', second='second roll', bags='bags', parcels='parcels', rolls='rolls or edges',
        sym='symmetric', alt='alternating', two='two places: 9', three='three places: 27', sheets='sheets', box='box', rest='neither',
        road=[('Two rolls', 'salt, sesame = sesame, salt'), ('Nine pairs', '9 = 6 + 3'), ('Rolls and papers', '5 places, choose 3: 10'),
              ('The diagonal', 'q gives b back'), ('Halve the table', 'symmetric + alternating'), ('Three places', '27 = 10 + 1 + 16')],
        titles=['Alice, Oliver and the porter at the breakfast table with a torn paper bag and two rolls, and Euclid beside it',
                'A table of nine pairs of rolls: the three pairs above the diagonal and the diagonal itself are orange, the three below are blue',
                'The ten bags with three rolls, each drawn as a row of three rolls and two pieces of paper',
                'Bars for the kinds of bags, 1, 3, 6, 10, 15, 21, and for the kinds of parcels, 1, 3, 3, 1, 0, 0',
                'The table 1 2 over 0 3 is the sum of 1 1 over 1 3 and 0 1 over minus 1 0',
                'Nine squares made of 6 and 3, and twenty-seven squares made of 10, 1 and 16',
                'Six steps: two rolls, nine pairs, rolls and papers, the diagonal, halving the table, three places']),
    'vi': dict(
        kinds=['trơn', 'muối', 'mè'], first='chiếc thứ nhất', second='chiếc thứ hai', bags='túi', parcels='kiện', rolls='số bánh hoặc số cạnh',
        sym='đối xứng', alt='thay phiên', two='hai chỗ: 9', three='ba chỗ: 27', sheets='tấm', box='hộp', rest='không loại nào',
        road=[('Hai chiếc bánh', 'muối, mè = mè, muối'), ('Chín cặp', '9 = 6 + 3'), ('Bánh và vách giấy', '5 chỗ, chọn 3: 10'),
              ('Đường chéo', 'q trả lại b'), ('Chia đôi cái bảng', 'đối xứng + thay phiên'), ('Ba chỗ', '27 = 10 + 1 + 16')],
        titles=['Alice, Oliver và bác gác kho bên bàn ăn sáng có chiếc túi giấy rách và hai chiếc bánh, Euclid ở bên cạnh',
                'Bảng chín cặp bánh: ba cặp phía trên đường chéo và đường chéo có màu cam, ba cặp phía dưới màu xanh',
                'Mười loại túi đựng ba chiếc bánh, mỗi túi vẽ thành một hàng ba chiếc bánh và hai tờ giấy',
                'Các cột cho số loại túi 1, 3, 6, 10, 15, 21 và số loại kiện 1, 3, 3, 1, 0, 0',
                'Bảng có hai hàng 1 2 và 0 3 là tổng của bảng 1 1, 1 3 và bảng 0 1, trừ 1 0',
                'Chín ô gồm 6 và 3, và hai mươi bảy ô gồm 10, 1 và 16',
                'Sáu bước: hai chiếc bánh, chín cặp, bánh và vách giấy, đường chéo, chia đôi cái bảng, ba chỗ']),
}


def roll(s, x, y, kind, r=14):
    """A round roll from above: 1 plain, 2 with grains of salt, 3 with sesame."""
    s.dot(x, y, INK, r + 1.5)
    s.dot(x, y, '#dca25c', r)
    if kind == 1:
        s.path(f'M{x - r * .55:.1f} {y + 1:.1f}Q{x:.1f} {y - r * .5:.1f} {x + r * .55:.1f} {y + 1:.1f}', stroke='#9c6a2f', width=2)
    spots = Random(3)
    for k in range(0 if kind == 1 else 9):
        a, b = (-.55 + .55 * (k % 3) + spots.uniform(-.1, .1)) * r, (-.5 + .5 * (k // 3) + spots.uniform(-.1, .1)) * r
        if kind == 2:
            s.rect(x + a - 1.8, y + b - 1.8, 3.6, 3.6, '#fff', 'none', 0, 0)
        else:
            s.line(x + a - 1.6, y + b - 1, x + a + 1.6, y + b + 1, '#5b3c1a', 2.6)


def breakfast(t, num):
    s = Sheet(700, 290)
    s.line(20, 268, 680, 268, SAND, 3)
    s.add(kit.person('alice', 130, 266, 1.35, 1))
    s.add(kit.person('oliver', 250, 266, 1.35, 1))
    s.add(kit.person(PORTER, 590, 266, 1.4, -1))
    s.rect(150, 190, 390, 12, '#b98a52', INK, 1.5, 3)
    for x in (170, 512):
        s.rect(x, 202, 12, 66, '#b98a52', INK, 1.5, 0)
    s.path('M312 190 L306 122 L318 130 L330 118 L342 130 L356 120 L366 128 L362 158 L378 168 L366 176 L372 190 Z', '#d9bd8f', INK, 1.8)
    s.path('M362 158 L346 164 L366 176', stroke=INK, width=1.5)
    roll(s, 408, 175, 2)
    roll(s, 448, 175, 3)
    s.text(428, 145, '?', size=24, bold=True)
    s.add(kit.cat(440, 266, 1.1, look=1))
    return s


def table(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 250, 66, 110, 76
    s.text(x0 + 1.5 * w, 20, t['second'], size=16, bold=True)
    s.text(x0 - 118, y0 + 1.5 * h + 6, t['first'], size=16, bold=True, at='end')
    for i, j in product(range(3), repeat=2):
        fill = COPPER if i == j else ORANGE if i < j else BLUE
        x, y = x0 + w * j, y0 + h * i
        s.rect(x, y, w, h, fill, INK, 1.5, 0, .55 if i == j else .4)
        if i == j:
            s.line(x, y, x + w, y + h, INK, 2, '7 6')
        roll(s, x + w / 2 - 20, y + h / 2, i + 1)
        roll(s, x + w / 2 + 20, y + h / 2, j + 1)
    for i, word in enumerate(t['kinds']):
        s.text(x0 + w * (i + .5), 52, word, size=16)
        s.text(x0 - 14, y0 + h * (i + .5) + 6, word, size=16, at='end')
    return s


def rows(t, num):
    s = Sheet(700, 330)
    for k, bag in enumerate(bags(3, 3)):
        x, y = 40 + 330 * (k // 5), 20 + 60 * (k % 5)
        s.rect(x, y, 186, 46, '#fbf4df', SAND, 1.5, 6)
        kind, signs = 1, row(bag, 3)
        for n, c in enumerate(signs):
            cx = x + 21 + 36 * n
            if c == 'o':
                roll(s, cx, y + 23, kind, 13)
            else:
                s.rect(cx - 2.5, y + 5, 5, 36, '#fff', INK, 1.5, 0)
                kind += 1
        power = ''.join(f"{'xyz'[i - 1]}{'' if bag.count(i) == 1 else '²' if bag.count(i) == 2 else '³'}" for i in (1, 2, 3) if i in bag)
        s.text(x + 210, y + 30, power, size=19, italic=True, at='start')
    return s


def bars(t, num):
    s = Sheet(700, 330)
    base, unit = 272, 11
    s.line(50, base, 660, base, INK, 2)
    for k in range(6):
        x = 84 + 98 * k
        for dx, n, c in ((0, len(bags(3, k)), ORANGE), (36, len(sheets(3, k)), BLUE)):
            if n:
                s.rect(x + dx, base - unit * n, 32, unit * n, c, INK, 1.2, 0, .8)
            s.text(x + dx + 16, base - unit * n - 8, str(n), size=16, bold=True, colour=c if n else GREY)
        s.text(x + 34, base + 22, str(k), size=16)
    s.text(355, base + 46, t['rolls'], size=16)
    for j, (w, c) in enumerate(((t['bags'], ORANGE), (t['parcels'], BLUE))):
        s.rect(80, 40 + 28 * j, 18, 18, c, INK, 1.2, 0, .8)
        s.text(108, 55 + 28 * j, w, size=16, at='start')
    return s


def halves(t, num):
    s = Sheet(700, 210)
    even, odd = split(M)
    w = 58
    for k, (m, name, c) in enumerate(((M, 'M', '#fbf4df'), (even, t['sym'], ORANGE), (odd, t['alt'], BLUE))):
        x = 60 + 232 * k
        for i, j in product(range(2), repeat=2):
            s.rect(x + w * j, 30 + w * i, w, w, c, INK, 1.5, 0, 1 if k == 0 else .22 if i == j else .55)
            s.text(x + w * (j + .5), 30 + w * (i + .5) + 8, num(m[i][j]), size=22, bold=True)
        s.text(x + w, 180, name, size=17, bold=True)
        if k:
            s.text(x - 58, 97, '=+'[k - 1], size=28, bold=True)
    return s


def places(t, num):
    s = Sheet(700, 270)
    w = 38
    for x0, wide, sizes, names, title in ((50, 3, parts(3, 2)[:2], (t['bags'], t['sheets']), t['two']),
                                          (300, 9, parts(3, 3), (t['bags'], t['box'], t['rest']), t['three'])):
        colours = [c for n, c in zip(sizes, (ORANGE, BLUE, '#efe8d6'), strict=False) for _ in range(n)]
        s.text(x0 + w * wide / 2, 34, title, size=18, bold=True)
        for k, c in enumerate(colours):
            s.rect(x0 + w * (k // 3), 52 + w * (k % 3), w, w, c, INK, 1.4, 0, .75)
        for j, (n, name) in enumerate(zip(sizes, names, strict=True)):
            s.rect(x0, 184 + 27 * j, 16, 16, (ORANGE, BLUE, '#efe8d6')[j], INK, 1.2, 0, .75)
            s.text(x0 + 26, 198 + 27 * j, f'{n} {name}', size=16, at='start')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=200)
    return s


def draw(lang, t, num):
    for n, (title, one) in enumerate(zip(t['titles'], (breakfast, table, rows, bars, halves, places, road), strict=True), 1):
        one(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
