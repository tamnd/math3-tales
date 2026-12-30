"""The eight pictures of G1 6.1: pages of a directory, the list of one house, the postman's walk, and the slots."""
from itertools import pairwise

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HOUSE, PAGE, V, fits, own

LAMP = '#e8b923'
TEXT = {
    'en': dict(
        page='page B', other='another page', dog='the dog', far='Seen from far away', near='The same street, much closer', visit='has a yellow letter', visited='visit', any='any district you like',
        cousin='the cousin', walk="on the postman's list", rest='open: everybody who is not on the list', page0='page', house='house √2', street='the street', off='may go out',
        pages='on each page: one representative', slots=['begins earlier: sticks out', 'begins at x: fits', 'begins later: x is missing'], time='time',
        road=[('Second countable', 'one book for all'), ('First countable', 'a list for each point'), ('Separable', 'representatives'), ('Lindelöf', 'a list of lamps'), ('A walk', 'reaches the closure')],
        ways=['in every town', 'only with a ruler'],
        titles=['A house x in a district V with a dashed edge. A page B lies inside V. Another page sticks out to a dog',
                'Two number lines. Above, the districts number 1, 2, 3 and 10 of the house √2. Below, much larger, V with the districts 100 and 173: only 173 fits',
                'Four districts around x, each inside the one before, and an arrow from visit to visit',
                'A large open district full of people, with holes at the people whom the postman visited',
                'The page from 1.41 to 1.415 inside the district from 1.4 to 1.42, and the house √2 on it',
                'A street with eight lamps above and six pages below. Six lamps keep a number and two are grey',
                'The slot V from x to x + 1, and three pages: one begins earlier, one at x, and one later',
                'Arrows lead from second countable to first countable, separable and Lindelöf. Dashed arrows lead back from separable and Lindelöf when there is a ruler']),
    'vi': dict(
        page='trang B', other='một trang khác', dog='con chó', far='Nhìn từ xa', near='Vẫn phố ấy, nhìn thật gần', visit='người có thư vàng', visited='lần', any='khu tùy ý bạn chọn',
        cousin='cô em họ', walk='có trong danh sách của bác đưa thư', rest='khu mở: mọi người không có trong danh sách', page0='trang', house='nhà √2', street='con phố', off='được tắt',
        pages='mỗi trang một người đại diện', slots=['bắt đầu sớm hơn: thò ra', 'bắt đầu tại x: vừa', 'bắt đầu muộn hơn: mất x'], time='thời gian',
        road=[('Đếm được thứ hai', 'danh bạ chung'), ('Đếm được thứ nhất', 'mỗi điểm một danh sách'), ('Khả ly', 'danh sách đại diện'), ('Lindelöf', 'danh sách đèn'), ('Đi dạo', 'tới được bao đóng')],
        ways=['ở mọi nơi', 'chỉ khi có thước đo'],
        titles=['Nhà x trong khu V có viền nét đứt. Trang B nằm gọn trong V. Một trang khác thò ra tới chỗ con chó',
                'Hai trục số. Phía trên là các khu thứ 1, 2, 3 và 10 của nhà √2. Phía dưới, phóng to, là V cùng khu thứ 100 và 173: chỉ khu 173 vừa',
                'Bốn khu quanh x, khu sau nằm trong khu trước, và mũi tên nối các lần ghé thăm',
                'Một khu mở lớn đông người, có những lỗ trống ở chỗ những người mà bác đưa thư đã ghé thăm',
                'Trang từ 1,41 đến 1,415 nằm trong khu từ 1,4 đến 1,42, và nhà √2 ở trên trang ấy',
                'Một con phố có tám ngọn đèn phía trên và sáu trang phía dưới. Sáu ngọn mang số, hai ngọn màu xám',
                'Khung giờ V từ x đến x + 1 và ba trang: một trang bắt đầu sớm hơn, một trang tại x, một trang muộn hơn',
                'Mũi tên đi từ đếm được thứ hai tới đếm được thứ nhất, khả ly và Lindelöf. Mũi tên nét đứt đi ngược từ khả ly và Lindelöf khi có thước đo']),
}


def home(s, x, y, k=1.0, colour=ORANGE):
    """A small house that stands at (x, y)."""
    s.rect(x - 11 * k, y - 16 * k, 22 * k, 16 * k, colour)
    s.poly([(x - 15 * k, y - 15 * k), (x, y - 29 * k), (x + 15 * k, y - 15 * k)], INK)


