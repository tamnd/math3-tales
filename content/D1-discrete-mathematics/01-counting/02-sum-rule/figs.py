"""The seven pictures of D1 1.2: ropes on shelves, squares in a window, and a crate of pulleys."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EACH, LOWER, PANES, PULLEYS, UPPER

HEMP, WOOD = '#c9a66b', '#8a6a48'
TEXT = {
    'en': dict(
        up='upper shelf', down='lower shelf', oliver='Oliver', alice='Alice', plus='+ 4', long='the long rope', sum='5 + 4 = 9', true='but 8 ropes',
        size=['1 pane wide: 9', '2 panes wide: 4', '3 panes wide: 1'], box=['box 2 wide: 1 square', 'box 3 wide: 2 squares'],
        dry='80 dry', oil='20 oiled',
        road=[('Two groups', 'nothing in both'), ('Add', 'tickets go on'), ('Counted twice?', 'take it away'),
              ('Something missing?', 'look for a new shelf'), ('The rest', 'all minus the others')],
        titles=['An upper shelf with four coils of rope, numbers 1 to 4, and a lower shelf with three, numbers 1 to 3',
                'Four tickets of Oliver and three tickets of Alice. Hers change from 1, 2, 3 to 5, 6, 7',
                'The two shelves with a long rope that lies on both. It has the ticket 5 from above and the ticket 4 from below',
                'Six windows with nine panes. In the first one pane is coloured, in the next four the squares of two by two panes, in the last all nine panes',
                'Two boxes on nails. The box of two by two panes has one tilted square, and the box of three by three has two',
                'Ten rows of ten pulleys. In columns 5 and 10 they are coloured',
                'Five steps: two groups, add, look for what is counted twice, look for what is missing, the rest']),
    'vi': dict(
        up='kệ trên', down='kệ dưới', oliver='Oliver', alice='Alice', plus='+ 4', long='sợi dây dài', sum='5 + 4 = 9', true='nhưng chỉ có 8 sợi',
        size=['rộng 1 ô: 9 hình', 'rộng 2 ô: 4 hình', 'rộng 3 ô: 1 hình'], box=['khung rộng 2 ô: 1 hình', 'khung rộng 3 ô: 2 hình'],
        dry='80 cái khô', oil='20 cái có dầu',
        road=[('Hai nhóm', 'không có gì chung'), ('Cộng', 'thẻ nối tiếp nhau'), ('Đếm trùng?', 'bớt phần chung'),
              ('Còn thiếu gì?', 'tìm thêm một kệ'), ('Phần còn lại', 'tất cả trừ phần kia')],
        titles=['Kệ trên có bốn cuộn dây mang số 1 đến 4, kệ dưới có ba cuộn mang số 1 đến 3',
                'Bốn thẻ của Oliver và ba thẻ của Alice. Thẻ của Alice đổi từ 1, 2, 3 thành 5, 6, 7',
                'Hai kệ và một sợi dây dài nằm trên cả hai. Sợi dây có thẻ 5 của kệ trên và thẻ 4 của kệ dưới',
                'Sáu cửa sổ chín ô kính. Cửa đầu tô một ô, bốn cửa tiếp theo tô các hình vuông hai nhân hai ô, cửa cuối tô cả chín ô',
                'Hai khung đinh. Khung hai nhân hai ô có một hình vuông nghiêng, khung ba nhân ba ô có hai hình',
                'Mười hàng, mỗi hàng mười cái ròng rọc. Cột 5 và cột 10 được tô màu',
                'Năm bước: hai nhóm, cộng, tìm phần đếm trùng, tìm phần còn thiếu, phần còn lại']),
}


def coil(s, x, y):
    """A coil of rope whose lowest point is at (x, y)."""
    for i in range(3):
        s.add(f'<ellipse cx="{x}" cy="{y - 9 - 9 * i}" rx="27" ry="9" fill="{HEMP}" stroke="{WOOD}" stroke-width="1.6"/>')
    s.add(f'<ellipse cx="{x}" cy="{y - 27}" rx="13" ry="4" fill="#5a4632"/>')


def ticket(s, x, y, words, colour=BLUE, w=32):
    s.rect(x - w / 2, y, w, 26, '#fff', r=4)
    s.rect(x - w / 2, y, w, 26, colour, r=4, opacity=.16)
    s.rect(x - w / 2, y, w, 26, stroke=colour, r=4)
    s.text(x, y + 19, words, bold=True)


def shelves(t, long):
    s = Sheet(700, 300 if long else 280)
    for y, name, n, who, colour in ((96, t['up'], UPPER, t['oliver'], BLUE), (226, t['down'], LOWER, t['alice'], ORANGE)):
        s.rect(150, y, 520 if not long else 440, 10, WOOD, r=2)
        s.text(20, y - 22, name, at='start', bold=True)
        s.text(20, y, who, at='start', size=15)
        for i in range(n):
            x = 200 + i * 78
            coil(s, x, y)
            ticket(s, x, y + 16, str(i + 1), colour)
    if long:
        # one end lies on the upper shelf, the other end on the lower shelf
        points = 'M500 90H568C626 90 626 128 600 150C574 174 640 190 600 220H440'
        s.path(points, stroke=WOOD, width=13, extra='stroke-linecap="round"')
        s.path(points, stroke=HEMP, width=10, extra='stroke-linecap="round"')
        ticket(s, 530, 112, str(UPPER + 1), BLUE)
        ticket(s, 510, 242, str(LOWER + 1), ORANGE)
        s.text(590, 40, t['long'], at='start', bold=True)
        s.arrow(618, 48, 584, 82, INK, 1.8)
        s.text(200, 24, f"{t['sum']}, {t['true']}", at='start', bold=True)
    return s


def join(t):
    s = Sheet(700, 200)
    s.text(30, 47, t['oliver'], at='start', bold=True)
    s.text(420, 47, t['alice'], at='start', bold=True)
    for i in range(UPPER):
        x = 120 + i * 60
        ticket(s, x, 28, str(i + 1), BLUE, 40)
        s.arrow(x, 60, x, 128, GREY, 2)
        ticket(s, x, 136, str(i + 1), BLUE, 40)
    for i in range(LOWER):
        x = 510 + i * 60
        ticket(s, x, 28, str(i + 1), ORANGE, 40)
        s.arrow(x, 60, 120 + (UPPER + i) * 60, 128, ORANGE, 2)
        ticket(s, 120 + (UPPER + i) * 60, 136, str(UPPER + i + 1), ORANGE, 40)
    s.text(560, 122, t['plus'], at='start', bold=True, size=18)
    return s


def window(s, x, y, n, cell, nails=False):
    s.rect(x, y, n * cell, n * cell, '#eef4f8', INK, 2.5)
    for i in range(1, n):
        s.line(x + i * cell, y, x + i * cell, y + n * cell, GREY, 1.8)
        s.line(x, y + i * cell, x + n * cell, y + i * cell, GREY, 1.8)
    if nails:
        for i in range(n + 1):
            for j in range(n + 1):
                s.dot(x + i * cell, y + j * cell, INK, 4)


def sizes(t):
    s, cell = Sheet(700, 170), 31
    left = lambda n: 20 + n * 110 + (n > 0) * 9 + (n > 4) * 9
    for n, (k, i, j) in enumerate(((1, 0, 0), (2, 0, 0), (2, 0, 1), (2, 1, 0), (2, 1, 1), (3, 0, 0))):
        window(s, left(n), 18, PANES, cell)
        s.rect(left(n) + j * cell, 18 + i * cell, k * cell, k * cell, ORANGE, ORANGE, 4, opacity=.28)
    for (a, b), words in zip(((0, 0), (1, 4), (5, 5)), t['size'], strict=True):
        s.text((left(a) + left(b) + 3 * cell) / 2, 146, words, bold=True, size=15)
    return s


def tilted(t):
    s, cell = Sheet(700, 270), 62
    for x, n, words, turns in ((60, 2, t['box'][0], (1,)), (270, 3, t['box'][1], (1,)), (486, 3, None, (2,))):
        y = 18
        window(s, x, y, n, cell, True)
        for a in turns:
            c, b = n * cell, a * cell
            s.poly([(x + b, y), (x + c, y + b), (x + c - b, y + c), (x, y + c - b)], ORANGE, ORANGE, 4, .22)
        if words:
            s.text(x + n * cell / 2 if n == 2 else 471, 246, words, bold=True)
    return s


def crate(t):
    s = Sheet(700, 300)
    for k in range(1, PULLEYS + 1):
        i, j = divmod(k - 1, 10)
        x, y = 60 + j * 44, 24 + i * 28
        oiled = k % EACH == 0
        s.rect(x - 19, y - 12, 38, 24, ORANGE if oiled else SAND, r=11, opacity=.35 if oiled else 1)
        s.text(x, y + 5, str(k), size=14, bold=oiled)
    for y, words, colour, o in ((110, t['oil'], ORANGE, .35), (170, t['dry'], SAND, 1)):
        s.rect(530, y - 16, 34, 22, colour, GREY, 1, r=10, opacity=o)
        s.text(574, y, words, at='start', bold=True)
    return s


def draw(lang, t, num):
    pictures = [shelves(t, False), join(t), shelves(t, True), sizes(t), tilted(t), crate(t)]
    road = Sheet(700, 220)
    road.road(t['road'])
    for i, s in enumerate([*pictures, road]):
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
