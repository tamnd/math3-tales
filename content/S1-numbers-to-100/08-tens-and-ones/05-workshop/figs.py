"""The pictures of the workshop of S1 chapter 8: the play of the two doors, the race to twenty, the paper shed and seven puzzles.

Each number is a pair (bundles, loose reeds). The asserts hold the answers that the text gives.
"""
from landing import CREAM, DARK, INK, RUST, WOOD, bundle, duck, meadow, reed, shed
from sheet import Sheet, both

START = (4, 3)                                            # the play
PILE, GOALS = (1, 4), (20, 50)                            # the short race and the long one
READ = [(2, 7), (5, 0), (7, 2)]                           # puzzle 1
CARDS = (3, 7, 0)                                         # puzzle 2
WRONG, RIGHT = ('60', '5'), (6, 5)                        # puzzle 3
DAYS = [((5, 2), (8, 2)), ((5, 2), (5, 6)), ((5, 2), (4, 1))]      # puzzle 4
LOOSE = (2, 13)                                           # puzzle 5
SHEDS = [(4, 1), (1, 4), (4, 0), (4, 4), (1, 9)]          # puzzle 6
COVERED = [((5, None), (4, None)), ((None, 8), (None, 3))]         # puzzle 7

value = lambda pair: 10 * pair[0] + pair[1]               # noqa: E731
assert [value(p) for p in READ] == [27, 50, 72] and value(RIGHT) == 65 and value(LOOSE) == 33
two = {10 * a + b for a in CARDS for b in CARDS if a != b and a}
assert sorted(two) == [30, 37, 70, 73]
assert [i for i, (a, b) in enumerate(DAYS) if a[1] != b[1]] == [1, 2] and [value(b) for _, b in DAYS] == [82, 56, 41]
assert all(50 + a > 40 + b for a in range(10) for b in range(10)) and 18 < 23 and 98 > 13
assert sorted(value(p) for p in SHEDS) == [14, 19, 40, 41, 44]


def good(goal):
    """The numbers of the race to `goal`: who has just reached one of them can win. Each move takes one, two or three."""
    wins = {goal: True}
    for n in range(goal - 1, -1, -1):
        wins[n] = not any(wins[n + take] for take in (1, 2, 3) if n + take <= goal)
    return [n for n in sorted(wins) if wins[n]]


# In the race to twenty the second player wins, and in the race to fifty the one who begins with two.
assert good(20) == [0, 4, 8, 12, 16, 20] and good(50) == list(range(2, 51, 4)) and good(50)[0] == 2
assert GOALS == (20, 50) and value(PILE) == 14 and value(PILE) + 2 in good(20)


def sign(s, x, y, k):
    """The boards over the doors: a bundle at the left and one reed at the right. (x, y) and k are those of the shed."""
    for a, thing in ((106, bundle(x + 106 * k, y - 217 * k, .46 * k)), (294, reed(x + 294 * k, y - 220 * k, .56 * k))):
        s.rect(x + (a - 40) * k, y - 294 * k, 80 * k, 82 * k, CREAM, DARK, 2.5, r=6)
        s.add(thing)


def slate(s, x, y, digit, w=70, h=66, cover=False):
    """One slate with its upper left corner at (x, y)."""
    s.rect(x, y, w, h, '#3f4a4d', DARK, 4, r=5)
    if cover:
        cx, cy = x + w / 2, y + h / 2
        s.path(f'M{cx - 25} {cy + 24} Q{cx - 34} {cy - 26} {cx + 27} {cy - 27} Q{cx + 34} {cy + 26} {cx - 25} {cy + 24} Z', '#8fb573', '#4d7340', 2.5)
        s.path(f'M{cx - 29} {cy + 29} L{cx + 18} {cy - 18}', stroke='#4d7340', width=3, opacity=0)
    elif digit != '':
        s.text(x + w / 2, y + h * .76, digit, colour='#fffdf7', size=round(h * .74), bold=True)


def straws(s, x, y, n, step=14, high=150):
    colours = ['#e8836f', '#7fb0d6', '#f0cf62', '#9cc28a']
    for i in range(n):
        a, top = x + step * i, y - high + 6 * (i % 2)
        for c, w in ((INK, 10), (colours[i % 4], 7)):
            s.path(f'M{a} {y} V{top}', stroke=c, width=w, opacity=0, extra='stroke-linecap="round"')


def straw_bundle(s, x, y, step=8, high=150):
    straws(s, x, y, 10, step, high)
    s.rect(x - 7, y - high * .55, 9 * step + 14, 12, '#b5622d', DARK, 1.5, r=5)


