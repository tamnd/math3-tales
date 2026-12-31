"""The six pictures of N1 16.7: the payments, the string, the area, the sums with their rest, the errors and the map."""
from math import cos, log10, pi, sin, tan

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ERRORS, FIRST

TEXT = {
    'en': dict(
        pay='payments', coins='coins', post='post', drain='drain', soap='soap', height='height on the post, in metres', time='minutes per metre', area='area: π/4', t='t', value='value', terms='terms from each sum', error='error',
        ways=('one metre at once', '1/2 and 1/3', '1/5 and 1/239'),
        boxes=dict(string=('The string', 'height tan x'), speed=('Its speed', 'tan′ = 1 + tan²'), area=('Time is an area', 'π/4 under 1/(1 + t²)'), rest=('A sum with a rest', '1 − t² + t⁴ − rest'), slow=('The slow sum', '1 − 1/3 + 1/5 − ...'),
                   add=('Two times', 'rule for tan(x + y)'), fast=('Fast sums', '1/5 and 1/239')),
        titles=['Thirty points in zigzag around the line at 3.1416. They start at 4 and 2.67 and come nearer to the line slowly',
                'A circle with the soap on it and a string from the centre through the soap to an upright post at the distance 1. The mark stands at the height tan x',
                'The curve 1 over 1 plus t squared from 0 to 1.5. It falls from 1 to a half at t = 1, and the area up to there is shaded',
                'The curve from 0 to 1 and three sums: 1 is above it, 1 minus t squared below it, 1 minus t squared plus t to the fourth above it',
                'Three falling lines for one to six terms. The first stays above a tenth, the second falls to a hundred thousandth, the third below a hundred millionth',
                'A map: the string and its speed give an area. The area gives a sum with a rest and the slow sum. The rule for two times leads from the string to the fast sums, which need the sum with a rest too']),
    'vi': dict(
        pay='số lần trả', coins='đồng xu', post='cọc', drain='lỗ thoát nước', soap='xà phòng', height='độ cao trên cọc, tính bằng mét', time='phút cho mỗi mét', area='diện tích: π/4', t='t', value='giá trị', terms='số hạng của mỗi tổng', error='sai số',
        ways=('cả mét một lúc', '1/2 và 1/3', '1/5 và 1/239'),
        boxes=dict(string=('Sợi dây', 'độ cao tan x'), speed=('Tốc độ', 'tan′ = 1 + tan²'), area=('Thời gian là diện tích', 'π/4 dưới 1/(1 + t²)'), rest=('Tổng kèm phần dư', '1 − t² + t⁴ − phần dư'), slow=('Tổng chậm', '1 − 1/3 + 1/5 − ...'),
                   add=('Hai khoảng thời gian', 'quy tắc cho tan(x + y)'), fast=('Các tổng nhanh', '1/5 và 1/239')),
        titles=['Ba mươi điểm ngoằn ngoèo quanh đường 3,1416. Bắt đầu ở 4 và 2,67 rồi chậm chạp sát lại đường ấy',
                'Đường tròn có bánh xà phòng, một sợi dây từ tâm qua xà phòng đến cái cọc dựng đứng ở khoảng cách 1. Vết dây trên cọc cao tan x',
                'Đường cong 1 chia 1 cộng t bình phương từ 0 đến 1,5. Đường này giảm từ 1 xuống một nửa tại t = 1, diện tích đến đó được tô màu',
                'Đường cong từ 0 đến 1 và ba tổng: 1 nằm trên, 1 trừ t bình phương nằm dưới, 1 trừ t bình phương cộng t mũ bốn nằm trên',
                'Ba đường đi xuống theo số hạng từ một đến sáu. Đường thứ nhất ở trên một phần mười, đường thứ hai xuống một phần trăm nghìn, đường thứ ba dưới một phần trăm triệu',
                'Sơ đồ: sợi dây và tốc độ cho một diện tích. Diện tích cho tổng kèm phần dư và tổng chậm. Quy tắc cho hai khoảng thời gian dẫn từ sợi dây đến các tổng nhanh, các tổng này cũng cần tổng kèm phần dư']),
}


