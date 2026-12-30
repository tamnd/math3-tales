"""The pictures of tale 10.7: five seats, one strip with three seats, a thousand posts, the crate of the widest strip, a good row and a fine row, many random sums, the road."""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meadow import BLUE, DARK, INK, ORANGE, RUST, Field, big, depth, equal, flow, garden, key
from sheet import Sheet, both
from sums import FIVE, SEATS

SEAT, ROOM = '#2f6b3a', '#f5f0e8'
TEXT = {
    'en': dict(titles=['The meadow with five strips, a seat in each, and a rectangle as deep as the meadow at the seat', 'One strip with three seats between the board and the sheet', 'A thousand posts in the first ten metres and one strip of ninety metres',
                       'Six strips of different widths and the crate of their leftover pieces', 'The garden with a good row of six strips and a fine row with five red strips', 'Random sums for 2 to 59 strips between two curves that come together',
                       'The road of the tale: a good row and a small mesh lead to the integral'],
               road='metres from the gate', seat='seat {}', board='board', sheet='sheet', many='1000 strips', first='seat at 10', last='seat at 100', area='{} m²', widest='widest strip', crate='the crate', wide='as wide as this', good='good post', fine='short posts: Oliver\'s row',
               strips='number of equal strips', sums='sum in m²', true='the integral',
               flow=[('Land with an integral', 'the bet can be won'), ('A greatest depth', 'nothing deeper'), ('A good row', 'finitely many posts'), ('A small mesh', 'chosen afterwards'), ('Little harm', 'at the good posts'), ('Any seats', 'near the integral')]),
    'vi': dict(titles=['Cánh đồng chia năm dải, mỗi dải một chỗ ngồi, và hình chữ nhật sâu bằng cánh đồng ở chỗ ngồi', 'Một dải với ba chỗ ngồi, giữa ván và vải', 'Một nghìn cọc trong mười mét đầu và một dải rộng chín mươi mét',
                       'Sáu dải rộng hẹp khác nhau và cái thùng đựng các mẩu thừa', 'Khu vườn với hàng cọc tốt gồm sáu dải và hàng cọc mịn có năm dải đỏ', 'Các tổng ngẫu nhiên với 2 đến 59 dải, giữa hai đường cong đi lại gần nhau',
                       'Đường đi của câu chuyện: hàng cọc tốt và độ mịn nhỏ dẫn đến tích phân'],
               road='số mét tính từ cổng', seat='ngồi ở {}', board='ván', sheet='vải', many='1000 dải', first='ngồi ở 10', last='ngồi ở 100', area='{} m²', widest='dải rộng nhất', crate='cái thùng', wide='rộng bằng dải này', good='cọc tốt', fine='cọc ngắn: hàng của Oliver',
               strips='số dải bằng nhau', sums='tổng, tính bằng m²', true='tích phân',
               flow=[('Đất có tích phân', 'thắng cược được'), ('Có chiều sâu lớn nhất', 'không chỗ nào hơn'), ('Hàng cọc tốt', 'có hữu hạn cọc'), ('Độ mịn nhỏ', 'chọn sau'), ('Hại rất ít', 'ở chỗ các cọc tốt'), ('Ngồi đâu cũng được', 'vẫn gần tích phân')]),
}


def seat(s, m, x, r=7):
    s.dot(*m.at(x, m.f(x)), SEAT, r)


def five(s, lang, t, num):
    m = Field(s, 60, 290, 5.8, 2)
    for a, b, x in zip(FIVE, FIVE[1:], SEATS, strict=False):
        s.rect(*m.at(a, depth(x)), 116, float(depth(x)) * 2, SEAT, SEAT, 1.5, opacity=.22)
        s.text(m.at((a + b) / 2, 0)[0], 312, num(float(depth(x))), SEAT, bold=True)
    m.edge()
    m.road()
    m.marks([int(x) for x in FIVE])
    for x in SEATS:
        s.line(*m.at(x, 0), *m.at(x, depth(x)), SEAT, 1.5, '4 4')
        seat(s, m, x)
        s.text(m.at(x, 0)[0], m.at(x, depth(x))[1] - 14, x, SEAT, bold=True)
    s.text(350, 338, t['road'], size=15)


def three(s, lang, t, num):
    for i, x in enumerate((62, 70, 78)):
        m = Field(s, 40 + 226 * i, 240, 8.4, 2.1, a=60, b=80, river=False)
        m.box(60, 80, depth(80), 'sheet')
        m.box(60, 80, depth(60), 'board')
        s.rect(*m.at(60, depth(x)), 168, float(depth(x)) * 2.1, SEAT, SEAT, 2.5, opacity=.2)
        m.edge()
        m.road()
        m.marks([60, 80])
        seat(s, m, x)
        s.text(m.at(70, 0)[0], 290, t['seat'].format(x), SEAT, bold=True)
        s.text(m.at(70, 0)[0], 226, t['board'], RUST, bold=True, size=15)
        s.text(m.at(70, 0)[0], m.at(0, depth(80))[1] - 8, t['sheet'], DARK, bold=True, size=15)


def thousand(s, lang, t, num):
    for i, x in enumerate((10, 100)):
        m = Field(s, 40 + 340 * i, 250, 2.8, 1.5)
        s.rect(*m.at(10, depth(x)), 252, float(depth(x)) * 1.5, SEAT, SEAT, 2, opacity=.22)
        m.edge()
        m.road()
        for k in range(15):
            s.line(m.at(k * 10 / 14, 0)[0], 222, m.at(k * 10 / 14, 0)[0], 256, RUST, 1)
        m.marks([0, 10, 100])
        seat(s, m, x)
        s.text(m.at(56, 0)[0], 236, t['area'].format(big(90 * depth(x), lang)), SEAT, bold=True)
        s.text(m.at(74, 0)[0], 298, t['first'] if x == 10 else t['last'], bold=True)
        s.text(m.at(0, 0)[0] - 8, 298, t['many'], RUST, at='start', size=15)


