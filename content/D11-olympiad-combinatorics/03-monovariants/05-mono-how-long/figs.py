"""The seven pictures of D11 3.5, drawn from the rows and the clock in sums.py."""
from itertools import combinations

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FOUR, THREE, clock, places, step

GOLD, RIM, TAIL = '#e8b64c', '#8f6a17', '#cfd3d6'
TEXT = {
    'en': dict(
        h='H', t='T', unit='min', place='place', two='two heads, so k = 2', turn='turn the coin at place 2', minutes='minutes', price='price', saved='saved', take='it takes', mean='average 5', back='−5 or +5',
        sq=['k = 3', 'k = 2'], stair='2 · (1 + 2 + 3 + 4) = 4 · 5 = 20',
        road=[('Two first tries', 'both rise and fall'), ('All small rows', 'the true minutes'), ('Price and discount', '2P − k²'),
              ('Each kind of move', 'exactly one less'), ('One time only', 'or there is no clock')],
        titles=['Three coins T, H, H; the coin at place 2 is turned and the row is T, T, H', 'The eight rows of three coins; THH leads over six moves to TTT, and THT joins at HHT',
                'Four rows of coins with the prices 1, 3, 5 and an arc for each pair of heads', 'A square of 3 by 3 and a square of 2 by 2, which differ by an edge of five small squares',
                'Two equal stairs of little squares that fill a rectangle of 4 by 5', 'Sixteen bars for the rows of four coins, from 0 to 10 minutes',
                'Five steps: two first tries, all small rows, price and discount, each kind of move, one time only']),
    'vi': dict(
        h='N', t='S', unit='phút', place='vị trí', two='hai đồng ngửa, vậy k = 2', turn='lật đồng ở vị trí 2', minutes='phút', price='giá', saved='bớt', take='mất', mean='trung bình 5', back='−5 hoặc +5',
        sq=['k = 3', 'k = 2'], stair='2 · (1 + 2 + 3 + 4) = 4 · 5 = 20',
        road=[('Hai cách thử đầu', 'đều lên rồi xuống'), ('Mọi hàng nhỏ', 'ghi số phút thật'), ('Giá và phần bớt', '2P − k²'),
              ('Từng loại nước đi', 'đều giảm đúng 1'), ('Chỉ một đáp số', 'mới có đồng hồ')],
        titles=['Ba đồng xu S, N, N; đồng ở vị trí 2 bị lật và hàng xu thành S, S, N', 'Tám hàng ba đồng xu; SNN đi sáu nước đến SSS, còn SNS nhập vào ở NNS',
                'Bốn hàng xu với các giá 1, 3, 5 và một cung cho mỗi cặp đồng ngửa', 'Hình vuông 3 nhân 3 và hình vuông 2 nhân 2, khác nhau một viền năm ô nhỏ',
                'Hai cầu thang bằng nhau gồm các ô nhỏ ghép kín hình chữ nhật 4 nhân 5', 'Mười sáu cột cho các hàng bốn đồng xu, từ 0 đến 10 phút',
                'Năm bước: hai cách thử đầu, mọi hàng nhỏ, giá và phần bớt, từng loại nước đi, chỉ một đáp số']),
}


def coin(s, t, x, y, up, r=16, mark=False):
    if mark:
        s.ring(x, y, r + 5, colour=ORANGE, width=3, dash='')
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GOLD if up else TAIL}" stroke="{RIM if up else GREY}" stroke-width="1.8"/>')
    s.text(x, y + (6 if r > 12 else 5), t['h' if up else 't'], INK, size=17 if r > 12 else 14, bold=up)


def row(s, t, x, y, coins, r=16, gap=38, mark=None):
    """(x, y) is the middle of the first coin."""
    for i, up in enumerate(coins):
        coin(s, t, x + i * gap, y, up, r, mark == i + 1)



def one(t, num):
    s = Sheet(700, 210)
    a = (0, 1, 1)
    for x0, coins, mark in ((90, a, 2), (450, step(a), None)):
        row(s, t, x0, 86, coins, 28, 80, mark)
        for i in range(3):
            s.text(x0 + i * 80, 146, i + 1, size=16)
        s.text(x0 - 40, 146, t['place'], at='end', size=15) if x0 == 90 else None
    s.arrow(308, 86, 394, 86, INK, 3)
    s.text(170, 30, t['two'], bold=True)
    s.text(350, 190, t['turn'], bold=True)
    return s


