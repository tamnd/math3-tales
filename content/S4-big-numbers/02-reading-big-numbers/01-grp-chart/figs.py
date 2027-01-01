import sys
from pathlib import Path

import kit
from lighthouse import DARK, INK, WOOD, room, tin
from sheet import Sheet, both
from sums import DIGITS, HOME, ORDER, WORTH

sys.path.append(str(Path(__file__).parents[1]))
from labels import big, button, cuff, fields, packed, ulla  # noqa: E402

TEXT = {
    'en': dict(lost='Ulla at her table looks at her left sleeve, and a round thing rolls to the shoes of Alice. A large circle shows the cuff from near: it hangs open, and a red thread is left', one='The board with seven fields and a 1 under the last, the button lies on the second field from the right',
               three='The button lies on the fourth field from the right', last='The button lies on the first field at the left, and Ulla, Alice and Oliver stand behind the board',
               both='The board with the button on the last field at the right and once more on the first field at the left', packs='Four crates, seven tins, five rolls and two single peppermints',
               digits='The board with seven fields, and on the last four fields lie the digits 4, 7, 5 and 2', tins='Oliver stands beside seven tins, and Ulla looks at her left sleeve. In a large circle one sees the button on the closed cuff', home='A board of seven fields with two buttons on the fourth field from the right and one on the third'),
    'vi': dict(lost='Cô Ulla ngồi bên bàn, nhìn ống tay áo trái, một vật tròn lăn tới chân Alice. Vòng tròn lớn vẽ cổ tay áo nhìn gần: cổ tay áo mở toang, còn sót một sợi chỉ đỏ', one='Tấm bảng bảy ô, dưới ô cuối ghi số 1, chiếc cúc nằm ở ô thứ hai tính từ bên phải',
               three='Chiếc cúc nằm ở ô thứ tư tính từ bên phải', last='Chiếc cúc nằm ở ô ngoài cùng bên trái, cô Ulla, Alice và Oliver đứng sau tấm bảng',
               both='Tấm bảng có chiếc cúc ở ô cuối bên phải và một lần nữa ở ô đầu bên trái', packs='Bốn thùng, bảy hộp, năm thỏi và hai viên kẹo bạc hà lẻ',
               digits='Tấm bảng bảy ô, trên bốn ô cuối có các chữ số 4, 7, 5 và 2', tins='Oliver đứng cạnh bảy hộp kẹo, cô Ulla nhìn tay áo trái. Trong vòng tròn lớn là chiếc cúc trên cổ tay áo đã cài kín', home='Tấm bảng bảy ô có hai chiếc cúc ở ô thứ tư và một chiếc ở ô thứ ba tính từ bên phải'),
}


def row(place):
    return tuple(int(i == place) for i in reversed(range(7)))


def near(s, x, y, tip, closed=False):
    """Ulla's cuff from near, in a circle that points at her wrist."""
    s.poly([(x + 60, y - 34), tip, (x + 34, y + 62)], fill='#fffdf7', stroke=DARK, width=2.6)
    s.add(f'<clipPath id="near"><circle cx="{x}" cy="{y}" r="84"/></clipPath><circle cx="{x}" cy="{y}" r="86" fill="#fffdf7" stroke="{DARK}" stroke-width="4"/><g clip-path="url(#near)">{cuff(x - 14, y - 4, 1.1, closed)}</g>')


def draw(lang, t, num):
    s = Sheet(700, 360)
    room(s, 100, floor=236, window=(70, 110))
    s.add(ulla(560, 306, 1.5, look=-1, arm=6))
    s.path('M270 214 H440 V226 H432 V322 H420 V226 H290 V322 H278 V226 H270 Z', fill=WOOD, stroke=DARK, width=2.6)
    s.rect(300, 202, 110, 11, '#f7efdc', DARK, 2, r=2)
    s.rect(310, 192, 84, 9, '#f7efdc', DARK, 2, r=2)
    s.path('M470 338 C430 352 380 322 338 338 S250 350 214 336', stroke='#8f6f45', width=3, extra='stroke-dasharray="3 9" stroke-linecap="round"')
    s.add(kit.person('alice', 130, 342, 1.5), button(192, 328, 15, 30))
    near(s, 330, 92, (498, 162))
    s.save('01', lang, t['lost'])

    for name, place, key in (('02', 1, 'one'), ('03', 3, 'three')):
        s = Sheet(700, 200)
        at = fields(s, 29, 30, row(place), r=32, h=100, values=[big(WORTH[i]) if i < place else '' for i in reversed(range(7))])
        x, y = at(0) if place == 1 else at(1)
        s.add(button(x, y, 32, ghost=True))
        for i in range(0 if place == 1 else 1, place):
            a, b = at(i)[0], at(i + 1)[0]
            s.path(f'M{a - 8} 24 Q{(a + b) / 2} -2 {b + 14} 20', stroke=INK, width=3)
            s.poly([(b + 4, 26), (b + 9, 11), (b + 19, 22)], fill=INK)
        s.save(name, lang, t[key])

    s = Sheet(700, 400)
    room(s, 100, floor=236, window=(70, 110))
    s.add(ulla(255, 290, 1.4), kit.person('alice', 385, 290, 1.5, look=-1), kit.person('oliver', 500, 290, 1.5, look=-1))
    fields(s, 29, 222, row(6), r=32, h=100, values=['', *(big(WORTH[i]) for i in reversed(range(6)))])
    s.save('04', lang, t['last'])

    s = Sheet(700, 180)
    fields(s, 29, 14, (1, 0, 0, 0, 0, 0, 1), values=(big(WORTH[6]), '', '', '', '', '', big(WORTH[0])), r=32, h=100)
    s.save('05', lang, t['both'])

    s = Sheet(700, 270)
    s.rect(0, 238, 700, 32, '#dcbb8c')
    s.line(0, 238, 700, 238, DARK, 2.4)
    packed(s, 16, 256, DIGITS, k=.76)
    s.save('06', lang, t['packs'])

    s = Sheet(700, 150)
    fields(s, 29, 14, h=100, digits=f'{ORDER:>7}')
    s.save('07', lang, t['digits'])

    s = Sheet(700, 350)
    room(s, 100, floor=236, window=None)
    s.add(ulla(610, 326, 1.5, look=-1, arm=10), kit.person('oliver', 62, 334, 1.7, arm=-10))
    k = .95
    for i in range(DIGITS[1]):                                              # four below, three above
        s.add(tin(150 + 56 * k * 1.38 * (i % 4) + (37 if i > 3 else 0), 326 - 60 * k * (i // 4), k))
    near(s, 372, 96, (550, 176), closed=True)
    s.save('08', lang, t['tins'])

    s = Sheet(700, 150)
    fields(s, 29, 14, HOME, h=100, r=15)
    s.save('09', lang, t['home'])


both(draw, TEXT)
