"""The pictures of tale 10.8: the bed of blades, two rows of seats, a strip under a glass, one blade after the other, the shorter blades with their sheets, the ribbons, the road with its fork."""
import os
import sys
from fractions import Fraction as F
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meadow import BLUE, DARK, GREY, INK, ORANGE, RUST, flow
from sheet import Sheet, both
from sums import LONG, fractions, listed

BLADE, SEAT, EARTH = '#4f8a3c', '#2f6b3a', '#efe6d6'
TEXT = {
    'en': dict(titles=['A square bed one metre wide with a blade of full length at each fraction', 'Ten strips twice: ten full rectangles for seats on the posts, ten empty ones for seats beside them', 'A strip of the bed enlarged twice, with blades and bare earth each time',
                       'Four beds with 5, 12, 40 and all blades', 'A bed whose blades are shorter for larger lower numbers, with 29 narrow high sheets and one low sheet', 'Ribbons over the first places of the list, and the same ribbons side by side',
                       'The road of the tale: one question, two beds, two answers'],
               road='metres from the gate', fence='back fence', sum='sum {}', alice='Alice, on the posts', oliver='Oliver, beside them', board='board', sheet='sheet', times='× {}',
               blades='{} blades', all='all blades', integral='integral 0', none='no integral', line='10 cm', long='29 long blades', on='on the road', side='side by side', cm='{} cm',
               flow=[('Where does the depth jump?', 'a blade at each fraction'), ('Full blades', 'jumps everywhere'), ('Shorter blades', 'jumps at the fractions'), ('Not measure zero', 'a whole metre of places'), ('Measure zero', 'as little ribbon as you like'), ('No integral', 'boards 0, sheets 1'), ('An integral', 'and it is 0')]),
    'vi': dict(titles=['Luống cỏ vuông rộng một mét, tại mỗi phân số có một ngọn cỏ dài đủ', 'Mười dải vẽ hai lần: ngồi đúng cọc thì được mười hình chữ nhật đầy, ngồi cạnh cọc thì được mười hình trống', 'Một dải của luống cỏ phóng to hai lần, lần nào cũng có cỏ và đất trống',
                       'Bốn luống với 5, 12, 40 ngọn cỏ và với tất cả', 'Luống cỏ mà mẫu số càng lớn thì ngọn càng ngắn, với 29 tấm vải hẹp và cao và một tấm vải thấp', 'Ruy băng trên những chỗ đầu danh sách, và chính các mẩu ấy xếp liền nhau',
                       'Đường đi của câu chuyện: một câu hỏi, hai luống cỏ, hai câu trả lời'],
               road='số mét tính từ cổng', fence='hàng rào phía sau', sum='tổng {}', alice='Alice ngồi đúng cọc', oliver='Oliver ngồi cạnh cọc', board='ván', sheet='vải', times='× {}',
               blades='{} ngọn', all='tất cả', integral='tích phân 0', none='không có tích phân', line='10 cm', long='29 ngọn dài', on='trên mép đường', side='xếp liền nhau', cm='{} cm',
               flow=[('Chiều sâu nhảy ở đâu?', 'mỗi phân số một ngọn cỏ'), ('Ngọn dài đủ', 'nhảy khắp nơi'), ('Ngọn ngắn hơn', 'nhảy tại các phân số'), ('Không có độ đo không', 'cả một mét chỗ nhảy'), ('Có độ đo không', 'ruy băng ít tùy ý'), ('Không có tích phân', 'ván 0, vải 1'), ('Có tích phân', 'và bằng 0')]),
}


def bed(s, x, y, w, h, blades, height=lambda b: 1, thick=1.6):
    """The bare earth from x to x + w with the road at y, and the blades on it."""
    s.rect(x, y - h, w, h, EARTH)
    for b in blades:
        s.line(x + float(b) * w, y, x + float(b) * w, y - h * float(height(b)), BLADE, thick(b) if callable(thick) else thick)


def ground(s, x, y, w, names=None, size=15):
    s.line(x, y, x + w, y, INK, 4)
    for v, name in names or ():
        s.line(x + float(v) * w, y - 2, x + float(v) * w, y + 7, INK, 2)
        s.text(x + float(v) * w, y + 24, name, size=size)


def thin(b):
    return max(.7, 3 - .16 * b.denominator)


def whole_bed(s, lang, t, num):
    x, y, w = 190, 356, 320
    bed(s, x, y, w, w, fractions(16), thick=thin)
    s.line(x, y - w, x + w, y - w, RUST, 4)
    ground(s, x, y, w, [(F(0), 0), (F(1, 4), '1/4'), (F(1, 3), '1/3'), (F(1, 2), '1/2'), (F(2, 3), '2/3'), (F(3, 4), '3/4'), (F(1), 1)])
    s.text(x + w / 2, 22, t['fence'], RUST, bold=True, size=15)
    s.text(x + w / 2, 404, t['road'], size=15)
    s.size(x + w + 24, y - w, x + w + 24, y, '1 m')


def seats(s, lang, t, num):
    w = 270
    for i, move in enumerate((0, sqrt(2) / 100)):
        x, y = 45 + 340 * i, 320
        s.rect(x, y - w, w, w, EARTH)
        for k in range(10):
            a = x + k * w / 10
            if not i:
                s.rect(a, y - w, w / 10, w, SEAT, SEAT, 1.5, opacity=.22)
                s.line(a, y, a, y - w, BLADE, 3)
        ground(s, x, y, w)
        for k in range(11):
            s.line(x + k * w / 10, y - 2, x + k * w / 10, y + 7, INK, 1.5)
        for k in range(10):
            s.dot(x + (k / 10 + move) * w, y - (0 if i else w), SEAT, 5.5)
        s.text(x, y + 25, 0, size=15)
        s.text(x + w, y + 25, 1, size=15)
        s.text(x + w / 2, 28, t['oliver' if i else 'alice'], bold=True)
        s.text(x + w / 2, y + 28, t['sum'].format(0 if i else 1), SEAT, bold=True)


