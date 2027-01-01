"""The pictures of S4 5.2: a hall of 24 x 15 tiles from above, first bare, then with two parts, then full.

The hall keeps its place, its size and its chalk lines. Each part has its own colour: sand 20 x 10, blue 4 x 10, green 20 x 5, pink 4 x 5.
"""
# ruff: noqa: E501
import sys
from math import sin
from pathlib import Path

from landing import CREAM, DARK, INK
from lighthouse import TINTS, rectangle
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from flooring import above, boards, cat_above, paper, paws, scissors, squared  # noqa: E402

ACROSS, DOWN = (20, 4), (10, 5)
A = 23
X, Y = 70, 62
PART = {(i, j): ACROSS[i] * DOWN[j] for i in (0, 1) for j in (0, 1)}
assert PART == {(0, 0): 200, (1, 0): 40, (0, 1): 100, (1, 1): 20} and sum(PART.values()) == 24 * 15 == 360
assert PART[0, 0] + PART[1, 1] == 220 and PART[1, 0] + PART[0, 1] == 140

TEXT = {
    'en': dict(bare='A bare hall from above: two chalk lines cut its length into 20 and 4 and its width into 10 and 5, written at both sides', note="Alice's note with 20 times 10 is 200 and 4 times 5 is 20, and beside it the bare hall",
               cat='The hall with two pieces of tiles; a cat has walked over the large piece and sits in a corner of bare boards', corner='The two bare corners, one with the sides 4 and 10, the other with the sides 20 and 5', full='The hall full of tiles in four colours, and the cat walks away over the boards',
               home='A rectangle of squared paper, 24 squares by 15, with two lines, a pencil and scissors'),
    'vi': dict(bare='Gian sảnh chưa lát nhìn từ trên xuống: hai đường phấn chia chiều dài thành 20 và 4, chia chiều rộng thành 10 và 5, ghi ở cả hai bên', note='Mảnh giấy của Alice ghi 20 nhân 10 bằng 200 và 4 nhân 5 bằng 20, bên cạnh là gian sảnh chưa lát',
               cat='Gian sảnh mới lát hai mảnh; con mèo đã đi qua mảnh lớn và ngồi ở một góc còn trơ ván gỗ', corner='Hai góc còn trống, một góc có hai cạnh là 4 và 10, góc kia có hai cạnh là 20 và 5', full='Gian sảnh đã lát kín bằng gạch bốn màu, con mèo bỏ đi trên sàn gỗ',
               home='Một hình chữ nhật bằng giấy kẻ ô, dài 24 ô, rộng 15 ô, có hai đường kẻ, một chiếc bút chì và một chiếc kéo'),
}


def hall(s, x=X, y=Y, a=A, laid=(), numbers=True, size=28, right=False):
    """The hall with its chalk lines. laid: the parts that have tiles."""
    w, h = 24 * a, 15 * a
    boards(s, x, y, w, h)
    for i, j in laid:
        rectangle(s, x + a * sum(ACROSS[:i]), y + a * sum(DOWN[:j]), ACROSS[i], DOWN[j], a, tints=[TINTS[i + 2 * j]])
    s.line(x + 20 * a, y, x + 20 * a, y + h, CREAM, 5)
    s.line(x, y + 10 * a, x + w, y + 10 * a, CREAM, 5)
    s.rect(x, y, w, h, 'none', INK, 4)
    if numbers:
        sides(s, x, y, a, size)
    if right:
        for j, n in enumerate(DOWN):
            s.text(x + w + 14, y + a * (sum(DOWN[:j]) + n / 2) + size * .36, n, at='start', size=size, bold=True)


def sides(s, x, y, a, size=28):
    for i, n in enumerate(ACROSS):
        s.text(x + a * (sum(ACROSS[:i]) + n / 2), y - 14, n, size=size, bold=True)
    for j, n in enumerate(DOWN):
        s.text(x - 14, y + a * (sum(DOWN[:j]) + n / 2) + size * .36, n, at='end', size=size, bold=True)


def draw(lang, t, num):
    # 1: the bare hall
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f6ead0')
    hall(s, right=True)
    s.add(above('william', 400, 236, 1.1, 20), above('oliver', 200, 350, 1, 180), above('alice', 300, 350, 1, 200))
    s.save('01', lang, t['bare'])

    # 2: the note
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f6ead0')
    paper(s, 30, 46, 290, 200, -2)
    for i, (a, b) in enumerate(((20, 10), (4, 5))):
        s.text(175, 126 + i * 70, f'{a} × {b} = {a * b}', size=40, bold=True)
    hall(s, 390, 70, 11.6, size=24)
    s.save('02', lang, t['note'])

    # 3: what William has laid
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f6ead0')
    hall(s, laid=[(0, 0), (1, 1)], numbers=False)
    way = [(94 + 27 * n, 236 - 4.2 * n + 12 * sin(n / 2.2)) for n in range(16)]
    paws(s, way, 1.5)
    s.add(cat_above(570, 168, .95, -35))
    s.save('03', lang, t['cat'])

    # 4: the two bare corners with their sides
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f6ead0')
    hall(s, laid=[(0, 0), (1, 1)], numbers=False)
    for x, y, n in ((X + 22 * A, Y + 24, 4), (X + 20 * A + 20, Y + 5 * A, 10), (X + 10 * A, Y + 10 * A + 24, 20), (X + 22, Y + 12.5 * A, 5)):
        s.rect(x - 19, y - 17, 38, 34, CREAM, DARK, 2, r=6)
        s.text(x, y + 9, n, size=26, bold=True)
    s.save('04', lang, t['corner'])

    # 5: the floor is full
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f6ead0')
    boards(s, X + 24 * A, Y, 700 - X - 24 * A, 15 * A)
    hall(s, laid=list(PART), numbers=False)
    for (i, j), n in PART.items():
        x, y = X + A * (sum(ACROSS[:i]) + ACROSS[i] / 2), Y + A * (sum(DOWN[:j]) + DOWN[j] / 2)
        s.rect(x - 34, y - 21, 68, 42, CREAM, DARK, 2, r=6)
        s.text(x, y + 11, n, size=32, bold=True)
    s.add(cat_above(662, 130, .8, 90))
    s.save('05', lang, t['full'])

    # 6: at home
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dfe8d2')
    squared(s, 60, 50, 24, 15, 17)
    s.line(60 + 20 * 17, 50, 60 + 20 * 17, 50 + 15 * 17, INK, 4)
    s.line(60, 50 + 10 * 17, 60 + 24 * 17, 50 + 10 * 17, INK, 4)
    sides(s, 60, 50, 17, 24)
    s.add(scissors(590, 130, 1.3, 90))
    s.add('<g transform="translate(540 290) rotate(-12)" stroke="#5b4a3a" stroke-width="2" stroke-linejoin="round"><path d="M0 -8 H100 V8 H0 Z" fill="#cf4a3c"/><path d="M100 -8 L122 0 L100 8 Z" fill="#f0d9b0"/><path d="M114 -3 L122 0 L114 3 Z" fill="#26241f"/></g>')
    s.save('06', lang, t['home'])


both(draw, TEXT)
