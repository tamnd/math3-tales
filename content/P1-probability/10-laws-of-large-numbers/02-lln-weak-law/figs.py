"""The pictures of P1 10.2: a ferry that strays, a share that settles down, and a lantern without a mean."""
import random
from math import comb, log10, pi, sqrt, tan

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AFTER, BOOK, JETTY, SHARE, lantern

TEXT = {
    'en': dict(
        titles=['A zigzag of twelve crossings between two shores with numbered jetties',
                'Two curves over ten thousand crossings: the jetty strays as far as 163, and the share of heads becomes flat near one half',
                'Two bars of nearly equal length: 624 heads and 621 tails after three heads in a row',
                'Three bars for 100, 1000 and 10,000 throws, each cut into heads that are a half and a surplus that becomes too thin to see',
                'Three rows of bars: the chances of the share of heads for 10, 100 and 1000 throws, narrower each time',
                'The share of heads from 1 to 10,000 crossings on an axis by powers of ten, inside a band that becomes narrow',
                'A lantern on a ferry with nine rays at equal angles that meet a straight shore; the outer ones meet it far away',
                'Two running averages: dice settle at 3.5, and the lantern makes a great jump near case 8800',
                'Boxes from the throws to the law, with a condition above two of them'],
        far='far shore', near='near shore', start='start', left='tails: to the left', right='heads: to the right', jetty='jetty', share='share of heads', crossings='crossings',
        h='heads', t='tails', half='one half', surplus='9 too many', of='of', band='twice the usual stray', throws='throws', lantern='the lantern', shore='the shore', unit='100 metres',
        dice='average of the dice', light='average of the light spots', cases='cases', then='then an exact half each time',
        road=[('Throws', '1 or 0'), ('Mean of one', 'one half'), ('Variances add', 'n/4'), ('Share: divide by n²', '1/(4n)'), ('Chebyshev', 'far off is rare'), ('Weak law', 'late: nearly surely near')],
        c1='needs a mean', c2='needs independence'),
    'vi': dict(
        titles=['Đường zíc zắc của mười hai chuyến đò giữa hai bờ có các bến đánh số',
                'Hai đường qua mười nghìn chuyến: số của bến đi xa tới 163, còn tỉ lệ ngửa phẳng dần gần một nửa',
                'Hai thanh dài gần bằng nhau: 624 lần ngửa và 621 lần sấp sau ba lần ngửa liên tiếp',
                'Ba thanh cho 100, 1000 và 10 000 lần tung, mỗi thanh gồm phần một nửa và phần thừa mỏng dần đến mức không thấy nữa',
                'Ba hàng cột: xác suất của tỉ lệ ngửa với 10, 100 và 1000 lần tung, mỗi hàng một hẹp hơn',
                'Tỉ lệ ngửa từ 1 đến 10 000 chuyến trên trục chia theo lũy thừa của mười, nằm trong một dải hẹp dần',
                'Chiếc đèn lồng trên đò và chín tia sáng cách đều nhau về góc chạm vào bờ biển thẳng; những tia ngoài chạm ở rất xa',
                'Hai trung bình cộng: xúc xắc lặng dần về 3,5, còn đèn lồng nhảy vọt ở gần trường hợp 8800',
                'Các ô đi từ những lần tung đến luật số lớn, điều kiện ghi phía trên hai ô'],
        far='bờ bên kia', near='bờ bên này', start='xuất phát', left='sấp: về bên trái', right='ngửa: về bên phải', jetty='bến', share='tỉ lệ ngửa', crossings='số chuyến',
        h='ngửa', t='sấp', half='một nửa', surplus='thừa 9', of='trên', band='hai lần độ lệch thường gặp', throws='lần tung', lantern='đèn lồng', shore='bờ biển', unit='100 mét',
        dice='trung bình cộng của xúc xắc', light='trung bình cộng của vệt sáng', cases='số trường hợp', then='sau đó ngửa đúng một nửa',
        road=[('Các lần tung', '1 hoặc 0'), ('Kỳ vọng một lần', 'một nửa'), ('Cộng phương sai', 'n/4'), ('Tỉ lệ: chia cho n²', '1/(4n)'), ('Chebyshev', 'lệch xa là hiếm'), ('Luật yếu', 'về sau, hiếm khi lệch xa')],
        c1='cần có kỳ vọng', c2='cần độc lập'),
}


