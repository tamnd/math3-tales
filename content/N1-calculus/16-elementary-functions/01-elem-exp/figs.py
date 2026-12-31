"""The six pictures of N1 16.1, drawn from the pipes in sums.py."""
from math import exp

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FOUR, THREE, pipe, sums

TEXT = {
    'en': dict(
        x='minutes', y='litres', one='1 minute', up='flow', pipe='pipe', after='litres after 3 minutes', half='each at most half of the one before', tap='the tap', upto='pipes 0 to {}',
        two='pipes of minute 2', single='pipes of minute 1', strips=['pipe 0', 'pipe 1', 'pipe 2', 'pipe 3'], sum='minute 3:', total='total: 0.018', plus='pipes added so far',
        boxes=dict(law=('The law', 'flow equals content'), row=('The pipes', 'each pays for the last'), total=('A finite total', 'the pipes halve'), slope=('Its own slope', 'the same row again'),
                   add=('Rule for adding', 'minutes add, litres multiply'), never=('Never empty', 'exp x · exp(−x) = 1'), power=('The power eˣ', 'for each number x')),
        titles=['A rising curve through 1 at minute 0. Three straight lines touch it at minutes 0, 1 and 2, and each meets the time axis exactly one minute earlier',
                'Seven bars for pipes 0 to 6 after 3 minutes: 1, 3, 4.5, 4.5, 3.375, 2.025 and 1.013 litres',
                'The curve of the tap and three curves of sums with pipes 0 to 1, 0 to 3 and 0 to 6, which leave it one after the other',
                'A table with four rows and four columns of products. Slanted strips join the products whose pipe numbers have the same sum',
                'A zigzag of the sums at minute −4: 1, −3, 5, −5.67, 5, −3.53, 2.16 and so on, with smaller and smaller jumps',
                'A map: the law leads to the pipes. From the pipes one arrow goes down over the finite total to the slope, and one goes right to the rule for adding and from there to never empty and to the power']),
    'vi': dict(
        x='phút', y='lít', one='1 phút', up='lưu lượng', pipe='ống', after='số lít góp được sau 3 phút', half='ống sau nhiều nhất bằng nửa ống trước', tap='cái vòi', upto='ống 0 đến {}',
        two='các ống ở phút 2', single='các ống ở phút 1', strips=['ống 0', 'ống 1', 'ống 2', 'ống 3'], sum='phút 3:', total='tổng: 0,018', plus='số ống đã cộng',
        boxes=dict(law=('Luật của vòi', 'lưu lượng bằng số lít'), row=('Hàng ống', 'ống sau trả nợ ống trước'), total=('Tổng hữu hạn', 'ống sau không quá nửa'), slope=('Đạo hàm là chính mình', 'lại đúng hàng ống cũ'),
                   add=('Công thức cộng', 'cộng phút là nhân lít'), never=('Không bao giờ cạn', 'exp x · exp(−x) = 1'), power=('Lũy thừa eˣ', 'với mọi số thực x')),
        titles=['Đường cong đi lên, qua độ cao 1 ở phút 0. Ba đường thẳng chạm vào đường cong ở các phút 0, 1, 2, mỗi đường gặp trục thời gian sớm hơn đúng một phút',
                'Bảy cột cho các ống từ 0 đến 6 sau 3 phút: 1; 3; 4,5; 4,5; 3,375; 2,025 và 1,013 lít',
                'Đường cong của vòi và ba đường của các tổng với các ống từ 0 đến 1, từ 0 đến 3, từ 0 đến 6, lần lượt rời khỏi đường cong',
                'Bảng tích bốn hàng bốn cột. Những dải chéo nối các tích có tổng hai số ống bằng nhau',
                'Đường gấp khúc của các tổng ở phút −4: 1; −3; 5; −5,67; 5; −3,53; 2,16, các bước nhảy nhỏ dần',
                'Sơ đồ: luật của vòi dẫn đến hàng ống. Từ hàng ống, một mũi tên đi xuống qua tổng hữu hạn đến đạo hàm, một mũi tên sang phải đến công thức cộng, rồi đến bồn không bao giờ cạn và lũy thừa']),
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


def content(t, num):
    s = Sheet(700, 400)
    at = frame(s, (70, 40, 560, 300), (-2, -1, 0, 1, 2, 3), (0, 5, 10, 15, 20), t['x'], t['y'], num)
    s.curve([at(-2 + k / 40, exp(-2 + k / 40)) for k in range(200)], BLUE, 3.5)
    for x in (0, 1, 2):
        s.line(*at(x - 1, 0), *at(x + .45, 1.45 * exp(x)), ORANGE, 2)
        s.line(*at(x, 0), *at(x, exp(x)), INK, 1.5, '4 5')
        s.dot(*at(x, exp(x)), INK, 6)
        s.text(at(x, 0)[0] - 10, at(0, exp(x))[1] - 9, num(exp(x)), at='end', bold=True)
    a, b = at(1, 0), at(2, 0)
    s.size(a[0], a[1] + 34, b[0], b[1] + 34)
    s.text((a[0] + b[0]) / 2, a[1] + 52, t['one'], size=15)
    return s


def pipes(t, num):
    s = Sheet(700, 320)
    s.text(30, 28, t['after'], at='start', bold=True)
    for n, v in enumerate(THREE):
        x, high = 60 + 88 * n, v * 44
        s.rect(x, 260 - high, 52, high, ORANGE if n >= 6 else BLUE, r=3)
        s.text(x + 26, 260 - high - 10, num(v + 1e-9, 3 if n > 3 else None), size=15)
        s.text(x + 26, 282, f"{t['pipe']} {n}", size=15)
    s.line(40, 260, 660, 260, GREY, 1.5)
    s.text(662, 58, t['half'], at='end', size=15)
    s.line(588, 72, 660, 72, ORANGE, 2)
    s.arrow(614, 72, 614, 186, ORANGE, 2)
    return s


def opening(t, num):
    s = Sheet(700, 400)
    at = frame(s, (70, 40, 480, 300), (0, 1, 2, 3), (0, 5, 10, 15, 20), t['x'], t['y'], num)
    s.curve([at(k / 40, exp(k / 40)) for k in range(120)], BLUE, 4)
    s.text(at(3, 0)[0] + 10, at(0, exp(2.98))[1] - 12, t['tap'], at='start', bold=True)
    for last, dash in ((6, '9 5'), (3, '6 5'), (1, '3 5')):
        ends = float(sums(3, last)[-1])
        s.add(f'<g stroke-dasharray="{dash}">')
        s.curve([at(k / 40, sum(float(pipe(n, k / 40)) for n in range(last + 1))) for k in range(121)], ORANGE, 2.5)
        s.add('</g>')
        s.text(at(3, 0)[0] + 10, at(0, ends)[1] + (9 if last == 6 else 5), t['upto'].format(last), at='start', size=15)
    return s


def products(t, num):
    s = Sheet(700, 372)
    x0, y0, w, h = 150, 78, 82, 56
    s.text(x0 + 2 * w, 24, t['two'], bold=True)
    s.text(22, 176, t['single'].split(' ', 2)[0] + ' ' + t['single'].split(' ', 2)[1], at='start', bold=True)
    s.text(22, 197, t['single'].split(' ', 2)[2], at='start', bold=True)
    for k in range(4):                                                           # the slanted strips, below the numbers
        a, b = (x0 + (k + .5) * w, y0 + .5 * h), (x0 + .5 * w, y0 + (k + .5) * h)
        s.line(*a, *b, ORANGE if k == 2 else BLUE, 34)
        s.body[-1] = s.body[-1].replace('/>', f' stroke-opacity="{.32 if k % 2 == 0 else .16}"/>')
    for i in range(4):
        s.text(x0 + (i + .5) * w, 52, num(float(pipe(i, 2)), 3 if i == 3 else None), GREY, size=15)
        s.text(x0 - 16, y0 + (i + .5) * h + 6, num(float(pipe(i, 1)), 3 if i == 3 else None), GREY, at='end', size=15)
        for j in range(4):
            v = float(pipe(i, 2) * pipe(j, 1))
            s.text(x0 + (i + .5) * w, y0 + (j + .5) * h + 6, num(v, None if v * 4 % 1 == 0 else 3), INK if i + j < 4 else GREY, bold=i + j == 2)
    s.text(516, y0 + 8, t['sum'], at='start', bold=True)
    for k in range(4):
        s.text(516, y0 + 42 + 34 * k, f"{t['strips'][k]}: {num(float(pipe(k, 3)))}", at='start', bold=k == 2)
    s.text(x0 + 2 * w, y0 + 4 * h + 34, '...', GREY, bold=True)
    return s


def before(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 34, 590, 280), tuple(range(1, 15)), (-6, -4, -2, 0, 2, 4, 6), t['plus'], t['y'], num)
    s.curve([at(k + 1, v) for k, v in enumerate(FOUR[:14])], GREY, 1.5)
    for k, v in enumerate(FOUR[:14]):
        s.dot(*at(k + 1, v), BLUE if v > 0 else ORANGE, 6)
        if k < 7:
            s.text(at(k + 1, 0)[0] + 12, at(0, v)[1] + (0 if v > -4 else -2), num(v), at='start', size=15)
    s.text(at(12, 0)[0], at(0, 1.2)[1], t['total'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 300)
    left, mid, right = 116, 350, 584
    chart(s, t['boxes'], dict(law=(left, 46), row=(mid, 46), add=(right, 46), total=(mid, 150), slope=(mid, 254), never=(right, 150), power=(right, 254)),
          [('law', 'row'), ('row', 'add'), ('row', 'total'), ('total', 'slope'), ('add', 'never'), ('never', 'power')])
    return s


PICTURES = [content, pipes, opening, products, before, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
