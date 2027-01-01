"""Pictures of the workshop of S3 Chapter 5: a tray that grows, the board of the game, the curtain with facts, the puzzles and the next door.

Each number in a picture comes from the data here, and sums.py tests the same numbers.
"""
from landing import CREAM, DARK, INK, WOOD
from market import LIGHT, cloth, donkey, egg, gosling, guest, hooks, label, market_goose, tray, yard
from sheet import Sheet, both

BOARD = [[81, 18, 36, 63, 49], [9, 0, 12, 56, 32], [48, 64, 27, 42, 4], [54, 16, 0, 21, 24], [14, 28, 72, 8, 6]]     # 0 is a china egg
FACTORS = [2, 3, 4, 6, 7, 8, 9]
MOVES = [(3, 9), (3, 4), (3, 6), (3, 8), (2, 8), (6, 8)]                 # one arrow moves each time, and the last pair is the question of picture 3
assert all(set(a) & set(b) for a, b in zip(MOVES, MOVES[1:], strict=False))
COVERED = {(r, c): ('bean', 'button')[i % 2] for i, (a, b) in enumerate(MOVES[:-1]) for r, row in enumerate(BOARD) for c, n in enumerate(row) if n == a * b}
assert {a * b for a in FACTORS for b in FACTORS} == {n for row in BOARD for n in row if n} and sum(row.count(0) for row in BOARD) == 2
WAGONS, GONE = 7, (4, 1, 1)                                        # wagon, cart, side of the wheel that is not there
CROSSES = 5 * 7 + 4
LABELS = [18, 36, 45, 56, 63]
STACKS, EACH = 6, 6
LEAVES = 20                                                        # the heap of the next chapter
ORANGE, PALE, GREEN = '#e8792b', '#f7e3ad', '#7ba06f'