def crate(s, lang, t, num):
    m = Field(s, 40, 280, 4.7, 1.9, river=False)
    p = [0, 14, 22, 48, 62, 71, 90, 100]
    cx = 556
    for a, b in zip(p, p[1:], strict=False):
        lo, hi = depth(a), depth(b)
        y, h = m.at(0, hi)[1], float(hi - lo) * 1.9
        s.rect(m.at(a, 0)[0], y, (b - a) * 4.7, h, BLUE, DARK, 1.5, opacity=.42)
        s.rect(cx, y, (b - a) * 4.7, h, BLUE, DARK, 1.5, opacity=.42)
    s.path(f'M{cx - 3} {m.at(0, 120)[1] - 8:.1f}V{m.at(0, 20)[1] + 3:.1f}H{cx + 26 * 4.7 + 3:.1f}V{m.at(0, 120)[1] - 8:.1f}', stroke=RUST, width=4)
    m.edge()
    m.road()
    m.marks(p)
    s.size(m.at(22, 0)[0], 312, m.at(48, 0)[0], 312, '')
    s.text(m.at(35, 0)[0], 336, t['widest'], RUST, bold=True)
    s.text(cx + 61, 36, t['crate'], bold=True)
    s.text(cx + 61, 268, t['wide'], RUST, bold=True, size=15)
    s.size(cx + 132, m.at(0, 120)[1], cx + 132, m.at(0, 20)[1], '')
    s.text(cx + 61, 292, '26 × 100', size=15)


def rows(s, lang, t, num):
    m = Field(s, 50, 250, 10, 20, f=garden, b=60, river=False)
    good, rng = equal(6, 0, 60), random.Random(4)
    fine = [0.0]
    while fine[-1] < 60:
        fine.append(min(60, fine[-1] + rng.uniform(1.3, 2.3)))
    m.boards(good, [min(garden(a), garden(b)) for a, b in zip(good, good[1:], strict=False)])
    m.sheets(good, [max(garden(a), garden(b)) for a, b in zip(good, good[1:], strict=False)])
    for a, b in zip(fine, fine[1:], strict=False):
        if any(a < g < b for g in good[1:-1]):
            s.rect(m.at(a, 0)[0], 40, (b - a) * 10, 210, '#c22f2f', opacity=.4)
    m.edge()
    m.road()
    for x in fine:
        s.line(m.at(x, 0)[0], 244, m.at(x, 0)[0], 262, INK, 1.5)
    for x in good[1:-1]:
        s.line(m.at(x, 0)[0], 40, m.at(x, 0)[0], 282, RUST, 3)
        s.text(m.at(x, 0)[0], 302, int(x), RUST, bold=True)
    s.text(m.at(10, 0)[0], 28, t['good'], RUST, bold=True)
    s.text(350, 328, t['fine'], size=15)


def sums(s, lang, t, num):
    x0, y0, sx, sy = 90, 300, 9.4, .042
    at = lambda n, v: (x0 + n * sx, y0 - (v - 3000) * sy)
    rng, ns = random.Random(11), range(2, 61)
    low = [at(n, 5333.33 - 5000 / n + 1666.7 / n ** 2) for n in ns]
    high = [at(n, 5333.33 + 5000 / n + 1666.7 / n ** 2) for n in ns]
    s.poly([*low, *reversed(high)], fill=ROOM)
    s.curve(low, ORANGE, 3)
    s.curve(high, BLUE, 3)
    s.line(*at(0, 5333.33), *at(61, 5333.33), INK, 1.5, '6 4')
    for n in range(2, 60, 3):
        for _ in range(10):
            w = 100 / n
            v = sum((20 + ((k + rng.random()) * w) ** 2 / 100) * w for k in range(n))
            s.dot(*at(n, v), SEAT, 2.6)
    s.line(x0, y0, x0 + 61 * sx, y0, INK, 2)
    s.line(x0, y0, x0, 60, INK, 2)
    for n in (10, 20, 30, 40, 50, 60):
        s.line(x0 + n * sx, y0 - 4, x0 + n * sx, y0 + 4, INK, 2)
        s.text(x0 + n * sx, y0 + 22, n, size=15)
    for v in (4000, 6000, 8000):
        s.line(x0 - 4, at(0, v)[1], x0 + 4, at(0, v)[1], INK, 2)
        s.text(x0 - 10, at(0, v)[1] + 5, v, at='end', size=15)
    s.text(x0 + 290, 348, t['strips'], size=15)
    s.text(x0 - 60, 40, t['sums'], at='start', size=15)
    s.text(*(at(26, 6700)), t['true'] + ' 5333⅓', at='start', bold=True)
    s.arrow(at(31, 0)[0], at(0, 6620)[1], at(31, 0)[0], at(0, 5333)[1] - 6, INK, 1.5)
    key(s, 440, 60, t['board'], t['sheet'])


def road(s, lang, t, num):
    b = t['flow']
    flow(s, {'i': (170, 14, *b[0]), 'd': (530, 14, *b[1]), 'g': (170, 124, *b[2]), 'm': (530, 124, *b[3]), 'h': (530, 234, *b[4]), 'z': (170, 234, *b[5])},
         [('i', 'g'), ('d', 'm'), ('g', 'm'), ('m', 'h'), ('g', 'z'), ('h', 'z')], w=224)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((five, 352), (three, 306), (thousand, 314), (crate, 350), (rows, 342), (sums, 362), (road, 314))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
