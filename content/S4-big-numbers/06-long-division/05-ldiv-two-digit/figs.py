"""The pictures of S4 6.5: 936 peppermints for twelve boats, two tries for the rolls and two for the singles, and the list of the twelves. The rests are calculated."""
import sys
from pathlib import Path

import kit
from landing import DARK, WOOD, foam
from lighthouse import LEAF, mint, quay, roll
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from pier import page, ship, steps, written  # noqa: E402

N, D = 936, 12
ROUNDS = steps(N, D)
assert [r[1:] for r in ROUNDS] == [(93, 7, 84, 9), (96, 8, 96, 0)]
ROLLS = ROUNDS[0][1]
LAST, MISSING = ROLLS - 8 * (D - 1), 8 * D - ROLLS
assert (LAST, MISSING, ROUNDS[1][1] - 7 * D) == (5, 3, 12)

TEXT = {
    'en': dict(all='Twelve boats with the numbers 1 to 12; the last one is a small rowing boat without a sail', rolls='Ninety-three rolls of peppermints: nine groups of ten and three more', last='Before boat 11 lie eight rolls, before the small rowing boat of Professor Abel lie five; Oliver holds out his empty hand',
               six='Twelve boats; on the quay below each one lie seven rolls and seven single peppermints, and in front there is a row of twelve more peppermints', log='At the left a list with the numbers 12, 24, 36 and so on up to 108, 84 and 96 are marked; at the right the written division of 936 by 12 with the quotient 78',
               row='Professor Abel stands in his rowing boat; seven rolls and eight single peppermints lie on the quay before it', home='At the left a list of the twelves, in which only 12 and 24 are filled in; at the right the beginning of the written division of 168 by 12'),
    'vi': dict(all='Mười hai chiếc thuyền đánh số từ 1 đến 12; chiếc cuối cùng là thuyền chèo nhỏ không có buồm', rolls='Chín mươi ba thỏi kẹo: chín nhóm mười thỏi và ba thỏi nữa', last='Trước thuyền số 11 có tám thỏi, trước chiếc thuyền chèo nhỏ của giáo sư Abel có năm thỏi; Oliver chìa bàn tay không',
               six='Mười hai chiếc thuyền; trên bến trước mỗi thuyền có bảy thỏi và bảy viên kẹo lẻ, phía ngoài có một hàng mười hai viên kẹo nữa', log='Bên trái là bảng ghi các số 12, 24, 36 và tiếp tục đến 108, số 84 và 96 được tô màu; bên phải là phép chia 936 cho 12 đã đặt tính, thương là 78',
               row='Giáo sư Abel đứng trong thuyền chèo; phía trước trên bến có bảy thỏi và tám viên kẹo lẻ', home='Bên trái là bảng nhân với 12, mới điền 12 và 24; bên phải là phép chia 168 cho 12 vừa đặt tính'),
}


def rowboat(x, y, k=1.0, label=True, abel=False):
    """The rowing boat of Professor Abel, number 12: brown, two oars, no sail. Its water line is at y. abel: he stands in it."""
    who = kit.person('abel', 2, 16, .8, 1, -38) if abel else ''
    words = '<text y="13" text-anchor="middle" font-size="21" font-weight="700" fill="#2b2b2b" stroke="none">12</text>' if label else ''
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{who}<path d="M-38 -8 L-58 14 M38 -8 L58 14" stroke-width="4"/><path d="M-58 14 l-5 8 M58 14 l5 8" stroke-width="8"/>'
            f'<path d="M-44 -6 H44 Q36 20 20 20 H-20 Q-36 20 -44 -6 Z" fill="{WOOD}"/><path d="M-42 0 H42" stroke-width="1.4"/>{words}</g>')


def list_of(s, lang, x, y, marked=(), shown=range(1, 10), size=30):
    """The list of the twelves, in the order of the language."""
    for i in range(1, 10):
        line = y + 42 * (i - 1)
        words = f'{i} × {D} =' if lang == 'en' else f'{D} × {i} ='
        if i in marked:
            s.rect(x - 8, line - 30, 190, 39, '#cfe6c6', LEAF, 2, r=6)
        s.text(x + 108, line, words, size=size, bold=True, at='end')
        if i in shown:
            s.text(x + 172, line, i * D, size=size, bold=True, at='end')
        else:
            s.rect(x + 118, line - 27, 58, 33, '#fff', '#c2410c', 2, r=4)


