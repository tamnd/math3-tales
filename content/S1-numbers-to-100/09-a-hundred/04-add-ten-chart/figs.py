"""The pictures of S1 9.4: water falls through the cupboard, from box 26 straight down.

FALL is the way of the drop. The asserts compare it with the ten steps along the rows.
"""
import kit
from landing import CREAM, DARK, INK, RUST, WOOD, bucket, cupboard
from sheet import Sheet, both

FALL = [26, 36, 46, 56]
STEPS = list(range(27, 37))
WATER, DEEP, WALL, FLOOR, OPEN = '#8cc4e0', '#2f6f95', '#f6ecd8', '#d9c09a', '#e9d3ab'
BRAILLE = {'a': {1}, 'b': {1, 2}, 'c': {1, 4}, 'k': {1, 3}, 'l': {1, 2, 3}, 'm': {1, 3, 4}}

assert all(b - a == 10 for a, b in zip(FALL, FALL[1:], strict=False)) and len(STEPS) == 10 and STEPS[-1] == FALL[1]
assert (FALL[0] - 1) % 10 == (16 - 1) % 10 == (FALL[-1] - 1) % 10 == 5            # all of them stand in the sixth column
assert all(BRAILLE[low] == BRAILLE[high] | {3} for high, low in zip('abc', 'klm', strict=True))


def piece(s, x, y, size, rows, show, mark=None, text=None, plain=()):
    """A part of the cupboard, large. rows is a list of rows of numbers; show is the set of numbers that are written. Returns the middle of each box."""
    at = {}
    s.rect(x - 7, y - 7, size * len(rows[0]) + 14, size * len(rows) + 14, WOOD, DARK, 2.5, r=5)
    for i, row in enumerate(rows):
        for j, n in enumerate(row):
            at[n] = x + size * (j + .5), y + size * (i + .5)
            s.rect(x + size * j + 2, y + size * i + 2, size - 4, size - 4, (mark or {}).get(n, CREAM), DARK, 1.4, r=4)
            if n not in show and n not in plain:
                s.dot(x + size * (j + .5), y + size * (i + .8), DARK, size * .05)   # only the knob of the door
            if n in show:
                s.text(at[n][0], at[n][1] + (text or size * .42) * .36, str(n), size=text or round(size * .42), bold=True)
    return at


