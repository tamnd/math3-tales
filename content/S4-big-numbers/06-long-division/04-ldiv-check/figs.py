"""The pictures of S4 6.4: 757 peppermints go back into the crate, two notes that both seem to fit, and 50 buttons in four cups. The amounts are calculated."""
import sys
from pathlib import Path

from landing import BOATS, boat
from lighthouse import crate, guest, mint, quay, roll, room, tin
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from pier import captain, page, steps, written  # noqa: E402

N, D = 757, 4
EACH, REST = divmod(N, D)
NOTES = ((EACH, REST), (EACH - 1, REST + D))
assert NOTES == ((189, 1), (188, 5)) and all(D * q + r == N for q, r in NOTES)
FOUR = tuple(BOATS)[:D]

TEXT = {
    'en': dict(shares='Four equal heaps with one tin, eight rolls and nine single peppermints each; below them lies one more peppermint', notes='Two notes. On the first one stands 189 beside a boat and 1 beside a peppermint, on the second one 188 and 5',
               sums='Two sheets of paper: 4 times 189 is 756, and 756 plus 1 is an empty box; 4 times 188 is 752, and 752 plus 5 is an empty box', table='Four captains stand round a table, each with a sack marked 188; five peppermints lie on the table',
               log='The written division of 757 by 4 on the page of Alice; the quotient is 188, and 5 stands in the last line', end='In the sunshine the harbour master stands beside the crate; peppermint air comes out of her mouth', home='Four empty cups and fifty buttons'),
    'vi': dict(shares='Bốn phần bằng nhau, mỗi phần một hộp, tám thỏi và chín viên kẹo lẻ; bên dưới còn một viên nữa', notes='Hai tờ giấy. Tờ thứ nhất ghi 189 cạnh hình chiếc thuyền và 1 cạnh hình viên kẹo, tờ thứ hai ghi 188 và 5',
               sums='Hai tờ giấy: 189 nhân 4 bằng 756, 756 cộng 1 bằng ô trống; 188 nhân 4 bằng 752, 752 cộng 5 bằng ô trống', table='Bốn thuyền trưởng đứng quanh bàn, mỗi người có một túi ghi số 188; trên bàn có năm viên kẹo',
               log='Trang giấy của Alice: phép chia 757 cho 4, thương là 188, dòng cuối cùng là số 5', end='Trời nắng, bà trưởng bến đứng cạnh thùng kẹo; hơi bạc hà bay ra từ miệng bà', home='Bốn cái cốc rỗng và năm mươi cái khuy'),
}


def rain(s):
    """Rain behind the window of the room."""
    for i in range(16):
        x, y = 322 + (i * 29) % 62, 78 + (i * i * 13 + i * 31) % 62
        s.line(x, y, x - 4, y + 13, '#4f7f97', 2)


