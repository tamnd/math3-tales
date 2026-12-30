"""The seven pictures of N1 6.1, drawn from the heights of the path and from the halvings in sums.py."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import GAP, READINGS, H, height, p, places

TEXT = {
    'en': dict(
        x='metres from the bridge (map)', y='height (m)', bridge='bridge', chapel='chapel', plate='the plate: 1,000', unknown='nobody knows',
        low='too low', high='not too low', kept='piece that is kept', if994='if the height at c were 994', stretch='stretch around c: all between 989 and 999',
        piece='piece after eight halvings', end='right end, too low: forbidden', jump='a jump', closed='a missing piece', fractions='only fractions', closed2='fence', no2='2 is left out',
        thousand='1,000', ends='both ends too low', hump='hump 1,026', hollow='hollow 974', root='root, about 1.325', ox='x', oy='p(x)',
        road=[('Two ends', 'too low, too high'), ('Halve', 'keep the changing half'), ('One place c', 'in all the pieces'),
              ('No jump', 'so c is not too low'), ('h(c) = 1,000', 'nothing else is left'), ('Still open', 'how many? which one?')],
        titles=['Two axes with only two points, the bridge at 800 metres and the chapel at 1,300, and a dashed line at 1,000',
                'Six bars, each half as long as the one above, close in on one place',
                'A line at height 1,000, and below it a band around 994. The path near c lies in the band, and the short piece lies inside the stretch',
                'Three small graphs: a jump over the dashed line, a missing piece at the dashed line, and the curve of x squared as a row of single points with a hole at height 2',
                'The path with a hump and a hollow. It meets the line at 1,000 three times',
                'The curve of x cubed minus x minus 1 between 1 and 2 crosses the axis at about 1.325',
                'Six boxes: two ends, halve, one place, no jump, the height is 1,000, what is still open']),
    'vi': dict(
        x='khoảng cách từ cây cầu (m)', y='độ cao (m)', bridge='cây cầu', chapel='nhà nguyện', plate='tấm biển: 1000', unknown='chưa ai biết',
        low='chưa tới', high='đã tới hoặc vượt', kept='đoạn đang giữ', if994='nếu độ cao tại c là 994', stretch='quãng quanh c: độ cao từ 989 đến 999',
        piece='đoạn sau tám lần chia', end='đầu phải chưa tới: trái quy tắc', jump='nhảy bậc', closed='thiếu một khúc', fractions='chỉ có phân số', closed2='bị rào', no2='bỏ sót 2',
        thousand='1000', ends='hai đầu đều chưa tới 1000', hump='gò 1026', hollow='chỗ trũng 974', root='nghiệm, khoảng 1,325', ox='x', oy='p(x)',
        road=[('Hai đầu', 'chưa tới, đã vượt'), ('Chia đôi', 'giữ nửa có đổi thay'), ('Một điểm c', 'nằm trong mọi đoạn'),
              ('Không nhảy bậc', 'nên c không thấp hơn'), ('h(c) = 1000', 'chẳng còn số nào khác'), ('Còn để ngỏ', 'mấy chỗ? chỗ nào?')],
        titles=['Hai trục chỉ có hai điểm, cây cầu ở 800 mét và nhà nguyện ở 1300 mét, cùng một đường nét đứt ở 1000',
                'Sáu thanh, thanh dưới dài bằng nửa thanh trên, khép lại quanh một chỗ',
                'Đường ngang ở độ cao 1000, bên dưới là một dải quanh 994. Con đường gần c nằm trong dải, đoạn ngắn nằm gọn trong quãng',
                'Ba đồ thị nhỏ: một chỗ nhảy qua đường nét đứt, một khúc thiếu ở đường nét đứt, và đường cong x bình phương chỉ gồm những điểm rời, có một lỗ hổng ở độ cao 2',
                'Con đường có một cái gò và một chỗ trũng, gặp đường 1000 ba lần',
                'Đường cong x mũ ba trừ x trừ 1 giữa 1 và 2 cắt trục ngang ở khoảng 1,325',
                'Sáu ô: hai đầu, chia đôi, một điểm, không nhảy bậc, độ cao bằng 1000, điều còn để ngỏ']),
}


def mountain(s, t, num, h=300):
    """The axes of the path. It returns the function that puts a place and a height on the sheet."""
    x0, y0, wide, high = 78, h, 580 / 3200, (h - 50) / 560

    def at(x, y):
        return x0 + x * wide, y0 - (y - 780) * high
    for y in range(800, 1301, 100):
        s.line(*at(0, y), *at(3200, y), PALE, 1)
        s.text(x0 - 10, at(0, y)[1] + 5, y if t['thousand'] == '1000' or y < 1000 else f'{y:,}', '#666', at='end', size=14)
    for x in range(0, 3201, 400):
        s.line(at(x, 0)[0], y0, at(x, 0)[0], y0 + 5, GREY, 1.2)
        s.text(at(x, 0)[0], y0 + 21, x, '#666', size=14)
    s.line(x0, y0, at(3200, 0)[0], y0, GREY, 1.5)
    s.line(x0, y0, x0, 30, GREY, 1.5)
    s.text(x0 + 290, y0 + 44, t['x'], size=15)
    s.text(x0 - 60, 20, t['y'], at='start', size=15)
    s.line(*at(0, 1000), *at(3200, 1000), ORANGE, 2.5, '8 6')
    return at


def two_heights(t, num):
    s = Sheet(700, 352)
    at = mountain(s, t, num)
    s.text(at(3200, 1000)[0], at(0, 1000)[1] - 9, t['plate'], at='end', bold=True)
    s.dot(*at(0, 800), BLUE, 8)
    s.dot(*at(3200, 1300), BLUE, 8)
    s.text(at(0, 800)[0] + 16, at(0, 800)[1] - 8, t['bridge'], at='start')
    s.text(at(3200, 1300)[0] - 16, at(0, 1300)[1] - 8, t['chapel'], at='end')
    s.text(*at(1300, 1160), t['unknown'], '#666', size=18, italic=True)
    s.text(at(1300, 0)[0], at(0, 890)[1], '?', '#666', size=40)
    return s


def strips(t, num):
    s, x0, k = Sheet(700, 344), 66, 570 / 3200
    s.text(x0 + 285, 22, t['kept'], bold=True)
    for i, (a, b, m, _) in enumerate(READINGS[:6]):
        y = 44 + i * 38
        s.rect(x0 + float(a) * k, y, float(b - a) * k, 20, BLUE, opacity=.3, r=2)
        s.line(x0 + float(a) * k, y, x0 + float(a) * k, y + 20, BLUE, 4)
        s.line(x0 + float(b) * k, y, x0 + float(b) * k, y + 20, ORANGE, 4)
        s.dot(x0 + float(m) * k, y + 10, INK, 4)
        s.text(x0 - 34, y + 16, i + 1, '#666')
    y = 44 + 6 * 38
    s.line(x0, y, x0 + 570, y, GREY, 1.5)
    for x in range(0, 3201, 400):
        s.line(x0 + x * k, y, x0 + x * k, y + 5, GREY, 1.2)
        s.text(x0 + x * k, y + 21, x, '#666', size=14)
    s.line(x0, y + 44, x0, y + 58, BLUE, 4)
    s.text(x0 + 12, y + 56, t['low'], at='start', size=15)
    s.line(x0 + 160, y + 44, x0 + 160, y + 58, ORANGE, 4)
    s.text(x0 + 172, y + 56, t['high'], at='start', size=15)
    s.text(x0 + 570, y + 56, t['x'], at='end', size=15)
    return s


def too_low(t, num):
    s, cx, k, v = Sheet(700, 360), 350, 8.6, 12

    def at(x, y):
        return cx + x * k, 250 - (y - 989) * v
    s.rect(at(-20, 0)[0], at(0, 999)[1], 40 * k, 10 * v, BLUE, opacity=.14)
    s.line(60, at(0, 1000)[1], 640, at(0, 1000)[1], ORANGE, 2.5, '8 6')
    s.text(640, at(0, 1000)[1] - 9, t['thousand'], at='end', bold=True)
    for y in (989, 994, 999):
        s.line(at(-20, 0)[0] - 6, at(0, y)[1], at(-20, 0)[0], at(0, y)[1], INK, 1.5)
        s.text(at(-20, 0)[0] - 12, at(0, y)[1] + 5, y, at='end', size=15)
    s.curve([at(i / 2, 994 + .16 * (i / 2) + .9 * ((i / 40)**3 - i / 40)) for i in range(-46, 47)], INK, 3)
    s.dot(*at(0, 994), INK, 6)
    s.text(cx - 20, at(0, 994)[1] - 30, t['if994'], at='middle', bold=True)
    s.line(cx, at(0, 994)[1], cx, 272, GREY, 1.5, '3 4')
    s.text(cx - 12, 268, 'c', italic=True, bold=True)
    s.size(at(-20, 0)[0], 316, at(20, 0)[0], 316, t['stretch'])
    a, b = -5.2, 7.3
    s.line(at(a, 0)[0], 282, at(b, 0)[0], 282, BLUE, 7)
    s.line(at(b, 0)[0], 274, at(b, 0)[0], 290, INK, 5)
    s.text(at(b, 0)[0] + 12, 288, t['end'], at='start', size=15)
    s.text(at(a, 0)[0] - 10, 288, t['piece'], at='end', size=15)
    s.text(at(-20, 0)[0] - 12, at(0, 999)[1] - 22, t['y'], at='end', size=15)
    s.line(at(b, 0)[0], 274, at(b, 0)[0], at(b, 994 + .16 * b)[1], GREY, 1.5, '3 4')
    return s


def three_ways(t, num):
    s = Sheet(700, 262)
    for i, word in enumerate((t['jump'], t['closed'], t['fractions'])):
        x0 = 24 + i * 226
        s.rect(x0, 34, 200, 180, SAND, opacity=.6, r=6)
        s.text(x0 + 100, 24, word, bold=True)
        level = 124
        s.line(x0 + 8, level, x0 + 192, level, ORANGE, 2.5, '8 6')
        s.text(x0 + 14, level - 8, '2' if i == 2 else t['thousand'], at='start', size=15)
        if i == 0:
            s.curve([(x0 + 14, 190), (x0 + 50, 172), (x0 + 104, 136)], BLUE, 3)
            s.curve([(x0 + 104, 94), (x0 + 150, 76), (x0 + 188, 50)], BLUE, 3)
            s.dot(x0 + 104, 136, BLUE, 5)
            s.ring(x0 + 104, 94, 5, colour=BLUE, width=2, dash='')
            s.text(x0 + 112, 158, num(996), at='start', size=15)
            s.text(x0 + 96, 88, '1,010' if t['thousand'] == '1,000' else '1010', at='end', size=15)
        elif i == 1:
            s.curve([(x0 + 14, 192), (x0 + 50, 170), (x0 + 78, 148)], BLUE, 3)
            s.curve([(x0 + 128, 100), (x0 + 156, 78), (x0 + 188, 50)], BLUE, 3)
            s.line(x0 + 80, 206, x0 + 126, 206, INK, 4)
            s.text(x0 + 103, 198, t['closed2'], size=14)
        else:
            def at(x, x0=x0):
                return x0 + 24 + (x - 1) * 160, 168 - (x * x - 1) * 44
            # single points, because only the fractions are allowed
            for q in (at(1 + j / 26) for j in range(27)):
                if abs(q[0] - at(sqrt(2))[0]) > 5:
                    s.dot(*q, BLUE, 2.4)
            s.ring(*at(sqrt(2)), 5, colour=INK, width=2, dash='')
            s.text(at(sqrt(2))[0] + 12, at(sqrt(2))[1] + 22, t['no2'], at='start', size=15)
    s.text(12, 242, t['x'].split(' (')[0], at='start', size=15)
    s.arrow(12 + len(t['x'].split(' (')[0]) * 7.6 + 10, 237, 680, 237, GREY, 1.5, head=8)
    return s


def whole_path(t, num):
    s = Sheet(700, 352)
    at = mountain(s, t, num)
    s.rect(at(0, 0)[0], 40, at(1800, 0)[0] - at(0, 0)[0], 260, GREY, opacity=.1)
    s.line(at(1800, 0)[0], 40, at(1800, 0)[0], 300, GREY, 2)
    s.text(at(900, 0)[0], 60, t['ends'], size=15)
    s.curve([at(i * GAP, v) for i, v in enumerate(H)], BLUE, 3.5)
    for q in places(1000):
        s.dot(*at(float(q), 1000), ORANGE, 7)
        s.text(at(float(q), 0)[0] + (0 if q < 2000 else 10), at(0, 1000)[1] + (28 if q != 1550 else -14), num(float(round(q))), bold=True)
    s.text(at(1300, 0)[0] - 24, at(0, 1026)[1] - 18, t['hump'], size=15)
    s.text(at(1800, 0)[0] + 8, at(0, 974)[1] + 34, t['hollow'], at='start', size=15)
    s.dot(*at(0, 800), BLUE, 6)
    s.dot(*at(1800, float(height(1800))), INK, 6)
    s.dot(*at(3200, 1300), BLUE, 6)
    return s


def cubic(t, num):
    s = Sheet(700, 330)
    at = s.plane(120, 240, 440, xs=(0, 1), ys=(-1, 5), grid=False, numbers=False, unit_y=36, names=(t['ox'], t['oy']))
    for j in (-1, 1, 2, 3, 4, 5):
        s.line(*at(0, j), *at(1, j), PALE, 1)
        s.text(110, at(0, j)[1] + 5, num(j), '#666', at='end', size=14)
    s.text(110, 245, '0', '#666', at='end', size=14)
    for q in (1, 1.25, 1.5, 1.75, 2):
        s.line(at(q - 1, 0)[0], 236, at(q - 1, 0)[0], 244, GREY, 1.5)
        s.text(at(q - 1, 0)[0], 300, num(q), '#666', size=14)
    s.curve([at(i / 60, p(1 + i / 60)) for i in range(61)], BLUE, 3.5)
    s.dot(*at(0, -1), BLUE, 6)
    s.dot(*at(1, 5), BLUE, 6)
    s.dot(*at(.324718, 0), ORANGE, 7)
    s.text(at(.3247, 0)[0] + 20, 266, t['root'], at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [two_heights, strips, too_low, three_ways, whole_path, cubic, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
