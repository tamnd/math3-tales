"""The five pictures of the workshop of N1 Chapter 6: the four slopes, the rubber band, the table that turns, the hole in the speed of the cork, and the path of puzzle 7."""
from math import acos, cos, pi, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import WOBBLE, height, mean, stays

TEXT = {
    'en': dict(
        hut='path of the hut', bank='bank: 100√x', wall='wall: 100/x', hill='hill: 10x²', start='starts vertically', gone='end missing', no='no end', ends='both ends', km='x (km)', comma=',',
        before='before', after='after', cm='ruler (cm)', same='16 beside 16', above='four feet from above', turn='turned by (degrees)', w='w (mm)', zero='here it stands', quarter='a quarter turn',
        time='time measured from second 10 (s)', speed='mean speed (m/s)', hole='what belongs here?',
        twice='twice is too few', thrice='three times each',
        titles=['Four small graphs. The path of the hut and the bank have both ends. The wall has a missing end at 0, and the hill goes on beyond the picture',
                'A ruler from 6 to 23. The band lies from 10 to 20 and then, stretched, from 7 to 22. The mark 16 stays beside the 16',
                'Left: a square of four feet A, B, C, D on a circle, and in orange the same square on its way through the turn. Right: a line of w that goes from below 0 to above 0 and crosses at 55 degrees',
                'A rising line of the mean speed with an empty ring at time 0 and height 2',
                'Left: a path that has the height v at a and at b, the top M at c, and M again at d. A dashed line below M meets it three times. Right: a zigzag path that goes up 1, down 1, up 1 and so on, and two thin lines that meet it three times each']),
    'vi': dict(
        hut='đường lên lều', bank='bờ dốc: 100√x', wall='bức tường: 100/x', hill='ngọn đồi: 10x²', start='bắt đầu dựng đứng', gone='thiếu đầu mút', no='không có điểm cuối', ends='đủ hai đầu mút', km='x (km)', comma='',
        before='trước', after='sau', cm='thước (cm)', same='16 bên cạnh 16', above='bốn chân bàn nhìn từ trên', turn='góc đã xoay (độ)', w='w (mm)', zero='ở đây bàn vững', quarter='một phần tư vòng',
        time='thời gian tính từ giây thứ 10 (s)', speed='tốc độ trung bình (m/s)', hole='chỗ này là số nào?',
        twice='không thể chỉ hai lần', thrice='đúng ba lần',
        titles=['Bốn đồ thị nhỏ. Đường lên lều và bờ dốc có đủ hai đầu mút. Bức tường thiếu đầu mút ở 0, ngọn đồi kéo dài ra ngoài hình',
                'Cây thước từ 6 đến 23. Sợi chun nằm từ 10 đến 20, rồi sau khi kéo thì từ 7 đến 22. Vạch 16 vẫn ở cạnh số 16',
                'Bên trái: hình vuông bốn chân A, B, C, D trên một đường tròn, màu cam là hình vuông ấy khi đang xoay. Bên phải: đường biểu diễn w đi từ dưới 0 lên trên 0, cắt trục ở 55 độ',
                'Đường tốc độ trung bình đi lên, có một vòng tròn rỗng ở thời gian 0 và độ cao 2',
                'Bên trái: con đường có độ cao v tại a và b, đỉnh M tại c, rồi lại M tại d. Đường nét đứt thấp hơn M cắt con đường ba lần. Bên phải: đường gấp khúc lên 1, xuống 1, lên 1, cứ thế mãi, và hai đường mảnh, mỗi đường cắt ba lần']),
}