def thousand(n, num):
    """10000 as the text of the language writes it."""
    comma = num(.5) == '0,5'
    return f'{n:,}'.replace(',', '\u202f' if comma else ',') if n >= 10_000 or not comma else str(n)


def zigzag(t, num):
    s = Sheet(700, 300)
    s.rect(0, 60, 700, 176, '#dcebf2')
    s.rect(0, 0, 700, 60, SAND)
    s.rect(0, 236, 700, 64, SAND)
    x0, u = 270, 96
    for j in range(-2, 5):
        x = x0 + j * u
        s.rect(x - 9, 52, 18, 20, '#b08a5a')
        s.rect(x - 9, 224, 18, 20, '#b08a5a')
        s.text(x, 44, num(j), size=15)
        s.text(x, 262, num(j), size=15)
    pos = [0, *JETTY[:12]]
    for k in range(12):
        a, b = pos[k], pos[k + 1]
        y1, y2 = (222, 74) if k % 2 == 0 else (74, 222)
        shift = (k - 5.5) * 1.6
        s.arrow(x0 + a * u + shift, y1, x0 + b * u + shift, y2, ORANGE if BOOK[k] else BLUE, 2.2, head=9)
    s.dot(x0, 222, INK, 5)
    s.text(12, 20, t['far'], at='start', size=14)
    s.text(12, 290, t['near'], at='start', size=14)
    s.text(688, 20, t['right'], at='end', size=14)
    s.line(688 - 172, 28, 688, 28, ORANGE, 3)
    s.text(688, 284, t['left'], at='end', size=14)
    s.line(688 - 172, 292, 688, 292, BLUE, 3)
    return s


def two(t, num):
    s = Sheet(700, 430)
    x0, w, n = 74, 590, len(BOOK)
    pick = list(range(0, n, 20)) + [n - 1]
    y0, v = 122, .5
    s.text(x0, 24, t['jetty'], at='start', bold=True)
    for j in (-100, 0, 100):
        s.line(x0, y0 - j * v, x0 + w, y0 - j * v, GREY if j == 0 else PALE, 1.2)
        s.text(x0 - 8, y0 - j * v + 5, num(j), at='end', size=14)
    s.curve([(x0 + w * (i + 1) / n, y0 - JETTY[i] * v) for i in pick], ORANGE, 1.8)
    y1, k = 320, 360
    s.text(x0, 232, t['share'], at='start', bold=True)
    for j in (.4, .5, .6):
        s.line(x0, y1 - (j - .5) * k * 1.6, x0 + w, y1 - (j - .5) * k * 1.6, GREY if j == .5 else PALE, 1.2)
        s.text(x0 - 8, y1 - (j - .5) * k * 1.6 + 5, num(j), at='end', size=14)
    s.curve([(x0 + w * (i + 1) / n, y1 - (SHARE[i] - .5) * k * 1.6) for i in (*range(19, 400, 4), *pick[20:])], BLUE, 1.8)
    for q in (0, 2000, 4000, 6000, 8000, 10_000):
        s.text(x0 + w * q / n, 400, thousand(q, num) if q else 0, size=14)
        s.line(x0 + w * q / n, 378, x0 + w * q / n, 384, GREY, 1.2)
    s.line(x0, 381, x0 + w, 381, GREY, 1.2)
    s.text(x0 + w / 2, 422, t['crossings'])
    return s


