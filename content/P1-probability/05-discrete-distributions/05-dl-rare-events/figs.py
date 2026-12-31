"""The pictures of P1 5.5."""
from random import Random

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CAKE, EXPECTED, LUMPS, MONTH, NIGHT, tally

TEXT = {
    'en': dict(
        raisins='raisins in the piece', pieces='pieces', more='5 or more', slots='slots', single='100 single raisins', lumps='ten lumps of ten',
        hours=['10', '11', '12', '1', '2 o\'clock'], minutes='one hour', nights=['drawn from imagination', 'from the notes of the clerk'],
        road=[('A cake', 'a piece gets post'), ('An hour', 'cut into small slots'), ('An empty sky', 'time for tea'),
              ('Two nights', 'clumps and holes'), ('Three crowns', 'but in 50 streets'), ('Lumps', 'the variance tells on them')],
        titles=['A cake in 50 pieces with raisins', 'Rows of pieces for 0, 1, 2, 3, 4 and 5 or more raisins', 'One hour with six stars, cut three times',
                'Two nights with 19 stars each', 'Fifty squares with crowns', 'Two cakes, one with single raisins and one with lumps', 'The steps of the tale']),
    'vi': dict(
        raisins='số quả nho trong miếng', pieces='số miếng', more='từ 5 trở lên', slots='khoảng', single='100 quả nho rời', lumps='mười cục, mỗi cục mười quả',
        hours=['10 giờ', '11 giờ', '12 giờ', '1 giờ', '2 giờ'], minutes='một giờ', nights=['vẽ theo tưởng tượng', 'theo ghi chép của bà thư ký'],
        road=[('Chiếc bánh', 'miếng bánh nhận thư'), ('Một giờ', 'cắt thành khoảng nhỏ'), ('Trời vắng sao', 'đủ để đi pha trà'),
              ('Hai đêm', 'chỗ dày và chỗ trống'), ('Ba vương miện', 'nhưng có tới 50 phố'), ('Nho dính cục', 'phương sai mách cho biết')],
        titles=['Chiếc bánh cắt thành 50 miếng có nho khô', 'Các hàng miếng bánh có 0, 1, 2, 3, 4 và từ 5 quả nho trở lên', 'Một giờ với sáu ngôi sao, cắt theo ba cách',
                'Hai đêm, mỗi đêm 19 ngôi sao', 'Năm mươi ô vuông với các vương miện', 'Hai chiếc bánh, nho rời và nho dính cục', 'Các bước của truyện']),
}
BROWN = '#6b4a2f'
SPOTS = [(x, y) for y in (.22, .5, .78) for x in (.2, .5, .8)]
STARS = [4.2, 16.3, 17.6, 28.7, 41.3, 43.9]


def star(s, x, y, r=7, colour=ORANGE):
    """A small star with four points."""
    q = r * .3
    s.poly([(x, y - r), (x + q, y - q), (x + r, y), (x + q, y + q), (x, y + r), (x - q, y + q), (x - r, y), (x - q, y - q)], fill=colour)


def piece(s, x, y, w, h, count, rng, r=4.5):
    s.rect(x, y, w, h, SAND, '#fff', 2)
    for u, v in rng.sample(SPOTS, count):
        s.dot(x + w * (u + rng.uniform(-.05, .05)), y + h * (v + rng.uniform(-.05, .05)), BROWN, r)


