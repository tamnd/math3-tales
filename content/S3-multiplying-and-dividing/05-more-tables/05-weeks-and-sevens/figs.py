"""Pictures of S3 5.5: a calendar with seven rows of seven boxes, and one carrot for each morning.

ROWS, WEEK, KNOWN and the signs are the data. A box is (row, day).
"""
import kit
from landing import CREAM, DARK, INK, duck
from market import cloth, donkey, guest, label
from sheet import Sheet, both

ROWS, WEEK, KNOWN = 7, 7, 5
SIGNS = {3: 'chick', 4: 'duck', 7: 'flag'}                        # at the end of these rows
assert 3 * WEEK == 21 and 4 * WEEK == 28                           # the days of a hen's egg and of a duck's egg
assert KNOWN * WEEK + (ROWS - KNOWN) * WEEK == 35 + 14 == ROWS * WEEK == 49 and (ROWS + 1) * WEEK == 56
ORANGE, LEAF = '#e8792b', '#4f8a5b'


def chick(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M-4 8 v6 h4 M4 8 v6 h4" fill="none" stroke="#c9741f"/><circle cy="2" r="10" fill="#f5d547"/><circle cx="5" cy="-9" r="7" fill="#f5d547"/>'
            f'<path d="M11 -10 l6 2 l-6 3 Z" fill="#e58a2e"/><circle cx="7" cy="-11" r="1.3" fill="{INK}" stroke="none"/></g>')


