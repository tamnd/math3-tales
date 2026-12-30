"""The pictures of T1 2.8: two positions of the plates, one clock and two dials, two switches, the units of 15, six rings."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FIFTEEN, RINGS, STONES, way

Dial = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))['Dial']
LAMP = '#f2c230'
HOURS = (ORANGE, BLUE, '#8fce9f', LAMP)

TEXT = {
    'en': dict(wrong='does not turn', good='turns', hour='white: hours', stone='colour: stones', five='units of 5', ten='units of 10', clock='clock with 4 hours', times2='times 2', times3='times 3', plus='plus 1',
               left='3: left switch', right='5: right switch', ring1='ring of 1 hour', ring='ring of {} hours',
               t1='Two pairs of plates. On the left hour 1 lies beside stone 1, on the right hour 0 lies beside stone 1 and hour 1 beside stone 2',
               t2='The units of 5, the clock with four hours and the units of 10, with an arrow from each place to the next', t3='The four states of two lamps, named 1, 3, 5 and 7, joined by the switches 3 and 5',
               t4='The units of 15 in two rows and four columns: 1, 7, 4, 13 and 11, 2, 14, 8. Dancer 2 goes from 1 to 2, 4 and 8', foot3='foot on 3', foot5='foot on 5',
               t5='Six small clocks with 1, 2, 3, 4, 6 and 12 marked hours', t6='The road of the tale in six boxes',
               road_=[('Two plates', '1 beside 1: creaks'), ('What they do', 'hour 0 beside stone 1'), ('Isomorphic', 'plus and times fit'), ('Cyclic groups', 'one clock for each size'),
                      ('Units of 8', 'two switches'), ('Rings', 'one for each divisor')]),
    'vi': dict(wrong='không xoay', good='xoay', hour='trắng: giờ', stone='có màu: phiến đá', five='mặt số 5', ten='mặt số 10', clock='đồng hồ 4 giờ', times2='nhân 2', times3='nhân 3', plus='cộng 1',
               left='3: công tắc trái', right='5: công tắc phải', ring1='vòng 1 giờ', ring='vòng {} giờ',
               t1='Hai cặp đĩa. Bên trái giờ 1 nằm cạnh phiến 1, bên phải giờ 0 nằm cạnh phiến 1 và giờ 1 cạnh phiến 2',
               t2='Các phần tử khả nghịch của 5, đồng hồ bốn giờ và các phần tử khả nghịch của 10, có mũi tên từ mỗi chỗ sang chỗ kế tiếp', t3='Bốn trạng thái của hai bóng đèn, mang tên 1, 3, 5 và 7, nối với nhau bằng công tắc 3 và công tắc 5',
               t4='Các phần tử khả nghịch của mặt số 15 xếp thành hai hàng, bốn cột: 1, 7, 4, 13 và 11, 2, 14, 8. Vũ công số 2 đi từ 1 đến 2, 4 và 8',
               foot3='chân trên mặt số 3', foot5='chân trên mặt số 5',
               t5='Sáu đồng hồ nhỏ, lần lượt có 1, 2, 3, 4, 6 và 12 giờ được tô', t6='Con đường của câu chuyện trong sáu ô',
               road_=[('Hai chiếc đĩa', '1 cạnh 1: kẹt'), ('Ai làm việc gì', 'giờ 0 cạnh phiến 1'), ('Đẳng cấu', 'cộng khớp với nhân'), ('Nhóm cyclic', 'mỗi cỡ một đồng hồ'),
                      ('Số 8', 'hai công tắc'), ('Các vòng', 'mỗi ước một vòng')]),
}


def pair(s, x, stones, words, colour):
    """The clock inside, the stones around it, hour k beside stones[k]."""
    s.add(f'<circle cx="{x}" cy="172" r="150" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
    outer, inner = Dial(s, x, 172, 122, 12, 17), Dial(s, x, 172, 76, 12, 15)
    outer.stones({k: ORANGE if stones[k] == 1 else BLUE for k in range(12)}, names=stones, sleeper=False)
    s.add(f'<circle cx="{x}" cy="172" r="76" fill="#fff" stroke="{GREY}" stroke-width="1.5"/>')
    inner.stones(names=list(range(12)), sleeper=False, face=15)
    s.text(x, 178, words, colour, size=15, bold=True)


def first(t, num):
    s = Sheet(700, 372)
    pair(s, 175, [12, *range(1, 12)], t['wrong'], '#a8520a')
    pair(s, 525, STONES, t['good'], BLUE)
    s.text(330, 352, t['hour'], at='end', size=15)
    s.text(370, 352, t['stone'], BLUE, at='start', size=15, bold=True)
    return s


def second(t, num):
    s = Sheet(700, 268)
    for x, names, words, how, colour in ((120, way(2, 5), t['five'], t['times2'], BLUE), (350, [0, 1, 2, 3], t['clock'], t['plus'], INK), (580, way(3, 10), t['ten'], t['times3'], BLUE)):
        d = Dial(s, x, 118, 80, 4, 23)
        d.stones(dict(enumerate(HOURS)), names=names, sleeper=False, face=20)
        d.way([0, 1, 2, 3, 0], colour)
        s.text(x, 124, how, size=16, bold=True)
        s.text(x, 246, words, size=15)
    return s


def third(t, num):
    s = Sheet(700, 316)
    spots = {1: (150, 70, 0, 0), 3: (550, 70, 1, 0), 5: (150, 240, 0, 1), 7: (550, 240, 1, 1)}
    for name, (x, y, a, b) in spots.items():
        s.rect(x - 95, y - 46, 190, 92, SAND, INK, 1.8, 14)
        s.text(x - 62, y + 11, name, size=32, bold=True)
        for k, on in ((0, a), (1, b)):
            s.add(f'<circle cx="{x + 6 + 54 * k}" cy="{y}" r="21" fill="{LAMP if on else "#fff"}" stroke="{INK}" stroke-width="1.8"/>')
    for y in (70, 240):
        s.arrow(300, y, 450, y, BLUE, 3)
        s.arrow(400, y, 250, y, BLUE, 3)
        s.text(350, y - 13, t['left'], BLUE, size=15, bold=True)
    for x in (150, 550):
        s.arrow(x, 150, x, 189, ORANGE, 3)
        s.arrow(x, 160, x, 121, ORANGE, 3)
    s.text(166, 160, t['right'], '#a8520a', at='start', size=15, bold=True)
    s.text(534, 160, t['right'], '#a8520a', at='end', size=15, bold=True)
    return s


def fourth(t, num):
    s = Sheet(700, 262)
    walk = way(2, 15)

    def at(a, b):
        return 236 + 128 * way(2, 5).index(b), 98 + 104 * (a - 1)
    s.text(150, 32, t['foot5'], BLUE, at='end', size=15, bold=True)
    for b in way(2, 5):
        s.text(at(1, b)[0], 33, b, BLUE, size=18, bold=True)
    s.text(16, 62, t['foot3'], '#3d8b57', at='start', size=15, bold=True)
    for a in (1, 2):
        s.text(150, at(a, 1)[1] + 7, a, '#3d8b57', at='end', size=18, bold=True)
    for (a, b), unit in FIFTEEN.items():
        x, y = at(a, b)
        s.rect(x - 40, y - 28, 80, 56, ORANGE if unit in walk else '#fff', INK, 1.8, 10)
        s.text(x, y + 9, unit, '#fff' if unit in walk else INK, size=24, bold=True)
    spots = [at(u % 3, u % 5) for u in walk]
    for (x1, y1), (x2, y2) in zip(spots[:3], spots[1:], strict=True):
        down = 1 if y2 > y1 else -1
        s.arrow(x1 + 34, y1 + 30 * down, x2 - 34, y2 - 30 * down, ORANGE, 3)
    return s


def fifth(t, num):
    s = Sheet(700, 470)
    for i, (d, own) in enumerate(RINGS.items()):
        x, y = 122 + 228 * (i % 3), 108 + 226 * (i // 3)
        c = Dial(s, x, y, 80, 12, 14)
        ring = list(range(0, 12, 12 // d))
        if d == 2:
            s.line(*c.at(0), *c.at(6), BLUE, 2.5)
        if d > 2:
            s.poly([c.at(k) for k in ring], PALE, BLUE, 2.5)
        c.stones({k: '#d9730d' if k in own else BLUE for k in ring}, sleeper=False, face=14)
        s.text(x, y + 118, t['ring1'] if d == 1 else t['ring'].format(d), size=15, bold=True)
    return s


def sixth(t, num):
    s = Sheet(700, 214)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((first, second, third, fourth, fifth, sixth), 1):
        picture(t, num).save(f'{i:02d}', lang, t[f't{i}'])


if __name__ == '__main__':
    both(draw, TEXT)