def draw(lang, t, num):
    # 1: twelve boats
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 80, '#dff0f4')
    s.rect(0, 80, 700, 280, '#9dcbd8')
    for n in range(1, D):
        x, y = 62 + 115 * ((n - 1) % 6), 132 if n <= 6 else 292
        s.add(ship(n, x, y, 1.18, True), foam(x, y + 4, 54))
    s.add(rowboat(62 + 115 * 5, 292, .86), foam(62 + 115 * 5, 290, 50))
    s.save('01', lang, t['all'])

    # 2: all the rolls
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#e6ddcd')
    for n in range(ROLLS):
        group, i = divmod(n, 10)
        s.add(roll(40 + 138 * (group % 5) + 62 * (i % 2), 136 + 136 * (group // 5) - 25 * (i // 2), .62))
    s.save('02', lang, t['rolls'])

    # 3: the last boat
    s = Sheet(700, 430)
    quay(s, 210, door_at=None)
    s.add(ship(11, 170, 166, 1.4, True), foam(170, 170, 70), rowboat(520, 172, 1.15), foam(520, 170, 66))
    for x, n in ((118, 8), (468, LAST)):
        for i in range(n):
            s.add(roll(x + 104 * (i % 2), 394 - 42 * (i // 2), .98))
    s.add(kit.person('oliver', 340, 408, 1.35, 1, -10))
    s.save('03', lang, t['last'])

    # 4: too careful
    s = Sheet(700, 470)
    quay(s, 170, door_at=None)
    for n in range(1, D + 1):
        x, y = 34 + 57.4 * (n - 1), 132 + 10 * (n % 2)
        s.add((ship(n, x, y, .6, True) if n < D else rowboat(x, y, .46)), foam(x, y - 6, 26))
        for i in range(ROUNDS[0][2]):
            s.add(roll(x, 198 + 18 * i, .5))
        for i in range(7):                                   # one too few, so far
            s.add(mint(x - 11 + 22 * (i % 2) if i < 6 else x, 331 + 21 * (i // 2), .85))
    for i in range(ROUNDS[1][1] - 7 * D):
        s.add(mint(34 + 57.4 * i, 440, 1.25))
    s.save('04', lang, t['six'])

    # 5: the list and the log
    s = Sheet(700, 450)
    s.rect(0, 0, 700, 450, '#dcbb8c')
    s.rect(24, 24, 214, 398, '#fffdf4', '#3b3a36', 2, r=4)
    list_of(s, lang, 40, 64, marked=[r[2] for r in ROUNDS])
    page(s, 280, 24, 392, 398)
    at = written(s, lang, N, D, 322 if lang == 'en' else 308, 142 if lang == 'en' else 106, None, 52 if lang == 'en' else 46, 50)
    assert at['bottom'] < 420 and at['right'] < 666
    s.save('05', lang, t['log'])

    # 6: the share of the professor
    s = Sheet(700, 420)
    quay(s, 240, door_at=None)
    s.add(rowboat(190, 196, 1.45, abel=True), foam(190, 200, 84))
    for i in range(ROUNDS[0][2]):
        s.add(roll(120 + 112 * (i % 4), 394 - 46 * (i // 4), 1.05))
    for i in range(ROUNDS[1][2]):
        s.add(mint(560 + 36 * (i % 4), 388 - 40 * (i // 4), 1.15))
    s.save('06', lang, t['row'])

    # 7: at home
    s = Sheet(700, 450)
    s.rect(0, 0, 700, 450, '#d6e3cf')
    s.rect(24, 24, 214, 398, '#fffdf4', '#3b3a36', 2, r=4)
    list_of(s, lang, 40, 64, shown=(1, 2))
    page(s, 280, 24, 392, 398)
    assert [r[2] for r in steps(168, D)] == [1, 4]
    written(s, lang, 168, D, 322 if lang == 'en' else 308, 142 if lang == 'en' else 106, 0, 52 if lang == 'en' else 46, 50)
    s.save('07', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
