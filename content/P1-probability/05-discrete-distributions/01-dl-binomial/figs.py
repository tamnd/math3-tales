"""The pictures of P1 5.1."""
import random
from fractions import Fraction
from itertools import combinations

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CUP, DAYS, SPREADS, THOUSAND, binomial

TEXT = {
    'en': dict(
        lots='500 lots', ours='10 lots of Lantern Street', four='1 · 1 · 2 · 2 = 4 ways', other='4 ways', crowns='crowns',
        months='1000 months', none='no crown', some='months with a crown', all='crowns in these months', street=['Lantern Street, one fiftieth of the lots', 'one tenth of the lots', 'one half of the lots'],
        number='number of crowns', share='share of the mornings', days='{} mornings',
        road=[('One draw', 'crown or no crown'), ('A strip', 'multiply along the boxes'), ('All strips', 'count them, then add'),
              ('The mean', '30 times one fiftieth'), ('The spread', 'grows only as a root'), ('Three promises', 'fixed, same p, independent')],
        titles=['500 lots as small squares, and ten of them are orange', 'Six strips of four boxes with two crowns each', '81 squares in five columns: 16, 32, 24, 8 and 1',
                'A bar of 1000 months, 545 without a crown and 455 with one, and below it the 601 crowns', 'Bars of three binomial laws for 30 trials with the chances 1/50, 1/10 and 1/2',
                'Bands around the mean for 30, 120 and 3000 mornings, for the number and for the share', 'The steps of the tale']),
    'vi': dict(
        lots='500 lá thăm', ours='10 lá của phố Đèn Lồng', four='1 · 1 · 2 · 2 = 4 cách', other='4 cách', crowns='vương miện',
        months='1000 tháng', none='không có vương miện', some='tháng có vương miện', all='vương miện của các tháng ấy',
        street=['phố Đèn Lồng, một phần năm mươi số thăm', 'một phần mười số thăm', 'một nửa số thăm'],
        number='số vương miện', share='tỉ lệ buổi sáng có vương miện', days='{} buổi sáng',
        road=[('Một lần rút', 'có vương miện hay không'), ('Một dải', 'nhân dọc theo các ô'), ('Mọi dải', 'đếm rồi cộng lại'),
              ('Trung bình', '30 lần một phần năm mươi'), ('Độ lệch chuẩn', 'chỉ tăng theo căn bậc hai'), ('Ba lời hứa', 'định trước, cùng p, độc lập')],
        titles=['500 lá thăm vẽ thành ô vuông nhỏ, mười lá màu cam', 'Sáu dải bốn ô, mỗi dải có hai vương miện', '81 ô vuông xếp thành năm cột: 16, 32, 24, 8 và 1',
                'Một thanh 1000 tháng, 545 tháng không có vương miện và 455 tháng có, bên dưới là 601 vương miện', 'Các cột của ba phân phối nhị thức với 30 phép thử và xác suất 1/50, 1/10, 1/2',
                'Dải quanh trung bình với 30, 120 và 3000 buổi sáng, cho số vương miện và cho tỉ lệ', 'Các bước của truyện']),
}


def crown(s, x, y, w=26, colour=ORANGE):
    """A small crown; (x, y) is the middle of its base."""
    h = w * .72
    s.poly([(x - w / 2, y), (x - w / 2, y - h), (x - w / 4, y - h * .5), (x, y - h * 1.1), (x + w / 4, y - h * .5), (x + w / 2, y - h), (x + w / 2, y)], fill=colour)


def urn(t, num):
    s = Sheet(700, 270)
    ours = set(random.Random(5).sample(range(500), 10))
    for i in range(500):
        x, y = 40 + (i % 50) * 12.5, 50 + i // 50 * 16
        s.rect(x, y, 9, 11, ORANGE if i in ours else BLUE, r=2, opacity=1 if i in ours else .28)
    s.text(40, 32, t['lots'], at='start', bold=True)
    s.rect(40, 232, 12, 14, ORANGE, r=2)
    s.text(60, 245, t['ours'], at='start')
    return s


