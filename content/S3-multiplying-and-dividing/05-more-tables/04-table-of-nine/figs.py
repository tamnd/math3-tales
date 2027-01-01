"""Pictures of S3 5.4: rows of ten nests, and the last egg of each row is of china.

ROWS, NESTS and the set of china eggs are the data. A nest is (row, number in the row).
"""
import kit
from landing import CREAM, DARK, INK, RUST, WOOD
from market import CHINA, cloth, donkey, egg, guest, hand, hen, label, nest, yard
from sheet import Sheet, both

ROWS, NESTS, MORE = 6, 10, 8
REAL = {rows: rows * NESTS - rows for rows in range(1, 11)}
assert (REAL[6], REAL[7], REAL[8]) == (54, 63, 72) and ROWS * NESTS - 1 == 59
PITCH = 50


def straw(x, y, kind='plain'):
    """One small nest from above with one egg."""
    teeth = ' '.join(f'M{x + a} {y + b} l{c} {d}' for a, b, c, d in ((-17, -10, -5, -4), (-19, 3, -6, 2), (-12, 15, -4, 5), (4, 18, 2, 5), (16, 10, 5, 4), (18, -5, 6, -2), (8, -17, 3, -5), (-6, -18, -2, -5)))
    return (f'<path d="{teeth}" stroke="#b08f3a" stroke-width="3" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="20" fill="#dcb95a" stroke="#8d6f26" stroke-width="2"/><circle cx="{x}" cy="{y}" r="15.5" fill="#604717"/>'
            + egg(x, y, .74, kind))


def rows_of_nests(s, x, y, rows, first=1, pitch=46):
    """Rows of ten nests on boards; (x, y) is the middle of the first nest. It returns at(row, number)."""
    for row in range(first, first + rows):
        yy = y + pitch * (row - first)
        s.rect(x - 30, yy + 15, PITCH * (NESTS - 1) + 60, 8, WOOD, DARK, 1.6, r=2)
        s.add(*(straw(x + PITCH * (n - 1), yy, 'china' if n == NESTS else 'plain') for n in range(1, NESTS + 1)))
    return lambda row, number: (x + PITCH * (number - 1), y + pitch * (row - first))


def wall(s, colour='#e3bd8a'):
    s.rect(0, 0, s.w, s.h, colour)
    for y in range(34, s.h, 46):
        s.line(0, y, s.w, y, '#cfa068', 1.6)


def slate(x, y, words, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><rect x="-58" y="-40" width="116" height="80" rx="5" fill="#33413d" stroke="{WOOD}" stroke-width="9"/><rect x="-63" y="-45" width="126" height="90" rx="7" fill="none" stroke="{DARK}" stroke-width="2"/>'
            f'<text y="17" font-family="Helvetica, Arial, sans-serif" font-size="48" font-weight="bold" text-anchor="middle" fill="#fff">{words}</text></g>')


def column(s, at, last, width=46):
    (x, y1), (_, y2) = at(1, NESTS), at(last, NESTS)
    for colour, w in ((CREAM, 8), (CHINA, 4.6)):
        s.rect(x - width / 2, y1 - 24, width, y2 - y1 + 49, 'none', colour, w, r=18)


def bean(x, y):
    return f'<ellipse cx="{x}" cy="{y}" rx="10" ry="14" fill="#b5452f" stroke="{INK}" stroke-width="2"/><path d="M{x - 3} {y - 6} q-2 5 0 10" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'


def button(x, y):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="#6f9fc9" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="10.500" fill="none" stroke="#31597f" stroke-width="1.6"/>' + ''.join(f'<circle cx="{x + a}" cy="{y + b}" r="2" fill="{INK}"/>' for a in (-3.5, 3.5) for b in (-3.5, 3.5))


