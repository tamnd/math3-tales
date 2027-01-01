"""The pictures of S5 2.3: nine brass plates for six nails; three of them have one place, and 7/3 has a place but no nail."""
# ruff: noqa: E501
import sys
from fractions import Fraction
from pathlib import Path

import kit
from cakes import CREAM, DARK, INK, NAILS, TRAY, cake, cloth, counter, guest, hand, plate, point, shop, strip
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from nails import card, peg  # noqa: E402

PLATES = [(3, 1), (15, 3), (7, 3), (0, 4), (9, 3), (12, 3), (3, 3), (15, 5), (6, 3)]
ON = {n: [p for p in PLATES if Fraction(*p) == n] for n in range(NAILS + 1)}
assert len(PLATES) == 9 and [len(ON[n]) for n in range(6)] == [1, 1, 1, 3, 1, 1]
LEFT = [p for p in PLATES if Fraction(*p) != 3]
assert len(LEFT) == 6 and Fraction(7, 3) * TRAY == 140

TEXT = {
    'en': dict(box='Nine brass plates on a cloth: 3/1, 15/3, 7/3, 0/4, 9/3, 12/3, 3/3, 15/5 and 6/3', start='The counter from nail 0 to nail 3, and four thirds of a long cake lie on it, end to end',
               rows='Three rows of cake begin over nail 0 and end over nail 3: three whole cakes, nine thirds, and fifteen fifths', left='The six plates that are left: 15/3, 7/3, 0/4, 12/3, 3/3 and 6/3',
               hung='The whole counter. Under each nail hangs one plate, and under nail 3 hang three. Anton holds the plate 7/3', seven='Seven thirds of cake end between nail 2 and nail 3, one third behind nail 2',
               wear='Alice wears the plate 7/3 on her dress, with a clothes peg, and Oliver looks at it', home='Four strips of paper in a row, folded into quarters, with the numbers 0 to 4, and under them three cards: 2/1, 4/2 and 8/4'),
    'vi': dict(box='Chín tấm biển đồng trên khăn: 3/1, 15/3, 7/3, 0/4, 9/3, 12/3, 3/3, 15/5 và 6/3', start='Quầy từ đinh 0 đến đinh 3, trên quầy có bốn miếng một phần ba đặt nối nhau',
               rows='Ba hàng bánh cùng bắt đầu ở đinh 0 và cùng hết ở đinh 3: ba chiếc nguyên, chín miếng một phần ba, mười lăm miếng một phần năm', left='Sáu tấm biển còn lại: 15/3, 7/3, 0/4, 12/3, 3/3 và 6/3',
               hung='Cả chiếc quầy. Dưới mỗi đinh treo một tấm biển, dưới đinh 3 treo ba tấm. Bác Anton cầm tấm biển 7/3', seven='Bảy miếng một phần ba hết ở giữa đinh 2 và đinh 3, quá đinh 2 một phần ba',
               wear='Alice đeo tấm biển 7/3 trên áo bằng một chiếc kẹp phơi đồ, Oliver đứng nhìn', home='Bốn dải giấy nối nhau, gấp làm bốn, có các số từ 0 đến 4, bên dưới là ba tấm thẻ 2/1, 4/2 và 8/4'),
}


def draw(lang, t, num):
    # 1: the box
    s = Sheet(700, 330)
    cloth(s)
    for i, p in enumerate(PLATES):
        plate(s, 90 + 130 * i if i < 5 else 155 + 130 * (i - 5), 28 if i < 5 else 176, p, 36)
    s.save('01', lang, t['box'])

    # 2: four thirds
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, '#f8ead0')
    at = counter(s, 40, 150, 200, last=3, front=120, size=30)
    cake(s, at(0), 150, 200, 3, here=4, k=1.1, trays=2)
    s.save('02', lang, t['start'])

    # 3: three rows
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f8ead0')
    at = counter(s, 40, 320, 200, last=3, front=110, size=30)
    cake(s, at(0), 116, 200, 1, here=3, k=1.1)
    cake(s, at(0), 218, 200, 3, here=9, k=1.1)
    cake(s, at(0), 320, 200, 5, here=15, k=1.1)
    point(s, at(3), 30, 330)
    s.save('03', lang, t['rows'])

    # 4: six are left
    s = Sheet(700, 190)
    cloth(s)
    for i, p in enumerate(LEFT):
        plate(s, 75 + 110 * i, 30, p, 36)
    s.save('04', lang, t['left'])

    # 5: they hang
    s = Sheet(700, 560)
    shop(s, 530)
    s.add(guest('anton', 400, 346, 1.55, -1, 40))
    hx, hy = hand('anton', 400, 346, 1.55, -1, 40)
    at = counter(s, 40, 270, 124, front=262)
    for n in range(NAILS + 1):
        y = 338
        for p in ON[n]:
            y = plate(s, at(n), y - 8, p, 22) + 8
    plate(s, hx, hy - 4, (7, 3), 22)
    s.save('05', lang, t['hung'])

    # 6: seven thirds
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f8ead0')
    at = counter(s, 40, 150, 200, last=3, front=180, size=30)
    cake(s, at(0), 150, 200, 3, here=7, k=1.1)
    point(s, at((7, 3)), 70, 196)
    plate(s, at((7, 3)), 198, (7, 3), 32)
    s.save('06', lang, t['seven'])

    # 7: Alice wears it
    s = Sheet(700, 420)
    shop(s, 500, lamp=False)
    s.add(kit.person('oliver', 520, 470, 3.1, -1, -70), kit.person('alice', 250, 470, 3.3, 1, -70))
    plate(s, 262, 290, (7, 3), 32)
    s.add(peg(262, 302, '#4f86c0', .75, up=True))
    s.save('07', lang, t['wear'])

    # 8: at home
    s = Sheet(700, 290)
    cloth(s, '#dfe8d2')
    at = lambda v: 50 + 150 * float(v)                                              # noqa: E731
    for i in range(4):
        strip(s, at(i), 84, 150, 4, h=46)
    for n in range(5):
        s.line(at(n), 74, at(n), 140, INK, 4)
        s.text(at(n), 62, str(n), size=30, bold=True)
    for i, p in enumerate(((2, 1), (4, 2), (8, 4))):
        s.add(card(420 + 100 * i, 212, p, 32))
    s.save('08', lang, t['home'])


assert CREAM and DARK
both(draw, TEXT)
