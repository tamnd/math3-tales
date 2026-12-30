"""The eight pictures of the goat and of the road that shakes. The heights, the peaks and the timetable come from sums.py."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PEAKS, TROUGHS, hall_or_cupboard, height, peak

DASH = '7 5'
SEA = '#dfeaf3'
KING = ('bernard', dict(coat='#9b2f3f', hair='#e9e6de'))

TEXT = {
    'en': dict(west='west door', east='east door', market='market', post='post office', clock='clock', c='C, the cupboard', h='H, the hall', wall='wall', height='height', x='x, distance from the wall',
               hill='1st hill', valley='1st valley', room='a room', road='road', s='s', time='time', band='less than 1 from h', hh='h', board='board', q='q', missing=['no pale', 'here'], big='enlarged', half='1/2',
               titles=['An island in the form of a sickle with the way of the goat from the west door to the east door', 'A line of time with flags, and arrows from three moments to three places', 'The walk from the cupboard into the hall over the time from 0 to 1',
                       'The curve sin(1/x) and the wall from height -1 to height 1', 'A room round a place on the wall with many pieces of the road in it', 'The height over the time, which goes up and down ever faster near the moment s',
                       'A fence with a board, many pales and one nail', 'The steps of the tale'],
               road_=[('The goat', 'a walk by the clock'), ('Path', 'no jumps'), ('Flags', 'path gives connected'), ('Shaking road', 'one piece'), ('Last moment s', 'nobody arrives'), ('Two counts', 'cuts and walks')]),
    'vi': dict(west='nhà phía tây', east='nhà phía đông', market='chợ', post='bưu điện', clock='đồng hồ', c='C, cái tủ', h='H, cái sảnh', wall='bức tường', height='độ cao', x='x, khoảng cách đến tường',
               hill='đỉnh dốc thứ nhất', valley='đáy trũng thứ nhất', room='một vùng', road='con đường', s='s', time='thời gian', band='chênh với h chưa đến 1', hh='h', board='tấm ván', q='q', missing=['chỗ này', 'mất thanh rào'], big='phóng to', half='1/2',
               titles=['Hòn đảo hình lưỡi liềm và đường đi của con dê từ cửa nhà phía tây đến cửa nhà phía đông', 'Trục thời gian có cờ, và mũi tên từ ba thời điểm đến ba chỗ', 'Chuyến đi từ trong tủ ra sảnh theo thời gian từ 0 đến 1',
                       'Đường cong sin(1/x) và bức tường từ độ cao -1 đến độ cao 1', 'Vùng nhỏ quanh một chỗ trên tường, bên trong có nhiều mẩu của con đường', 'Độ cao theo thời gian, lên xuống càng lúc càng nhanh khi gần lúc s',
                       'Hàng rào có tấm ván, nhiều thanh rào và một cái đinh', 'Các bước của câu chuyện'],
               road_=[('Con dê', 'đi theo đồng hồ'), ('Đường đi', 'không có cú nhảy'), ('Cắm cờ', 'có đường thì liền'), ('Đường rung', 'liền một mảnh'), ('Lúc cuối s', 'không ai đến nơi'), ('Hai cách đếm', 'cắt và đi')]),
}


def king(s, x, y, k=1.0, look=1, arm=None):
    s.add(kit.person(KING, x, y, k, look, arm))
    s.poly([(x + k * a, y - 131 * k + k * b) for a, b in [(-15, 0), (-17, -17), (-8, -8), (0, -20), (8, -8), (17, -17), (15, 0)]], '#e3b23c', INK, 1.3)


def sickle(s, cx=350, cy=60, k=1.0):
    """The land between two arcs."""
    outer = [(cx + k * 290 * cos(a), cy + k * 235 * sin(a)) for a in (pi * i / 60 for i in range(61))]
    inner = [(cx + k * 290 * cos(a), cy + k * 105 * sin(a)) for a in (pi * i / 60 for i in range(60, -1, -1))]
    s.poly(outer + inner, SAND, INK, 2.5)


def middle(a, lift=0.0, cx=350, cy=60, k=1.0):
    """A place on the middle line of the sickle, at the angle a from the east point."""
    return cx + k * 284 * cos(a), cy + k * (170 + lift) * sin(a)


def smooth(points, n=14):
    """A smooth curve through the points, each piece a cubic."""
    p = [points[0], *points, points[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:], strict=False):
        for i in range(n):
            u = i / n
            out.append(tuple(b[k] + u * ((c[k] - a[k]) + u * ((2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) + u * (3 * b[k] - a[k] - 3 * c[k] + d[k]))) / 2 for k in (0, 1)))
    return [*out, points[-1]]


def goat(s, x, y):
    s.add(f'<g stroke="{INK}" stroke-width="1.6" fill="#fff"><path d="M{x - 13} {y + 5}v11M{x - 7} {y + 5}v11M{x + 7} {y + 5}v11M{x + 12} {y + 5}v11"/>'
          f'<ellipse cx="{x}" cy="{y}" rx="17" ry="8.5"/><path d="M{x + 13} {y - 5}l7 -12l10 5l2 5l-10 2l-3 7Z"/><path d="M{x + 20} {y - 17}q-3 -9 -10 -9M{x + 24} {y - 15}q0 -9 -6 -12" fill="none"/></g>')


def island(t, num):
    s = Sheet(700, 330)
    s.rect(6, 6, 688, 318, SEA, 'none', 0, 8)
    sickle(s)
    shop, office = (262, 205), (411, 243)
    s.curve(smooth([middle(pi * .95), middle(pi * .85), middle(pi * .72, 8), shop, (335, 215), office]), INK, 4)
    s.curve(smooth([office, (380, 272), (310, 262), shop, (275, 178), (340, 178), (430, 200), middle(pi * .2, 6), middle(pi * .1), middle(pi * .035)]), ORANGE, 4)
    west, east = middle(pi * .95), middle(pi * .035)
    for (x, y), name, at in ((west, t['west'], 'start'), (east, t['east'], 'end')):
        s.rect(x - 9, y - 9, 18, 18, '#9b2f3f', INK, 1.5, 2)
        s.text(x - 14 if at == 'start' else x + 14, 42, name, at=at, bold=True)
        s.line(x, 49, x, y - 11, INK, 1.2)
    for x, y in (shop, office):
        s.dot(x, y, INK, 7)
    s.text(222, 190, t['market'], bold=True)
    s.text(426, 252, t['post'], at='start', bold=True)
    goat(s, 158, 168)
    return s


def flag(s, x, y, colour, k=1.0):
    s.line(x, y, x, y - 30 * k, INK, 1.8)
    s.poly([(x, y - 30 * k), (x + 18 * k, y - 24 * k), (x, y - 18 * k)], colour)


def clock(t, num):
    s = Sheet(700, 320)
    sickle(s, 350, 20, .62)
    line = 270
    s.line(110, line, 590, line, INK, 3)
    s.text(60, line + 5, t['clock'], size=15)
    for i in range(9):
        flag(s, 110 + 60 * i, line, BLUE)
    for x, u, name in ((110, .95, num(0)), (350, .5, '1/2'), (590, .035, num(1))):
        px, py = middle(pi * u, 0, 350, 20, .62)
        s.dot(x, line, INK, 5)
        s.text(x, line + 26, name, bold=True)
        flag(s, px, py, BLUE, .9)
        s.dot(px, py, INK, 5)
        s.arrow(x + (px - x) * .16, line + (py - line) * .24, x + (px - x) * .88, line + (py - line) * .9, GREY, 1.6, '4 4', 9)
    s.text(110, 60, t['west'], at='end', size=15)
    s.text(590, 60, t['east'], at='start', size=15)
    return s


def jump(t, num):
    s = Sheet(700, 250)
    x0, w = 190, 440
    rows = {'H': 70, 'C': 150}
    s.arrow(x0 - 20, 205, x0 + w + 35, 205, GREY, 1.5, head=8)
    s.text(x0 + w / 2, 228, t['clock'], size=15)
    s.line(x0, 40, x0, 205, GREY, 1.2)
    for key, name in (('H', t['h']), ('C', t['c'])):
        s.text(24, rows[key] + 6, name, at='start', bold=True)
        s.line(x0, rows[key], x0 + w, rows[key], PALE, 2)
    assert hall_or_cupboard(0) == 'C' and hall_or_cupboard(.01) == 'H'
    s.line(x0, rows['H'], x0 + w, rows['H'], BLUE, 5)
    s.dot(x0 + w, rows['H'], BLUE, 7)
    s.add(f'<circle cx="{x0}" cy="{rows["H"]}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
    s.dot(x0, rows['C'], ORANGE, 8)
    s.text(x0, 228, num(0), size=16)
    s.line(x0 + w, 200, x0 + w, 210, GREY, 1.4)
    s.text(x0 + w, 228, num(1), size=16)
    return s


def shaking(s, x0, y0, wide, tall, a=.0085, b=1.0, width=2.6, colour=BLUE):
    """The road from x = b down to x = a. The steps are even in 1/x, so that each hill is round."""
    n = int((1 / a - 1 / b) * 14)
    pts = []
    for i in range(n + 1):
        u = 1 / b + (1 / a - 1 / b) * i / n
        pts.append((x0 + wide / u, y0 - tall * sin(u)))
    # the first stretch is long, so it gets more points
    first = [(x0 + wide * x, y0 - tall * height(x)) for x in (b - (b - .4) * i / 60 for i in range(61))] if b > .4 else []
    pts = first + [p for p in pts if not first or p[0] < x0 + wide * .4]
    s.poly(pts, stroke=colour, width=width, closed=False)


def road(t, num):
    s = Sheet(700, 345)
    x0, y0, wide, tall = 90, 180, 560, 120
    for v in (-1, 0, 1):
        s.line(x0 - 6, y0 - tall * v, x0 + wide + 20, y0 - tall * v, PALE, 1.5)
        s.text(x0 - 16, y0 - tall * v + 5, num(v), at='end', size=16)
    s.arrow(x0, y0, x0 + wide + 34, y0, GREY, 1.5, head=8)
    shaking(s, x0, y0, wide, tall, width=2.2)
    s.line(x0, y0 - tall, x0, y0 + tall, ORANGE, 6)
    s.dot(x0 + wide, y0 - tall * height(1), BLUE, 6)
    s.text(x0, 32, t['wall'], bold=True)
    for x, v, name in ((peak(0), 1, t['hill']), (TROUGHS[0], -1, t['valley'])):
        s.dot(x0 + wide * x, y0 - tall * v, INK, 5)
        s.text(x0 + wide * x, y0 - tall * v + (-14 if v > 0 else 26), f'{name}: {num(round(x, 3), 3)}', size=15)
    s.text(x0 + wide + 34, y0 + 26, t['x'], at='end', size=15)
    s.text(x0 + wide - 60, y0 - tall * .62, t['road'], size=16, bold=True)
    assert PEAKS[0] == round(peak(0), 3)
    return s


def inside(t, num):
    s = Sheet(700, 330)
    # the small picture on the left
    x0, y0, wide, tall = 60, 165, 190, 105
    shaking(s, x0, y0, wide, tall, a=.02, width=1.4)
    s.line(x0, y0 - tall, x0, y0 + tall, ORANGE, 5)
    py = y0 - tall * .5
    s.dot(x0, py, INK, 5)
    s.add(f'<circle cx="{x0}" cy="{py}" r="20" fill="#fff" fill-opacity=".3" stroke="{INK}" stroke-width="1.8" stroke-dasharray="{DASH}"/>')
    s.text(x0 - 26, py + 5, t['half'], at='end', size=15)
    # the room, enlarged
    cx, cy, r = 480, 165, 135
    s.line(x0 + 10, py - 18, cx - 60, cy - 121, GREY, 1.2, '3 4')
    s.line(x0 + 10, py + 18, cx - 60, cy + 121, GREY, 1.2, '3 4')
    s.add(f'<clipPath id="room"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>', f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/>')
    lines = []
    n = 7
    while True:
        x = 1000 / n - 6
        if x < 3:
            break
        if x < r:
            lines.append(f'<path d="M{cx + x:.1f} {cy - r}V{cy + r}" stroke="{BLUE}" stroke-width="{2.6 if x > 40 else 1.4}"/>')
        n += 1.6 if n < 30 else 5
    s.add(f'<g clip-path="url(#room)">{"".join(lines)}<path d="M{cx} {cy - r}V{cy + r}" stroke="{ORANGE}" stroke-width="7"/></g>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="{DASH}"/>')
    s.dot(cx, cy, INK, 7)
    s.text(cx, 322, t['room'] + ', ' + t['big'], size=15)
    s.text(cx - 14, cy + 48, t['wall'], at='end', bold=True)
    s.text(628, 60, t['road'], at='start' if t['road'] == 'road' else 'middle', bold=True)
    s.line(622 if t['road'] == 'road' else 610, 66, 575, 100, INK, 1.2)
    return s


def last(t, num):
    s = Sheet(700, 370)
    x0, y0, wide, tall = 210, 175, 400, 105
    h = .4
    s.rect(100, y0 - tall * (h + 1), 550, tall * 2, GREY, opacity=.16)
    s.line(100, y0 - tall * h, 650, y0 - tall * h, INK, 1.4, '2 6')
    for v in (-1, 0, 1):
        s.text(84, y0 - tall * v + 5, num(v), at='end', size=16)
        s.line(92, y0 - tall * v, 100, y0 - tall * v, INK, 1.5)
    s.line(100, y0 - tall * h, x0, y0 - tall * h, ORANGE, 5)
    shaking(s, x0, y0, wide * 1.0, tall, a=.02, width=2.2)
    s.dot(x0, y0 - tall * h, INK, 7)
    s.arrow(100, 330, 660, 330, GREY, 1.5, head=8)
    s.text(660, 354, t['time'], at='end', size=15)
    s.line(x0, y0 - tall * h, x0, 330, INK, 1.2, '3 4')
    s.text(x0, 354, t['s'], bold=True, size=18)
    s.text(150, y0 - tall * h - 12, t['wall'], size=15)
    s.text(84, y0 - tall * h + 5, t['hh'], at='end', bold=True, size=18)
    s.text(640, y0 + tall * .5, t['band'], at='end', size=15)
    s.text(100, 20, t['height'], size=15)
    return s


def nail(t, num):
    s = Sheet(700, 330)
    x0, w, top, foot = 130, 500, 60, 270
    for n in range(1, 41):
        s.line(x0 + w / n, top, x0 + w / n, foot, BLUE, 4 if n < 6 else 2 if n < 14 else 1)
    s.line(x0, foot, x0 + w, foot, BLUE, 7)
    s.add(f'<ellipse cx="{x0}" cy="{top}" rx="66" ry="34" fill="{ORANGE}" fill-opacity=".14" stroke="{INK}" stroke-width="1.8" stroke-dasharray="{DASH}"/>')
    s.dot(x0, top, ORANGE, 7)
    s.text(x0 - 20, top + 6, t['q'], bold=True, size=18)
    for k, line in enumerate(t['missing']):
        s.text(116, 168 + 18 * k, line, at='end', size=14)
    s.text(x0 + w / 2 + 130, foot + 26, t['board'], size=15)
    for n, name in ((1, '1'), (2, '1/2'), (3, '1/3')):
        s.text(x0 + w / n, 318, name, size=16)
    s.text(x0, 318, '0', size=16)
    return s


def steps(t, num):
    s = Sheet(700, 215)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((island, clock, jump, road, inside, last, nail, steps), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