def flag(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><path d="M-9 15 V-15" stroke-width="3.4"/><path d="M-8 -14 H13 L7 -7 L13 0 H-8 Z" fill="#cf4a3c"/></g>'


def sign(kind, x, y, k):
    return chick(x, y, k) if kind == 'chick' else duck(x, y + 13 * k, .42 * k) if kind == 'duck' else flag(x, y, k)


def cross(s, x, y, size):
    a = size * .27
    s.path(f'M{x - a:.1f} {y - a:.1f} L{x + a:.1f} {y + a:.1f} M{x + a:.1f} {y - a:.1f} L{x - a:.1f} {y + a:.1f}', stroke='#2f5d8c', width=size * .1, opacity=0, extra='stroke-linecap="round"')


def sheet_of_days(s, x, y, size, rows=ROWS, crosses=0, colours=None, signs=True, torn=False):
    """The calendar with its top left corner at (x, y). crosses: the number of crossed boxes. colours: one colour for each row. torn: the sheet goes on below."""
    w, h, p = WEEK * size, rows * size, size * .28
    if torn:
        edge = ' '.join(f'L{x + w + p - (w + 2 * p) * i / 14:.1f} {y + h + (20 if i % 2 else 9)}' for i in range(15))
        s.path(f'M{x - p} {y - p} H{x + w + p} {edge} Z', fill=CREAM, stroke=DARK, width=2)
    else:
        s.rect(round(x - p, 1), round(y - p, 1), round(w + 2 * p, 1), round(h + 2 * p, 1), CREAM, DARK, 2.4, r=4)
    at = lambda row, day: (x + (day - .5) * size, y + (row - .5) * size)
    for row in range(1, rows + 1):
        for day in range(1, WEEK + 1):
            a, b = at(row, day)
            s.rect(round(a - size / 2, 1), round(b - size / 2, 1), size, size, colours[row - 1] if colours else '#fff', '#5d7f99', 1.8)
            if signs and day == WEEK and row in SIGNS:
                s.add(sign(SIGNS[row], round(a, 1), round(b, 1), size / 42))
            if (row - 1) * WEEK + day <= crosses:
                cross(s, a, b, size)
    return at


def carrot(x, y, k=1.0, turn=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke-linejoin="round" stroke-linecap="round"><path d="M-4 -13 L-8 -25 M0 -14 V-28 M4 -13 L8 -25" stroke="{LEAF}" stroke-width="4"/>'
            f'<path d="M-7 -12 Q0 -18 7 -12 L1 24 Q0 27 -1 24 Z" fill="{ORANGE}" stroke="#8c3f0e" stroke-width="2"/></g>')


def bundle(x, y, k=1.0):
    """Seven carrots side by side, tied with a string."""
    return ''.join(carrot(x + (i - 3) * 16 * k, y, k) for i in range(WEEK)) + f'<path d="M{x - 57 * k:.1f} {y - 4 * k:.1f} H{x + 57 * k:.1f}" stroke="#5a3a1c" stroke-width="{3.4 * k:.1f}"/>'


def door(s, ground):
    """The door of the stable: planks and a floor of straw."""
    s.rect(0, 0, s.w, s.h, '#c99763')
    for x in range(0, s.w, 70):
        s.line(x, 0, x, ground, '#a5733f', 2)
    s.rect(0, ground, s.w, s.h - ground, '#e3c673')
    s.line(0, ground, s.w, ground, DARK, 2.4)


TEXT = {
    'en': dict(lines=['5 × 7 = 35', '6 × 7 = 42', '7 × 7 = 49', '8 × 7 = 56'], two='2 × 7 = 14',
               t1='A sheet with seven rows of seven boxes hangs on the stable door. At the end of the third row is a chick, after the fourth a duck, after the seventh a flag. The donkey looks at it',
               t2='The first four rows of the sheet, with a chick at the end of the third row and a duck at the end of the fourth',
               t3='A page of a notebook: 5 times 7 is 35, 6 times 7 is 42, then a yellow stain, and below it 8 times 7 is 56',
               t4='Alice stands beside eight bundles, each with seven carrots', t5="The sheet with five green rows and two yellow rows, and Alice's arm lies between them. 5 times 7 is 35, 2 times 7 is 14, 7 times 7 is 49",
               t6='All boxes of the sheet have a cross. The donkey stands in front of the last bundle of seven carrots, and Quin is beside it',
               t7='Seven rows of boxes, and a blue book covers the last row'),
    'vi': dict(lines=['7 × 5 = 35', '7 × 6 = 42', '7 × 7 = 49', '7 × 8 = 56'], two='7 × 2 = 14',
               t1='Tờ giấy có bảy hàng, mỗi hàng bảy ô, treo trên cửa chuồng lừa. Cuối hàng thứ ba có gà con, cuối hàng thứ tư có vịt, cuối hàng thứ bảy có lá cờ. Con lừa đứng nhìn',
               t2='Bốn hàng đầu của tờ lịch, cuối hàng thứ ba có gà con, cuối hàng thứ tư có vịt',
               t3='Một trang vở: 7 nhân 5 bằng 35, 7 nhân 6 bằng 42, rồi một vết vàng, bên dưới là 7 nhân 8 bằng 56',
               t4='Alice đứng cạnh tám bó cà rốt, mỗi bó bảy củ', t5='Tờ lịch có năm hàng xanh và hai hàng vàng, cánh tay Alice đặt ở giữa. 7 nhân 5 bằng 35, 7 nhân 2 bằng 14, 7 nhân 7 bằng 49',
               t6='Ô nào trên tờ lịch cũng có dấu chéo. Con lừa đứng trước bó cà rốt cuối cùng có bảy củ, bác Quin đứng bên cạnh',
               t7='Bảy hàng ô vuông, quyển sách xanh che mất hàng cuối'),
}


def draw(lang, t, num):
    s = Sheet(700, 390)
    door(s, 330)
    sheet_of_days(s, 60, 34, 42)
    s.add(donkey(560, 372, 1.75, -1))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 260)
    cloth(s)
    sheet_of_days(s, 168, 28, 50, rows=4, torn=True)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 300)
    cloth(s)
    s.rect(160, 18, 380, 264, '#fffdf7', DARK, 2.6, r=6)
    for i in range(4):
        s.line(160, 86 + 60 * i, 540, 86 + 60 * i, '#b9cfe0', 2)
    s.line(206, 18, 206, 282, '#e3a59c', 2)
    for i, words in enumerate(t['lines']):
        if i != 2:
            s.text(365, 74 + 60 * i, words, size=36, bold=True)
    s.path('M222 176 Q232 158 290 164 Q340 150 400 162 Q470 152 506 172 Q522 196 498 210 Q440 220 380 210 Q320 222 262 212 Q214 210 222 176 Z', fill='#f2c230', stroke='#c8921a', width=2.4)
    s.path('M262 180 Q300 172 330 178', stroke='#fbe48c', width=6, opacity=0, extra='stroke-linecap="round"')
    s.save('03', lang, t['t3'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#e3c673')
    for n in range(ROWS + 1):
        s.add(bundle(238 + 126 * (n % 4), 88 + 130 * (n // 4), 1.02))
    s.add(kit.person('alice', 78, 276, 1.6, 1, 20))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 370)
    cloth(s)
    size = 44
    sheet_of_days(s, 50, 32, size, colours=['#d3e7c8'] * KNOWN + ['#f9df94'] * (ROWS - KNOWN))
    for first, last, words in ((0, KNOWN, t['lines'][0]), (KNOWN, ROWS, t['two'])):
        a, b = 32 + first * size + 4, 32 + last * size - 4
        s.path(f'M378 {a} H390 V{b} H378 M390 {(a + b) / 2} H404', stroke=INK, width=3.4, opacity=0)
        label(s, 496, (a + b) / 2, words, 26, 176)
    s.arrow(540, 166, 556, 190, INK, 3)
    s.arrow(540, 272, 556, 244, INK, 3)
    label(s, 574, 217, t['lines'][2], 30, 196)
    cut = 32 + KNOWN * size                                        # Alice's arm, just below the fifth row
    s.path(f'M262 {cut - 4} q10 -20 20 -17 q7 3 -2 20 Z', fill=kit.SKIN, stroke=DARK, width=2, opacity=1)
    s.path(f'M238 {cut - 9} H300 q9 1 8 5 q9 1 7 6 q5 5 -5 7 q0 6 -12 5 H238 Z', fill=kit.SKIN, stroke=DARK, width=2, opacity=1)
    s.path(f'M308 {cut - 4} H284 M314 {cut + 2} H286 M310 {cut + 9} H284', stroke=DARK, width=1.4, opacity=0)
    s.path(f'M-10 {cut - 15} Q120 {cut - 17} 236 {cut - 13} V{cut + 18} Q110 {cut + 26} -10 {cut + 42} Z', fill='#d9a41c', stroke=DARK, width=2.2, opacity=1)
    s.rect(232, cut - 15, 14, 35, '#f2d27a', DARK, 2, r=4)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 390)
    door(s, 330)
    sheet_of_days(s, 40, 30, 40, crosses=ROWS * WEEK)
    s.add(donkey(560, 360, 1.25, -1), guest('quin', 650, 372, 1.45, -1, -20), bundle(402, 352, .95))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#cfe2e3')
    sheet_of_days(s, 210, 24, 40, signs=False)
    s.rect(180, 24 + 6 * 40 + 2, 340, 60, '#3f78b5', INK, 2.4, r=5)
    s.line(194, 24 + 6 * 40 + 12, 506, 24 + 6 * 40 + 12, '#fff', 2)
    s.save('07', lang, t['t7'])


both(draw, TEXT)
