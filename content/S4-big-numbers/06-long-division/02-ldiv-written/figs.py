"""The pictures of S4 6.2: 952 peppermints for four boats, what Sorrel shouts in the fog, and the log that grows line by line. The rounds come from pier.steps."""
import sys
from pathlib import Path

import kit
from landing import BOATS, boat, foam
from lighthouse import bubble, guest, mint, packs, quay, roll, room, tin
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from pier import open_tin, page, steps, written  # noqa: E402

N, D = 952, 4
FOUR = tuple(BOATS)[:D]
ROUNDS = steps(N, D)
assert [r[1:] for r in ROUNDS] == [(9, 2, 8, 1), (15, 3, 12, 3), (32, 8, 32, 0)]

TEXT = {
    'en': dict(shout=('TWO EACH!', 'EIGHT GONE!'), low=('open',), fog='Four boats in thick fog; on the quay stands the harbour master and shouts: two each, eight gone', all='Nine tins, five rolls and two single peppermints',
               one='At the left four times two tins, an opened tin with ten rolls and five more rolls; at the right the first lines of the log', two='At the left four times three rolls, three times ten peppermints and two more; at the right the log with more lines',
               four='Four boats, and before them on the quay lie four single peppermints', log='The whole page of the log: 952 divided by 4, line by line, with the quotient 238', voice='In the harbour house the harbour master whispers the word open and points to the window, where Alice stands; Oliver looks into a tin',
               home='The start of a written division of 354 by 2, and beside it two empty plates'),
    'vi': dict(shout=('CHIA! MỖI THUYỀN HAI!', 'NHÂN! HẾT TÁM!', 'TRỪ! CÒN MỘT!'), low=('mở ra',), fog='Bốn chiếc thuyền trong sương mù dày đặc; trên bến bà trưởng bến hô to: Chia, mỗi thuyền hai, nhân, hết tám, trừ, còn một', all='Chín hộp, năm thỏi và hai viên kẹo lẻ',
               one='Bên trái là bốn phần, mỗi phần hai hộp, một hộp đã mở với mười thỏi, cạnh đó năm thỏi nữa; bên phải là những dòng đầu của sổ bến', two='Bên trái là bốn phần, mỗi phần ba thỏi, rồi ba nhóm mười viên và hai viên nữa; bên phải sổ bến đã thêm dòng',
               four='Bốn chiếc thuyền, phía trước trên bến có bốn viên kẹo lẻ', log='Cả trang sổ bến: 952 chia cho 4, từng dòng một, thương là 238', voice='Trong nhà trưởng bến, bà trưởng bến thì thào hai chữ mở ra và chỉ tay về phía cửa sổ, nơi Alice đang đứng; Oliver ngó vào một cái hộp',
               home='Phép chia 354 cho 2 vừa mới đặt tính, bên cạnh là hai cái đĩa trống'),
}


def log(s, lang, stop, x=424, y=18, w=258, h=404, size=36, cell=33):
    """The page beside the things, stopped after so many strokes."""
    page(s, x, y, w, h)
    return written(s, lang, N, D, x + (22 if lang == 'vi' else 30), y + (62 if lang == 'vi' else 104), stop, cell, size)


