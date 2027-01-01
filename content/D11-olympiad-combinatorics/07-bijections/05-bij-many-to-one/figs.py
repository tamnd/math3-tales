"""The five pictures of D11 7.5: couples in a row, drawn from the rows in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import APART, BOTH, MISSED, SIX, THREE, TWO, back, rows, together, walk

COAT = {'h': '#2f6f8f', 'g': '#a8561c', 's': '#6b5b8c'}
TEXT = {
    'en': dict(
        names=dict(h='h', g='g', s='s', H='H', G='G', S='S'),
        sides=['no couple', 'side by side', 'at least one couple', 'side by side'], eg='for example',
        bars=['four people, 24 rows', 'six people, 720 rows'], hats='hats side by side: {}', half='half',
        walk=['before: no couple side by side', 'after: exactly one', 'the way back: find the couple', 'the left one goes to the front'],
        cols=['no couple side by side', 'exactly one'], free='never reached: two couples side by side',
        missed=['two couples side by side', 'one couple, but at the front'], never='never reached',
        kinds=[['equally many'], ['fewer on the left'], ['always three meet:', 'divide by 3'], ['no more on the right', 'than on the left']],
        titles=['Two rows of four people, one under each side of the slate: H G h g without a couple side by side, G H h g with one', 'Two bars: 12 of 24 rows are one half, 240 of 720 rows are one third',
                'The first person H walks over G and stops before h. Backwards the left one of the couple goes to the front',
                'Eight rows on the left, eight rows on the right, eight arrows. Below are eight more rows without an arrow',
                'H S G h s g becomes S G H h s g. Below are two rows without an arrow: H h S G g s and H h G s g S',
                'Four small diagrams with dots and arrows between two columns']),
    'vi': dict(
        names=dict(h='m', g='g', s='k', H='M', G='G', S='K'),
        sides=['không có cặp nào', 'đứng sát nhau', 'ít nhất một cặp', 'đứng sát nhau'], eg='ví dụ',
        bars=['bốn người, 24 hàng', 'sáu người, 720 hàng'], hats='cặp đội mũ sát nhau: {}', half='một nửa',
        walk=['lúc trước: không có cặp nào sát nhau', 'lúc sau: đúng một cặp', 'lối về: tìm cặp đứng sát nhau', 'người bên trái về chỗ đầu tiên'],
        cols=['không có cặp nào sát nhau', 'đúng một cặp'], free='không hàng nào biến thành: cả hai cặp đứng sát nhau',
        missed=['hai cặp đứng sát nhau', 'một cặp, nhưng ở hai chỗ đầu'], never='không hàng nào biến thành',
        kinds=[['hai bên bằng nhau'], ['bên trái ít hơn'], ['luôn ba thứ gặp nhau:', 'chia cho 3'], ['bên phải không', 'nhiều hơn bên trái']],
        titles=['Hai hàng bốn người, mỗi hàng dưới một bên của tấm bảng: M G m g không có cặp nào sát nhau, G M m g có một cặp', 'Hai thanh: 12 trong 24 hàng là một nửa, 240 trong 720 hàng là một phần ba',
                'Người đứng đầu M đi qua G và dừng trước m. Lối về: người bên trái của cặp về chỗ đầu tiên',
                'Tám hàng bên trái, tám hàng bên phải, tám mũi tên. Phía dưới là tám hàng nữa không có mũi tên',
                'M K G m k g thành K G M m k g. Phía dưới là hai hàng không có mũi tên: M m K G g k và M m G k g K',
                'Bốn sơ đồ nhỏ với chấm tròn và mũi tên giữa hai cột']),
}


def people(s, x, y, row, t, r=14, step=34):
    """A row of people with its first place at x. A solid frame joins each couple that stands side by side."""
    for i in together(row):
        s.rect(x + i * step - r - 4, y - r - 4, step + 2 * r + 8, 2 * r + 8, '#fff6e6', ORANGE, 2.4, r=r + 4)
    for i, p in enumerate(row):
        s.dot(x + i * step, y, COAT[p.lower()], r, t['names'][p])
    return x + (len(row) - 1) * step


def slate(t, num):
    s = Sheet(700, 210)
    s.rect(70, 12, 560, 186, '#fff', INK, 3, r=8)
    s.line(350, 12, 350, 198, INK, 2, '7 6')
    for i, row in enumerate(('HGhg', walk('HGhg'))):
        x = 210 + i * 280
        s.text(x, 42, t['sides'][2 * i], size=16, bold=True)
        s.text(x, 62, t['sides'][2 * i + 1], size=16, bold=True)
        people(s, x - 69, 116, row, t, 18, 46)
        s.text(x, 168, t['eg'], '#666', size=14, italic=True)
    return s


def bars(t, num):
    s = Sheet(700, 222)
    for i, who in enumerate((TWO, THREE)):
        everything = rows(who)
        hats = sum('Hh' in r or 'hH' in r for r in everything)
        y, part = 46 + i * 92, 600 * hats / len(everything)
        s.text(50, y - 10, t['bars'][i], at='start', size=16, bold=True)
        s.rect(50, y, 600, 40, '#fff', INK, 1.6, r=3)
        s.rect(50, y, part, 40, '#dbe7ee', BLUE, 2.4, r=3)
        s.text(50 + part / 2, y + 26, t['hats'].format(num(hats)), size=14)
    s.line(350, 28, 350, 186, INK, 2, '6 5')
    s.text(350, 208, t['half'], size=15, bold=True)
    return s


def over(t, num):
    s = Sheet(700, 300)
    row = 'HGhg'
    for k, (a, b) in enumerate(((row, walk(row)), (walk(row), back(walk(row))))):
        y, w = 74 + k * 152, t['walk']
        people(s, 76, y, a, t, 18, 56)
        people(s, 452, y, b, t, 18, 56)
        s.arrow(280, y, 410, y, INK, 2.6)
        s.text(160, y + 52, w[2 * k], size=14)
        s.text(536, y + 52, w[2 * k + 1], size=14)
        if k == 0:
            s.path(f'M76 {y - 24}C86 {y - 62} 146 {y - 62} 157 {y - 32}', 'none', ORANGE, 2.6)
            s.arrow(156, y - 36, 160, y - 21, ORANGE, 2.6)
        else:
            s.path(f'M130 {y - 26}C122 {y - 56} 88 {y - 56} 79 {y - 32}', 'none', ORANGE, 2.6)
            s.arrow(80, y - 36, 76, y - 21, ORANGE, 2.6)
    return s


def eight(t, num):
    s = Sheet(700, 500)
    s.text(189, 24, t['cols'][0], size=16, bold=True)
    s.text(511, 24, t['cols'][1], size=16, bold=True)
    for i, row in enumerate(APART):
        y = 54 + i * 40
        people(s, 138, y, row, t, 13)
        s.arrow(266, y, 432, y, INK, 2)
        people(s, 460, y, walk(row), t, 13)
    s.line(30, 372, 670, 372, GREY, 1.4, '6 5')
    s.text(350, 396, t['free'], size=15, bold=True)
    for i, row in enumerate(BOTH):
        people(s, 32 + i % 4 * 172, 428 + i // 4 * 46, row, t, 13, 40)
    return s


def six(t, num):
    s = Sheet(700, 222)
    people(s, 50, 52, SIX, t, 16, 44)
    s.arrow(304, 52, 396, 52, INK, 2.6)
    people(s, 430, 52, walk(SIX), t, 16, 44)
    s.line(30, 92, 670, 92, GREY, 1.4, '6 5')
    for row, x, words in zip(MISSED, (50, 430), t['missed'], strict=True):
        people(s, x, 134, row, t, 16, 44)
        s.text(x + 110, 180, words, size=15)
        s.text(x + 110, 202, t['never'], size=15)
    return s


def kinds(t, num):
    s = Sheet(700, 246)
    walks = ((4, 4, (0, 1, 2, 3)), (3, 4, (0, 1, 2)), (6, 2, (0, 0, 0, 1, 1, 1)), (6, 3, (0, 1, 1, 1, 2, 2)))
    for i, (a, b, to) in enumerate(walks):
        x = 8 + i * 173
        s.rect(x, 10, 165, 172, SAND if i % 2 else PALE, GREY, r=10)
        ya = [96 + (j - (a - 1) / 2) * (26 if a > 4 else 36) for j in range(a)]
        yb = [96 + (j - (b - 1) / 2) * (78 if b == 2 else 36 if b == 4 else 52) for j in range(b)]
        if i == 1:
            ya = yb[:3]
        hit = [0] * b
        for j, k in enumerate(to):
            n = to.count(k)
            s.arrow(x + 42, ya[j], x + 114, yb[k] + (hit[k] - (n - 1) / 2) * 7, INK, 1.8)
            hit[k] += 1
        for y in ya:
            s.dot(x + 32, y, BLUE, 7)
        for k, y in enumerate(yb):
            if hit[k]:
                s.dot(x + 128, y, ORANGE, 9)
            else:
                s.ring(x + 128, y, 9, 9, ORANGE, 2.4, None)
        for j, words in enumerate(t['kinds'][i]):
            s.text(x + 82, 206 + j * 20, words, size=15, bold=True)
    return s


PICTURES = [slate, bars, over, eight, six, kinds]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
