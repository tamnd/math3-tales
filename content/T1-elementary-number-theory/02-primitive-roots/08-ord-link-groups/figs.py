"""The pictures of T1 2.8: two positions of the plates, one clock and two dials, two switches, six rings, twelve corners."""
import runpy
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import RINGS, STONES, way

Dial = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))['Dial']
LAMP = '#f2c230'

TEXT = {
    'en': dict(wrong='does not turn', good='turns', hour='white: hours', stone='colour: stones', five='units of 5', ten='units of 10', clock='clock with 4 hours', times2='times 2', times3='times 3', plus='plus 1',
               left='3: left switch', right='5: right switch', ring1='1 hour', ring='{} hours', times='times', outside='outside: stones', inside='inside: hours', one='one twelfth',
               t1='Two pairs of plates. On the left hour 1 lies beside stone 1, on the right hour 0 lies beside stone 1 and hour 1 beside stone 2',
               t2='The units of 5, the clock with four hours and the units of 10, with an arrow from each place to the next', t3='The four states of two lamps, named 1, 3, 5 and 7, joined by the switches 3 and 5',
               t4='Six small clocks with 1, 2, 3, 4, 6 and 12 marked hours', t5='A circle with twelve corners. Inside the hours 0 to 11, outside the stones 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7',
               t6='The road of the tale in six boxes',
               road_=[('Two plates', '1 beside 1: creaks'), ('What they do', 'hour 0 beside stone 1'), ('Isomorphic', 'plus and times fit'), ('Cyclic groups', 'one clock for each size'),
                      ('Units of 8', 'two switches'), ('In a field', 'always one clock')]),
    'vi': dict(wrong='không xoay', good='xoay', hour='trắng: giờ', stone='có màu: phiến đá', five='phần tử khả nghịch của 5', ten='phần tử khả nghịch của 10', clock='đồng hồ 4 giờ', times2='nhân 2', times3='nhân 3', plus='cộng 1',
               left='3: công tắc trái', right='5: công tắc phải', ring1='1 giờ', ring='{} giờ', times='nhân', outside='ngoài: phiến đá', inside='trong: giờ', one='một phần mười hai vòng',
               t1='Hai cặp đĩa. Bên trái giờ 1 nằm cạnh phiến 1, bên phải giờ 0 nằm cạnh phiến 1 và giờ 1 cạnh phiến 2',
               t2='Các phần tử khả nghịch của 5, đồng hồ bốn giờ và các phần tử khả nghịch của 10, có mũi tên từ mỗi chỗ sang chỗ kế tiếp', t3='Bốn trạng thái của hai bóng đèn, mang tên 1, 3, 5 và 7, nối với nhau bằng công tắc 3 và công tắc 5',
               t4='Sáu đồng hồ nhỏ, lần lượt có 1, 2, 3, 4, 6 và 12 giờ được tô', t5='Đường tròn có mười hai đỉnh. Bên trong là giờ 0 đến 11, bên ngoài là các phiến 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7',
               t6='Con đường của câu chuyện trong sáu ô',
               road_=[('Hai chiếc đĩa', '1 cạnh 1: kẹt'), ('Ai làm việc gì', 'giờ 0 cạnh phiến 1'), ('Đẳng cấu', 'cộng khớp với nhân'), ('Nhóm cyclic', 'mỗi cỡ một đồng hồ'),
                      ('Số 8', 'hai công tắc'), ('Trong một trường', 'luôn là một đồng hồ')]),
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
        d.stones({k: colour for k in range(1, 4)} | {0: ORANGE}, names=names, sleeper=False, face=20)
        d.way([0, 1, 2, 3, 0], colour)
        s.text(x, 124, how, size=16, bold=True)
        s.text(x, 246, words, size=15)
    for x in (235, 465):
        s.text(x, 128, '=', GREY, size=30, bold=True)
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


def fifth(t, num):
    s = Sheet(700, 372)
    c = Dial(s, 270, 186, 128, 12, 16)
    s.poly([c.at(k) for k in range(12)], SAND, INK, 1.5)
    s.poly([(270, 186), c.at(0), c.at(1)], ORANGE, ORANGE, 2, .35)
    c.stones({0: ORANGE}, sleeper=False)
    for k in range(12):
        x, y = c.at(k, 164)
        s.text(x, y + 7, STONES[k], BLUE, size=20, bold=True)
    s.text(470, 90, t['one'], '#a8520a', at='start', size=15, bold=True)
    s.line(464, 86, 316, 100, ORANGE, 1.5, '4 4')
    s.text(470, 126, t['outside'], BLUE, at='start', size=15, bold=True)
    s.text(470, 156, t['inside'], at='start', size=15)
    s.add(person('oliver', 560, 340, .9, look=-1), person('alice', 632, 340, .9, look=-1))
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