def slopes(t, num):
    s = Sheet(700, 470)
    curves = [(t['hut'], t['ends'], 3.2, 800, 1300, [(k / 40, float(height(k * 25))) for k in range(129)]),
              (t['bank'], t['ends'], 1, 0, 100, [(k * k / 1e4, k) for k in range(101)]),
              (t['wall'], t['gone'], 1, 0, 1000, [(100 / v, v) for v in range(100, 1001, 10)]),
              (t['hill'], t['no'], 4, 0, 160, [(k / 20, 10 * (k / 20)**2) for k in range(81)])]
    for i, (name, note, wide, low, high, points) in enumerate(curves):
        x0, y0 = 75 + 340 * (i % 2), 50 + 226 * (i // 2)

        def at(x, y, x0=x0, y0=y0, wide=wide, low=low, high=high):
            return x0 + 230 * x / wide, y0 + 140 - 140 * (y - low) / (high - low)
        for v in (low, (low + high) // 2, high):
            s.line(x0, at(0, v)[1], x0 + 230, at(0, v)[1], PALE, 1)
            words = f'{v:,}' if t['comma'] else str(v)
            s.text(x0 - 12, at(0, v)[1] + 5, words, '#666', at='end', size=14)
        s.line(x0, y0 + 140, x0 + 230, y0 + 140, GREY, 1.5)
        s.line(x0, y0 + 140, x0, y0 - 8, GREY, 1.5)
        for v in (0, wide):
            s.text(at(v, low)[0], y0 + 161, num(v), '#666', size=14)
        s.text(x0 + 115, y0 + 163, t['km'], size=14)
        s.text(x0, y0 - 22, name, at='start', bold=True)
        s.curve([at(*p) for p in points], BLUE, 3.5)
        for p in ([points[0], points[-1]], [points[0], points[-1]], [(1, 100)], [(0, 0)])[i]:
            s.dot(*at(*p), BLUE, 6)
        if i == 2:
            s.dot(x0, y0 + 140, '#fff', 6)
            s.ring(x0, y0 + 140, 6, colour=BLUE, width=2.5, dash='')
            s.arrow(*at(.105, 952), *at(.094, 1060), BLUE, 3)
        if i == 3:
            s.arrow(*at(3.9, 152.1), *at(4.18, 175), BLUE, 3)
        dx, dy = ((112, 118), (112, 118), (112, 40), (30, 40))[i]
        s.text(x0 + dx, y0 + dy, note, ORANGE, at='start', size=15, bold=True)
    return s


def band(t, num):
    s, u = Sheet(700, 282), 34

    def at(v):
        return 90 + (v - 6) * u
    s.rect(at(6) - 12, 120, 17 * u + 24, 52, SAND, INK, 1.4, r=4)
    for v in range(6, 24):
        s.line(at(v), 120, at(v), 132, INK, 1.4)
        s.line(at(v), 160, at(v), 172, INK, 1.4)
        s.text(at(v), 151, str(v), size=14, bold=v == 16)
    s.text(12, 40, t['before'], at='start', bold=True)
    s.text(12, 268, t['after'], at='start', bold=True)
    s.text(690, 40, t['cm'], '#666', at='end', size=14)
    s.rect(at(10), 82, 10 * u, 26, ORANGE, r=4, opacity=.3)
    s.rect(at(7), 184, 15 * u, 26, ORANGE, r=4, opacity=.3)
    for k in range(11):
        x, y = at(10 + k), at(7 + 1.5 * k)
        s.line(x, 82, x, 108, INK, 3 if k == 6 else 1.5)
        s.line(y, 184, y, 210, INK, 3 if k == 6 else 1.5)
        s.text(x, 73, str(10 + k), size=14, bold=k == 6)
        s.text(y, 230, str(10 + k), size=14, bold=k == 6)
    x = at(10 + float(stays(3, 2)))
    s.line(x, 108, x, 120, BLUE, 4)
    s.line(x, 172, x, 184, BLUE, 4)
    s.text(x, 262, t['same'], BLUE, size=15, bold=True)
    s.arrow(at(9.7), 95, at(7.2), 95, INK, 2)
    s.arrow(at(20.3), 95, at(21.8), 95, INK, 2)
    return s


def table(t, num):
    s, cx, cy, r = Sheet(700, 372), 170, 200, 98
    s.text(cx, 28, t['above'], bold=True)
    s.ring(cx, cy, r, colour=GREY, width=1.2, dash='4 5')

    def foot(k, turn, far=r):
        a = radians(225 + 90 * k + turn)
        return cx + far * cos(a), cy + far * sin(a)
    s.poly([foot(k, 0) for k in range(4)], fill=SAND, stroke=INK, width=2.5, closed=True)
    s.poly([foot(k, 30) for k in range(4)], stroke=ORANGE, width=2, closed=True)
    for k, name in enumerate('ABCD'):
        s.dot(*foot(k, 0), INK, 7)
        x, y = foot(k, 0, r + 24)
        s.text(x, y + 6, name, size=18, bold=True)
    pts = [foot(0, 8 + 74 * k / 20, r + 24) for k in range(21)]
    s.curve(pts[:-1], ORANGE, 2.5)
    s.arrow(*pts[-3], *pts[-1], ORANGE, 2.5)
    s.text(cx, cy - r - 34, t['quarter'], ORANGE, size=15, bold=True)

    def at(a, w):
        return 410 + a * 2.8, 190 - w * 36
    for v in range(-3, 4):
        s.line(*at(0, v), *at(90, v), PALE, 1)
        s.text(400, at(0, v)[1] + 5, num(v), '#666', at='end', size=14)
    s.line(*at(0, 0), *at(92, 0), INK, 1.6)
    s.line(*at(0, -3.4), *at(0, 3.5), GREY, 1.5)
    for v in (0, 15, 30, 45, 60, 75, 90):
        s.text(at(v, 0)[0], 332, str(v), '#666', size=14)
        s.line(at(v, 0)[0], 308, at(v, 0)[0], 314, GREY, 1.2)
    s.line(410, 311, at(92, 0)[0], 311, GREY, 1.2)
    s.poly([at(15 * k, w) for k, w in enumerate(WOBBLE)], stroke=BLUE, width=3.5, closed=False)
    for k, w in enumerate(WOBBLE):
        s.dot(*at(15 * k, w), BLUE, 5)
    s.dot(*at(55, 0), ORANGE, 7)
    s.text(at(55, 0)[0] - 10, at(0, 0)[1] - 14, t['zero'], ORANGE, at='end', size=15, bold=True)
    s.text(at(46, 0)[0], 358, t['turn'], size=15)
    s.text(380, 40, t['w'], at='start', size=15)
    return s


def cork(t, num):
    s = Sheet(700, 320)

    def at(x, y):
        return 340 + 230 * x, 250 - (y - 1.9) * 700
    for v in (1.9, 2, 2.1):
        s.line(110, at(0, v)[1], 570, at(0, v)[1], PALE, 1)
        s.text(100, at(0, v)[1] + 5, num(v, 1), '#666', at='end', size=14)
    s.line(110, 250, 580, 250, GREY, 1.5)
    s.line(at(0, 0)[0], 250, at(0, 0)[0], 60, GREY, 1.2, '4 4')
    for v in (-1, -.5, 0, .5, 1):
        s.text(at(v, 0)[0], 271, num(v), '#666', size=14)
    s.line(*at(-1, 1.9), *at(1, 2.1), BLUE, 3.5)
    for d in (1, .5, .25, .1, -.1, -.25, -.5, -1):
        s.dot(*at(d, float(mean(d))), BLUE, 5)
    s.dot(*at(0, 2), '#fff', 8)
    s.ring(*at(0, 2), 8, colour=ORANGE, width=3, dash='')
    s.text(at(0, 2)[0] + 16, at(0, 2)[1] + 28, t['hole'], ORANGE, at='start', size=16, bold=True)
    s.text(340, 300, t['time'], size=15)
    s.text(40, 34, t['speed'], at='start', size=15)
    return s


def thrice(t, num):
    s = Sheet(700, 330)
    s.text(170, 26, t['twice'], bold=True)
    s.text(525, 26, t['thrice'], bold=True)

    def at(x, y):
        return 50 + 60 * x, 270 - 50 * y

    def rise(x):
        """Through v = 1 at 0.6 to M = 4 at 1.6, down to a valley at v at 3, and up again to M at 4.3."""
        if x < 1.6:
            return 4 - 3 * (x - 1.6)**2
        return 2.5 + 1.5 * (cos(pi * (x - 1.6) / 1.4) if x < 3 else -cos(pi * (x - 3) / 1.3))
    for y, name in ((1, 'v'), (4, 'M')):
        s.line(*at(0, y), *at(4.6, y), GREY, 1.2)
        s.text(at(0, y)[0] - 12, at(0, y)[1] + 5, name, italic=True, at='end')
    s.line(*at(0, 3.2), *at(4.6, 3.2), ORANGE, 2, '7 5')
    s.curve([at(.45 + 3.85 * k / 200, rise(.45 + 3.85 * k / 200)) for k in range(201)], BLUE, 3.5)
    for x, name in ((.6, 'a'), (1.6, 'c'), (3, 'b'), (4.3, 'd')):
        s.line(*at(x, rise(x)), *at(x, -.2), GREY, 1.2, '3 4')
        s.dot(*at(x, rise(x)), INK, 5.5)
        s.text(at(x, 0)[0], 300, name, italic=True)
    part = acos(-7 / 15) / pi                                                    # the share of the climb at which the height 3.2 is reached
    for x in (1.6 - sqrt(.8 / 3), 3 - 1.4 * part, 3 + 1.3 * part):
        s.dot(*at(x, 3.2), ORANGE, 6.5)

    def to(x, y):
        return 400 + 78 * x, 270 - 66 * y
    for y in range(4):
        s.text(to(0, y)[0] - 12, to(0, y)[1] + 5, num(y), '#666', at='end', size=14)
        s.line(*to(0, y), *to(3.35, y), PALE, 1)
    s.line(*to(0, 0), *to(0, 3.4), GREY, 1.5)
    s.line(*to(0, 0), *to(3.4, 0), GREY, 1.5)
    for y in (.5, 2):
        s.line(*to(0, y), *to(3.35, y), ORANGE, 1.6)
    s.poly([to(n + a / 3, n + b) for n in range(3) for a, b in ((0, 0), (1, 1), (2, 0))] + [to(3, 3)], stroke=BLUE, width=3.5, closed=False)
    s.arrow(*to(3, 3), *to(3.12, 3.36), BLUE, 3)
    for x, y in ((1 / 6, .5), (.5, .5), (5 / 6, .5), (4 / 3, 2), (2, 2), (8 / 3, 2)):
        s.dot(*to(x, y), ORANGE, 6.5)
    return s


PICTURES = [slopes, band, table, cork, thrice]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
