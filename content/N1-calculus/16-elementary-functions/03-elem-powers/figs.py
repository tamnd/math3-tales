"""The seven pictures of N1 16.3: the foam, the rows that close, the gear, the family of powers and the two ways for -8."""
from math import exp, log

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ABOVE, BASES, BELOW, FOAM, ROOT

TEXT = {
    'en': dict(
        x='hours after noon', y='buckets', early='too early', late='too late', h='h', hours='hours of foam', minutes='minutes of the first tap', start='slope 0.693', end='slope 1.386', way='1 bucket per hour',
        halfbase='1/2', ways=[('−8', 'the power 1/3'), ('the third root', '1/3'), ('−2', ''), ('first squared: 64', '1/3 = 2/6'), ('the sixth root', 'of 64'), ('2', '')],
        boxes=dict(old=('Old powers', 'fractions of an hour'), gap=('A gap at √2', 'two rows close on it'), gear=('The gear ln a', 'x hours, x·ln a minutes'), power=('aˣ = exp(x·ln a)', 'agrees with the old ones'),
                   rules=('The old rules', 'for all real exponents'), slope=('Slope ln a · aˣ', 'the gear is the speed'), logs=('Logarithm, base a', 'ln y divided by ln a')),
        titles=['Bars of foam: half a bucket at −1, 1 at 0, 2 at 1, 2.83 at 1.5, 4 at 2 and 8 at 3 hours, and the curve through their tops',
                'Four rows. In each row a bar goes from an amount that is too early to one that is too late: 2.639 to 2.828, 2.657 to 2.676, 2.6647 to 2.6666, 2.6651 to 2.6653',
                'Two scales, one above the other. 1 hour of foam stands over 0.693 minutes, root two over 0.980, 2 over 1.386 and 3 over 2.079',
                'Five curves through the height 1 at the time 0: the powers with the bases 10, e, 2, 1 and one half',
                'The curve of the foam from 1 bucket to 2 in one hour, below the straight line. The first slope is 0.693 and the last one 1.386',
                'From minus 8 two ways go out. Over the third root one comes to minus 2, over the square 64 and the sixth root one comes to 2',
                'A map: old powers, a gap at root two, the gear, the new definition, and from it three arrows to the rules, the slope and the logarithm']),
    'vi': dict(
        x='số giờ sau 12 giờ trưa', y='xô', early='bấm sớm', late='bấm muộn', h='giờ', hours='giờ của bọt', minutes='phút của vòi thứ nhất', start='đạo hàm 0,693', end='đạo hàm 1,386', way='mỗi giờ 1 xô',
        halfbase='1/2', ways=[('−8', 'mũ 1/3'), ('căn bậc ba', '1/3'), ('−2', ''), ('bình phương trước: 64', '1/3 = 2/6'), ('căn bậc sáu', 'của 64'), ('2', '')],
        boxes=dict(old=('Lũy thừa cũ', 'các phân số của giờ'), gap=('Chỗ trống ở √2', 'hai phía khép lại'), gear=('Bánh răng ln a', 'x giờ là x·ln a phút'), power=('aˣ = exp(x·ln a)', 'khớp với lũy thừa cũ'),
                   rules=('Các quy tắc cũ', 'với mọi số mũ thực'), slope=('Đạo hàm ln a · aˣ', 'bánh răng là tốc độ'), logs=('Logarit cơ số a', 'ln y chia cho ln a')),
        titles=['Các cột bọt: nửa xô ở −1, 1 xô ở 0, 2 xô ở 1, 2,83 xô ở 1,5, 4 xô ở 2 và 8 xô ở 3 giờ, cùng đường cong qua các đỉnh cột',
                'Bốn hàng. Mỗi hàng có một thanh đi từ lượng bọt lúc bấm sớm đến lượng bọt lúc bấm muộn: 2,639 đến 2,828; 2,657 đến 2,676; 2,6647 đến 2,6666; 2,6651 đến 2,6653',
                'Hai thang số đặt trên dưới. 1 giờ của bọt ứng với 0,693 phút, căn hai ứng với 0,980, 2 ứng với 1,386 và 3 ứng với 2,079',
                'Năm đường cong cùng qua độ cao 1 tại thời điểm 0: lũy thừa cơ số 10, e, 2, 1 và một phần hai',
                'Đường cong của bọt từ 1 xô đến 2 xô trong một giờ, nằm dưới đoạn thẳng. Đạo hàm lúc đầu là 0,693, lúc cuối là 1,386',
                'Từ âm 8 có hai lối đi. Qua căn bậc ba thì đến âm 2, qua bình phương 64 rồi căn bậc sáu thì đến 2',
                'Sơ đồ: lũy thừa cũ, chỗ trống ở căn hai, bánh răng, định nghĩa mới, rồi ba mũi tên đến các quy tắc, đạo hàm và logarit']),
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


def foam(t, num):
    s = Sheet(700, 400)
    at = frame(s, (70, 40, 560, 300), (-1.5, -1, -.5, 0, .5, 1, 1.5, 2, 2.5, 3, 3.5), (0, 2, 4, 6, 8), t['x'], t['y'], num)
    for x in (-1, 0, 1, 1.5, 2, 3):
        (a, b), floor = at(x, 2**x), at(x, 0)[1]
        s.rect(a - 15, b, 30, floor - b, ORANGE if x == 1.5 else BLUE, INK, 1, opacity=.4)
        s.text(a - 5, b - 12, num(2**x, 2 if x == 1.5 else None), at='end', bold=True)
    s.curve([at(-1.5 + k / 40, 2**(-1.5 + k / 40)) for k in range(181)], INK, 2.5)
    return s


def rows(t, num):
    s = Sheet(700, 330)
    a, b, left, right = 2.63, 2.835, 60, 660

    def place(v):
        return left + (v - a) / (b - a) * (right - left)
    s.line(place(FOAM), 34, place(FOAM), 272, ORANGE, 2.5)
    for k, (lo, hi) in enumerate(zip(BELOW, ABOVE, strict=True)):
        y = 66 + 56 * k
        p, q = place(2**lo), place(2**hi)
        s.rect((p + q) / 2 - max(q - p, 5) / 2, y - 12, max(q - p, 5), 24, BLUE, INK, 1, opacity=.4 if k < 2 else 1)
        words = f"{num(lo, len(str(lo)) - 2)} {t['h']} | {num(hi, len(str(hi)) - 2)} {t['h']}"
        s.text(max(q + 14, place(2.68)), y + 6, words, at='start', bold=True) if k else s.text((p + q) / 2, y + 30, words, bold=True)
    s.text(place(FOAM) + 8, 26, num(FOAM, 4), at='start', bold=True)
    s.line(left, 272, right, 272, GREY, 1.5)
    for v in (2.65, 2.7, 2.75, 2.8):
        s.line(place(v), 272, place(v), 278, GREY, 1.2)
        s.text(place(v), 296, num(v), '#666', size=14)
    s.text(right, 318, t['y'], at='end', size=15)
    s.text(left, 318, f"{t['early']} | {t['late']}", at='start', size=15)
    return s


def gear(t, num):
    s = Sheet(700, 250)
    left, unit, up, down = 60, 190, 88, 172
    s.text(left, 34, t['hours'], at='start', bold=True)
    s.text(left, 234, t['minutes'], at='start', bold=True)
    s.line(left, up, left + 3.1 * unit, up, INK, 2)
    s.line(left, down, left + 3.1 * unit, down, INK, 2)
    for x, words in ((0, '0'), (1, '1'), (ROOT, '√2'), (2, '2'), (3, '3')):
        colour = ORANGE if x == ROOT else GREY
        s.line(left + x * unit, up - 6, left + x * unit, down + 6, colour, 3 if x == ROOT else 1.5, None if x == ROOT else '4 5')
        s.text(left + x * unit, up - 14, words, bold=x == ROOT)
        s.text(left + x * unit, down + 26, num(x * log(2), 3) if x else '0', bold=x == ROOT)
    return s


def family(t, num):
    s = Sheet(700, 420)
    at = frame(s, (70, 40, 500, 320), (-2, -1, 0, 1, 2), (0, 1, 2, 3, 4), t['x'], t['y'], num)
    for a, colour, dash in zip(BASES, (BLUE, ORANGE, INK, GREY, BLUE), (None, '8 5', None, None, '4 5'), strict=True):
        last = min(2, log(4) / log(a)) if a > 1 else 2
        points = [at(-2 + (last + 2) * k / 120, exp((-2 + (last + 2) * k / 120) * log(a))) for k in range(121)]
        if dash:
            s.add(f'<g stroke-dasharray="{dash}">')
        s.curve(points, colour, 3)
        if dash:
            s.add('</g>')
        words = {2: '2', 10: '10', 1: '1', .5: t['halfbase']}.get(a, 'e')
        x, y = points[-1]
        s.text(x + (12 if a <= 2 else 0), y + (6 if a <= 2 else -10), words, at='start' if a <= 2 else 'middle', bold=True)
    s.dot(*at(0, 1), INK, 6)
    return s


def hour(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 40, 560, 270), (0, .25, .5, .75, 1), (.75, 1, 1.25, 1.5, 1.75, 2), t['x'], t['y'], num)
    s.line(*at(0, 1), *at(1, 2), GREY, 2, '6 5')
    s.text(at(.42, 0)[0], at(0, 1.52)[1], t['way'], at='end', size=15)
    s.curve([at(k / 60, 2**(k / 60)) for k in range(61)], BLUE, 4)
    g = log(2)
    s.line(*at(0, 1), *at(.45, 1 + .45 * g), ORANGE, 2.5)
    s.line(*at(.62, 2 - .38 * 2 * g), *at(1, 2), ORANGE, 2.5)
    s.text(at(.42, 0)[0], at(0, 1.2)[1], t['start'], at='start', bold=True)
    s.text(at(.72, 0)[0], at(0, 1.5)[1], t['end'], at='start', bold=True)
    s.dot(*at(0, 1), INK, 6)
    s.dot(*at(1, 2), INK, 6)
    return s