def after(t, num):
    s = Sheet(700, 190)
    x0, u = 96, .82
    for k, (word, c, colour) in enumerate(((t['h'], sum(AFTER), ORANGE), (t['t'], len(AFTER) - sum(AFTER), BLUE))):
        y = 30 + 70 * k
        s.text(x0 - 12, y + 26, word, at='end', bold=True)
        s.bar(x0, y, c * u, 40, colour, .8)
        s.text(x0 + c * u + 12, y + 26, c, at='start', bold=True)
    s.line(x0, 156, x0 + 600 * u, 156, GREY, 1.2)
    for q in range(0, 601, 100):
        s.line(x0 + q * u, 152, x0 + q * u, 160, GREY, 1.2)
        s.text(x0 + q * u, 178, q, size=14)
    return s


def thin(t, num):
    s = Sheet(700, 300)
    x0, w = 130, 420
    for k, n in enumerate((100, 1000, 10_000)):
        y = 44 + k * 80
        s.text(x0 - 12, y + 26, thousand(n, num), at='end', bold=True)
        s.rect(x0, y, w, 40, PALE)
        s.rect(x0, y, w / 2, 40, ORANGE, opacity=.35)
        s.rect(x0 + w / 2, y, w * 9 / n, 40, ORANGE)
        s.text(x0 + w + 14, y + 26, num((n / 2 + 9) / n, 4 if n == 10_000 else 3 if n == 1000 else 2), at='start', bold=True)
        s.text(x0 + w / 4, y + 26, t['half'], size=15)
    s.line(x0 + w / 2, 36, x0 + w / 2, 268, INK, 1.5, '5 5')
    s.text(x0 + w / 2 + 44, 70, t['surplus'], at='start', size=15)
    s.text(x0 - 12, 26, t['throws'], at='end', size=15)
    s.text(x0 + w + 14, 26, t['share'], at='start', size=15)
    s.text(x0, 290, t['then'], at='start', size=15)
    return s


def hist(t, num):
    s = Sheet(700, 420)
    x0, w = 130, 520
    for k, n in enumerate((10, 100, 1000)):
        y0 = 126 + k * 122
        ps = [comb(n, j) / 2 ** n for j in range(n + 1)]
        top = max(ps)
        c = w / n
        for j, p in enumerate(ps):
            if p > top / 400:
                s.rect(x0 + (j / n) * w - c * .42, y0 - p / top * 92, max(c * .84, .5), p / top * 92, BLUE, opacity=.8)
        s.line(x0 - 26, y0, x0 + w + 26, y0, GREY, 1.2)
        s.text(x0 - 40, y0 - 34, n, at='end', bold=True)
        s.text(x0 - 40, y0 - 14, t['throws'], at='end', size=14)
        for q in (0, .25, .5, .75, 1):
            s.line(x0 + q * w, y0, x0 + q * w, y0 + 5, GREY, 1.2)
            s.text(x0 + q * w, y0 + 20, num(q), size=14)
    s.text(x0 + w / 2, 412, t['share'])
    return s


def funnel(t, num):
    s = Sheet(700, 342)
    x0, w, y0, v = 74, 590, 160, 250
    def X(n):
        return x0 + w * log10(n) / 4
    ns = sorted({round(10 ** (k / 40)) for k in range(0, 161)})
    up = [(X(n), y0 - v * min(1 / sqrt(n), .5)) for n in ns]
    s.poly(up + [(x, 2 * y0 - y) for x, y in reversed(up)], fill=BLUE, opacity=.14)
    for q in (0, .25, .5, .75, 1):
        s.line(x0, y0 - (q - .5) * v, x0 + w, y0 - (q - .5) * v, GREY if q == .5 else PALE, 1.2)
        s.text(x0 - 8, y0 - (q - .5) * v + 5, num(q), at='end', size=14)
    s.curve([(X(n), y0 - (SHARE[n - 1] - .5) * v) for n in (*range(1, 200), *range(200, 10_001, 25))], ORANGE, 2)
    for n in (1, 10, 100, 1000, 10_000):
        s.line(X(n), y0 + v / 2, X(n), y0 + v / 2 + 6, GREY, 1.2)
        s.text(X(n), y0 + v / 2 + 24, thousand(n, num), size=14)
    s.text(x0 + w / 2, 336, t['crossings'])
    s.text(x0 + 6, 24, t['share'], at='start', bold=True)
    s.rect(430, 52, 18, 14, BLUE, opacity=.3)
    s.text(456, 64, t['band'], at='start', size=14)
    return s


