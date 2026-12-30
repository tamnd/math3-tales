"""The seven pictures of N1 4.2, drawn from the piles, the bundles and the album in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALBUM, PILES, bundle, reach

STONE = '#cfc9bb'
TEXT = {
    'en': dict(
        bank='the bank', river='the river', stones='stones in the pile', metres='m over the river', three='the centre of the three', one='the centre of the fourth', all4='the centre of all four',
        edge='edge', half='1/2', lots=['1/3 + 1/4', '1/5 to 1/8', '1/9 to 1/16'], ruler='total, metres', block='one block: from n + 1 = 9 to 2n = 16', missing='pictures still missing', packets='packets, on the average',
        road=[('The terms', 'do they go to 0?'), ('Yes', 'nothing is decided yet'), ('The late blocks', 'are all of them small?'),
              ('No: no sum', '1/2, 2/3, 3/4, ...'), ('Yes: a sum', '±1/2, ±1/4, ±1/8, ...'), ('No: no sum', '1, 1/2, 1/3, ...')],
        titles=['Five flat stones on a bank. Each one hangs out over the river farther than the stone below it',
                'A curve that rises fast at first and then slowly. It passes 2, 3, 4 and 5 metres at 4, 11, 31 and 83 stones',
                'Four stones. Three points mark the centre of the upper three, of the lowest one, and of all four',
                'Bars of the heights 1/3 to 1/16 in three bundles, each with a grey rectangle of the area one half',
                'A ruler with the totals for 1, 2, 4, 8, 16 and 32 stones. Each jump is at least one half',
                'Bars that rise from 1 packet to 50 packets as fewer pictures are missing',
                'Two questions with arrows. Do the terms go to 0? If not, there is no sum. If yes, are all late blocks small? If yes, there is a sum, and if not, there is none']),
    'vi': dict(
        bank='bờ', river='mặt sông', stones='số phiến đá', metres='nhô ra, mét', three='trọng tâm của ba phiến', one='trọng tâm phiến thứ tư', all4='trọng tâm của cả bốn',
        edge='mép', half='1/2', lots=['1/3 + 1/4', '1/5 đến 1/8', '1/9 đến 1/16'], ruler='tổng riêng, mét', block='một đoạn: từ n + 1 = 9 đến 2n = 16', missing='số ảnh còn thiếu', packets='số gói, tính trung bình',
        road=[('Các số hạng', 'có tiến về 0 không?'), ('Có', 'chưa biết được gì'), ('Các đoạn về sau', 'có nhỏ hết không?'),
              ('Không: không có tổng', '1/2, 2/3, 3/4, ...'), ('Có: có tổng', '±1/2, ±1/4, ±1/8, ...'), ('Không: không có tổng', '1, 1/2, 1/3, ...')],
        titles=['Năm phiến đá phẳng trên bờ. Phiến nào cũng nhô ra sông xa hơn phiến nằm dưới',
                'Đường cong lúc đầu lên nhanh rồi chậm dần, qua 2, 3, 4 và 5 mét ở 4, 11, 31 và 83 phiến đá',
                'Bốn phiến đá. Ba điểm chỉ trọng tâm của ba phiến trên, của phiến dưới cùng và của cả bốn',
                'Các cột cao từ 1/3 đến 1/16 chia thành ba bó, mỗi bó có một hình chữ nhật xám diện tích một nửa',
                'Một chiếc thước ghi các tổng riêng ứng với 1, 2, 4, 8, 16 và 32 phiến đá. Bước nhảy nào cũng ít nhất là một nửa',
                'Các cột cao dần từ 1 gói đến 50 gói khi số ảnh còn thiếu giảm đi',
                'Hai câu hỏi nối bằng mũi tên. Các số hạng có tiến về 0 không? Không thì không có tổng. Có thì hỏi tiếp: các đoạn về sau có nhỏ hết không? Có thì có tổng, không thì không có tổng']),
}


def pile(t, num):
    s = Sheet(700, 270)
    unit, edge, top, h = 125, 300, 46, 26
    s.rect(edge, 215, 400, 55, '#cfe3f2')
    s.rect(0, top + 5 * h, edge, 270 - top - 5 * h, '#e3dcc6', INK, 1.5)
    s.text(100, 235, t['bank'], size=16)
    s.text(520, 246, t['river'], size=16)
    names = ['1', '1/2', '1/3', '1/4', '1/5']
    for i in range(5):
        n = 5 - i                     # from the bottom up: stone n
        out = edge + (reach(5) - reach(n - 1)) * unit
        y = top + (n - 1) * h
        s.rect(out - 2 * unit, y, 2 * unit, h, STONE, INK, 1.6)
        step = unit / n
        s.line(out, y + h + 2, out, y + h + 14, ORANGE, 1.5)
        s.line(out - step, y + h + 8, out, y + h + 8, ORANGE, 3)
        s.text(out - step / 2 if n < 4 else out + 6, y + h + 24 if n < 4 else y + h + 14, names[n - 1], ORANGE, 'middle' if n < 4 else 'start', size=15, bold=True)
    return s


def growth(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 80, 270, 6.4, 45
    for v in range(1, 6):
        s.line(x0, y0 - v * h, x0 + 580, y0 - v * h, PALE, 1)
        s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=15)
    s.line(x0, y0, x0 + 580, y0, INK, 1.5)
    s.line(x0, y0, x0, y0 - 5.4 * h, INK, 1.5)
    s.curve([(x0 + n * w, y0 - reach(n) * h) for n in range(1, 91)], BLUE, 3)
    for n in [1] + PILES:
        x, y = x0 + n * w, y0 - reach(n) * h
        if n > 1:
            s.line(x, y, x, y0, GREY, 1.2, '4 4')
        s.dot(x, y, ORANGE, 5)
        s.text(x, y0 + 20, n, size=14)
    s.text(x0 + 290, y0 + 44, t['stones'], size=15)
    s.text(20, 18, t['metres'], at='start', size=15)
    return s


def balance(t, num):
    s = Sheet(700, 282)
    unit, edge, h, y = 150, 360, 30, 130
    steps = [1, 1 / 2, 1 / 3]
    out = edge
    for i, d in enumerate(reversed(steps)):
        out += d * unit
        s.rect(out - 2 * unit, y - (i + 1) * h, 2 * unit, h, STONE, INK, 1.4, opacity=.7)
    s.rect(edge - 2 * unit, y, 2 * unit, h, SAND, INK, 2)
    s.line(edge, 26, edge, y + 108, GREY, 1.5, '5 4')
    s.dot(edge, y - 1.5 * h, BLUE, 7)
    s.text(edge + 14, y - 1.5 * h - 60, t['three'], BLUE, 'start', 15, True)
    s.line(edge + 4, y - 1.5 * h - 8, edge + 26, y - 1.5 * h - 54, BLUE, 1.4)
    s.dot(edge - unit, y + h / 2, INK, 7)
    s.text(edge - unit, y + h + 24, t['one'], at='middle', size=15, bold=True)
    s.dot(edge - unit / 4, y + h / 2, ORANGE, 7)
    s.line(edge - unit / 4, y + h / 2, edge + 30, y + h + 46, ORANGE, 1.4)
    s.text(edge + 36, y + h + 54, t['all4'], ORANGE, 'start', 15, True)
    s.size(edge - unit / 4, y + 62, edge, y + 62)
    s.text(edge - unit / 8, y + 84, '1/4 m', ORANGE, size=15, bold=True)
    s.size(edge - unit, y + 100, edge, y + 100, '1 m', gap=14)
    return s


def bundles(t, num):
    s = Sheet(700, 300)
    x, y0, w, h = 40, 240, 40, 560
    colours = (BLUE, ORANGE, '#398d76')
    for i, k in enumerate((2, 3, 4)):
        b = [float(v) for v in bundle(k)]
        s.rect(x, y0 - b[-1] * h, w * len(b), b[-1] * h, GREY, opacity=.35)
        for j, v in enumerate(b):
            s.rect(x + j * w, y0 - v * h, w, v * h, colours[i], colours[i], 1.6, opacity=.22)
            if i == 0:
                s.text(x + j * w + w / 2, y0 - v * h - 8, f'1/{j + 3}', size=14)
        if i:
            s.text(x + w / 2, y0 - b[0] * h - 8, f'1/{2 ** (k - 1) + 1}', size=14)
            s.text(x + (len(b) - .5) * w, y0 - b[-1] * h - 14 - (6 if i == 1 else 4), f'1/{2 ** k}', size=14)
        mid = x + w * len(b) / 2
        s.rect(mid - 17, y0 - b[-1] * h / 2 - 11, 34, 22, '#fff', r=5)
        s.text(mid, y0 - b[-1] * h / 2 + 6, t['half'], size=16, bold=True)
        s.text(mid + (4 if i == 0 else 0), y0 + 24, t['lots'][i], size=15)
        x += w * len(b) + 24
    s.line(30, y0, 680, y0, INK, 1.5)
    return s


def ruler(t, num):
    s = Sheet(700, 222)
    x0, u, y = 50, 143, 110
    s.line(x0, y, x0 + 4.3 * u, y, INK, 2)
    for v in range(5):
        s.line(x0 + v * u, y - 6, x0 + v * u, y + 6, INK, 1.5)
        s.text(x0 + v * u, y + 26, v, size=15)
    s.text(x0 + 2.15 * u, y + 100, t['ruler'], size=15)
    s.size(x0 + reach(8) * u, y + 44, x0 + reach(16) * u, y + 44, t['block'], gap=8)
    ns = [1, 2, 4, 8, 16, 32]
    for i in range(5):
        a, b = x0 + reach(ns[i]) * u, x0 + reach(ns[i + 1]) * u
        s.path(f'M{a:.1f} {y}Q{(a + b) / 2:.1f} {y - 70} {b:.1f} {y}', stroke=(BLUE, ORANGE)[i % 2], width=2.5)
        s.text((a + b) / 2, y - 46, num(round(reach(ns[i + 1]) - reach(ns[i]), 3), 3), size=14)
    for n in ns:
        s.dot(x0 + reach(n) * u, y, INK, 5)
        s.text(x0 + reach(n) * u, y - 68, f'n = {n}', GREY, size=14)
        s.line(x0 + reach(n) * u, y - 8, x0 + reach(n) * u, y - 62, PALE, 1)
    return s


def album(t, num):
    s = Sheet(700, 310)
    x0, y0, w, h = 70, 250, 12, 4
    for v in (10, 25, 50):
        s.line(x0, y0 - v * h, x0 + ALBUM * w, y0 - v * h, PALE, 1)
        s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=14)
    for i in range(ALBUM):
        left = ALBUM - i
        v = ALBUM / left
        s.rect(x0 + i * w + 1, y0 - v * h, w - 2, v * h, ORANGE if left == 1 else BLUE, opacity=.8)
        if left in (50, 40, 30, 20, 10, 1):
            s.text(x0 + i * w + w / 2, y0 + 20, left, size=14)
    s.line(x0, y0, x0 + ALBUM * w, y0, INK, 1.5)
    s.text(x0 + 25 * w, y0 + 44, t['missing'], size=15)
    s.text(20, 24, t['packets'], at='start', size=15)
    return s


def tree(s, boxes, links, w=208, h=68, down=118, y=14):
    """Boxes at (column, row) and arrows between them. A box with several arrows below it is a question, and each arrow is one answer."""
    at = [(350 + c * 234, y + r * down) for c, r, *_ in boxes]
    for (x, top), (_, _, title, line, *fill) in zip(at, boxes, strict=True):
        s.rect(x - w / 2, top, w, h, fill[0] if fill else SAND, INK, r=9, opacity=.18 if fill else 1)
        s.text(x, top + 29, title, bold=True)
        s.text(x, top + 51, line, size=14)
    for a, ends in links:
        x, top = at[a]
        for b in ends:
            bx, below = at[b]
            if below == top:
                side = 1 if bx > x else -1
                s.arrow(x + side * (w / 2 + 3), top + h / 2, bx - side * (w / 2 + 3), top + h / 2, INK, 2)
                continue
            s.line(x, top + h + 3, x, top + h + 22, INK, 2)
            s.line(x, top + h + 22, bx, top + h + 22, INK, 2)
            s.arrow(bx, top + h + 22, bx, below - 3, INK, 2)


def map_(t, num):
    s = Sheet(700, 214)
    a, b, c, d, e, g = t['road']
    tree(s, [(-1, 0, *a), (0, 0, *b), (1, 0, *c), (-1, 1, *d, ORANGE), (0, 1, *e, BLUE), (1, 1, *g, ORANGE)], [(0, [1, 3]), (1, [2]), (2, [4, 5])])
    return s


def draw(lang, t, num):
    for i, make in enumerate((pile, growth, balance, bundles, ruler, album, map_)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
