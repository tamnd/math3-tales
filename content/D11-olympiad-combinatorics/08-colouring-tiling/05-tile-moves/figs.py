"""The pictures of D11 8.5. Jumps, tours, colours and signs are the data of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import HOME, OPEN, SLIPS, black, floor, jumps, outer

DARK, BOX = '#b4bcc6', '#f0b429'
TEXT = {
    'en': dict(row='row', column='column', stable='the stable', eight='8 jumps', last='from 24 there is no jump to 1', legend=['outer row', 'inner row'],
               colour='colour', sign='sign', slip='ring to ring', want='a closed tour demands', have='on the board', again='and so on', back='the last jump: 30 to 1',
               road=[('Four rows', '24 squares, no way home'), ('Black and white', '12 and 12: not forbidden'), ('Cross and ring', 'after a cross comes a ring'),
                     ('12 and 12', 'the signs alternate too'), ('Two lists', 'they do not agree'), ('Five rows', '30 jumps, and home')],
               titles=['A chessboard of four rows and six columns with a wooden horse in the corner, and a square with its eight jumps',
                       'The board with the numbers from 1 to 24 and the way of the horse. From 24 no jump leads to 1',
                       'The board with crosses in the first and last row and rings in the two others. Arrows go from crosses to rings',
                       'Twenty-four squares in two lines with colours and signs. Between 12 and 13 a ring follows a ring',
                       'Above a line in which black has a cross and white has a ring. Below the board, where six black squares have a ring',
                       'A board of five rows and six columns with the numbers from 1 to 30 and the closed way',
                       'Six boxes: four rows, black and white, cross and ring, twelve and twelve, two lists, five rows']),
    'vi': dict(row='hàng', column='cột', stable='cái chuồng', eight='8 nước nhảy', last='từ 24 không có nước nhảy về 1', legend=['hàng ngoài', 'hàng trong'],
               colour='màu', sign='dấu', slip='tròn sang tròn', want='hành trình khép kín đòi hỏi', have='trên bàn cờ', again='và cứ thế', back='nước cuối: từ 30 về 1',
               road=[('Bốn hàng', '24 ô, không về được'), ('Đen và trắng', '12 và 12: chưa bị cấm'), ('Chéo và tròn', 'sau dấu chéo là vòng tròn'),
                     ('12 và 12', 'hai dấu cũng xen kẽ'), ('Hai danh sách', 'không khớp nhau'), ('Năm hàng', '30 nước, về tới chuồng')],
               titles=['Bàn cờ bốn hàng sáu cột có con ngựa gỗ ở góc, và một ô với tám nước nhảy của nó',
                       'Bàn cờ ghi các số từ 1 đến 24 và đường đi của con ngựa. Từ 24 không có nước nhảy về 1',
                       'Bàn cờ có dấu chéo ở hàng đầu và hàng cuối, vòng tròn ở hai hàng giữa. Mũi tên đi từ dấu chéo đến vòng tròn',
                       'Hai mươi bốn ô xếp thành hai dòng, có màu và dấu. Giữa 12 và 13, vòng tròn đi sau vòng tròn',
                       'Bên trên là một dòng mà ô đen có dấu chéo, ô trắng có vòng tròn. Bên dưới là bàn cờ, ở đó sáu ô đen có vòng tròn',
                       'Bàn cờ năm hàng sáu cột ghi các số từ 1 đến 30 và đường đi khép kín',
                       'Sáu khung: bốn hàng, đen và trắng, chéo và tròn, mười hai và mười hai, hai danh sách, năm hàng']),
}


def mid(x, y, u, q):
    return x + (q[1] - .5) * u, y + (q[0] - .5) * u


def ground(s, x, y, u, a, b):
    for q in floor(a, b):
        px, py = mid(x, y, u, q)
        s.rect(px - u / 2, py - u / 2, u, u, DARK if black(q) else '#fff', INK, 1)


def horse(s, x, y, k=1.0):
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M-15 24L15 24L13 16C16 4 14 -12 2 -20L-1 -27L-6 -20C-13 -16 -18 -7 -21 0L-15 6L-6 1C-6 7 -12 10 -12 16Z" '
          f'fill="#a8642a" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><circle cx="-6" cy="-10" r="2" fill="{INK}"/></g>')


def sign(s, x, y, r, out):
    if out:
        s.line(x - r, y - r, x + r, y + r, ORANGE, 4)
        s.line(x - r, y + r, x + r, y - r, ORANGE, 4)
    else:
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 1.15:.1f}" fill="none" stroke="{BLUE}" stroke-width="4"/>')


def numbers(s, t, x, y, u, a, b):
    for k in range(1, b + 1):
        s.text(x + (k - .5) * u, y - 7, k, size=14)
    for k in range(1, a + 1):
        s.text(x - 9, y + (k - .5) * u + 5, k, at='end', size=14)
    s.text(x + b * u / 2, y - 25, t['column'], size=15)
    s.text(x - 26, y + a * u / 2 + 5, t['row'], at='end', size=15)


def walk(s, x, y, u, path, closed):
    """The way as thin lines, and the numbers on top of it."""
    for p, q in zip(path, path[1:] + path[:1] * closed, strict=False):
        s.line(*mid(x, y, u, p), *mid(x, y, u, q), ORANGE, 2)
    for k, q in enumerate(path, 1):
        px, py = mid(x, y, u, q)
        s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="14" fill="{BOX if k in (1, len(path)) else "#fff"}" stroke="{INK}" stroke-width="1"/>')
        s.text(px, py + 5.5, k, size=16, bold=True)


def draw(lang, t, num):
    titles = iter(t['titles'])
    # 1: the board and the jumps
    s, u = Sheet(700, 312), 52
    x, y = 84, 46
    numbers(s, t, x, y, u, 4, 6)
    ground(s, x, y, u, 4, 6)
    s.rect(x + 4, y + 4, u - 8, u - 8, BOX, INK, 2, r=3)
    horse(s, *mid(x, y, u, (1, 1)), .8)
    s.text(x, y + 4 * u + 26, t['stable'], at='start', size=15)
    s.line(x + 12, y + 4 * u + 12, x + 12, y + u - 2, GREY, 1.2)
    v, px, py = 44, 458, 30
    ground(s, px, py, v, 5, 5)
    for q in jumps((3, 3), 5, 5):
        s.arrow(*mid(px, py, v, (3, 3)), *mid(px, py, v, q), ORANGE, 3)
    horse(s, *mid(px, py, v, (3, 3)), .72)
    s.text(px + 2.5 * v, py + 5 * v + 26, t['eight'], size=16, bold=True)
    s.save('01', lang, next(titles))

    # 2: the tour that does not come home
    s, u = Sheet(700, 330), 62
    x, y = 180, 46
    numbers(s, t, x, y, u, 4, 6)
    ground(s, x, y, u, 4, 6)
    walk(s, x, y, u, OPEN, False)
    s.text(x + 3 * u, 318, t['last'], size=16, bold=True)
    s.save('02', lang, next(titles))

    # 3: crosses and rings
    s, u = Sheet(700, 300), 60
    x, y = 120, 46
    numbers(s, t, x, y, u, 4, 6)
    ground(s, x, y, u, 4, 6)
    for q in floor(4, 6):
        sign(s, *mid(x, y, u, q), 10, outer(q))
    for p in ((1, 3), (4, 5)):
        for q in jumps(p, 4, 6):
            (a, b), (c, d) = mid(x, y, u, p), mid(x, y, u, q)
            length = ((c - a) ** 2 + (d - b) ** 2) ** .5
            e, f = (c - a) / length, (d - b) / length
            s.arrow(a + 16 * e, b + 16 * f, c - 16 * e, d - 16 * f, INK, 3)
    for k, line in enumerate(t['legend']):
        sign(s, 536, 120 + 60 * k, 10, k == 0)
        s.text(560, 126 + 60 * k, line, at='start', size=16)
    s.save('03', lang, next(titles))

    # 4: two lists for the tour
    s, u = Sheet(700, 268), 47
    for k, q in enumerate(OPEN):
        line, place = divmod(k, 12)
        px, py = 84 + place * u, 30 + 128 * line
        s.text(px + u / 2, py - 7, k + 1, size=14)
        s.rect(px, py, u, 34, DARK if black(q) else '#fff', INK, 1)
        s.rect(px, py + 34, u, 44, '#fff', INK, 1)
        sign(s, px + u / 2, py + 56, 9, outer(q))
    for line in (0, 1):
        s.text(74, 30 + 128 * line + 23, t['colour'], at='end', size=15)
        s.text(74, 30 + 128 * line + 62, t['sign'], at='end', size=15)
    for k in (SLIPS[0] - 1, SLIPS[0]):
        line, place = divmod(k, 12)
        s.rect(84 + place * u, 30 + 128 * line + 34, u, 44, 'none', INK, 4)
    s.text(84, 260, f"12, 13: {t['slip']}", at='start', size=16, bold=True)
    s.save('04', lang, next(titles))

    # 5: what is demanded and what is there
    s, u = Sheet(700, 376), 46
    s.text(350, 24, t['want'], size=16, bold=True)
    for k in range(8):
        px = 130 + k * u
        s.rect(px, 36, u, u, '#fff' if k % 2 else DARK, INK, 1)
        sign(s, px + u / 2, 36 + u / 2, 10, k % 2 == 0)
    s.text(130 + 8 * u + 14, 36 + u / 2 + 5, t['again'], at='start', size=16)
    s.text(350, 124, t['have'], size=16, bold=True)
    x, y, u = 191, 136, 53
    ground(s, x, y, u, 4, 6)
    for q in floor(4, 6):
        px, py = mid(x, y, u, q)
        sign(s, px, py, 10, outer(q))
        if black(q) and not outer(q):
            s.rect(px - u / 2 + 3, py - u / 2 + 3, u - 6, u - 6, 'none', INK, 5)
    s.save('05', lang, next(titles))

    # 6: five rows
    s, u = Sheet(700, 370), 60
    x, y = 170, 46
    numbers(s, t, x, y, u, 5, 6)
    ground(s, x, y, u, 5, 6)
    walk(s, x, y, u, HOME, True)
    s.text(x + 6 * u / 2, 366, t['back'], size=16, bold=True)
    s.save('06', lang, next(titles))

    # 7: the road
    s = Sheet(700, 214)
    s.road(t['road'], w=212)
    s.save('07', lang, next(titles))


both(draw, TEXT)
