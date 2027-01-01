"""The pictures of tale S4 8.1. The lamp flashes every 6 seconds, and the program draws each flash from that number."""
# ruff: noqa: E501
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit  # noqa: E402
from lighthouse import CREAM, DARK, FLASH, GOLD, INK, NIGHT, RUST  # noqa: E402
from mirrors import camera, card, crown, lamp, photo, shadow, sheet_on_wall, silhouette, spark, stool, top_room  # noqa: E402
from sheet import Sheet, both  # noqa: E402

EVERY, FIRST, GOOD, LAST = 6, 20, 42, 54

TEXT = {
    'en': dict(second='second', t1='The lamp is dark, the dial of the camera is empty, and Euclid sits on a stool before a white sheet', t2='A flash, and a large shadow of a cat on the sheet', t3='Oliver holds a picture that is all black',
               t4='The seconds from 0 to 24 with the flashes and the camera', t5='Hops of six, and most cards are empty', t6='The picture of second 42: the cat and his shadow, Clara, Alice and Oliver', t7='The picture of second 54: a crown on the stool, its large shadow, and no cat'),
    'vi': dict(second='giây', t1='Đèn còn tối, mặt máy ảnh chưa có số, mèo Euclid ngồi trên ghế đẩu trước tấm vải trắng', t2='Đèn nháy, trên tấm vải có bóng một con mèo to', t3='Oliver cầm một bức ảnh đen kịt',
               t4='Các giây từ 0 đến 24, có những lần đèn nháy và chiếc máy ảnh', t5='Những bước nhảy dài sáu, phần lớn các thẻ còn trống', t6='Bức ảnh ở giây 42: mèo và bóng mèo, bà Clara, Alice và Oliver', t7='Bức ảnh ở giây 54: trên ghế có chiếc vương miện, sau ghế là bóng vương miện thật to, không có mèo'),
}


def scene(s, on):
    """The lamp, the cat and the sheet. The light goes from the left to the right, and everybody looks away from the lamp."""
    top_room(s, 300)
    sheet_on_wall(s, 462, 44, 222, 246, lit=on)
    if on:
        s.poly([(60, 180), (462, 46), (462, 288)], fill=FLASH, opacity=.5)
        s.add(shadow(575, 290, 3.3))
    s.add(lamp(60, 322, 1.0, on), stool(380, 326, .85), kit.cat(380, 274, .95, '#15181f' if on else '#0f1218'))


def inside(cat, tail=False):
    """What the camera sees: the sheet in the light, the stool, the three people."""
    def draw(s, x, y, b):
        k = b / 260
        s.rect(x + 1, y + 1, b - 2, b - 2, '#fff7d6')
        floor = y + 226 * k
        s.rect(x + 1, floor, b - 2, y + b - 1 - floor, '#a8926d')
        if cat:
            s.add(shadow(round(x + 130 * k, 1), round(floor, 1), 3.3 * k))
        else:
            s.add(silhouette(crown(x + 130 * k, y + 176 * k, 2.7 * k)))
        who = [('clara', 230, 244, 1.05, -1), ('oliver', 32, 242, 1.0, 1), ('alice', 72, 250, 1.0, 1)]
        for name, u, _v, big, look in who:                                   # they stand near the sheet, so their shadows are only a little larger; each one falls away from the lamp
            s.add(silhouette(kit.person(name, round(x + (u + (16 if u > 130 else -15)) * k, 1), round(floor + 6 * k, 1), 1.14 * big * k, look), '#6b6872'))
        s.rect(x + 1, floor, b - 2, y + b - 1 - floor, '#a8926d')
        for name, u, v, big, look in who:
            s.add(kit.person(name, round(x + u * k, 1), round(y + v * k, 1), big * k, look))
        s.add(stool(x + 130 * k, y + 250 * k, .9 * k))
        if cat:
            s.add(kit.cat(round(x + 130 * k, 1), round(y + 195 * k, 1), .95 * k, '#15181f'))
        else:
            s.add(crown(x + 130 * k, y + 195 * k, 1.1 * k))
    return draw


