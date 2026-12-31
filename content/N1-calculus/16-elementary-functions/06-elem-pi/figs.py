"""The six pictures of N1 16.6: the trapped zero, the quarter turns, two rounds, minute 10, the speed and the map."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HIGH, LOW, REST, Z, upto

TEXT = {
    'en': dict(
        x='minutes', y='metres', high='with pipe 4', low='with pipe 2', c='cos x', s='sin x', minute='minute', rest='rest', **{'and': 'and'}, turns='6 quarter turns', start='start',
        boxes=dict(zero=('The first zero', 'cos is 0 once'), pi=('The number π', 'twice this zero'), turn=('A quarter turn', '(a, b) → (−b, a)'), period=('The period', '2π, and none smaller'), small=('Small numbers', 'sin 10 = −sin 0.5752'),
                   arc=('The arc', 'on trust until N2')),
        titles=['The cosine from 0 to 2 lies between two short sums. Their zeros are at 1.4142 and 1.5925, the zero of the cosine is marked between them at 1.5708',
                'A circle in four quarters. The soap is right at 0, up at half of pi, left at pi and down at three halves of pi. Four equal arrows run along the quarters',
                'The waves of sine and cosine from 0 to 4 pi, with marks at the multiples of half of pi',
                'A circle with one and a half rounds drawn as a spiral, then a short rest of 0.5752 that ends below the line on the left',
                'The soap at one place of the circle. An arrow of length 1 along the circle is made of a part to the left and a part upwards',
                'A map: the first zero gives the number pi, and with the rule for adding the quarter turn. From there one road goes to the period and small numbers, a dashed one to the length of the arc']),
    'vi': dict(
        x='phút', y='mét', high='đến ống 4', low='đến ống 2', c='cos x', s='sin x', minute='phút', rest='còn lại', **{'and': 'và'}, turns='6 phần tư vòng', start='xuất phát',
        boxes=dict(zero=('Nghiệm đầu tiên', 'cos bằng 0 một lần'), pi=('Số π', 'gấp đôi nghiệm ấy'), turn=('Một phần tư vòng', '(a; b) → (−b; a)'), period=('Chu kì', '2π, không nhỏ hơn'), small=('Đưa về số nhỏ', 'sin 10 = −sin 0,5752'),
                   arc=('Độ dài cung', 'tạm tin đến N2')),
        titles=['Cosin từ 0 đến 2 nằm giữa hai tổng ngắn. Hai tổng ấy bằng 0 tại 1,4142 và 1,5925, nghiệm thật 1,5708 được đánh dấu ở giữa',
                'Đường tròn chia bốn phần tư. Xà phòng ở bên phải lúc 0, trên cùng lúc nửa pi, bên trái lúc pi, dưới cùng lúc ba phần hai pi. Bốn mũi tên bằng nhau chạy dọc bốn phần tư',
                'Hai làn sóng sin và cosin từ 0 đến 4 pi, có vạch ở các bội của nửa pi',
                'Đường tròn với một vòng rưỡi vẽ thành đường xoắn, rồi một đoạn ngắn 0,5752 dừng ở bên trái, dưới đường ngang',
                'Xà phòng ở một chỗ trên đường tròn. Mũi tên dài 1 dọc theo đường tròn ghép từ một phần sang trái và một phần lên trên',
                'Sơ đồ: nghiệm đầu tiên cho số pi, và cùng với công thức cộng cho phần tư vòng. Từ đó một đường dẫn đến chu kì và số nhỏ, một đường đứt nét dẫn đến độ dài cung']),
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


def trapped(t, num):
    s = Sheet(700, 400)
    at = frame(s, (60, 40, 500, 290), (0, .5, 1, 1.5, 2), (-1, -.5, 0, .5, 1), t['x'], t['y'], num)
    for last, dash in ((4, '9 5'), (2, '3 5')):
        s.add(f'<g stroke-dasharray="{dash}">')
        s.curve([at(k / 50, upto(k / 50, last)) for k in range(101)], ORANGE, 2.5)
        s.add('</g>')
    s.curve([at(k / 50, cos(k / 50)) for k in range(101)], BLUE, 4)
    s.text(at(2, 0)[0] + 10, at(0, -.31)[1], t['high'], at='start', size=15)
    s.text(at(2, 0)[0] + 10, at(0, -.44)[1] + 4, t['c'], BLUE, at='start', bold=True)
    s.text(at(2, 0)[0] + 10, at(0, -1)[1] + 2, t['low'], at='start', size=15)
    s.dot(*at(LOW, 0), ORANGE, 4)
    s.dot(*at(Z, 0), INK, 4)
    s.dot(*at(HIGH, 0), ORANGE, 4)
    s.line(at(Z, 0)[0] + 1, at(0, 0)[1] - 6, at(1.66, 0)[0], at(0, .38)[1], INK, 1.3)
    s.text(at(1.63, 0)[0], at(0, .42)[1], num(Z, 4), at='start', bold=True)
    s.text(at(LOW, 0)[0] - 8, at(0, 0)[1] + 24, num(LOW, 4), at='end', bold=True)
    s.text(at(HIGH, 0)[0] + 10, at(0, 0)[1] - 12, num(HIGH, 4), at='start', bold=True)
    return s


def quarters(t, num):
    s = Sheet(700, 420)
    x0, y0, r = 350, 210, 135
    s.line(x0 - 170, y0, x0 + 170, y0, PALE, 1.5)
    s.line(x0, y0 - 170, x0, y0 + 170, PALE, 1.5)
    for q in range(4):
        spots = [(x0 + r * cos(a), y0 - r * sin(a)) for a in ((q + .06 + .84 * k / 30) * Z for k in range(31))]
        s.curve(spots, BLUE if q == 0 else GREY, 5 if q == 0 else 3)
        s.arrow(*spots[-1], x0 + r * cos((q + .955) * Z), y0 - r * sin((q + .955) * Z), BLUE if q == 0 else GREY, 3)
    names = (('0', '2π'), ('π/2', num(Z, 3)), ('π', num(pi, 3)), ('3π/2', num(3 * Z, 3)))
    for q, (name, value) in enumerate(names):
        x, y = x0 + r * cos(q * Z), y0 - r * sin(q * Z)
        s.dot(x, y, ORANGE, 9)
        dx, dy, at = ((20, 0, 'start'), (0, -34, 'middle'), (-20, 0, 'end'), (0, 32, 'middle'))[q]
        words = f'{name} = {value}' if q else f"0 {t['and']} 2π = {num(2 * pi, 3)}"
        s.text(x + dx, y + dy + 6, words, at=at, bold=True)
    s.dot(x0, y0, INK, 5)
    return s


def rounds(t, num):
    s = Sheet(700, 345)
    left, unit, middle, high = 50, 46, 160, 100
    for v in (-1, 0, 1):
        s.line(left, middle - high * v, left + unit * 4 * pi, middle - high * v, GREY if v == 0 else PALE, 1.5)
        s.text(left - 9, middle - high * v + 5, num(v), '#666', at='end', size=14)
    for k, name in enumerate(('0', 'π/2', 'π', '3π/2', '2π', '5π/2', '3π', '7π/2', '4π')):
        x = left + unit * k * Z
        s.line(x, middle - high, x, middle + high, PALE, 1.2, '4 5')
        s.text(x, middle + high + 26, name, size=15, bold=k % 4 == 0)
    s.curve([(left + unit * k / 20, middle - high * cos(k / 20)) for k in range(252)], BLUE, 3.5)
    s.curve([(left + unit * k / 20, middle - high * sin(k / 20)) for k in range(252)], ORANGE, 3.5)
    s.text(left + unit * 4 * pi + 10, middle - high + 6, t['c'], BLUE, at='start', bold=True)
    s.text(left + unit * 4 * pi + 10, middle + 6, t['s'], ORANGE, at='start', bold=True)
    s.size(left, middle + high + 48, left + unit * 2 * pi, middle + high + 48)
    s.text(left + unit * pi, middle + high + 66, f'2π = {num(2 * pi, 3)}', size=15)
    return s


def unrolled(t, num):
    s = Sheet(700, 400)
    x0, y0, r = 250, 200, 150

    def spot(a, k=1.0):
        return x0 + r * k * cos(a), y0 - r * k * sin(a)
    s.line(x0 - 175, y0, x0 + 175, y0, PALE, 1.5)
    s.ring(x0, y0, r, r, PALE, 1.5, None)
    s.curve([spot(3 * pi * k / 200, .5 + .5 * k / 200) for k in range(201)], GREY, 3)
    s.curve([spot(3 * pi + REST * k / 20) for k in range(21)], ORANGE, 6)
    p = spot(10)
    s.line(*p, p[0], y0, BLUE, 3)
    s.dot(*spot(3 * pi), INK, 6)
    s.dot(*p, ORANGE, 9)
    s.dot(*spot(0, .5), GREY, 6)
    s.dot(x0, y0, INK, 4)
    s.text(p[0] - 14, p[1] + 24, f"{t['minute']} 10", at='end', bold=True)
    s.text(x0 - r - 14, y0 - 8, num(6 * Z, 4), at='end', bold=True)
    s.rect(455, 142, 18, 18, GREY)
    s.text(484, 157, f"{t['turns']}: {num(6 * Z, 4)}", at='start')
    s.rect(455, 182, 18, 18, ORANGE)
    s.text(484, 197, f"{t['rest']}: {num(REST, 4)}", at='start')
    s.rect(455, 222, 18, 18, BLUE)
    s.text(484, 237, f'sin 10 = {num(sin(10), 3)}', at='start')
    return s


def speed(t, num):
    s = Sheet(700, 400)
    x0, y0, r, a = 330, 330, 210, .7
    x, y = x0 + r * cos(a), y0 - r * sin(a)
    s.curve([(x0 + r * cos(k / 60), y0 - r * sin(k / 60)) for k in range(-6, 142)], PALE, 3)
    s.line(x0 - 60, y0, x0 + 280, y0, PALE, 1.5)
    s.line(x0, y0, x, y, GREY, 2, '6 5')
    u, v = x - r * sin(a), y - r * cos(a)
    s.arrow(x, y, u, y, ORANGE, 3)
    s.arrow(u, y, u, v, BLUE, 3)
    s.arrow(x, y, u, v, INK, 3.5)
    s.dot(x, y, ORANGE, 10)
    s.dot(x0, y0, INK, 6)
    s.text((x + u) / 2, y + 24, '−sin x', ORANGE, bold=True)
    s.text(u - 12, (y + v) / 2 + 6, 'cos x', BLUE, at='end', bold=True)
    s.text((x + u) / 2 + 14, (y + v) / 2 - 8, '1', at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 300)
    left, mid, right = 116, 350, 584
    chart(s, t['boxes'], dict(zero=(left, 46), pi=(mid, 46), turn=(left, 150), period=(mid, 150), small=(right, 150), arc=(mid, 254)), [('zero', 'pi'), ('zero', 'turn'), ('turn', 'period'), ('period', 'small')])
    s.arrow(mid, 81, mid, 115, INK, 2)
    s.arrow(left + 109, 172, mid - 109, 238, INK, 2, '6 5')
    return s


PICTURES = [trapped, quarters, rounds, unrolled, speed, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