def river(t, num):
    s = Sheet(700, 250)
    at = {}
    for c in THREE:
        m = clock(c)
        at[c] = (612 - m * 94, 74 if c != (0, 1, 0) else 186)
    for c in THREE:
        if any(c):
            (x1, y1), (x2, y2) = at[c], at[step(c)]
            if y1 == y2:
                s.arrow(x1 + 37, y1, x2 - 38, y2, BLUE, 2.8, head=9)
            else:
                s.arrow(x1 + 28, y1 - 24, x2 - 14, y2 + 38, BLUE, 2.8)
    for c, (x, y) in at.items():
        s.rect(x - 36, y - 18, 72, 36, SAND if any(c) else PALE, None, r=8)
        row(s, t, x - 23, y, c, 11, 23)
        s.text(x, y + 38, clock(c), bold=True, size=17)
    s.text(612 + 12, 112, t['minutes'], at='start', size=15)
    return s


def prices(t, num):
    s = Sheet(700, 370)
    for n, c in enumerate(((1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1))):
        x0, y = 66 + n % 2 * 346, 100 + n // 2 * 186
        row(s, t, x0, y, c, 20, 62)
        pairs = list(combinations(places(c), 2))
        for a, b in pairs:
            h = 52 if b - a == 1 else 100
            xa, xb = x0 + (a - 1) * 62, x0 + (b - 1) * 62
            s.path(f'M{xa} {y-24}Q{(xa+xb)/2} {y-24-h} {xb} {y-24}', stroke=ORANGE, width=3)
            s.text((xa + xb) / 2, y - (30 if b - a == 1 else 54), '−2', bold=True)
        for p in places(c):
            s.text(x0 + (p - 1) * 62, y + 44, f"{2 * p - 1} {t['unit']}", bold=True, size=16)
        cost, less = sum(2 * p - 1 for p in places(c)), 2 * len(pairs)
        assert cost - less == clock(c)
        s.text(x0 + 168, y - 14, f"{t['price']}: {cost}", at='start')
        s.text(x0 + 168, y + 10, f"{t['saved']}: {less}", at='start', size=15)
        s.text(x0 + 168, y + 36, f"{t['take']} {cost - less}", at='start', bold=True)
    return s


def squares(t, num):
    s, u = Sheet(700, 230), 46
    for n, (x0, k) in enumerate(((120, 3), (460, 2))):
        for i in range(k):
            for j in range(k):
                edge = k == 3 and (i == 2 or j == 2)
                s.rect(x0 + i * u, 166 - j * u, u - 4, u - 4, ORANGE if edge else BLUE, r=4, opacity=.85 if edge else .45)
        if k == 2:
            for i, j in ((2, 0), (2, 1), (2, 2), (0, 2), (1, 2)):
                s.add(f'<rect x="{x0+i*u}" y="{166-j*u}" width="{u-4}" height="{u-4}" rx="4" fill="none" stroke="{ORANGE}" stroke-width="1.6" stroke-dasharray="5 4"/>')
        s.text(x0 + 68, 48, t['sq'][n], bold=True)
    s.arrow(284, 124, 436, 124, INK, 2.5)
    s.arrow(436, 150, 284, 150, INK, 2.5)
    s.text(360, 110, t['back'], bold=True)
    return s


def stairs(t, num):
    s, u = Sheet(700, 250), 44
    for i in range(5):
        for j in range(4):
            low = j < i
            s.rect(240 + i * u, 168 - j * u, u - 4, u - 4, BLUE if low else ORANGE, r=4, opacity=.6 if low else .75)
    s.text(350, 236, t['stair'], bold=True)
    return s


def bars(t, num):
    s, y0, u = Sheet(700, 360), 262, 20
    for m in (0, 2, 4, 6, 8, 10):
        s.line(50, y0 - m * u, 690, y0 - m * u, PALE, 1.5)
        s.text(42, y0 - m * u + 5, m, at='end', size=15)
    for n, c in enumerate(FOUR):
        x = 58 + n * 39.5
        s.rect(x, y0 - clock(c) * u, 30, clock(c) * u, BLUE, r=3, opacity=.75)
        for i, up in enumerate(c):
            s.text(x + 15, y0 + 22 + i * 19, t['h' if up else 't'], size=15, bold=bool(up))
    s.line(50, y0 - 5 * u, 690, y0 - 5 * u, ORANGE, 2.5, '8 5')
    s.text(60, y0 - 5 * u - 9, t['mean'], at='start', bold=True)
    s.text(42, 34, t['minutes'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, f in enumerate([one, river, prices, squares, stairs, bars, road]):
        f(t, num).save(f'{n + 1:02}', lang, t['titles'][n])


assert len(THREE) == 8 and len(FOUR) == 16
both(draw, TEXT)