def glass(s, lang, t, num):
    """The strip from 0.4 to 0.5, and in it the strip from 0.44 to 0.45, each as wide as the bed."""
    w, y, h = 190, 250, 190
    parts = [(F(0), F(1), 12), (F(4, 10), F(5, 10), 40), (F(44, 100), F(45, 100), 170)]
    for i, (a, b, q) in enumerate(parts):
        x = 30 + 225 * i
        inner = [(f - a) / (b - a) for f in fractions(q) if a <= f <= b]
        bed(s, x, y, w, h, inner, thick=1.8 if i else 1.4)
        if i < 2:
            c, d = parts[i + 1][:2]
            u, v = x + float((c - a) / (b - a)) * w, x + float((d - a) / (b - a)) * w
            s.rect(u, y - h, v - u, h, ORANGE, RUST, 1.5, opacity=.35)
            s.line(v, y - h, x + 225, y - h, RUST, 1.5, '5 4')
            s.line(v, y, x + 225, y, RUST, 1.5, '5 4')
        else:
            s.rect(x, y - h, w, h, stroke=BLUE, width=2.5, fill='none')
        ground(s, x, y, w, [(0, num(float(a), i)), (1, num(float(b), i))])
        s.text(x + w / 2, 40, t['times'].format((1, 10, 100)[i]), bold=True)
    s.text(575, 300, t['board'] + ' 0, ' + t['sheet'] + ' 1', bold=True)


def planting(s, lang, t, num):
    w, y = 150, 220
    for i, count in enumerate((5, 12, 40, 0)):
        x = 20 + 170 * i
        blades = listed(count) if count else fractions(38)
        bed(s, x, y, w, w, blades, thick=1.6 if count else 1)
        if not count:
            s.rect(x, y - w, w, w, BLADE, opacity=.35)
        ground(s, x, y, w)
        s.text(x + w / 2, 50, t['blades'].format(count) if count else t['all'], bold=True)
        s.text(x + w / 2, 250, t['integral'] if count else t['none'], INK if count else RUST, bold=not count, size=15)


def shorter(s, lang, t, num):
    x, y, w, h = 70, 330, 560, 280
    s.rect(x, y - h, w, h, EARTH)
    s.rect(x, y - h / 10, w, h / 10, BLUE, opacity=.3)
    for b in LONG:
        a, c = max(0, float(b) - .005), min(1, float(b) + .005)
        s.rect(x + a * w, y - h, (c - a) * w, h, BLUE, opacity=.25)
    bed(s, x, y, w, 0, [])
    for b in fractions(45):
        s.line(x + float(b) * w, y, x + float(b) * w, y - h / b.denominator, BLADE, 2.4 if b in LONG else 1.1)
    s.line(x, y - h / 10, x + w, y - h / 10, BLUE, 2, '6 4')
    ground(s, x, y, w, [(F(0), 0), (F(1, 3), '1/3'), (F(1, 2), '1/2'), (F(2, 3), '2/3'), (F(5, 7), '5/7'), (F(1), 1)])
    s.text(x - 10, y - h / 10 + 5, t['line'], DARK, at='end', size=15)
    s.text(350, 30, t['long'], DARK, bold=True)
    s.text(350, 382, t['road'], size=15)


def ribbons(s, lang, t, num):
    x, y, w = 50, 90, 600
    places, colours = listed(8), [ORANGE, BLUE, '#7fae5b', '#c98bb0']
    s.text(x, 30, t['on'], at='start', bold=True)
    for k, p in enumerate(places):
        wide = .05 / 2 ** k * w
        s.rect(x + float(p) * w - wide / 2, y - 26, max(wide, 1.2), 26, colours[k % 4])
    ground(s, x, y, w, [(p, str(p)) for p in places])
    top, scale = 220, 60
    s.text(x, 176, t['side'], at='start', bold=True)
    s.rect(x, top - 26, 600, 26, stroke=GREY, width=1.5, fill='none')
    left = x
    for k in range(8):
        wide = 5 / 2 ** k * scale
        s.rect(left, top - 26, wide, 26, colours[k % 4])
        if k < 4:
            s.text(left + wide / 2, top + 20, num(5 / 2 ** k, (0, 1, 2, 3)[k]), size=14)
        left += wide
    s.line(x, top + 34, x + 600, top + 34, INK, 2)
    for k in range(0, 11, 5):
        s.line(x + 60 * k, top + 29, x + 60 * k, top + 40, INK, 2)
        s.text(x + 60 * k, top + 58, t['cm'].format(k), size=15)


def road(s, lang, t, num):
    b = t['flow']
    flow(s, {'q': (350, 14, *b[0]), 'f': (170, 124, *b[1]), 's': (530, 124, *b[2]), 'n': (170, 234, *b[3]), 'z': (530, 234, *b[4]), 'x': (170, 344, *b[5]), 'i': (530, 344, *b[6])},
         [('q', 'f'), ('q', 's'), ('f', 'n'), ('s', 'z'), ('n', 'x'), ('z', 'i')], w=250)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((whole_bed, 418), (seats, 366), (glass, 318), (planting, 270), (shorter, 398), (ribbons, 292), (road, 424))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