def rays(t, num):
    s = Sheet(700, 290)
    x0, yb, yl, u = 350, 234, 118, 116
    s.rect(0, 40, 700, 78, '#d8c9a3')
    s.line(0, yl, 700, yl, INK, 3)
    s.text(12, 30, t['shore'], at='start', size=15)
    for k in range(-4, 5):
        x = tan(pi * k / 10)
        if abs(x) * u < 345:
            s.line(x0, yb, x0 + x * u, yl, ORANGE, 2)
            s.dot(x0 + x * u, yl, ORANGE, 5)
        else:
            e = 345 / (abs(x) * u) * (1 if x > 0 else -1)
            s.arrow(x0, yb, x0 + x * u * abs(e), yb - u * abs(e), ORANGE, 2)
    for j in (-2, -1, 0, 1, 2):
        s.line(x0 + j * u, yl - 12, x0 + j * u, yl - 3, INK, 1.5)
        s.text(x0 + j * u, yl - 20, num(j), size=15)
    s.add(kit.boat(x0, yb + 14, '#8d3b2e', .8))
    s.dot(x0, yb, '#f2b705', 7)
    s.text(x0 + 40, yb + 24, t['lantern'], at='start', size=15)
    s.size(x0, 60, x0 + u, 60, '')
    s.text(x0 + u / 2, 56 - 24, t['unit'], size=14)
    return s


def means(t, num):
    s = Sheet(700, 342)
    x0, w, y0, v, n = 60, 610, 150, 14, 10_000
    r, total, dice = random.Random(5), 0, []
    for k in range(1, n + 1):
        total += r.randint(1, 6)
        dice.append(total / k)
    m = lantern()
    for j in (-6, -4, -2, 0, 2, 4):
        s.line(x0, y0 - j * v * 1.5, x0 + w, y0 - j * v * 1.5, GREY if j == 0 else PALE, 1.2)
        s.text(x0 - 8, y0 - j * v * 1.5 + 5, num(j), at='end', size=14)
    pick = (*range(20, 8700, 15), *range(8700, 9000), *range(9000, n, 15), n - 1)
    s.curve([(x0 + w * (i + 1) / n, y0 - dice[i] * v * 1.5) for i in pick], BLUE, 2.2)
    s.curve([(x0 + w * (i + 1) / n, y0 - m[i] * v * 1.5) for i in pick], ORANGE, 2)
    s.text(x0 + w, 58, t['dice'], at='end', size=15)
    s.text(x0 + w * .86, 262, t['light'], at='end', size=15)
    for q in (0, 2000, 4000, 6000, 8000, 10_000):
        s.line(x0 + w * q / n, 286, x0 + w * q / n, 292, GREY, 1.2)
        s.text(x0 + w * q / n, 308, thousand(q, num) if q else 0, size=14)
    s.line(x0, 286, x0 + w, 286, GREY, 1.2)
    s.text(x0 + w / 2, 335, t['cases'])
    return s


def road(t, num):
    s = Sheet(700, 246)
    s.road(t['road'], w=190, y=30)
    s.text(350, 20, t['c1'], size=14, italic=True)
    s.text(590, 20, t['c2'], size=14, italic=True)
    return s


def draw(lang, t, num):
    pictures = (zigzag, two, after, thin, hist, funnel, rays, means, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
