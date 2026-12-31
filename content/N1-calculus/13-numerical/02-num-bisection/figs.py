"""The six pictures of N1 13.2. The curve, the posts and the errors come from sums.py."""
from math import cos, log2, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DEEP, ERRORS, ROWS, f

WATER, WOOD = '#9cc4e4', '#c79a62'
TEXT = {
    'en': dict(
        full='water, full pool', depth='d', middle='middle of the ball', arm='iron arm', wall='wall', tap='inlet, shut', below='d − 1 below the water',
        d='depth d (dm)', value='d²(3 − d) − 2.4', sinks='still sinks', rises='comes up', zero='the depth', step='step', length='length', middles='middle of the step', bound='promise', dots='true error', error='error (each line is a quarter of the one above)', near='1.125, near by luck',
        touch='touches', jump='jumps', plus='+', minus='−', none='no change of sign', wrong='a change of sign, but no zero',
        road=[('Two posts', 'different signs, no jump'), ('Middle', 'which sign?'), ('Keep one half', 'the one with the change'), ('After n steps', 'the piece is 1/2ⁿ as long')], again='again, n times', out='then stop',
        titles=['A wooden ball floats in the pool and sinks to the depth d. An iron arm goes level from its middle to the wall and shuts the inlet',
                'A curve over the depth from 0 to 2. It lies below 0 up to about 1.134 and above 0 after that. The posts 1, 1.5, 1.25 and 1.125 are marked',
                'Eight bars, one below the other, each half as long as the one above. A dashed line at 1.134 passes through all of them',
                'A scale of errors over the steps 1 to 9. A straight line falls, and all dots lie below it, but not in a row',
                'Two small graphs. On the left a curve touches the line at 1. On the right a curve falls away on one side of 1 and comes from above on the other side',
                'Three boxes in a ring: two posts, the middle, keep one half, with an arrow back. A fourth box is the way out']),
    'vi': dict(
        full='mặt nước khi hồ đầy', depth='d', middle='tâm bóng', arm='cánh tay sắt', wall='tường', tap='vòi cấp nước, đã đóng', below='dưới mặt nước: d − 1',
        d='độ sâu d (dm)', value='d²(3 − d) − 2,4', sinks='còn chìm thêm', rises='nổi lên', zero='độ sâu cần tìm', step='bước', length='độ dài', middles='điểm giữa của bước', bound='lời hứa', dots='sai số thật', error='sai số (mỗi vạch bằng một phần tư vạch trên)', near='1,125, gần nhờ may',
        touch='chạm', jump='nhảy bậc', plus='+', minus='−', none='dấu không đổi', wrong='dấu có đổi, nhưng không có nghiệm',
        road=[('Hai cây cọc', 'khác dấu, không nhảy bậc'), ('Điểm giữa', 'mang dấu nào?'), ('Giữ một nửa', 'nửa có đổi dấu'), ('Sau n bước', 'đoạn còn 1/2ⁿ độ dài đầu')], again='làm lại, n lần', out='rồi dừng',
        titles=['Quả bóng gỗ nổi trong hồ, chìm đến độ sâu d. Cánh tay sắt nằm ngang từ tâm bóng đến tường và đóng vòi nước',
                'Đường cong theo độ sâu từ 0 đến 2. Đến khoảng 1,134 đường cong nằm dưới 0, sau đó nằm trên 0. Các cọc 1; 1,5; 1,25 và 1,125 được đánh dấu',
                'Tám thanh, thanh dưới dài bằng nửa thanh trên. Một đường đứt nét ở 1,134 đi qua tất cả',
                'Thang sai số theo các bước từ 1 đến 9. Một đường thẳng đi xuống, mọi chấm đều nằm dưới đường ấy nhưng không thẳng hàng',
                'Hai đồ thị nhỏ. Bên trái, đường cong chạm vào vạch tại 1. Bên phải, đường cong rơi xuống ở một bên số 1 và từ trên cao đi tới ở bên kia',
                'Ba ô thành một vòng: hai cây cọc, điểm giữa, giữ một nửa, có mũi tên quay lại. Ô thứ tư là lối ra']),
}