TEXT = {
    'en': dict(ten='6 × 10 = 60', less='60 \u2212 6 = 54', nine='6 × 9 = 54',
               t1='A white hen beside her nest. In the nest lies an egg with a blue stripe, and two nests beside it hold plain eggs',
               t2='A row of ten nests. The last egg in the row has a blue stripe', t3='Six rows of ten nests, each with an egg. The last egg of each row has a blue stripe',
               t4='Oliver points up at a slate with the number 59. Beside him are the six rows of nests',
               t5='The six rows again with a frame round the last column. Beside them stands 6 times 10 is 60, 60 minus 6 is 54, 6 times 9 is 54',
               t6='Eight rows of ten nests, and a red line above the last two. Beside the sixth, the seventh and the eighth row stand 54, 63 and 72, and 72 is on the slate',
               t7='Quin holds the egg with the blue stripe between her two hands, and the donkey watches', t8='Four rows with nine beans and a blue button each'),
    'vi': dict(ten='10 × 6 = 60', less='60 \u2212 6 = 54', nine='9 × 6 = 54',
               t1='Cô gà mái trắng đứng cạnh ổ. Trong ổ có một quả trứng vằn xanh, hai ổ bên cạnh có trứng thường',
               t2='Một hàng mười ổ. Quả trứng cuối hàng có vằn xanh', t3='Sáu hàng, mỗi hàng mười ổ, ổ nào cũng có một quả trứng. Quả cuối mỗi hàng có vằn xanh',
               t4='Oliver chỉ lên tấm bảng ghi số 59. Bên cạnh là sáu hàng ổ gà',
               t5='Vẫn sáu hàng ấy, cột cuối được khoanh lại. Bên cạnh ghi 10 nhân 6 bằng 60, 60 trừ 6 bằng 54, 9 nhân 6 bằng 54',
               t6='Tám hàng, mỗi hàng mười ổ, có vạch đỏ phía trên hai hàng cuối. Cạnh hàng thứ sáu, thứ bảy, thứ tám ghi 54, 63 và 72, trên bảng cũng ghi 72',
               t7='Bác Quin ủ quả trứng vằn xanh giữa hai bàn tay, con lừa đứng nhìn', t8='Bốn hàng, mỗi hàng có chín hạt đậu và một chiếc cúc xanh'),
}


def draw(lang, t, num):
    s = Sheet(700, 300)
    wall(s)
    s.rect(0, 246, 700, 54, '#a97a48')
    s.line(0, 246, 700, 246, DARK, 3)
    for x, kind in ((120, 'plain'), (290, 'plain'), (460, 'china')):
        s.add(nest(x, 284, 0, 1.35), egg(x, 228, 1.2, kind, 12))
    s.add(hen(606, 288, 1.75, -1, 'white'))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 110)
    wall(s)
    rows_of_nests(s, 125, 52, 1)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 310)
    wall(s)
    rows_of_nests(s, 125, 38, ROWS)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 330)
    wall(s)
    s.rect(0, 296, 700, 34, '#a97a48')
    rows_of_nests(s, 212, 38, ROWS)
    s.add(slate(90, 80, str(ROWS * NESTS - 1)), kit.person('oliver', 78, 318, 1.3, 1, 75))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 310)
    wall(s)
    at = rows_of_nests(s, 40, 38, ROWS)
    column(s, at, ROWS)
    for y, words in ((66, t['ten']), (154, t['less']), (242, t['nine'])):
        label(s, 610, y, words, 24, 164)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 410)
    wall(s)
    at = rows_of_nests(s, 50, 38, MORE, pitch=48)
    for row in range(ROWS, MORE + 1):
        x, y = at(row, NESTS)
        s.line(x + 30, y, x + 76, y, INK, 2.4)
        label(s, x + 112, y, str(REAL[row]), 27)
    x, y = at(ROWS, 1)
    s.line(20, y + 25, 530, y + 25, RUST, 3, '9 6')
    s.add(slate(622, 92, str(REAL[MORE]), .9))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 350)
    yard(s, 220)
    s.add(donkey(500, 330, 1.2, -1), guest('quin', 250, 338, 1.5, 1, -48))
    a, b = hand('quin', 250, 338, 1.5, 1, -48)
    s.add(egg(a + 3, b - 23, 1.05, 'china'))
    s.path(f'M262 190 Q{a - 16:.1f} {b - 62:.1f} {a + 2:.1f} {b - 43:.1f}', stroke=CREAM, width=16, opacity=0, extra='stroke-linecap="round"')
    s.path(f'M262 190 Q{a - 16:.1f} {b - 62:.1f} {a + 2:.1f} {b - 43:.1f}', stroke='#5f7f86', width=12, opacity=0, extra='stroke-linecap="round"')
    for c in (b - 43, b - 2):
        s.add(f'<ellipse cx="{a + 3:.1f}" cy="{c:.1f}" rx="11" ry="7" fill="{kit.SKIN}" stroke="#d9a98a" stroke-width="1.5"/>')
    s.save('07', lang, t['t7'])

    s = Sheet(700, 210)
    cloth(s)
    for row in range(4):
        for n in range(NESTS):
            s.add((bean if n < NESTS - 1 else button)(80 + 60 * n, 36 + 46 * row))
    s.save('08', lang, t['t8'])


both(draw, TEXT)