def cake(t, num):
    s, rng = Sheet(700, 330), Random(1)
    s.rect(44, 16, 612, 300, '#d9b27c', INK, 1.5, r=10)
    for i, c in enumerate(CAKE):
        piece(s, 50 + i % 10 * 60, 21 + i // 10 * 58, 60, 58, c, rng, 5)
    return s


def sorted_pieces(t, num):
    s = Sheet(700, 330)
    base, step = 270, 15
    s.line(60, base, 660, base, GREY, 1.5)
    for q in (5, 10, 15):
        s.line(60, base - q * step, 660, base - q * step, PALE, 1)
        s.text(50, base - q * step + 5, num(q), GREY, at='end', size=14)
    kinds = [[c for c in CAKE if min(c, 5) == k] for k in range(6)]
    for k, kind in enumerate(kinds):
        x = 84 + k * 97
        for j, c in enumerate(kind):
            y = base - (j + 1) * step
            s.rect(x, y, 62, step, SAND, '#fff', 1.5)
            for i in range(c):
                s.dot(x + 31 + (i - (c - 1) / 2) * 9.5, y + step / 2, BROWN, 3.2)
        y = base - EXPECTED[k] * step
        s.line(x - 8, y, x + 70, y, INK, 3)
        s.text(x + 31, base + 22, t['more'] if k == 5 else num(k))
    s.text(20, 24, t['pieces'], at='start', size=15)
    s.text(660, 318, t['raisins'], at='end', size=15)
    return s


def slots(t, num):
    s = Sheet(700, 270)
    x0, w = 150, 510
    for row, n in enumerate((12, 30, 120)):
        y = 30 + row * 74
        s.text(x0 - 18, y + 26, f'{num(n)} {t["slots"]}', at='end')
        s.rect(x0, y, w, 40, '#fff')
        for i in range(n):
            here = sum(int(m * n / 60) == i for m in STARS)
            if here:
                s.rect(x0 + i * w / n, y, w / n, 40, BLUE if here == 1 else ORANGE, opacity=.3 if here == 1 else .45)
        for i in range(n + 1):
            s.line(x0 + i * w / n, y, x0 + i * w / n, y + 40, GREY, 1.5 if n < 40 else .6)
        s.line(x0, y, x0 + w, y, GREY, 1.2)
        s.line(x0, y + 40, x0 + w, y + 40, GREY, 1.2)
        for m in STARS:
            star(s, x0 + m * w / 60, y + 20, 6, INK)
    s.arrow(x0 + w / 2 + 50, 244, x0 + w, 244, GREY, 1.5, head=9)
    s.arrow(x0 + w / 2 - 50, 244, x0, 244, GREY, 1.5, head=9)
    s.text(x0 + w / 2, 249, t['minutes'], size=15)
    return s


def nights(t, num):
    s, rng = Sheet(700, 300), Random(3)
    polite = [(i + .5 + rng.uniform(-.27, .27)) * 240 / 19 for i in range(19)]
    for row, times in enumerate((polite, NIGHT)):
        y = 34 + row * 116
        s.text(40, y - 10, t['nights'][row], at='start', bold=True, size=15)
        s.rect(40, y, 620, 76, '#22304a', r=6)
        heights, last, h = Random(4 + row), -9, 0
        for m in times:
            h = (h - 26 if h > 0 else h + 26) if m - last < 6 else heights.uniform(-24, 24)
            last = m
            star(s, 54 + m * 592 / 240, y + 38 + h, 7, '#ffd98a')
    for i, h in enumerate(t['hours']):
        s.line(54 + i * 148, 244, 54 + i * 148, 252, GREY, 1.5)
        s.text(54 + i * 148, 272, h, size=15)
    s.line(54, 244, 646, 244, GREY, 1.5)
    return s


def crown(s, x, y, w):
    h = w * .72
    s.poly([(x - w / 2, y), (x - w / 2, y - h), (x - w / 4, y - h * .5), (x, y - h * 1.1), (x + w / 4, y - h * .5), (x + w / 2, y - h), (x + w / 2, y)], fill=ORANGE)


def streets(t, num):
    s = Sheet(700, 310)
    for i, c in enumerate(MONTH):
        x, y = 52 + i % 10 * 60, 10 + i // 10 * 58
        s.rect(x, y, 54, 52, '#fff' if c < 3 else SAND, GREY if c < 3 else INK, 1.2 if c < 3 else 2.5, r=3)
        for j in range(c):
            dx, dy = {1: [(0, 0)], 2: [(-12, 0), (12, 0)], 3: [(-12, 11), (12, 11), (0, -9)]}[c][j]
            crown(s, x + 27 + dx, y + 33 + dy, 19)
    assert tally(MONTH, 3)[3] == 1
    return s


def lumps(t, num):
    s, rng = Sheet(700, 230), Random(6)
    for side, count in enumerate((CAKE, LUMPS)):
        x0 = 30 + side * 335
        s.text(x0 + 152, 26, t['lumps' if side else 'single'], bold=True, size=15)
        s.rect(x0, 40, 305, 170, '#d9b27c', INK, 1.5, r=6)
        for i, c in enumerate(count):
            x, y = x0 + 5 + i % 10 * 29.5, 45 + i // 10 * 32
            if side:
                s.rect(x, y, 29.5, 32, SAND, '#fff', 1.5)
                for b in range(c // 10):
                    cx, cy = x + 14.7 + (b - (c // 10 - 1) / 2) * 13, y + 16 + (b - (c // 10 - 1) / 2) * 13
                    for j in range(10):
                        a = [(0, 0), (4.4, 0), (-4.4, 0), (2.2, 3.8), (-2.2, 3.8), (2.2, -3.8), (-2.2, -3.8), (0, 7.4), (6.4, 3.6), (-6.4, -3.6)][j]
                        s.dot(cx + a[0], cy + a[1], BROWN, 2.4)
            else:
                piece(s, x, y, 29.5, 32, c, rng, 2.4)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    pictures = [cake, sorted_pieces, slots, nights, streets, lumps, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