def dog(s, x, y):
    s.ring(x, y - 16, 20, 9, INK, 2, '')
    for dx in (-14, -8, 9, 15):
        s.line(x + dx, y - 9, x + dx, y, INK, 3)
    s.path(f'M{x - 18} {y - 18}q-10 -4 -10 -16', stroke=INK, width=3)
    s.path(f'M{x + 14} {y - 22}l4 -14l8 4l12 6l-2 6l-12 3z', INK)
    s.path(f'M{x + 18} {y - 35}l-2 -8l8 6z', INK)


def dashed(s, x1, x2, y, h, colour=BLUE, opacity=.14, left='open', right='open'):
    """An interval as a band. An end that is not in the interval is a dashed line, and an end that is in it is a solid line."""
    s.rect(x1, y, x2 - x1, h, colour, opacity=opacity)
    for x, end in ((x1, left), (x2, right)):
        s.line(x, y, x, y + h, colour, 3 if end == 'closed' else 2, '' if end == 'closed' else '5 5')
    for yy in (y, y + h):
        s.line(x1, yy, x2, yy, colour, 1.5, '5 5')


def page_and_dog(t, num):
    s = Sheet(700, 300)
    blob = 'M90 150C80 60 210 30 330 44C450 26 520 80 508 160C520 240 420 276 300 262C180 284 96 240 90 150z'
    s.path(blob, BLUE, BLUE, opacity=.1, extra='stroke-dasharray="7 6"')
    s.path('M190 96H390V214H190z', '#fff', ORANGE, 2.5, extra='stroke-dasharray="7 6"')
    s.path('M340 128H650V244H340z', 'none', GREY, 2, extra='stroke-dasharray="4 5"')
    home(s, 262, 182, 1.4)
    s.text(292, 178, 'x', bold=True, at='start', size=18)
    s.text(202, 120, t['page'], at='start')
    s.text(648, 118, t['other'], at='end', size=15)
    s.text(140, 156, 'V', bold=True, size=20)
    dog(s, 562, 226)
    s.text(562, 268, t['dog'], size=15)
    return s


def own_list(t, num):
    s = Sheet(700, 430)
    s.text(20, 28, t['far'], at='start', bold=True)
    for k, n in enumerate((1, 2, 3, 10)):
        a, b = (60 + 260 * (x - .4) for x in own(n))
        y = 44 + 32 * k
        dashed(s, a, b, y, 24)
        s.text(a - 10, y + 18, n, at='end', size=15)
    line = 184
    s.arrow(40, line, 680, line, GREY, 1.5, head=8)
    for x in (.5, 1, 1.5, 2, 2.5):
        s.line(60 + 260 * (x - .4), line - 5, 60 + 260 * (x - .4), line + 5, GREY, 1.5)
        s.text(60 + 260 * (x - .4), line + 22, num(x), size=14)
    x = 60 + 260 * (HOUSE - .4)
    s.dot(x, line, ORANGE, 6)

    def at(v):
        return 60 + 14500 * (v - 1.395)
    s.text(20, 246, t['near'], at='start', bold=True)
    dashed(s, at(V[0]), at(V[1]), 262, 26, ORANGE, .16)
    s.text(at(V[0]) - 10, 281, 'V', at='end', bold=True)
    for y, n in ((298, 100), (332, 173)):
        dashed(s, *map(at, own(n)), y, 26)
        s.text(at(own(n)[0]) - 10, y + 19, n, at='end', size=15)
        s.text(at(own(n)[1]) + 12, y + 19, '✓' if fits(own(n), V) else '✗', at='start', size=17, bold=True)
    line = 380
    s.arrow(40, line, 680, line, GREY, 1.5, head=8)
    for v in (1.4, 1.41, 1.42, 1.43):
        s.line(at(v), line - 5, at(v), line + 5, GREY, 1.5)
        s.text(at(v), line + 24, num(v), size=14)
    s.dot(at(HOUSE), line, ORANGE, 6)
    s.text(at(HOUSE), line + 24, '√2', bold=True, size=15)
    return s


