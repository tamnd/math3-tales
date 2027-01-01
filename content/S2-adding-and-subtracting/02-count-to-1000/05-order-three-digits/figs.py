"""The pictures of S2 2.5: three crates with three lids each. Two are 389 and 412, and of the third one only four hundreds and two tens are seen.

crate() draws a crate from above with the lids that are open or shut, and the asserts compare the numbers of the tale.
"""
import kit
from lane import BLUE, CREAM, DARK, TABLE_GAP, TINT, TRAY, TRAY_H, TRAY_W, TRAYS, bundle, euclid_asleep, hanno, lane, rod, table, table_width
from sheet import Sheet, both

LEFT, RIGHT, THIRD = (3, 8, 9), (4, 1, 2), (4, 2, None)                          # big bundles, red bundles, loose rods; None: the lid stays shut
K, XL, XR = .45, 14, 373


def number(n):
    return 100 * n[0] + 10 * n[1] + n[2]


assert number(LEFT) == 389 < number(RIGHT) == 412
assert LEFT[0] < RIGHT[0] and LEFT[1] > RIGHT[1] and LEFT[2] > RIGHT[2]          # only the big bundles speak for the right crate
assert 10 * LEFT[1] + LEFT[2] == 89 < 100 and number((3, 9, 9)) == 399 < 400     # what lies beside the big bundles never makes one more hundred
assert THIRD[0] == RIGHT[0] and number((4, 2, 0)) > number(RIGHT)                # the third crate has more, whatever lies under its last lid
ALL = TRAYS


def lid(x, y, k, tray):
    """A lid that is shut, as wide as its tray."""
    fill, dark = TRAY[tray]
    w, h = TRAY_W * k, TRAY_H * k
    g = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="{dict(blue="#5f9fc4", red="#cf6a55", plain="#d9b27c")[tray]}" stroke="{DARK}" stroke-width="2.6"/>'
    for i in (1, 2, 3):
        g += f'<path d="M{x + 4:.1f} {y + h * i / 4:.1f} h{w - 8:.1f}" stroke="{dark}" stroke-width="2" opacity=".7"/>'
    return g + f'<rect x="{x + w / 2 - 15:.1f}" y="{y + h / 2 - 6:.1f}" width="30" height="12" rx="6" fill="{CREAM}" stroke="{DARK}" stroke-width="2.4"/>'


def crate(s, x, y, n, opened=ALL, k=K, digits=False, cat=None):
    """A crate from above. opened: the lids that stand open; they lean at the back edge. cat: 'two' over the red and the plain lid, 'plain' on the plain lid."""
    w, h = table_width(TRAYS, k), k * (TRAY_H + 2 * TABLE_GAP)
    for side in (x - 8, x + w - 2):
        s.rect(side, y + h * .36, 10, h * .28, '#e9d9ae', DARK, 2.4, r=5)
    s.rect(x, y, w, h, '#b98a56', DARK, 3.4, r=6)
    counts = [c if name in opened else 0 for name, c in zip(TRAYS, n, strict=True)]
    here = table(s, x, y, k, *counts, top=False)
    for i, name in enumerate(TRAYS):
        a, b = x + k * (TABLE_GAP + i * (TRAY_W + TABLE_GAP)), y + k * TABLE_GAP
        if name in opened:
            s.rect(a, y - 17, TRAY_W * k, 17, dict(blue='#5f9fc4', red='#cf6a55', plain='#d9b27c')[name], DARK, 2.6, r=4)
        else:
            s.add(lid(a, b, k, name))
    middle = y + h / 2
    if cat == 'two':
        s.add(euclid_asleep(x + k * (2 * (TRAY_W + TABLE_GAP) + TABLE_GAP / 2), middle + 2, 1.7))
    if cat == 'plain':
        s.add(euclid_asleep(x + k * (TABLE_GAP + 2 * (TRAY_W + TABLE_GAP) + TRAY_W / 2), middle + 2, 1.5))
    if digits:
        for name, count in zip(TRAYS, n, strict=True):
            dx = here.digit(name)[0]
            s.rect(dx - 19, y + h + 12, 38, 40, TINT[name], TRAY[name][1], 2.6, r=5)
            s.text(dx, y + h + 42, str(count), size=30, bold=True)


def cup(x, y, k=1.0, up=0):
    """A cup that stands on its head; up: how far it is lifted, with the edge at y - up."""
    y -= up
    return f'<g stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"><path d="M{x + 30 * k} {y - 46 * k} q{30 * k} 2 {26 * k} {20 * k} q-4 {14 * k} {-22 * k} {12 * k}" fill="none" stroke-width="6"/><path d="M{x - 36 * k} {y} L{x - 28 * k} {y - 70 * k} H{x + 28 * k} L{x + 36 * k} {y} Z" fill="#f2f5f6"/><path d="M{x - 35 * k} {y - 9 * k} H{x + 35 * k} M{x - 16 * k} {y - 70 * k} v-7 h{32 * k} v7" fill="none"/></g>'


