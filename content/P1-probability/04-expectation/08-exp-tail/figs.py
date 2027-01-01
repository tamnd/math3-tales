"""The six pictures of P1 4.8, drawn from the letters and the chances in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import LETTERS, ferry, left, purse

BRASS, IRON, WOOD = '#c9a24a', '#8d99a6', '#d9b382'
TEXT = {
    'en': dict(
        rows='by rows', cols='by columns', sums=['30 + 60 + 60 + 40 + 50 = 240', '100 + 70 + 40 + 20 + 10 = 240'], morning='morning', one='one box = 10 letters', unit='pennies',
        who=['a coin until the first head', 'a die until the first six'], throw='throw', area='area {}',
        still='the chance that the ferry is still missing', minutes='minutes', mean='mean 20',
        hooks='each pull: 1 penny', more='and so on',
        price='fair price {}', big='1,048,576',
        road=[('Two ways to count', '240 both times'), ('Rows and columns', 'the same boxes'), ('Still waiting', 'add these chances'),
              ('Begin with 1', 'or be 1 too large'), ('Area under a curve', 'the ferry: 20 minutes'), ('Doubling game', 'infinite, or 11 pennies')],
        titles=['Two equal staircases of boxes. The rows have the lengths 1, 1, 1, 2, 2, 2, 3, 3, 4, 5, the columns the heights 10, 7, 4, 2, 1',
                'Columns 1, 1/2, 1/4 and so on for the coin, and slowly falling columns for the die',
                'A curve that falls from 1 to 0 in 60 minutes, and a rectangle of the width 20 with the same area',
                'A rod with hooks at 2, 4, 8, 16, 32, each weight half as large as the one before',
                'Three chests with 32, 1024 and 1,048,576 pennies and the prices 6, 11 and 21',
                'Six steps from two ways of counting to the doubling game']),
    'vi': dict(
        rows='theo hàng', cols='theo cột', sums=['30 + 60 + 60 + 40 + 50 = 240', '100 + 70 + 40 + 20 + 10 = 240'], morning='buổi thứ', one='một hộp = 10 lá thư', unit='xu',
        who=['đồng xu, tới mặt ngửa đầu tiên', 'xúc xắc, tới mặt sáu đầu tiên'], throw='lần', area='diện tích {}',
        still='xác suất để phà vẫn chưa tới', minutes='phút', mean='trung bình 20',
        hooks='sức kéo của mỗi móc: 1 xu', more='và cứ thế',
        price='giá công bằng {}', big='1 048 576',
        road=[('Hai cách đếm', 'cả hai ra 240'), ('Hàng và cột', 'vẫn những chiếc hộp ấy'), ('Còn đang chờ', 'cộng các xác suất ấy'),
              ('Bắt đầu từ 1', 'kẻo thừa ra 1'), ('Diện tích', 'chuyến phà: 20 phút'), ('Trò chơi gấp đôi', 'vô cực, hay 11 xu')],
        titles=['Hai cầu thang hộp giống nhau. Các hàng dài 1, 1, 1, 2, 2, 2, 3, 3, 4, 5, các cột cao 10, 7, 4, 2, 1',
                'Các cột 1, 1/2, 1/4 và cứ thế của đồng xu, và các cột giảm chậm của xúc xắc',
                'Đường cong giảm từ 1 về 0 trong 60 phút, và hình chữ nhật rộng 20 có cùng diện tích',
                'Thanh có móc ở 2, 4, 8, 16, 32, quả cân sau nhẹ bằng nửa quả trước',
                'Ba cái hòm có 32, 1024 và 1 048 576 xu, với các giá 6, 11 và 21',
                'Sáu bước, từ hai cách đếm tới trò chơi gấp đôi']),
}
TINT = ['#2f6f8f', '#c2410c', '#4d7c5a', '#8a6bb0', '#b8860b']


def boxes(t, num):
    s = Sheet(700, 370)
    b = 26
    rows = [k for k, v in LETTERS.items() for _ in range(v // 10)]
    for x0, k in ((105, 0), (445, 1)):
        s.text(x0 + 75, 28, t['rows'] if k == 0 else t['cols'], bold=True)
        for i, length in enumerate(rows):
            for j in range(length):
                s.rect(x0 + j * b, 44 + i * b, b, b, TINT[length - 1 if k == 0 else j], '#ffffff', 1.5, opacity=.75)
        for j in range(5):
            s.text(x0 + (j + .5) * b, 324, num(j + 1) if k == 0 else num(left(LETTERS, j + 1)), GREY if k == 0 else TINT[j], size=14, bold=k == 1)
        if k == 0:
            for length, v in LETTERS.items():
                own = [i for i, r in enumerate(rows) if r == length]
                s.text(x0 - 12, 44 + (sum(own) / len(own) + .5) * b + 5, num(length * v), TINT[length - 1], at='end', bold=True)
        s.text(x0 + 75, 356, t['sums'][k], size=15)
        s.text(x0 - 12, 34 if k == 0 else 324, t['unit'], GREY, at='end', size=14)
    s.text(93, 324, t['morning'], GREY, at='end', size=14)
    s.text(265, 140, t['one'], GREY, at='start', size=14)
    return s


def wait(t, num):
    s = Sheet(700, 270)
    base, h = 215, 150
    for x0, q, n, k in ((50, .5, 8, 0), (370, 1 / 6, 11, 1)):
        u = 28 if k == 0 else 26
        for j in range(n):
            p = (1 - q) ** j
            s.rect(x0 + j * u, base - p * h, u, p * h, BLUE if k == 0 else ORANGE, '#ffffff', 1.2, opacity=.8)
            s.text(x0 + (j + .5) * u, base + 20, num(j + 1), GREY, size=14)
        s.line(x0 - 8, base, x0 + n * u + 16, base, INK, 1.8)
        s.text(x0 - 12, base - h + 6, 1, GREY, at='end', size=14)
        s.text(x0 + 140, 30, t['who'][k], bold=True, size=15)
        s.text(x0 + (170 if k == 0 else 215), 92, t['area'].format(2 if k == 0 else 6), BLUE if k == 0 else ORANGE, bold=True)
        s.text(x0 + 130, base + 44, t['throw'], GREY, size=14)
    return s


def quay(t, num):
    s = Sheet(700, 320)
    x0, base, u, h = 80, 260, 9, 190
    s.rect(x0, base - h, 20 * u, h, GREY, GREY, 1.4, opacity=.2)
    points = [(x0 + x * u, base - ferry(x) * h) for x in range(61)]
    s.poly([(x0, base), *points], ORANGE, None, opacity=.22)
    s.curve(points, ORANGE, 3)
    s.line(x0 - 8, base, x0 + 63 * u, base, INK, 1.8)
    s.line(x0, base + 8, x0, base - h - 20, INK, 1.8)
    for x in range(0, 61, 10):
        s.line(x0 + x * u, base - 4, x0 + x * u, base + 4, INK, 1.4)
        s.text(x0 + x * u, base + 24, num(x), ORANGE if x == 20 else INK, size=15, bold=x == 20)
    s.text(x0 - 12, base - h + 5, 1, at='end', size=15)
    s.text(x0 + 30 * u, base + 48, t['minutes'], GREY, size=15)
    s.text(x0 + 24 * u, base - h + 38, t['still'], ORANGE, at='start', bold=True, size=15)
    s.text(x0 + 24 * u, base - h + 8, t['mean'], GREY, at='start', bold=True, size=15)
    return s


def game(t, num):
    s = Sheet(700, 220)
    y, u, x0 = 80, 14, 40
    s.rect(x0 - 10, y - 5, 34.5 * u + 10, 8, BRASS, INK, 1.2)
    for n in range(1, 6):
        v = 2 ** n
        x = x0 + v * u
        s.line(x, y - 5, x, y + 3, INK, 1.2)
        s.text(x, y - 16, v, bold=True)
        r = 34 * (1 / v) ** .5
        s.line(x, y + 3, x, y + 24, INK, 1.4)
        s.path(f'M{x - r * .42:.1f} {y + 24}h{r * .84:.1f}l{r * .16:.1f} {1.5 * r:.1f}h{-1.16 * r:.1f}z', fill=IRON, stroke=INK, width=1.2)
        s.text(x, y + 84, f'1/{v}', GREY, size=14)
    s.text(x0 + 34.5 * u + 12, y + 4, t['more'], GREY, at='start', size=15)
    s.text(x0 + 17 * u, y + 122, t['hooks'], ORANGE, bold=True)
    return s


def chests(t, num):
    s = Sheet(700, 270)
    s.line(20, 196, 680, 196, GREY, 2)
    for x, turns, w in ((110, 5, 70), (310, 10, 130), (550, 20, 230)):
        h = w * .62
        s.path(f'M{x - w / 2} {196 - h * .62:.1f}q0 {-h * .4:.1f} {w / 2} {-h * .4:.1f}q{w / 2} 0 {w / 2} {h * .4:.1f}z', fill=WOOD, stroke=INK, width=1.6)
        s.rect(x - w / 2, 196 - h * .62, w, h * .62, WOOD, INK, 1.6)
        s.rect(x - 6, 196 - h * .62 - 5, 12, 14, BRASS, INK, 1.2)
        s.text(x, 222, t['big'] if turns == 20 else 2 ** turns, bold=True)
        s.text(x, 254, t['price'].format(num(int(purse(turns)))), ORANGE, bold=True)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((boxes, wait, quay, game, chests, way)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
