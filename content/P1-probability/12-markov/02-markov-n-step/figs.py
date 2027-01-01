"""The pictures of tale 12.2, drawn from the tables in sums.py."""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOAT, P2, P, garden_after, times

TEXT = {
    'en': dict(
        places=['garden', 'tea house', 'kite loft', 'orchard', 'ferry'], days=['Monday', 'Tuesday', 'Wednesday'], total='together', first='the first table', second='the second table', cell='the cell',
        start=['start in the garden', 'start at the tea house'], nights=['1 night', '2 nights', '3 nights', '4 nights'], town='town bank', middle='middle', far='far bank', product='the product', boat='the boat',
        road=[('Two nights', 'a place in between'), ('Add up the ways', '1/4 + 4 · 1/24 = 5/12'), ('One row, one column', 'P · P for all places'), ('The sum of the row', 'finds a mistake'), ('Four nights', 'two nights, twice'),
              ('Not for the ferry', 'it remembers more')],
        titles=['Three columns of places for Monday, Tuesday and Wednesday, with lines for the possible steps and a question mark at the end', 'Five ways from the garden back to the garden and three ways from the garden to the orchard, each with its chance',
                'The row of the garden times the column of the garden gives five twelfths', 'Two broken lines for the chance of the garden after one to four nights. They come close to each other near 0.4',
                'Bars for the ferry after half an hour: the product has one half at each bank, the boat is at the far bank', 'Six steps from two nights to many']),
    'vi': dict(
        places=['khu vườn', 'quán trà', 'gác diều', 'vườn quả', 'bến phà'], days=['thứ Hai', 'thứ Ba', 'thứ Tư'], total='tất cả', first='bảng thứ nhất', second='bảng thứ hai', cell='ô của tích',
        start=['xuất phát từ khu vườn', 'xuất phát từ quán trà'], nights=['1 đêm', '2 đêm', '3 đêm', '4 đêm'], town='bờ phố', middle='giữa sông', far='bờ kia', product='tích hai bảng', boat='con phà',
        road=[('Hai đêm', 'có một nơi ghé ở giữa'), ('Cộng các đường', '1/4 + 4 · 1/24 = 5/12'), ('Một hàng, một cột', 'P · P cho mọi nơi'), ('Tổng của một hàng', 'chỉ ra chỗ sai'), ('Bốn đêm', 'hai đêm, hai lần'),
              ('Con phà thì không', 'nó còn nhớ chiều đi')],
        titles=['Ba cột ghi các nơi của thứ Hai, thứ Ba, thứ Tư, có đường nối các bước có thể xảy ra và một dấu hỏi ở cuối', 'Năm đường từ khu vườn về khu vườn và ba đường từ khu vườn đến vườn quả, mỗi đường kèm xác suất',
                'Hàng của khu vườn nhân với cột của khu vườn được năm phần mười hai', 'Hai đường gấp khúc cho xác suất của khu vườn sau một đến bốn đêm. Chúng lại gần nhau ở quanh 0,4',
                'Các thanh cho con phà sau nửa tiếng: tích hai bảng chia đều cho hai bờ, còn con phà thì ở bờ kia', 'Sáu bước từ hai đêm đến nhiều đêm']),
}


def tag(s, x, y, words, home=False, w=96):
    s.rect(x - w / 2, y - 17, w, 34, '#fbe3cd' if home else '#dfe9f5', INK, r=15)
    s.text(x, y + 5, words, bold=home, size=15)


def frac(x):
    return f'{x.numerator}/{x.denominator}'


def trellis(t, num):
    s = Sheet(700, 326)
    xs, ys = (90, 330, 560), [66 + 58 * i for i in range(5)]
    for x, day in zip(xs, t['days'], strict=False):
        s.text(x, 28, day, bold=True)
    for j in range(5):
        s.line(xs[0] + 50, ys[0], xs[1] - 50, ys[j], ORANGE, 2)
        for k in range(5):
            if P[j][k]:
                s.line(xs[1] + 50, ys[j], xs[2] - 50, ys[k], ORANGE if j == 0 else BLUE, 1.4)
    tag(s, xs[0], ys[0], t['places'][0], True)
    for x in xs[1:]:
        for i in range(5):
            tag(s, x, ys[i], t['places'][i], i == 0)
    s.text(655, 198, '?', ORANGE, size=60, bold=True)
    return s


