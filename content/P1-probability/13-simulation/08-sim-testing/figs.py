"""The pictures of P1 13.8: two pages, the sums of 1000 pages, their longest rows, the tea with two staircases, the fifteen floors, the road."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EVEN, GAPS, HONEST, INVENTED, OLD, THROWN, WAITS, boxes, gap, largest, longest, tea

TEXT = {
    'en': dict(
        first='first page', second='second page', pages='pages', total='the sum of the squared gaps, each divided by 25', limit='above it: 47 pages', length='longest row of alike throws',
        minutes='minutes', part='share of the guests with tea', read='read backwards from the curve', even='twenty times the fair number',
        two='two neighbours', one='first number', next='second number', three='three in a row, from the side', mix='9 times the first less 6 times the second', third='third number',
        titles=['Two pages of 200 small squares, ten lines of twenty each. Blue squares are heads and pale squares are tails',
                'A bar chart of the 1000 sums. The first three bars are the highest, and then they fall to the right. One arrow points at 0.64 and one at 12.96',
                'A bar chart of the longest rows. There is no bar at four, and the highest bar is at seven',
                'The curve of the tea with two staircases. One stays near the curve with the largest gap 0.100, the other lies below it at first, with the largest gap 0.161',
                'On the left a square filled with scattered dots. On the right the dots lie on 15 slanting lines. They begin at the bottom at the whole numbers from \u22125 to 9',
                'The road of the tale in six steps'],
        road=[('Two pages', 'one is made up'), ('Boxes', 'counted and expected'), ('Squared gaps', '3 is usual, 12.96 is much'),
              ('Too tidy', 'the other end'), ('No boxes', 'the largest gap'), ('Fifteen floors', 'passed and yet wrong')]),
    'vi': dict(
        first='tờ thứ nhất', second='tờ thứ hai', pages='số tờ', total='tổng các bình phương độ lệch, mỗi số đã chia cho 25', limit='vượt mức: 47 tờ', length='chuỗi dài nhất gồm những lần tung giống nhau',
        minutes='phút', part='phần khách đã có trà', read='đọc ngược từ đường cong', even='hai mươi lần số công bằng',
        two='hai số liền nhau', one='số thứ nhất', next='số thứ hai', three='ba số liền nhau, nhìn từ bên cạnh', mix='9 lần số thứ nhất trừ 6 lần số thứ hai', third='số thứ ba',
        titles=['Hai tờ giấy, mỗi tờ 200 ô vuông nhỏ xếp thành mười hàng, mỗi hàng hai mươi ô. Ô xanh là mặt ngửa, ô nhạt là mặt sấp',
                'Biểu đồ cột của 1000 tổng. Ba cột đầu cao nhất, các cột sau thấp dần về bên phải. Một mũi tên chỉ vào 0,64, một mũi tên chỉ vào 12,96',
                'Biểu đồ cột của các chuỗi dài nhất. Không có cột nào ở số bốn, cột cao nhất ở số bảy',
                'Đường cong của trà và hai cầu thang. Một cầu thang đi sát đường cong, khoảng cách lớn nhất là 0,100. Cầu thang kia lúc đầu nằm dưới đường cong, khoảng cách lớn nhất là 0,161',
                'Bên trái là hình vuông đầy những chấm rải rác. Bên phải các chấm nằm trên 15 đường thẳng nghiêng, bắt đầu ở cạnh dưới tại các số nguyên từ \u22125 đến 9',
                'Con đường của truyện qua sáu bước'],
        road=[('Hai tờ giấy', 'một tờ là bịa'), ('Các ô', 'đếm được và dự kiến'), ('Bình phương độ lệch', '3 là thường, 12,96 là nhiều'),
              ('Ngăn nắp quá', 'đầu bên kia'), ('Không cần ô', 'khoảng cách lớn nhất'), ('Mười lăm tầng', 'qua được mà vẫn sai')]),
}


def pages(t, num):
    s = Sheet(700, 230)
    for x, page, name in ((25, THROWN, 'first'), (365, INVENTED, 'second')):
        s.text(x + 155, 24, t[name], bold=True)
        for k, side in enumerate(page):
            s.rect(x + 15.5 * (k % 20), 40 + 17.5 * (k // 20), 14, 16, BLUE if side == 'H' else SAND, None)
        if name == 'first':  # the ten heads from throw 74 to 83, over the end of a line
            at = page.index('H' * 10)
            line, end = at // 20, 20 - at % 20
            for a, n, row in ((at % 20, end, line), (0, 10 - end, line + 1)):
                s.rect(x + 15.5 * a - 1.5, 38.5 + 17.5 * row, 15.5 * n + 1.5, 19, None, ORANGE, 2.5, r=2)
    return s


def bars(s, x0, y0, w, h, counts, step, top, t):
    """Bars of the width w for the counts, with a scale up to top at the left."""
    for q in range(0, top + 1, step):
        s.line(x0, y0 - q * h / top, x0 + w * len(counts), y0 - q * h / top, PALE, 1)
        s.text(x0 - 9, y0 - q * h / top + 5, q, GREY, at='end', size=14)
    for k, c in enumerate(counts):
        if c:
            s.rect(x0 + k * w + 2, y0 - c * h / top, w - 4, c * h / top, BLUE, None, opacity=.55)
    s.line(x0, y0, x0 + w * len(counts), y0, GREY, 1.5)
    s.text(x0 - 9, y0 - h - 18, t['pages'], at='end', size=15)


def sums(t, num):
    s = Sheet(700, 370)
    x0, y0, w = 80, 300, 35
    counts = [sum(k <= a < k + 1 for a in GAPS) for k in range(17)]
    assert sum(counts) == 1000
    bars(s, x0, y0, w, 220, counts, 50, 250, t)
    for k in range(0, 18, 2):
        s.text(x0 + k * w, y0 + 22, k, GREY, size=14)
    x = x0 + 7.81 * w
    s.line(x, y0, x, y0 - 120, INK, 1.5, '5 4')
    s.text(x + 8, y0 - 106, f'{num(7.81, 2)}, {t["limit"]}', at='start', size=15)
    for page, name, high in ((THROWN, 'first', 250), (INVENTED, 'second', 62)):
        a = gap(boxes(page))
        s.arrow(x0 + a * w, y0 - high, x0 + a * w, y0 - (high - 44 if name == 'second' else high - 26), ORANGE, 3)
        s.text(x0 + a * w + (9 if name == 'first' else 0), y0 - high + (4 if name == 'first' else -8), f'{t[name]}: {num(a, 2)}', at='start' if name == 'first' else 'middle', size=15, bold=True)
    s.text(x0 + 8.5 * w, y0 + 50, t['total'], size=15)
    return s


def rows(t, num):
    s = Sheet(700, 350)
    x0, y0, w = 85, 285, 34
    found = [longest(p) for p in HONEST]
    last = max(found)
    counts = [found.count(k) for k in range(3, last + 1)]
    w = 580 / len(counts)
    bars(s, x0, y0, w, 220, counts, 50, 300, t)
    for k in range(len(counts)):
        s.text(x0 + (k + .5) * w, y0 + 22, k + 3, ORANGE if k == 1 else GREY, size=15, bold=k == 1)
    s.arrow(x0 + 1.5 * w, y0 - 70, x0 + 1.5 * w, y0 - 8, ORANGE, 3)
    s.text(x0 + 1.5 * w, y0 - 80, t['second'], size=15, bold=True)
    s.text(x0 + 290, y0 + 50, t['length'], size=15)
    return s


def stairs(t, num):
    s = Sheet(700, 410)
    x0, y0, w, h = 75, 340, 13.4, 300
    def at(x, q): return x0 + x * w, y0 - q * h
    for k in range(6):
        s.line(x0, y0 - k * h / 5, x0 + 45 * w, y0 - k * h / 5, PALE, 1)
        s.text(x0 - 9, y0 - k * h / 5 + 5, num(k / 5, 1), GREY, at='end', size=14)
    for k in range(0, 50, 10):
        s.text(x0 + k * w, y0 + 22, k, GREY, size=14)
    s.curve([at(k / 4, tea(k / 4)) for k in range(181)], INK, 2)
    for sample, colour, digits in ((WAITS, BLUE, .1), (EVEN, ORANGE, .161)):
        points, q = [at(0, 0)], 0
        for x in sorted(sample):
            if x > 45:
                break
            points += [at(x, q), at(x, q + .01)]
            q += .01
        s.poly(points + [at(45, q)], None, colour, 1.8, closed=False)
        size, x = largest(sample, tea)
        assert round(size, 3) == digits
        low = sum(a <= x for a in sample) / 100
        other = low if abs(abs(low - tea(x)) - size) < 1e-9 else low - .01
        s.line(*at(x, tea(x)), *at(x, other), colour, 6)
        px, py = at(x, (tea(x) + other) / 2)
        s.text(px + (-9 if colour == BLUE else 10), py + (-7 if colour == BLUE else 34), num(size, 3), at='end' if colour == BLUE else 'start', size=15, bold=True)
    s.line(x0, y0, x0 + 45 * w, y0, GREY, 1.5)
    s.text(x0 + 22.5 * w, y0 + 48, t['minutes'], size=15)
    s.text(x0 - 40, 24, t['part'], at='start', size=15)
    for y, colour, name in ((250, BLUE, 'read'), (278, ORANGE, 'even')):
        s.line(395, y, 425, y, colour, 4)
        s.text(434, y + 5, t[name], at='start', size=15)
    return s


def floors(t, num):
    s = Sheet(700, 380)
    y0, h = 310, 260
    for x, w, head, under, side in ((50, 260, 'two', 'one', 'next'), (375, 310, 'three', 'mix', 'third')):
        s.rect(x, y0 - h, w, h, None, GREY, 1.2, r=0)
        s.text(x + w / 2, 24, t[head], bold=True)
        s.text(x + w / 2, y0 + 48, t[under], size=15)
        s.add(f'<text x="{x - 27}" y="{y0 - h / 2}" text-anchor="middle" font-size="15" fill="{INK}" transform="rotate(-90 {x - 27} {y0 - h / 2})">{t[side]}</text>')
        for q in (0, 1):
            s.text(x - 7, y0 - q * h + 5, q, GREY, at='end', size=14)
    for q in (0, 1):
        s.text(50 + 260 * q, y0 + 21, q, GREY, size=14)
    for q in range(-5, 10):
        s.text(375 + (q + 6) * 310 / 15, y0 + 21, str(q).replace('-', '\u2212'), GREY, size=14)
    dots = []
    for a, b, c in zip(OLD[:1500], OLD[1:], OLD[2:], strict=False):
        dots.append(f'M{50 + 260 * a:.1f} {y0 - h * b:.1f}h0')
        dots.append(f'M{375 + (9 * a - 6 * b + 6) * 310 / 15:.1f} {y0 - h * c:.1f}h0')
    s.path(''.join(dots), 'none', BLUE, 2.6, extra='stroke-linecap="round"')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((pages, sums, rows, stairs, floors, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
