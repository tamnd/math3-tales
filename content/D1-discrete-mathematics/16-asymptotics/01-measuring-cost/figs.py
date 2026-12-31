"""The eight pictures of D1 16.1, drawn from the strips and the searches of sums.py."""
from math import hypot

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ARRIVED, OLIVER, PILOT, ROUND, SORTED, WANTED, by_middle, lengths

TEXT = {
    'en': dict(
        looks='looks', seconds='seconds', pilot='the pilot', oliver='Oliver', first='line 1', last='line 1000', luck=['58 on the first line', '58 on the last line', '58 not in the book'],
        look=['1 look', '1000 looks', '1000 looks'], round='Look', found='found', stages='5 landing stages', ways='6 ways, 12 looks', middle='the middle',
        left='boats left, at most', after='after look', start='start', wrong='closed, and 58 was in it', nothing='nothing is left',
        road=[('Minutes', 'depend on the worker'), ('Steps', 'belong to the method'), ('Worst case', 'a promise T(n)'),
              ('Sorted book', 'look in the middle'), ('Invariant', 'what the cat promises'), ('Ten looks', 'for 1000 boats')],
        titles=['Two bars of looks with the same length 1000, and two bars of seconds with the lengths 250 and 1000',
                'A book of 1000 lines three times: 58 on line 1, on line 1000, and not in the book',
                'A map with five landing stages and six ways, and two marks on each way',
                'Four strips with fifteen sorted numbers. The part that is left shrinks from 15 to 7, 3 and 1, and the cat sits on the rest',
                'A strip with fifteen numbers in the order of arrival. The cat sits on the left part, which contains 58',
                'Fifteen boxes and sixteen boxes with the middle taken away', 'Eleven bars from 1000 down to 0',
                'Six steps: minutes, steps, worst case, sorted book, invariant, ten looks']),
    'vi': dict(
        looks='lần nhìn', seconds='giây', pilot='bác hoa tiêu', oliver='Oliver', first='hàng 1', last='hàng 1000', luck=['58 ở hàng đầu', '58 ở hàng cuối', '58 không có trong sổ'],
        look=['1 lần nhìn', '1000 lần nhìn', '1000 lần nhìn'], round='Lần', found='thấy rồi', stages='5 bến đậu', ways='6 lối nước, 12 lần nhìn', middle='số ở giữa',
        left='số thuyền còn lại nhiều nhất', after='sau lần nhìn', start='lúc đầu', wrong='đã bỏ, mà 58 ở trong đó', nothing='không còn số nào',
        road=[('Số phút', 'tùy người làm'), ('Số bước', 'của chính cách làm'), ('Trường hợp xấu nhất', 'lời hứa T(n)'),
              ('Sổ xếp thứ tự', 'nhìn vào giữa'), ('Bất biến', 'lời hứa của mèo'), ('Mười lần nhìn', 'cho 1000 thuyền')],
        titles=['Hai thanh số lần nhìn dài bằng nhau, 1000, và hai thanh số giây dài 250 và 1000',
                'Một cuốn sổ 1000 hàng vẽ ba lần: 58 ở hàng 1, ở hàng 1000, và không có trong sổ',
                'Bản đồ có năm bến đậu và sáu lối nước, mỗi lối có hai vạch',
                'Bốn băng giấy có mười lăm số đã xếp thứ tự. Phần còn lại ngắn dần từ 15 xuống 7, 3 và 1, mèo ngồi trên phần đã bỏ',
                'Băng giấy có mười lăm số theo thứ tự vào cảng. Mèo ngồi trên phần bên trái, nơi có số 58',
                'Mười lăm ô và mười sáu ô, đã bỏ ô ở giữa', 'Mười một thanh giảm từ 1000 xuống 0',
                'Sáu bước: số phút, số bước, trường hợp xấu nhất, sổ xếp thứ tự, bất biến, mười lần nhìn']),
}
W, GAP = 38, 4


def strip(s, x, y, numbers, keep, mid=None, wanted=None):
    """A strip of numbers. keep(i) says whether the box is still in play."""
    for i, v in enumerate(numbers):
        at = x + i * (W + GAP)
        s.cell(at, y, W, 32, v, BLUE if keep(i) else PALE, .16 if keep(i) else 1, INK if keep(i) else GREY, bold=i == mid)
        if i == mid:
            s.rect(at - 2, y - 2, W + 4, 36, stroke=ORANGE, width=3, r=6)
        if i == wanted:
            s.rect(at - 2, y - 2, W + 4, 36, stroke=INK, width=2, r=6)


def readers(t, num):
    s = Sheet(700, 230)
    for k, (word, speed) in enumerate(((t['pilot'], PILOT), (t['oliver'], OLIVER))):
        y = 40 + k * 90
        s.text(120, y + 32, word, at='end', bold=True)
        s.bar(136, y, 400, 22, BLUE, .8)
        s.text(546, y + 17, f"1000 {t['looks']}", at='start', size=15)
        s.bar(136, y + 30, 400 / speed, 22, ORANGE, .8)
        s.text(146 + 400 / speed, y + 47, f"{1000 // speed} {t['seconds']}", at='start', size=15)
    s.line(136, 26, 136, 200, INK, 1.5)
    return s