def ways(t, num):
    s = Sheet(700, 360)
    for side, goal in enumerate((0, 3)):
        x0, y = 8 + 352 * side, 36
        for k in range(5):
            chance = P[0][k] * P[k][goal]
            if not chance:
                continue
            tag(s, x0 + 46, y, t['places'][0], True, 88)
            tag(s, x0 + 162, y, t['places'][k], k == 0, 88)
            tag(s, x0 + 278, y, t['places'][goal], goal == 0, 88)
            s.arrow(x0 + 92, y, x0 + 116, y, GREY, 2, head=9)
            s.arrow(x0 + 208, y, x0 + 232, y, GREY, 2, head=9)
            s.text(x0 + 162, y + 34, f'{frac(P[0][k])} · {frac(P[k][goal])} = {frac(chance)}', size=14)
            y += 58
        s.line(x0 + 40, 316, x0 + 284, 316, GREY, 1.5)
        s.text(x0 + 162, 342, f'{t["total"]}: {frac(P2[0][goal])}', bold=True)
    s.line(345, 20, 345, 346, PALE, 2)
    return s


def product(t, num):
    s = Sheet(700, 290)
    s.text(147, 30, t['first'], bold=True, size=15)
    s.text(437, 30, t['second'], bold=True, size=15)
    s.text(632, 30, t['cell'], bold=True, size=15)

    def show(m):
        return [[frac(x) if x else '0' for x in map(F, row)] for row in m]
    s.matrix(20, 52, show(P), 46, 36, lambda i, j: (ORANGE, .35) if i == 0 else (SAND, 1))
    s.text(292, 160, '·', bold=True, size=30)
    s.matrix(312, 52, show(P), 46, 36, lambda i, j: (BLUE, .3) if j == 0 else (SAND, 1))
    s.text(585, 160, '=', bold=True, size=24)
    s.rect(604, 124, 56, 54, SAND, INK, r=6)
    s.text(632, 157, frac(P2[0][0]), bold=True, size=18)
    s.text(350, 278, ' + '.join(f'{frac(P[0][k])} · {frac(P[k][0])}' for k in range(5)), size=16)
    return s


def four(t, num):
    s = Sheet(700, 312)
    rows = garden_after(4)
    x = [130 + 145 * n for n in range(4)]

    def y(p):
        return 262 - (float(p) - .3) * 1050
    for p in (.3, .35, .4, .45, .5):
        s.line(84, y(p), 640, y(p), PALE, 1.5)
        s.text(74, y(p) + 5, num(p, 2), GREY, at='end', size=14)
    for k, colour in enumerate((ORANGE, BLUE)):
        s.curve([(x[n], y(rows[n][k])) for n in range(4)], colour)
        for n in range(4):
            s.dot(x[n], y(rows[n][k]), colour, 6)
    s.text(x[0] + 18, y(rows[0][0]) - 10, t['start'][0], at='start', bold=True)
    s.text(x[0] + 18, y(rows[0][1]) + 22, t['start'][1], at='start', bold=True)
    for n in range(4):
        s.text(x[n], 292, t['nights'][n], size=15)
    return s


def ferry(t, num):
    s = Sheet(700, 216)
    half = times(BOAT, BOAT)[0]
    for k, (name, row) in enumerate(((t['product'], half), (t['boat'], [0, 0, 1]))):
        x = 100 + 340 * k
        s.text(x + 10, 26, name, at='start', bold=True)
        s.line(x, 40, x, 198, GREY, 1.5)
        for j, place in enumerate((t['town'], t['middle'], t['far'])):
            top = 50 + 50 * j
            s.text(x - 8, top + 20, place, at='end', size=15)
            if row[j]:
                s.bar(x, top, float(row[j]) * 190, 28, BLUE if k == 0 else ORANGE)
            s.text(x + float(row[j]) * 190 + 10, top + 20, frac(F(row[j])) if row[j] not in (0, 1) else str(row[j]), at='start')
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = (trellis, ways, product, four, ferry, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
