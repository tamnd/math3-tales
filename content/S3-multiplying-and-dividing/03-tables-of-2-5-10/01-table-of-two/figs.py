"""The pictures of S3 3.1: eight eggs with two yolks each, and paper suns on the left and on the right of each egg.

WRONG is the number of suns that 8 + 2 gives. The pictures draw the suns from the numbers, and one sun sticks on the cat.
"""
import sys
from pathlib import Path

import kit
from market import CREAM, DARK, cloth, egg, guest, hand, label, table
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from store import big_hand, bowl, bowl_top, shining, store, sun, torch  # noqa: E402

EGGS, YOLKS = 8, 2
WRONG, RIGHT = EGGS + YOLKS, EGGS * YOLKS
SERVED = WRONG // YOLKS                                            # so many eggs get their suns from the wrong pile
STOLEN = 6                                                         # the sun on the right of this egg sticks on the cat
HOME = 6
assert (WRONG, RIGHT, SERVED, EGGS - SERVED) == (10, 16, 5, 3) and WRONG % YOLKS == 0
assert 1 <= STOLEN <= EGGS and HOME * 2 == 12

X = [49 + 86 * i for i in range(EGGS)]                             # the places of the eggs in their row
assert len(X) == EGGS and X[-1] + 41 < 695
IN_BOWL = [(-62, -42), (0, -58), (60, -44), (-82, 18), (-20, 4), (40, 14), (-44, 66), (28, 70)]
assert len(IN_BOWL) == EGGS