TEXT = {
    'en': dict(shut='Two crates with a blue, a red and a plain lid each, all shut, and a cat sleeps on the red and the plain lid of the right crate', right='Oliver stands behind the left crate; the red lid is open with eight red bundles, the plain lid with nine loose rods, the blue lid is shut',
               blue='Both blue lids are open: three big bundles on the left, four on the right, and the cat still sleeps on the other two lids', band='Eight red bundles stand inside a blue band, with two empty places beside them, and nine loose rods lie next to it',
               both='Two open crates with digits: 3, 8, 9 on the left and 4, 1, 2 on the right', third='The right crate with 4, 1 and 2 is open, and of a third crate only the blue lid is open, with four big bundles',
               end='In the third crate four big bundles and two red bundles can be seen, the cat sleeps on its plain lid, and Hanno the donkey looks on', home='Two rows of three cups; the two cups on the left are lifted, and under each one is a 4'),
    'vi': dict(shut='Hai thùng gỗ, mỗi thùng có nắp xanh, nắp đỏ và nắp gỗ trơn đều đậy kín, một con mèo ngủ trên nắp đỏ và nắp trơn của thùng bên phải', right='Oliver đứng sau thùng bên trái, dưới nắp đỏ có tám bó đỏ, dưới nắp trơn có chín que lẻ, nắp xanh còn đậy',
               blue='Hai nắp xanh đã mở, bên trái có ba bó to, bên phải có bốn bó to, con mèo vẫn ngủ trên hai nắp kia', band='Tám bó đỏ đứng trong một vòng dây xanh, bên cạnh còn hai chỗ trống, phía ngoài có chín que lẻ',
               both='Hai thùng đã mở có các chữ số, bên trái là 3, 8, 9, bên phải là 4, 1, 2', third='Thùng có 4, 1 và 2 đang mở, thùng thứ ba mới mở nắp xanh, bên trong có bốn bó to',
               end='Trong thùng thứ ba thấy bốn bó to và hai bó đỏ, con mèo ngủ trên nắp trơn, chú lừa Hanno đứng nhìn', home='Hai hàng, mỗi hàng ba cái cốc úp, hai cốc bên trái được nhấc lên, dưới mỗi cốc là số 4'),
}


def draw(lang, t, num):
    # 1: two crates, all lids shut
    s = Sheet(700, 360)
    lane(s, 120)
    s.add(kit.person('oliver', 250, 206, 1.25, -1, 10), kit.person('alice', 440, 206, 1.25, 1, 10))
    crate(s, XL, 184, LEFT, ())
    crate(s, XR, 184, RIGHT, (), cat='two')
    s.save('01', lang, t['shut'])

    # 2: Oliver begins on the right
    s = Sheet(700, 400)
    lane(s, 120)
    k = .66
    s.add(kit.person('oliver', 470, 200, 1.35, -1, 16))
    crate(s, 120, 176, LEFT, ('red', 'plain'), k=k)
    s.save('02', lang, t['right'])

    # 3: both blue lids open
    s = Sheet(700, 360)
    lane(s, 120)
    s.add(kit.person('oliver', 250, 190, 1.25, 1, 8), kit.person('alice', 440, 190, 1.25, -1, 8))
    crate(s, XL, 190, LEFT)
    crate(s, XR, 190, RIGHT, ('blue',), cat='two')
    s.save('03', lang, t['blue'])

    # 4: does it make a hundred?
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#b7cf96')
    step = 42
    for i in range(10):
        x = 52 + step * i
        if i < LEFT[1]:
            s.add(bundle(x, 186, .82))
        else:
            s.add(f'<rect x="{x - 17}" y="80" width="34" height="106" rx="8" fill="#fff" fill-opacity=".35" stroke="{DARK}" stroke-width="2.6" stroke-dasharray="7 6"/>')
    s.add(f'<rect x="24" y="152" width="{step * 9 + 56}" height="26" rx="13" fill="none" stroke="{DARK}" stroke-width="13"/><rect x="24" y="152" width="{step * 9 + 56}" height="26" rx="13" fill="none" stroke="{BLUE}" stroke-width="8"/>')
    for i in range(LEFT[2]):
        s.add(rod(506 + 21 * i, 186, .82))
    s.save('04', lang, t['band'])

    # 5: both numbers
    s = Sheet(700, 260)
    s.rect(0, 0, 700, 260, '#b7cf96')
    crate(s, XL, 36, LEFT, digits=True)
    crate(s, XR, 36, RIGHT, digits=True)
    s.save('05', lang, t['both'])

    # 6: the third crate, with only the blue lid open
    s = Sheet(700, 400)
    lane(s, 120)
    s.add(kit.person('alice', 180, 190, 1.25, 1, 10), kit.person('abel', 520, 190, 1.25, 1, 10))
    crate(s, XL, 190, RIGHT, digits=True)
    crate(s, XR, 190, (4, 2, 0), ('blue',))
    s.save('06', lang, t['third'])

    # 7: the last lid is taken
    s = Sheet(700, 420)
    lane(s, 130)
    s.add(hanno(590, 372, 1.1, -1))
    s.add(kit.person('oliver', 200, 212, 1.35, 1, 10))
    crate(s, 22, 196, (4, 2, 0), ('blue', 'red'), k=.6, cat='plain')
    s.save('07', lang, t['end'])

    # 8: cups at home
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#e9d3ac')
    for _row, y in enumerate((158, 330)):
        for i in range(3):
            x = 190 + 160 * i
            if i == 0:
                s.rect(x - 26, y - 52, 52, 54, '#fffdf7', DARK, 2.4, r=4)
                s.text(x, y - 12, '4', size=40, bold=True)
            s.add(cup(x, y, 1.05, 60 if i == 0 else 0))
    s.save('08', lang, t['home'])


both(draw, TEXT)
