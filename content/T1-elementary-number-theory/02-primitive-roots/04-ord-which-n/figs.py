"""The pictures of T1 2.4: the lock, the dials from 2 to 20, one foot on each dial, two towers, two halves of sixteen."""
import runpy
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LONGEST, longest, phi, way

Dial = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))['Dial']
STEEL = '#aab4bd'

TEXT = {
    'en': dict(left='units of 8', right='clock with 4 hours', empty='empty', key='does not turn', way='longest way', units='units', turns='turns', stays='refused', beat='beat',
               lfoot='left foot, dial of 3', rfoot='right foot, dial of 5', both='both home', three='the tower of 3', two='the tower of 2', needed='white: missing beats',
               five='powers of 5', other='the other side of 0', legend='longest way / units',
               t1='A lock with two plates. On the left the units 1, 3, 5, 7 and the way of dancer 3, on the right a clock with four hours, two of them empty',
               t2='The dials from 2 to 20 as tiles with the longest order and the number of units. Refused are 8, 12, 15, 16 and 20', t3='Dancer 2 on the dials of three and of five at the beats 0 to 4',
               t4='Two towers of dials. In each floor a bar for the longest way and a bar for the number of units', t5='The dial of sixteen with the powers of 5 in blue and their negatives in orange',
               t6='The road of the tale in six boxes',
               road_=[('The lock', 'order = φ(n)?'), ('Two parts > 2', 'home at half-time: no'), ('A part 2', 'does no harm: yes'), ('Tower of 3', 'one floor each time: yes'),
                      ('Tower of 2', 'one floor too many: no'), ('What remains', '2, 4, a power, twice it')]),
    'vi': dict(left='phần tử khả nghịch của 8', right='đồng hồ 4 giờ', empty='trống', key='không xoay', way='đường dài nhất', units='phần tử khả nghịch', turns='xoay', stays='từ chối', beat='nhịp',
               lfoot='chân trái, mặt số 3', rfoot='chân phải, mặt số 5', both='cùng ở nhà', three='tháp của số 3', two='tháp của số 2', needed='trắng: số nhịp còn thiếu',
               five='lũy thừa của 5', other='phía bên kia phiến 0', legend='đường dài nhất / số phần tử khả nghịch',
               t1='Ổ khóa có hai chiếc đĩa. Bên trái là 1, 3, 5, 7 với đường đi của vũ công số 3, bên phải là đồng hồ bốn giờ, hai giờ bỏ trống',
               t2='Các mặt số từ 2 đến 20, mỗi ô ghi cấp lớn nhất và số phần tử khả nghịch. Bị từ chối là 8, 12, 15, 16 và 20', t3='Vũ công số 2 trên mặt số ba phiến và mặt số năm phiến, từ nhịp 0 đến nhịp 4',
               t4='Hai ngọn tháp mặt số. Mỗi tầng có một thanh cho đường đi dài nhất và một thanh cho số phần tử khả nghịch', t5='Mặt số mười sáu với các lũy thừa của 5 màu xanh và các số đối màu cam',
               t6='Con đường của câu chuyện trong sáu ô',
               road_=[('Ổ khóa', 'cấp = φ(n)?'), ('Hai phần > 2', 'về ở nửa chừng: không'), ('Có phần 2', 'chẳng phiền ai: xoay'), ('Tháp của số 3', 'mỗi lần một tầng: xoay'),
                      ('Tháp của số 2', 'vượt một tầng: không'), ('Còn lại', '2, 4, lũy thừa, gấp đôi')]),
}


def first(t, num):
    s = Sheet(700, 320)
    s.rect(24, 40, 500, 224, SAND, INK, 2, 18)
    for x in (145, 403):
        s.add(f'<circle cx="{x}" cy="152" r="98" fill="#fff" stroke="{GREY}" stroke-width="2"/>')
    a = Dial(s, 145, 152, 62, 4, 21)
    a.stones({0: ORANGE, 1: BLUE}, names=[1, 3, 5, 7], sleeper=False, face=18)
    s.arrow(165, 102, 194, 131, BLUE, 3)
    s.arrow(184, 141, 155, 112, BLUE, 3)
    b = Dial(s, 403, 152, 62, 4, 21)
    b.stones({0: ORANGE, 1: BLUE}, names=[1, 3, '', ''], sleeper=False, face=18)
    for k in range(4):
        x, y = b.at(k, 32)
        s.text(x, y + 5, k, GREY, size=15)
    x, y = b.at(2)
    s.text(x + 26, y + 5, t['empty'], ORANGE, at='start', size=14, bold=True)
    x, y = b.at(3)
    s.text(x, y + 40, t['empty'], ORANGE, size=14, bold=True)
    s.text(145, 290, t['left'], size=15)
    s.text(403, 290, t['right'], size=15)
    # the key stands in the middle
    s.add(f'<circle cx="274" cy="152" r="13" fill="{INK}"/>')
    s.add(f'<g stroke="{STEEL}" stroke-width="7" fill="none"><line x1="274" y1="152" x2="274" y2="66"/><circle cx="274" cy="48" r="17"/></g>')
    s.text(274, 245, t['key'], size=14, bold=True)
    s.add(person('oliver', 575, 300, .85, look=-1), person('alice', 640, 300, .85, look=-1))
    return s


