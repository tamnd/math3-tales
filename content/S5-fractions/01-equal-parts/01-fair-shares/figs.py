"""The pictures of S5 1.1. All lengths come from sums.py; 1 cm is u on the sheet."""
import sys
from pathlib import Path

import kit
from cakes import CREAM, DARK, INK, OAK, OAK_TOP, RUST, cake, cloth, corner, counter, guest, shop, square, string, strip
from cakes import _piece as piece
from sheet import Sheet, both
from sums import BACK, CAKE, FRONT, HALF, HOME, LEFT, RIGHT, WIDE

sys.path.append(str(Path(__file__).parents[1]))
from doorway import from_above, turned, who

TEXT = {
    'en': dict(gap='A narrow cake shop stands between two houses with red roofs. Oliver, Alice and a black cat walk to its door', long='The long room of the shop: a counter with the brass nails 0 to 5, one long cake at nail 0, Berta behind the counter, Professor Abel at a table, Oliver and Alice in front',
               string='A cake that is 60 cm long. A string over it is as long as the cake. Under it lies the same string, folded in the middle', two='Two pieces of cake on the counter, each 30 cm long. Oliver stands at the left, Alice at the right, and Berta behind them',
               slant='The cake from above with a slanting cut. Berta stands behind it, and Alice stands in front of it', turn='The left piece lies still. The right piece is in the air, and an arrow shows that it turns',
               floors='The two pieces lie on each other, and the cake has two floors. Oliver, Alice and Berta look at it', home='Three strips of paper. One has one fold, one has two folds, and one has three folds', cm=' cm'),
    'vi': dict(gap='Một tiệm bánh hẹp nằm giữa hai ngôi nhà mái đỏ. Oliver, Alice và con mèo đen đi tới cửa tiệm', long='Căn phòng dài của tiệm: chiếc quầy có đinh đồng từ 0 đến 5, một chiếc bánh dài ở đinh 0, bác Berta đứng sau quầy, ông Abel ngồi bên bàn, Oliver và Alice đứng trước quầy',
               string='Một chiếc bánh dài 60 cm. Sợi dây ở trên dài bằng chiếc bánh. Ở dưới là sợi dây ấy, đã gập đôi', two='Hai miếng bánh trên quầy, mỗi miếng dài 30 cm. Oliver đứng bên trái, Alice đứng bên phải, bác Berta đứng phía sau',
               slant='Chiếc bánh nhìn từ trên xuống, có một đường cắt chéo. Bác Berta đứng phía sau, Alice đứng phía trước', turn='Miếng bên trái nằm yên. Miếng bên phải đang được nhấc lên, mũi tên cho thấy miếng ấy xoay',
               floors='Hai miếng bánh nằm chồng lên nhau, chiếc bánh thành hai tầng. Oliver, Alice và bác Berta nhìn chiếc bánh', home='Ba dải giấy. Một dải có một nếp gấp, một dải có hai nếp gấp, một dải có ba nếp gấp', cm=' cm'),
}
BLACK = '#26241f'


