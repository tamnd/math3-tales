"""The four pictures of the workshop of N1 Chapter 16: the pipes, the paper strips, the necklace and the tea."""
from math import cosh, exp, log

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import pipes

TEXT = {
    'en': dict(
        pipe='number of the pipe', unit='metres', upper='upper strip', lower='lower strip', middle='centimetres from the middle', high='centimetres above the lowest point', neck='necklace', para='parabola', minute='minutes', degrees='degrees', room='room',
        titles=['Bars for the pipes 0, 2, 4 and so on to 16. They go up and down in turn, up to 26 and down to 21.7, and become very small at the end',
                'Two strips with the marks 1 to 10, the lower one pushed to the right so that its 1 stands under the 2',
                'A necklace between two nails and a dashed parabola above it. A ring marks the two heights at 5 centimetres',
                'Three points at 90, 86.6 and 83.3 degrees, a dashed line for the room at 20 degrees, and a question mark on the right']),
    'vi': dict(
        pipe='số thứ tự của ống', unit='mét', upper='dải trên', lower='dải dưới', middle='cách điểm giữa, tính bằng xentimét', high='xentimét, tính từ điểm thấp nhất', neck='dây chuyền', para='parabol', minute='phút', degrees='độ', room='căn phòng',
        titles=['Các cột của ống 0, 2, 4 và cứ thế đến 16. Chúng lên xuống luân phiên, lên đến 26 và xuống đến 21,7, về cuối thì rất nhỏ',
                'Hai dải giấy có các vạch từ 1 đến 10, dải dưới được đẩy sang phải để số 1 nằm dưới số 2',
                'Sợi dây chuyền giữa hai cái đinh và parabol nét đứt ở phía trên. Một vòng tròn đánh dấu hai độ cao ở 5 xentimét',
                'Ba điểm ở 90; 86,6 và 83,3 độ, một đường nét đứt cho căn phòng ở 20 độ, và một dấu hỏi ở bên phải']),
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


def bars(t, num):
    s = Sheet(700, 380)
    at = frame(s, (70, 40, 580, 270), (-1, 0, 2, 4, 6, 8, 10, 12, 14, 16, 17), (-30, -20, -10, 0, 10, 20, 30), '', t['unit'], lambda v: '' if v in (-1, 17) else num(v))
    for k, v in pipes(3, 5, 16):
        x, y = at(k, max(v, 0))
        tall = max(2, abs(at(0, 0)[1] - at(0, v)[1]))
        s.rect(x - 16, at(0, 0)[1] - tall if v > 0 else y, 32, tall, BLUE if v > 0 else ORANGE, 'none')
        up = v > 0
        s.text(x, at(0, v)[1] + (-8 if up else 20), num(v, 2 if abs(v) < 1 else 1), size=14, bold=True)
    s.text(650, 354, t['pipe'], at='end', size=15)
    return s


def strips(t, num):
    s = Sheet(700, 230)
    unit = 18.6

    def strip(x, y, words, up):
        s.rect(x - 12, y, 23.026 * unit + 24, 62, SAND, INK, 2, r=4)
        edge = y + 62 if up else y
        for n in range(1, 11):
            place = x + 10 * log(n) * unit
            s.line(place, edge, place, edge + (-20 if up else 20), INK, 2)
            s.text(place, y + (32 if up else 40), str(n), ORANGE if (up and n in (6, 8)) or (not up and n in (3, 4)) else INK, bold=True, size=18)
        s.text(x + 6, y + (-10 if up else 82), words, '#555', at='start', size=15)
    shift = 10 * log(2) * unit
    strip(50, 44, t['upper'], True)
    strip(50 + shift, 108, t['lower'], False)
    for n in (1, 3, 4):
        place = 50 + shift + 10 * log(n) * unit
        s.line(place, 88, place, 126, ORANGE, 3.5)
    return s


def necklace(t, num):
    s = Sheet(700, 430)
    at = frame(s, (60, 40, 580, 320), (-10, -5, 0, 5, 10), (0, 5, 10, 15), t['middle'], t['high'], num)
    high = 5 * (cosh(2) - 1)
    s.add('<g stroke-dasharray="9 6">')
    s.curve([at(k / 10, high * (k / 100)**2) for k in range(-100, 101)], ORANGE, 3)
    s.add('</g>')
    s.curve([at(k / 10, 5 * (cosh(k / 50) - 1)) for k in range(-100, 101)], BLUE, 5)
    for x in (-10, 10):
        s.dot(*at(x, high), INK, 8)
    x, y = at(5, (high / 4 + 5 * (cosh(1) - 1)) / 2)
    s.ring(x, y, 20, 26, INK, 2)
    s.text(x + 34, y + 22, f'{t["neck"]}: {num(5 * (cosh(1) - 1), 1)}', BLUE, at='start', bold=True)
    s.text(x - 30, y - 24, f'{t["para"]}: {num(high / 4, 1)}', ORANGE, at='end', bold=True)
    return s


def tea(t, num):
    s = Sheet(700, 390)
    at = frame(s, (60, 40, 560, 280), (0, 2, 4, 6, 8, 10), (0, 20, 40, 60, 80, 100), t['minute'], t['degrees'], num)
    s.line(*at(0, 20), *at(10, 20), BLUE, 2.5, '8 5')
    s.text(at(10, 0)[0], at(0, 20)[1] - 10, t['room'], BLUE, at='end', bold=True)
    for k in range(3):
        v = 20 + 70 * exp(-k / 20)
        s.dot(*at(k, v), ORANGE, 7)
        s.text(at(k, 0)[0] + (12 if k == 0 else 0), at(0, v)[1] - 14, num(v, 1 if k else None), bold=True, size=15)
    s.text(*at(6, 52), '?', INK, bold=True, size=44)
    return s


PICTURES = [bars, strips, necklace, tea]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
