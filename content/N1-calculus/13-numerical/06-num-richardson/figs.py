"""The seven pictures of N1 13.6. All plank numbers and mixtures come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROWS, STEEP, STEEP_TRUE, TRUE, T, mix

TEXT = {
    'en': dict(
        barrels='barrels', alice='Alice, 4 planks', oliver='Oliver, 2 planks', middle='the middle', somewhere='the true number lies on this side', new='new', better='better', worse='worse', one='1 error', three='3 errors',
        square='square of the width', planks=['1 plank', '2 planks', '4 planks', '8 planks'], arrive='here the line arrives',
        nails=['left', 'middle', 'right'], rows=['one plank', 'two planks', 'mixture'], columns=['straight', 'with 4', 'with 16', 'with 64'], water='water (barrels)', line='line through two', true='true number', miss='10 too low',
        road=[('Two wrong numbers', 'width h and half of it'), ('Is the factor known?', 'divide the steps'), ('Yes: difference', 'divided by (factor − 1)'), ('A better number', 'without a new reading'), ('No: do not mix', 'look for the right factor'), ('And once more', 'with the next factor')],
        titles=['A line with the numbers from 692 to 710. At 697.02 stands Alice, at 708.33 Oliver and between them the middle. An arrow points to the left of 697',
                'A line with three numbers. From the new number to the better one is one error, from there to the worse one are three',
                'Three points over the squares of the widths, 1, one quarter and one sixteenth, and a line through two of them that reaches 0 at 693.25',
                'Three rows of bars for the left, the middle and the right nail: one half, 0, one half; then one quarter, one half, one quarter; then one sixth, four sixths, one sixth',
                'A triangle of ten numbers with their errors. The errors get smaller downwards and to the right',
                'Points that rise more and more steeply towards 0. A straight line through two of them meets the axis below the true number',
                'From two wrong numbers to the question whether the factor is known. Yes leads to a better number and back again, no leads to a stop']),
    'vi': dict(
        barrels='thùng', alice='Alice, 4 tấm ván', oliver='Oliver, 2 tấm ván', middle='chính giữa', somewhere='con số đúng nằm về phía này', new='số mới', better='số tốt hơn', worse='số tệ hơn', one='1 sai số', three='3 sai số',
        square='bình phương bề rộng', planks=['1 tấm ván', '2 tấm ván', '4 tấm ván', '8 tấm ván'], arrive='đường thẳng đến đây',
        nails=['trái', 'giữa', 'phải'], rows=['một tấm ván', 'hai tấm ván', 'trộn lại'], columns=['thẳng', 'với 4', 'với 16', 'với 64'], water='lượng nước (thùng)', line='đường qua hai điểm', true='số đúng', miss='thiếu 10',
        road=[('Hai con số sai', 'bề rộng h và nửa h'), ('Biết hệ số chưa?', 'chia các bước nhảy'), ('Biết: lấy khoảng chênh', 'chia cho (hệ số − 1)'), ('Một số tốt hơn', 'không phải đo thêm'), ('Chưa: đừng trộn', 'tìm hệ số đúng đã'), ('Làm thêm lần nữa', 'với hệ số tiếp theo')],
        titles=['Trục số từ 692 đến 710. Alice đứng ở 697,02, Oliver ở 708,33, giữa hai người là số chính giữa. Một mũi tên chỉ sang bên trái 697',
                'Trục số có ba con số. Từ số mới đến số tốt hơn là một sai số, từ đó đến số tệ hơn là ba sai số',
                'Ba điểm vẽ theo bình phương bề rộng, 1, một phần tư và một phần mười sáu, và một đường thẳng qua hai điểm, đến 0 ở 693,25',
                'Ba hàng cột cho đinh trái, đinh giữa, đinh phải: một nửa, 0, một nửa; rồi một phần tư, một nửa, một phần tư; rồi một phần sáu, bốn phần sáu, một phần sáu',
                'Tam giác mười con số kèm sai số. Sai số nhỏ dần khi đi xuống và khi đi sang phải',
                'Các điểm lên dốc càng lúc càng gắt khi tới gần 0. Đường thẳng qua hai điểm gặp trục ở thấp hơn số đúng',
                'Từ hai con số sai đến câu hỏi đã biết hệ số chưa. Nếu biết thì đến số tốt hơn và làm lại, nếu chưa thì dừng']),
}


def peace(t, num):
    s = Sheet(700, 236)

    def x(v):
        return 40 + (v - 692) * 34.4
    s.rect(40, 128, x(697.02) - 40, 24, BLUE, opacity=.25)
    s.line(40, 140, 672, 140, INK, 2)
    for v in range(692, 711, 2):
        s.line(x(v), 134, x(v), 146, INK, 1.5)
        s.text(x(v), 168, v, '#555', size=14)
    a, o = float(T[4]), float(T[2])
    for v, name, colour in ((a, t['alice'], BLUE), (o, t['oliver'], ORANGE)):
        s.line(x(v), 88, x(v), 132, colour, 2)
        s.dot(x(v), 140, colour, 8)
        s.text(min(x(v), 596), 54, name, size=15)
        s.text(min(x(v), 596), 78, num(v, 2), bold=True)
    s.ring(x((a + o) / 2), 140, 8, 8, INK, 2.5)
    s.text(x((a + o) / 2), 98, t['middle'], size=15)
    s.text(x((a + o) / 2), 120, num((a + o) / 2, 1), bold=True)
    s.arrow(x(a) - 6, 194, 52, 194, BLUE, 2.5)
    s.text(40, 220, t['somewhere'], at='start', size=15)
    s.text(672, 192, t['barrels'], '#555', at='end', size=14)
    return s


def errors(t, num):
    s = Sheet(700, 236)

    def x(v):
        return 90 + (v - 693.254) * 34.4
    a, o = float(T[4]), float(T[2])
    n, e = float(mix(T[2], T[4])), (o - a) / 3
    s.line(30, 130, 675, 130, INK, 2)
    for v, name, colour in ((n, t['new'], INK), (a, t['better'], BLUE), (o, t['worse'], ORANGE)):
        s.dot(x(v), 130, colour, 8)
        s.text(x(v), 40, name, size=15)
        s.text(x(v), 66, num(v, 2), bold=True, size=18)
        s.line(x(v), 76, x(v), 120, GREY, 1.3, '4 4')
    for k in range(4):
        s.rect(x(n + k * e) + 2, 146, e * 34.4 - 4, 26, BLUE if k == 0 else ORANGE, opacity=.45, r=4)
        s.text(x(n + (k + .5) * e), 165, num(e, 2), size=15)
    s.size(x(n), 192, x(a), 192)
    s.size(x(a), 192, x(o), 192)
    s.text((x(n) + x(a)) / 2, 218, t['one'], size=15)
    s.text((x(a) + x(o)) / 2, 218, t['three'], size=15)
    return s


def straight(t, num):
    s = Sheet(700, 370)

    def at(x, y):
        return 90 + x * 540, 300 - (y - 680) * 3.3
    s.text(20, 24, t['water'], at='start', size=15)
    for y in range(680, 761, 10):
        s.line(*at(0, y), *at(1.05, y), PALE, 1)
        s.text(80, at(0, y)[1] + 5, y, '#555', at='end', size=14)
    s.line(*at(0, 680), *at(1.07, 680), INK, 1.8)
    s.line(*at(0, 680), *at(0, 762), GREY, 1.4)
    n = float(mix(T[2], T[4]))
    slope = (float(T[2]) - float(T[4])) / (1 / 4 - 1 / 16)
    s.line(*at(1 / 16, float(T[4])), *at(1.04, n + slope * 1.04), BLUE, 2.5)
    s.line(*at(1 / 16, float(T[4])), *at(0, n), BLUE, 2.5, '6 5')
    for k, name, dx, dy in ((1, t['planks'][0], 0, 34), (2, t['planks'][1], 14, 22), (4, t['planks'][2], 14, 22)):
        px, py = at(1 / k**2, float(T[k]))
        s.dot(px, py, ORANGE, 7)
        s.text(px + dx, py + dy, f'{name}: {num(float(T[k]), 0 if k == 1 else 2)}', at='middle' if k == 1 else 'start', size=15)
        s.line(px, 296, px, 304, INK, 1.5)
        s.text(px, 324, ['1', '1/4', '1/16'][(1, 2, 4).index(k)], '#555', size=14)
    s.ring(*at(0, n), 8, 8, BLUE, 3)
    s.text(at(0, 0)[0], 324, 0, '#555', size=14)
    s.line(at(0, 0)[0] + 10, at(0, n)[1] - 9, 126, 176, GREY, 1.3)
    s.text(108, 146, num(n, 2), at='start', bold=True)
    s.text(108, 168, t['arrive'], at='start', size=15)
    s.text(360, 354, t['square'], size=15)
    return s


def weights(t, num):
    s = Sheet(700, 330)
    table = [((3, 6), (0, 6), (3, 6)), ((3, 12), (3, 6), (3, 12)), ((1, 6), (4, 6), (1, 6))]
    names = [('1/2', '0', '1/2'), ('1/4', '1/2', '1/4'), ('1/6', '4/6', '1/6')]
    for i, (row, words) in enumerate(zip(table, names, strict=True)):
        base = 70 + 108 * i
        s.text(24, base - 22, t['rows'][i], at='start', bold=True)
        s.line(200, base, 660, base, INK, 1.6)
        for j, ((p, q), word) in enumerate(zip(row, words, strict=True)):
            x, high = 270 + 160 * j, 96 * p / q
            if p:
                s.rect(x - 34, base - high, 68, high, BLUE if i == 2 else ORANGE, INK, 1.2, opacity=.55)
            s.text(x + 44 if p else x, base - 8, word, at='start' if p else 'middle', bold=True)
    for j, name in enumerate(t['nails']):
        s.text(270 + 160 * j, 312, name, size=15)
    return s


def triangle(t, num):
    s = Sheet(700, 384)
    w, h = 128, 52
    for j, name in enumerate(t['columns']):
        s.text(20 + j * 172 + w / 2, 28, name, bold=True, size=15)
    for k, row in enumerate(ROWS[:4]):
        for j, value in enumerate(row):
            x, y = 20 + j * 172, 46 + k * 84
            s.rect(x, y, w, h, SAND if j == 0 else '#fff', BLUE if (k, j) == (3, 3) else INK, 2.6 if (k, j) == (3, 3) else 1.4, r=8)
            s.text(x + w / 2, y + 22, num(float(value), 0 if value == 750 else 4), bold=True)
            wrong = float(value) - TRUE
            s.text(x + w / 2, y + 43, '+' + num(wrong, 1 if wrong > 1 else 2 if wrong > .02 else 4), ORANGE, size=14)
            if j < len(row) and k < 3:
                s.arrow(x + w, y + h - 6, x + 170, y + 84 + 14, GREY, 1.5)
            if j < k:
                s.arrow(x + w, y + h - 16, x + 170, y + h - 16, INK, 1.8)
    return s


def bent(t, num):
    s = Sheet(700, 370)

    def at(x, y):
        return 100 + x * 1960, 306 - (y - 580) * 2.7
    s.text(20, 24, t['water'], at='start', size=15)
    for y in range(580, 681, 20):
        s.line(*at(0, y), *at(.27, y), PALE, 1)
        s.text(90, at(0, y)[1] + 5, y, '#555', at='end', size=14)
    s.line(*at(0, 580), *at(.28, 580), INK, 1.8)
    s.line(*at(0, 580), *at(0, 682), GREY, 1.4)
    n = mix(STEEP[2], STEEP[4])
    s.line(*at(1 / 16, STEEP[4]), *at(.265, STEEP[2] - (STEEP[4] - STEEP[2]) / (3 / 16) * .015), BLUE, 2.5)
    s.line(*at(1 / 16, STEEP[4]), *at(0, n), BLUE, 2.5, '6 5')
    for k, name in ((2, '1/4'), (4, '1/16'), (8, '1/64')):
        s.dot(*at(1 / k**2, STEEP[k]), ORANGE, 7)
        s.line(at(1 / k**2, 0)[0], 302, at(1 / k**2, 0)[0], 310, INK, 1.5)
        s.text(at(1 / k**2, 0)[0], 330, name, '#555', size=14)
    s.text(100, 330, 0, '#555', size=14)
    s.ring(*at(0, n), 8, 8, BLUE, 3)
    s.dot(*at(0, STEEP_TRUE), INK, 7)
    s.text(118, at(0, STEEP_TRUE)[1] - 10, f"{t['true']}: {num(STEEP_TRUE, 1)}", at='start', bold=True, size=15)
    s.line(107, at(0, n)[1] + 6, 126, 164, GREY, 1.3)
    s.text(112, 182, f"{num(n, 1)}, {t['miss']}", at='start', bold=True, size=15)
    s.text(at(.16, 0)[0], at(0, 640)[1], t['line'], BLUE, at='start', size=15)
    s.text(at(.25, 0)[0] - 14, at(0, STEEP[2])[1] + 20, f"{t['planks'][1]}: {num(STEEP[2], 1)}", at='end', size=15)
    s.text(at(1 / 16, 0)[0] + 14, at(0, STEEP[4])[1] - 8, f"{t['planks'][2]}: {num(STEEP[4], 1)}", at='start', size=15)
    s.text(at(1 / 64, 0)[0] + 14, at(0, STEEP[8])[1] + 4, f"{t['planks'][3]}: {num(STEEP[8], 1)}", at='start', size=15)
    s.text(370, 356, t['square'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 300)
    spots = ((8, 24, 190), (254, 24, 196), (500, 24, 192), (500, 206, 192), (254, 116, 196), (8, 206, 190))
    for i, ((title, line), (x, y, w)) in enumerate(zip(t['road'], spots, strict=True)):
        s.rect(x, y, w, 68, SAND if i == 0 else '#fff', ORANGE if i == 4 else INK, 2.2 if i == 4 else 1.5, r=9)
        s.text(x + w / 2, y + 29, title, bold=True, size=15)
        s.text(x + w / 2, y + 51, line, size=14)
    s.arrow(198, 58, 250, 58, INK, 2)
    s.arrow(450, 58, 496, 58, INK, 2)
    s.arrow(596, 92, 596, 202, INK, 2)
    s.arrow(352, 92, 352, 112, ORANGE, 2.2)
    s.arrow(500, 240, 202, 240, INK, 2)
    s.arrow(103, 206, 103, 96, INK, 2)
    return s


PICTURES = [peace, errors, straight, weights, triangle, bent, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