def draw(lang, t, num):
    s = Sheet(700, 350)
    scene(s, False)
    s.add(camera(262, 346, .66), kit.person('clara', 122, 330, 1.0, 1), kit.person('alice', 160, 344, 1.0, 1), kit.person('oliver', 204, 342, 1.0, 1, -12))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 350)
    scene(s, True)
    s.add(camera(262, 346, .66), kit.person('clara', 122, 330, 1.0, 1), kit.person('alice', 160, 344, 1.0, 1, -20), kit.person('oliver', 204, 342, 1.0, 1, -8))      # all of them stand under the beam
    s.save('02', lang, t['t2'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dfe5ef')
    s.rect(0, 262, 700, 38, '#8d7a5e')
    photo(s, 262, 34, 190)
    s.add(kit.person('oliver', 196, 280, 1.45, 1, 24), kit.person('alice', 528, 280, 1.45, -1, 10), camera(64, 288, 1.0, FIRST))
    s.save('03', lang, t['t3'])

    s = Sheet(700, 270)                                                     # the seconds from 0 to 24
    x = lambda n: 32 + n * 25.9                                              # noqa: E731
    s.rect(14, 70, 672, 92, NIGHT, DARK, 2, r=10)
    flashes = [n for n in range(1, 25) if n % EVERY == 0]
    assert flashes == [6, 12, 18, 24] and FIRST not in flashes
    for n in range(25):
        s.line(x(n), 162, x(n), 174 if n % EVERY else 182, INK, 2 if n % EVERY else 3)
    for n in flashes:
        s.rect(x(n) - 9, 71, 18, 90, FLASH, opacity=.55)
        s.add(spark(x(n), 116))
        s.text(x(n), 206, n, size=24, bold=True)
    s.text(x(0), 206, 0, size=24, bold=True)
    s.text(x(FIRST), 206, FIRST, size=24, bold=True)
    s.add(camera(x(FIRST) - 1, 124, .62, '', legs=False))
    s.arrow(x(FIRST), 66, x(FIRST), 154, GOLD, 3.5)
    s.text(350, 246, t['second'], size=20)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 210)                                                     # the hops of six
    step = 70
    s.line(26, 130, 26 + 9 * step + 20, 130, INK, 2.5)
    for i in range(10):
        u = 26 + i * step
        s.line(u, 122, u, 138, INK, 3)
        if i:
            s.path(f'M{u - step + 4} 120 Q{u - step / 2} 40 {u - 5} 112', stroke=RUST, width=3.5, opacity=0)
            s.poly([(u - 2, 121), (u - 15, 113), (u - 4, 104)], fill=RUST)
            s.text(u - step / 2, 62, '+6', size=20, bold=True)
            card(s, u, 168, i * EVERY if i <= 3 else '', 56, 42, CREAM if i <= 3 else '#fff')
    assert GOOD // EVERY <= 9 and LAST == 9 * EVERY and GOOD == 7 * EVERY
    s.text(26, 176, 0, size=22, bold=True)
    s.save('05', lang, t['t5'])

    for name, second, cat in (('06', GOOD, True), ('07', LAST, False)):
        assert second % EVERY == 0
        s = Sheet(700, 360)
        s.rect(0, 0, 700, 360, '#eadfc8')
        for y in range(40, 360, 46):
            s.line(0, y, 700, y, '#d9cbae', 1.8)
        photo(s, 196, 14, 300, lambda a, b, c, s=s, cat=cat: inside(cat)(s, a, b, c))
        s.add(camera(92, 322, 1.25, second))
        if not cat:
            s.path('M640 262 C596 262 600 222 622 214', stroke='#15181f', width=12, opacity=0, extra='stroke-linecap="round"')
            s.path('M700 226 Q650 216 640 258 L644 318 H700 Z', fill='#15181f')
        else:
            photo(s, 548, 214, 96)
        s.save(name, lang, t['t6' if cat else 't7'])


both(draw, TEXT)
