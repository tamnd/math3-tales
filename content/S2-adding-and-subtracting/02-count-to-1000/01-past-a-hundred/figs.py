"""The pictures of S2 2.1: each step of Hanno shakes one rod out of a basket with a hole, and the trays go from 97 over 100 to 201.

A number is a triple (big bundles, red bundles, loose rods). after() puts one rod more into the trays and ties when a tray is full, and the asserts compare the result with the words of the tale.
"""
import kit
from lane import CREAM, DARK, GOLD, INK, RUST, TINT, TRAY, WOOD, band, bundle, cart, euclid_asleep, lane, raft, rod, room, table
from sheet import Sheet, both


def after(number):
    """One rod more: the tenth loose rod makes a red bundle, and the tenth red bundle makes a big one."""
    big, red, loose = number
    loose += 1
    if loose == 10:
        red, loose = red + 1, 0
    if red == 10:
        big, red = big + 1, 0
    return big, red, loose


def worth(number):
    return 100 * number[0] + 10 * number[1] + number[2]


START, FULL, HUNDRED, FIRST, NEARLY, LAST = (0, 9, 7), (0, 9, 9), (1, 0, 0), (1, 0, 1), (1, 9, 9), (2, 0, 1)
assert after(after(START)) == FULL and after(FULL) == HUNDRED and after(HUNDRED) == FIRST
assert after(after(NEARLY)) == LAST
assert [worth(n) for n in (START, FULL, HUNDRED, FIRST, NEARLY, LAST)] == [97, 99, 100, 101, 199, 201]