def bean(x, y, k=1.0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{11 * k:.1f}" ry="{15 * k:.1f}" fill="#b5452f" stroke="{INK}" stroke-width="2"/><path d="M{x - 3} {y - 6} q-2 5 0 10" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'


def button(x, y, k=1.0):
    return f'<circle cx="{x}" cy="{y}" r="{15 * k:.1f}" fill="#6f9fc9" stroke="{INK}" stroke-width="2"/>' + ''.join(f'<circle cx="{x + a}" cy="{y + b}" r="2.4" fill="{INK}"/>' for a in (-4, 4) for b in (-4, 4))


def cart_from_above(s, x, y, sides=(-1, 1)):
    """A cart of tale 5.1 from above. sides: where it still has a wheel."""
    s.path(f'M{x - 9} {y - 24} V{y - 50} M{x + 9} {y - 24} V{y - 50}', stroke=DARK, width=5, opacity=0, extra='stroke-linecap="round"')
    s.line(x - 30, y, x + 30, y, DARK, 6)
    for side in sides:
        s.rect(x + side * 30 - 6, y - 22, 12, 44, '#4a3420', '#2f2013', 2, r=5)
        s.path(f'M{x + side * 30 - 4} {y - 13} h8 M{x + side * 30 - 4} {y} h8 M{x + side * 30 - 4} {y + 13} h8', stroke=LIGHT, width=2.4, opacity=0)
    s.rect(x - 18, y - 25, 36, 50, WOOD, DARK, 2.6, r=3)
    s.path(f'M{x - 5} {y - 24} v48 M{x + 6} {y - 24} v48', stroke=DARK, width=1.4, opacity=0)


def stool(x, y, k=1.0, colour=WOOD, third=PALE, up=False):
    """A stool of tale 5.3 with three legs. up: it lies on its seat with its legs in the air."""
    feet = ((-14, -28), (14, 28), (0, 0))
    top = -12 if up else -62
    seat = f'<path d="M-33 {top} v8 A33 11 0 0 0 33 {top + 8} V{top} Z" fill="{colour}" stroke="{DARK}" stroke-width="2.4"/><ellipse cy="{top}" rx="33" ry="11" fill="{colour}" stroke="{DARK}" stroke-width="2.4"/>'
    bars = ''
    for i, (a, b) in enumerate(feet):
        y1, y2 = (-12 + (4 if i == 2 else -2), -64 + (6 if i == 2 else 0)) if up else (-50, -5 + (6 if i == 2 else 0))
        bars += f'<path d="M{a} {y1} L{b} {y2}" stroke="{DARK}" stroke-width="11"/><path d="M{a} {y1} L{b} {y2}" stroke="{third if i == 2 else colour}" stroke-width="6.4"/>'
    return f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round">' + (seat + bars if up else bars + seat) + '</g>'


def leaf(x, y, turn):
    return f'<g transform="translate({x} {y}) rotate({turn})"><path d="M0 16 Q-24 4 -14 -12 Q-4 -24 4 -14 Q22 -14 16 4 Q12 14 0 16 Z" fill="#8fc07a" stroke="#4a7a3c" stroke-width="2"/><path d="M0 14 L2 -10 M1 2 L-9 -6 M1 2 L10 -6" fill="none" stroke="#dff0d2" stroke-width="2"/></g>'


TEXT = {
    'en': dict(ask='6 × 8 = ?', fact=lambda n, c: f'{n} × {c}',
               t1='Quin stands close to the ear of her donkey. Above them hangs a label with 6 times 8 and a question mark',
               t2='A label with 6 times 8 and a question mark. Below it is a tray with six rows of ten nests. Four nests in each row are full, and six are empty',
               t3='A board with five rows of five fields. There are 23 numbers and two china eggs on it, and three beans and two buttons lie on some numbers. Below it two markers lie on 6 and on 8 in a strip of numbers',
               t4='An open paper curtain with the facts from 3 times 2 to 9 times 2, beside them from 3 times 4 to 9 times 4, and then the eights, where four results are missing',
               t5='Seven wagons from above, each made of two carts. One wheel is missing', t6='A paper curtain that is open once, with five rows and four dots in each row, and something is still folded behind it',
               t7='Five labels: 18, 36, 45, 56, 63', t8='A piece of a calendar with five full rows of crosses and four crosses in the sixth row. The right edge of the sixth row is torn away',
               t9='Six brown stools stand in a row. On five of them a green stool lies upside down, and on the last one there is none',
               t10='Six empty baskets hang on hooks. Below them a goose and four goslings stand beside a heap of 20 cabbage leaves'),
    'vi': dict(ask='8 × 6 = ?', fact=lambda n, c: f'{c} × {n}',
               t1='Bác Quin đứng sát tai con lừa. Phía trên treo tấm nhãn ghi 8 nhân 6 và dấu hỏi',
               t2='Tấm nhãn ghi 8 nhân 6 và dấu hỏi. Bên dưới là khay trứng có sáu hàng, mỗi hàng mười ổ. Mỗi hàng có bốn ổ đầy và sáu ổ trống',
               t3='Bàn cờ có năm hàng, mỗi hàng năm ô, gồm 23 số và hai quả trứng sứ. Ba hạt đậu và hai chiếc cúc nằm trên vài số. Bên dưới, hai quân đánh dấu nằm ở số 6 và số 8 trên dải số',
               t4='Tấm rèm giấy mở rộng, ghi các phép nhân từ 2 nhân 3 đến 2 nhân 9, cạnh đó từ 4 nhân 3 đến 4 nhân 9, rồi đến nhân với 8, còn thiếu bốn kết quả',
               t5='Bảy chiếc xe dài nhìn từ trên xuống, mỗi chiếc gồm hai xe kéo. Có một bánh xe bị mất', t6='Tấm rèm giấy đã mở một lần có năm hàng, mỗi hàng bốn chấm tròn, phía sau vẫn còn phần gập',
               t7='Năm tấm nhãn: 18, 36, 45, 56, 63', t8='Một mảnh tờ lịch có năm hàng kín dấu chéo và bốn dấu chéo ở hàng thứ sáu. Phần còn lại đã bị xé mất',
               t9='Sáu chiếc ghế nâu xếp một hàng. Trên năm chiếc có ghế xanh nằm úp, trên chiếc cuối không có',
               t10='Sáu chiếc giỏ trống treo trên móc. Bên dưới, cô ngỗng và bốn ngỗng con đứng cạnh một đống 20 lá bắp cải'),
}


def draw(lang, t, num):
    s = Sheet(700, 350)
    yard(s, 220)
    s.add(donkey(470, 332, 1.5, -1), guest('quin', 258, 340, 1.5, 1, 14))
    label(s, 420, 44, t['ask'], 36)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 390)
    cloth(s)
    label(s, 350, 42, t['ask'], 32)
    tray(s, 350, 224, 6, 10, 1.04, {(row, column) for row in range(1, 7) for column in range(1, 5)}, dot=False)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 470)
    cloth(s)
    size, x0, y0 = 66, 185, 24
    for r, row in enumerate(BOARD):
        for c, n in enumerate(row):
            x, y = x0 + c * size, y0 + r * size
            s.rect(x, y, size, size, '#fffdf7' if (r + c) % 2 else '#f6e7c6', DARK, 2)
            if n:
                s.text(x + size / 2, y + size / 2 + (10 if (r, c) not in COVERED else 24), str(n), size=28 if (r, c) not in COVERED else 20, bold=True)
            else:
                s.add(egg(x + size / 2, y + size / 2, 1.3, 'china'))
            if (r, c) in COVERED:
                s.add((bean if COVERED[r, c] == 'bean' else button)(x + size / 2, y + 23, 1.1))
    for i, n in enumerate(FACTORS):
        x = 161 + i * 54
        s.rect(x, 386, 54, 54, CREAM, INK, 2)
        s.text(x + 27, 423, str(n), size=27, bold=True)
        if n in (6, 8):
            s.path(f'M{x + 27} 394 l-11 -20 h22 Z', fill=ORANGE, stroke=INK, width=2)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 350)
    cloth(s)
    q, h, x0, y0 = 150, 42, 50, 28
    s.rect(x0, y0, 4 * q, 7 * h, '#fff', INK, 2.4)
    for i in (1, 2, 3):
        s.line(x0 + i * q, y0, x0 + i * q, y0 + 7 * h, '#8a8a8a' if i < 3 else '#d6d6d6', 2.4 if i < 3 else 1.6, '8 6')
    for i, n in enumerate(range(3, 10)):
        y = y0 + h * i + 29
        s.text(x0 + q / 2, y, f"{t['fact'](n, 2)} = {n * 2}", size=22, bold=True)
        s.text(x0 + q * 1.5, y, f"{t['fact'](n, 4)} = {n * 4}", size=22, bold=True)
        s.rect(x0 + q * 3 - 8, y - 29 + 3, 16, h - 6, '#fff')
        s.text(x0 + q * 3, y, f"{t['fact'](n, 8)} = {n * 8 if n <= 5 else '?'}", size=24, bold=True)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#e6d2a5')
    count = 0
    for n in range(1, WAGONS + 1):
        for row in (1, 2):
            sides = [side for side in (-1, 1) if (n, row, side) != GONE]
            count += len(sides)
            cart_from_above(s, 62 + 96 * (n - 1), 84 + 78 * (row - 1), sides)
    assert count == WAGONS * 4 - 1 == 27
    s.save('05', lang, t['t5'])

    s = Sheet(700, 300)
    cloth(s)
    c, x0, y0 = 50, 240, 20
    s.rect(x0 + 7, y0 + 8, 4 * c, 5 * c, '#dcdcd6', INK, 1.8)
    s.rect(x0, y0, 4 * c, 5 * c, '#fff', INK, 2.4)
    for a in range(5):
        for b in range(4):
            s.add(f'<circle cx="{x0 + (b + .5) * c}" cy="{y0 + (a + .5) * c}" r="11" fill="#2f5d8c"/>')
    s.line(x0 + 2 * c, y0, x0 + 2 * c, y0 + 5 * c, '#8a8a8a', 2.2, '7 5')
    s.save('06', lang, t['t6'])

    s = Sheet(700, 130)
    cloth(s)
    for i, n in enumerate(LABELS):
        label(s, 100 + 125 * i, 65, str(n), 42)
    s.save('07', lang, t['t7'])

    s = Sheet(700, 320)
    cloth(s)
    c, x0, y0 = 44, 196, 26
    s.path(f'M{x0 - 12} {y0 - 12} H{x0 + 7 * c + 12} V{y0 + 5 * c + 8} l-26 10 l-18 -6 l-30 14 l-22 -8 l-24 12 l-10 -4 L{x0 + 4 * c + 8} {y0 + 6 * c - 14} l-12 20 l-26 -6 l-30 10 l-34 -10 l-30 9 l-34 -7 L{x0 - 12} {y0 + 6 * c + 6} Z', fill=CREAM, stroke=DARK, width=2.2)
    for n in range(CROSSES):
        x, y = x0 + n % 7 * c, y0 + n // 7 * c
        s.rect(x, y, c, c, '#fff', '#5d7f99', 1.8)
        s.path(f'M{x + 11} {y + 11} L{x + 33} {y + 33} M{x + 33} {y + 11} L{x + 11} {y + 33}', stroke='#2f5d8c', width=4.4, opacity=0, extra='stroke-linecap="round"')
    s.save('08', lang, t['t8'])

    s = Sheet(700, 240)
    s.rect(0, 0, 700, 240, '#dff0f4')
    s.rect(0, 168, 700, 72, '#e6d2a5')
    for n in range(1, STACKS + 1):
        x = 75 + 110 * (n - 1)
        s.add(stool(x, 220, 1.2))
        if n < STACKS:
            s.add(stool(x, 145, 1.2, GREEN, GREEN, True))
    s.save('09', lang, t['t9'])

    s = Sheet(700, 330)
    yard(s, 250, False)
    hooks(s, 350, 20, (0,) * 6, .66)
    s.add(market_goose(95, 312, 1.1, 1), *(gosling(175 + 54 * i, 316, .9, 1) for i in range(4)))
    rows = (2, 3, 4, 5, 6)                                         # from the top of the heap to the ground
    assert sum(rows) == LEAVES
    s.add(*(leaf(530 + 42 * (i - (n - 1) / 2), 184 + 31 * r, (-25, 15, 40, -10, 30)[(i + 2 * r) % 5]) for r, n in enumerate(rows) for i in range(n)))
    s.save('10', lang, t['t10'])


both(draw, TEXT)
