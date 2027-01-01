"""The pictures of S4 6.1: 936 peppermints for six boats. Each amount is drawn from the number, and the shares are calculated."""
import sys
from pathlib import Path

import kit
from landing import BOATS, boat, foam
from lighthouse import guest, mint, opened, packs, quay, roll, tin
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from pier import captain, open_tin, sitting, stars  # noqa: E402

TINS, ROLLS, MINTS, SIX = 9, 3, 6, tuple(BOATS)
assert len(SIX) == 6 and 100 * TINS + 10 * ROLLS + MINTS == 936
each_tin, left_tins = divmod(TINS, 6)
each_roll, left_rolls = divmod(10 * left_tins + ROLLS, 6)
each_mint, left_mints = divmod(10 * left_rolls + MINTS, 6)
assert (each_tin, left_tins, each_roll, left_rolls, each_mint, left_mints) == (1, 3, 5, 3, 6, 0)

TEXT = {
    'en': dict(all='Nine tins, three rolls and six single peppermints on the quay, with six boats behind them and the harbour master beside them', inside='An opened tin with ten rolls in it, and an opened roll with ten peppermints in it',
               stuck='Six boats with one peppermint before each of them, and Oliver holds three rolls', three='Six captains and three tins; the yellow captain sits on one of the tins', rolls='Three empty tins with ten rolls before each of them, and three more rolls beside them',
               share='The red boat, and before it one tin, five rolls and six single peppermints', night='Six boats far out on the water in the evening; the harbour master stands beside three empty tins', home='Three empty plates; below them four cards with 100, three with 10 and five with 1; in a box beside them ten cards with 10 and ten with 1'),
    'vi': dict(all='Chín hộp kẹo, ba thỏi kẹo và sáu viên kẹo lẻ trên bến; phía sau là sáu chiếc thuyền, bên cạnh là bà trưởng bến', inside='Một hộp đã mở, bên trong có mười thỏi, và một thỏi đã mở, bên trong có mười viên',
               stuck='Sáu chiếc thuyền, trước mỗi chiếc có một viên kẹo; Oliver ôm ba thỏi kẹo', three='Sáu thuyền trưởng và ba hộp kẹo; ông thuyền trưởng áo vàng ngồi lên một hộp', rolls='Ba hộp rỗng, trước mỗi hộp có mười thỏi kẹo, bên cạnh còn ba thỏi nữa',
               share='Chiếc thuyền đỏ, phía trước có một hộp, năm thỏi và sáu viên kẹo', night='Buổi tối, sáu chiếc thuyền ở ngoài khơi; bà trưởng bến đứng cạnh ba hộp rỗng', home='Ba cái đĩa trống; bên dưới có bốn thẻ 100, ba thẻ 10 và năm thẻ 1; trong khay bên cạnh có mười thẻ 10 và mười thẻ 1'),
}
CARDS = {100: ('#bcd9e6', 62), 10: ('#cfe6c6', 50), 1: ('#fff3c9', 38)}


def note(s, x, y, value):
    colour, w = CARDS[value]
    s.rect(x, y, w, 36, colour, '#3b3a36', 2, r=5)
    s.text(x + w / 2, y + 26, value, size=22, bold=True)
    return w


def fleet(s, y, k=.86, first=66, step=113):
    places = [first + step * i for i in range(6)]
    for name, x in zip(SIX, places, strict=True):
        s.add(boat(name, x, y, 0, k), foam(x, y, 46))
    return places