def fog(s, bottom):
    s.rect(0, 0, 700, bottom, '#e9eef0', opacity=.62)
    for x, y, rx in ((110, 60, 190), (420, 120, 210), (600, 50, 190), (270, 185, 240), (620, 190, 190)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="26" fill="#fff" opacity=".55"/>')


def draw(lang, t, num):
    # 1: fog
    s = Sheet(700, 420)
    quay(s, 210, door_at=None)
    for name, x in zip(FOUR, (290, 400, 510, 620), strict=True):
        s.add(boat(name, x, 168, 0, .9), foam(x, 168, 48))
    fog(s, 202)
    s.add(guest('sorrel', 120, 400, 1.5, 1, -50))
    for x, y, rx, ry in ((60, 400, 190, 26), (210, 372, 160, 16), (30, 330, 90, 14), (470, 396, 260, 24)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f4f7f8" opacity=".82"/>')
    bubble(s, 226, 206 if lang == 'vi' else 216, 440, 132 if lang == 'vi' else 108, (146, 256), t['shout'], 28 if lang == 'vi' else 34, shout=True)
    s.save('01', lang, t['fog'])

    # 2: what there is to share
    s = Sheet(700, 240)
    s.rect(0, 0, 700, 240, '#e6ddcd')
    packs(s, 70, 226, 0, *map(int, str(N)), 1, 54)
    s.save('02', lang, t['all'])

    # 3: the tins. At the left the things, at the right the lines
    s = Sheet(700, 440)
    s.rect(0, 0, 700, 440, '#e6ddcd')
    _, now, q, product, rest = ROUNDS[0]
    for b in range(D):
        for i in range(q):
            s.add(tin(54 + 98 * b, 78 + 50 * i, .8))
    assert D * q == product and product + rest == now
    s.line(20, 150, 404, 150, '#a8977a', 2.5, '8 7')
    s.add(open_tin(92, 218, 1.05))
    for i in range(10 * rest):
        s.add(roll(54 + 86 * (i % 2), 420 - 40 * (i // 2), .86))
    for i in range(5):
        s.add(roll(330, 420 - 40 * i, .86))
    assert 10 * rest + 5 == ROUNDS[1][1]
    log(s, lang, 4)
    s.save('03', lang, t['one'])

    # 4: the rolls
    s = Sheet(700, 440)
    s.rect(0, 0, 700, 440, '#e6ddcd')
    _, now, q, product, rest = ROUNDS[1]
    for b in range(D):
        for i in range(q):
            s.add(roll(58 + 98 * b, 52 + 36 * i, .9))
    assert D * q == product and product + rest == now
    s.line(20, 150, 404, 150, '#a8977a', 2.5, '8 7')
    for g in range(rest):
        s.rect(26 + 106 * g, 186, 92, 226, '#7dbb92', '#256b40', 2.4, r=6)
        for i in range(10):
            s.add(mint(52 + 106 * g + 40 * (i % 2), 226 + 42 * (i // 2), 1.3))
    for i in range(2):
        s.add(mint(374, 352 + 42 * i, 1.3))
    assert 10 * rest + 2 == ROUNDS[2][1]
    log(s, lang, 8)
    s.save('04', lang, t['two'])

    # 5: four boats, four singles
    s = Sheet(700, 330)
    quay(s, 220, door_at=None)
    for name, x in zip(FOUR, (100, 266, 432, 598), strict=True):
        s.add(boat(name, x, 166, 0, 1.2), foam(x, 168, 60))
    fog(s, 212)
    left = 32 - 7 * D
    assert left == D == 4
    for i in range(left):
        s.add(mint(290 + 40 * i, 296, 1.5))
    s.save('05', lang, t['four'])

    # 6: the whole page
    s = Sheet(700, 640 if lang == 'en' else 400)
    s.rect(0, 0, 700, s.h, '#dcbb8c')
    page(s, 150, 24, 400, s.h - 54)
    at = written(s, lang, N, D, 222 if lang == 'en' else 184, 150 if lang == 'en' else 106, None, 52 if lang == 'en' else 48, 54)
    assert at['bottom'] < s.h - 40
    s.save('06', lang, t['log'])

    # 7: the morning after
    s = Sheet(700, 420)
    room(s, None, 250, (560, 140))
    s.add(guest('sorrel', 300, 400, 1.5, 1, 14), kit.person('oliver', 96, 404, 1.45, 1, -12), kit.person('alice', 596, 404, 1.45, 1, 50))
    s.add(open_tin(170, 334, .9))
    bubble(s, 336, 132, 104, 44, (322, 254), t['low'], 20)
    s.save('07', lang, t['voice'])

    # 8: at home
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#d6e3cf')
    page(s, 24, 24, 290, 244)
    written(s, lang, 354, 2, 62 if lang == 'en' else 42, 120, 0, 44 if lang == 'en' else 36, 46 if lang == 'en' else 42)
    assert steps(354, 2)[0][2:] == (1, 2, 1)
    for x in (424, 600):
        s.add(f'<ellipse cx="{x}" cy="150" rx="80" ry="62" fill="#fff" stroke="#3b3a36" stroke-width="2.4"/><ellipse cx="{x}" cy="150" rx="57" ry="42" fill="none" stroke="#b9c4c9" stroke-width="2"/>')
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
