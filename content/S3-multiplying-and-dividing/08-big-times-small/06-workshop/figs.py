"""The pictures of the workshop of S3 chapter 8: the donkey and his carrots, a tray to take apart, the dice game, cardboard racks, and the puzzles.

The data of each picture stand below, and the asserts hold the numbers of the text and of the answers.
"""
import runpy
from pathlib import Path

import kit
from market import CREAM, DARK, INK, cloth, donkey, egg, guest, label, tray, tray_size, yard
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'loading.py'))
crate, slate, sum_in_columns = (F[n] for n in 'crate slate sum_in_columns'.split())

BAGS, CARROTS = 3, 14
assert BAGS * CARROTS == 42 and str(BAGS * 1) + str(BAGS * 4) == '312'
TRAYS = ((3, 13), (4, 17), (5, 24), (3, 36))
assert [a * b for a, b in TRAYS] == [39, 68, 120, 108]
DICE = (2, 4, 6)
assert 100 - 2 * 46 == 8 and 4 * 26 - 100 == 4
EGGS = (10, 10, 6)
CRATES = (2, 2, 6)
assert CRATES[0] * (10 * CRATES[1] + CRATES[2]) == 52
PIECES = (5, 10, 3)
assert 5 * 13 == 65 == 5 * 10 + 5 * 3
assert [n for n in range(20, 30) if 4 * n == 96] == [24]
LOADS = ((3, 4, 2), (4, 3, 2))
assert [a * (10 * b + c) for a, b, c in LOADS] == [126, 128]

TEXT = {'en': dict(t1='Alice reads the number 312 aloud to the donkey. He stands quite straight. Behind him are three sacks of carrots', t2='Four long trays with their labels', t3='Three dice show 2, 4 and 6. Alice and Oliver each hold up a slate',
                   t4='Three racks of cardboard, each with a line in the middle', t5='Two open crates with the same eggs', t6='Three slates, each with a multiplication', t7='A tray in two pieces, with five rows, and four labels A, B, C, D',
                   t8='A sum in columns, and an egg lies on one digit', t9='Quin with three crates, and the donkey with four crates',
                   alice='2 × 46', oliver='4 × 26', sums=('4 × 19 = 76', '6 × 18 = 648', '5 × 31 = 155'), trays=[f'{a} × {b}' for a, b in TRAYS],
                   labels=('5 × 13', '5 × 10 + 3', '5 × 10 + 5 × 3', '5 × 103')),
        'vi': dict(t1='Alice đọc to số 312 cho chú lừa nghe. Chú đứng thật thẳng. Sau lưng chú có ba bao cà rốt', t2='Bốn chiếc khay dài, khay nào cũng có nhãn', t3='Ba con xúc xắc ra 2, 4 và 6. Alice và Oliver mỗi người giơ một tấm bảng con',
                   t4='Ba cái vỉ bằng bìa, cái nào cũng có một vạch ở giữa', t5='Hai cái thùng mở, trứng trong hai thùng như nhau', t6='Ba tấm bảng con, mỗi tấm ghi một phép nhân', t7='Một chiếc khay tháo thành hai khúc, có năm hàng, và bốn tấm nhãn A, B, C, D',
                   t8='Một phép nhân đặt theo cột, có quả trứng nằm đè lên một chữ số', t9='Bác Quin với ba cái thùng, chú lừa với bốn cái thùng',
                   alice='46 × 2', oliver='26 × 4', sums=('19 × 4 = 76', '18 × 6 = 648', '31 × 5 = 155'), trays=[f'{b} × {a}' for a, b in TRAYS],
                   labels=('13 × 5', '10 × 5 + 3', '10 × 5 + 3 × 5', '103 × 5'))}