def drop(x, y, k=1.0, face=True):
    """A drop of water, 30 k wide and 44 k high, with its middle at (x, y)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M0 -25 Q17 -3 15 7 A15 13 0 0 1 -15 7 Q-17 -3 0 -25 Z" fill="{WATER}" stroke="{DEEP}" stroke-width="2.4" stroke-linejoin="round"/>'
    if face:
        g += f'<circle cx="-5" cy="4" r="2" fill="{INK}"/><circle cx="5" cy="4" r="2" fill="{INK}"/><path d="M-4 11 Q0 14 4 11" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
    return g + '</g>'


def full(s, at, size, n, over=True):
    """The open box n is full of water, and its number stands above the water. over: water runs over the lower edge."""
    x, y = at[n]
    a = size / 2 - 3
    s.rect(x - a, y - a, 2 * a, 2 * a, OPEN, DARK, 1.4, r=4)
    s.path(f'M{x - a} {y - a * .1} q{a / 4} -{a * .14} {a / 2} 0 t{a / 2} 0 t{a / 2} 0 t{a / 2} 0 V{y + a} H{x - a} Z', fill=WATER, stroke=DEEP, width=2)
    s.text(x, y - a * .32, str(n), size=round(size * .32), bold=True)
    if over:
        drip = f'V{y + a + 7} q{a * .16} {a * .3} {a * .32} 0 q{a * .18} {a * .5} {a * .36} 0 q{a * .16} {a * .24} {a * .32} 0 V{y + a - 1}'
        s.path(f'M{x - a * .5} {y + a - 3} {drip}', fill=WATER, stroke='none')
        s.path(f'M{x - a * .5} {y + a} {drip}', stroke=DEEP, width=2, opacity=0)


def cell(s, x, y, k, dots, letter):
    """A letter of Braille: six places, and the raised dots are dark. 1, 2, 3 go down at the left, and 4, 5, 6 at the right."""
    s.rect(x - 34 * k, y - 50 * k, 68 * k, 100 * k, CREAM, DARK, 2, r=10)
    for i in range(6):
        px, py = x + (-15 if i < 3 else 15) * k, y + (-29 + 29 * (i % 3)) * k
        if i + 1 in dots:
            s.dot(px, py, INK, 10 * k)
        else:
            s.ring(px, py, 6 * k, colour='#b9a98a', width=1.6, dash=None)
    s.text(x, y + 84 * k, letter, size=round(34 * k), bold=True)


TEXT = {
    'en': dict(full='Nine boxes of the cupboard, large. Box 26 in the middle is open and full of water, and the water runs over its lower edge. The doors below show no number', dry='Box 27 is open, and a dry sponge lies in it. Oliver stands before it. Box 26 beside it is full of water',
               steps='Two long rows of the cupboard. The upper one goes from 21 to 30, and box 26 is full of water. A dotted line goes from there to the right, and then along the lower row from the left to the box under 26', fall='A part of the cupboard, five boxes high. Box 26 and box 36 are full of water. A drop falls from 36, and the doors below show no number',
               cat='Euclid sits in a box that is far too small for him. His tail hangs over the number. Under him are the boxes 25, 26 and 27', bucket='Professor Abel holds his bucket under box 56, and drops fall into it',
               chart='The chart with the numbers from 1 to 100 in ten rows, and a drop of paper beside the number 23', braille='Six letters of Braille. In the upper row stand a, b and c, and in the lower row k, l and m'),
    'vi': dict(full='Chín ngăn tủ vẽ to. Ngăn 26 ở giữa đang mở, đầy nước, nước tràn qua mép dưới. Các cánh cửa bên dưới chưa thấy số', dry='Ngăn 27 mở, bên trong có miếng bọt biển khô. Oliver đứng trước ngăn. Ngăn 26 bên cạnh đầy nước',
               steps='Hai hàng ngang dài của chiếc tủ. Hàng trên đi từ 21 đến 30, ngăn 26 đầy nước. Một đường chấm đi từ đó sang phải, rồi sang hàng dưới, từ mép trái đến ngăn nằm ngay dưới 26', fall='Một phần chiếc tủ, cao năm ngăn. Ngăn 26 và ngăn 36 đầy nước. Một giọt nước rơi từ ngăn 36, các cánh cửa bên dưới chưa thấy số',
               cat='Euclid ngồi trong một ngăn quá chật so với chú. Đuôi chú che mất số. Bên dưới là các ngăn 25, 26 và 27', bucket='Giáo sư Abel giơ cái xô dưới ngăn 56, nước nhỏ vào xô',
               chart='Bảng các số từ 1 đến 100, xếp thành mười hàng ngang, có một giọt nước bằng giấy nằm cạnh số 23', braille='Sáu chữ cái nổi Braille. Hàng trên là a, b và c, hàng dưới là k, l và m'),
}


def draw(lang, t, num):
    # 1: box 26 is full
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, WALL)
    rows = [[15, 16, 17], [25, 26, 27], [35, 36, 37]]
    at = piece(s, 155, 20, 130, rows, {15, 16, 17, 25, 27}, text=46, plain={26})
    full(s, at, 130, 26)
    s.save('01', lang, t['full'])

    # 2: Oliver at box 27
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, WALL)
    s.rect(0, 318, 700, 42, FLOOR)
    at = piece(s, 30, 36, 150, [[25, 26, 27]], {25}, {27: OPEN}, text=50, plain={26, 27})
    full(s, at, 150, 26)
    x, y = at[27]
    s.text(x, y - 28, '27', size=46, bold=True)
    s.add(f'<g transform="translate({x} {y + 34})" stroke="{INK}" stroke-width="2.2"><rect x="-48" y="-26" width="96" height="52" rx="12" fill="#f2c84b"/>'
          + ''.join(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r * .7:.1f}" fill="#d9a52c" stroke="none"/>' for a, b, r in ((-36, -14, 5), (-30, 14, 6), (34, -12, 6), (38, 12, 4), (2, -19, 4)))
          + '<path d="M-20 -7 l12 4 M20 -7 l-12 4 M-8 13 Q0 7 8 13" fill="none" stroke-linecap="round"/><circle cx="-13" cy="1" r="2.4" fill="#3b3a36" stroke="none"/><circle cx="13" cy="1" r="2.4" fill="#3b3a36" stroke="none"/></g>')
    s.add(kit.person('oliver', 588, 336, 2, -1, 24))
    s.save('02', lang, t['dry'])

    # 3: ten steps along the rows
    s = Sheet(700, 200)
    s.rect(0, 0, 700, 200, WALL)
    upper, lower = list(range(21, 31)), list(range(31, 41))
    at = piece(s, 20, 30, 66, [upper, lower], set(upper) - {26}, dict.fromkeys(STEPS, '#fbdc86'), text=28, plain={26, *STEPS})
    full(s, at, 66, 26, over=False)
    for n in STEPS:
        x, y = at[n]
        s.path(f'M{x - 50} {y - 20} Q{x - 32} {y - 40} {x - 15} {y - 23}' if n != 31 else f'M{x - 32} {y - 20} Q{x - 24} {y - 30} {x - 15} {y - 23}', stroke=RUST, width=3.4, opacity=0, extra='stroke-linecap="round"')
        s.poly([(x - 11, y - 18), (x - 23, y - 20), (x - 14, y - 31)], fill=RUST)
    s.save('03', lang, t['steps'])

    # 4: on and on
    s = Sheet(700, 560)
    s.rect(0, 0, 700, 560, WALL)
    rows = [[n, n + 1, n + 2] for n in (25, 35, 45, 55, 65)]
    at = piece(s, 190, 20, 104, rows, {25, 27, 35, 37}, text=38, plain={26, 36})
    full(s, at, 104, 26)
    full(s, at, 104, 36)
    s.add(drop(at[46][0], at[46][1] - 6, .95))
    s.save('04', lang, t['fall'])

    # 5: the cat one floor up
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, WALL)
    at = piece(s, 125, 70, 150, [[15, 16, 17], [25, 26, 27]], {25, 27}, {16: OPEN}, text=52, plain={16, 26})
    full(s, at, 150, 26)
    x, y = at[16]
    s.add(kit.cat(x - 2, y + 75, 2.75, '#26241f', 1))
    s.save('05', lang, t['cat'])

    # 6: the bucket
    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, WALL)
    s.rect(0, 440, 700, 40, FLOOR)
    at = piece(s, 60, 18, 120, [[55, 56, 57]], {55, 57}, text=44, plain={56})
    full(s, at, 120, 56)
    x, y = at[56]
    s.add(drop(x - 4, y + 104, .62, False), drop(x + 14, y + 146, .62, False))
    s.add(kit.person('abel', 400, 456, 2.1, -1, 4), bucket(x + 20, 352, 1.35))
    s.save('06', lang, t['bucket'])

    # 7: the chart for the table
    s = Sheet(700, 760)
    at = cupboard(s, 15, 75, 67, text=30)
    x, y = at(23)
    assert (x, y) == (15 + 67 * 2.5, 75 + 67 * 2.5)
    s.add(f'<g stroke-dasharray="5 4">{drop(600, 38, 1.1, False)}</g>')
    s.save('07', lang, t['chart'])

    # 8: letters to touch
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#fbf3e2')
    for row, letters in enumerate(('abc', 'klm')):
        for i, letter in enumerate(letters):
            cell(s, 150 + 200 * i, 68 + 194 * row, 1.1, BRAILLE[letter], letter)
    s.save('08', lang, t['braille'])


both(draw, TEXT)
