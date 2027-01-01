"""The pictures of S4 1.2: the brass counter at the front door goes from 9999 to 10 000, and Euclid was the visitor."""
# ruff: noqa: E501
import sys
from math import cos, pi, sin
from pathlib import Path

import kit
from landing import CREAM, DARK, INK, WOOD
from lighthouse import RED
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from thousand import counter, little_tower  # noqa: E402

BEFORE = 9999
AFTER = BEFORE + 1
EVENING = AFTER + 5 + 41                                                            # five people, and Euclid rolled over 41 times
LAST = 99999
assert AFTER == 10000 == 10 * 1000 and EVENING == 10046

TEXT = {
    'en': dict(pull='A man with a hat wants to step on the mat before the open door; a woman with a green cap holds him back, and a tall man holds the woman back; the brass counter above the door shows 009999', wheel='A round wheel with the digits 0 to 9 at its edge; the 9 stands in the window at the top, and an arrow shows which way the wheel turns',
               paw='Euclid, the black cat, sits beside the mat and puts one paw on it; behind him one sees the boots of the three people; the counter shows 009999', turn='The counter while five of its wheels are turning: four 9s go away and 0s come up, and in the second window from the left a 1 comes up after the 0',
               ten='The counter shows 010000, and below it stand ten small lighthouses, each with the number 1000', full='The counter shows 099999, and Oliver points at the first wheel, which still has a 0', night='In the evening Euclid lies on the mat and sleeps; the counter shows 010046, and the door is shut',
               home='Five strips of paper with the digits 0 to 9 stand side by side; in the red frame one reads 00098'),
    'vi': dict(pull='Người đàn ông đội mũ định bước lên tấm thảm trước cánh cửa mở; người phụ nữ đội mũ xanh lá kéo ông lại, người đàn ông cao lớn lại kéo người phụ nữ; máy đếm bằng đồng trên cửa hiện 009999', wheel='Một bánh xe tròn có các chữ số từ 0 đến 9 quanh vành; số 9 đang ở ô cửa trên cùng, mũi tên cho thấy bánh xe quay về phía nào',
               paw='Mèo đen Euclid ngồi cạnh tấm thảm, đặt một chân lên thảm; phía sau là những đôi giày của ba người khách; máy đếm hiện 009999', turn='Máy đếm khi năm bánh xe đang quay: bốn số 9 trôi đi và số 0 hiện lên, ở ô thứ hai từ bên trái thì số 1 hiện lên sau số 0',
               ten='Máy đếm hiện 010000, bên dưới là mười ngọn hải đăng nhỏ, mỗi ngọn ghi số 1000', full='Máy đếm hiện 099999, Oliver chỉ vào bánh xe đầu tiên vẫn còn là số 0', night='Buổi tối, Euclid nằm ngủ trên thảm; máy đếm hiện 010046, cửa đã đóng',
               home='Năm dải giấy có các chữ số từ 0 đến 9 đặt cạnh nhau; trong khung đỏ đọc được 00098'),
}
DOOR = 480