def walk(t, num):
    s = Sheet(700, 370)
    x, y = 360, 190
    for k, (rx, ry) in enumerate(((290, 165), (200, 122), (124, 82), (62, 42))):
        s.ring(x, y, rx, ry, BLUE, 2, '6 5')
        s.text(x, y - ry + 21, f'V{"₁₂₃₄"[k]}', size=15)
    s.path(f'M{x - 158} {y + 8}C{x - 168} {y - 108} {x + 40} {y - 106} {x + 148} {y - 70}C{x + 196} {y + 10} {x + 118} {y + 104} {x + 6} {y + 96}C{x - 90} {y + 112} {x - 152} {y + 76} {x - 158} {y + 8}z',
           stroke=INK, width=1.8, extra='stroke-dasharray="2 5"')
    s.text(x + 178, y + 154, t['any'], size=14, at='start')
    s.line(x + 52, y + 94, x + 172, y + 148, GREY, 1.2)
    stops = [(x - 236, y + 38), (x + 142, y + 76), (x - 88, y + 30), (x + 34, y + 16)]
    for a, b in pairwise(stops):
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = (dx * dx + dy * dy) ** .5
        s.arrow(a[0] + dx / d * 16, a[1] + dy / d * 16, b[0] - dx / d * 16, b[1] - dy / d * 16, GREY, 1.6, head=8)
    for k, (a, b) in enumerate(stops, 1):
        s.dot(a, b, ORANGE, 13, k)
    for a, b in ((-270, -40), (-216, -78), (238, 60), (252, -30), (-60, 142), (100, 134), (90, -132), (166, -40), (-130, 84), (-62, -48), (-104, -8), (84, 34)):
        s.dot(x + a, y + b, ORANGE, 4.5)
    s.dot(x, y - 6, INK, 6)
    s.text(x - 14, y, 'x', bold=True, size=18)
    s.dot(24, 346, ORANGE, 4.5)
    s.text(38, 351, t['visit'], at='start', size=14)
    return s