TEXT = {
    'en': dict(play='The shed with a 4 on the left slate and a 3 on the right slate. A bundle stands at the left and a loose reed at the right, each between an arrow in and an arrow out', race='Two sheets of paper on a table: one bundle of straws on the left one, four loose straws on the right one, and a box of straws beside them',
               make='Three steps: a sheet of paper with a fold in the middle, both ends folded to the middle, and two paper slips on the doors', read='Three boards, A, B and C. Each has room for bundles at the left and for loose reeds at the right, and two empty slates',
               cards='Three cards with the digits 3, 7 and 0, and two empty slates', long='The shed with 60 on the left slate and 5 on the right slate', days='Three pairs of slates, A, B and C. Each pair shows the slates before and after', loose='Two bundles and a crowd of loose reeds', five='Five small sheds side by side with the slates 4 and 1, 1 and 4, 4 and 0, 4 and 4, 1 and 9',
               leaves='Two pairs of slates, A and B. A leaf lies on one slate of each number', before='before', after='after', or_='or'),
    'vi': dict(play='Kho sậy, bảng bên trái ghi số 4, bảng bên phải ghi số 3. Bên trái có một bó, bên phải có một cây lẻ, cạnh mỗi thứ là một mũi tên đi vào và một mũi tên đi ra', race='Trên bàn có hai tờ giấy: tờ bên trái đặt một bó ống hút, tờ bên phải đặt bốn que lẻ, bên cạnh là một hộp ống hút',
               make='Ba bước: tờ giấy có nếp gấp ở giữa, hai đầu giấy gấp vào giữa, hai mẩu giấy đặt trên hai cánh cửa', read='Ba tấm bảng A, B và C. Mỗi tấm có chỗ cho bó ở bên trái, chỗ cho cây lẻ ở bên phải, và hai bảng nhỏ còn trống',
               cards='Ba tấm thẻ ghi các chữ số 3, 7 và 0, cùng hai tấm bảng trống', long='Kho sậy, bảng bên trái ghi 60, bảng bên phải ghi 5', days='Ba cặp bảng A, B và C. Mỗi cặp cho thấy bảng lúc trước và lúc sau', loose='Hai bó sậy và rất nhiều cây lẻ', five='Năm kho sậy nhỏ đứng cạnh nhau, bảng ghi 4 và 1, 1 và 4, 4 và 0, 4 và 4, 1 và 9',
               leaves='Hai cặp bảng A và B. Trong mỗi số có một tấm bảng bị lá cây che', before='trước', after='sau', or_='hay'),
}


