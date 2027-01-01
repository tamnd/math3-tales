"""The pictures of D11 6.3: queues of bars before a window, the sheets of places and queues, and the mean that grows slowly."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALL3, ALL4, OTHER3, SHEET3, SHEET4, mean, seen

TEXT = {
    'en': dict(
        names=['Alice', 'Oliver', 'professor', 'coat stand'], window='window', hidden='hidden', place=['place 1', 'place 2', 'place 3', 'place 4'], queue='queue',
        head='heads', step=['before', 'one step', 'two steps'], third='place 3', true='the true queues', pushed='pushed to the left', people='people', mean='mean',
        road=[('Window', 'heads above heads'), ('Middle', 'not the mean'), ('Places', 'one of k queues'),
              ('Four rows', '24 + 12 + 8 + 6 = 50'), ('Mean', '25/12 heads'), ('Two heads', 'another question')],
        titles=['Four figures in a queue before a window: Alice, professor, Oliver, coat stand. Lines of sight reach three heads, and Oliver is hidden',
                'The six queues of three bars with 3, 2, 2, 2, 1 and 1 visible heads',
                'A sheet with three places and six queues. Sums across 6, 3, 2, sums down 3, 2, 2, 2, 1, 1, and the total is 11',
                'Three queues. The first three people walk in a circle, and the coat stand stays. The head at place 3 is visible in one of the three queues',
                'All 24 queues of four bars with the number of visible heads under each',
                'A sheet with four places and 24 queues. Sums across 24, 12, 8 and 6, and the total is 50',
                'Two sheets with the sums 6, 3, 2 across. Sums down on the left 3, 2, 2, 2, 1, 1, and on the right 3, 3, 2, 1, 1, 1',
                'A graph of the mean from one person to a hundred people. It begins at 1 and ends at 5.19',
                'Six steps: window, middle, places, four rows, mean, two heads']),
    'vi': dict(
        names=['Alice', 'Oliver', 'giáo sư', 'giá treo áo'], window='ô cửa', hidden='bị che', place=['chỗ 1', 'chỗ 2', 'chỗ 3', 'chỗ 4'], queue='hàng người',
        head='số đầu', step=['lúc đầu', 'sau một bước', 'sau hai bước'], third='chỗ 3', true='các hàng người thật', pushed='dồn sang trái', people='người', mean='trung bình',
        road=[('Ô cửa', 'đầu cao che đầu thấp'), ('Số ở giữa', 'không phải trung bình'), ('Từng chỗ', 'một trong k hàng người'),
              ('Bốn hàng của bảng', '24 + 12 + 8 + 6 = 50'), ('Trung bình', '25/12 cái đầu'), ('Đúng hai cái đầu', 'là một câu hỏi khác')],
        titles=['Bốn hình đứng xếp hàng trước ô cửa: Alice, giáo sư, Oliver, giá treo áo. Tia nhìn đến được ba cái đầu, Oliver bị che',
                'Sáu hàng ba thanh, thấy được 3, 2, 2, 2, 1 và 1 cái đầu',
                'Bảng ba chỗ và sáu hàng người. Tổng ngang 6, 3, 2, tổng dọc 3, 2, 2, 2, 1, 1, tất cả là 11',
                'Ba hàng người. Ba người đầu đi vòng tròn, giá treo áo đứng yên. Trong ba hàng, đúng một hàng thấy được cái đầu ở chỗ 3',
                'Tất cả 24 hàng bốn thanh, dưới mỗi hàng ghi số đầu thấy được',
                'Bảng bốn chỗ và 24 hàng người. Tổng ngang 24, 12, 8 và 6, tất cả là 50',
                'Hai bảng có cùng tổng ngang 6, 3, 2. Tổng dọc bên trái 3, 2, 2, 2, 1, 1, bên phải 3, 3, 2, 1, 1, 1',
                'Đồ thị của trung bình từ một người đến một trăm người. Bắt đầu từ 1, kết thúc ở 5,19',
                'Sáu bước: ô cửa, số ở giữa, từng chỗ, bốn hàng, trung bình, đúng hai cái đầu']),
}


def strokes(s, x, y, w, h, marks, rows, cols, across=True, down=True, strong=()):
    """A sheet of strokes whose first cell has its corner at (x, y), with the sums of the rows on the right and of the columns below."""
    n, m = len(marks), len(marks[0])
    for i, row in enumerate(marks):
        s.text(x - 12, y + i * h + h / 2 + 5, rows[i], at='end', size=15)
        for j, mark in enumerate(row):
            s.rect(x + j * w, y + i * h, w, h, ORANGE if (i, j) in strong else '#fff', PALE, 1.5, opacity=.25 if (i, j) in strong else 1)
            if mark:
                cx, cy = x + j * w + w / 2, y + i * h + h / 2
                s.line(cx - 3, cy + h * .3, cx + 3, cy - h * .3, INK, 3.5)
        if across:
            s.cell(x + m * w + 12, y + i * h + 3, 34, h - 6, sum(row), BLUE, .18, bold=True)
    for j in range(m):
        s.text(x + j * w + w / 2, y - 10, cols[j], size=15 if w > 30 else 14)
        if down:
            wide = min(30, w - 2)
            s.cell(x + j * w + w / 2 - wide / 2, y + n * h + 10, wide, 28, sum(r[j] for r in marks), ORANGE, .2, bold=True)
    s.rect(x, y, m * w, n * h, 'none', GREY, 1.5)
    if across and down:
        s.cell(x + m * w + 12, y + n * h + 10, 34, 28, sum(map(sum, marks)), INK, .12, bold=True)


def bars(s, x, y, w, unit, queue, gap=3, numbers=False):
    """A queue as bars on the line y, the front at x. A visible one is blue with a round head, a hidden one is white."""
    for i, (h, see) in enumerate(zip(queue, seen(queue), strict=True)):
        left = x + i * (w + gap)
        s.rect(left, y - h * unit, w, h * unit, BLUE if see else '#fff', INK if see else GREY, 1.5, r=min(6, w / 3))
        if numbers:
            s.text(left + w / 2, y - 8, h, '#fff' if see else INK, size=15, bold=True)


def first(t):
    s, y, queue = Sheet(700, 286), 234, (1, 3, 2, 4)
    top, xs = {1: 148, 2: 114, 3: 80, 4: 46}, [220, 340, 460, 580]
    s.rect(50, 26, 26, 208, SAND, INK, 2)
    s.text(63, 256, t['window'], bold=True, size=15)
    for x, h, see in zip(xs, queue, seen(queue), strict=True):
        end = x - 17 if see else 340 + 17
        s.line(x - 17, top[h] + 12, end, top[h] + 12, GREY, 1.5)
        if see:
            s.arrow(x - 19, top[h] + 12, 80, top[h] + 12, ORANGE, 2, '7 6')
        else:
            s.arrow(x - 19, top[h] + 12, 364, top[h] + 12, GREY, 2, '7 6')
        colour = BLUE if see else GREY
        if h == 4:
            s.line(x, top[h], x, y, colour, 6)
            s.line(x - 18, y, x + 18, y, colour, 6)
            s.line(x - 20, top[h] + 40, x, top[h] + 54, colour, 4)
            s.line(x + 20, top[h] + 40, x, top[h] + 54, colour, 4)
            s.line(x - 26, top[h] + 20, x + 26, top[h] + 20, INK, 4)
            s.rect(x - 15, top[h] - 6, 30, 26, INK, r=5)
        else:
            s.poly([(x - 9, top[h] + 30), (x + 9, top[h] + 30), (x + 22, y), (x - 22, y)], colour)
            s.dot(x, top[h] + 16, colour, 16)
        s.text(x, 256, t['names'][h - 1], size=15, bold=bool(see))
        if not see:
            s.text(x, 276, t['hidden'], GREY, size=14)
    return s


def three(t):
    s = Sheet(700, 200)
    for k, queue in enumerate(ALL3):
        x = 30 + k * 112
        bars(s, x, 130, 24, 36, queue, numbers=True)
        s.cell(x + 22, 144, 34, 28, sum(seen(queue)), ORANGE, .2, bold=True)
    s.line(24, 130, 676, 130, GREY)
    s.text(350, 194, t['head'], size=15)
    return s


def sheet3(t):
    s, x, y, w, h = Sheet(700, 222), 210, 44, 52, 38
    strokes(s, x, y, w, h, SHEET3, t['place'], range(1, 7))
    s.text(x - 12, y - 10, t['queue'], GREY, at='end', size=14)
    return s


def circle(t):
    s = Sheet(700, 268)
    for k, queue in enumerate(((1, 2, 3, 4), (2, 3, 1, 4), (3, 1, 2, 4))):
        x, see = 30 + k * 232, seen(queue)[2]
        for i, h in enumerate(queue):
            left = x + i * 42
            strong = i == 2 and see
            s.rect(left, 180 - h * 28, 34, h * 28, BLUE if strong else (GREY if i == 3 else '#fff'), INK, 1.5, r=6, opacity=.35 if i == 3 else 1)
            s.text(left + 17, 172, h, '#fff' if strong else INK, bold=True)
        s.rect(x + 80, 42, 42, 146, 'none', ORANGE, 2, r=6)
        s.text(x + 101, 30, t['third'], size=15)
        s.path(f'M{x + 17} 194 C{x + 30} 226 {x + 88} 226 {x + 99} 200', stroke=INK, width=2)
        s.poly([(x + 101, 191), (x + 92, 202), (x + 105, 204)], INK)
        s.text(x + 80, 246, t['step'][k], bold=True, size=15)
        if k < 2:
            s.arrow(x + 178, 120, x + 214, 120, INK)
    return s


def all24(t):
    s = Sheet(700, 446)
    for k, queue in enumerate(ALL4):
        row, col = divmod(k, 6)
        x, y = 30 + col * 112, 80 + row * 108
        bars(s, x, y, 17, 16, queue)
        s.line(x - 6, y, x + 84, y, GREY)
        n = sum(seen(queue))
        s.cell(x + 24, y + 5, 30, 23, n, ORANGE, .2 if n != 2 else .45, bold=True)
    return s


def sheet24(t):
    s, x, y, w, h = Sheet(700, 236), 76, 44, 23, 36
    strokes(s, x, y, w, h, SHEET4, t['place'], range(1, 25))
    return s


def pushed(t):
    s = Sheet(700, 246)
    for x, marks, head in ((100, SHEET3, t['true']), (430, OTHER3, t['pushed'])):
        s.text(x + 102, 26, head, bold=True)
        strokes(s, x, 62, 34, 36, marks, t['place'], range(1, 7), strong=[(i, j) for j in range(6) for i in range(3) if sum(r[j] for r in marks) == 2])
    return s


def growth(t, num):
    s = Sheet(700, 330)
    p = s.plane(76, 280, 5.4, (0, 100), (0, 6), step=1, unit_y=40, grid=False, numbers=False, names=(t['people'], t['mean']))
    for v in range(1, 7):
        s.line(*p(0, v), *p(100, v), PALE, 1)
        s.text(66, p(0, v)[1] + 5, v, GREY, at='end', size=14)
    for n in (20, 40, 60, 80, 100):
        s.text(p(n, 0)[0], 302, n, GREY, size=14)
    for n in range(1, 101):
        s.dot(*p(n, float(mean(n))), ORANGE if n in (4, 10, 100) else BLUE, 6 if n in (4, 10, 100) else 2.6)
    for n, dx, dy in ((4, 12, 20), (10, 10, 22), (100, -6, 26)):
        x, y = p(n, float(mean(n)))
        s.text(x + dx, y + dy, num(float(mean(n))), bold=True, at='start' if n < 50 else 'middle')
    return s


def road(t):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((first, three, sheet3, circle, all24, sheet24, pushed, lambda t: growth(t, num), road)):
        picture(t).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