def luck(t, num):
    s = Sheet(700, 270)
    for k in range(3):
        x, read = 40 + k * 225, (1, 9, 9)[k]
        for i in range(9):
            if i == 5:
                for d in range(3):
                    s.dot(x + 62 + d * 14, 42 + i * 20 + 6, GREY, 2)
                continue
            hit = (k == 0 and i == 0) or (k == 1 and i == 8)
            s.rect(x, 42 + i * 20, 150, 13, ORANGE if hit else GREY if i < read else SAND, INK if hit else GREY, 1, r=3, opacity=.9 if hit else .45 if i < read else 1)
        s.text(x + 75, 28, t['luck'][k], size=15, bold=True)
        s.text(x + 75, 248, t['look'][k], size=16)
    return s


def harbour(t, num):
    at = {'A': (110, 130), 'B': (260, 55), 'C': (260, 205), 'D': (430, 55), 'E': (430, 205)}
    s = Sheet(700, 260)
    for a, b in ROUND:
        (x, y), (u, v) = at[a], at[b]
        s.line(x, y, u, v, BLUE, 3)
        far = hypot(u - x, v - y)
        c, d = (u - x) / far, (v - y) / far
        for p, q, w in ((x, y, 1), (u, v, -1)):
            m, n = p + w * c * 36, q + w * d * 36
            s.line(m - d * 9, n + c * 9, m + d * 9, n - c * 9, ORANGE, 4)
    for name, (x, y) in at.items():
        s.dot(x, y, INK, 15, name)
    s.text(500, 112, t['stages'], at='start', bold=True)
    s.text(500, 140, t['ways'], at='start')
    return s


def search(t, num):
    steps, _ = by_middle(SORTED, WANTED)
    s = Sheet(700, 392)
    for k, (lo, hi, mid) in enumerate(steps):
        y = 50 + k * 92
        s.text(10, y + 22, f"{t['round']} {k + 1}", at='start', size=14)
        strip(s, 62, y, SORTED, lambda i, lo=lo, hi=hi: lo <= i < hi, mid)
        if k:
            s.add(kit.cat(62 + (W + GAP) * (3 if k < 3 else 4), y - 1, .62))
    s.text(62 + 7 * (W + GAP) + W / 2, 36, t['middle'], size=14)
    s.text(62 + 10 * (W + GAP) + W / 2, 50 + 3 * 92 + 54, t['found'], size=15, bold=True)
    return s


def wrong(t, num):
    s = Sheet(700, 190)
    strip(s, 36, 82, ARRIVED, lambda i: i > 7, 7, ARRIVED.index(WANTED))
    s.add(kit.cat(36 + 5.5 * (W + GAP), 81, .75))
    s.text(36 + 3 * (W + GAP) + W / 2, 142, t['wrong'], size=15, bold=True)
    s.text(36 + 7 * (W + GAP) + W / 2 + 20, 60, t['middle'], at='start', size=14)
    s.text(36 + 11 * (W + GAP) + W / 2, 142, f"21, 55, 30: {t['nothing']}", size=15)
    return s


def halves(t, num):
    s = Sheet(700, 220)
    for n, y in ((15, 50), (16, 140)):
        mid = n // 2
        s.text(26, y + 21, n, size=18, bold=True)
        for i in range(n):
            x = 56 + i * 38 + (8 if i >= mid else 0) + (8 if i > mid else 0)
            s.rect(x, y, 32, 30, ORANGE if i == mid else BLUE, r=4, opacity=.8 if i == mid else .25)
        s.size(56, y + 44, 56 + mid * 38 - 6, y + 44)
        s.text(56 + mid * 19 - 3, y + 38 + 28, mid, bold=True)
        a = 56 + (mid + 1) * 38 + 16
        s.size(a, y + 44, a + (n - mid - 1) * 38 - 6, y + 44)
        s.text(a + (n - mid - 1) * 19 - 3, y + 38 + 28, n - mid - 1, bold=True)
    return s


def shrink(t, num):
    s, row = Sheet(700, 392), lengths(1000)
    s.text(150, 28, t['left'], at='start', size=15, bold=True)
    for k, v in enumerate(row):
        y = 44 + k * 31
        s.text(136, y + 16, t['start'] if k == 0 else f"{t['after']} {k}", at='end', size=14)
        if v:
            s.bar(150, y, v * .46, 20, BLUE, .75)
        s.text(160 + v * .46, y + 16, v, at='start', bold=True)
    s.line(150, 38, 150, 382, INK, 1.5)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((readers, luck, harbour, search, wrong, halves, shrink, road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
