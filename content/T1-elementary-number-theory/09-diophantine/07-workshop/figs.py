"""The four pictures of the workshop of T1 Chapter 9: two strings with their frames, the folded corners, three floors, and the primes up to 130."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import FOLDS, PRIMES, SLOPES, border, frame, nail

TEXT = {
    'en': dict(
        slope='slope {}/{}', first='nail', legs='legs {}, long side {}', names=['the sheet', 'first fold', 'second fold', 'third fold'],
        larger='third fold, larger', claim='The rule says 1.', true='For legs of 1 it is 1.41.', floor='{} by {}', dark='dark {}', light='light {}',
        titles=['Two circles of radius 1. A string with the slope 1/2 leads to a triangle with the legs 3 and 4, a string with the slope 2/3 to one with the legs 5 and 12',
                'Four right triangles with equal legs, each made from the one before by a fold, with the lengths 12 and 17, 5 and 7, 2 and 3, 1 and 1, and the last one enlarged',
                'Three floors of tiles with dark borders: 5 by 7, 7 by 7 and 6 by 8', 'The numbers from 1 to 130 in five rows with the primes marked; the stretch from 114 to 126 has a frame around it']),
    'vi': dict(
        slope='độ dốc {}/{}', first='đinh', legs='cạnh {}, cạnh huyền {}', names=['tờ giấy', 'gập lần 1', 'gập lần 2', 'gập lần 3'],
        larger='gập lần 3, phóng to', claim='Quy tắc nói là 1.', true='Cạnh 1 thì phải là 1,41.', floor='{} nhân {}', dark='sẫm {}', light='sáng {}',
        titles=['Hai đường tròn bán kính 1. Sợi dây có độ dốc 1/2 dẫn đến tam giác có hai cạnh góc vuông 3 và 4, sợi dây có độ dốc 2/3 dẫn đến tam giác có hai cạnh góc vuông 5 và 12',
                'Bốn tam giác vuông có hai cạnh góc vuông bằng nhau, cái sau gập ra từ cái trước, với các độ dài 12 và 17, 5 và 7, 2 và 3, 1 và 1, và cái cuối được phóng to',
                'Ba sàn gạch có viền sẫm: 5 nhân 7, 7 nhân 7 và 6 nhân 8', 'Các số từ 1 đến 130 xếp thành năm hàng, số nguyên tố được đánh dấu; đoạn từ 114 đến 126 có khung bao quanh']),
}


def strings(t, num):
    s = Sheet(700, 306)
    r = 122
    for ox, i in ((175, 0), (525, 2)):
        oy, slope = 140, SLOPES[i]
        x, y = map(float, nail(slope))
        a, b, c = frame(slope)
        s.line(ox - r - 12, oy, ox + r + 12, oy, PALE, 2)
        s.ring(ox, oy, r, r, INK, 2.5, '')
        px, py = ox + r * x, oy - r * y
        s.poly([(ox, oy), (px, oy), (px, py)], BLUE, BLUE, 2.5, opacity=.25)
        s.line(ox, oy, px, py, BLUE, 2.5)
        s.line(ox - r, oy, px, py, ORANGE, 3.5)
        s.dot(ox - r, oy, INK, 7)
        s.dot(px, py, ORANGE, 7)
        s.text((ox + px) / 2, oy + 21, a, bold=True, size=18)
        s.text(px + 8, (oy + py) / 2 + 14, b, at='start', bold=True, size=18)
        s.text(ox - r + 12, oy + 22, t['first'], at='start', size=15)
        s.text(ox, 292, t['slope'].format(slope.numerator, slope.denominator), bold=True)
    return s


def folds(t, num):
    s = Sheet(700, 270)
    u, base = 15, 196
    x = 20
    for (q, p), name in zip(FOLDS, t['names'], strict=True):
        side = q if q == 12 else 12 * (sqrt(2) - 1) ** FOLDS.index((q, p))
        w = side * u
        s.poly([(x, base), (x + w, base), (x, base - w)], '#f3e6c8', INK, 1.8)
        s.text(x, base + 24, name, at='start', bold=True, size=15)
        s.text(x, base + 45, f'{q}, {q}, {p}', at='start', size=16)
        x += max(w, 82) + 22
    big = 118
    x = 545
    s.poly([(x, 160), (x + big, 160), (x, 160 - big)], '#f8d9b8', ORANGE, 3)
    s.text(x - 9, 160 - big / 2 + 5, 1, at='end', bold=True, size=18)
    s.text(x + big / 2, 181, 1, bold=True, size=18)
    s.text(x + big / 2 + 9, 160 - big / 2 - 6, '1?', at='start', bold=True, size=18)
    s.text(x + big / 2, 24, t['larger'], bold=True, size=15)
    s.text(x + big / 2, 218, t['claim'], size=15)
    s.text(x + big / 2, 239, t['true'], size=15)
    return s


def floors(t, num):
    s = Sheet(700, 268)
    u = 24
    for ox, (a, b) in ((42, (5, 7)), (266, (7, 7)), (484, (6, 8))):
        dark, light = border(a, b)
        top = 14 + (7 - a) * u
        for i in range(a):
            for j in range(b):
                edge = i in (0, a - 1) or j in (0, b - 1)
                s.rect(ox + j * u, top + i * u, u, u, '#8a6a44' if edge else '#f6ecd6', INK, 1)
        mid = ox + b * u / 2
        s.text(mid, 210, t['floor'].format(a, b), bold=True)
        s.text(mid, 234, t['dark'].format(dark) + ', ' + t['light'].format(light), bold=dark == light)
    return s


def primes(t, num):
    s = Sheet(700, 186)
    w, h = 26, 33
    for n in range(1, 131):
        x, y = 12 + (n - 1) % 26 * w, 10 + (n - 1) // 26 * h
        prime = n in PRIMES
        s.rect(x + 1, y + 1, w - 2, h - 2, BLUE if prime else '#f4f0e4', None, r=3)
        s.text(x + w / 2, y + 21, n, size=14, bold=prime, colour='#fff' if prime else GREY)
    x, y = 12 + 113 % 26 * w, 10 + 113 // 26 * h
    s.rect(x, y, 13 * w, h, 'none', ORANGE, 3, r=4)
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((strings, folds, floors, primes), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