def ball(t, num):
    s = Sheet(700, 330)
    top, r, cx = 120, 90, 210
    cy = top + r * (DEEP - 1)
    s.rect(20, top, 600, 196, WATER, opacity=.45)
    s.rect(620, 20, 50, 296, '#b9ae97', INK, 1.5)
    s.text(645, 14, t['wall'], size=14)
    s.poly([(cx + r * cos(a / 30), cy + r * sin(a / 30)) for a in range(189)], WOOD, INK, 2, .8)
    s.line(20, top, 620, top, BLUE, 2.5)
    s.text(300 + 210, top - 12, t['full'], BLUE, size=15)
    s.line(cx, cy, 620, cy, '#55524a', 7)
    s.dot(620, cy, INK, 8)
    s.dot(cx, cy, INK, 5)
    s.text(cx - 10, cy + 26, t['middle'], size=15)
    s.text(500, cy + 26, t['arm'], size=15)
    s.rect(560, 200, 60, 20, '#8d8a86', INK, 1.5)
    s.line(600, cy, 600, 200, '#55524a', 4)
    s.text(552, 216, t['tap'], at='end', size=15)
    s.arrow(84, top, 84, cy + r, ORANGE, 2)
    s.arrow(84, cy + r, 84, top, ORANGE, 2)
    s.line(76, cy + r, cx, cy + r, ORANGE, 1.2, '4 4')
    s.text(62, top + 62, t['depth'], ORANGE, bold=True, size=18)
    s.line(320, top, 320, cy, ORANGE, 2.5)
    s.text(328, 196, t['below'], ORANGE, at='start', size=15)
    s.line(321, cy + 6, 342, 182, ORANGE, 1.2)
    return s


def curve(t, num):
    s = Sheet(700, 400)

    def at(x, y):
        return 90 + 270 * float(x), 230 - 80 * float(y)
    s.rect(90, 230, 540, 128, WATER, opacity=.25)
    for v in range(-2, 3):
        if v > -2:
            s.line(*at(0, v), *at(2, v), PALE if v else INK, 1 if v else 1.8)
        s.text(80, at(0, v)[1] + 5, num(v), '#666', at='end', size=14) if -2 < v else None
    s.line(90, 372, 90, 40, GREY, 1.5)
    s.curve([at(k / 50, (k / 50)**2 * (3 - k / 50) - 2.4) for k in range(29, 101)], BLUE, 3.5)
    for x, y in ((0, 250), (2, 250)):
        s.text(at(x, 0)[0] + (12 if x == 0 else 0), y, num(x), '#666', size=14)
    for x, y in ((1, 352), (1.5, 268), (1.25, 268), (1.125, 326)):
        px, py = at(x, 0)
        s.line(px, py, px, at(0, f(x) if not isinstance(x, float) else x * x * (3 - x) - 2.4)[1], ORANGE, 2)
        s.dot(px, at(0, x * x * (3 - x) - 2.4)[1], ORANGE, 5)
        s.line(px, py, px, y - 16, ORANGE, 1.2, '3 4')
        s.text(px + (-8 if x in (1, 1.125) else 0) + (22 if x == 1.125 else 0), y, num(x, {1: 0, 1.5: 1, 1.25: 2, 1.125: 3}[x]), ORANGE, bold=True, size=15)
    x0, y0 = at(DEEP, 0)
    s.poly([(x0 + 10 * cos(a / 10), y0 + 10 * sin(a / 10)) for a in range(63)], 'none', INK, 2)
    s.line(x0 - 4, y0 - 9, 330, 176, INK, 1.2)
    s.text(326, 168, t['zero'], at='end', bold=True)
    s.text(170, 262, t['sinks'], '#335', size=15)
    s.text(600, 200, t['rises'], '#335', size=15)
    s.text(20, 24, t['value'], at='start', size=15)
    s.text(630, 390, t['d'], at='end', size=15)
    return s


def bars(t, num):
    s = Sheet(700, 336)

    def at(x):
        return 80 + 520 * (float(x) - 1)
    s.text(40, 24, t['step'], size=14)
    s.text(650, 24, t['length'], size=14)
    for k in range(8):
        low, high, mid = ROWS[k][:3]
        y = 38 + 31 * k
        s.line(80, y + 10, 600, y + 10, PALE, 1)
        s.rect(at(low), y, max(at(high) - at(low), 2), 20, BLUE, opacity=.5)
        if k < 5:
            s.line(at(mid), y - 2, at(mid), y + 22, ORANGE, 2.5)
        s.text(40, y + 15, k + 1, size=15)
        s.text(650, y + 15, '1' if k == 0 else f'1/{2**k}', size=15)
    s.line(at(DEEP), 34, at(DEEP), 298, INK, 1.4, '5 4')
    s.text(at(DEEP), 316, num(DEEP, 3), bold=True, size=15)
    for x in (1, 2):
        s.text(at(x), 316, x, '#666', size=14)
    s.line(300, 326, 300, 312, ORANGE, 2.5)
    s.text(310, 326, t['middles'], at='start', size=14)
    return s