def ways(t, num):
    s = Sheet(700, 260)
    spots = [(84, 130, 130), (300, 62, 216), (590, 62, 90), (300, 198, 216), (474, 198, 0), (590, 198, 90)]
    for (x, y, w), (a, b) in zip(spots, t['ways'], strict=True):
        if w:
            s.rect(x - w / 2, y - 32, w, 64, SAND, INK, r=9)
            s.text(x, y + (-5 if b else 7), a, bold=True, size=16 if len(a) > 3 else 22)
            s.text(x, y + 17, b, size=14)
    s.arrow(152, 112, 188, 78, INK, 2)
    s.arrow(152, 148, 188, 182, INK, 2)
    s.arrow(411, 62, 541, 62, INK, 2)
    s.arrow(411, 198, 541, 198, INK, 2)
    s.text(474, 186, t['ways'][4][0], size=15)
    s.text(590, 138, '≠', ORANGE, size=30, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 300)
    left, mid, right = 116, 350, 584
    chart(s, t['boxes'], dict(old=(left, 46), gap=(left, 150), gear=(left, 254), power=(mid, 150), rules=(right, 46), slope=(right, 150), logs=(right, 254)), [('old', 'gap'), ('gap', 'gear'), ('power', 'slope')])
    s.arrow(left + 109, 236, mid - 109, 176, INK, 2)
    s.arrow(mid + 109, 130, right - 109, 66, INK, 2)
    s.arrow(mid + 109, 170, right - 109, 234, INK, 2)
    return s


PICTURES = [foam, rows, gear, family, hour, ways, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
