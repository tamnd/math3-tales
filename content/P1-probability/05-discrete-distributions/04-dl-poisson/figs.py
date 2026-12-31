"""The pictures of P1 5.4."""
from math import exp

from kit import cat
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LAW, MEAN, STREETS, binom, poisson

TEXT = {
    'en': dict(
        people='people', limit='the heights towards which the bars are going', letters='letters', empty='chance of no letter', chance='chance', times='chance times number of letters', mean='mean',
        alone='each person alone', street='the whole street or nobody',
        road=[('500 people', 'and a tiny chance for each'), ('Other towns', 'the same mean, 2.5'), ('First line', 'nobody writes'),
              ('Stairs', 'one factor for each step'), ('Mean and variance', 'the same number'), ('A warning', 'letters in groups')],
        titles=['A crown and three hooks with letters, and a cat on two more letters', 'Bars for 10, 50 and 500 people with marks that stay the same', 'Points that climb towards a dashed line',
                'Bars as stairs with a factor on each step', 'Two rows of bars, the lower one moved by one place', 'Three laws with the means 1, 2.5 and 10',
                'Bars from 0 to 9, and bars at 0, 10, 20 and 30 only', 'The steps of the tale']),
    'vi': dict(
        people='người', limit='mức mà các cột tiến tới', letters='số thư', empty='xác suất không có thư', chance='xác suất', times='xác suất nhân với số thư', mean='trung bình',
        alone='từng người viết riêng', street='cả phố viết hoặc không ai viết',
        road=[('500 người', 'mỗi người một xác suất nhỏ'), ('Những nơi khác', 'cùng trung bình 2,5'), ('Dòng đầu', 'không ai viết thư'),
              ('Cầu thang', 'mỗi bậc một thừa số'), ('Trung bình, phương sai', 'cùng một con số'), ('Lời dặn', 'coi chừng thư đi cả nhóm')],
        titles=['Vương miện, ba cái móc có thư, và con mèo ngồi trên hai bức thư nữa', 'Các cột cho 10, 50 và 500 người, với những vạch không đổi', 'Các điểm leo dần tới một đường nét đứt',
                'Các cột như cầu thang, mỗi bậc một thừa số', 'Hai hàng cột, hàng dưới dời sang một chỗ', 'Ba phân phối có trung bình 1; 2,5 và 10',
                'Các cột từ 0 đến 9, và các cột chỉ ở 0, 10, 20 và 30', 'Các bước của truyện']),
}


def crown(s, x, y, w=26, colour=ORANGE):
    """A small crown; (x, y) is the middle of its base."""
    h = w * .72
    s.poly([(x - w / 2, y), (x - w / 2, y - h), (x - w / 4, y - h * .5), (x, y - h * 1.1), (x + w / 4, y - h * .5), (x + w / 2, y - h), (x + w / 2, y)], fill=colour)


def envelope(s, x, y, w=74, h=48):
    s.rect(x - w / 2, y, w, h, '#fff', INK, 1.5, r=2)
    s.line(x - w / 2, y, x, y + h * .55, INK, 1.2)
    s.line(x + w / 2, y, x, y + h * .55, INK, 1.2)


def hook(s, x, y):
    s.path(f'M{x} {y} L{x} {y + 16} C{x} {y + 28} {x + 14} {y + 28} {x + 14} {y + 18}', stroke=INK, width=3)


def hooks(t, num):
    s = Sheet(700, 270)
    s.rect(60, 34, 580, 14, SAND, INK, 1.5)
    s.line(40, 250, 660, 250, GREY, 2)
    for i in range(4):
        x = 130 + i * 118
        hook(s, x, 48)
        if i == 0:
            crown(s, x + 4, 128, 74)
        else:
            envelope(s, x + 7, 72)
    envelope(s, 560, 200)
    envelope(s, 610, 202)
    s.add(cat(585, 204, 1.1))
    return s


def towns(t, num):
    s = Sheet(700, 300)
    base, scale = 236, 600
    for k, n in enumerate((10, 50, 500)):
        x0 = 26 + k * 226
        s.text(x0 + 100, 32, f'{num(n)} {t["people"]}', bold=True)
        s.line(x0, base, x0 + 200, base, GREY, 1.5)
        for j in range(8):
            h = binom(n, MEAN / n, j) * scale
            s.rect(x0 + 4 + j * 25, base - h, 18, h, ORANGE, r=1, opacity=.7)
            y = base - LAW[j] * scale
            s.line(x0 + 1 + j * 25, y, x0 + 25 + j * 25, y, INK, 2.5)
            s.text(x0 + 13 + j * 25, base + 20, num(j), size=14)
    s.line(210, 282, 234, 282, INK, 2.5)
    s.text(244, 287, t['limit'], at='start', size=15)
    s.text(676, 287, t['letters'], at='end', size=15)
    return s