def draw(lang, t, num):
    # 1: everything on the quay
    s = Sheet(700, 470)
    quay(s, 200, door_at=None)
    fleet(s, 158)
    packs(s, 30, 448, 0, TINS, ROLLS, MINTS, 1, 40)
    s.add(guest('sorrel', 622, 448, 1.5, -1, 20))
    s.save('01', lang, t['all'])

    # 2: what is in a tin and in a roll
    s = Sheet(700, 370)
    s.add(tin(112, 150, 1.6), opened('tin', 440, 172, 1.2), roll(112, 302, 1.5), opened('roll', 440, 352, 1.2))
    for y in (104, 282):
        s.arrow(196, y, 246, y, kit.INK, 4, head=16)
    s.save('02', lang, t['inside'])

    # 3: the small ones first
    s = Sheet(700, 420)
    quay(s, 200, door_at=None)
    for x in fleet(s, 158):
        s.add(mint(x, 236, 1.5))
    s.add(kit.person('oliver', 330, 408, 1.35, 1, 8))
    for i in range(ROLLS):
        s.add(roll(392, 356 - 30 * i, 1.05))
    s.save('03', lang, t['stuck'])

    # 4: six captains, three tins
    s = Sheet(700, 400)
    quay(s, 190, door_at=None)
    for i, name in enumerate(SIX):
        x, y, look = (56, 138, 246, 488, 566, 644)[i], 372 - 14 * (i % 2), 1 if i < 3 else -1
        s.add(sitting(name, x, y + 8, 1.35, look, -30) if name == 'yellow' else captain(name, x, y, 1.35, look, -40))
    for i in range(left_tins - 1):                       # the third one is under the yellow captain
        s.add(tin((376, 376)[i], (380, 308)[i], 1.3))
    s.save('04', lang, t['three'])

    # 5: thirty-three rolls
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e6ddcd')
    count = 0
    for b in range(left_tins):
        x = 24 + 190 * b
        s.add(open_tin(x + 76, 104, 1.25))
        for i in range(10):
            s.add(roll(x + 38 + 82 * (i % 2), 308 - 38 * (i // 2), .82))
            count += 1
    for i in range(ROLLS):
        s.add(roll(642, 308 - 38 * i, .82))
        count += 1
    assert count == 33
    s.save('05', lang, t['rolls'])

    # 6: the share of one boat
    s = Sheet(700, 400)
    quay(s, 200, door_at=None)
    s.add(boat('red', 130, 156, 0, 1.5), foam(130, 160, 78))
    packs(s, 230, 384, 0, each_tin, each_roll, each_mint, 1.1, 50)
    s.save('06', lang, t['share'])

    # 7: in the evening
    s = Sheet(700, 400)
    quay(s, 226, night=True, door_at=None)
    stars(s, 163)
    for i, name in enumerate(SIX):
        x = 74 + 110 * i
        s.add(boat(name, x, 182 + 14 * (i % 2), 0, .5), foam(x, 180 + 14 * (i % 2), 26))
    for i in range(left_tins):
        s.add(open_tin(366 + 104 * i, 380, 1.15))
    s.add(guest('sorrel', 268, 384, 1.2, 1, -20))
    s.save('07', lang, t['night'])

    # 8: at home, 435 for three plates
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#d6e3cf')
    for i in range(3):
        s.add(f'<ellipse cx="{124 + 226 * i}" cy="82" rx="100" ry="58" fill="#fff" stroke="#3b3a36" stroke-width="2.4"/><ellipse cx="{124 + 226 * i}" cy="82" rx="72" ry="39" fill="none" stroke="#b9c4c9" stroke-width="2"/>')
    start, bank = {100: 4, 10: 3, 1: 5}, {10: 10, 1: 10}
    assert sum(v * n for v, n in start.items()) == 435 and 435 // 3 == 145
    for row, (value, n) in enumerate(start.items()):
        x = 28
        for _ in range(n):
            x += note(s, x, 210 + 58 * row, value) + 10
    s.rect(366, 180, 312, 214, '#dcbb8c', '#8a6238', 4, r=8)
    for row, value in enumerate((10, 1)):
        for i in range(bank[value]):
            note(s, 380 + 59 * (i % 5) + (6 if value == 1 else 0), 196 + 46 * (i // 5) + 96 * row, value)
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