def complaint(t, num):
    s = Sheet(700, 340)
    s.path('M40 160C40 40 200 26 350 34C520 20 664 40 660 160C668 268 520 292 350 280C180 292 36 270 40 160z', BLUE, BLUE, opacity=.1, extra='stroke-dasharray="7 6"')
    stops = [(98, 170), (176, 92), (256, 206), (338, 96), (420, 208), (478, 98), (524, 186)]
    house = (602, 150)
    for i in range(24):
        for j in range(11):
            a, b = 62 + 24.6 * i + 9 * (j % 2), 56 + 20.5 * j
            inside = ((a - 350) / 302) ** 4 + ((b - 158) / 112) ** 4 < .93
            if inside and all((a - p) ** 2 + (b - q) ** 2 > 21 ** 2 for p, q in stops) and not (house[0] - 52 < a < house[0] + 52 and house[1] - 34 < b < house[1] + 34):
                s.dot(a, b, BLUE, 3)
    for a, b in pairwise(stops):
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = (dx * dx + dy * dy) ** .5
        s.arrow(a[0] + dx / d * 17, a[1] + dy / d * 17, b[0] - dx / d * 17, b[1] - dy / d * 17, GREY, 1.6, head=8)
    for k, (a, b) in enumerate(stops, 1):
        s.add(f'<circle cx="{a}" cy="{b}" r="15" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
        s.text(a, b + 5, k, size=15)
    home(s, house[0], house[1] + 8, 1)
    s.text(house[0], house[1] + 28, t['cousin'], size=14)
    s.add(f'<circle cx="60" cy="320" r="10" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    s.text(78, 325, t['walk'], at='start', size=14)
    s.dot(350, 320, BLUE, 3.5)
    s.text(364, 325, t['rest'], at='start', size=14)
    return s


def rational(t, num):
    s = Sheet(700, 230)

    def at(v):
        return 60 + 20500 * (float(v) - 1.3965)
    dashed(s, at(V[0]), at(V[1]), 40, 34, ORANGE, .16)
    s.text((at(V[0]) + at(V[1])) / 2 - 60, 63, f"V = ({num(1.4)}{', ' if num(1.4) == '1.4' else '; '}{num(1.42)})")
    dashed(s, at(PAGE[0]), at(PAGE[1]), 92, 40, BLUE, .16)
    s.text(at(PAGE[0]) - 12, 118, t['page0'], at='end')
    line = 164
    s.arrow(40, line, 672, line, GREY, 1.5, head=8)
    for v in (V[0], PAGE[0], PAGE[1], V[1]):
        s.line(at(v), line - 6, at(v), line + 6, INK, 2)
        s.text(at(v) + (16 if v == PAGE[1] else 0), line + 26, num(float(v), 3 if v == PAGE[1] else 2), size=15)
    s.line(at(HOUSE), 84, at(HOUSE), line, ORANGE, 1.6, '3 4')
    s.dot(at(HOUSE), line, ORANGE, 6)
    s.text(at(HOUSE) - 10, line + 48, t['house'], bold=True, size=15)
    s.line(at(HOUSE), line + 9, at(HOUSE) - 6, line + 32, GREY, 1.2)
    return s


LIGHTS = [(40, 200, 1), (72, 150, 0), (120, 262, 2), (212, 332, 3), (282, 470, 4), (330, 410, 0), (424, 580, 5), (522, 660, 6)]
PAGES = [(44, 148, 96), (130, 250, 214), (220, 326, 270), (290, 446, 350), (432, 556, 500), (530, 656, 610)]


def lamps(t, num):
    s = Sheet(700, 340)
    street = 200
    for k, (a, b, kept) in enumerate(LIGHTS):
        x, y = (a + b) / 2, 44 + 34 * (k % 2)
        if kept:
            s.poly([(x - 6, y + 10), (x + 6, y + 10), (b, street), (a, street)], LAMP, LAMP, 1.2, .2)
        else:
            s.poly([(x - 6, y + 10), (x + 6, y + 10), (b, street), (a, street)], 'none', GREY, 1.2)
    for k, (a, b, kept) in enumerate(LIGHTS):
        x, y = (a + b) / 2, 44 + 34 * (k % 2)
        s.add(f'<circle cx="{x}" cy="{y}" r="14" fill="{LAMP if kept else "#fff"}" stroke="{INK if kept else GREY}" stroke-width="1.8"/>')
        if kept:
            s.text(x, y + 5.5, kept, bold=True)
        else:
            s.line(x - 8, y - 8, x + 8, y + 8, GREY, 2)
            s.line(x - 8, y + 8, x + 8, y - 8, GREY, 2)
    s.line(24, street, 676, street, INK, 3)
    for k, (a, b, who) in enumerate(PAGES, 1):
        y = 218 + 44 * ((k - 1) % 2)
        dashed(s, a, b, y, 32)
        s.text(a + 16, y + 22, k, bold=True)
        s.dot(who, y + 16, ORANGE, 6)
    s.dot(32, 321, ORANGE, 6)
    s.text(46, 326, t['pages'], at='start', size=14)
    s.add(f'<circle cx="430" cy="321" r="9" fill="#fff" stroke="{GREY}" stroke-width="1.8"/>')
    s.line(425, 316, 435, 326, GREY, 2)
    s.line(425, 326, 435, 316, GREY, 2)
    s.text(446, 326, t['off'], at='start', size=14)
    return s


def slots(t, num):
    s = Sheet(700, 300)
    x0, x1 = 180, 440
    dashed(s, x0, x1, 24, 32, ORANGE, .18, 'closed')
    s.text((x0 + x1) / 2, 46, 'V = [x, x + 1)')
    s.line(x0, 60, x0, 250, ORANGE, 1.6, '3 4')
    for k, (a, b) in enumerate(((120, 290), (180, 330), (214, 390))):
        y = 80 + 52 * k
        dashed(s, a, b, y, 32, BLUE, .16, 'closed')
        s.text(462, y + 22, t['slots'][k], at='start', size=15, bold=k == 1)
    s.arrow(40, 252, 672, 252, GREY, 1.5, head=8)
    s.text(668, 276, t['time'], at='end', size=14)
    s.dot(x0, 252, ORANGE, 6)
    s.text(x0, 278, 'x', bold=True, size=18)
    s.line(x1, 246, x1, 258, INK, 2)
    s.text(x1, 278, 'x + 1')
    return s


def road(t, num):
    s = Sheet(700, 254)
    places = ((12, 94, 176), (276, 12, 196), (276, 94, 196), (276, 176, 196), (524, 12, 164))
    for (x, y, w), (title, line) in zip(places, t['road'], strict=True):
        s.rect(x, y, w, 62, SAND, INK, r=9)
        s.text(x + w / 2, y + 27, title, bold=True)
        s.text(x + w / 2, y + 48, line, size=14)
    s.arrow(192, 106, 271, 50, INK, 2)
    s.arrow(192, 118, 271, 118, INK, 2)
    s.arrow(192, 146, 271, 194, INK, 2)
    s.arrow(476, 43, 519, 43, INK, 2)
    s.arrow(271, 132, 192, 132, ORANGE, 2, '6 5')
    s.arrow(271, 222, 152, 160, ORANGE, 2, '6 5')
    for y, colour, dash, words in ((112, INK, '', t['ways'][0]), (144, ORANGE, '6 5', t['ways'][1])):
        s.arrow(500, y, 548, y, colour, 2, dash)
        s.text(560, y + 5, words, at='start', size=14)
    s.add(kit.person('edmund', 44, 248, .62), kit.cat(620, 244, .8))
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((page_and_dog, own_list, walk, complaint, rational, lamps, slots, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
