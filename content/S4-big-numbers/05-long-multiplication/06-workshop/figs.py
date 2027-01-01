"""The pictures of the workshop of S4 Chapter 5: cut floors, four digit cards, a paper corner on squared paper, and the puzzles."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from landing import CREAM, DARK, INK, RUST
from lighthouse import RED, TINTS, _at, rectangle, room
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from flooring import above, boards, paper, squared, written  # noqa: E402

SAND, BLUE, GREEN, PINK = TINTS
CARDS = (2, 3, 5, 7)
CORNER = (23, 14)
ARM, INSIDE = 5, 31                                                                # the card: how wide an arm is, and how long it is on the inside
assert 72 * 53 == 3816 > 73 * 52 == 3796 and 37 * 46 == 1702 == 222 + 1480 and 32 * 13 == 416 and 43 * 12 == 516

TEXT = {
    'en': dict(play='A floor of 24 by 15 tiles in four colours, with one red cut across each side', game='Alice holds a note with 73 times 52, Oliver holds a note with 72 times 53, and between them lie the cards 2, 3, 5 and 7',
               corner='A sheet of squared paper with heavy lines after each tenth square; a corner of blue card shows a floor of 23 by 14 squares; a small drawing gives its sizes, 5 squares wide and 31 squares long on the inside', bare='A floor in four parts with the sides 30 and 2, and 10 and 3; three parts have the numbers 300, 20 and 6, and one part is bare',
               notes='Three notes A, B and C with 3 times 415 and the results 1235, 1245 and 1265', holes='A written sum: three, hole, times 46; two, hole, two; one, four, hole, zero; the result is one, hole, zero, two', doors='A floor in four colours with the sides 40 and 3, and 10 and 2; Alice stands at the long side, Oliver at the short side'),
    'vi': dict(play='Sàn nhà 24 nhân 15 viên gạch tô bốn màu, mỗi cạnh có một đường cắt màu đỏ', game='Alice cầm mảnh giấy ghi 73 nhân 52, Oliver cầm mảnh giấy ghi 72 nhân 53, ở giữa là các tấm thẻ 2, 3, 5 và 7',
               corner='Tờ giấy kẻ ô, cứ sau mười ô có một đường đậm; một tấm bìa xanh dương hình chữ L chừa ra cái sàn 23 nhân 14 ô; hình nhỏ ghi cánh rộng 5 ô, mép trong dài 31 ô', bare='Sàn nhà chia bốn mảnh, các cạnh là 30 và 2, 10 và 3; ba mảnh ghi 300, 20 và 6, một mảnh chưa lát',
               notes='Ba mảnh giấy A, B, C ghi 415 nhân 3 với các kết quả 1235, 1245 và 1265', holes='Một phép nhân đặt theo cột: ba, lỗ thủng, nhân với 46; hai, lỗ thủng, hai; một, bốn, lỗ thủng; kết quả là một, lỗ thủng, không, hai', doors='Sàn nhà tô bốn màu, các cạnh là 40 và 3, 10 và 2; Alice đứng ở cạnh dài, Oliver đứng ở cạnh ngắn'),
}


def digit(n, x, y, k=1.0, turn=0):
    """A digit card, 70 x 92 times k, with its middle at (x, y)."""
    return _at(x, y, k, f'<rect x="-35" y="-46" width="70" height="92" rx="8" fill="#fffdf7"/><text y="21" font-size="58" font-weight="bold" text-anchor="middle" fill="{INK}" stroke="none">{n}</text>', turn)


def sides(s, x, y, a, across, down, size=28):
    """The lengths of the parts over the floor and at its left."""
    u = x
    for n in across:
        s.text(u + n * a / 2, y - 14, n, size=size, bold=True)
        u += n * a
    v = y
    for n in down:
        s.text(x - 14, v + n * a / 2 + size * .36, n, at='end', size=size, bold=True)
        v += n * a


def plain(s, x, y, a, across, down):
    """A floor in four colours without signs on its tiles."""
    for j, h in enumerate(down):
        for i, w in enumerate(across):
            rectangle(s, x + a * sum(across[:i]), y + a * sum(down[:j]), w, h, a, tints=[TINTS[i + 2 * j]])


def corner(s, x, y, a):
    """The card in the shape of an L turned round: its inner bend is at (x, y), one arm goes up and the other one to the left."""
    b, n = ARM * a, INSIDE * a
    s.path(f'M{x:.1f} {y - n:.1f} h{b:.1f} v{n + b:.1f} h{-n - b:.1f} v{-b:.1f} h{n:.1f} Z', fill='#7fa8bf', stroke=INK, width=3)


def draw(lang, t, num):
    # 1: the floor of the play
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f6ead0')
    a, x, y = 20, 126, 62
    plain(s, x, y, a, (14, 10), (5, 10))
    s.line(x + 14 * a, y - 8, x + 14 * a, y + 15 * a + 18, RED, 6)
    s.line(x - 18, y + 5 * a, x + 24 * a + 18, y + 5 * a, RED, 6)
    s.text(x + 24 * a + 14, y + 15 * a / 2 + 11, 15, at='start', size=30, bold=True)
    s.path(f'M{x + 2} {y - 10} v-10 h{24 * a - 4} v10', stroke=DARK, width=3, opacity=0)
    s.text(x + 12 * a, y - 27, 24, size=30, bold=True)
    s.save('01', lang, t['play'])

    # 2: the game
    s = Sheet(700, 400)
    room(s, None, 290, None)
    s.add(kit.person('alice', 92, 372, 1.8, 1, 42), kit.person('oliver', 608, 372, 1.8, -1, 42))
    for u, words in ((36, '73 × 52'), (432, '72 × 53')):
        paper(s, u, 38, 232, 88, -2 if u < 300 else 2)
        s.text(u + 116, 98, words, size=46, bold=True)
    for i, n in enumerate(CARDS):
        s.add(digit(n, 226 + i * 83, 262, 1, (-4, 3, -2, 5)[i]))
    s.save('02', lang, t['game'])

    # 3: the corner on squared paper, and its sizes
    s = Sheet(700, 590)
    boards(s, 0, 0, 700, 590)
    a, x, y = 11.4, 128, 222
    s.rect(x - 38, y - 40, 30 * a + 56, 30 * a + 54, '#fffdf7', DARK, 2, r=4)
    squared(s, x, y, 30, 30, a)
    for i in (1, 2):
        s.line(x + 10 * i * a, y, x + 10 * i * a, y + 30 * a, INK, 3.4)
        s.line(x, y + 10 * i * a, x + 30 * a, y + 10 * i * a, INK, 3.4)
    for i in (10, 20, 30):
        s.text(x + i * a, y - 12, i, size=22, bold=True)
        s.text(x - 8, y + i * a + 8, i, at='end', size=22, bold=True)
    corner(s, x + CORNER[0] * a, y + CORNER[1] * a, a)
    a, u, v = 3.7, 674, 186
    s.rect(516, 20, 172, 220, '#fffdf7', DARK, 2, r=4)
    corner(s, u - 5 * a, v, a)
    s.text(u - 5 * a - 12, v - 56, INSIDE, at='end', size=24, bold=True)
    s.text(u - 5 * a - 72, v - 12, INSIDE, size=24, bold=True)
    s.text(u - 2.5 * a, v - INSIDE * a - 12, ARM, size=24, bold=True)
    s.save('03', lang, t['corner'])

    # 4: puzzle 1, one part is bare
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f6ead0')
    a, x, y = 16, 84, 78
    boards(s, x, y, 32 * a, 13 * a)
    for (c, r, w, h, n), tint in zip(((0, 0, 30, 10, 300), (30, 0, 2, 10, 20), (30, 10, 2, 3, 6)), (SAND, BLUE, PINK), strict=True):
        rectangle(s, x + c * a, y + r * a, w, h, a, tints=[tint])
        if n == 300:
            s.rect(x + 15 * a - 44, y + 5 * a - 26, 88, 50, CREAM, DARK, 2, r=6)
            s.text(x + 15 * a, y + 5 * a + 11, n, size=36, bold=True)
    s.rect(x, y, 32 * a, 13 * a, 'none', INK, 4)
    for v, n, tint in ((5, 20, BLUE), (11.5, 6, PINK)):
        s.line(x + 31 * a, y + v * a, x + 32 * a + 30, y + v * a, INK, 2.6)
        s.dot(x + 31 * a, y + v * a, INK, 4)
        s.rect(x + 32 * a + 28, y + v * a - 20, 54, 40, tint, DARK, 2, r=6)
        s.text(x + 32 * a + 55, y + v * a + 10, n, size=27, bold=True)
    sides(s, x, y, a, (30, 2), (10, 3))
    s.save('04', lang, t['bare'])

    # 5: puzzle 2, three notes
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#dfe8d2')
    for i, (name, n) in enumerate((('A', 1235), ('B', 1245), ('C', 1265))):
        u = 26 + i * 222
        paper(s, u, 62, 204, 236, (-2, 1, 2)[i])
        s.text(u + 102, 46, name, RUST, size=32, bold=True)
        written(s, u + 172, 128, 415, 3, [], n, lang, 46, places=4.1)
    s.save('05', lang, t['notes'])

    # 6: puzzle 3, holes
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f6ead0')
    paper(s, 190, 22, 320, 384, -1)
    second = ('1480', 0) if lang == 'en' else ('148', 1)
    written(s, 454, 102, 37, 46, [('222', 0), second], 1702, lang, 58, places=4.3, lines=1.12, hide=((0, 0), (2, 1), (3, 1), (4, 2)))
    s.save('06', lang, t['holes'])

    # 7: puzzle 6, the same four parts from two doors
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f6ead0')
    a, x, y = 12, 148, 66
    plain(s, x, y, a, (40, 3), (10, 2))
    s.rect(x, y, 43 * a, 12 * a, 'none', INK, 4)
    s.text(x + 20 * a, y - 14, 40, size=28, bold=True)
    s.text(x + 41.5 * a, y - 14, 3, size=28, bold=True)
    s.text(x - 12, y + 5 * a + 10, 10, at='end', size=28, bold=True)
    s.text(x - 12, y + 11 * a + 12, 2, at='end', size=28, bold=True)
    s.add(above('alice', x + 21 * a, y + 12 * a + 54, 1.1, 180), above('oliver', 54, y + 6 * a, 1.1, -90))
    s.save('07', lang, t['doors'])


both(draw, TEXT)