def second(t, num):
    s = Sheet(700, 296)
    for i, (n, best) in enumerate(LONGEST.items()):
        x, y = 14 + 68 * (i % 10), 14 + 122 * (i // 10)
        no = best != phi(n)
        s.rect(x, y, 60, 104, ORANGE if no else BLUE, ORANGE if no else BLUE, 2, 8, .22 if no else .1)
        s.text(x + 30, y + 34, n, size=24, bold=True)
        s.text(x + 30, y + 62, f'{best} / {phi(n)}', size=16)
        s.text(x + 30, y + 88, t['stays'] if no else t['turns'], '#a8520a' if no else BLUE, size=14, bold=no)
    s.text(350, 280, t['legend'], size=15)
    return s


def third(t, num):
    s = Sheet(700, 300)
    for x, n, key in ((95, 3, 'lfoot'), (95, 5, 'rfoot')):
        y = 82 if n == 3 else 208
        d = Dial(s, x, y, 40, n, 14)
        ring = way(2, n)
        d.stones(dict.fromkeys(ring, BLUE) | {1: ORANGE}, sleeper=False, face=15)
        s.text(190, y - 34, t[key], at='start', bold=True)
        for k in range(5):
            stone = ring[k % len(ring)]
            cx = 230 + 105 * k
            s.add(f'<circle cx="{cx}" cy="{y + 6}" r="21" fill="{ORANGE if stone == 1 else BLUE}"/>')
            s.text(cx, y + 13, stone, '#fff', size=18, bold=True)
            if k < 4:
                s.arrow(cx + 25, y + 6, cx + 80, y + 6, GREY, 2)
    for k in range(5):
        s.text(230 + 105 * k, 285, f'{t["beat"]} {k}', size=15)
    s.rect(606, 58, 88, 192, 'none', ORANGE, 3, 14)
    s.text(650, 154, t['both'], ORANGE, size=14, bold=True)
    return s


def fourth(t, num):
    s = Sheet(700, 330)
    for left, floors, key, unit in ((20, (3, 9, 27), 'three', 11), (365, (2, 4, 8, 16), 'two', 24)):
        for i, n in enumerate(floors):
            y = 262 - 62 * i
            s.rect(left, y - 48, 315, 56, SAND, INK, 1.4, 3)
            s.cell(left + 6, y - 42, 44, 44, n, GREY, .25, bold=True)
            many, best = phi(n), longest(n)
            for row, (count, colour) in enumerate(((best, BLUE), (many, ORANGE))):
                for k in range(count):
                    s.rect(left + 60 + unit * k, y - 40 + 21 * row, unit - 2, 17, colour)
                if count < many:
                    for k in range(count, many):
                        s.rect(left + 60 + unit * k, y - 40 + 21 * row, unit - 2, 17, '#fff', BLUE, 1.2)
            s.text(left + 308, y - 13, f'{best} / {many}', at='end', size=15, bold=True)
        s.text(left + 157, 296, t[key], bold=True)
    s.cell(20, 14, 20, 17, '', BLUE, 1)
    s.text(48, 28, t['way'], at='start', size=15)
    s.cell(180, 14, 20, 17, '', ORANGE, 1)
    s.text(208, 28, t['units'], at='start', size=15)
    s.text(365, 320, t['needed'], at='start', size=14)
    return s


def fifth(t, num):
    s = Sheet(700, 372)
    d = Dial(s, 200, 200, 145, 16)
    five = way(5, 16)
    other = [(16 - x) for x in five]
    d.stones(dict.fromkeys(five, BLUE) | dict.fromkeys(other, ORANGE) | {k: PALE for k in range(2, 16, 2)})
    d.way(five + [1], BLUE)
    d.way(other + [15], ORANGE, dash='7 5')
    s.line(200, 90, 200, 330, GREY, 1.4, '4 5')
    for i, (ring, colour, key) in enumerate(((five, BLUE, 'five'), (other, ORANGE, 'other'))):
        y = 120 + 105 * i
        s.text(400, y - 16 if i == 0 else y + 66, t[key], colour, at='start', bold=True)
        for k, stone in enumerate(ring):
            s.cell(400 + 66 * k, y, 58, 40, stone, colour, .22, bold=True)
    for k in range(4):
        s.line(429 + 66 * k, 163, 429 + 66 * k, 206, GREY, 1.4, '4 4')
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
