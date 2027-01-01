"""The pictures of the workshop of S3 chapter 4: the turning table, the twin cards, the square that one folds, and six puzzles.

A tray is a pair (rows, nests in a row). The asserts hold the answers that the text gives.
"""
# ruff: noqa: E501
from itertools import combinations

import kit
from market import CREAM, DARK, DOT, INK, RUST, cloth, label, tray, turning_table
from sheet import BLUE, Sheet, both

CARDS = [(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5), (2, 9), (4, 7)]          # one of each pair of twins
KNOWN = {1, 2, 5, 10}
LAID = dict(A=(2, 6), B=(4, 3), C=(3, 5), D=(6, 2), E=(3, 4), F=(5, 3))           # puzzle 1
CLICKS = dict(A=1, B=3, C=2)                                                       # puzzle 2
LABELS = [(('6', '5'), ('5', None)), ((None, '8'), ('8', '3')), (('2', None), ('7', '2'))]     # puzzle 3
HOLES = [(6, 8), (9, 4), (7, 7)]                                                   # puzzle 4
HIDDEN = (5, 6)                                                                    # puzzle 6
SIXTEEN = [(1, 16), (2, 8), (4, 4)]                                                # puzzle 7

assert len({a * b for a, b in CARDS}) == 8 and all(a != b for a, b in CARDS)       # so the same number always means twins
twins = {frozenset((p, q)) for p, q in combinations(LAID, 2) if LAID[p] == LAID[q][::-1]}
assert twins == {frozenset('AD'), frozenset('BE'), frozenset('CF')} and [name for name, (a, b) in LAID.items() if a * b == 12] == list('ABDE')
assert HOLES[0][0] * HOLES[0][1] == 48 and HOLES[1][0] * HOLES[1][1] == 36 and all((b, a) not in HOLES for a, b in HOLES[:2]) and HOLES[2][0] == HOLES[2][1]
assert [a * b for a, b in SIXTEEN] == [16] * 3 and HIDDEN[0] * HIDDEN[1] == 30
white = {(r, c) for r in range(1, 11) for c in range(1, 11) if r not in KNOWN and c not in KNOWN}
assert len(white) == 36

TEXT = {
    'en': dict(play='The round table from above with a tray of four rows of six eggs; an arrow shows a quarter turn to the right', cards='Sixteen cards in four rows of four; fourteen lie face down, and two say 3 × 5 and 2 × 5', make='Three sheets with ten rows of ten squares: the first has a crease from corner to corner, on the second four rows are yellow, on the third four columns are yellow too',
               same='Six trays with the letters A to F; some have the same two numbers, turned round', dot='One tray before, and three times after some clicks, each time with the red dot at another corner', holes='Three pairs of labels with an equals sign between them, and in each pair one number is a hole',
               moth='The cloth with ten rows of ten products; the moth has eaten three numbers', cat='A tray of which one sees only the top row and the left column, because a cloth with the cat on it covers the rest', sixteen='Three trays with sixteen nests: one row of sixteen, two rows of eight, four rows of four', before='before'),
    'vi': dict(play='Chiếc bàn tròn nhìn từ trên xuống, trên bàn có khay bốn hàng, mỗi hàng sáu quả trứng; mũi tên chỉ một phần tư vòng sang phải', cards='Mười sáu tấm thẻ xếp thành bốn hàng, mỗi hàng bốn tấm; mười bốn tấm úp, hai tấm ngửa ghi 3 × 5 và 2 × 5', make='Ba tờ giấy có mười hàng, mỗi hàng mười ô: tờ thứ nhất có nếp gấp nối hai góc, tờ thứ hai có bốn hàng tô vàng, tờ thứ ba có thêm bốn cột tô vàng',
               same='Sáu chiếc khay mang chữ từ A đến F; có những khay chỉ là khay khác xoay đi', dot='Một chiếc khay lúc đầu, rồi ba lần sau khi bàn xoay, mỗi lần chấm đỏ ở một góc khác', holes='Ba cặp nhãn có dấu bằng ở giữa, mỗi cặp có một số bị thủng',
               moth='Chiếc khăn có mười hàng, mỗi hàng mười tích; con nhậy đã ăn mất ba số', cat='Chiếc khay chỉ lộ ra hàng trên cùng và cột bên trái, phần còn lại bị chiếc khăn có mèo ngồi che mất', sixteen='Ba chiếc khay mười sáu ổ: một hàng mười sáu ổ, hai hàng, mỗi hàng tám ổ, và bốn hàng, mỗi hàng bốn ổ', before='lúc đầu'),
}


