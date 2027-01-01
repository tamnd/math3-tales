"""The pictures of S4 3.5: the steps 350 to 449, from which the goat goes to door 400, get a stroke of chalk."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import DARK, GOLD, INK, room, stairs, wall, zita
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from rounding import FAR, NEAR, chalk, hand, hoof, mouth, near, newspaper, panes  # noqa: E402

DOOR, ABOUT = 400, 4400
BAND = [n for n in range(200, 700) if near(n, 100) == DOOR]
assert (BAND[0], BAND[-1], len(BAND)) == (350, 449, 100)

TEXT = {
    'en': dict(head=('The Goat Rests', 'at Door 400'), paper='The front page of a newspaper with a picture of door 400. Alice and Oliver stand beside it, and Alice points at the door',
               ask='The stairs from door 300 to door 500, with door 400 in the middle and a window at each tenth step', low='The steps 345 to 355 seen near. Alice stands on step 346 with her chalk, and the goat stands on step 353',
               high='The steps 446 to 454 seen near. The steps 446 to 449 have a stroke of chalk. Zita stands on step 450, and Alice stands behind her on step 449 with the chalk',
               band='The stairs from 300 to 500. Each step from 350 to 449 has a stroke of chalk. Below the door the blue piece goes from 350 to 399, and above it the red piece goes from 401 to 449',
               prints='The room behind door 400. Zita lies in the straw, and white hoof prints go over the whole floor and over the newspaper. Alice and Oliver stand there with open mouths',
               home='A paper with a line from 4300 to 4500 and a mark at each ten, and a yellow crayon'),
    'vi': dict(head=('Cô dê nghỉ', 'ở cửa 400'), paper='Trang nhất của tờ báo có hình cửa 400. Alice và Oliver đứng bên cạnh, Alice chỉ vào cánh cửa',
               ask='Cầu thang từ cửa 300 đến cửa 500, cửa 400 ở giữa, cứ mười bậc có một cửa sổ', low='Các bậc 345 đến 355 nhìn gần. Alice cầm phấn đứng ở bậc 346, cô dê đứng ở bậc 353',
               high='Các bậc 446 đến 454 nhìn gần. Các bậc 446 đến 449 có vệt phấn. Cô Zita đứng ở bậc 450, Alice cầm phấn đứng ngay phía sau, ở bậc 449',
               band='Cầu thang từ 300 đến 500. Mỗi bậc từ 350 đến 449 có một vệt phấn. Phía dưới cửa là đoạn xanh dương từ 350 đến 399, phía trên là đoạn đỏ từ 401 đến 449',
               prints='Căn phòng sau cửa 400. Cô Zita nằm trên rơm, dấu móng trắng in khắp sàn nhà và cả trên tờ báo. Alice và Oliver đứng há miệng',
               home='Tờ giấy có đoạn tia số từ 4300 đến 4500, có vạch ở mỗi chục, và một cây bút sáp màu vàng'),
}


def far(s, marks=()):
    at = stairs(s, 28, 400, 300, 500, 3.2, 1.36, labels=(300, 400, 500), chalk=marks, body=52, size=20)
    panes(s, at, 300, 400, 500)
    return at


def draw(lang, t, num):
    # 1: the newspaper
    s = Sheet(700, 430)
    wall(s)
    s.rect(0, 388, 700, 42, '#dcbb8c', DARK, 2)
    s.add(newspaper(66, 34, 1.06, -2, t['head'], str(DOOR)), kit.person('alice', 490, 404, 1.9, -1, 30), kit.person('oliver', 612, 404, 1.9, -1))
    s.save('01', lang, t['paper'])

    # 2: from where?
    s = Sheet(700, 470)
    far(s)
    s.save('02', lang, t['ask'])

    # 3: the lower end
    s = Sheet(700, 400)
    at = stairs(s, 9, 354, 345, 355, 62, 18, body=40, windows=False, size=20)
    (a, b), (c, d) = at(346), at(353)
    s.add(kit.person('alice', a, b, 1.55, 1, -10), chalk(a + 66, b - 90, 1.1, 30), zita(c, d, 1.45, 1))
    s.save('03', lang, t['low'])

    # 4: the upper end
    s = Sheet(700, 400)
    at = stairs(s, 8, 354, 446, 454, 76, 21, body=40, windows=False, size=20)
    for n in range(446, 450):
        u, v = at(n)
        s.rect(u - 26, v - 7, 52, 7, '#ffffff', '#8a7f6a', 1.2, r=3)
    (a, b), (c, d) = at(449), at(450)
    u, v = hand('alice', a - 14, b - 5, 1.5, 1, -38)
    s.add(kit.person('alice', a - 14, b - 5, 1.5, 1, -38), zita(c + 11, d, 1.25, 1), chalk(u + 6, v + 6, 1.1, 50))
    s.save('04', lang, t['high'])

    # 5: the whole band
    s = Sheet(700, 470)
    at = far(s, BAND)
    for first, last, colour in ((350, 399, FAR), (401, 449, NEAR)):
        u, v = at(first)[0] - 1.6, at(last)[0] + 1.6
        s.line(u, 74, v, 74, colour, 7)
        w, n = (u, first) if first < DOOR else (v, last)
        s.line(w, 66, w, at(n)[1] - 2, colour, 2, '5 5')
        s.text((u + v) / 2, 54, str(last - first + 1), size=30, bold=True)
    s.dot(at(400)[0], 74, GOLD, 8)
    s.text(at(400)[0], 54, '1', size=30, bold=True)
    for n in (350, 449):
        x, y = at(n)
        s.line(x, y + 20, x, y + 34, DARK, 2)
        s.rect(x - 26, y + 32, 52, 32, '#ffffff', DARK, 1.8, r=5)
        s.text(x, y + 56, str(n), size=22, bold=True)
    s.save('05', lang, t['band'])

    # 6: hoof prints
    s = Sheet(700, 430)
    room(s, DOOR, 230, window=(330, 110))
    s.add(newspaper(330, 300, .34, 14, t['head'], str(DOOR)))
    s.add('<path d="M420 372 Q440 330 560 334 Q680 330 694 376 Q690 404 560 404 Q430 404 420 372 Z" fill="#e6c862" stroke="#a9812c" stroke-width="2"/>')
    for i in range(18):
        s.line(440 + i * 14, 380 - i * 13 % 34, 456 + i * 14, 374 - i * 13 % 34, '#a9812c', 2)
    s.add(zita(570, 392, 1.5, -1, rest=True))
    for x0, y0, x1, y1, n in ((8, 300, 318, 276, 8), (350, 252, 690, 262, 8), (420, 302, 20, 372, 9), (30, 408, 400, 414, 9)):
        for i in range(n):
            x, y = x0 + (x1 - x0) * i / (n - 1), y0 + (y1 - y0) * i / (n - 1)
            s.add(hoof(round(x, 1), round(y + (7 if i % 2 else -7), 1), 1.05, (180 if x1 < x0 else 0) + (8 if i % 2 else -8)))
    s.add(kit.person('alice', 84, 340, 1.45, 1), mouth(84, 340, 1.45, 1, 104, 'oh'), kit.person('oliver', 180, 330, 1.45, 1), mouth(180, 330, 1.45, 1, 118, 'oh'))
    s.save('06', lang, t['prints'])

    # 7: at home
    s = Sheet(700, 200)
    s.rect(0, 0, 700, 200, '#eadcc4')
    s.rect(14, 20, 672, 120, '#fffdf7', DARK, 2.2, r=3)
    place = lambda n: 50 + (n - 4300) * 3                                          # noqa: E731
    s.line(30, 74, 670, 74, INK, 3)
    for n in range(4300, 4501, 10):
        long = n % 100 == 0
        s.line(place(n), 56 if long else 64, place(n), 92 if long else 84, INK, 3 if long else 2)
        if long:
            s.text(place(n), 122, str(n), size=26, bold=True)
    s.add(f'<g transform="translate(470 168) rotate(-4)" stroke="{INK}" stroke-width="2"><rect x="-70" y="-10" width="130" height="20" rx="3" fill="#f2c230"/><path d="M60 -8 L84 -3 V3 L60 8 Z" fill="#f2c230"/><path d="M-44 -10 V10 M40 -10 V10" stroke="#a9812c" stroke-width="3"/></g>')
    s.save('07', lang, t['home'])


assert near(4350, 100) == near(4449, 100) == ABOUT
both(draw, TEXT)