def rod_basket(x, y, k=1.0):
    """The tall basket with the hole: 84 k wide and 170 k high, its lower middle at (x, y). The hole is at its left side, 120 k above the ground."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke-linejoin="round" stroke-linecap="round">'
    g += ''.join(f'<path d="M{a} -150 L{a * 1.14:.0f} {-196 - h}" stroke="{DARK}" stroke-width="10"/><path d="M{a} -150 L{a * 1.14:.0f} {-196 - h}" stroke="#a9b665" stroke-width="6.5"/>' for a, h in ((-32, 4), (-21, 12), (-10, 3), (1, 9), (12, 2), (23, 11), (33, 5)))
    g += f'<path d="M-42 -168 H42 L36 0 H-36 Z" fill="#c99a5b" stroke="{DARK}" stroke-width="3"/>'
    g += ''.join(f'<path d="M{-41 + i * .9:.1f} {-150 + 21 * i} Q0 {-140 + 21 * i} {41 - i * .9:.1f} {-150 + 21 * i}" fill="none" stroke="#8a6238" stroke-width="3"/>' for i in range(7))
    g += f'<path d="M-46 -168 H46" stroke="{DARK}" stroke-width="11"/><path d="M-45 -168 H45" stroke="#dcb477" stroke-width="6"/><ellipse cx="-31" cy="-120" rx="13" ry="17" fill="{INK}"/></g>'
    return g


def on_the_cart(s, number, falling=True, cat_in_tray=False):
    """The flat cart with the three trays and the basket, and Hanno in front of it."""
    k, x, y = 1.2, 214, 372
    bed = y - 66 * k
    s.add(cart(x, y, k, 0, 1, rack=False, step=not cat_in_tray))
    trays = table(s, 14, bed - 131, .42, *number, top=False)
    s.add(rod_basket(366, bed, .98))
    gx, gy = trays.groove('plain', 2)
    if falling:
        s.add(f'<path d="M334 {bed - 120} Q300 {bed - 168} {gx + 12} {gy - 72}" fill="none" stroke="{RUST}" stroke-width="3.4" stroke-dasharray="1 7" stroke-linecap="round"/>')
        s.add(rod(310, bed - 128, .34, 62))
    return trays, bed


def boards(s, top=20, bottom=None):
    """The floor of the cart from above, as a quiet background for the trays."""
    bottom = bottom or s.h - 20
    s.rect(0, 0, s.w, s.h, '#ecdcb4')
    s.rect(14, top, s.w - 28, bottom - top, '#c69a68', DARK, 3, r=8)
    for i in range(1, 4):
        y = top + i * (bottom - top) / 4
        s.line(18, y, s.w - 18, y, '#a87d4e', 2)


def arrow(s, x1, x2, y):
    s.line(x1, y, x2 - 14, y, INK, 5)
    s.poly([(x2, y), (x2 - 18, y - 11), (x2 - 18, y + 11)], fill=INK)


TEXT = {
    'en': dict(scene='Hanno the donkey pulls a flat cart with three trays and a tall basket, and a rod falls out of a hole in the basket into the plain tray', full='Nine red bundles and nine loose rods fill two trays, the blue tray is empty, and one more rod comes',
               tie='Ten loose rods become a red bundle, and ten red bundles become one big bundle with a blue band', first='One big bundle lies in the blue tray, no bundle in the red tray and one rod in the plain tray',
               same='Three cards: a big bundle and one rod, a big bundle and two rods, a big bundle and three rods', nearly='One big bundle, nine red bundles and nine loose rods lie in the trays, and one more rod comes',
               cat='Two big bundles lie in the blue tray, and Euclid the cat lies on the last rod in the plain tray', home='Five footprints on a floor have the numbers 98, 99, 100 and two question marks, and at 100 lies a sheet with a big bundle on it'),
    'vi': dict(scene='Chú lừa Hanno kéo chiếc xe phẳng có ba khay và một cái giỏ cao, một que rơi từ lỗ thủng của giỏ xuống khay trơn', full='Chín bó đỏ và chín que lẻ nằm kín hai khay, khay xanh để trống, và một que nữa đang rơi xuống',
               tie='Mười que lẻ thành một bó đỏ, mười bó đỏ thành một bó to buộc dây xanh', first='Khay xanh có một bó to, khay đỏ không có bó nào, khay trơn có một que',
               same='Ba tấm thẻ: một bó to và một que, một bó to và hai que, một bó to và ba que', nearly='Trong khay có một bó to, chín bó đỏ và chín que lẻ, và một que nữa đang rơi xuống',
               cat='Khay xanh có hai bó to, mèo Euclid nằm đè lên que cuối cùng trong khay trơn', home='Năm dấu chân trên sàn mang số 98, 99, 100 và hai dấu hỏi, cạnh số 100 có tờ giấy vẽ một bó to'),
}


def draw(lang, t, num):
    # 1: each step shakes one rod out of the hole
    s = Sheet(700, 440)
    lane(s, 130)
    on_the_cart(s, START)
    s.add(kit.cat(366, 98, .78, '#26241f', 1))
    s.add(kit.person('oliver', 92, 430, .94, 1, 24), kit.person('alice', 438, 430, .94, -1, 12))
    s.save('01', lang, t['scene'])

    # 2: every groove of two trays is full
    s = Sheet(700, 410)
    boards(s, 76)
    trays = table(s, 37, 92, .9, *FULL, top=False)
    gx, _ = trays.groove('plain', 2)
    s.add(rod(gx - 34, 46, .62, 66))
    s.add(f'<path d="M{gx + 30} 38 Q{gx + 62} 46 {gx + 62} 78" fill="none" stroke="{RUST}" stroke-width="4" stroke-dasharray="1 8" stroke-linecap="round"/>')
    s.save('02', lang, t['full'])

    # 3: ten, and ten again
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f4ead2')
    for i in range(10):
        s.add(rod(50 + 27 * i, 144, .86))
    arrow(s, 334, 400, 92)
    s.add(bundle(470, 146, .94))
    for i in range(10):
        s.add(bundle(44 + 41 * i, 300, .68))
    arrow(s, 448, 506, 252)
    s.add(raft(600, 306, 1.0))
    s.save('03', lang, t['tie'])

    # 4: the rod about which they do not agree
    s = Sheet(700, 360)
    boards(s, 20, 340)
    table(s, 37, 36, .9, *FIRST, top=False)
    s.save('04', lang, t['first'])

    # 5: the blue one stays
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#f4ead2')
    for j in range(3):
        x = 14 + 228 * j
        s.rect(x, 16, 216, 198, '#fffdf7', DARK, 2.5, r=10)
        s.add(raft(x + 66, 166, .84))
        for i in range(j + 1):
            s.add(rod(x + 148 + 23 * i, 166, .84))
    s.save('05', lang, t['same'])

    # 6: 199 and one more
    s = Sheet(700, 410)
    boards(s, 76)
    table(s, 37, 92, .9, *NEARLY, top=False)
    s.add(rod(gx - 34, 46, .62, 66))
    s.add(f'<path d="M{gx + 30} 38 Q{gx + 62} 46 {gx + 62} 78" fill="none" stroke="{RUST}" stroke-width="4" stroke-dasharray="1 8" stroke-linecap="round"/>')
    s.save('06', lang, t['nearly'])

    # 7: two hundred and one, and a cat
    s = Sheet(700, 360)
    boards(s, 20, 340)
    trays = table(s, 37, 36, .9, *LAST, top=False)
    x, y = trays.groove('plain', 1)
    s.add(euclid_asleep(x + 62, y + 44, 1.75), rod(x, y, .53 * .9))
    s.save('07', lang, t['cat'])

    # 8: steps at home
    s = Sheet(700, 290)
    room(s, 24)
    steps = ('98', '99', '100', '?', '?')
    for i, word in enumerate(steps):
        x, side = 70 + 130 * i, 1 if i % 2 else -1
        y = 150 + 26 * side
        s.add(f'<g transform="translate({x} {y}) rotate(90)" fill="#5b6f8f" stroke="{DARK}" stroke-width="2"><path d="M-13 -30 Q-17 -4 -11 8 Q-12 32 0 34 Q12 32 11 8 Q17 -6 12 -30 Q0 -44 -13 -30 Z"/></g>')
        s.text(x, 66, word, size=32, bold=True)
    s.rect(282, 172, 96, 104, '#fffdf7', DARK, 2, r=3)
    s.add(raft(330, 264, .6))
    s.save('08', lang, t['home'])


both(draw, TEXT)
