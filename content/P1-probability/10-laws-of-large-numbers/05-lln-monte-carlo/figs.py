"""The pictures of P1 10.5: rain on a pond, a dune measured by its heights, a net against drops, and a leaking gutter."""
import random
from math import floor, log10

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AREA, YARD, band, both_ways, drops, g, pond

GREEN = '#4f7d5a'
WATER = '#dcebf2'
MARKS = sorted({round(10 ** (2 + k / 60)) for k in range(241)})

TEXT = {
    'en': dict(
        titles=['A square yard with a round pond that touches its sides; 228 drops lie in the pond and 72 on the stones',
                'Three curves of the measured surface that run into a narrow band around 314.16 square metres',
                'The line of the dune falls from 1 to nearly 0; twelve vertical strokes measure it, and a dashed box has their mean height',
                'Two heaps of 400 results around 0.8821; the lower one is narrower',
                'A line with ten marks, a square with a hundred marks, and the same numbers of scattered drops',
                'Two curves with narrow bands: even rain goes to 314.2, rain with a leaking gutter goes to 282.7',
                'Boxes from the wanted number to the number with a band; two conditions stand above and one below'],
        plop='plop (water)', tap='tap (stone)', side='20 metres', surface='square metres', drops='drops', count='counting', measure='measuring', height='height in metres', place='metres from the first post',
        net='net', rain='rain', even='even rain', gutter='leaking gutter',
        road=[('Wanted number', 'a surface, an area'), ('A mean', 'of 0 and 1, or heights'), ('Drops', 'many cases'), ('Average', 'strong law'), ('Band', 'promise of 10.3'), ('Answer', 'a number and its band')],
        c1='even and independent', c2='needs bounds'),
    'vi': dict(
        titles=['Sân vuông có cái hồ tròn chạm bốn cạnh; 228 giọt nằm trong hồ và 72 giọt trên đá',
                'Ba đường của diện tích đo được đi vào một dải hẹp quanh 314,16 mét vuông',
                'Đường của đụn cát hạ từ 1 xuống gần 0; mười hai vạch đứng đo chiều cao, hộp nét đứt cao bằng trung bình của chúng',
                'Hai đống, mỗi đống 400 kết quả quanh 0,8821; đống dưới hẹp hơn',
                'Một đường có mười vạch, một hình vuông có một trăm vạch, và chừng ấy giọt rơi rải rác',
                'Hai đường có dải hẹp: mưa đều đi tới 314,2, mưa có máng nước dột đi tới 282,7',
                'Các ô đi từ con số cần tìm đến con số có kèm dải; các điều kiện ghi phía trên và phía dưới'],
        plop='tõm (nước)', tap='tách (đá)', side='20 mét', surface='mét vuông', drops='số giọt', count='đếm', measure='đo', height='chiều cao, mét', place='số mét tính từ cọc thứ nhất',
        net='lưới', rain='mưa', even='mưa đều', gutter='máng nước dột',
        road=[('Số cần tìm', 'một diện tích'), ('Một kỳ vọng', 'của 0 và 1, hay chiều cao'), ('Các giọt', 'nhiều trường hợp'), ('Trung bình cộng', 'luật mạnh'), ('Dải sai số', 'lời hứa ở 10.3'), ('Đáp số', 'con số kèm dải')],
        c1='đều và độc lập', c2='cần có cận'),
}


def label(n, num):
    comma = num(.5) == '0,5'
    return f'{n:,}'.replace(',', '\u202f' if comma else ',') if n >= 10_000 or not comma else str(n)


def yard(t, num):
    s = Sheet(700, 370)
    x0, y0, r = 250, 172, 156
    s.rect(x0 - r, y0 - r, 2 * r, 2 * r, SAND, INK, 2)
    s.ring(x0, y0, r, r, BLUE, 2)
    s.path(f'M{x0 - r} {y0}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0Z', WATER, BLUE, 2)
    for x, y in drops(300):
        s.dot(x0 + r * x, y0 + r * y, BLUE if x * x + y * y < 1 else ORANGE, 3)
    s.size(x0 - r, y0 + r + 14, x0 + r, y0 + r + 14, '')
    s.text(x0, y0 + r + 36, t['side'], size=15)
    s.dot(470, 130, BLUE, 5)
    s.text(486, 136, t['plop'] + ': 228', at='start')
    s.dot(470, 170, ORANGE, 5)
    s.text(486, 176, t['tap'] + ': 72', at='start')
    return s


def axes(s, t, num, X, x0, w, y0, v, lo, hi, step, mid):
    for q in range(lo, hi + 1, step):
        s.line(x0, y0 - (q - mid) * v, x0 + w, y0 - (q - mid) * v, PALE, 1.2)
        s.text(x0 - 10, y0 - (q - mid) * v + 5, q, at='end', size=14)
    bottom = y0 - (lo - mid) * v + 16
    s.line(x0, bottom, x0 + w, bottom, GREY, 1.2)
    for n in (100, 1000, 10_000, 100_000, 1_000_000):
        s.line(X(n), bottom, X(n), bottom + 6, GREY, 1.2)
        s.text(X(n), bottom + 24, label(n, num), size=14, at='middle' if n < 10 ** 6 else 'end')
    s.text(x0 + w / 2, bottom + 48, t['drops'])
    s.text(8, 20, t['surface'], at='start', size=15)