def frame(s, box, xs, ys, xname, yname, num):
    """A graph in the box (left, top, width, height) with the marks xs and ys. It returns the function from values to places."""
    (x0, y0, w, h), a, b, c, d = box, xs[0], xs[-1], ys[0], ys[-1]

    def at(x, y):
        return x0 + (x - a) / (b - a) * w, y0 + h - (y - c) / (d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), GREY if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 9, at(a, v)[1] + 5, num(v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.text(x0 + w, y0 + h + 42, xname, at='end', size=15)
    s.text(x0 - 24, y0 - 14, yname, at='start', size=15)
    return at


def chart(s, boxes, places, links, w=212, h=64):
    """The map of the steps. places: name to the middle of its box. links: pairs of names in one row or one column."""
    for name, (x, y) in places.items():
        s.rect(x - w / 2, y - h / 2, w, h, SAND, INK, r=9)
        s.text(x, y - 5, boxes[name][0], bold=True)
        s.text(x, y + 17, boxes[name][1], size=14)
    for a, b in links:
        (x1, y1), (x2, y2) = places[a], places[b]
        if y1 == y2:
            side = 1 if x2 > x1 else -1
            s.arrow(x1 + side * (w / 2 + 3), y1, x2 - side * (w / 2 + 3), y2, INK, 2)
        else:
            s.arrow(x1, y1 + h / 2 + 3, x2, y2 - h / 2 - 3, INK, 2)


def payments(t, num):
    s = Sheet(700, 380)
    at = frame(s, (60, 40, 560, 270), (0, 5, 10, 15, 20, 25, 30), (2.5, 3, 3.5, 4), t['pay'], t['coins'], num)
    s.line(*at(0, pi), *at(30, pi), INK, 2, '7 5')
    s.text(at(30, 0)[0] + 12, at(0, pi)[1] + 6, 'π', at='start', bold=True, size=20)
    s.curve([at(n, v) for n, v in enumerate(FIRST, 1)], GREY, 1.5)
    for n, v in enumerate(FIRST, 1):
        s.dot(*at(n, v), ORANGE if v > pi else BLUE, 5)
        if n in (1, 2, 3):
            s.text(at(n, v)[0] + 11, at(n, v)[1] + (14 if n == 2 else 1), num(v, 4 if n > 1 else None), at='start', bold=True)
    return s


def string(t, num):
    s = Sheet(700, 420)
    x0, y0, r, x = 190, 350, 230, .87
    s.line(x0 - 60, y0, x0 + 330, y0, PALE, 1.5)
    s.curve([(x0 + r * cos(k / 50), y0 - r * sin(k / 50)) for k in range(-8, 93)], GREY, 2)
    a, b = x0 + r * cos(x), y0 - r * sin(x)
    top = y0 - r * tan(x)
    s.line(x0 + r, y0 + 20, x0 + r, 30, INK, 6)
    s.line(x0, y0, x0 + r, top, ORANGE, 3.5)
    s.line(a, b, a, y0, BLUE, 3)
    s.line(x0, y0 + 2, a, y0 + 2, BLUE, 3)
    s.line(x0 + r + 26, y0, x0 + r + 26, top, BLUE, 3)
    s.dot(a, b, ORANGE, 11)
    s.dot(x0 + r, top, INK, 8)
    s.dot(x0, y0, INK, 6)
    s.text((x0 + a) / 2, y0 + 24, 'cos x', BLUE, bold=True)
    s.text(a - 10, (b + y0) / 2 + 20, 'sin x', BLUE, at='end', bold=True)
    s.text(x0 + r + 38, (top + y0) / 2, 'tan x', BLUE, at='start', bold=True, size=18)
    s.text(a - 28, b + 2, t['soap'], at='end')
    s.text(x0 + r + 14, 46, t['post'], at='start')
    s.text(x0 - 12, y0 - 10, t['drain'], at='end')
    s.size(x0, y0 + 44, x0 + r, y0 + 44)
    s.text(x0 + r / 2 + 40, y0 + 64, '1', bold=True)
    return s


def area(t, num):
    s = Sheet(700, 380)
    at = frame(s, (60, 40, 580, 270), (0, .25, .5, .75, 1, 1.25, 1.5), (0, .25, .5, .75, 1), t['height'], t['time'], num)
    curve = [at(k / 40, 1 / (1 + (k / 40)**2)) for k in range(61)]
    s.poly([at(0, 0), *curve[:41], at(1, 0)], BLUE, opacity=.22)
    s.curve(curve, BLUE, 3.5)
    s.line(*at(1, 0), *at(1, .5), INK, 2)
    s.dot(*at(1, .5), INK, 6)
    s.text(at(1, 0)[0] + 12, at(0, .5)[1] - 8, num(.5), at='start', bold=True)
    s.text(at(.5, 0)[0], at(0, .4)[1], t['area'], bold=True, size=19)
    s.text(at(.5, 0)[0], at(0, .4)[1] + 26, num(pi / 4, 4))
    return s


def sums(t, num):
    s = Sheet(700, 400)
    at = frame(s, (60, 40, 480, 290), (0, .25, .5, .75, 1), (0, .25, .5, .75, 1), t['t'], t['value'], num)
    for last, dash, words in ((0, '3 5', '1'), (1, '6 5', '1 − t²'), (2, '10 5', '1 − t² + t⁴')):
        s.add(f'<g stroke-dasharray="{dash}">')
        s.curve([at(k / 50, sum((-1)**j * (k / 50)**(2 * j) for j in range(last + 1))) for k in range(51)], ORANGE, 2.5)
        s.add('</g>')
        s.text(at(1, 0)[0] + 12, at(0, 1 if last != 1 else 0)[1] + (0, 5, 20)[last], words, at='start', size=15)
    s.curve([at(k / 50, 1 / (1 + (k / 50)**2)) for k in range(51)], BLUE, 4)
    s.text(at(1, 0)[0] + 12, at(0, .5)[1] + 6, '1/(1 + t²)', BLUE, at='start', bold=True)
    return s


def errors(t, num):
    s = Sheet(700, 400)
    left, top, w, h = 110, 40, 400, 290

    def at(n, e):
        return left + (n - 1) / 5 * w, top - log10(e) / 9 * h
    for k, words in ((0, num(1)), (2, num(.01)), (4, num(.0001, 4)), (6, num(.000001, 6)), (8, num(.00000001, 8))):
        y = top + k / 9 * h
        s.line(left, y, left + w, y, PALE, 1)
        s.text(left - 9, y + 5, words, '#666', at='end', size=14)
    for n in range(1, 7):
        s.text(at(n, 1)[0], top + h + 24, str(n), '#666', size=14)
    s.line(left, top + h, left + w, top + h, GREY, 1.5)
    for values, colour, words in zip(ERRORS.values(), (ORANGE, INK, BLUE), t['ways'], strict=True):
        s.curve([at(n, v) for n, v in enumerate(values, 1)], colour, 2.5)
        for n, v in enumerate(values, 1):
            s.dot(*at(n, v), colour, 5)
        s.text(left + w + 14, at(6, values[-1])[1] + 5, words, colour, at='start', bold=True, size=15)
    s.text(left + w, top + h + 48, t['terms'], at='end', size=15)
    s.text(left - 24, top - 16, t['error'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 300)
    left, mid, right = 116, 350, 584
    chart(s, t['boxes'], dict(string=(left, 46), speed=(mid, 46), area=(right, 46), add=(left, 254), rest=(right, 150), slow=(right, 254), fast=(mid, 254)), [('string', 'speed'), ('speed', 'area'), ('area', 'rest'), ('rest', 'slow'), ('string', 'add'), ('add', 'fast')])
    s.arrow(right - 109, 166, mid + 50, 217, INK, 2)
    return s


PICTURES = [payments, string, area, sums, errors, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