def squares(s, x, y, c, colours, n=10):
    for r in range(n):
        for k in range(n):
            s.rect(x + k * c, y + r * c, c, c, colours.get((r + 1, k + 1), '#fffdf7'), '#5d7f99', 1)
    s.rect(x, y, n * c, n * c, 'none', INK, 2.2)


def onward(s, x, y):
    s.path(f'M{x - 14} {y} H{x + 6}', stroke=RUST, width=6, extra='stroke-linecap="round"')
    s.poly([(x + 18, y), (x + 2, y - 11), (x + 2, y + 11)], fill=RUST)


def draw(lang, t, num):
    # 1: the play
    s = Sheet(700, 480)
    cloth(s, '#dfe8d2')
    turning_table(s, 350, 244, 196, arrow=True)
    tray(s, 350, 244, 4, 6, .98)
    s.save('01', lang, t['play'])

    # 2: the twin cards
    s = Sheet(700, 420)
    cloth(s, '#cfe2e3')
    up = {(2, 2): '3 × 5', (3, 4): '2 × 5'}
    for r in range(1, 5):
        for c in range(1, 5):
            x, y = 62 + (c - 1) * 148, 36 + (r - 1) * 90
            if (r, c) in up:
                s.rect(x, y, 132, 76, '#fffdf7', INK, 2.4, r=10)
                s.text(x + 66, y + 49, up[r, c], size=32, bold=True)
            else:
                s.rect(x, y, 132, 76, '#5d7f99', INK, 2.4, r=10)
                s.rect(x + 9, y + 9, 114, 58, 'none', CREAM, 1.8, r=6)
                s.add(f'<circle cx="{x + 66}" cy="{y + 38}" r="9" fill="{DOT}" stroke="{CREAM}" stroke-width="2"/>')
    s.save('02', lang, t['cards'])

    # 3: the square that one folds
    s = Sheet(700, 290)
    cloth(s, '#ecd2a8')
    c = 18.6
    rows = {(r, k): '#f2c230' for r in KNOWN for k in range(1, 11)}
    both_ways = {(r, k): '#f2c230' for r in range(1, 11) for k in range(1, 11) if r in KNOWN or k in KNOWN}
    assert len(rows) == 40 and len(both_ways) == 64
    for i, colours in enumerate(({}, rows, both_ways)):
        x = 30 + i * 227
        squares(s, x, 52, c, colours)
        s.line(x, 52, x + 10 * c, 52 + 10 * c, RUST, 2.6, '7 6')
        if i:
            onward(s, x - 21, 145)
    s.save('03', lang, t['make'])

    # 4: puzzle 1, six trays
    s = Sheet(700, 420)
    cloth(s, '#dfe8d2')
    for name, x, y in (('A', 180, 84), ('B', 390, 120), ('C', 585, 100), ('D', 92, 284), ('E', 300, 312), ('F', 560, 300)):
        rows_, columns = LAID[name]
        tray(s, x, y, rows_, columns, .62, eggs=False, dot=False)
        s.text(x - (columns * 44 + 32) * .31 - 17, y + 8, name, BLUE, size=24, bold=True)
    s.save('04', lang, t['same'])

    # 5: puzzle 2, the red dot
    s = Sheet(700, 250)
    cloth(s, '#dfe8d2')
    for x, name, turn in ((100, t['before'], 0), (270, 'A', CLICKS['A']), (430, 'B', CLICKS['B']), (598, 'C', CLICKS['C'])):
        tray(s, x, 110, 2, 3, .86, turn=turn)
        s.text(x, 226, name, INK if not turn else BLUE, size=22, bold=True)
    s.line(185, 30, 185, 220, DARK, 2, '3 8')
    s.save('05', lang, t['dot'])

    # 6: puzzle 3, labels with a hole
    s = Sheet(700, 270)
    cloth(s, '#efe4cf')
    for i, pair in enumerate(LABELS):
        y = 58 + i * 76
        for x, factors in ((210, pair[0]), (490, pair[1])):
            label(s, x, y, '', 34, 190)
            s.text(x, y + 12, '×', size=32)
            for side, factor in zip((-50, 50), factors, strict=True):
                if factor:
                    s.text(x + side, y + 12, factor, size=34, bold=True)
                else:
                    s.add(f'<path d="M{x + side - 20} {y - 4} q4 -16 18 -13 q18 -2 20 12 q4 18 -14 18 q-22 4 -24 -17 Z" fill="#4a3a2a"/>')
        s.text(350, y + 13, '=', size=38, bold=True)
    s.save('06', lang, t['holes'])

    # 7: puzzle 4, what the moth ate
    s = Sheet(700, 500)
    cloth(s, '#cfe2e3')
    x, y, c = 155, 54, 41
    squares(s, x, y, c, {})
    for r in range(1, 11):
        s.text(x - 19, y + (r - .5) * c + 7, r, '#7a4520', size=19, bold=True)
        s.text(x + (r - .5) * c, y - 13, r, '#7a4520', size=19, bold=True)
        for k in range(1, 11):
            a, b = x + (k - .5) * c, y + (r - .5) * c
            if (r, k) in HOLES:
                s.add(f'<path d="M{a - 17} {b - 2} q3 -16 16 -13 q17 -2 18 11 q3 17 -13 17 q-19 3 -21 -15 Z" fill="#4a3a2a"/>')
            else:
                s.text(a, b + 6.5, r * k, size=18)
    s.add(f'<g transform="translate(634 96) rotate(24)" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M0 -6 C-14 -34 -44 -30 -38 -6 C-44 16 -14 22 0 4 C14 22 44 16 38 -6 C44 -30 14 -34 0 -6 Z" fill="#d9cba6"/><circle cx="-22" cy="-10" r="4.5" fill="#a88f63"/><circle cx="22" cy="-10" r="4.5" fill="#a88f63"/><ellipse rx="5" ry="16" fill="#8d7434"/><path d="M-2 -15 Q-6 -28 -14 -30 M2 -15 Q6 -28 14 -30" fill="none"/></g>')
    s.save('07', lang, t['moth'])

    # 8: puzzle 6, the cat on the tray
    s = Sheet(700, 410)
    cloth(s, '#dfe8d2')
    k = 1.22
    at = tray(s, 350, 200, *HIDDEN, k, dot=False)
    a, b = at(2, 2)
    a, b = a - 22 * k, b - 22 * k
    s.add(f'<path d="M{a:.0f} {b:.0f} Q{a + 130:.0f} {b + 5:.0f} {a + 300:.0f} {b - 2:.0f} L{a + 305:.0f} {b + 236:.0f} Q{a + 150:.0f} {b + 228:.0f} {a - 2:.0f} {b + 238:.0f} Z" fill="#c9503f" stroke="{INK}" stroke-width="2.2"/>')
    for i in range(1, 6):
        s.line(a + i * 50, b + 8, a + i * 50, b + 226, '#f0d6c0', 5)
    s.add(kit.cat(a + 150, b + 190, 2.3, '#26241f'))
    s.save('08', lang, t['cat'])

    # 9: puzzle 7, three trays with sixteen
    s = Sheet(700, 300)
    cloth(s, '#dfe8d2')
    for (rows_, columns), x, y in zip(SIXTEEN, (350, 200, 500), (54, 190, 190), strict=True):
        tray(s, x, y, rows_, columns, .8 if rows_ < 4 else .9, eggs=False)
    s.save('09', lang, t['sixteen'])


both(draw, TEXT)