def draw(lang, t, num):
    # 1 the shop in the gap
    s = Sheet(700, 390)
    square(s, ground=330, at=390, k=1.06)
    s.add(who('oliver', 150, 356, 1.0, 1), who('alice', 92, 366, 1.0, 1), kit.cat(318, 346, .8, BLACK))
    s.save('01', lang, t['gap'])

    # 2 the long room
    s = Sheet(700, 410)
    shop(s, ground=262, rail=True, lamp=True)
    s.add(guest('berta', 250, 262, 1.12, 1))
    at = counter(s, 30, 190, 92)
    assert abs(at(5) - at(0) - 460) < 1e-6
    cake(s, 30, 190, 92, 1, k=.5)
    corner(s, 622, 268, .78, sardine=False)
    s.add(who('alice', 300, 396, 1.02, -1, 35), who('oliver', 380, 396, 1.02, -1, -30))
    s.save('02', lang, t['long'])

    # 3 the folded string
    u, x0 = 10, 50
    s = Sheet(700, 300)
    cloth(s)
    string(s, x0, x0 + CAKE * u, 40)
    s.text(350, 76, f'{CAKE}{t["cm"]}', size=24, bold=True)
    cake(s, x0, 170, CAKE * u, 1, k=1.3, icing='vanilla')
    assert HALF * 2 == CAKE
    a, b = x0, x0 + float(HALF) * u
    fold = f'M{a + 6} 222 H{b - 14} A14 14 0 0 1 {b - 14} 250 H{a + 6}'
    s.add(f'<path d="{fold}" fill="none" stroke="{INK}" stroke-width="7"/><path d="{fold}" fill="none" stroke="{RUST}" stroke-width="4.4" stroke-dasharray="9 2"/>')
    for y in (222, 250):
        s.add(f'<circle cx="{a + 6}" cy="{y}" r="6" fill="{RUST}" stroke="{INK}" stroke-width="2"/>')
    s.save('03', lang, t['string'])

    # 4 which piece would you take
    s = Sheet(700, 360)
    shop(s, ground=330, rail=False, lamp=True)
    s.add(guest('berta', 350, 340, 1.5, 1))
    s.rect(0, 262, 700, 24, OAK_TOP, DARK, 2.4)
    s.rect(0, 286, 700, 74, OAK, DARK, 2)
    u, gap = 6.2, 34
    left = 350 - gap / 2 - 30 * u
    for a in (left, 350 + gap / 2):
        s.add(piece(a, a + float(HALF) * u, 262, 1.05, 'vanilla'))
        s.size(a, 306, a + float(HALF) * u, 306)
        s.text(a + float(HALF) * u / 2, 338, f'{HALF}{t["cm"]}', size=22, bold=True)
    s.add(who('oliver', 84, 352, 1.5, 1, 10, 'flat'), who('alice', 616, 352, 1.5, -1))
    s.save('04', lang, t['two'])

    # 5 the slanting cut, from above
    u, x0, y0 = 8, 110, 256                                 # y0 is the front edge; the back edge is higher on the sheet
    place = lambda pts: [(x0 + x * u, y0 - y * u) for x, y in pts]
    s = Sheet(700, 430)
    shop(s, ground=150, rail=False, lamp=False)
    s.rect(0, 150, 700, 280, '#e9d8bd')
    s.add(guest('berta', 350, 214, 1.3, 1, -80))
    s.rect(-4, 150, 708, 136, OAK_TOP, DARK, 2.6)
    s.line(0, 162, 700, 162, '#c49a5e', 2)
    s.rect(x0 - 8, y0 - WIDE * u - 8, CAKE * u + 16, WIDE * u + 16, '#aebac0', '#5d6a71', 2, r=4)
    s.add(from_above(place(LEFT), 'vanilla', pearls(LEFT, place)), from_above(place(RIGHT), 'vanilla', pearls(RIGHT, place)))
    s.add(who('alice', 350, 418, 1.15, 1, None, 'flat'))
    s.save('05', lang, t['slant'])

    # 6 one piece turns
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, OAK_TOP)
    u = 7
    place = lambda pts: [(30 + x * u, 290 - y * u) for x, y in pts]
    s.add(from_above(place(LEFT), 'vanilla', pearls(LEFT, place)))
    mx, my = 440, 186
    lift = lambda pts: turned([(mx + (x - CAKE + 15) * u, my - (y - WIDE / 2) * u) for x, y in pts], mx, my, 62)
    s.add(from_above([(x + 9, y + 12) for x, y in lift(RIGHT)], 'nut').replace('fill="#cf9a5c" stroke="#452a16"', 'fill="#8a6238" fill-opacity=".35" stroke="none"'))
    s.add(from_above(lift(RIGHT), 'vanilla', pearls(RIGHT, lift)))
    s.path('M530 62 A130 130 0 0 1 588 188', stroke=RUST, width=6)
    s.poly([(582, 216), (572, 186), (602, 188)], fill=RUST)
    s.save('06', lang, t['turn'])

    # 7 two floors
    s = Sheet(700, 360)
    shop(s, ground=330, rail=False, lamp=True)
    s.add(guest('berta', 350, 330, 1.45, 1))
    s.rect(0, 274, 700, 24, OAK_TOP, DARK, 2.4)
    s.rect(0, 298, 700, 62, OAK, DARK, 2)
    u, k = 7, .95
    a, b = 350 - FRONT * u / 2, 350 + FRONT * u / 2
    s.add(piece(a, b, 274, k, 'vanilla'), piece(a, b, 274 - 52 * k, k, 'vanilla'))
    cream = ''.join(f' q{(b - a) / 24:.1f} {16 if i % 3 else 26} {(b - a) / 12:.1f} 0' for i in range(12))
    s.add(f'<path d="M{a} {274 - 52 * k - 2:.1f}{cream} Z" fill="{CREAM}" stroke="{DARK}" stroke-width="2"/>')
    s.add(who('oliver', 130, 352, 1.5, 1, 20), who('alice', 582, 352, 1.5, -1))
    s.save('07', lang, t['floors'])

    # 8 the strips at home
    s = Sheet(700, 300)
    cloth(s)
    for i, n in enumerate(HOME):
        strip(s, 50, 26 + 88 * i, 600, n, h=64)
    s.save('08', lang, t['home'])


def pearls(points, place):
    """Sugar pearls on a grid of 5 cm, but only inside of the piece and not near its edge."""
    out = []
    for x in range(3, CAKE, 6):
        for y in (3, 7):
            edge = FRONT + (BACK - FRONT) * y / WIDE
            if (x < edge - 2.5) if points is LEFT else (x > edge + 2.5):
                out.append((x, y))
    return place(out)


both(draw, TEXT)