def draw(lang, t, num):
    # 1: the play
    s = Sheet(700, 400)
    meadow(s)
    shed(s, 150, 360, *START)
    sign(s, 150, 360, 1)
    s.add(bundle(62, 372, .92), reed(640, 372, 1.15))
    for x1, x2 in ((36, 92), (668, 612)):
        s.arrow(x1, 196, x2, 196, RUST, 5, head=17)
        s.arrow(x2, 172, x1, 172, INK, 5, head=17)
    s.save('01', lang, t['play'])

    # 2: the race
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f0dfc2')
    s.rect(20, 20, 250, 284, '#fffdf7', INK, 2)
    s.rect(290, 20, 250, 284, '#fffdf7', INK, 2)
    for i in range(PILE[0]):
        straw_bundle(s, 91 + 97 * i, 262, 12, 200)
    straws(s, 340, 262, PILE[1], 50, 200)
    s.path('M584 150 H686 V304 H584 Z', WOOD, DARK, 2.5)
    for i, turn in enumerate((-7, -3, 0, 4, 8)):
        a = 603 + 16 * i
        for c, w in ((INK, 10), (['#e8836f', '#7fb0d6', '#f0cf62', '#9cc28a'][i % 4], 7)):
            s.path(f'M{a} 148 L{a + 2 * turn} {70 + 8 * (i % 2)}', stroke=c, width=w, opacity=0, extra='stroke-linecap="round"')
    s.save('02', lang, t['race'])

    # 3: the paper shed
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#e6ecdc')
    s.rect(20, 50, 200, 141, '#fffdf7', INK, 2)
    s.line(120, 50, 120, 191, INK, 2, dash='7 6')
    s.arrow(28, 120, 62, 120, RUST, 4, head=14)
    s.arrow(212, 120, 178, 120, RUST, 4, head=14)
    s.rect(308, 50, 100, 141, '#e9dcc2', INK, 2)
    s.poly([(308, 50), (350, 40), (350, 201), (308, 191)], '#fffdf7', INK, 2)
    s.poly([(408, 50), (366, 40), (366, 201), (408, 191)], '#fffdf7', INK, 2)
    s.rect(496, 30, 90, 181, '#fffdf7', INK, 2)
    s.rect(586, 30, 90, 181, '#fffdf7', INK, 2)
    for a, digit in ((518, 4), (608, 3)):
        s.rect(a, 46, 46, 52, '#fff3c4', INK, 2, r=3)
        s.text(a + 23, 86, digit, size=38, bold=True)
    s.add(bundle(540, 200, .55), reed(631, 200, .72))
    for x in (262, 454):
        s.arrow(x - 18, 120, x + 18, 120, INK, 4, head=14)
    s.save('03', lang, t['make'])

    # 4: read the boards
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#e6ecdc')
    for i, (name, (tens, ones)) in enumerate(zip('ABC', READ, strict=True)):
        x = 10 + 232 * i
        s.text(x + 108, 30, name, size=24, bold=True)
        s.rect(x, 108, 126, 200, CREAM, DARK, 2)
        s.rect(x + 126, 108, 90, 200, CREAM, DARK, 2)
        slate(s, x + 34, 44, '', 58, 54)
        slate(s, x + 142, 44, '', 58, 54)
        for b in range(tens):
            row, column = divmod(b, 4)
            s.add(bundle(x + 16 + 28.5 * column, 200 + 94 * row, .4))
        for r in range(ones):
            s.add(reed(x + 137 + 11.3 * r, 290, 1.1))
    s.save('04', lang, t['read'])

    # 5: three cards
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#f0dfc2')
    for i, digit in enumerate(CARDS):
        s.rect(40 + 120 * i, 40, 96, 130, '#fffdf7', INK, 2.5, r=10)
        s.text(88 + 120 * i, 130, digit, size=72, bold=True)
    slate(s, 460, 55, '', 96, 100)
    slate(s, 566, 55, '', 96, 100)
    s.save('05', lang, t['cards'])

    # 6: sixty at the left door
    s = Sheet(700, 360)
    meadow(s)
    shed(s, 130, 336, *WRONG)
    sign(s, 130, 336, 1)
    s.add(duck(620, 342, 1.3, -1))
    s.save('06', lang, t['long'])

    # 7: before and after
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e6ecdc')
    for i, (name, (old, new)) in enumerate(zip('ABC', DAYS, strict=True)):
        x = 14 + 232 * i
        s.text(x + 104, 32, name, size=24, bold=True)
        s.rect(x, 46, 208, 270, CREAM, DARK, 2, r=6)
        for y, word, pair in ((56, t['before'], old), (200, t['after'], new)):
            s.text(x + 104, y + 20, word, size=20)
            slate(s, x + 28, y + 32, pair[0], 70, 64)
            slate(s, x + 110, y + 32, pair[1], 70, 64)
        s.arrow(x + 104, 162, x + 104, 194, INK, 4, head=13)
    s.save('07', lang, t['days'])

    # 8: many loose reeds
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#bcd6a0')
    s.rect(0, 200, 700, 30, '#abc98d')
    for b in range(LOOSE[0]):
        s.add(bundle(64 + 104 * b, 212, 1.15))
    for r in range(LOOSE[1]):
        s.add(reed(276 + 33 * r, 212 - 6 * (r % 2), 1.35, (-2, 1, 3, 0)[r % 4]))
    s.save('08', lang, t['loose'])

    # 9: five sheds
    s = Sheet(700, 190)
    meadow(s, 50)
    for i, pair in enumerate(SHEDS):
        x = 14 + 137 * i
        s.rect(x + 3, 74, 118, 92, WOOD, DARK, 2)
        s.poly([(x - 5, 76), (x + 14, 30), (x + 110, 30), (x + 129, 76)], '#dcc177', DARK, 2)
        for j, digit in enumerate(pair):
            slate(s, x + 10 + 55 * j, 88, digit, 49, 54)
    s.save('09', lang, t['five'])

    # 10: leaves on the slates
    s = Sheet(700, 200)
    s.rect(0, 0, 700, 200, '#e6ecdc')
    for i, (name, pairs) in enumerate(zip('AB', COVERED, strict=True)):
        x = 10 + 350 * i
        s.rect(x, 48, 330, 130, CREAM, DARK, 2, r=6)
        s.text(x + 165, 34, name, size=24, bold=True)
        s.text(x + 165, 121, t['or_'], size=22)
        for a, pair in zip((x + 8, x + 195), pairs, strict=True):
            for j, digit in enumerate(pair):
                slate(s, a + 65 * j, 80, digit, 62, 64, cover=digit is None)
    s.save('10', lang, t['leaves'])


both(draw, TEXT)
