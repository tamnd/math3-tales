"""The pictures of S2 11.4: a cat on an open book, from twenty to four until a quarter past four.

Every time is counted in minutes since midnight of the clock. The asserts compare the true 35 minutes with the 75 that come out of the columns.
"""
import kit
from landing import jump
from lane import CREAM, DARK, INK, RUST, TRAY, TRAYS, columns, euclid_asleep, guest, open_line, room, town_clock
from sheet import Sheet, both

ASLEEP, AWAKE = (3, 40), (4, 15)
minutes = lambda t: 60 * t[0] + t[1]                                 # noqa: E731
FULL = minutes((4, 0))
FIRST, SECOND = FULL - minutes(ASLEEP), minutes(AWAKE) - FULL
LONG = minutes(AWAKE) - minutes(ASLEEP)
assert (FIRST, SECOND, LONG) == (20, 15, 35) and FIRST + SECOND == LONG
assert 415 - 340 == 75 == LONG + len(range(60, 100))                  # the columns count forty minutes, 3:60 to 3:99, that no clock has
AGAIN, UP = (4, 20), (5, 10)
assert minutes(UP) - minutes(AGAIN) == 50 == 40 + 10                  # the second sleep
DRAW = ((5, 45), (6, 0), (6, 20))
assert minutes(DRAW[2]) - minutes(DRAW[0]) == 15 + 20


def desk(s, x, y, w):
    """A table seen a little from above, and the open book on it."""
    for a in (x + 18, x + w - 18):
        s.line(a, y + 50, a, y + 150, DARK, 11)
    s.poly([(x + 26, y), (x + w - 26, y), (x + w, y + 66), (x, y + 66)], fill='#c69a68', stroke=DARK, width=3)
    s.rect(x, y + 66, w, 16, '#a9784a', DARK, 3, r=3)
    m = x + w / 2
    s.poly([(m - 112, y + 6), (m + 112, y + 6), (m + 128, y + 58), (m - 128, y + 58)], fill=CREAM, stroke=INK, width=2.4)
    for i, name in enumerate(TRAYS):
        for side in (-1, 1):
            a = m + side * 66 - 36 + 24 * i
            b = m + side * 74 - 39 + 26 * i
            s.poly([(a, y + 12), (a + 24, y + 12), (b + 26, y + 52), (b, y + 52)], fill=TRAY[name][0], stroke=INK, width=1)
    s.line(m, y + 6, m, y + 58, INK, 2)


def storehouse(s, time):
    room(s, 280)
    s.add(town_clock(575, 120, 92, *time))
    s.add(guest('luka', 120, 418, 1.45, 1, holding=False))
    desk(s, 200, 300, 330)


TEXT = {
    'en': dict(asleep='A room with a clock that shows twenty to four. On a table lies an open book, and on the book sleeps a black cat. Luka stands beside it with a pencil behind each ear', columns='Three columns in the colours of the trays: 415 minus 340 is 75',
               clocks='Two clocks. A shows twenty to four, the long hand at the 8. B shows a quarter past four, the long hand at the 3', line='A chalk line with three marks: 3:40, 4:00 and 4:15', hops='The same line with two hops: 20 from 3:40 to 4:00, and 15 from 4:00 to 4:15',
               again='The clock shows twenty past four. The cat lies on the open book once more, and Luka and Oliver stand beside the table', home='A line with the marks 5:45, 6:00 and 6:20. At the left end lies a pencil, at the right end stands a drawing of a house'),
    'vi': dict(asleep='Trong phòng có đồng hồ chỉ 4 giờ kém 20 phút. Trên bàn là cuốn sổ mở, một chú mèo đen nằm ngủ trên sổ. Chú Luka đứng bên cạnh, mỗi bên tai giắt một cây bút chì', columns='Ba cột mang màu của ba khay: 415 trừ 340 bằng 75',
               clocks='Hai chiếc đồng hồ. Đồng hồ A chỉ 3 giờ 40 phút, kim dài ở số 8. Đồng hồ B chỉ 4 giờ 15 phút, kim dài ở số 3', line='Một vạch phấn có ba dấu: 3:40, 4:00 và 4:15', hops='Vẫn vạch phấn ấy, thêm hai bước nhảy: 20 từ 3:40 tới 4:00, 15 từ 4:00 tới 4:15',
               again='Đồng hồ chỉ 4 giờ 20 phút. Chú mèo lại nằm trên cuốn sổ mở, chú Luka và Oliver đứng cạnh bàn', home='Một vạch có ba dấu 5:45, 6:00 và 6:20. Đầu bên trái có cây bút chì, đầu bên phải có bức tranh vẽ ngôi nhà'),
}


def words(t):
    return f'{t[0]}:{t[1]:02d}'


def line_of(s, y, first, full, last):
    return open_line(s, 70, y, 560, minutes(first), minutes(last), {minutes(t): words(t) for t in (first, full, last)}, size=34, dust=False)


def draw(lang, t, num):
    # 1: the cat on the book
    s = Sheet(700, 470)
    storehouse(s, ASLEEP)
    s.add(euclid_asleep(365, 314, 1.7))
    s.save('01', lang, t['asleep'])

    # 2: the columns
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, CREAM)
    columns(s, 206, 22, 415, 340, '−', way=lang, size=72)
    s.save('02', lang, t['columns'])

    # 3: two clocks
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f3e4c8')
    for x, name, time in ((180, 'A', ASLEEP), (520, 'B', AWAKE)):
        s.add(town_clock(x, 155, 138, *time))
        s.text(x, 340, name, size=34, bold=True)
    s.save('03', lang, t['clocks'])

    # 4 and 5: the line, and the line with its hops
    for name, hops in (('04', False), ('05', True)):
        s = Sheet(700, 250)
        s.rect(0, 0, 700, 250, '#e8d6b4')
        at = line_of(s, 170, ASLEEP, (4, 0), AWAKE)
        if hops:
            for a, b in ((minutes(ASLEEP), FULL), (FULL, minutes(AWAKE))):
                jump(s, at(a), at(b), 162, 74)
                s.text((at(a) + at(b)) / 2, 70, str(b - a), colour=RUST, size=40, bold=True)
        s.save(name, lang, t['hops' if hops else 'line'])

    # 6: once more
    s = Sheet(700, 470)
    storehouse(s, AGAIN)
    s.add(euclid_asleep(365, 314, 1.7), kit.person('oliver', 610, 425, 1.45, -1))
    s.save('06', lang, t['again'])

    # 7: at home
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#cba06b')
    s.rect(24, 20, 652, 250, '#fff', INK, 2, r=4)
    line_of(s, 200, *DRAW)
    s.add(f'<g transform="translate(58 160) rotate(-38)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M0 0 L16 -8 H92 V8 H16 Z" fill="#f2c230"/><path d="M0 0 L16 -8 V8 Z" fill="#f6dfbe"/></g>')
    s.rect(580, 60, 84, 100, CREAM, INK, 2, r=2)
    s.path('M596 144 V112 L622 84 L648 112 V144 Z', fill='none', stroke=RUST, width=3.6)
    s.path('M615 144 V124 H629 V144', fill='none', stroke=RUST, width=3)
    s.save('07', lang, t['home'])


both(draw, TEXT)
