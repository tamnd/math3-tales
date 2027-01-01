import sys
from math import cos, radians, sin
from pathlib import Path

import kit
from lighthouse import DARK, INK, quay, strip
from sheet import Sheet, both
from sums import HOME, PER_HELPER, RICE, WRONG, by, crates, helpers

sys.path.append(str(Path(__file__).parents[1]))
from labels import box, even_strip, fan, sailor, ship, ulla  # noqa: E402

SIGN = ('万',)
PEOPLE = ('nell', 'sorrel', 'edmund', 'clara', 'officer', 'dealer')
TALL = dict(nell=136, sorrel=120, edmund=130, clara=124, officer=128, dealer=132, abel=146, alice=104, oliver=118)     # as in kit.person
TEXT = {
    'en': dict(label='A large ship with crates on its deck, and on the quay Ulla and Professor Abel look at a label with the number 25 and an unknown sign',
               few='Five helpers on the quay, each beside ten crates, and the ship behind them is still full', flat='The flat strip 3040500 and the woman from the ship',
               four='The strip, folded after four digits from the right, and above the fold a card with the unknown sign', two='The same strip twice: above folded after each three digits, below after four digits, and each digit stands exactly above itself',
               empty='A strip with 25 and four empty fields, and above the fold the card with the sign', fifty='Fifty people in five rows, each with a red fan', home='A flat strip with the number 1526300'),
    'vi': dict(label='Một con tàu lớn chở đầy thùng, trên bến cô Ulla và giáo sư Abel nhìn chiếc nhãn ghi số 25 và một chữ lạ',
               few='Năm người trên bến, cạnh mỗi người là mười chiếc thùng, con tàu phía sau vẫn đầy', flat='Dải nhãn 3040500 để phẳng và cô thủy thủ',
               four='Dải nhãn gấp sau bốn chữ số tính từ bên phải, phía trên nếp gấp có tấm thẻ ghi chữ lạ', two='Cùng một dải nhãn vẽ hai lần: bên trên gấp theo ba chữ số, bên dưới gấp theo bốn chữ số, mỗi chữ số thẳng cột với chính nó',
               empty='Dải nhãn có số 25 và bốn ô trống, phía trên nếp gấp có tấm thẻ ghi chữ lạ', fifty='Năm mươi người đứng thành năm hàng, ai cũng cầm một chiếc quạt đỏ', home='Một băng giấy phẳng ghi số 1526300'),
}


def cargo(s, x, y, k):
    """The ship with four layers of crates on its deck."""
    a = 21 * k
    for r in range(4):
        for c in range(9):
            s.add(box(x - 102 * k + c * a * 1.05, y - 46 * k - r * a * .8 + (3 * k), a))
    s.add(ship(x, y, k))


def draw(lang, t, num):
    s = Sheet(700, 400)
    quay(s, 300, door_at=None)
    cargo(s, 430, 262, 1.15)
    s.add(ulla(65, 378, 1.35), kit.person('abel', 400, 380, 1.35, look=-1, arm=12))
    s.add(f'<rect x="130" y="244" width="206" height="112" rx="4" fill="#fffdf7" stroke="{DARK}" stroke-width="2.6"/><text x="233" y="330" font-size="84" font-weight="600" text-anchor="middle" fill="{INK}">25万</text>')
    s.save('01', lang, t['label'])

    s = Sheet(700, 400)
    quay(s, 250, door_at=None)
    cargo(s, 360, 214, .92)
    assert crates(WRONG) == 50
    a = 29
    for h in range(helpers(WRONG)):
        x = 14 + 138 * h
        s.add(kit.person(PEOPLE[h], x + 22, 384, .98, look=1))
        for i in range(PER_HELPER):
            s.add(box(x + 62 + (i % 2) * (a + 2), 386 - (i // 2) * a * .84, a))
    s.save('02', lang, t['few'])

    s = Sheet(700, 250)
    quay(s, 190, door_at=None)
    s.add(sailor(632, 240, 1.5, look=-1, arm=14))
    strip(s, 540, 62, [RICE], size=80, folded=False)
    s.save('03', lang, t['flat'])

    s = Sheet(700, 220)
    even_strip(s, 585, 78, by(RICE, 4), size=80, signs=SIGN, names=34)
    s.save('04', lang, t['four'])

    s = Sheet(700, 360)
    above = even_strip(s, 568, 12, by(RICE, 3), size=74)
    for i in range(len(RICE)):
        s.line(above(i)[0], 140, above(i)[0], 212, '#a58c66', 3, dash='2 8')
    even_strip(s, 568, 214, by(RICE, 4), size=74, signs=SIGN, names=34)
    s.save('05', lang, t['two'])

    s = Sheet(700, 220)
    even_strip(s, 552, 78, ('25', '    '), size=80, signs=SIGN, names=34)
    s.save('06', lang, t['empty'])

    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, '#d9cfbd')
    for r in range(5):
        for c in range(10):
            n = 10 * r + c
            x, y, k = 38 + 68 * c, 92 + 92 * r, .6
            who = 'alice' if n == 43 else 'oliver' if n == 44 else 'abel' if n == 46 else PEOPLE[(n * 5 + r) % 6]
            arm, a = 34 if who in ('alice', 'oliver') else 42, radians(-4)
            s.add(kit.person(who, x - 6, y, k, 1, arm=-4), fan(round(x - 6 + k * (7 + arm * cos(a)), 1), round(y + k * (42 - TALL[who] - arm * sin(a)), 1), .62, 20))
    s.save('07', lang, t['fifty'])

    s = Sheet(700, 150)
    strip(s, 570, 14, [HOME], size=80, folded=False)
    s.save('08', lang, t['home'])


both(draw, TEXT)