def draw(lang, t, num):
    # 1: what each captain brings back
    s = Sheet(700, 470)
    s.rect(0, 0, 700, 470, '#e6ddcd')
    digits = [int(c) for c in str(EACH)]
    for b in range(D):
        x = 92 + 172 * b
        s.rect(x - 80, 14, 160, 372, '#f4eee1', '#b8a98c', 2, r=10)
        for i in range(digits[0]):
            s.add(tin(x, 88 + 50 * i, .95))
        for i in range(digits[1]):
            s.add(roll(x - 37 + 74 * (i % 2), 134 + 36 * (i // 2), .74))
        for i in range(digits[2]):
            s.add(mint(x - 36 + 36 * (i % 3), 300 + 33 * (i // 3), 1.15))
    for i in range(REST):
        s.add(mint(350 + 40 * i, 444, 1.3))
    s.save('01', lang, t['shares'])

    # 2: two notes
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dcbb8c')
    for i, (q, r) in enumerate(NOTES):
        x, turn = 190 + 320 * i, (-3, 3)[i]
        s.add(f'<g transform="translate({x} 150) rotate({turn})"><rect x="-130" y="-120" width="260" height="240" rx="4" fill="#fffdf4" stroke="#3b3a36" stroke-width="2"/>{boat("red", -66, -32, 0, .8)}{mint(-66, 72, 1.7)}'
              + ''.join(f'<text x="46" y="{y}" text-anchor="middle" font-size="52" font-weight="700" fill="#2b2b2b">{words}</text>' for y, words in ((-28, q), (76, r))) + '</g>')
    s.save('02', lang, t['notes'])

    # 3: both poured back
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#dcbb8c')
    for i, (q, r) in enumerate(NOTES):
        x = 20 + 340 * i
        s.rect(x, 24, 320, 200, '#fffdf4', '#3b3a36', 2, r=4)
        first = f'{D} × {q} = {D * q}' if lang == 'en' else f'{q} × {D} = {D * q}'
        s.text(x + 24, 96, first, size=36, at='start', bold=True)
        s.text(x + 24, 176, f'{D * q} + {r} =', size=36, at='start', bold=True)
        s.rect(x + 206, 140, 90, 50, '#fff', '#c2410c', 3, r=5)
    s.save('03', lang, t['sums'])

    # 4: what Alice has left
    s = Sheet(700, 460)
    room(s, None, 236, (350, 110))
    rain(s)
    for i, name in enumerate(FOUR):
        s.add(captain(name, (70, 168, 532, 630)[i], (396, 412, 412, 396)[i], 1.5, 1 if i < 2 else -1, -30))
    s.rect(236, 322, 228, 18, '#b98f5e', '#8a6238', 2.4, r=4)
    for x in (252, 434):
        s.rect(x, 340, 14, 76, '#b98f5e', '#8a6238', 2.4)
    for i in range(NOTES[1][1]):
        s.add(mint(270 + 40 * i, 318, 1.4))
    for x in (62, 168, 532, 638):                                   # what each captain has already
        s.path(f'M{x - 13} 396 Q{x - 48} 412 {x - 38} 446 Q{x} 456 {x + 38} 446 Q{x + 48} 412 {x + 13} 396 Z', fill='#efe2c4', stroke='#8a6238', width=2.4)
        s.path(f'M{x - 20} 386 Q{x} 396 {x + 20} 386 L{x + 13} 398 H{x - 13} Z', fill='#efe2c4', stroke='#8a6238', width=2.4)
        s.text(x, 435, NOTES[1][0], size=27, bold=True)
    s.save('04', lang, t['table'])

    # 5: the page of Alice. In the last round she gave one too few
    c, now, q, product, rest = steps(N, D)[-1]
    wrong = [*steps(N, D)[:-1], (c, now, q - 1, product - D, rest + D)]
    assert ''.join(str(r[2]) for r in wrong) == '188' and wrong[-1][4] == 5 and now == 37
    s = Sheet(700, 640 if lang == 'en' else 400)
    s.rect(0, 0, 700, s.h, '#dcbb8c')
    page(s, 150, 24, 400, s.h - 54)
    at = written(s, lang, N, D, 222 if lang == 'en' else 184, 150 if lang == 'en' else 106, None, 52 if lang == 'en' else 48, 54, rounds=wrong)
    assert at['bottom'] < s.h - 40
    s.save('05', lang, t['log'])

    # 6: the next morning
    s = Sheet(700, 410)
    quay(s, 200, door_at=None)
    s.dot(96, 62, '#f5c842', 32)
    for name, x in zip(FOUR, (200, 330, 460, 590), strict=True):
        s.add(boat(name, x, 160, 0, .9))
    s.add(crate(180, 386, 1.35), guest('sorrel', 400, 388, 1.6, 1, -78))
    for i, (x, y) in enumerate(((456, 236), (492, 212), (532, 232))):
        s.path(f'M{x} {y} q12 -14 22 0 t22 0', stroke='#3f8f5b', width=3.4 - .5 * i, opacity=0, extra='stroke-linecap="round"')
    s.save('06', lang, t['end'])

    # 7: at home
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#d6e3cf')
    for i in range(4):
        x = 90 + 173 * i
        s.path(f'M{x - 52} 40 L{x - 38} 166 H{x + 38} L{x + 52} 40 Z', fill='#eef4f6', stroke='#3b3a36', width=2.4)
        s.add(f'<ellipse cx="{x}" cy="40" rx="52" ry="13" fill="#c9d6db" stroke="#3b3a36" stroke-width="2.4"/>')
    colours = ('#cf4a3c', '#3f78b5', '#edc03e', '#5f8f5b', '#8161ab')
    for i in range(50):
        x, y = 62 + 64 * (i % 10), 212 + 41 * (i // 10)
        s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="{colours[(i * 3 + i // 10) % 5]}" stroke="#3b3a36" stroke-width="2"/>' + ''.join(f'<circle cx="{x + u}" cy="{y}" r="2.4" fill="#3b3a36"/>' for u in (-4.5, 4.5)))
    s.save('07', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