def rains(t, num):
    s = Sheet(700, 340)
    x0, w, y0, v, mid = 70, 610, 146, 1.85, 314
    def X(n):
        return x0 + w * (log10(n) - 2) / 4
    true = 314.159
    up = [(X(n), y0 - (true + YARD * band(n) - mid) * v) for n in MARKS]
    s.poly(up + [(x, 2 * (y0 - (true - mid) * v) - y) for x, y in reversed(up)], fill=BLUE, opacity=.15)
    axes(s, t, num, X, x0, w, y0, v, 254, 374, 30, mid)
    for start, c in ((1713, ORANGE), (1714, GREEN), (1715, '#7a5aa8')):
        p = pond(MARKS, start)
        s.curve([(X(n), y0 - (YARD * p[n] - mid) * v) for n in MARKS], c, 2)
    return s


def dune(t, num):
    s = Sheet(700, 300)
    x0, u, y0, v = 90, 280, 236, 196
    pts = [(x0 + u * k / 50, y0 - v * g(k / 50)) for k in range(101)]
    s.poly([(x0, y0), *pts, (x0 + 2 * u, y0)], fill=SAND)
    s.curve(pts, INK, 2.4)
    r = random.Random(1713)
    xs = [2 * r.random() for _ in range(12)]
    m = sum(map(g, xs)) / 12
    for x in xs:
        s.line(x0 + u * x, y0, x0 + u * x, y0 - v * g(x), ORANGE, 2)
        s.dot(x0 + u * x, y0 - v * g(x), ORANGE, 4)
    for a, b in (((x0, y0 - v * m), (x0 + 2 * u, y0 - v * m)), ((x0 + 2 * u, y0 - v * m), (x0 + 2 * u, y0))):
        s.line(*a, *b, BLUE, 2.4, '7 5')
    s.line(x0, y0, x0 + 2 * u, y0, INK, 1.6)
    s.line(x0, y0 - v - 6, x0, y0, INK, 1.6)
    for q in (0, .5, 1):
        s.text(x0 - 10, y0 - q * v + 5, num(q), at='end', size=14)
    for q in (0, .5, 1, 1.5, 2):
        s.text(x0 + q * u, y0 + 22, num(q), size=14)
    s.text(x0 + u, 292, t['place'])
    s.text(8, 20, t['height'], at='start', size=15)
    return s


def heaps(t, num):
    s = Sheet(700, 350)
    a, b = both_ways()
    def X(q):
        return 360 + (q - AREA) * 2500
    for y0, data, c, name in ((146, a, GREY, t['count']), (296, b, ORANGE, t['measure'])):
        bins = {}
        for q in data:
            k = floor((q + .001) / .01)
            bins[k] = bins.get(k, 0) + 1
        for k, m in bins.items():
            s.rect(X(k * .01) + 1, y0 - m * 1.35, 23, m * 1.35, c, opacity=.85)
        s.line(90, y0, 640, y0, GREY, 1.2)
        s.text(14, y0 - 10, name, at='start', bold=True)
    s.line(X(AREA), 12, X(AREA), 302, INK, 1.4, '5 4')
    s.text(X(AREA) + 8, 24, num(.8821, 4), at='start', size=15)
    for q in (.8, .85, .9, .95):
        s.line(X(q), 296, X(q), 302, GREY, 1.2)
        s.text(X(q), 320, num(q), size=14)
    return s


def net(t, num):
    s = Sheet(700, 270)
    r = random.Random(1713)
    for x0, word, rain in ((30, t['net'], False), (380, t['rain'], True)):
        s.text(x0 + 10, 22, word, at='start', bold=True)
        s.line(x0, 130, x0 + 100, 130, INK, 1.4)
        for k in range(10):
            x = x0 + (3 + 94 * r.random() if rain else 5 + 10 * k)
            s.line(x, 121, x, 139, ORANGE if rain else BLUE, 2.2)
        s.text(x0 + 50, 250, 10, size=15)
        s.rect(x0 + 130, 40, 180, 180, '#fff', INK, 1.4)
        for k in range(100):
            x, y = (r.random(), r.random()) if rain else ((k % 10 + .5) / 10, (k // 10 + .5) / 10)
            s.dot(x0 + 135 + 170 * x, 45 + 170 * y, ORANGE if rain else BLUE, 3)
        s.text(x0 + 220, 250, 100, size=15)
    s.line(350, 20, 350, 250, PALE, 1.6)
    return s


def gutter(t, num):
    s = Sheet(700, 340)
    x0, w, y0, v, mid = 70, 610, 128, 2.1, 310
    def X(n):
        return x0 + w * (log10(n) - 2) / 4
    axes(s, t, num, X, x0, w, y0, v, 250, 350, 20, mid)
    for edge, true, c in ((0, 314.16, BLUE), (.1, 282.74, ORANGE)):
        p = pond(MARKS, edge=edge)
        late = [n for n in MARKS if n >= 1000]
        up = [(X(n), y0 - (true + YARD * band(n) - mid) * v) for n in late]
        s.poly(up + [(x, 2 * (y0 - (true - mid) * v) - y) for x, y in reversed(up)], fill=c, opacity=.13)
        s.curve([(X(n), y0 - (YARD * p[n] - mid) * v) for n in MARKS], c, 2.2)
    s.text(x0 + w - 4, y0 - (314.16 - mid) * v - 14, t['even'], at='end', size=15, bold=True)
    s.text(x0 + w - 4, y0 - (282.74 - mid) * v + 28, t['gutter'], at='end', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 266)
    s.road(t['road'], w=196, y=30)
    s.text(590, 20, t['c1'], size=14, italic=True)
    s.text(350, 252, t['c2'], size=14, italic=True)
    return s


def draw(lang, t, num):
    pictures = (yard, rains, dune, heaps, net, gutter, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
