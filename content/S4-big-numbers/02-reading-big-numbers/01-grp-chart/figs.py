import sys
from pathlib import Path

import kit
from lighthouse import DARK, INK, WOOD, guest, packs, room, tin
from sheet import Sheet, both
from sums import DIGITS, HOME, WORTH

sys.path.append(str(Path(__file__).parents[1]))
from labels import big, button, fields  # noqa: E402

TEXT = {
    'en': dict(lost='Ulla at her table looks at her left sleeve, and a round thing rolls to the shoes of Alice', one='The board with seven fields, the button lies on the second field from the right',
               three='The button lies on the fourth field from the right', last='The button lies on the first field at the left, and Ulla, Alice and Oliver stand behind the board',
               both='The board with the button on the last field at the right and once more on the first field at the left', packs='Four crates, seven tins, five rolls and two single peppermints',
               tins='Oliver carries seven tins', home='A board of seven fields with two buttons on the fourth field from the right and one on the third'),
    'vi': dict(lost='Cô Ulla ngồi bên bàn, nhìn ống tay áo trái, một vật tròn lăn tới chân Alice', one='Tấm bảng bảy ô, chiếc cúc nằm ở ô thứ hai tính từ bên phải',
               three='Chiếc cúc nằm ở ô thứ tư tính từ bên phải', last='Chiếc cúc nằm ở ô ngoài cùng bên trái, cô Ulla, Alice và Oliver đứng sau tấm bảng',
               both='Tấm bảng có chiếc cúc ở ô cuối bên phải và một lần nữa ở ô đầu bên trái', packs='Bốn thùng, bảy hộp, năm thỏi và hai viên kẹo bạc hà lẻ',
               tins='Oliver ôm bảy hộp kẹo', home='Tấm bảng bảy ô có hai chiếc cúc ở ô thứ tư và một chiếc ở ô thứ ba tính từ bên phải'),
}


def row(place):
    return tuple(int(i == place) for i in reversed(range(7)))


def draw(lang, t, num):
    s = Sheet(700, 360)
    room(s, 100, floor=236, window=(610, 110))
    s.add(guest('ulla', 130, 300, 1.5, look=1, arm=-14))
    s.path('M250 210 H440 V222 H432 V318 H420 V222 H270 V318 H258 V222 H250 Z', fill=WOOD, stroke=DARK, width=2.6)
    s.rect(290, 198, 110, 11, '#f7efdc', DARK, 2, r=2)
    s.rect(300, 188, 84, 9, '#f7efdc', DARK, 2, r=2)
    s.path('M238 334 C280 350 330 318 372 334 S440 346 470 332', stroke='#8f6f45', width=3, extra='stroke-dasharray="3 9" stroke-linecap="round"')
    s.add(kit.person('alice', 560, 340, 1.5, look=-1), button(500, 326, 15, 30))
    s.save('01', lang, t['lost'])

    for name, place, key in (('02', 1, 'one'), ('03', 3, 'three')):
        s = Sheet(700, 190)
        at = fields(s, 29, 20, row(place), r=32, h=100)
        x, y = at(0) if place == 1 else at(1)
        s.add(button(x, y, 32, ghost=True))
        for i in range(0 if place == 1 else 1, place):
            a, b = at(i)[0], at(i + 1)[0]
            s.path(f'M{a - 8} {148} Q{(a + b) / 2} 178 {b + 12} 152', stroke=INK, width=3)
            s.poly([(b + 4, 146), (b + 19, 151), (b + 9, 161)], fill=INK)
        s.save(name, lang, t[key])

    s = Sheet(700, 360)
    room(s, 100, floor=236, window=(70, 110))
    s.add(guest('ulla', 255, 290, 1.4), kit.person('alice', 385, 290, 1.5, look=-1), kit.person('oliver', 500, 290, 1.5, look=-1))
    fields(s, 29, 222, row(6), r=32, h=100)
    s.save('04', lang, t['last'])

    s = Sheet(700, 180)
    fields(s, 29, 14, (1, 0, 0, 0, 0, 0, 1), values=(big(WORTH[6]), '', '', '', '', '', big(WORTH[0])), r=32, h=100)
    s.save('05', lang, t['both'])

    s = Sheet(700, 250)
    s.rect(0, 218, 700, 32, '#dcbb8c')
    s.line(0, 218, 700, 218, DARK, 2.4)
    crates, tins, rolls, mints = DIGITS
    packs(s, 26, 236, crates, tins, rolls, mints, k=.95, gap=27)
    s.save('06', lang, t['packs'])

    s = Sheet(700, 330)
    room(s, 100, floor=236, window=(600, 110))
    s.add(guest('ulla', 110, 306, 1.45), kit.person('oliver', 500, 314, 1.75, look=-1, arm=-35))
    k = .95
    for i in range(7):                                                      # four below, three above
        s.add(tin(235 + 56 * k * 1.38 * (i % 4) + (37 if i > 3 else 0), 306 - 60 * k * (i // 4), k))
    s.save('07', lang, t['tins'])

    s = Sheet(700, 150)
    fields(s, 29, 14, HOME, h=100, r=18)
    s.save('08', lang, t['home'])


both(draw, TEXT)