def strips(t, num):
    s = Sheet(700, 226)
    for i, pair in enumerate(combinations(range(4), 2)):
        x, y = 30 + i % 3 * 224, 16 + i // 3 * 118
        for j in range(4):
            s.rect(x + j * 48, y, 48, 48, ORANGE if j in pair else SAND, INK, opacity=.18 if j in pair else 1)
            if j in pair:
                crown(s, x + j * 48 + 24, y + 33)
        s.text(x + 96, y + 74, t['four'] if i == 0 else t['other'], bold=i == 0)
    return s


def ways(t, num):
    s = Sheet(700, 344)
    for k, n in enumerate(CUP):
        x = 60 + k * 126
        for i in range(n):
            s.rect(x + i % 4 * 20, 262 - i // 4 * 27, 16, 22, ORANGE, r=2, opacity=.85)
        s.line(x - 8, 290, x + 84, 290, GREY, 1.5)
        s.text(x + 38, 262 - ((n - 1) // 4) * 27 - 10, f'{n}', bold=True)
        s.text(x + 38, 314, num(k))
    s.text(350, 336, t['number'], size=15)
    return s


def months(t, num):
    s = Sheet(700, 270)
    x, unit = 30, .64
    s.text(30, 32, t['months'], at='start', bold=True)
    s.rect(x, 46, 545 * unit, 46, PALE, INK, 1)
    s.text(x + 545 * unit / 2, 74, f'545: {t["none"]}')
    s.rect(x + 545 * unit, 46, 455 * unit, 46, ORANGE, INK, 1, opacity=.35)
    s.text(x + 772 * unit, 74, f'455 {t["some"]}')
    s.text(30, 168, f'601 {t["all"]}', at='start', bold=True)
    at = x
    for k in range(1, 5):
        w = k * THOUSAND[k] * unit
        s.rect(at, 182, w, 46, ORANGE, INK, 1, opacity=.2 + .18 * k)
        words = {1: '334 · 1', 2: '99 · 2', 3: '19 · 3', 4: '3 · 4'}[k]
        if k < 4:
            s.text(at + w / 2, 210 if k < 3 else 250, words, size=15)
        else:
            s.text(at + w + 8, 210, words, at='start', size=15)
        at += w
    return s


def shapes(t, num):
    s = Sheet(700, 482)
    for i, (p, name) in enumerate(zip((Fraction(1, 50), Fraction(1, 10), Fraction(1, 2)), t['street'], strict=True)):
        base = 128 + i * 152
        s.text(676, base - 84, name, at='end', bold=True)
        s.line(34, base, 676, base, GREY, 1.5)
        top = max(range(31), key=lambda k: binomial(DAYS, p, k))
        for k in range(31):
            v = float(binomial(DAYS, p, k))
            if v > .0005:
                s.rect(40 + k * 20.5, base - v * 200, 15, v * 200, ORANGE, r=1)
            if k == top and i:
                s.text(47.5 + k * 20.5, base - v * 200 - 6, num(v, 3), size=14)
            elif k == top:
                s.text(60 + k * 20.5, base - v * 200 + 14, num(v, 3), at='start', size=14)
            if k % 5 == 0:
                s.text(47.5 + k * 20.5, base + 18, num(k), size=14)
    s.text(676, 474, t['crowns'], at='end', size=14)
    return s


def spread(t, num):
    s = Sheet(700, 290)
    for left, key, unit in ((60, 'number', 260 / 72), (400, 'share', 260 / .05)):
        s.text(left + 130, 30, t[key], bold=True)
        for i, (n, (mean, sd, share)) in enumerate(SPREADS.items()):
            y = 84 + i * 62
            m, d = (mean, sd) if key == 'number' else (.02, share)
            low = max(m - d, 0)
            s.line(left, y, left + 260, y, PALE, 2)
            s.rect(left + low * unit, y - 9, (m + d - low) * unit, 18, BLUE, r=4, opacity=.4)
            s.line(left + m * unit, y - 9, left + m * unit, y + 9, ORANGE, 3)
            s.text(left + 264, y - 17, f'± {num(d, 2 if key == "number" else 4)}', at='end', size=14)
            s.text(left, y - 17, t['days'].format(n), at='start', size=14)
        s.line(left, 236, left + 260, 236, GREY, 1.5)
        for v in ((0, 20, 40, 60) if key == 'number' else (0, .02, .04)):
            s.line(left + v * unit, 232, left + v * unit, 240, GREY, 1.5)
            s.text(left + v * unit, 260, num(v), size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    pictures = [urn, strips, ways, months, shapes, spread, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