def sack(s, x, y, words, k=1.0):
    """A sack with carrots that look out of it, and a label with their number."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round">'
    for a, b, turn in ((-26, -96, -20), (0, -104, 2), (26, -96, 22)):
        g += f'<g transform="translate({a} {b}) rotate({turn})"><path d="M0 -12 q-10 -14 -14 -26 M0 -12 q0 -16 0 -32 M0 -12 q10 -14 14 -26" fill="none" stroke="#4f8a5b" stroke-width="5" stroke-linecap="round"/><path d="M-12 -10 Q0 -20 12 -10 L8 30 H-8 Z" fill="#e8812c"/></g>'
    g += '<path d="M-38 -82 Q0 -72 38 -82 Q34 -66 46 -44 Q56 -14 42 0 H-42 Q-56 -14 -46 -44 Q-34 -66 -38 -82 Z" fill="#d9bf8c"/><path d="M-37 -72 Q0 -62 37 -72" fill="none" stroke="#a5401c" stroke-width="5"/></g>'
    s.add(g)
    label(s, x, y - 32 * k, words, 26, 54)


PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (-1, 1), (1, 1), (0, 0)], 6: [(-1, -1), (1, -1), (-1, 1), (1, 1), (-1, 0), (1, 0)]}


def die(x, y, n, size=66, turn=0):
    return (f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-size / 2}" y="{-size / 2}" width="{size}" height="{size}" rx="{size * .2}" fill="#fffdf7" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<circle cx="{a * size * .26}" cy="{b * size * .26}" r="{size * .095}" fill="#a5401c"/>' for a, b in PIPS[n]) + '</g>')


def card_rack(s, x, y, eggs):
    """A rack of cardboard, 560 wide, with its left end at x. A red line stands in its middle, so there are five eggs on each side."""
    s.rect(x, y, 560, 64, '#e9d5ae', DARK, 2.6, r=6)
    s.add(''.join(f'<ellipse cx="{x + 28 + 56 * i}" cy="{y + 33}" rx="17" ry="22" fill="{CREAM}" stroke="{DARK}" stroke-width="2.4"/>' for i in range(eggs)))
    s.line(x + 280, y + 2, x + 280, y + 62, '#a5401c', 5)


def draw(lang, t, num):
    # 1: the letter of the cook
    s = Sheet(760, 340)
    yard(s, 250)
    for i in range(BAGS):
        sack(s, 482 + 104 * i, 312, str(CARROTS), 1)
    s.add(donkey(330, 316, 1.3, -1), kit.person('alice', 70, 322, 1.6, 1, -14))
    s.add(f'<path d="M112 222 l40 -14 l16 52 l-40 14 Z" fill="#fffdf7" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/><path d="M122 230 l24 -8 M126 241 l24 -8 M129 252 l24 -8" stroke="#8a8a8a" stroke-width="2.4"/>')
    s.add(f'<path d="M62 24 H196 Q210 24 210 38 V90 Q210 104 196 104 H122 L92 138 L96 104 H62 Q48 104 48 90 V38 Q48 24 62 24 Z" fill="#fffdf7" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    s.text(129, 82, str(BAGS * 1) + str(BAGS * 4), size=50, bold=True)
    s.save('01', lang, t['t1'])

    # 2: the four trays of the play
    s = Sheet(900, 470)
    cloth(s)
    for (rows, columns), words, y in zip(TRAYS, t['trays'], (66, 164, 286, 400), strict=True):
        k = .44
        label(s, 82, y, words, 28, 112)
        tray(s, 152 + tray_size(rows, columns, k)[0] / 2, y, rows, columns, k, dot=False)
    s.save('02', lang, t['t2'])

    # 3: the game
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f0dfc0', 'none', 0, r=10)
    s.add(kit.person('alice', 70, 282, 1.7, 1, 8), kit.person('oliver', 630, 282, 1.55, -1, 8))
    slate(s, 218, 122, t['alice'], 180, 84, 42)
    slate(s, 482, 122, t['oliver'], 180, 84, 42)
    for x, n, turn in zip((254, 350, 446), DICE, (-8, 5, 12), strict=True):
        s.add(die(x, 238, n, turn=turn))
    s.save('03', lang, t['t3'])

    # 4: the racks of cardboard
    s = Sheet(700, 290)
    cloth(s)
    for i, n in enumerate(EGGS):
        card_rack(s, 70, 30 + 84 * i, n)
    s.save('04', lang, t['t4'])

    # 5: puzzle 1
    s = Sheet(700, 190)
    yard(s, 70, False)
    for i in range(CRATES[0]):
        s.add(crate(185 + 330 * i, 174, .86, *CRATES[1:]))
    s.save('05', lang, t['t5'])

    # 6: puzzle 2
    s = Sheet(700, 130)
    cloth(s)
    for i, words in enumerate(t['sums']):
        slate(s, 124 + 226 * i, 65, words, 200, 74, 30)
    s.save('06', lang, t['t6'])

    # 7: puzzle 3
    s = Sheet(700, 366)
    cloth(s)
    rows, a, b = PIECES
    k, gap = .84, 34
    w1, w2 = tray_size(rows, a, k)[0], tray_size(rows, b, k)[0]
    left = (700 - w1 - w2 - gap) / 2
    tray(s, left + w1 / 2, 125, rows, a, k, dot=False)
    tray(s, left + w1 + gap + w2 / 2, 125, rows, b, k, dot=False)
    for i, words in enumerate(t['labels']):
        x, y = 70 + 316 * (i % 2), 268 + 58 * (i // 2)
        s.text(x, y + 9, 'ABCD'[i], size=26, bold=True)
        label(s, x + 138, y, words, 24, 220)
    s.save('07', lang, t['t7'])

    # 8: puzzle 4
    s = Sheet(420, 290)
    cloth(s)
    s.rect(70, 16, 280, 258, '#fffdf7', '#8a8a8a', 2, r=6)
    sum_in_columns(s, 250, 88, '2 ', 4, 96, None, lang, 64)
    s.add(egg(250, 64, 1.75))
    s.save('08', lang, t['t8'])

    # 9: puzzle 5
    s = Sheet(760, 330)
    yard(s, 40, False)
    s.add(guest('quin', 72, 156, 1.0, 1), donkey(66, 312, .74))
    for (n, racks, loose), y in zip(LOADS, (156, 312), strict=True):
        for i in range(n):
            s.add(crate(228 + 146 * i, y, .41, racks, loose))
    s.save('09', lang, t['t9'])


both(draw, TEXT)
