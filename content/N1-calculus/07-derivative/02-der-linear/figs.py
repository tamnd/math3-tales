"""The pictures of N1 7.2: the weevil's curve, three glasses, two errors, the root, the corner, the threads from a pin."""
import os
import sys
from math import hypot, sqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import pin, sieve, way

TEXT = {
    'en': dict(titles=['The curve of the cork with the tangent at 10', 'One place under three glasses', 'The errors divided by the step', 'The root and its tangent at 4', 'The graph of the distance from 0 under glasses', 'Threads from a pin and their slopes', 'The steps of the tale'],
               way='distance (m)', time='time (s)', tangent='tangent', cork='cork', view=['5 seconds', '1 second', '1 tenth of a second'], view0='to each side:',
               err='error divided by h', h='h (s)', ruler="Oliver's ruler", gap='0.25 too high', root='root', area='area', side='side', at0='at 0', at0s='at 0, stronger', at1='beside the 0',
               pin='pin', thread='slope of the thread', road=[
                   ('A line', 'in place of the curve'), ('Its error', 'small, but is that enough?'), ('Divided by h', 'what the glass shows'), ('Only one line', 'with error/h going to 0'),
                   ('Same as f′', 'both or neither'), ('Thread', 'a slope without a jump')]),
    'vi': dict(titles=['Đồ thị quãng đường của nút bấc và tiếp tuyến tại 10', 'Một điểm dưới ba tấm kính', 'Các sai số chia cho bước đi', 'Căn bậc hai và tiếp tuyến tại 4', 'Đồ thị của khoảng cách đến 0 dưới kính', 'Các sợi chỉ từ cái đinh và độ dốc của chúng', 'Các bước của câu chuyện'],
               way='quãng đường (m)', time='thời gian (s)', tangent='tiếp tuyến', cork='nút bấc', view=['5 giây', '1 giây', '1 phần mười giây'], view0='mỗi phía:',
               err='sai số chia cho h', h='h (s)', ruler='thước của Oliver', gap='cao hơn 0,25', root='căn bậc hai', area='diện tích', side='cạnh', at0='tại 0', at0s='tại 0, kính mạnh hơn', at1='bên cạnh số 0',
               pin='đinh', thread='độ dốc của sợi chỉ', road=[
                   ('Đường thẳng', 'thay cho đường cong'), ('Sai số', 'nhỏ, nhưng đã đủ chưa?'), ('Chia cho h', 'phần thấy được trong kính'), ('Chỉ một đường', 'sai số chia h tiến về 0'),
                   ('Cũng là f′', 'cùng có hoặc cùng không'), ('Sợi chỉ', 'độ dốc không nhảy')]),
}


def weevil(s, x, y, k=1.0, turn=0):
    """A weevil that walks to the right, with its feet at (x, y)."""
    legs = ''.join(f'<path d="M{d} -5L{d - 3} 0" stroke="#5a4632" stroke-width="1.6"/>' for d in (-5, 0, 5))
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})">{legs}<ellipse cx="0" cy="-8" rx="10" ry="6" fill="#7a5a3c"/>'
          '<circle cx="11" cy="-8" r="4.5" fill="#5a4632"/><path d="M14 -7Q21 -6 22 0" stroke="#5a4632" stroke-width="2" fill="none"/><circle cx="12" cy="-9" r="1.2" fill="#fff"/></g>')


def glass(s, cx, cy, r, lines):
    """A magnifying glass. Each line has points in units of the radius, a colour, a width and a dash. Only the part inside is drawn."""
    s.line(cx + r * .72, cy + r * .72, cx + r * 1.12, cy + r * 1.12, '#7a5a3c', 11)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SAND}"/>')
    for points, colour, width, dash in lines:
        kept = [(cx + r * u, cy - r * v) for u, v in points if hypot(u, v) < .985]
        at = ' '.join(f'{x:.1f},{y:.1f}' for x, y in kept)
        s.add(f'<polyline points="{at}" fill="none" stroke="{colour}" stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="5"/>')


def curve(s, lang, t, num):
    p = s.plane(70, 330, 42, (0, 13), (0, 15), step=5, unit_y=19)
    s.text(400, 366, t['time'], size=15)
    s.text(84, 24, t['way'], at='start', size=15)
    s.line(*p(5.2, .4), *p(12.6, 15.2), ORANGE, 3)
    s.curve([p(i / 10, way(i / 10)) for i in range(124)])
    s.dot(*p(10, 10), ORANGE, 7)
    weevil(s, *(a + b for a, b in zip(p(8.4, way(8.4)), (0, -1), strict=True)), 1.5, -36)
    s.line(110, 90, 140, 90, BLUE, 3)
    s.text(150, 95, t['cork'], at='start')
    s.line(110, 118, 140, 118, ORANGE, 3)
    s.text(150, 123, t['tangent'], at='start')


