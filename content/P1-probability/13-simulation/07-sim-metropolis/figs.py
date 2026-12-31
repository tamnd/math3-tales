"""The pictures of P1 13.7: two tags on a ruler, nine evenings, the doors, the notebook of moves, 20 pieces, the cupboard, the road."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FOUR, MOVES, PIECES, ROW, WING, shares, spread

TEXT = {
    'en': dict(
        one='1 part', two='2 parts', light='room 1', heavy='room 2', room='room', evening='evening', nights='by evenings', moves='by moves', piece='piece',
        narrow='as if independent', honest='from the pieces', cupboard='cupboard',
        titles=['A ruler on a pencil. The tag of room 2 hangs at the distance 1 and the tag of room 1 at the distance 2',
                'The room of each evening: 1, 2, 3, 4, 4, 4, 3, 2, 1',
                'Four rooms with 100, 200, 300 and 400 guests. Between them go 50, 100 and 150 in each direction',
                'For each room two bars. By evenings they grow from room 1 to room 4, by moves room 3 is the highest',
                'Twenty dots between 0.296 and 0.466, and below them a narrow and a wide interval around 0.3967',
                'For 2266 evenings the walk is in rooms 1 and 2, then it passes the cupboard and stays in rooms 4 and 5, with one more look into the cupboard',
                'The road of the tale in six steps'],
        road=[('Two tags', 'only the ratio'), ('Ask next door', 'go, or perhaps stay'), ('Each door', 'as many over as back'),
              ('A stay', 'counts once more'), ('Long run', 'the right shares'), ('Pieces', 'an honest error')]),
    'vi': dict(
        one='1 phần', two='2 phần', light='phòng 1', heavy='phòng 2', room='phòng', evening='buổi tối', nights='theo buổi tối', moves='theo lần dọn', piece='khúc',
        narrow='coi như độc lập', honest='tính từ các khúc', cupboard='phòng để chổi',
        titles=['Cây thước gác trên bút chì. Miếng chì của phòng 2 treo ở khoảng cách 1, miếng chì của phòng 1 treo ở khoảng cách 2',
                'Phòng của từng buổi tối: 1, 2, 3, 4, 4, 4, 3, 2, 1',
                'Bốn phòng có 100, 200, 300 và 400 khách. Giữa các phòng, mỗi chiều có 50, 100 và 150 người',
                'Mỗi phòng có hai cột. Theo buổi tối thì cột cao dần từ phòng 1 đến phòng 4, theo lần dọn thì phòng 3 cao nhất',
                'Hai mươi chấm từ 0,296 đến 0,466, phía dưới là một khoảng hẹp và một khoảng rộng quanh 0,3967',
                'Trong 2266 buổi tối, vị khách ở phòng 1 và phòng 2, sau đó đi qua phòng để chổi rồi ở phòng 4 và phòng 5, có thêm một lần ghé lại phòng để chổi',
                'Con đường của truyện qua sáu bước'],
        road=[('Hai miếng chì', 'chỉ cần tỉ số'), ('Hỏi bên cạnh', 'dọn đi hoặc ở lại'), ('Mỗi cánh cửa', 'sang bằng về'),
              ('Ở lại', 'tính thêm một lần'), ('Về lâu dài', 'đúng tỉ lệ'), ('Các khúc', 'sai số trung thực')]),
}


def tag(s, x, y, r, words):
    s.line(x, y, x, y + 44, INK, 1.5)
    s.add(f'<circle cx="{x}" cy="{y + 44 + r}" r="{r}" fill="{GREY}" fill-opacity=".35" stroke="{INK}" stroke-width="1.5"/>')
    s.text(x, y + 49 + r, words, size=15, bold=True)


def ruler(t, num):
    s = Sheet(700, 270)
    x, y, u = 250, 90, 150
    s.rect(x - u - 30, y - 9, 3 * u + 60, 18, SAND, INK, 1.5)
    for k in range(-3, 7):
        s.line(x + k * u / 3, y - 9, x + k * u / 3, y - 1, INK, 1.2)
    s.add(f'<circle cx="{x}" cy="{y + 21}" r="11" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/>')
    s.line(x - 70, y + 33, x + 70, y + 33, INK, 2)
    s.size(x - u, y - 26, x, y - 26)
    s.size(x, y - 26, x + 2 * u, y - 26)
    s.text(x - u / 2, y - 38, t['one'], size=15)
    s.text(x + u, y - 38, t['two'], size=15)
    tag(s, x - u, y + 9, 42, '2')
    tag(s, x + 2 * u, y + 9, 30, '1')
    s.text(x - u + 54, y + 102, t['heavy'], at='start', size=15)
    s.text(x + 2 * u + 42, y + 90, t['light'], at='start', size=15)
    return s


def nine(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 110, 250, 58, 62
    for k in range(4):
        s.line(x0 - 20, y0 - k * h, x0 + 9 * w + 20, y0 - k * h, PALE, 1.2)
        s.text(x0 - 32, y0 - k * h + 5, f'{t["room"]} {k + 1}', at='end', size=15)
    row = [0, *ROW[:9]]
    s.curve([(x0 + n * w, y0 - k * h) for n, k in enumerate(row)], BLUE, 3)
    for n, k in enumerate(row):
        if n:
            s.dot(x0 + n * w, y0 - k * h, ORANGE if row[n - 1] == k else BLUE, 8)
            s.text(x0 + n * w, y0 + 32, n, size=15)
        else:
            s.add(f'<circle cx="{x0}" cy="{y0}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
    s.text(x0 + 5 * w, y0 + 62, t['evening'], size=15)
    return s


def doors(t, num):
    s = Sheet(700, 330)
    base = 250
    for k in range(4):
        x, h = 40 + 170 * k, 45 * (k + 1)
        s.rect(x, base - h, 90, h, BLUE, INK, 1.5, opacity=.28)
        s.text(x + 45, base - h / 2 + 6, 100 * (k + 1), bold=True, size=18)
        s.text(x + 45, base + 26, f'{t["room"]} {k + 1}', size=15)
        if k < 3:
            a, b = x + 97, x + 163
            s.arrow(a, base - 34, b, base - 34, ORANGE, 2.5)
            s.arrow(b, base - 12, a, base - 12, ORANGE, 2.5)
            s.text((a + b) / 2, base - 45, 50 * (k + 1), bold=True, size=15)
            s.text((a + b) / 2, base + 9, 50 * (k + 1), bold=True, size=15)
    return s


def books(t, num):
    s = Sheet(700, 350)
    base, u = 280, 520
    for q in (0, .1, .2, .3, .4):
        s.line(70, base - q * u, 690, base - q * u, GREY if not q else PALE, 1.2)
        s.text(60, base - q * u + 5, num(q, 1) if q else 0, GREY, at='end', size=14)
    a, b = shares(ROW, 4), shares(MOVES, 4)
    for k in range(4):
        x = 95 + 150 * k
        s.rect(x, base - a[k] * u, 50, a[k] * u, BLUE, opacity=.75)
        s.rect(x + 54, base - b[k] * u, 50, b[k] * u, ORANGE, opacity=.75)
        s.text(x + 52, base + 24, f'{t["room"]} {k + 1}', size=15)
    s.rect(190, base + 44, 16, 16, BLUE, opacity=.75)
    s.text(213, base + 58, t['nights'], at='start', size=15)
    s.rect(380, base + 44, 16, 16, ORANGE, opacity=.75)
    s.text(403, base + 58, t['moves'], at='start', size=15)
    return s


def pieces(t, num):
    s = Sheet(700, 350)
    def x(q): return 190 + (q - .28) * 2350
    for q in (.3, .35, .4, .45):
        s.line(x(q), 20, x(q), 300, PALE, 1.2)
        s.text(x(q), 322, num(q, 2), GREY, size=14)
    for k, m in enumerate(PIECES):
        s.dot(x(m), 28 + 9 * k, BLUE, 5)
    s.text(150, 32, f'{t["piece"]} 1', at='end', size=15)
    s.text(150, 28 + 9 * 19 + 5, f'{t["piece"]} 20', at='end', size=15)
    m = sum(FOUR) / len(FOUR)
    for y, e, name in ((236, 1.96 * spread(FOUR) / 100, 'narrow'), (272, 1.96 * spread(PIECES) / 20 ** .5, 'honest')):
        c = GREY if name == 'narrow' else ORANGE
        s.line(x(m - e), y, x(m + e), y, c, 5)
        for q in (m - e, m + e):
            s.line(x(q), y - 8, x(q), y + 8, c, 2.5)
        s.dot(x(m), y, INK, 5)
        s.text(150, y + 5, t[name], at='end', size=15)
    return s


def wings(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 150, 250, 520 / 5000, 50
    for k in range(5):
        s.line(x0, y0 - k * h, x0 + 5000 * w, y0 - k * h, PALE, 1.2)
        s.text(x0 - 12, y0 - k * h + 5, t['cupboard'] if k == 2 else f'{t["room"]} {k + 1}', at='end', size=15)
    s.curve([(x0, y0), *((x0 + (n + 1) * w, y0 - k * h) for n, k in enumerate(WING[:5000]))], BLUE, .6)
    for n, k in enumerate(WING[:5000]):
        if k == 2:
            s.dot(x0 + (n + 1) * w, y0 - k * h, ORANGE, 6)
    for n in range(0, 5001, 1000):
        s.line(x0 + n * w, y0 + 8, x0 + n * w, y0 + 14, GREY, 1.5)
        s.text(x0 + n * w, y0 + 32, n, GREY, size=14)
    s.text(x0 + 2500 * w, y0 + 60, t['evening'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((ruler, nine, doors, books, pieces, wings, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
