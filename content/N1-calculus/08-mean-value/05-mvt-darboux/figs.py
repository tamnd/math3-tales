import os
import sys
from math import pi

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import TWELVE, dale, dale_slope, gap, shake, shake_slope, speed

RUST, SNOW, LAKE = '#a8492e', '#eef3f5', '#bcd7e4'

TEXT = {
    'en': dict(
        mill='the mill', bridge='the bridge', board=['exactly 12 km/h:', '1 crown'], minutes='6 minutes', speed='speed (km/h)', ahead='metres ahead of the even sledge',
        minute='minutes', knock=['The speed', 'The distance'], jump='jumps from 5 to 18', corner='a corner, no slope', time='time', way=['The distance', 'The slope'],
        between='between x² and −x²', first='x² and 2x − 1', second='x² and 2x', third='x² and x', joints=['slope 2', 'a step', 'a corner'],
        down='slope −1', up='slope 3', level='level, slope 0',
        steps=[('Like a lamp?', 'from 5 to 18, without 12'), ('The even sledge', 'at 12 all the time'), ('The lowest gap', 'inside: the same speed'),
               ('The needle', 'a slope without a limit'), ('Two rails', 'the limit is the slope'), ('No jumps', 'a lamp is no speed')],
        titles=['A sledge on the lake road between a mill and a bridge, with a board that asks one crown for exactly twelve kilometres an hour',
                'Oliver\'s speed climbs from 5 to 18 and passes 12 at the minute at which the gap to the even sledge is lowest',
                'On the left a speed that jumps from 5 to 18, on the right the distance that belongs to it, with a corner',
                'The distance x squared times the sine of 1 over x between two parabolas, and its slope, which swings between about minus 1 and 1',
                'Three joints at the place 1: a smooth one, one with a step and one with a corner',
                'A path that goes down at the start and up at the end, with a level place between, where a marble lies',
                'The steps of the tale in six boxes']),
    'vi': dict(
        mill='cối xay', bridge='cầu', board=['đúng 12 km/h:', '1 curon'], minutes='6 phút', speed='vận tốc (km/h)', ahead='ở trước xe chạy đều (mét)',
        minute='phút', knock=['Vận tốc', 'Quãng đường'], jump='nhảy từ 5 lên 18', corner='gãy góc, không có độ dốc', time='thời gian', way=['Quãng đường', 'Hệ số góc'],
        between='giữa x² và −x²', first='x² và 2x − 1', second='x² và 2x', third='x² và x', joints=['hệ số góc 2', 'có bậc', 'gãy góc'],
        down='hệ số góc −1', up='hệ số góc 3', level='nằm ngang, hệ số góc 0',
        steps=[('Như ngọn đèn?', 'từ 5 lên 18, bỏ qua 12'), ('Chiếc xe chạy đều', 'suốt đường chạy 12'), ('Độ chênh thấp nhất', 'ở trong: cùng vận tốc'),
               ('Cái kim', 'hệ số góc không giới hạn'), ('Hai đoạn ray', 'giới hạn là hệ số góc'), ('Không nhảy', 'đèn không là vận tốc')],
        titles=['Xe trượt trên đường ven hồ giữa cối xay và cầu, có tấm biển đòi một đồng curon cho đúng mười hai kilômét một giờ',
                'Vận tốc của Oliver tăng từ 5 lên 18 và bằng 12 đúng vào phút mà độ chênh với xe chạy đều thấp nhất',
                'Bên trái là vận tốc nhảy từ 5 lên 18, bên phải là quãng đường tương ứng, bị gãy góc',
                'Quãng đường x bình phương nhân sin của 1 phần x nằm giữa hai parabol, và hệ số góc đu giữa khoảng trừ 1 và 1',
                'Ba mối nối tại chỗ 1: một mối trơn, một mối có bậc, một mối gãy góc',
                'Lối đi lúc đầu xuống, lúc cuối lên, ở giữa có chỗ nằm ngang và một hòn bi nằm yên ở đó',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def sledge(s, x, y, k=1.0):
    """A sledge with Oliver; (x, y) is the middle of its runner."""
    s.path(f'M{x - 34 * k} {y - 9 * k}V{y}H{x + 30 * k}Q{x + 44 * k} {y} {x + 44 * k} {y - 14 * k}', stroke=INK, width=2.5)
    s.rect(x - 38 * k, y - 16 * k, 72 * k, 7 * k, '#b08a5b', INK, 1.2)
    s.add(kit.person('oliver', x, y - 16 * k, .5 * k, arm=10))


def pony(s, x, y, k=1.0):
    """A small horse that looks to the right; (x, y) is the ground under it."""
    coat = '#7a5a3a'
    for dx in (-24, -15, 15, 24):
        s.line(x + dx * k, y - 26 * k, x + (dx + (3 if dx > 0 else -2)) * k, y, coat, 5.5 * k)
    s.add(f'<ellipse cx="{x}" cy="{y - 34 * k:.1f}" rx="{31 * k:.1f}" ry="{14 * k:.1f}" fill="{coat}"/>')
    s.poly([(x + 14 * k, y - 38 * k), (x + 31 * k, y - 66 * k), (x + 41 * k, y - 60 * k), (x + 30 * k, y - 30 * k)], coat, coat, 3)
    s.poly([(x + 30 * k, y - 67 * k), (x + 37 * k, y - 68 * k), (x + 55 * k, y - 54 * k), (x + 50 * k, y - 48 * k), (x + 36 * k, y - 53 * k)], coat, coat, 3)
    s.poly([(x + 31 * k, y - 68 * k), (x + 33 * k, y - 77 * k), (x + 37 * k, y - 68 * k)], coat)
    s.path(f'M{x + 27 * k} {y - 68 * k}Q{x + 12 * k} {y - 62 * k} {x + 10 * k} {y - 44 * k}', stroke=INK, width=4 * k)
    s.path(f'M{x - 30 * k} {y - 38 * k}Q{x - 44 * k} {y - 30 * k} {x - 40 * k} {y - 14 * k}', stroke=INK, width=4 * k)
    s.dot(x + 40 * k, y - 60 * k, '#fff', 1.6)


def hollow(s, x, y, colour):
    """An end that doesn't belong to the piece."""
    s.dot(x, y, '#fff', 6)
    s.ring(x, y, 6, colour=colour, width=2.5, dash='')


def lake_road(t, num):
    s = Sheet(700, 300)
    s.rect(0, 120, 700, 180, SNOW)
    s.path('M0 274Q180 262 350 270T700 268V300H0Z', LAKE)
    s.path('M512 200Q520 240 500 272H690Q664 240 672 200Z', LAKE)
    s.line(20, 196, 500, 196, GREY, 9)
    s.path('M500 196Q590 170 690 196', stroke='#7a5a3a', width=9)
    for x in (530, 590, 650):
        s.line(x, 188, x, 226, '#7a5a3a', 5)
    s.poly([(56, 192), (64, 108), (106, 108), (114, 192)], '#e8d3b5', INK, 1.5)
    s.poly([(58, 108), (85, 82), (112, 108)], RUST, INK, 1.5)
    for dx, dy in ((38, 24), (24, -38), (-38, -24), (-24, 38)):
        s.line(85, 116, 85 + dx, 116 + dy, INK, 5)
    s.line(300, 192, 300, 108, '#7a5a3a', 6)
    s.rect(214, 44, 172, 66, '#fff', INK, 2, 5)
    s.text(300, 72, t['board'][0], bold=True)
    s.text(300, 98, t['board'][1], bold=True)
    sledge(s, 172, 192, .95)
    pony(s, 268, 192, .74)
    s.line(208, 172, 246, 168, INK, 1.5)
    s.text(85, 30, t['mill'], bold=True)
    s.text(85, 58, '5 km/h', RUST, bold=True)
    s.text(595, 104, t['bridge'], bold=True)
    s.text(595, 132, '18 km/h', RUST, bold=True)
    s.size(85, 238, 590, 238, '', gap=2)
    s.text(338, 260, t['minutes'], size=16)
    return s


def even(t, num):
    s = Sheet(700, 470)
    p, q = Plane(90, 206, 90, 9), Plane(90, 280, 90, .72)
    m = float(TWELVE)
    s.line(*p(m, 12), *q(m, float(gap(TWELVE))), ORANGE, 1.5, '4 5')
    s.line(*p(0, 12), *p(6.1, 12), INK, 1.5, '7 5')
    s.arrow(90, 206, 672, 206, GREY, 1.5, head=8)
    s.arrow(90, 206, 90, 24, GREY, 1.5, head=8)
    s.text(100, 28, t['speed'], at='start', size=15)
    for v in (0, 5, 12, 18):
        s.text(78, p(0, v)[1] + 5, num(v), INK if v == 12 else GREY, at='end', size=14, bold=v == 12)
        s.line(85, p(0, v)[1], 90, p(0, v)[1], GREY, 1.5)
    s.line(*p(0, 5), *p(6, 18), BLUE, 3.5)
    s.arrow(90, 280, 672, 280, GREY, 1.5, head=8)
    s.arrow(90, 440, 90, 246, GREY, 1.5, head=8)
    s.text(100, 250, t['ahead'], at='start', size=15)
    for g in (0, -100, -200):
        s.text(78, q(0, g)[1] + 5, num(g), GREY, at='end', size=14)
        s.line(85, q(0, g)[1], 90, q(0, g)[1], GREY, 1.5)
    s.curve([q(k / 20, float(gap(k / 20))) for k in range(121)], BLUE, 3.5)
    low = q(m, float(gap(TWELVE)))
    s.line(low[0] - 60, low[1], low[0] + 60, low[1], ORANGE, 3)
    for at in (p(m, 12), low):
        s.dot(*at, ORANGE, 7)
    for at in (p(0, 5), p(6, 18), q(0, 0), q(6, -50)):
        s.dot(*at, INK, 6)
    for k in range(7):
        s.line(p(k, 0)[0], 440, p(k, 0)[0], 445, GREY, 1.5)
        s.text(p(k, 0)[0], 462, num(k), GREY, size=14)
    s.line(90, 440, 650, 440, GREY, 1.5)
    s.text(692, 432, t['minute'], at='end', size=15)
    assert abs(float(speed(TWELVE)) - 12) < 1e-9
    return s


def leap(t, num):
    s = Sheet(700, 290)
    s.text(180, 28, t['knock'][0], bold=True, size=17)
    s.text(530, 28, t['knock'][1], bold=True, size=17)
    p, q = Plane(60, 230, 120, 9), Plane(400, 230, 120, 8.4)
    for x in (60, 400):
        s.arrow(x, 230, x + 270, 230, GREY, 1.5, head=8)
        s.arrow(x, 230, x, 46, GREY, 1.5, head=8)
        s.text(x + 270, 250, t['time'], at='end', size=15)
    s.line(*p(0, 5), *p(1, 5), BLUE, 4)
    s.line(*p(1, 18), *p(2, 18), BLUE, 4)
    s.line(*p(1, 5), *p(1, 18), GREY, 1.5, '4 5')
    for y in (5, 18):
        s.text(50, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
    hollow(s, *p(1, 5), BLUE)
    hollow(s, *p(1, 18), BLUE)
    s.text(180, 278, t['jump'], size=16)
    s.line(*q(0, 0), *q(1, 5), BLUE, 4)
    s.line(*q(1, 5), *q(1.75, 18.5), BLUE, 4)
    s.dot(*q(1, 5), RUST, 7)
    s.text(530, 278, t['corner'], size=16)
    return s


def needle(t, num):
    s = Sheet(700, 350)
    s.text(180, 28, t['way'][0] + ' x² sin(1/x)', bold=True, size=16)
    s.text(520, 28, t['way'][1], bold=True, size=16)
    top = .25
    p, q = Plane(180, 170, 145 / top, 118 / top ** 2), Plane(520, 170, 145 / top, 86)
    for x in (180, 520):
        s.arrow(x - 155, 170, x + 160, 170, GREY, 1.5, head=8)
        s.arrow(x, 300, x, 42, GREY, 1.5, head=8)
        s.line(x - 145, 300, x + 145, 300, GREY, 1.5)
        for v in (-.2, -.1, 0, .1, .2):
            s.line(x + v * 145 / top, 300, x + v * 145 / top, 305, GREY, 1.5)
            s.text(x + v * 145 / top, 321, num(v), GREY, size=14)
    for sign in (1, -1):
        s.curve([p(k / 100 * top, sign * (k / 100 * top) ** 2) for k in range(-100, 101)], ORANGE, 2.5)
    near = 1 / (40 * pi)
    xs = [near]
    while xs[-1] < top:
        xs.append(xs[-1] + min(xs[-1] ** 2 / 6, .002))  # a step that is short against one wave
    xs[-1] = top
    for sign in (1, -1):
        s.curve([p(sign * x, shake(sign * x)) for x in xs], BLUE, 2)
        s.curve([q(sign * x, shake_slope(sign * x)) for x in xs], BLUE, 1.4)
    s.line(*p(-near, 0), *p(near, 0), BLUE, 3)
    s.rect(q(-near, 0)[0], q(0, 1)[1], 2 * near * 145 / top, 172, BLUE, opacity=.55)
    for y in (-1, 1):
        s.line(*q(-top, y), *q(top, y), INK, 1.5, '7 5')
        s.text(q(top, 0)[0] + 10, q(0, y)[1] + 5, num(y), at='start', size=14)
    s.dot(*p(0, 0), INK, 5)
    s.dot(*q(0, 0), INK, 5)
    s.text(180, 344, t['between'], size=16)
    return s


def joints(t, num):
    s = Sheet(700, 300)
    seconds = [(t['first'], lambda x: 2 * x - 1), (t['second'], lambda x: 2 * x), (t['third'], lambda x: x)]
    for k, (name, right) in enumerate(seconds):
        x0 = 24 + 228 * k
        p = Plane(x0, 250, 92, 52)
        s.text(x0 + 92, 28, name, bold=True)
        s.arrow(x0, 250, x0 + 206, 250, GREY, 1.5, head=8)
        s.line(*p(1, 0), *p(1, 1), GREY, 1.5, '4 5')
        s.text(p(1, 0)[0], 270, num(1), GREY, size=14)
        s.curve([p(u / 40, (u / 40) ** 2) for u in range(41)], BLUE, 4)
        end = 2 if k != 1 else 1.95
        s.line(*p(1, right(1)), *p(end, right(end)), ORANGE, 4)
        if k == 1:
            s.line(*p(1, 1), *p(1, 2), RUST, 1.5, '4 5')
            hollow(s, *p(1, 2), ORANGE)
        s.dot(*p(1, 1), INK, 6)
        s.text(x0 + 92, 292, t['joints'][k], size=16)
    return s


def dip(t, num):
    s = Sheet(700, 290)
    p = Plane(130, 158, 220, 56)
    low = min((abs(dale_slope(k / 1000)), k / 1000) for k in range(200, 1000))[1]
    pts = [p(k / 60, dale(k / 60)) for k in range(-6, 124)]
    s.poly([(pts[0][0], 250), *pts, (pts[-1][0], 250)], '#e7dcc4')
    s.curve(pts, '#7a5a3a', 4)
    for x, slope in ((0, -1), (2, 3)):
        d = .28 if x == 0 else .12
        s.line(*p(x - d, dale(x) - slope * d), *p(x + d, dale(x) + slope * d), ORANGE, 3)
        s.dot(*p(x, dale(x)), INK, 6)
    y = p(0, dale(low))[1]
    s.line(p(low, 0)[0] - 70, y, p(low, 0)[0] + 70, y, ORANGE, 3)
    s.dot(p(low, 0)[0], y - 12, RUST, 10)
    s.text(p(0, 0)[0] + 40, 118, t['down'], size=16)
    s.text(p(2, 0)[0] - 90, 52, t['up'], at='end', size=16)
    s.text(p(low, 0)[0], y + 32, t['level'], size=16)
    s.text(p(0, 0)[0], 276, num(0), GREY, size=14)
    s.text(p(2, 0)[0], 276, num(2), GREY, size=14)
    s.line(p(0, 0)[0], 250, p(0, 0)[0], 258, GREY, 1.5)
    s.line(p(2, 0)[0], 250, p(2, 0)[0], 258, GREY, 1.5)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [lake_road, even, leap, needle, joints, dip, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