def front(s, n, shut=False, night=False, letter=True):
    """The front door from near: the white wall, the counter above the door, the mat before it and Vesta's letter with a cup and a cake."""
    s.rect(0, 0, 700, 500, '#c3cad8' if night else '#f7f4ec')
    for i, y in enumerate(range(40, 420, 56)):
        for j in range(5):
            s.line((j * 170 + i * 61) % 720, y, (j * 170 + i * 61) % 720 + 62, y, '#aeb6c6' if night else '#e3ddcf', 2.4)
    s.rect(0, 424, 700, 76, '#8d93a3' if night else '#d9cfbd')
    s.line(0, 424, 700, 424, DARK, 2.4)
    d = f'M{DOOR - 84} 424 V190 Q{DOOR - 84} 126 {DOOR} 126 Q{DOOR + 84} 126 {DOOR + 84} 190 V424 Z'
    s.path(d, fill=RED if shut else '#f3dfb4', stroke=DARK, width=7)
    if shut:
        s.path(f'M{DOOR - 28} 420 V132 M{DOOR + 28} 420 V132', stroke='#8f2d22', width=2.4)
        s.dot(DOOR + 58, 290, '#d9a93c', 8)
    else:
        for i in range(6):                                                         # the first steps of the long staircase
            s.rect(DOOR - 60 + i * 20, 404 - i * 20, 140 - i * 20, 20 * (i + 1) - 1 + 1, WOOD, DARK, 1.8)
        s.path(f'M{DOOR + 81} 190 V424', stroke=DARK, width=7)
    s.poly([(DOOR - 86, 440), (DOOR + 86, 440), (DOOR + 112, 484), (DOOR - 112, 484)], fill='#a9573a', stroke=DARK, width=2.6)
    s.poly([(DOOR - 72, 447), (DOOR + 72, 447), (DOOR + 90, 477), (DOOR - 90, 477)], stroke='#e6c774', width=3)
    counter(s, DOOR - 412 * .46, 12, n, .92)
    if letter:
        s.rect(594, 196, 92, 118, CREAM, INK, 2.2, r=3)
        s.dot(640, 204, '#8a949a', 4)
        s.add(f'<g stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M616 228 H646 Q644 252 631 252 Q618 252 616 228 Z" fill="#fff"/><path d="M646 232 q10 2 -3 12" fill="none"/><path d="M652 252 V236 L674 230 V252 Z" fill="#e6b06a"/><path d="M652 243 L674 240" stroke="#fff"/></g>')
        for i in range(3):
            s.line(606, 270 + i * 13, 674 - i * 14, 270 + i * 13, '#8a8272', 2.4)


def boots(s, x, y, colour, leg):
    for u in (0, 38):
        s.line(x + u, y - 96, x + u, y - 14, INK, 27)
        s.line(x + u, y - 96, x + u, y - 14, leg, 23)
        s.path(f'M{x + u - 13} {y} V{y - 26} H{x + u + 12} L{x + u + 14} {y - 14} Q{x + u + 32} {y - 12} {x + u + 32} {y} Z', fill=colour, stroke=INK, width=2.2)


