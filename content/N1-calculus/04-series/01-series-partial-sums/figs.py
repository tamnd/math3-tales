"""The eight pictures of N1 4.1, drawn from the walks, the pills and the cat in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CAT, PILLS, ROAD, SOFAR, WALK

TEXT = {
    'en': dict(
        inn='inn', bridge='bridge', day='day', metres='metres', left='what is left', band='nearer than 100 m', walked='walked so far',
        whole='the total', third='one third of it', minus='−', blood='mg in the blood', morning='morning', limit='400', winter=['day 1', 'day 2', 'day 3', 'day 4'],
        cats='cats in the room', count='comings and goings', together='together',
        road=[('Endless list', 'the terms of a series'), ('Add with an end', 'the partial sums'), ('Where do they go?', 'the bet about nearness'),
              ('To one number', 'it is the sum'), ('Up, or to and fro', 'there is no sum'), ('Twins or telescope', 'two ways to find the sum')],
        titles=['A road of 1024 metres from an inn to a bridge, with tents at 512, 768, 896, 960 and 992 metres',
                'A square that is cut into one half, a quarter, an eighth and so on. The rest in the corner is as large as the last piece',
                'Ten dots that rise towards the line at 1024 metres. From the fourth dot on they lie in a grey band below the line',
                'Two rows of boxes. The lower row is moved one place to the right. Equal boxes stand one above the other and are crossed out',
                'Bars at 200, 300, 350, 375 and so on below a dashed line at 400',
                'Four rows with a plus box and a minus box. Each minus box has the same fraction as the next plus box',
                'Dots that jump between 1 and 0',
                'A chain of three boxes: endless list, add with an end, where do they go. Then a fork: to one number, which is the sum, or up or to and fro, and there is no sum']),
    'vi': dict(
        inn='quán trọ', bridge='cầu', day='ngày', metres='mét', left='phần còn lại', band='cách chưa tới 100 m', walked='đã đi',
        whole='tổng riêng', third='một phần ba', minus='−', blood='mg trong máu', morning='buổi sáng thứ', limit='400', winter=['ngày 1', 'ngày 2', 'ngày 3', 'ngày 4'],
        cats='số mèo trong phòng', count='lượt ra vào', together='cộng lại',
        road=[('Danh sách vô tận', 'các số hạng của chuỗi'), ('Cộng dần từng số', 'các tổng riêng'), ('Chúng về đâu?', 'ván cược "gần bao nhiêu"'),
              ('Về một số', 'đó là tổng của chuỗi'), ('Leo mãi, hay nhảy mãi', 'không có tổng'), ('Cặp, hay kính viễn vọng', 'hai cách tìm ra tổng')],
        titles=['Con đường 1024 mét từ quán trọ đến cầu, có lều ở mét thứ 512, 768, 896, 960 và 992',
                'Hình vuông bị cắt thành một nửa, một phần tư, một phần tám và cứ thế. Phần còn lại ở góc to bằng mảnh cuối',
                'Mười chấm leo dần tới vạch 1024 mét. Từ chấm thứ tư, các chấm nằm trong dải xám dưới vạch',
                'Hai hàng ô. Hàng dưới lùi sang phải một chỗ. Các ô giống nhau nằm trên dưới và bị gạch bỏ',
                'Các cột cao 200, 300, 350, 375 và tiếp tục, dưới đường đứt nét ở mức 400',
                'Bốn hàng, mỗi hàng một ô cộng và một ô trừ. Ô trừ của hàng trên có cùng phân số với ô cộng của hàng dưới',
                'Các chấm nhảy qua lại giữa 1 và 0',
                'Ba ô nối nhau: danh sách vô tận, cộng dần từng số, chúng về đâu. Rồi rẽ hai ngả: về một số thì đó là tổng, leo mãi hay nhảy mãi thì không có tổng']),
}


def tent(s, x, y, k=1.0):
    s.poly([(x - 13 * k, y), (x, y - 24 * k), (x + 13 * k, y)], SAND, INK, 1.6)
    s.line(x, y, x, y - 12 * k, INK, 1.4)


def way(t, num):
    s = Sheet(700, 230)
    x0, w, y = 60, 560 / ROAD, 130
    s.rect(0, y, 700, 100, '#eef2e6')
    s.rect(x0 - 40, y - 46, 40, 46, '#d9b38c', INK, 1.6)
    s.poly([(x0 - 46, y - 46), (x0 - 20, y - 70), (x0 + 6, y - 46)], '#8d5a43', INK, 1.6)
    s.text(x0 - 20, y - 82, t['inn'], size=15)
    end = x0 + ROAD * w
    for i in range(5):
        s.rect(end + 4 + 0 * i, y - 10 - 8 * i, 34 + 7 * i, 7, '#b9b4a8', INK, 1)
    s.text(end + 34, y - 66, t['bridge'], size=15)
    s.line(x0, y, end, y, INK, 3)
    last = 0
    for n in range(5):
        a, b = x0 + float(last) * w, x0 + float(SOFAR[n]) * w
        tent(s, b, y - 2, 1 if n < 3 else .7 if n == 3 else .5)
        s.path(f'M{a:.1f} {y + 6}Q{(a + b) / 2:.1f} {y + 6 + (b - a) * .16 + 8:.1f} {b:.1f} {y + 6}', stroke=[BLUE, ORANGE][n % 2], width=2.5)
        if n < 4:
            s.text((a + b) / 2, y + 6 + (b - a) * .08 + 26, num(WALK[n], 0), size=16 if n < 3 else 14, bold=n < 3)
        last = SOFAR[n]
    s.text(x0 + 256 * w, y + 80, t['metres'], GREY, size=14)
    return s


def square(t, num):
    s = Sheet(700, 330)
    x, y, w, h = 210, 20, 288, 288
    for n in range(1, 7):
        colour = BLUE if n % 2 else ORANGE
        if n % 2:
            s.rect(x, y, w / 2, h, colour, INK, 1.5, opacity=.28)
            cx, cy = x + w / 4, y + h / 2
            x, w = x + w / 2, w / 2
        else:
            s.rect(x, y, w, h / 2, colour, INK, 1.5, opacity=.28)
            cx, cy = x + w / 2, y + h / 4
            y, h = y + h / 2, h / 2
        if n < 6:
            s.text(cx, cy + 6, f'1/{2**n}', size=24 - 3 * n if n < 4 else 14, bold=n < 4)
    s.rect(x, y, w, h, '#fff', INK, 1.5)
    s.line(x + w + 6, y + h / 2, 540, y + h / 2, GREY, 1.5)
    s.text(548, y + h / 2 + 5, t['left'], at='start', size=15)
    return s


def bet(t, num):
    s = Sheet(700, 350)
    x0, y0, w, h = 90, 300, 52, .25
    s.rect(x0, y0 - ROAD * h, 10 * w + 20, 100 * h, GREY, opacity=.3)
    for v in (0, 256, 512, 768):
        s.line(x0, y0 - v * h, x0 + 10 * w + 20, y0 - v * h, INK if v == 0 else PALE, 1.5)
    for v in (0, 256, 512, 768, 1024):
        s.text(x0 - 10, y0 - v * h + 5, num(v, 0), at='end', size=14)
    s.line(x0, y0 - ROAD * h, x0 + 10 * w + 20, y0 - ROAD * h, INK, 2)
    s.line(x0, y0, x0, y0 - ROAD * h - 10, INK, 1.5)
    for n in range(10):
        x = x0 + (n + 1) * w
        s.dot(x, y0 - float(SOFAR[n]) * h, ORANGE if n < 3 else BLUE, 6)
        s.text(x, y0 + 20, n + 1, size=14)
    s.text(x0 + 5.5 * w, y0 + 42, t['day'], size=15)
    s.text(x0, 24, f"{t['walked']}, {t['metres']}", at='middle', size=15)
    s.text(x0 + 10 * w + 14, y0 - ROAD * h + 100 * h + 22, t['band'], at='end', size=15)
    return s


def scissors(t, num):
    s = Sheet(700, 220)
    words = ['1', '1/3', '1/9', '1/27', '1/81']
    x0, w = 178, 96
    for r, (name, y) in enumerate(((t['whole'], 40), (t['third'], 124))):
        s.text(20, y + 32, name, at='start', size=16, bold=True)
        for k in range(4):
            i = k + r
            x = x0 + i * (w + 6)
            alone = (r == 0 and k == 0) or (r == 1 and k == 3)
            s.rect(x, y, w, 50, ORANGE if alone else SAND, INK, 1.5, 6, opacity=.35 if alone else 1)
            s.text(x + w / 2, y + 32, words[i], size=18, bold=alone)
            if k:
                s.text(x - 3, y - 8, '+', size=16)
    for k in range(1, 4):
        x = x0 + k * (w + 6)
        s.line(x + 14, 160, x + w - 14, 54, GREY, 2.5)
    s.text(x0 + w / 2, 156, t['minus'], size=26, bold=True)
    return s


def pills(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 90, 270, 70, .54
    for v in (100, 200, 300):
        s.line(x0, y0 - v * h, x0 + 8 * w, y0 - v * h, PALE, 1)
        s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=14)
    for n, v in enumerate(PILLS):
        v = float(v)
        x = x0 + 14 + n * w
        old = v - 200
        s.rect(x, y0 - old * h, 44, old * h, BLUE, opacity=.35)
        s.rect(x, y0 - v * h, 44, 200 * h, BLUE, INK, 1, opacity=.8)
        s.text(x + 22, y0 - v * h - 6 if n < 3 else y0 - v * h + 20, num(v, 0) if n < 4 else num(v, 1) if n == 7 else '', INK if n < 3 else '#fff', size=14, bold=True)
        s.text(x + 22, y0 + 20, n + 1, size=14)
    s.line(x0, y0 - 400 * h, x0 + 8 * w, y0 - 400 * h, ORANGE, 2.5, '7 5')
    s.text(x0 - 10, y0 - 400 * h + 5, t['limit'], at='end', size=15, bold=True)
    s.line(x0, y0, x0 + 8 * w, y0, INK, 1.5)
    s.text(x0 + 4 * w, y0 + 44, t['morning'], size=15)
    s.text(x0, 30, t['blood'], size=15)
    return s


def winter(t, num):
    s = Sheet(700, 280)
    f = ['1', '1/2', '1/3', '1/4', '1/5']
    for r in range(4):
        y = 14 + 64 * r
        x = 150 + 104 * r
        s.text(24, y + 32, t['winter'][r], at='start', size=16, bold=True)
        for k in (0, 1):
            alone = (r == 0 and k == 0) or (r == 3 and k == 1)
            X = x + k * 104
            s.rect(X, y, 84, 48, ORANGE if alone else SAND, INK, 1.5, 6, opacity=.35 if alone else 1)
            s.text(X + 42, y + 31, ('−' if k else '') + f[r + k], size=18, bold=alone)
            if not alone:
                s.line(X + 14, y + 40, X + 70, y + 8, GREY, 2.5)
    s.text(150, 266, f"{t['together']}: 1 − 1/5", at='start', size=17, bold=True)
    return s


def cat(t, num):
    s = Sheet(700, 230)
    x0, y0, w, h = 90, 170, 54, 100
    s.line(x0, y0, x0 + 10 * w + 20, y0, INK, 1.5)
    s.line(x0, y0 - h, x0 + 10 * w + 20, y0 - h, PALE, 1.5)
    s.line(x0, y0, x0, y0 - h - 20, INK, 1.5)
    for v in (0, 1):
        s.text(x0 - 12, y0 - v * h + 5, v, at='end', size=15)
    s.curve([(x0 + (n + 1) * w, y0 - v * h) for n, v in enumerate(CAT)], GREY, 1.5)
    for n, v in enumerate(CAT):
        s.dot(x0 + (n + 1) * w, y0 - v * h, BLUE if v else ORANGE, 7)
        s.text(x0 + (n + 1) * w, y0 + 26, n + 1, size=14)
    s.text(x0 + 5.5 * w, y0 + 50, t['count'], size=15)
    s.text(x0 - 20, 34, t['cats'], at='start', size=15)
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
    a, b, c, yes, no, tools = t['road']
    tree(s, [(-1, 0, *a), (0, 0, *b), (1, 0, *c), (0, 1, *yes, BLUE), (1, 1, *no, ORANGE), (-1, 1, *tools)],
         [(0, [1]), (1, [2]), (2, [3, 4]), (3, [5])])
    return s


def draw(lang, t, num):
    for i, make in enumerate((way, square, bet, scissors, pills, winter, cat, map_)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
