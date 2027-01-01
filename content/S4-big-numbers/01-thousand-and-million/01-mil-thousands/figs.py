"""The pictures of S4 1.1: Vesta's board with 4007, two plates on the ground, and the same number with brass buttons in four glasses."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from landing import CREAM, DARK, INK, WOOD
from lighthouse import board, guest, plate, quay, stairs, tag, tower
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from thousand import broom, button, glass, little_tower  # noqa: E402

SWEPT = 4007
DIGITS = [int(d) for d in str(SWEPT)]
WORTH = (1000, 100, 10, 1)
assert sum(d * w for d, w in zip(DIGITS, WORTH, strict=True)) == SWEPT and 4 * 10 + 7 == 47
HOME = (2354, 3046, 4007)

TEXT = {
    'en': dict(first='Vesta stands with her broom beside a board with four hooks at the front door; on the plates are 4, 0, 0 and 7', wind='The wind has blown two plates with a 0 from the board; the 4 and the 7 still hang there, and Oliver points at them',
               worth='Four glasses with one button each; the first button stands for the whole stairs, the second for the steps from door to door, the third for the steps from window to window, the last for one step', pushed='The glass with 4 buttons and the glass with 7 buttons stand side by side; the two empty glasses are far away on the floor, and Oliver is glad',
               both='At the left four whole lighthouses in gold and 7 steps; at the right one lighthouse with only 47 steps in gold at the bottom', back='Four glasses with 4, 0, 0 and 7 buttons stand under the four hooks of the board', nails='Vesta nails the two plates with a 0 on the board; the 4 and the 7 hang on their hooks',
               home='Four empty cups with the cards 1000, 100, 10 and 1, a heap of buttons and the cards 2354, 3046 and 4007', steps='steps'),
    'vi': dict(first='Bác Vesta cầm chổi đứng cạnh tấm bảng bốn cái móc ở cửa trước; trên các tấm gỗ là 4, 0, 0 và 7', wind='Gió thổi rơi hai tấm gỗ có số 0; số 4 và số 7 còn treo trên bảng, Oliver chỉ tay vào đó',
               worth='Bốn chiếc cốc, mỗi cốc một cái cúc; cúc thứ nhất là cả cầu thang, cúc thứ hai là các bậc từ cửa này đến cửa kia, cúc thứ ba là các bậc từ cửa sổ này đến cửa sổ kia, cúc cuối cùng là một bậc', pushed='Cốc có 4 cái cúc và cốc có 7 cái cúc đứng sát nhau; hai chiếc cốc rỗng bị để ra xa, Oliver rất vui',
               both='Bên trái là bốn ngọn hải đăng tô vàng từ chân lên đỉnh và thêm 7 bậc; bên phải là một ngọn hải đăng chỉ có 47 bậc dưới cùng tô vàng', back='Bốn chiếc cốc có 4, 0, 0 và 7 cái cúc đứng dưới bốn cái móc của tấm bảng', nails='Bác Vesta đóng đinh hai tấm gỗ có số 0 vào bảng; số 4 và số 7 vẫn treo trên móc',
               home='Bốn chiếc cốc rỗng có thẻ 1000, 100, 10 và 1, một nhúm cúc áo và ba tấm thẻ 2354, 3046 và 4007', steps='bậc'),
}


def stand(s, x, y, k, foot):
    """Two posts that hold the board beside the door."""
    for u in (40, 304):
        s.rect(x + u * k - 6, y - 20, 12, foot - y + 20, WOOD, DARK, 2)


def label(s, x, y, words, size=24):
    w = (len(words) * .56 + .9) * size
    s.rect(x - w / 2, y, w, size * 1.45, CREAM, INK, 2, r=5)
    s.text(x, y + size * 1.07, words, size=size, bold=True)


def draw(lang, t, num):
    # 1: the board
    s = Sheet(700, 440)
    quay(s, 330, door_at=100)
    stand(s, 232, 84, .92, 344)
    board(s, 232, 84, str(SWEPT), .92)
    s.add(guest('vesta', 620, 420, 1.75, -1, -8), broom(540, 318, 1.25, -6))
    s.save('01', lang, t['first'])

    # 2: the wind
    s = Sheet(700, 460)
    quay(s, 330, door_at=100)
    stand(s, 232, 84, .92, 344)
    board(s, 232, 84, '4  7', .92)
    for a, b, w in ((590, 60, 74), (560, 92, 110), (600, 236, 80), (214, 40, 40)):
        s.path(f'M{a + w} {b} H{a} q-22 0 -22 14 q0 12 14 12 q10 0 9 -10', stroke='#5f8ea0', width=4, extra='stroke-linecap="round"')
    s.add(plate(430, 396, 0, .86, 74), plate(286, 402, 0, .86, -66))
    s.add(kit.person('oliver', 556, 446, 1.7, -1, 48), kit.person('alice', 648, 448, 1.7, -1, -62))
    s.save('02', lang, t['wind'])

    # 3: what one button stands for
    s = Sheet(700, 560)
    s.rect(0, 0, 700, 400, '#fdf6e6')
    s.rect(0, 400, 700, 160, '#cba06b')
    s.line(0, 400, 700, 400, DARK, 2.4)
    for x in (244, 400, 560):
        s.line(x, 20, x, 384, '#d9cfbd', 2, '3 8')
    tower(s, 142, 370, 286, half=60, labels=range(100, 1000, 100), rooms=True)
    s.arrow(224, 370, 224, 84, '#c03d0a', 5, head=18)
    tower(s, 334, 370, 230, 0, 100, 44, labels={0, 100}, rooms=False, side=-1)
    s.arrow(388, 370, 388, 142, '#c03d0a', 5, head=18)
    stairs(s, 418, 352, 10, 20, 10.4, 13, labels=(), body=16, behind=False, doors=False)
    s.arrow(436, 336, 536, 204, '#c03d0a', 5, head=18)
    s.path('M590 370 V318 H636 V266 H682 V370 Z', fill=WOOD, stroke=DARK, width=2.4)
    s.rect(590, 314, 47, 9, '#d6b384', DARK, 1.6)
    s.rect(636, 262, 47, 9, '#d6b384', DARK, 1.6)
    s.arrow(613, 306, 656, 254, '#c03d0a', 5, head=18)
    for x, w in zip((142, 322, 484, 636), WORTH, strict=True):
        s.add(glass(x, 508, 1, .92))
        label(s, x, 514, '?' if w == 1000 else str(w))
    s.save('03', lang, t['worth'])

    # 4: two glasses side by side
    s = Sheet(700, 420)
    quay(s, 250, door_at=None)
    s.add(kit.person('oliver', 110, 420, 2.1, 1, -6))
    s.rect(0, 318, 700, 102, '#cba06b')
    s.line(0, 318, 700, 318, DARK, 2.4)
    s.add(glass(304, 398, DIGITS[0], 1.5), glass(454, 398, DIGITS[3], 1.5), glass(590, 346, 0, .85), glass(648, 402, 0, .85))
    s.save('04', lang, t['pushed'])

    # 5: the two numbers on the stairs
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#dff0f4')
    s.rect(0, 372, 700, 48, '#d9cfbd')
    s.line(0, 372, 700, 372, DARK, 2.4)
    s.line(524, 20, 524, 372, INK, 2, '4 8')
    for i in range(5):
        little_tower(s, 58 + i * 100, 372, 270, 36, 1 if i < 4 else DIGITS[3] / 1000)
    little_tower(s, 612, 372, 270, 36, 47 / 1000)
    tag(s, 462, 371, '7', 22, -60, 24)
    s.text(262, 402, f'{SWEPT} {t["steps"]}', size=26, bold=True)
    s.text(610, 402, f'47 {t["steps"]}', size=26, bold=True)
    s.save('05', lang, t['both'])

    # 6: each glass under its hook
    s = Sheet(700, 440)
    quay(s, 290, door_at=None)
    for x in (70, 606):
        s.rect(x, 20, 18, 320, WOOD, DARK, 2)
    s.rect(0, 330, 700, 110, '#cba06b')
    s.line(0, 330, 700, 330, DARK, 2.4)
    k = 1.6
    hooks = board(s, 76, 48, '4  7', k)
    for i, d in enumerate(DIGITS):
        s.add(glass(hooks(i)[0], 418, d, 1.12))
    s.save('06', lang, t['back'])

    # 7: the zeros are nailed
    s = Sheet(700, 430)
    quay(s, 330, door_at=None)
    stand(s, 60, 70, 1.15, 348)
    hooks = board(s, 60, 70, '4007', 1.15)
    for i in (1, 2):
        a, b = hooks(i)
        for u, v in ((-24, -4), (24, -4), (-24, 58), (24, 58)):
            s.dot(a + u * 1.15, b + v * 1.15, '#3b3a36', 5)
            s.dot(a + u * 1.15 - 1.5, b + v * 1.15 - 1.5, '#cfd6da', 1.8)
    s.add(guest('vesta', 596, 418, 1.9, -1, 8))
    a, b = 596 - 1.9 * GRIP[0], 418 - 1.9 * GRIP[1]
    s.add(f'<g transform="translate({a:.1f} {b:.1f}) rotate(-12)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><rect x="-5" y="-62" width="10" height="82" rx="4" fill="#c98f4e"/><path d="M-30 -84 H20 Q26 -74 20 -62 H-30 Z" fill="#8a949a"/></g><circle cx="{a:.1f}" cy="{b:.1f}" r="9" fill="{kit.SKIN}"/>')
    s.save('07', lang, t['nails'])

    # 8: at home
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#cfe2e3')
    for i, w in enumerate(WORTH):
        x = 100 + i * 166
        s.add(glass(x, 236, 0, 1.25))
        label(s, x, 244, str(w))
    for i, n in enumerate(HOME):
        label(s, 110 + i * 150, 330, str(n), 34)
    for i in range(14):
        s.add(button(520 + (i % 5) * 36 + (i // 5) * 14, 334 + (i // 5) * 34, 14))
    s.save('08', lang, t['home'])


GRIP = (0, 0)


def grip(h, wide, arm):
    """Where the hand of a guest is, from the feet and with k = 1, as lighthouse.guest puts it."""
    from math import cos, radians, sin
    return wide - 4 + 42 * cos(radians(arm)), h - 36 - 6 + 42 * sin(radians(arm))


if __name__ == '__main__':
    from lighthouse import GUESTS
    GRIP = grip(GUESTS['vesta']['h'], GUESTS['vesta']['wide'], 8)
    both(draw, TEXT)