def asleep(x, y, k):
    """Euclid asleep, rolled up; (x, y) is the middle below him."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><ellipse cy="-17" rx="42" ry="19" fill="#26241f"/><circle cx="-31" cy="-20" r="13" fill="#26241f"/>'
            f'<path d="M-42 -27 L-43 -42 L-32 -33 Z M-29 -33 L-20 -43 L-19 -28 Z" fill="#26241f"/><path d="M40 -12 Q52 2 20 1 Q-4 1 -22 -4" fill="none" stroke="#26241f" stroke-width="8"/><path d="M-40 -19 q3 3 6 0 M-30 -19 q3 3 6 0" fill="none" stroke="#f4ecd8" stroke-width="1.6"/></g>')


def draw(lang, t, num):
    # 1: nobody gets to the mat
    s = Sheet(700, 500)
    front(s, BEFORE)
    people = ((('magnus', dict(coat='#5a6b8c', hair='#7b4b2a')), 84, 458, 1.62, -12), ('officer', 186, 462, 1.72, 2), (('dealer', dict(hair='#3f4a5c')), 292, 462, 1.75, 22))
    for who, x, y, k, arm in people:
        s.add(kit.person(who, x, y, k, 1, arm))
    s.save('01', lang, t['pull'])

    # 2: one wheel
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#fdf6e6')
    x, y, r = 330, 226, 170
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e6c774" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r - 62}" fill="#d9b45c" stroke="{INK}" stroke-width="2.4"/><circle cx="{x}" cy="{y}" r="16" fill="#8a949a" stroke="{INK}" stroke-width="2.4"/>')
    for d in range(10):
        a = -pi / 2 + (d - 9) * pi / 5
        b = a + pi / 10
        s.line(round(x + (r - 62) * cos(b), 1), round(y + (r - 62) * sin(b), 1), round(x + r * cos(b), 1), round(y + r * sin(b), 1), INK, 2)
        s.text(round(x + (r - 31) * cos(a), 1), round(y + (r - 31) * sin(a) + 15, 1), str(d), size=42, bold=True)
    s.rect(x - 38, y - r - 8, 76, 76, 'none', RED, 6, r=6)
    q = [(x + (r + 24) * cos(pi * u / 180), y + (r + 24) * sin(pi * u / 180)) for u in range(-8, -56, -4)]
    s.path('M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in q), stroke='#c03d0a', width=5, opacity=0, extra='stroke-linecap="round"')
    s.arrow(*q[-2], *(round(v, 1) for v in (q[-1][0] - 8, q[-1][1] - 7)), '#c03d0a', 5, head=20)
    s.save('02', lang, t['wheel'])

    # 3: one paw
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f7f4ec')
    s.rect(0, 300, 700, 130, '#d9cfbd')
    s.line(0, 300, 700, 300, DARK, 2.4)
    counter(s, 350 - 206, 16, BEFORE, 1)
    boots(s, 24, 346, '#5b4327', '#5a5a66')
    boots(s, 116, 350, '#3b3a36', '#55753a')
    boots(s, 208, 346, '#7a4a2b', '#3f4a5c')
    s.poly([(440, 332), (610, 332), (650, 412), (410, 412)], fill='#a9573a', stroke=DARK, width=2.6)
    s.poly([(452, 342), (599, 342), (630, 402), (429, 402)], stroke='#e6c774', width=3)
    s.add(kit.cat(366, 394, 2.6, '#26241f', 1))
    s.add('<path d="M388 346 Q402 372 436 378" fill="none" stroke="#26241f" stroke-width="17" stroke-linecap="round"/><circle cx="442" cy="378" r="11" fill="#26241f"/>')
    s.save('03', lang, t['paw'])

    # 4: the wheels are turning
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#fdf6e6')
    counter(s, 350 - 206 * 1.62, 20, BEFORE, 1.62, turning={0: .5, 1: .5, 2: .5, 3: .5, 4: .5})
    s.save('04', lang, t['turn'])

    # 5: ten thousand
    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, '#dff0f4')
    s.rect(0, 420, 700, 60, '#d9cfbd')
    s.line(0, 420, 700, 420, DARK, 2.4)
    counter(s, 350 - 206, 18, AFTER, 1)
    for i in range(10):
        little_tower(s, 37 + i * 69.5, 420, 200, 25)
        s.text(round(37 + i * 69.5, 1), 448, '1000', size=24, bold=True)
    s.save('05', lang, t['ten'])

    # 6: the first wheel
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f7f4ec')
    counter(s, 190, 30, LAST, 1.16)
    s.add(kit.person('oliver', 110, 392, 2.3, 1, 62))
    s.save('06', lang, t['full'])

    # 7: in the evening
    s = Sheet(700, 500)
    front(s, EVENING, shut=True, night=True)
    s.add(asleep(DOOR, 472, 1.9))
    s.save('07', lang, t['night'])

    # 8: at home
    s = Sheet(700, 640)
    s.rect(0, 0, 700, 640, '#cfe2e3')
    size, mid = 32, 320
    for i, d in enumerate(map(int, '00098')):
        x = 210 + i * 70
        top = mid - size / 2 - d * size
        s.rect(x - 27, top, 54, 10 * size, '#fffdf7', INK, 2)
        for e in range(10):
            s.text(x, round(top + size * e + size * .78, 1), str(e), size=27, bold=True)
            if e:
                s.line(x - 27, top + size * e, x + 27, top + size * e, '#cfc6b2', 1.4)
    s.rect(170, mid - size / 2 - 3, 360, size + 6, 'none', RED, 6, r=5)
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
