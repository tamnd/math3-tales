"""The eight pictures of A1 11.1: one rod, three rulers, and the point of a line that is nearest to what they say."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BEST, CAPS, FOUR, HEARD, area, mean, median, middle, residual, shouted

BRASS = '#d8b24c'
TEXT = {
    'en': dict(
        rod='the rod', rulers=['Henry', 'William', 'Eleanor'], comma=',', line='what one answer can say', heard='what we heard', near='nearest',
        whole='The space of three measurements', close='The same place from near', close2='and straight from the side', dist='distance',
        answer='Answer', total='area', x='answer x (cm)', y='sum of squares', best='best answer', least='smallest area: 2', cap='cap', all='11 cm together',
        rule=['least squares: 35.75', 'plain distances: 11.5', 'largest miss: 60'], wild='from behind the stove', once='each counts once', four='William counts four times',
        road=[('Three rulers', '10, 12, 11'), ('Three equations', 'no common solution'), ('Residual', 'heard minus said'),
              ('Square and add', 'nothing can hide'), ('Smallest sum', 'the nearest point'), ('Best answer', 'here the mean, 11')],
        titles=['A brass rod above three rulers whose marks are not the same: 10, 12 and 11',
                'A line in space and a point beside it. On the right, the distances from the point to the places 10, 11 and 12 of the line',
                'Squares on the misses of the answers 10, 11 and 12, with the areas 5, 2 and 5',
                'A curve of the sum of the squares with its lowest point at the answer 11 and the height 2',
                'Three rods with caps of different lengths and the same total of 11',
                'Four measurements on a line, 10, 11, 12 and 110, and three answers at 11.5, 35.75 and 60',
                'Two balances: three equal weights balance at 11, and with four weights at 12 the balance point is 11.5',
                'Six steps from three rulers to the best answer']),
    'vi': dict(
        rod='thanh đồng', rulers=['Henry', 'William', 'Eleanor'], comma=';', line='điều một con số nói được', heard='điều nghe được', near='gần nhất',
        whole='Không gian của ba lần đo', close='Vẫn chỗ ấy, nhìn gần', close2='và nhìn thẳng từ bên cạnh', dist='khoảng cách',
        answer='Đoán', total='diện tích', x='câu trả lời x (cm)', y='tổng bình phương', best='tốt nhất', least='diện tích nhỏ nhất: 2', cap='mũ', all='cả hai dài 11 cm',
        rule=['tổng bình phương: 35,75', 'tổng khoảng lệch: 11,5', 'lệch lớn nhất: 60'], wild='sau bếp lò', once='mỗi lời khai tính một lần', four='thước William tính bốn lần',
        road=[('Ba chiếc thước', '10; 12; 11'), ('Ba phương trình', 'không có nghiệm chung'), ('Phần dư', 'đo được trừ đoán ra'),
              ('Bình phương, cộng', 'hết che cho nhau'), ('Tổng nhỏ nhất', 'điểm gần nhất'), ('Câu trả lời', 'ở đây là trung bình')],
        titles=['Một thanh đồng đặt trên ba chiếc thước có vạch không trùng nhau: 10, 12 và 11',
                'Một đường thẳng trong không gian và một điểm nằm ngoài. Bên phải là khoảng cách từ điểm ấy tới các chỗ 10, 11 và 12',
                'Các hình vuông dựng trên chỗ lệch của ba câu trả lời 10, 11 và 12, có diện tích 5, 2 và 5',
                'Đường cong tổng bình phương, thấp nhất tại câu trả lời 11 với độ cao 2',
                'Ba thanh đồng có mũ dài ngắn khác nhau nhưng tổng đều là 11',
                'Bốn số đo 10, 11, 12 và 110 trên một trục, cùng ba câu trả lời 11,5; 35,75 và 60',
                'Hai chiếc cân: ba quả nặng như nhau thăng bằng ở 11, còn khi có bốn quả ở 12 thì điểm thăng bằng là 11,5',
                'Sáu bước từ ba chiếc thước đến câu trả lời tốt nhất']),
}


def rulers(t, num):
    s, x0, end = Sheet(700, 330), 130, 570
    s.rect(x0, 34, end - x0, 26, BRASS, INK, 1.5, r=4)
    s.text((x0 + end) / 2, 24, t['rod'], bold=True)
    s.line(end, 34, end, 300, GREY, 1.5, '5 5')
    for i, (v, who) in enumerate(zip(HEARD, t['rulers'], strict=True)):
        y, u = 84 + i * 76, (end - x0) / v
        s.rect(x0, y, 13.2 * (end - x0) / 13.2 + 95, 44, SAND, INK, 1.2, r=3)
        s.text(x0 - 14, y + 28, who, at='end', bold=True)
        for k in range(int((end - x0 + 80) / u) + 1):
            s.line(x0 + k * u, y, x0 + k * u, y + (18 if k == v else 11), ORANGE if k == v else INK, 3 if k == v else 1.3)
            if k:
                s.text(x0 + k * u - (0 if k != v else 13), y + (33 if k != v else 35), k, size=19 if k == v else 14, bold=k == v)
    return s


def space(t, num):
    s, ox, oy, u = Sheet(700, 380), 110, 285, 16
    front, right, up = (-.42 * u, .30 * u), (u, 0), (0, -u)

    def at(a, b, c):
        return ox + a * front[0] + b * right[0] + c * up[0], oy + a * front[1] + b * right[1] + c * up[1]

    s.text(175, 24, t['whole'], bold=True)
    for p, name, dx, dy, side in (((12, 0, 0), t['rulers'][0], 0, 20, 'middle'), ((0, 13, 0), t['rulers'][1], -10, 22, 'middle'), ((0, 0, 13.5), t['rulers'][2], 0, -8, 'middle')):
        s.arrow(ox, oy, *at(*p), GREY, 1.5, head=9)
        s.text(at(*p)[0] + dx, at(*p)[1] + dy, name, at=side, size=15)
    s.line(ox, oy, *at(13.5, 13.5, 13.5), BLUE, 3)
    b, p = at(*HEARD), at(BEST, BEST, BEST)
    s.arrow(*p, *b, INK, 2, '4 4', head=8)
    s.dot(*p, BLUE, 5)
    s.dot(*b, ORANGE, 6)
    s.ring((p[0] + b[0]) / 2, (p[1] + b[1]) / 2, 30, 26)
    s.text(b[0] + 26, b[1] + 5, 'b', at='start', size=18, bold=True)
    # the same place from the side: along the line one step of x is sqrt(3), and the way from 11 to b is sqrt(2)
    s.text(540, 24, t['close'], bold=True)
    s.text(540, 44, t['close2'], size=15)
    cx, cy, v = 470, 200, 62
    s.line(cx, 78, cx, 326, BLUE, 3)
    bx = cx + sqrt(2) * v
    for x in (12, 11, 10):
        y = cy - (x - 11) * sqrt(3) * v
        s.line(cx, y, bx, cy, INK if x == 11 else GREY, 2.5 if x == 11 else 1.5, '4 4')
        s.dot(cx, y, BLUE, 6)
        s.text(cx - 14, y + 6, f"({x}{t['comma']}{x}{t['comma']}{x})", at='end', size=15, bold=x == 11)
        s.text(cx + 60, y + (-30 if x == 12 else 45 if x == 10 else -8) + (55 if x == 12 else -65 if x == 10 else 0), f'√{area(x)}', size=15, bold=x == 11)
    s.path(f'M{cx} {cy + 14}h14v-14', stroke=INK, width=1.5)
    s.dot(bx, cy, ORANGE, 7)
    s.text(bx + 14, cy - 4, f"b = ({t['comma'].join(map(str, HEARD))})", at='start', bold=True)
    s.text(bx + 14, cy + 17, t['heard'], at='start', size=15)
    s.text(cx, 352, t['line'], size=15)
    return s


def squares(t, num):
    s, u, base = Sheet(700, 280), 46, 238
    for i, x in enumerate((10, 11, 12)):
        x0 = 40 + i * 230
        s.text(x0 + 80, 26, f"{t['answer']} {x}", size=18, bold=True)
        k = x0
        for j, r in enumerate(residual(x)):
            side = abs(r) * u
            if r:
                s.rect(k, base - 40 - side, side, side, ORANGE if r > 0 else BLUE, INK, 1.2, opacity=.3)
                s.text(k + side / 2, base - 40 - side / 2 + 6, num(r, 0, sign=True), size=17, bold=True)
            else:
                s.dot(k + 6, base - 46, INK, 5)
                s.text(k + 6, base - 58, '0', size=15)
            s.text(k + max(side / 2, 6), base - 18, t['rulers'][j][0], size=15)
            k += max(side, 12) + 14
        s.line(x0 - 6, base - 40, k - 6, base - 40, INK, 1.5)
        s.text(x0 + 80, base + 20, f"{t['total']}: {area(x)}", bold=True)
    s.text(350, 60, 'H = Henry, W = William, E = Eleanor', '#555', size=14)
    return s


def bowl(t, num):
    s, ox, oy, u, v = Sheet(700, 390), 110, 330, 125, 46

    def at(x, y):
        return ox + (x - 9) * u, oy - y * v
    for k in range(9, 14):
        s.line(*at(k, 0), *at(k, 5.6), PALE, 1)
        s.text(at(k, 0)[0], oy + 22, k, '#555', size=14)
    for k in range(6):
        s.line(*at(9, k), *at(13, k), PALE, 1)
        s.text(ox - 12, at(9, k)[1] + 5, k, '#555', at='end', size=14)
    s.arrow(ox, oy, ox + 4 * u + 22, oy, GREY, 1.5, head=8)
    s.arrow(ox, oy, ox, oy - 5.6 * v - 18, GREY, 1.5, head=8)
    s.text(ox + 2 * u, oy + 48, t['x'], size=15)
    s.text(ox - 34, 30, t['y'], at='start', size=15)
    s.curve([at(11 + k / 40, area(11 + k / 40)) for k in range(-43, 44)], BLUE, 3)
    s.line(*at(11, 0), *at(11, 2), INK, 1.5, '5 5')
    for x in (10, 11, 12):
        s.dot(*at(x, area(x)), ORANGE, 8 if x == 11 else 6)
        if x != 11:
            s.text(at(x, 5)[0] + (16 if x == 12 else -16), at(x, 5)[1] + 6, area(x), at='start' if x == 12 else 'end', bold=True)
    s.text(at(11, 2)[0], at(11, 2)[1] - 16, f"x\u0302 = {num(BEST)}", bold=True, size=17)
    s.text(at(11, 0)[0] + 12, at(11, 1.5)[1] + 5, t['least'], at='start', size=15)
    return s


def cap(t, num):
    s, x0, u = Sheet(700, 270), 90, 47
    for i, (a, b) in enumerate(CAPS):
        y = 30 + i * 66
        s.rect(x0, y, a * u, 26, BRASS, INK, 1.5, r=3)
        s.rect(x0 + a * u, y - 5, b * u, 36, BLUE, INK, 1.5, r=6, opacity=.35)
        s.text(x0 + a * u / 2, y + 18, f"{t['rod']}: {num(a)}", size=15)
        s.text(x0 + (a + b / 2) * u, y + 18, num(b) if b == 1 else f"{t['cap']}: {num(b)}", size=15)
    s.text(x0 + 10.5 * u, 18, t['cap'], size=14)
    s.line(x0, 20, x0, 222, GREY, 1.2, '4 4')
    s.line(x0 + 11 * u, 30, x0 + 11 * u, 222, GREY, 1.2, '4 4')
    s.size(x0, 226, x0 + 11 * u, 226, t['all'])
    return s


def wild(t, num):
    s, x0, u, y = Sheet(700, 200), 40, 5.6, 64
    s.arrow(x0, y, x0 + 113 * u, y, GREY, 1.5, head=8)
    for k in range(0, 111, 10):
        s.line(x0 + k * u, y - 5, x0 + k * u, y + 5, GREY, 1.5)
        s.text(x0 + k * u, y + 26, k, '#555', size=14)
    for v in FOUR:
        s.dot(x0 + v * u, y - 14, ORANGE, 6)
    s.text(x0 + 110 * u, y - 32, t['wild'], at='end', size=15)
    s.text(x0 + 11 * u, y - 32, t['heard'], size=15)
    for value, word, high in ((median(FOUR), t['rule'][1], 104), (mean(FOUR), t['rule'][0], 68), (middle(FOUR), t['rule'][2], 104)):
        x = x0 + value * u
        s.line(x, y + 32, x, y + high - 18, BLUE, 2)
        s.poly([(x, y + 28), (x - 6, y + 40), (x + 6, y + 40)], BLUE)
        s.text(x if value > 20 else x - 20, y + high, word, at='middle' if value > 20 else 'start', size=15, bold=True)
    return s


def shout(t, num):
    s = Sheet(700, 300)
    for i, (counts, point, word) in enumerate((([1, 1, 1], BEST, t['once']), ([1, 1, 4], shouted(), t['four']))):
        x0, u, y = 60 + i * 340, 110, 185
        s.text(x0 + 120, 26, word, bold=True)
        s.rect(x0 - 10, y, 2 * u + 40, 8, '#b9a27e')
        for v, c in zip((10, 11, 12), counts, strict=True):
            x = x0 + 10 + (v - 10) * u
            for k in range(c):
                s.dot(x, y - 14 - k * 28, ORANGE, 13)
            s.text(x + (20 if v == point else 0), y + 28, v, size=15)
        x = x0 + 10 + (point - 10) * u
        s.poly([(x, y + 8), (x - 20, y + 50), (x + 20, y + 50)], BLUE)
        s.text(x, y + 74, f"x\u0302 = {num(point)}", bold=True, size=17)
    s.arrow(326, 170, 372, 170, INK, 3, head=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (rulers, space, squares, bowl, cap, wild, shout, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
