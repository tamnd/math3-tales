"""The pictures of S4 1.5: Oliver counts one number each second, Vesta climbs one step for each, and a million stays far away."""
# ruff: noqa: E501
import sys
from math import cos, pi, sin
from pathlib import Path

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, clock
from lighthouse import FLASH, MINT, NIGHT, bubble, guest, room, stairs, tower, wall
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from thousand import group, mouth  # noqa: E402

THOUSAND, MILLION = 1000, 1000000
MINUTES, REST = divmod(THOUSAND, 60)
DAYS, LEFT = divmod(MILLION, 24 * 3600)
HOURS = LEFT / 3600
assert (MINUTES, REST) == (16, 40) and DAYS == 11 and 13 < HOURS < 14
SHEETS, ACROSS, DOWN = 20, 200, 250
assert SHEETS * ACROSS * DOWN == MILLION and 5 * ACROSS == 4 * DOWN == 1000

TEXT = {
    'en': dict(start='Oliver stands on the lowest step of the stairs and begins to count; Vesta is on the third step with a teapot; the clock on the wall shows one o\'clock', climb='The lighthouse cut open; Vesta has walked from the door to the step 700 while Oliver counts below',
               circles='Sixteen whole rounds of the clock hand and two thirds of one more round', clocks='The clock at one o\'clock when Oliver begins, and the clock at four, when the tea is ready', thousand='One thousand small lighthouses in 20 rows of 50; only the first one is golden',
               days='Eleven yellow days and eleven dark nights in turn, and a piece of one more day', tea='Oliver, Alice and Professor Abel stand around the kitchen table with their cups; nobody speaks, and the clock shows four', home='Twenty sheets of squared paper stuck on the wall, five in each row and four rows; each side is 1 m long',
               count='one, two, three ...', one='1 minute', part='40 seconds', begin='start', tea_time='tea'),
    'vi': dict(start='Oliver đứng ở bậc thấp nhất của cầu thang và bắt đầu đếm; bác Vesta cầm ấm trà đứng ở bậc thứ ba; đồng hồ trên tường chỉ một giờ', climb='Ngọn hải đăng bổ dọc; bác Vesta đã đi từ cửa lên đến bậc 700, còn Oliver đứng dưới đếm',
               circles='Mười sáu vòng quay trọn vẹn của kim đồng hồ và hai phần ba vòng nữa', clocks='Đồng hồ lúc một giờ, khi Oliver bắt đầu, và đồng hồ lúc bốn giờ, khi trà đã pha xong', thousand='Một nghìn ngọn hải đăng nhỏ xếp thành 20 dãy, mỗi dãy 50 ngọn; chỉ ngọn đầu tiên có màu vàng',
               days='Mười một ngày màu vàng và mười một đêm tối màu nối tiếp nhau, rồi thêm một phần của ngày nữa', tea='Oliver, Alice và ông Abel đứng quanh bàn bếp, mỗi người một tách trà; không ai nói gì, đồng hồ chỉ bốn giờ', home='Hai mươi tờ giấy kẻ ô dán trên tường, mỗi hàng năm tờ, có bốn hàng; mỗi cạnh dài 1 m',
               count='một, hai, ba ...', one='1 phút', part='40 giây', begin='bắt đầu', tea_time='giờ trà'),
}


def teapot(x, y, k=1.0, look=1, colour='#c9566b', lid='#a84257'):
    """A teapot, (x, y) is the middle of its foot; the spout points to look."""
    return f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"><path d="M-26 -34 Q-48 -36 -44 -18 Q-41 -8 -24 -10" fill="none" stroke-width="5"/><path d="M22 -14 Q38 -16 42 -38 L50 -36 Q46 -4 22 -2 Z" fill="{colour}"/><path d="M-20 0 Q-34 -12 -28 -30 Q-20 -44 0 -44 Q20 -44 28 -30 Q34 -12 20 0 Z" fill="{colour}"/><path d="M-16 -43 Q0 -54 16 -43 Z" fill="{lid}"/><circle cy="-52" r="4" fill="{GOLD}"/></g>'


