"""The pictures of tale 12.1, drawn from the counts in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOOK, BORED, FOLLOW, PLACES

GREEN = '#398d76'
TEXT = {
    'en': dict(
        places=['garden', 'tea house', 'kite loft', 'orchard', 'ferry'], tower='the tower', monday='this morning', after=['After the garden', 'After the tea house'],
        nights='{} nights', half='one half', then='{}, then garden', town='town bank', far='far bank', out='outward bound', back='homeward bound', middle='"middle"',
        road=[('The book', '1,201 mornings'), ('Count the pairs', 'what follows each place'), ('Look further back', 'no sign of a memory'), ('Lay the hat down', 'the last line is enough'), ('The matrix P', 'each row adds up to 1'), ('Whole stories', 'multiply along the path')],
        titles=['A town with a tower and five places: a garden in the middle and four places on a ring', 'Twenty mornings from left to right, with one dot each in one of five rows', 'Bars for the next place after the garden and after the tea house',
                'Five bars near one half: the share of the garden after the garden, sorted by the print before', 'The five places with arrows and the chances 1/2, 1/8 and 1/3', 'Two boats in the middle of the water. One comes from the town, one from the far bank',
                'Six steps from the book to the chance of a story']),
    'vi': dict(
        places=['khu vườn', 'quán trà', 'gác diều', 'vườn quả', 'bến phà'], tower='tháp cồng', monday='sáng nay', after=['Sau khu vườn', 'Sau quán trà'],
        nights='{} đêm', half='một nửa', then='{}, rồi khu vườn', town='bờ phố', far='bờ kia', out='chiều đi', back='chiều về', middle='"giữa sông"',
        road=[('Cuốn sổ', '1201 buổi sáng'), ('Đếm từng cặp', 'sau mỗi nơi là nơi nào'), ('Nhìn xa hơn nữa', 'không có dấu hiệu trí nhớ'), ('Úp cái mũ xuống', 'một dòng cuối là đủ'), ('Ma trận P', 'mỗi hàng có tổng bằng 1'), ('Cả câu chuyện', 'nhân dọc theo đường đi')],
        titles=['Thành phố có một ngọn tháp và năm nơi: khu vườn ở giữa, bốn nơi trên một vòng', 'Hai mươi buổi sáng từ trái sang phải, mỗi sáng một chấm ở một trong năm hàng', 'Các thanh cho nơi kế tiếp sau khu vườn và sau quán trà',
                'Năm thanh gần một nửa: tỉ lệ khu vườn sau khu vườn, chia theo dấu chân trước đó', 'Năm nơi với các mũi tên và xác suất 1/2, 1/8, 1/3', 'Hai con phà giữa sông. Một chiếc từ bờ phố sang, một chiếc từ bờ kia về',
                'Sáu bước từ cuốn sổ đến xác suất của một câu chuyện']),
}
SPOT = [(350, 165), (350, 52), (560, 165), (350, 278), (140, 165)]


def roof(s, x, y, w, h, colour, wall='#fff'):
    s.rect(x - w / 2, y - h, w, h, wall, INK, 1.5)
    s.poly([(x - w / 2 - 6, y - h), (x, y - h - h * .7), (x + w / 2 + 6, y - h)], colour, INK, 1.5)


def town(t, num):
    s = Sheet(700, 372)
    s.add('<g transform="translate(0 14)">')
    s.ring(350, 170, 205, 108, PALE, 16, '')
    for x, y in SPOT[1:]:
        s.line(350, 165, x, y, PALE, 16)
    s.dot(350, 160, '#dcebd8', 60)
    for x, y in ((322, 150), (350, 138), (378, 150), (334, 172), (368, 172)):
        s.dot(x, y, GREEN, 9)
        s.line(x, y + 8, x, y + 16, '#7a4a2b', 2)
    roof(s, 350, 62, 54, 26, ORANGE, SAND)                       # tea house
    s.path('M340 26q-4 -6 0 -11M352 26q-4 -6 0 -11', stroke=GREY, width=1.5)
    roof(s, 560, 180, 40, 46, BLUE)                              # kite loft with a kite
    s.poly([(612, 82), (628, 100), (612, 126), (596, 100)], '#fbe3cd', ORANGE)
    s.path('M612 126q-8 20 -30 24', stroke=GREY, width=1.5)
    for x in (318, 350, 382):                                     # orchard
        s.dot(x, 268, '#a9cba4', 15)
        s.line(x, 282, x, 294, '#7a4a2b', 3)
        s.dot(x - 5, 265, ORANGE, 3)
        s.dot(x + 5, 272, ORANGE, 3)
    s.path('M60 190q12 -7 24 0t24 0t24 0t24 0t24 0t24 0V206H60z', fill='#a9cfdd')  # ferry
    s.poly([(108, 172), (172, 172), (160, 192), (120, 192)], '#7a4a2b')
    s.rect(126, 154, 26, 18, '#fff', INK)
    names = [(350, 205), (392, 40), (560, 206), (350, 316), (140, 228)]
    for i, (x, y) in enumerate(names):
        s.text(x, y, t['places'][i], bold=i == 0, at='start' if i == 1 else 'middle')
    s.rect(64, 260, 34, 74, SAND, INK)                            # the tower
    s.poly([(56, 260), (81, 234), (106, 260)], '#8a5a2b', INK, 1.5)
    s.dot(81, 280, '#c79a2b', 10)
    s.text(116, 318, t['tower'], at='start')
    s.add('</g>')
    return s


def last_page(t, num):
    s = Sheet(700, 250)
    last = BOOK[-20:]
    for i, name in enumerate(t['places']):
        y = 38 + 38 * i
        s.line(110, y, 676, y, PALE, 1.5)
        s.text(98, y + 5, name, at='end', size=15)
    points = [(124 + 28 * k, 38 + 38 * PLACES.index(p)) for k, p in enumerate(last)]
    s.curve(points, GREY, 1.2)
    for k, (x, y) in enumerate(points):
        s.dot(x, y, ORANGE if last[k] == 'garden' else BLUE, 7)
    s.line(points[-1][0], 204, points[-1][0], 216, GREY, 1.5)
    s.text(690, 234, t['monday'], at='end', size=15)
    return s


def follow(t, num):
    s = Sheet(700, 262)
    for k, place in enumerate(('garden', 'tea')):
        x, row, total = 100 + 345 * k, FOLLOW[place], sum(FOLLOW[place])
        s.text(x, 28, t['after'][k], at='start', bold=True)
        s.line(x, 44, x, 246, GREY, 1.5)
        for j, n in enumerate(row):
            y = 52 + 38 * j
            s.text(x - 8, y + 18, t['places'][j], at='end', size=14)
            if n:
                s.bar(x, y, n / total * 330, 24, ORANGE if j == 0 else BLUE)
            s.text(x + n / total * 330 + 8, y + 18, num(n / total, 2), at='start', size=15)
    return s


def bored(t, num):
    s = Sheet(700, 268)
    x0 = 236
    for i, (nights, again) in enumerate(BORED):
        y = 40 + 40 * i
        s.text(x0 - 10, y + 18, t['then'].format(t['places'][i]), at='end', size=15)
        s.bar(x0, y, again / nights * 560, 24, ORANGE if i == 0 else BLUE)
        s.text(x0 + 326, y + 18, num(again / nights, 2), at='start')
        s.text(x0 + 10, y + 18, t['nights'].format(nights), '#fff', at='start', size=14)
    s.line(x0, 32, x0, 236, GREY, 1.5)
    s.line(x0 + 280, 32, x0 + 280, 240, INK, 1.5, '5 5')
    s.text(x0 + 280, 258, t['half'], size=15)
    return s


def chain(s, t, x0, y0, rx, ry):
    """The five places and the arrows of the rule."""
    at = [(x0, y0), (x0, y0 - ry), (x0 + rx, y0), (x0, y0 + ry), (x0 - rx, y0)]

    def way(a, b, words, colour, side):
        (x1, y1), (x2, y2) = at[a], at[b]
        length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        c, d = (x2 - x1) / length, (y2 - y1) / length
        nx, ny = -d * 7, c * 7
        ra, rb = 1 / ((c / 60) ** 2 + (d / 27) ** 2) ** .5, 1 / ((c / 60) ** 2 + (d / 27) ** 2) ** .5
        s.arrow(x1 + c * ra + nx, y1 + d * ra + ny, x2 - c * rb + nx, y2 - d * rb + ny, colour, 2.2, head=10)
        s.text(x1 + (x2 - x1) / 2 + nx * side, y1 + (y2 - y1) / 2 + ny * side + 5, words, size=14)
    for j in range(1, 5):
        way(0, j, '1/8', ORANGE, 3.4)
        way(j, 0, '1/3', BLUE, 3.4)
        k = j % 4 + 1
        way(j, k, '1/3', BLUE, 3.4)
        way(k, j, '1/3', BLUE, 3.4)
    for i, (x, y) in enumerate(at):
        s.rect(x - 52, y - 20, 104, 40, '#fbe3cd' if i == 0 else '#dfe9f5', INK, r=18)
        s.text(x, y + 5, t['places'][i], bold=i == 0)
    return at


def rule(t, num):
    s = Sheet(700, 400)
    x, y = 350, 200
    s.path(f'M{x + 40} {y - 20}C{x + 66} {y - 74} {x + 120} {y - 62} {x + 58} {y - 13}', stroke=ORANGE, width=2.4)
    s.poly([(x + 52, y - 8), (x + 66, y - 10), (x + 58, y - 20)], ORANGE)
    chain(s, t, x, y, 250, 165)
    s.text(x + 72, y - 70, '1/2', bold=True)
    return s


def boat(s, x, y, look):
    s.poly([(x - 40, y - 14), (x + 40, y - 14), (x + 28, y + 6), (x - 28, y + 6)], '#7a4a2b')
    s.rect(x - 16 - 6 * look, y - 34, 32, 20, '#fff', INK)
    s.line(x + 24 * look, y - 14, x + 24 * look, y - 50, INK, 2)
    s.poly([(x + 24 * look, y - 50), (x + 24 * look - 16 * look, y - 44), (x + 24 * look, y - 38)], ORANGE)


def ferry(t, num):
    s = Sheet(700, 290)
    for k, y in enumerate((92, 226)):
        s.rect(110, y - 4, 480, 26, '#cfe4ec')
        s.rect(20, y - 24, 90, 46, '#dcd3bd', r=4)
        s.rect(590, y - 24, 90, 46, '#dcebd8', r=4)
        s.text(65, y + 4, t['town'], size=15)
        s.text(635, y + 4, t['far'], size=15)
        look = 1 if k == 0 else -1
        boat(s, 350, y, look)
        a, b = (120, 296) if look == 1 else (580, 404)
        s.line(a, y - 12, b, y - 12, GREY, 2, '3 6')
        s.arrow(350 + look * 56, y - 12, 350 + look * 226, y - 12, ORANGE, 3)
        s.text(350, y - 62, t['middle'] + ', ' + (t['out'] if k == 0 else t['back']), bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = (town, last_page, follow, bored, rule, ferry, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