def glasses(s, lang, t, num):
    us = [i / 200 for i in range(-200, 201)]
    for k, w in enumerate((5, 1, .1)):
        cx = 120 + 225 * k
        bent = [(u, .5 * (2 * u + w * u * u / 10)) for u in us]
        glass(s, cx, 118, 92, [(bent, BLUE, 4.5, ''), ([(u, u) for u in us], ORANGE, 2.5, '9 7')])
        s.dot(cx, 118, ORANGE, 5)
        s.text(cx - 8, 252, t['view0'], size=15)
        s.text(cx - 8, 274, t['view'][k], bold=True)


def errors(s, lang, t, num):
    x, y = lambda h: 120 + 440 * h, lambda e: 260 - 2000 * e
    s.arrow(120, 260, 600, 260, GREY, 1.5, head=8)
    s.arrow(120, 260, 120, 34, GREY, 1.5, head=8)
    for e in (.05, .1):
        s.line(120, y(e), 580, y(e), '#e6e6e6', 1)
        s.text(108, y(e) + 5, num(e), GREY, at='end', size=14)
    for h in (0, .1, .5, 1):
        s.line(x(h), 260, x(h), 265, GREY, 1.5)
        s.text(x(h), 283, num(h), GREY, size=14)
    s.line(x(0), y(0), x(1), y(.1), ORANGE, 3)
    s.line(x(0), y(.1), x(1), y(0), INK, 3, '8 6')
    for h in (.1, .5, 1):
        s.dot(x(h), y(h / 10), ORANGE)
        s.dot(x(h), y((1 - h) / 10), INK, 5)
    s.text(136, 42, t['err'], at='start')
    s.text(620, 265, t['h'], at='start')
    s.text(x(.8) - 8, y(.08) - 14, t['tangent'], at='end', bold=True)
    s.text(x(.23) + 10, y(.077) - 12, t['ruler'], at='start', bold=True)


def root(s, lang, t, num):
    p = s.plane(80, 250, 54, (0, 10), (0, 3), unit_y=62, num=num)
    s.line(*p(0, 1), *p(10, 3.5), ORANGE, 3)
    s.curve([p(i / 100, sqrt(i / 100)) for i in range(101)] + [p(i / 10, sqrt(i / 10)) for i in range(10, 101)])
    s.dot(*p(4, 2), ORANGE, 7)
    s.line(*p(9, 3), *p(9, sieve(9)), INK, 3)
    s.text(p(9, 3.25)[0] - 8, p(9, 3.25)[1] - 14, t['gap'], at='end')
    s.text(p(6.4, 2.6)[0], p(0, 1.95)[1], t['root'], at='start')
    s.text(p(1.4, 1.6)[0], p(0, 1.75)[1], t['tangent'])
    s.text(94, 34, t['side'], at='start')
    s.text(350, 292, t['area'])


def corner(s, lang, t, num):
    us = [i / 200 for i in range(-200, 201)]
    v = [(u, abs(u) - .25) for u in us]
    for cx, words in ((120, t['at0']), (345, t['at0s'])):
        glass(s, cx, 118, 92, [(v, BLUE, 4.5, '')])
        s.text(cx - 8, 254, words, bold=True)
    weevil(s, 118, 131, 1)
    weevil(s, 341, 122, 2.2)
    glass(s, 570, 118, 92, [([(u, u) for u in us], BLUE, 4.5, '')])
    weevil(s, 566, 121, 1.8, -45)
    s.text(562, 254, t['at1'], bold=True)


def threads(s, lang, t, num):
    p = s.plane(60, 250, 20, (0, 14), (0, 15), step=5, unit_y=13)
    s.text(70, 28, t['way'], at='start', size=15)
    s.curve([p(i / 10, way(i / 10)) for i in range(141)])
    for a in (0, 4, 7, 13):
        s.line(*p(10, 10), *p(a, way(a)), INK, 1.8)
        s.dot(*p(a, way(a)), INK, 4)
    s.dot(*p(10, 10), ORANGE, 7)
    s.text(p(10, 10)[0] + 14, p(10, 10)[1] + 14, t['pin'], at='start', bold=True)
    s.text(200, 292, t['time'], size=15)
    q = s.plane(410, 250, 17, (0, 14), (0, 3), step=5, unit_y=66, grid=False, numbers=False)
    for i in (5, 10):
        s.text(q(i, 0)[0], 270, i, GREY, size=14)
    for j in (1, 2):
        s.text(400, q(0, j)[1] + 5, j, GREY, at='end', size=14)
    s.line(*q(0, pin(0)), *q(14, pin(14)), BLUE, 2.5)
    for a in (0, 4, 7, 13):
        s.dot(*q(a, pin(a)), INK, 4)
    s.line(*q(10, 0), *q(10, 2), GREY, 1.5, '5 5')
    s.dot(*q(10, 2), ORANGE, 7)
    s.text(420, 28, t['thread'], at='start', size=15)
    s.text(530, 292, t['time'], size=15)


def road(s, lang, t, num):
    s.road(t['road'])


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((curve, 380), (glasses, 285), (errors, 300), (root, 305), (corner, 270), (threads, 305), (road, 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