def errors(t, num):
    s = Sheet(700, 372)

    def at(k, e):
        return 60 + 62 * k, 60 - 24 * (log2(e) + 1)
    for j in range(1, 12, 2):
        y = at(1, 2.0**-j)[1]
        s.line(90, y, 650, y, PALE, 1)
        s.text(82, y + 5, f'1/{2**j}', '#666', at='end', size=14)
    for k in range(1, 10):
        s.text(at(k, 1)[0], 340, k, '#666', size=14)
    s.line(90, 320, 650, 320, GREY, 1.5)
    s.line(90, 320, 90, 40, GREY, 1.5)
    s.curve([at(k, 2.0**-k) for k in (1, 9)], BLUE, 3)
    for k in range(1, 10):
        s.line(*at(k, ERRORS[k - 1]), *at(k, 2.0**-k), PALE, 2)
        s.dot(*at(k, ERRORS[k - 1]), ORANGE, 6)
    s.text(at(5, 1)[0] + 6, at(1, 2.0**-4)[1] - 12, t['bound'], BLUE, at='start', bold=True)
    s.text(at(7, 1)[0] - 14, at(1, ERRORS[6])[1] + 6, t['dots'], ORANGE, at='end', bold=True)
    s.text(at(3, 1)[0] + 12, at(1, ERRORS[2])[1] + 26, t['near'], size=15)
    s.text(370, 364, t['step'], size=15)
    s.text(20, 24, t['error'], at='start', size=15)
    return s


def failures(t, num):
    s = Sheet(700, 290)
    for x0, name, note in ((30, t['touch'], t['none']), (370, t['jump'], t['wrong'])):
        s.rect(x0, 40, 300, 200, SAND, PALE)
        s.text(x0 + 150, 26, name, bold=True)
        s.line(x0, 140 if x0 > 100 else 190, x0 + 300, 140 if x0 > 100 else 190, INK, 1.8)
        s.text(x0 + 150, 268, note, size=15)
    s.curve([(180 + 75 * x / 20, 190 - 45 * (x / 20)**2) for x in range(-36, 37)], BLUE, 3.5)
    s.dot(180, 190, ORANGE, 6)
    s.text(180, 214, '1', bold=True)
    s.text(76, 176, t['plus'], ORANGE, size=22, bold=True)
    s.text(284, 176, t['plus'], ORANGE, size=22, bold=True)
    # 1/(x - 1) from 0 to 3
    for a, b in ((0, .72), (1.28, 3)):
        s.curve([(370 + 100 * x, 140 - 26 / (x - 1)) for x in (a + (b - a) * i / 60 for i in range(61))], BLUE, 3.5)
    s.line(470, 40, 470, 240, GREY, 1.5, '5 5')
    s.text(482, 158, '1', bold=True)
    s.text(400, 164, t['minus'], ORANGE, size=22, bold=True)
    s.text(610, 118, t['plus'], ORANGE, size=22, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    for i, (title, line) in enumerate(t['road']):
        x, y = ((12, 58), (252, 58), (492, 58), (252, 138))[i]
        s.rect(x, y, 196, 66, SAND if i < 3 else '#fff', INK, r=9)
        s.text(x + 98, y + 28, title, bold=True)
        s.text(x + 98, y + 50, line, size=14)
    s.arrow(212, 91, 248, 91, INK, 2)
    s.arrow(452, 91, 488, 91, INK, 2)
    s.line(590, 54, 590, 30, ORANGE, 2.2)
    s.line(590, 30, 350, 30, ORANGE, 2.2)
    s.arrow(350, 30, 350, 54, ORANGE, 2.2)
    s.text(470, 22, t['again'], ORANGE, size=15)
    s.line(590, 128, 590, 171, INK, 2)
    s.arrow(590, 171, 452, 171, INK, 2)
    s.text(600, 192, t['out'], size=15)
    return s


PICTURES = [ball, curve, bars, errors, failures, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