def first_line(t, num):
    s = Sheet(700, 300)
    x0, base, v = 80, 240, 2100
    for q in (0, .02, .04, .06, .08):
        s.line(x0, base - q * v, 660, base - q * v, PALE if q else GREY, 1 if q else 1.5)
        s.text(x0 - 10, base - q * v + 5, num(q, 2), GREY, at='end', size=14)
    y = base - exp(-MEAN) * v
    s.line(x0, y, 660, y, ORANGE, 2, dash='7 5')
    s.text(660, y - 10, num(exp(-MEAN), 4), ORANGE, at='end', bold=True)
    for i, n in enumerate((5, 10, 20, 50, 100, 500, 5000)):
        q = (1 - MEAN / n) ** n
        s.line(130 + i * 80, base, 130 + i * 80, base - q * v, BLUE, 1)
        s.dot(130 + i * 80, base - q * v, BLUE, 6)
        s.text(130 + i * 80, base + 22, num(n), size=14)
    s.text(660, base + 48, t['people'], at='end', size=15)
    s.text(40, 28, t['empty'], at='start', size=15)
    return s


def stairs(t, num):
    s = Sheet(700, 330)
    base, scale, w = 270, 780, 74
    s.line(30, base, 670, base, GREY, 1.5)
    tops = [base - LAW[k] * scale for k in range(8)]
    for k in range(8):
        x = 44 + k * (w + 4)
        s.rect(x, tops[k], w, base - tops[k], ORANGE, r=1, opacity=.8 if k in (0, 1, 2) else .45)
        s.text(x + w / 2, base + 22, num(k))
        if k:
            up = min(tops[k - 1], tops[k]) - 16
            s.path(f'M{x - w / 2} {tops[k - 1] - 6} Q{x} {up - 14} {x + w / 2 - 6} {tops[k] - 8}', stroke=INK, width=1.5)
            s.arrow(x + w / 2 - 12, tops[k] - 12 - (4 if tops[k] > tops[k - 1] else -1), x + w / 2 - 2, tops[k] - 3, INK, 1.5, head=8)
            s.text(x + (6 if tops[k] < tops[k - 1] else 14), up - 14, '× ' + num(MEAN / k, 3), size=14)
    s.text(660, base + 48, t['letters'], at='end', size=15)
    return s


def shift(t, num):
    s = Sheet(700, 390)
    for row, (base, scale, key) in enumerate(((128, 320, 'chance'), (336, 230, 'times'))):
        s.text(660, base - (92 if row == 0 else 130), t[key], at='end', bold=True, size=15)
        s.line(40, base, 660, base, GREY, 1.5)
        for k in range(9):
            h = LAW[k] * (k if row else 1) * scale
            x = 56 + k * 66
            if h:
                s.rect(x, base - h, 46, h, BLUE if row else ORANGE, r=1, opacity=.65)
            s.text(x + 23, base - h - 7, num(LAW[k] * (k if row else 1), 3), size=14)
            s.text(x + 23, base + 20, num(k), size=14)
    for k in range(2):
        s.arrow(92 + k * 66, 154, 134 + k * 66, 336 - LAW[k + 1] * (k + 1) * 230 - 26, GREY, 1.5, head=8)
    s.text(660, 380, t['letters'], at='end', size=15)
    return s


def shapes(t, num):
    s = Sheet(700, 270)
    base = 210
    for i, (m, last, x0, w) in enumerate(((1, 5, 30, 24), (2.5, 8, 200, 20), (10, 20, 400, 13))):
        for k in range(last + 1):
            h = poisson(m, k) * 420
            s.rect(x0 + k * w, base - h, w - 3, h, (BLUE, ORANGE, BLUE)[i], r=1, opacity=.65)
            if i < 2 or k % 5 == 0:
                s.text(x0 + k * w + (w - 3) / 2, base + 20, num(k), size=14)
        s.line(x0 - 4, base, x0 + (last + 1) * w, base, GREY, 1.5)
        s.text(x0 + (last + 1) * w / 2, 34, f'{t["mean"]} {num(m, 1 if m == 2.5 else 0)}', bold=True, size=15)
    s.text(670, 256, t['letters'], at='end', size=15)
    return s


def groups(t, num):
    s = Sheet(700, 300)
    base, scale = 238, 230
    for i, key in enumerate(('alone', 'street')):
        x0 = 30 + i * 340
        s.text(x0 + 150, 30, t[key], bold=True, size=15)
        s.line(x0, base, x0 + 300, base, GREY, 1.5)
        for k, p in (enumerate(LAW[:10]) if i == 0 else STREETS):
            s.rect(x0 + 9 + k * 9.4, base - p * scale, 8, p * scale, (ORANGE, BLUE)[i], r=1, opacity=.75)
            if i:
                s.text(x0 + 13 + k * 9.4, base - p * scale - 8, num(p, 3), size=14)
        for k in (0, 10, 20, 30):
            s.text(x0 + 13 + k * 9.4, base + 20, num(k), size=14)
        x = x0 + 13 + MEAN * 9.4
        s.line(x, 60 + 60 * (1 - i), x, base, INK, 1.5, dash='4 4')
        s.text(x + 8, 74 + 60 * (1 - i), f'{t["mean"]} {num(MEAN, 1)}', at='start', size=14)
    s.text(670, 286, t['letters'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    pictures = [hooks, towns, first_line, stairs, shift, shapes, groups, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