def spoon(x, y, k=1.0):
    """One spoon from above, 120 k long, with its middle at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="#5f6a70" stroke-width="2"><path d="M-4 -14 L-5 56 Q0 62 5 56 L4 -14 Z" fill="#c8d0d4"/><ellipse cy="-36" rx="16" ry="25" fill="#dbe2e5"/><ellipse cy="-34" rx="10" ry="17" fill="#c3ccd1" stroke="none"/></g>')


TEXT = {
    'en': dict(shine='In the dark store Rufus holds an egg before his torch, and a large round picture beside him shows two yolks in the shining egg', bowl='The bowl with eight eggs from above, and an empty label beside it',
               short='Eight eggs in a row; the first five have a paper sun on each side, and the last three have none', left='Each of the eight eggs has one sun on its left, and a hand brings the next sun',
               rows='A row of eight suns above the eight eggs, and a row of suns with one empty place below them', end='Rufus pulls his cap over his eyes beside the bowl; its label shows 16 and a small sun, and the cat walks away with a sun on its back', home='Six sheets of paper in a row, each with a spoon on its left'),
    'vi': dict(shine='Trong kho tối, chú Rufus giơ quả trứng trước đèn pin; khung tròn phóng to cho thấy hai lòng đỏ trong quả trứng', bowl='Nhìn từ trên xuống: cái bát có tám quả trứng, bên cạnh là tờ nhãn còn trống',
               short='Tám quả trứng xếp thành hàng; năm quả đầu có mặt trời giấy ở hai bên, ba quả cuối không có', left='Bên trái mỗi quả trứng có một mặt trời giấy, một bàn tay đang cầm mặt trời tiếp theo',
               rows='Hàng trên có tám mặt trời, giữa là tám quả trứng, hàng dưới thiếu một mặt trời', end='Chú Rufus kéo mũ che mắt bên cái bát; nhãn ghi số 16 và có vẽ một mặt trời nhỏ, mèo đi mất với một mặt trời dính trên lưng', home='Sáu tờ giấy xếp thành hàng, mỗi tờ có một cái thìa bên trái'),
}


def row(s, y, top, h):
    """The eggs in a row, each in the middle of its own paper napkin."""
    for x in X:
        s.rect(x - 37, top, 74, h, '#fffdf7', '#9db9bb', 1.6, r=4)
        s.add(egg(x, y))


def draw(lang, t, num):
    # 1: what shines in the egg?
    s = Sheet(700, 390)
    store(s, 340, 132, night=True, posts=(70, 330))
    for x in (40, 178, 300):
        s.add(bowl(x, 132, .62))
    k, arm = 1.45, 12
    s.add(kit.person('alice', 378, 372, 1.45, -1, 50), guest('rufus', 120, 372, k, 1, arm))
    hx, hy = hand('rufus', 120, 372, k, 1, arm)
    s.add(torch(hx - 30, hy, .9, 0), shining(hx + 72, hy, 1.25))
    other = f'M134 {hy + 24:.1f} L{hx - 2:.1f} {hy + 62:.1f} L{hx + 68:.1f} {hy + 26:.1f}'     # his other arm, and its hand is under the egg
    s.add(f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{other}" stroke="#eabf98" stroke-width="12"/>'
          f'<path d="M134 {hy + 24:.1f} L{hx - 2:.1f} {hy + 62:.1f}" stroke="#7fb0cf" stroke-width="15"/><path d="M{hx + 58:.1f} {hy + 24:.1f} Q{hx + 72:.1f} {hy + 32:.1f} {hx + 86:.1f} {hy + 22:.1f}" stroke="#eabf98" stroke-width="10"/></g>')
    s.path(f'M{hx + 92} {hy - 20} L470 118 M{hx + 92} {hy + 20} L470 290', stroke='#ffe08a', width=2.5, opacity=0, extra='stroke-dasharray="3 7" stroke-linecap="round"')
    s.add('<circle cx="560" cy="200" r="130" fill="#2f2d47" stroke="#ffe08a" stroke-width="5"/>', shining(560, 200, 5.4, glow=False))
    s.save('01', lang, t['shine'])

    # 2: the bowl from above
    s = Sheet(700, 330)
    cloth(s)
    bowl_top(s, 290, 165, 140)
    for i, (a, b) in enumerate(IN_BOWL):
        s.add(egg(290 + a, 165 + b, 1.15, turn=(-18, 12, 25, -30, 8, -14, 20, -8)[i]))
    label(s, 556, 165, '', 40, 120)
    s.save('02', lang, t['bowl'])

    # 3: ten suns are not enough
    s = Sheet(700, 190)
    cloth(s)
    row(s, 95, 50, 90)
    suns = 0
    for x in X[:SERVED]:
        s.add(sun(x - 24, 95, 10.5), sun(x + 24, 95, 10.5))
        suns += YOLKS
    assert suns == WRONG
    s.save('03', lang, t['short'])

    # 4: one for the left
    s = Sheet(700, 280)
    cloth(s)
    row(s, 90, 45, 90)
    for x in X:
        s.add(sun(x - 24, 90, 10.5))
    s.add(big_hand(X[0] + 30, 152, .75, -4), sun(X[0] + 29, 150, 10.5))
    s.save('04', lang, t['left'])

    # 5: the same row two times
    s = Sheet(700, 290)
    cloth(s)
    row(s, 145, 36, 218)
    above = [x for x in X]
    below = [x for i, x in enumerate(X, 1) if i != STOLEN]
    assert len(above) + len(below) == RIGHT - 1
    for x in above:
        s.add(sun(x, 72, 17))
    for x in below:
        s.add(sun(x, 218, 17))
    s.save('05', lang, t['rows'])

    # 6: the end
    s = Sheet(700, 360)
    store(s, 300, None)
    table(s, 330, 340, 250, 96)
    s.add(bowl(290, 244, 1.05, 8))
    label(s, 402, 214, '', 32, 104)
    s.text(382, 225, RIGHT, size=32, bold=True)
    s.add(sun(428, 214, 15))
    s.add(guest('rufus', 130, 344, 1.5, 1, 58))
    s.add('<path d="M102 168 Q98 116 130 116 Q162 116 160 168 Z" fill="#d23b2c" stroke="#2b2b2b" stroke-width="2.4"/><path d="M134 168 H178" stroke="#2b2b2b" stroke-width="9" stroke-linecap="round"/><path d="M134 168 H178" stroke="#a82a1e" stroke-width="5" stroke-linecap="round"/>')
    s.add(walking_cat(580, 344, 1.5), sun(566, 290, 15, 10))
    s.save('06', lang, t['end'])

    # 7: at home
    s = Sheet(700, 250)
    cloth(s, '#d6e3cf')
    for i in range(HOME):
        x = 68 + 113 * i
        s.rect(x - 15, 88, 30, 74, '#fffdf7', DARK, 1.8)
        s.add(spoon(x - 33, 128, .9))
    s.save('07', lang, t['home'])


def walking_cat(x, y, k=1.0, look=1):
    """Euclid on his way, 70 k long and about 52 k high. (x, y) is the ground under his middle."""
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" fill="{kit.INK}" stroke="{kit.INK}" stroke-linecap="round" stroke-linejoin="round"><path d="M-24 -24 L-28 -2 M-14 -20 L-10 -2 M12 -20 L8 -2 M20 -22 L26 -2" stroke-width="7" fill="none"/>'
            '<path d="M-26 -24 Q-28 -36 -12 -36 H14 Q26 -36 24 -22 Q10 -14 -10 -16 Q-24 -16 -26 -24 Z"/><circle cx="31" cy="-40" r="11"/><path d="M22 -46 L23 -59 L31 -50 Z M33 -50 L40 -58 L40 -45 Z"/><path d="M-25 -30 Q-44 -34 -40 -56" fill="none" stroke-width="6"/>'
            f'<circle cx="35" cy="-41" r="1.7" fill="{CREAM}" stroke="none"/></g>')


if __name__ == '__main__':
    both(draw, TEXT)
