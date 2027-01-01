"""The pictures of A2 7.4, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LEFT, RIGHT, TURNS, shapes, use

BRASS, IRON = '#d9b36c', '#8d949c'
TEXT = {
    'en': dict(
        left='left plate', right='right plate', before='before', after='after a beat', gone='gone', key='the key', forget='dial 3 is forgotten',
        free=['r and t stand twice:', 'column 1 copies from column 2,', 'column 3 copies from column 4', '?  any number'], cols='columns of S', line='columns 1 and 3: one line',
        product='product', last='last', steps=['2 steps', '3 steps', '4 steps'], same='the longest stairs are equal',
        road=[('Both recipes agree', 'm = x²,  χ = x⁴'), ('The key', 'SA = BS, invertible'), ('It turns and forgets', '(a, b, c, d) to (a, b, d, 0)'), ('On one line', '(r, 0, 0, 0), (t, 0, 0, 0)'), ('Invariant factors', 'x², x²  and  x, x, x²'), ('Four dials', '2 + 2  and  2 + 1 + 1')],
        titles=['An iron door with two plates on hooks, a keyhole between them and a black cat on the mat',
                'Left, the numbers of dials 2 and 4 move to dials 1 and 3, right only the number of dial 2 moves to dial 1',
                'The key takes dials 1 and 2 to 1 and 2, dial 4 to dial 3, and dial 3 nowhere',
                'A table of four columns. Columns 1 and 3 are r, 0, 0, 0 and t, 0, 0, 0, and r and t stand again in row 2 of columns 2 and 4',
                'Two labels: x², x² for the left plate and x, x, x² for the right plate',
                'Stairs as rows of boxes: 2 and 1+1, 3, 2+1 and 1+1+1, 4, 3+1, 2+2, 2+1+1 and 1+1+1+1, with 2+2 and 2+1+1 marked',
                'The steps of the tale, each with its formula: both recipes agree, the key, it turns and forgets, on one line, invariant factors, four dials']),
    'vi': dict(
        left='biển trái', right='biển phải', before='lúc đầu', after='sau một nhịp', gone='mất', key='chiếc chìa', forget='mặt số 3 bị bỏ quên',
        free=['r và t có mặt hai lần:', 'cột 1 chép từ cột 2,', 'cột 3 chép từ cột 4', '?  số nào cũng được'], cols='các cột của S', line='cột 1 và cột 3: một đường thẳng',
        product='tích', last='cuối', steps=['2 nấc', '3 nấc', '4 nấc'], same='cầu thang dài nhất bằng nhau',
        road=[('Chung hai đa thức', 'm = x²,  χ = x⁴'), ('Chìa khóa', 'SA = BS, khả nghịch'), ('Xoay mà quên', '(a, b, c, d) thành (a, b, d, 0)'), ('Một đường thẳng', '(r, 0, 0, 0), (t, 0, 0, 0)'), ('Nhân tử bất biến', 'x², x²  và  x, x, x²'), ('Bốn mặt số', '2 + 2  và  2 + 1 + 1')],
        titles=['Cánh cửa sắt có hai tấm biển treo trên móc, ổ khóa ở giữa và một con mèo đen trên thảm',
                'Bên trái, số ở mặt số 2 và 4 sang mặt số 1 và 3, bên phải chỉ có số ở mặt số 2 sang mặt số 1',
                'Chìa đưa mặt số 1, 2 sang 1, 2, đưa mặt số 4 sang mặt số 3, còn mặt số 3 chẳng đi đâu',
                'Bảng bốn cột. Cột 1 và cột 3 là r, 0, 0, 0 và t, 0, 0, 0, còn r và t có mặt lần nữa ở hàng 2 của cột 2 và cột 4',
                'Hai tấm nhãn: x², x² của biển trái và x, x, x² của biển phải',
                'Cầu thang vẽ bằng các hàng ô: 2 và 1+1, 3, 2+1 và 1+1+1, 4, 3+1, 2+2, 2+1+1 và 1+1+1+1, trong đó 2+2 và 2+1+1 được đánh dấu',
                'Các bước của truyện, mỗi bước một công thức: chung hai đa thức, chìa khóa, xoay mà quên, một đường thẳng, nhân tử bất biến, bốn mặt số']),
}


def cat(s, x, y):
    """A sitting cat, seen from behind."""
    s.path(f'M{x + 20} {y - 4}C{x + 60} {y + 4} {x + 58} {y - 34} {x + 42} {y - 30}', stroke=INK, width=7, extra='stroke-linecap="round"')
    s.add(f'<ellipse cx="{x}" cy="{y - 26}" rx="25" ry="28" fill="{INK}"/><circle cx="{x}" cy="{y - 62}" r="17" fill="{INK}"/>')
    s.poly([(x - 16, y - 68), (x - 13, y - 90), (x - 2, y - 76)], fill=INK)
    s.poly([(x + 16, y - 68), (x + 13, y - 90), (x + 2, y - 76)], fill=INK)


def door(t, num):
    s = Sheet(700, 400)
    s.rect(70, 14, 560, 350, IRON, INK, 3, r=10, opacity=.45)
    for x in (90, 610):
        for y in (34, 344):
            s.dot(x, y, INK, 5)
    for x, m, name, colour in ((110, LEFT, t['left'], BLUE), (406, RIGHT, t['right'], ORANGE)):
        s.arc(x + 92, 44, 12, 0, 180, INK, 4)
        s.rect(x, 58, 184, 172, BRASS, INK, 2, r=8)
        for i, row in enumerate(m):
            for j, a in enumerate(row):
                s.text(x + 32 + 40 * j, 92 + 38 * i, num(a), colour if a else INK, size=20, bold=bool(a))
        s.text(x + 92, 256, name, INK, size=17, bold=True)
    s.dot(350, 150, INK, 11)
    s.poly([(344, 154), (356, 154), (361, 186), (339, 186)], fill=INK)
    s.rect(250, 366, 200, 14, ORANGE, INK, r=5, opacity=.6)
    cat(s, 350, 368)
    return s


def dials(s, x, y, values, num, colour, kept):
    for i, v in enumerate(values):
        on = i in kept
        s.rect(x, y + 50 * i, 58, 40, colour if on else SAND, INK, 1.3, r=7, opacity=.3 if on else 1)
        s.text(x + 29, y + 50 * i + 27, v if isinstance(v, str) else num(v), size=18, bold=on)


def beat(t, num):
    s = Sheet(700, 310)
    for x, m, name, colour in ((60, LEFT, t['left'], BLUE), (400, RIGHT, t['right'], ORANGE)):
        s.text(x + 120, 26, name, colour, size=18, bold=True)
        s.text(x + 29, 58, t['before'], GREY, size=14)
        s.text(x + 211, 58, t['after'], GREY, size=14)
        out = use(m, (1, 2, 3, 4))
        moves = [(j, i) for i, row in enumerate(m) for j, a in enumerate(row) if a]
        letters = 'abcd'
        dials(s, x, 72, letters, num, colour, {j for j, _ in moves})
        dials(s, x + 182, 72, [letters[v - 1] if v else '0' for v in out], num, colour, {i for _, i in moves})
        for j, i in moves:
            s.arrow(x + 64, 92 + 50 * j, x + 176, 92 + 50 * i, colour, 3)
    return s


def forgets(t, num):
    s = Sheet(700, 300)
    s.text(209, 26, t['left'], BLUE, size=17, bold=True)
    s.text(451, 26, t['right'], ORANGE, size=17, bold=True)
    out = use(TURNS, (1, 2, 3, 4))
    dials(s, 180, 46, 'abcd', num, BLUE, {0, 1, 3})
    dials(s, 422, 46, ['abcd'[v - 1] if v else '0' for v in out], num, ORANGE, {0, 1, 2})
    for i, v in enumerate(out):
        if v:
            s.arrow(244, 66 + 50 * (v - 1), 416, 66 + 50 * i, INK, 2.5)
    s.text(330, 56, t['key'], size=15, bold=True)
    s.line(244, 166, 282, 166, ORANGE, 2.5)
    s.line(290, 158, 306, 174, ORANGE, 3)
    s.line(306, 158, 290, 174, ORANGE, 3)
    s.text(350, 278, t['forget'], ORANGE, size=17, bold=True)
    return s


def bits(t, num):
    s = Sheet(700, 320)
    s.text(214, 28, t['cols'], size=16, bold=True)
    for j in range(4):
        s.text(94 + 80 * j, 56, f's{"₁₂₃₄"[j]}', ORANGE if j in (0, 2) else GREY, size=18, bold=True)
        for i in range(4):
            tied = j in (0, 2)
            copied = i == (0 if tied else 1)
            s.rect(58 + 80 * j, 66 + 52 * i, 72, 46, ORANGE if tied else BLUE if copied else SAND, INK, 1.2, r=6, opacity=.35 if tied or copied else 1)
            s.text(94 + 80 * j, 96 + 52 * i, 'rt'[j // 2] if copied else '0' if tied else '?', size=20, bold=tied or copied)
    for i, line in enumerate(t['free']):
        s.text(410, 82 + 24 * i + 10 * (i == 3), line, BLUE if i < 3 else INK, at='start', size=16)
    s.text(410, 222, t['line'], ORANGE, at='start', size=16, bold=True)
    s.text(410, 248, '(r, 0, 0, 0),  (t, 0, 0, 0)', ORANGE, at='start', size=17, bold=True)
    return s


def labels(t, num):
    s = Sheet(700, 260)
    for y, name, entries, colour in ((40, t['left'], ['x²', 'x²'], BLUE), (150, t['right'], ['x', 'x', 'x²'], ORANGE)):
        s.text(20, y + 38, name, colour, at='start', size=17, bold=True)
        x = 130
        for k, e in enumerate(entries):
            w = 160 if e == 'x²' else 80
            s.rect(x, y, w - 6, 60, colour, INK, 1.5, r=7, opacity=.3 if k < len(entries) - 1 else .55)
            s.text(x + w / 2 - 3, y + 38, e, size=21, bold=True)
            x += w
        s.text(x - 83, y - 12, t['last'], GREY, size=15)
        s.text(490, y + 38, f"{t['product']}: {' · '.join(entries)} = x⁴", at='start', size=16)
    return s


def staircase(t, num):
    s = Sheet(700, 240)
    u = 17
    s.line(116, 20, 116, 226, GREY, 1)
    s.line(328, 20, 328, 226, GREY, 1)
    for n, centre in ((2, 58), (3, 222), (4, 514)):
        s.text(centre, 36, t['steps'][n - 2], size=16, bold=True)
        x = {2: 16, 3: 136, 4: 344}[n]
        for shape in shapes(n):
            mark = n == 4 and shape[0] == 2
            for r, k in enumerate(shape):
                for c in range(k):
                    s.rect(x + (u + 1) * c, 56 + (u + 6) * r, u, u, ORANGE if mark else BLUE, INK, 1, r=3, opacity=.75 if r == 0 else .3)
            s.text(x + (u + 1) * shape[0] / 2, 56 + 23 * len(shape) + 18, '+'.join(map(str, shape)), ORANGE if mark else INK, size=14, bold=mark)
            x += (u + 1) * shape[0] + 27
    s.text(514, 216, f"2+2 / 2+1+1: {t['same']}", ORANGE, size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [door, beat, forgets, bits, labels, staircase, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