def cup(x, y, k=1.0, steam=True):
    wisp = '<path d="M-5 -26 q-6 -7 0 -14 q6 -7 0 -14 M8 -26 q-6 -7 0 -14 q6 -7 0 -14" fill="none" stroke="#9fb9c0" stroke-width="2.6"/>' if steam else ''
    return group(x, y, k, wisp + '<path d="M17 -16 q13 0 9 9 q-3 6 -13 4" fill="none" stroke-width="3"/><path d="M-19 -20 H19 Q17 0 6 0 H-6 Q-17 0 -19 -20 Z" fill="#fff"/><path d="M-17 -11 H17" stroke="#5686b0" stroke-width="3"/>')


def pie(x, y, r, part, colour):
    """A round of the clock hand of which a part is done, from the top to the right."""
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>'
    if part == 1:
        return s + f'<circle cx="{x}" cy="{y}" r="{r - 4}" fill="{colour}"/>'
    a = 2 * pi * part
    return s + f'<path d="M{x} {y} V{y - r + 4} A{r - 4} {r - 4} 0 {int(part > .5)} 1 {x + (r - 4) * sin(a):.1f} {y - (r - 4) * cos(a):.1f} Z" fill="{colour}"/>'


def draw(lang, t, num):
    # 1: the start
    s = Sheet(700, 470)
    at = stairs(s, 250, 420, 0, 6, 76, 30, labels=range(1, 7), windows=False, doors=False, size=22)
    s.add(clock(118, 104, 66, 1))
    s.add(kit.person('oliver', *at(0), 1.7, -1, -40))
    bubble(s, 22, 196, 190, 62, (268, 270), (t['count'],), 21)
    x, y = at(3)
    s.add(teapot(x + 84, y - 124, .9), guest('vesta', x, y, 1.6, 1, 0))
    s.save('01', lang, t['start'])

    # 2: one step for each number
    s = Sheet(700, 560)
    s.rect(0, 0, 700, 560, '#dff0f4')
    s.rect(0, 520, 700, 40, '#d9cfbd')
    s.line(0, 520, 700, 520, DARK, 2.4)
    at = tower(s, 330, 520, 380, half=96, labels=range(100, 1001, 100), band=[(0, 700, GOLD)], size=20)
    x, y = at(700)
    s.add(guest('vesta', x + 20, y, .36, 1))
    s.arrow(486, 510, 486, y, RUST, 5, head=18)
    s.add(kit.person('oliver', 592, 536, 1.7, -1, 40))
    s.save('02', lang, t['climb'])

    # 3: sixteen minutes and forty seconds
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fffaf0')
    for i in range(MINUTES + 1):
        s.add(pie(66 + (i % 6) * 84, 62 + i // 6 * 88, 33, 1 if i < MINUTES else REST / 60, '#8fbadb'))
    s.text(160, 312, f'= {t["one"]}', size=24, bold=True, at='start')
    s.add(pie(132, 303, 15, 1, '#8fbadb'))
    s.line(446, 238, 486, 238, INK, 2, '3 6')
    s.text(496, 246, t['part'], size=24, bold=True, at='start')
    s.save('03', lang, t['circles'])

    # 4: from one to four
    s = Sheet(700, 330)
    wall(s)
    s.add(clock(170, 140, 110, 1), clock(530, 140, 110, 4))
    s.arrow(296, 140, 404, 140, RUST, 6, head=20)
    for x, words in ((170, t['begin']), (530, t['tea_time'])):
        s.rect(x - 82, 266, 164, 46, CREAM, INK, 2, r=5)
        s.text(x, 298, words, size=26, bold=True)
    s.save('04', lang, t['clocks'])

    # 5: a thousand lighthouses
    rows, per = 20, 50
    assert rows * per == MILLION // THOUSAND
    s = Sheet(700, 640)
    s.rect(0, 0, 700, 640, '#dff0f4')
    for i in range(rows * per):
        x, y = 26 + i % per * 13.2, 34 + i // per * 31
        lit = i == 0
        s.path(f'M{x - 4.5:.1f} {y} L{x - 3:.1f} {y - 18} H{x + 3:.1f} L{x + 4.5:.1f} {y} Z', fill=GOLD if lit else '#fff', stroke=INK, width=1.6 if lit else 1)
        s.path(f'M{x - 4:.1f} {y - 18} H{x + 4:.1f} L{x:.1f} {y - 25} Z', fill='#c0392b' if lit else '#8fa3ad')
    s.ring(26, 21, 15, 20, RUST, 3, dash='')
    s.save('05', lang, t['thousand'])

    # 6: days and nights
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#fffaf0')
    size = 106
    for i in range(DAYS + 1):
        x, y = 30 + i % 6 * size, 26 + i // 6 * 130
        whole = i < DAYS
        s.rect(x, y, size - 6, 100, '#fffdf7', '#b79a6a', 1.6, r=6)
        part = 1 if whole else HOURS / 24
        s.rect(x + 3, y + 3, 50 * min(1, part * 2) - 3, 94, FLASH)
        s.rect(x + 50, y + 3, (size - 59) * max(0, part * 2 - 1), 94, NIGHT)
        s.dot(x + 25, y + 50, '#f0a92e', 15)
        if whole:
            s.add(f'<path d="M{x + 80} {y + 36} a15 15 0 1 0 6 24 a12 12 0 0 1 -6 -24 Z" fill="#fdf3d0"/>')
    s.save('06', lang, t['days'])

    # 7: a quiet tea
    s = Sheet(700, 470)
    room(s, None, 320, (600, 130), '#f6ead0')
    s.add(clock(108, 96, 62, 4))
    s.add(kit.person('abel', 560, 440, 1.95, -1, -20), kit.person('alice', 410, 420, 1.95, -1, -20))
    s.add(kit.person('oliver', 180, 440, 1.95, 1, -8), mouth(180, 440, 1.95, 1, 118, 'sad'))
    s.path('M236 346 H440 V362 H236 Z M252 362 V450 H266 V362 M410 362 V450 H424 V362', fill=WOOD, stroke=DARK, width=2.4)
    s.add(teapot(322, 346, .9, 1, '#6d9ec6', '#5686b0'), cup(258, 346, .95), cup(378, 346, .95), cup(420, 346, .95))
    s.add(kit.cat(620, 448, 1.3, look=-1))
    s.save('07', lang, t['tea'])

    # 8: at home
    s = Sheet(700, 520)
    s.rect(0, 0, 700, 520, MINT)
    side, x0, y0 = 420, 150, 30
    w, h = side / 5, side / 4
    for i in range(SHEETS):
        x, y = x0 + i % 5 * w, y0 + i // 5 * h
        s.rect(x, y, w, h, '#fffdf7')
        for u in range(1, 20):
            s.line(round(x + w * u / 20, 1), y, round(x + w * u / 20, 1), y + h, '#f0b9a6', 1.2 if u % 10 == 0 else .6)
        for v in range(1, 25):
            s.line(x, round(y + h * v / 25, 1), x + w, round(y + h * v / 25, 1), '#f0b9a6', 1.2 if v % 10 == 0 else .6)
        s.rect(x, y, w, h, 'none', INK, 2)
    s.rect(x0, y0, side / 10, side / 100, GOLD, INK, 1.2)
    s.size(x0, y0 + side + 24, x0 + side, y0 + side + 24)
    s.size(x0 - 24, y0, x0 - 24, y0 + side)
    s.text(x0 + side / 2, y0 + side + 58, '1 m', size=26, bold=True)
    s.text(x0 - 66, y0 + side / 2 + 8, '1 m', size=26, bold=True)
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
