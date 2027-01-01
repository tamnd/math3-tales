"""The pictures of S4 6.3: 816 peppermints for eight boats, the bag with three pockets, and the 0 in the quotient. The rounds come from pier.steps."""
import sys
from pathlib import Path

import kit
from landing import foam
from lighthouse import guest, packs, quay, roll, room
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from pier import bag, captain, page, ship, steps, written  # noqa: E402

N, D = 816, 8
ROUNDS = steps(N, D)
assert [r[1:] for r in ROUNDS] == [(8, 1, 8, 0), (1, 0, 0, 1), (16, 2, 16, 0)] and 102 * D == N and 102 - 12 == 90

TEXT = {
    'en': dict(come='In the harbour house a captain in a purple coat holds out a piece of paper with the number 12 to the harbour master; on the table between them stands his bag, which is shut', all='Eight boats, and on the quay eight tins, one roll and six single peppermints',
               bag='A bag with three pockets: a tin is in the first one, nothing in the second one, two peppermints in the third one; beside it a piece of paper with the number 12', roll='Eight captains look at one roll of peppermints',
               log='The written division of 816 by 8; the middle digit of the quotient is an empty box', end='The bag with the three pockets; in the middle one is a piece of paper with the number 102', home='Six cards with 100, one with 10 and eight with 1; a box with ten more ones, six empty circles, and three open envelopes with the words hundreds, tens and ones',
               pockets=('hundreds', 'tens', 'ones')),
    'vi': dict(come='Trong nhà trưởng bến, một thuyền trưởng mặc áo tím chìa tờ giấy ghi số 12 cho bà trưởng bến; cái túi của ông để trên bàn giữa hai người, túi đang đóng', all='Tám chiếc thuyền; trên bến có tám hộp, một thỏi và sáu viên kẹo lẻ',
               bag='Một cái túi có ba ngăn: ngăn đầu có một hộp, ngăn thứ hai không có gì, ngăn thứ ba có hai viên kẹo; bên cạnh là tờ giấy ghi số 12', roll='Tám thuyền trưởng đứng quanh một thỏi kẹo',
               log='Phép chia 816 cho 8 đã đặt tính; chữ số ở giữa của thương là một ô trống', end='Cái túi ba ngăn; ở ngăn giữa có tờ giấy ghi số 102', home='Sáu thẻ 100, một thẻ 10 và tám thẻ 1; một khay có mười thẻ 1 nữa, sáu vòng tròn trống và ba phong bì mở, ghi trăm, chục và đơn vị',
               pockets=('trăm', 'chục', 'đơn vị')),
}
CARDS = {100: ('#bcd9e6', 62), 10: ('#cfe6c6', 50), 1: ('#fff3c9', 38)}


def paper(s, x, y, words, size=40, turn=0):
    w, h = size * 2.3, size * 1.7
    s.add(f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="#fffdf4" stroke="#3b3a36" stroke-width="2"/><text y="{size * .36:.1f}" text-anchor="middle" font-size="{size}" font-weight="700" fill="#2b2b2b">{words}</text></g>')


def draw(lang, t, num):
    # 1: an honest captain
    s = Sheet(700, 430)
    room(s, None, 250, (350, 120))
    s.add(guest('sorrel', 122, 412, 1.55, 1, -30), captain('purple', 578, 412, 1.6, -1, 24))
    s.rect(206, 314, 236, 16, '#b98f5e', '#8a6238', 2.4, r=4)
    for x in (222, 412):
        s.rect(x, 330, 14, 82, '#b98f5e', '#8a6238', 2.4)
    s.add(bag(318, 315, .44, shut=True))
    paper(s, 466, 238, 12, 36, -6)
    s.save('01', lang, t['come'])

    # 2: yesterday
    s = Sheet(700, 440)
    quay(s, 190, door_at=None)
    for i in range(D):
        x = 52 + 85 * i
        s.add(ship(i + 1, x, 150 + 8 * (i % 2), .76), foam(x, 150 + 8 * (i % 2), 38))
    packs(s, 120, 424, 0, *map(int, str(N)), 1, 54)
    s.save('02', lang, t['all'])

    # 3: the bag and the note
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#dcbb8c')
    s.add(bag(266, 340, 1.14))
    paper(s, 600, 190, 12, 54, 5)
    s.save('03', lang, t['bag'])

    # 4: one roll for eight
    s = Sheet(700, 420)
    quay(s, 170, door_at=None)
    names = ('red', 'blue', 'yellow', 'white', 'purple', 'pink')
    coats = ('#5f8f5b', '#d9822b')
    for i in range(D):
        k, look = 1.3, 1 if i < 4 else -1
        x, y = ((58, 136, 214, 286)[i], 300 + 92 * (i % 2)) if i < 4 else (700 - (58, 136, 214, 286)[i - 4], 300 + 92 * (i % 2))
        s.add(captain(names[i], x, y, k, look, -42) if i < 6 else kit.person(('officer', dict(coat=coats[i - 6], hair='#4a3a30', h=122)), x, y, k, look, -42))
    s.add(roll(350, 216, 1.25))
    s.save('04', lang, t['roll'])

    # 5: which digit belongs in the box?
    s = Sheet(700, 560 if lang == 'en' else 400)
    s.rect(0, 0, 700, s.h, '#dcbb8c')
    page(s, 150, 24, 400, s.h - 54)
    at = written(s, lang, N, D, 222 if lang == 'en' else 184, 150 if lang == 'en' else 106, None, 52 if lang == 'en' else 48, 54, boxes=(1,))
    assert at['bottom'] < s.h - 40
    s.save('05', lang, t['log'])

    # 6: a place for the paper
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dcbb8c')
    s.add(bag(350, 326, 1.14, N // D))
    s.save('06', lang, t['end'])

    # 7: at home, 618 for six
    s = Sheet(700, 560)
    s.rect(0, 0, 700, 560, '#d6e3cf')
    assert steps(618, 6)[1][2] == 0 and 618 // 6 == 103
    x, y = 30, 20
    for value, n in zip((100, 10, 1), (6, 1, 8), strict=True):
        colour, w = CARDS[value]
        if value == 10:
            x = 30
            y = 72
        for _ in range(n):
            s.rect(x, y, w, 38, colour, '#3b3a36', 2, r=5)
            s.text(x + w / 2, y + 27, value, size=22, bold=True)
            x += w + 12
        x += 22
    s.rect(24, 124, 520, 54, '#dcbb8c', '#8a6238', 3, r=7)            # the bank: ten more ones
    for i in range(10):
        s.rect(36 + 50 * i, 132, CARDS[1][1], 38, CARDS[1][0], '#3b3a36', 2, r=5)
        s.text(36 + 50 * i + CARDS[1][1] / 2, 159, 1, size=22, bold=True)
    for i in range(6):
        s.add(f'<circle cx="{74 + 110.4 * i:.1f}" cy="245" r="50" fill="#fffdf4" stroke="#3b3a36" stroke-width="2.2"/>')
    for i, (words, colour) in enumerate(zip(t['pockets'], ('#bcd9e6', '#cfe6c6', '#fff3c9'), strict=True)):
        x = 24 + 224 * i
        s.path(f'M{x} 382 L{x + 102} 316 L{x + 204} 382 Z', fill='#f1ead8', stroke='#3b3a36', width=2.2)
        s.rect(x, 382, 204, 150, colour, '#3b3a36', 2.2, r=4)
        s.path(f'M{x} 382 L{x + 102} 450 L{x + 204} 382', stroke='#3b3a36', width=1.8, opacity=0)
        s.text(x + 102, 500, words, size=32, bold=True)
    s.save('07', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
