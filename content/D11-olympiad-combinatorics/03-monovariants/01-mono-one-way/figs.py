"""The seven pictures of D11 3.1, drawn from the run in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CEILING, LINES, OTHER, PULLS, RUN, START, TOTALS, line_sum, ringing, run

TEXT = {
    'en': dict(
        row='row', col='column', sum='sum', before='before', after='after', start='start', pull='after pull', end='silence',
        rest='the other six flaps', line='row 3', total='total', ceiling='ceiling 32', x='pulls', least='+2', left='after 5 pulls', right='after 3 pulls',
        road=[('Repair, damage', 'bells come and go'), ('One number', 'the whole board'), ('Check the move', 'total up by 2s'),
              ('Find a ceiling', 'here it is 32'), ('So it stops', 'maybe not at the best')],
        titles=['A board with nine flaps, a bell and a lever at each row and column; the bells of row 2 and column 3 ring',
                'Row 2 before and after the pull: -1, 6, -6 becomes 1, -6, 6',
                'Six small boards, one after each pull, with the ringing bells and the line that is pulled next',
                'Two bars of length 15 for six flaps; before the pull row 3 leads 3 back to the total 12, after the pull 3 on to 18', 'A stair with the totals 4, 6, 8, 12, 18, 30 under a ceiling at 32',
                'Two silent boards with the totals 30 and 10', 'Five steps: repair and damage, one number, check the move, find a ceiling, it stops']),
    'vi': dict(
        row='hàng', col='cột', sum='tổng', before='trước', after='sau', start='lúc đầu', pull='sau lần gạt', end='im lặng',
        rest='sáu ô còn lại', line='hàng 3', total='tổng', ceiling='trần 32', x='số lần gạt', least='+2', left='sau 5 lần gạt', right='sau 3 lần gạt',
        road=[('Sửa đây, hỏng đó', 'chuông im lại kêu'), ('Một con số', 'cho cả tấm bảng'), ('Kiểm tra nước đi', 'tổng tăng 2s'),
              ('Tìm cái trần', 'ở đây là 32'), ('Vậy phải dừng', 'chưa chắc tốt nhất')],
        titles=['Tấm bảng chín ô, mỗi hàng mỗi cột có chuông và cần gạt; chuông hàng 2 và cột 3 đang kêu',
                'Hàng 2 trước và sau khi gạt: -1, 6, -6 thành 1, -6, 6',
                'Sáu tấm bảng nhỏ, mỗi tấm sau một lần gạt, có dấu chuông đang kêu và hàng hay cột sắp gạt',
                'Hai thanh dài 15 cho sáu ô; trước khi gạt, hàng 3 lùi lại 3 đến tổng 12, sau khi gạt thì tiến thêm 3 đến 18', 'Cầu thang các tổng 4, 6, 8, 12, 18, 30 dưới trần 32',
                'Hai tấm bảng yên lặng có tổng 30 và 10', 'Năm bước: sửa và hỏng, một con số, kiểm tra nước đi, tìm cái trần, phải dừng']),
}


def bell(s, x, y, loud, k=1.0):
    colour = ORANGE if loud else '#b9b9b9'
    s.path(f'M{x-11*k:.1f} {y+8*k:.1f}C{x-7*k:.1f} {y+2*k:.1f} {x-9*k:.1f} {y-12*k:.1f} {x:.1f} {y-12*k:.1f}C{x+9*k:.1f} {y-12*k:.1f} {x+7*k:.1f} {y+2*k:.1f} {x+11*k:.1f} {y+8*k:.1f}Z', colour, colour)
    s.dot(x, y + 11 * k, colour, 3 * k)
    if loud:
        for side in (-1, 1):
            s.path(f'M{x+side*15*k:.1f} {y-8*k:.1f}Q{x+side*20*k:.1f} {y-1*k:.1f} {x+side*16*k:.1f} {y+7*k:.1f}', stroke=colour, width=2)


def lever(s, x, y, free):
    s.rect(x - 9, y + 2, 18, 9, GREY if not free else INK, r=2)
    s.line(x, y + 2, x + (9 if free else 0), y - 13, INK if free else GREY, 3)
    s.dot(x + (9 if free else 0), y - 15, ORANGE if free else '#b9b9b9', 5)


def flap(s, x, y, w, h, v, num, size=18):
    s.rect(x + 2, y + 2, w - 4, h - 4, '#f7d9bd' if v < 0 else '#dce8f4', GREY, 1, 4)
    s.text(x + w / 2, y + h / 2 + size * .36, num(v), size=size, bold=True)


def grid(s, x, y, w, h, board, num, size=18):
    for j, v in enumerate(board):
        flap(s, x + j % 3 * w, y + j // 3 * h, w, h, v, num, size)


def full_board(t, num):
    s, x, y, w, h = Sheet(700, 372), 170, 20, 74, 64
    s.rect(x - 10, y - 8, 3 * w + 20, 3 * h + 16, SAND, GREY, 1.5, 6)
    grid(s, x, y, w, h, START, num, 22)
    loud = ringing(START)
    for i in range(3):
        cy = y + i * h + h / 2
        s.text(x - 24, cy + 6, f"{t['row']} {i+1}", at='end')
        bell(s, x + 3 * w + 44, cy - 2, i in loud, 1.15)
        lever(s, x + 3 * w + 92, cy + 2, i in loud)
        s.text(x + 3 * w + 122, cy + 6, f"{t['sum']} {num(line_sum(START, i))}", at='start', bold=i in loud)
        cx = x + i * w + w / 2
        bell(s, cx, y + 3 * h + 36, i + 3 in loud, 1.15)
        lever(s, cx, y + 3 * h + 82, i + 3 in loud)
        s.text(cx, y + 3 * h + 116, num(line_sum(START, i + 3)), bold=i + 3 in loud)
        s.text(cx, y + 3 * h + 138, f"{t['col']} {i+1}")
    s.text(x - 24, y + 3 * h + 116, t['sum'], at='end')
    return s


def one_pull(t, num):
    s, w, h = Sheet(700, 150), 66, 58
    for x, b, word in ((30, RUN[0], t['before']), (400, RUN[1], t['after'])):
        for j in range(3):
            flap(s, x + j * w, 44, w, h, b[3 + j], num, 22)
        s.text(x + 1.5 * w, 28, word)
        s.text(x + 3 * w + 14, 79, f"{t['sum']} {num(line_sum(b, 1))}", at='start', bold=True)
        bell(s, x + 1.5 * w, 124, 1 in ringing(b))
    s.arrow(318, 73, 384, 73, BLUE, 3)
    return s


def small(s, x, y, board, nxt, t, num, w=42, h=34):
    grid(s, x, y, w, h, board, num, 15)
    if nxt is not None:
        cells = LINES[nxt]
        a, b = cells[0], cells[-1]
        s.rect(x + a % 3 * w - 2, y + a // 3 * h - 2, (b % 3 - a % 3 + 1) * w + 4, (b // 3 - a // 3 + 1) * h + 4, 'none', BLUE, 4, 6)
    for i in ringing(board):
        if i < 3:
            bell(s, x + 3 * w + 24, y + i * h + h / 2 - 1, True, .8)
        else:
            bell(s, x + (i - 3) * w + w / 2, y + 3 * h + 18, True, .8)


def film(t, num):
    s = Sheet(700, 376)
    for n, b in enumerate(RUN):
        x, y = 46 + n % 3 * 228, 42 + n // 3 * 184
        s.text(x + 63, y - 16, t['start'] if n == 0 else f"{t['pull']} {n}", size=15)
        small(s, x, y, b, PULLS[n] if n < 5 else None, t, num)
        if n % 3 < 2:
            s.arrow(x + 176, y + 51, x + 206, y + 51, GREY, 2.5)
    return s


def two_bars(t, num):
    """The line stands under the bar of the six other flaps: before the pull it leads back, after the pull it leads on."""
    s, x0, u = Sheet(700, 292), 150, 26
    rest = TOTALS[3] - line_sum(RUN[3], 2)
    for y, b, word in ((20, RUN[3], t['before']), (162, RUN[4], t['after'])):
        v = line_sum(b, 2)
        s.text(x0 - 16, y + 23, word, at='end', bold=True)
        s.rect(x0, y, rest * u, 34, BLUE, BLUE, 1.5, 0, .3)
        s.text(x0 + rest * u / 2, y + 23, f"{t['rest']}: {num(rest)}")
        a, e = x0 + rest * u, x0 + (rest + v) * u
        s.line(a, y + 34, a, y + 74, GREY, 1.5, '4 4')
        s.arrow(a, y + 58, e, y + 58, ORANGE, 5, head=16)
        s.text((a + e) / 2, y + 49, num(v, sign=True), bold=True)
        s.text(a + 12 if v < 0 else a - 12, y + 64, t['line'], at='start' if v < 0 else 'end')
        s.line(e, y - 8, e, y + 80, INK, 2.5)
        s.text(e, y + 100, f"{t['total']} {num(rest + v)}", bold=True)
    return s


def stair(t, num):
    s, x0, y0, w, u = Sheet(700, 340), 90, 290, 88, 7.6
    def y(v):
        return y0 - v * u
    s.rect(x0, y(CEILING) - 16, 6 * w + 20, 16, '#d8cdb8')
    s.text(x0 + 130, y(CEILING) + 20, t['ceiling'], bold=True)
    for v in range(0, 33, 8):
        s.line(x0 - 6, y(v), x0, y(v), GREY, 1.5)
        s.text(x0 - 12, y(v) + 5, num(v), at='end', size=15)
    s.line(x0, y0, x0 + 6 * w + 20, y0, GREY, 1.5)
    s.line(x0, y0, x0, y(CEILING), GREY, 1.5)
    for n, v in enumerate(TOTALS):
        s.rect(x0 + n * w + 8, y(v), w - 8, v * u, BLUE, opacity=.3)
        s.line(x0 + n * w + 8, y(v), x0 + (n + 1) * w, y(v), BLUE, 4)
        s.text(x0 + n * w + w / 2 + 4, y(v) - 9 if v < 30 else y(v) + 24, num(v), bold=True, size=18)
        s.text(x0 + n * w + w / 2 + 4, y0 + 20, n, size=15)
        if 0 < n < 5:
            s.text(x0 + n * w + w / 2 + 4, y(v) + 20, num(v - TOTALS[n - 1], sign=True), size=15)
    s.text(x0 + n * w + w / 2 + 4, y(30) + 46, num(12, sign=True), size=15)
    s.text(x0 + 3 * w, y0 + 42, t['x'], size=15)
    return s


def two_ends(t, num):
    s, w, h = Sheet(700, 262), 58, 50
    for x, b, word in ((70, RUN[-1], t['left']), (410, run(START, OTHER)[-1], t['right'])):
        s.text(x + 1.5 * w, 26, word)
        grid(s, x, 42, w, h, b, num, 20)
        for i in range(3):
            s.text(x + 3 * w + 26, 42 + i * h + 31, num(line_sum(b, i)))
            s.text(x + i * w + w / 2, 42 + 3 * h + 24, num(line_sum(b, i + 3)))
        s.text(x + 1.5 * w, 42 + 3 * h + 56, f"{t['total']} {num(sum(b))}", bold=True, size=18)
    s.line(350, 20, 350, 240, PALE, 2)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, f in enumerate([full_board, one_pull, film, two_bars, stair, two_ends, road]):
        f(t, num).save(f'{n + 1:02}', lang, t['titles'][n])


both(draw, TEXT)
