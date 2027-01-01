"""The seven pictures of A2 11.1. The numbers come from sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AREA, BILL, DOT, FEES, LEFT, POLY, RIGHT, TICKET, bill, scale, table

GREEN, PLUM, BRASS, IRON, WOOD = '#398d76', '#8a5aa0', '#c79a2b', '#7b858c', '#c9a57a'
KIND = ((BLUE, GREEN), (ORANGE, PLUM))
CLERK = ('officer', dict(coat='#7a3f4a', hair='#cfcac0'))
TEXT = {
    'en': dict(
        sign='PAIRS ONLY', left='left tray', right='right tray', clerk='the clerk',
        bolts='bolts', nuts='nuts', iron='iron', brass='brass', round='round', square='square',
        tiles=['first day', 'twice the bolts', 'twice the bolts, twice the nuts'], pence='pence',
        bags='two bags', ticket='ticket', cost='bill', one='every number on the left', two='times every number on the right', three='times the fees,', four='then add',
        cards=['dot product', 'signed area', 'without t', 'with t', 'with t²'],
        rules=['bill of the clerk', 'postage by the piece', 'scratches in the bag'], before='before', after='after', twice='twice as much',
        road=[('Two bags', '(2, 3) and (6, 1)'), ('Every meeting', '35 of them, 4 kinds'), ('The ticket', 'the table of products'),
              ('A card', 'one fee for each kind'), ('The bill', 'times the fees, add'), ('Any fair rule', 'same ticket, other card')],
        titles=['A counter with a sign, a clerk behind it, and two bags on two trays, one with bolts and one with nuts',
                'Five rows and seven columns of dots in four colours, with 12, 2, 18 and 3 dots',
                'One tile with 71, two tiles that make 142, and four tiles that make 284',
                'Two bags, an arrow to a table with 12, 2, 18 and 3, and an arrow to the bill of 71',
                'A table 12, 2, 18, 3 and five cards with the answers 15, -16, 12, 20 and 3',
                'Three pairs of bars: 71 and 142, 12 and 17, 6 and 24, with a line at twice as much',
                'Six steps: two bags, every meeting, ticket, card, bill, any fair rule']),
    'vi': dict(
        sign='CHỈ NHẬN TỪNG CẶP', left='khay trái', right='khay phải', clerk='ông giữ quầy',
        bolts='bu lông', nuts='đai ốc', iron='sắt', brass='đồng', round='tròn', square='vuông',
        tiles=['hôm đầu', 'gấp đôi bu lông', 'gấp đôi cả bu lông lẫn đai ốc'], pence='xu',
        bags='hai túi', ticket='tấm phiếu', cost='hóa đơn', one='mỗi số bên trái', two='nhân mỗi số bên phải', three='nhân với phí,', four='rồi cộng lại',
        cards=['tích vô hướng', 'diện tích có dấu', 'không có t', 'đi với t', 'đi với t²'],
        rules=['hóa đơn ở quầy', 'bưu phí theo món', 'vết xước trong túi'], before='trước', after='sau', twice='gấp đôi',
        road=[('Hai chiếc túi', '(2; 3) và (6; 1)'), ('Mọi cuộc gặp', '35 lượt, 4 kiểu'), ('Tấm phiếu', 'bảng tích'),
              ('Tờ phí', 'mỗi kiểu một mức phí'), ('Hóa đơn', 'nhân với phí rồi cộng'), ('Quy tắc khác', 'phiếu cũ, tờ phí mới')],
        titles=['Một cái quầy có tấm bảng gỗ, ông giữ quầy đứng sau, hai chiếc túi trên hai khay, một túi bu lông, một túi đai ốc',
                'Năm hàng, bảy cột chấm với bốn màu, gồm 12, 2, 18 và 3 chấm',
                'Một viên gạch ghi 71, hai viên thành 142 và bốn viên thành 284',
                'Hai chiếc túi, mũi tên tới bảng số 12, 2, 18, 3, rồi mũi tên tới hóa đơn 71',
                'Bảng số 12, 2, 18, 3 và năm tờ phí cho các kết quả 15, -16, 12, 20 và 3',
                'Ba cặp cột: 71 và 142, 12 và 17, 6 và 24, với vạch gấp đôi',
                'Sáu bước: hai túi, mọi cuộc gặp, tấm phiếu, tờ phí, hóa đơn, quy tắc khác']),
}


def bolt(s, x, y, colour, k=1.0):
    """A bolt that lies on its side; (x, y) is its middle."""
    s.rect(x - 16 * k, y - 8 * k, 8 * k, 16 * k, colour, INK, 1.2, 2)
    s.rect(x - 8 * k, y - 4 * k, 24 * k, 8 * k, colour, INK, 1.2, 1)
    for i in range(4):
        s.line(x + (-3 + 5 * i) * k, y - 4 * k, x + (-1 + 5 * i) * k, y + 4 * k, INK, 1)


def nut(s, x, y, square, r=9):
    if square:
        s.rect(x - r, y - r, 2 * r, 2 * r, '#d9d2bf', INK, 1.5)
    else:
        s.dot(x, y, INK, r)
        s.dot(x, y, '#d9d2bf', r - 1.5)
    s.dot(x, y, INK, r * .42)


def bag(s, x, y, w=104, h=84):
    """An open bag; (x, y) is the middle of its base."""
    s.path(f'M{x - w / 2} {y - h}q{w / 2} 14 {w} 0l6 {h - 12}q0 12 -14 12h{-w + 16}q-14 0 -14 -12z', '#ead9b8', '#8d6f45', 2)


def counter(t, num):
    s = Sheet(700, 372)
    s.rect(0, 0, 700, 372, '#efe9dc')
    s.rect(215, 16, 270, 42, WOOD, INK, 2, 6)
    s.text(350, 44, t['sign'], size=19, bold=True)
    for x in (240, 460):
        s.line(x, 0, x, 16, INK, 2)
    s.add(kit.person(CLERK, 350, 262, 1.25))
    s.rect(60, 224, 580, 30, WOOD, INK, 2, 4)
    s.rect(80, 254, 540, 104, '#dcc29b', INK, 2)
    s.text(350, 284, t['clerk'], size=16)
    for x, name, what in ((180, 'left', 'bolts'), (520, 'right', 'nuts')):
        s.rect(x - 92, 214, 184, 10, BRASS, INK, 1.5, 5)
        bag(s, x, 212)
        s.text(x, 284, t[name], size=16, bold=True)
        s.text(x, 306, t[what], size=16)
    for i, (x, y) in enumerate(((158, 172), (198, 166), (150, 196), (182, 190), (212, 194))):
        bolt(s, x, y, IRON if i < 2 else BRASS, .85)
    for i, (x, y) in enumerate(((484, 166), (508, 164), (532, 164), (484, 192), (508, 190), (532, 190), (556, 178))):
        nut(s, x, y, i == 6, 9)
    return s


def dots(t, num):
    s, x0, y0, d = Sheet(700, 330), 230, 100, 42
    for j in range(7):
        nut(s, x0 + j * d + (14 if j == 6 else 0), 62, j == 6)
    s.text(x0 + 2.5 * d, 34, t['nuts'] + ': ' + t['round'], size=16, bold=True)
    s.text(x0 + 6 * d + 14, 34, t['square'], size=16, bold=True)
    for i in range(5):
        y = y0 + i * d + (14 if i > 1 else 0)
        bolt(s, x0 - 50, y, IRON if i < 2 else BRASS)
        for j in range(7):
            s.dot(x0 + j * d + (14 if j == 6 else 0), y, KIND[i > 1][j == 6], 11)
    s.text(150, y0 + d / 2 + 5, t['iron'], at='end', bold=True)
    s.text(150, y0 + 3 * d + 19, t['brass'], at='end', bold=True)
    for i, y in ((0, y0 + d / 2), (1, y0 + 3 * d + 14)):
        for j in (0, 1):
            n = (2, 3)[i], (6, 1)[j]
            s.text(545, y - 4 + 22 * j, f'{n[0]} · {n[1]} = {n[0] * n[1]}', KIND[i][j], 'start', 17, True)
            s.dot(530, y - 10 + 22 * j, KIND[i][j], 6)
    return s


def tiles(t, num):
    s, w, h = Sheet(700, 268), 118, 84
    for x, cols, rows, words in ((30, 1, 1, 0), (208, 1, 2, 1), (386, 2, 2, 2)):
        for i in range(rows):
            for j in range(cols):
                a, b = x + j * w, 218 - (i + 1) * h
                s.rect(a, b, w, h, ORANGE if i or j else BLUE, INK, 1.5, opacity=.16 if i or j else .3)
                s.text(a + w / 2, b + h / 2 + 7, BILL, size=20, bold=True)
        s.text(x + cols * w / 2, 32, f'{BILL * rows * cols} {t["pence"]}', size=18, bold=True)
        s.text(x + cols * w / 2, 246, t['tiles'][words], size=15)
    return s


def machine(t, num):
    s, c = Sheet(700, 236), '; ' if num(.5) == '0,5' else ', '
    for y, v in ((82, LEFT), (148, RIGHT)):
        s.cell(16, y - 22, 96, 44, f'({v[0]}{c}{v[1]})', SAND, 1)
    s.text(64, 38, t['bags'], bold=True)
    s.matrix(296, 72, TICKET, fill=lambda i, j: (KIND[i][j], .22))
    s.text(354, 38, t['ticket'], bold=True)
    s.arrow(122, 82, 280, 104, ORANGE, 3)
    s.arrow(122, 148, 280, 126, ORANGE, 3)
    s.text(200, 192, t['one'], ORANGE, size=15)
    s.text(200, 213, t['two'], ORANGE, size=15)
    s.arrow(428, 112, 586, 112, BLUE, 3)
    s.text(507, 192, t['three'], BLUE, size=15)
    s.text(507, 213, t['four'], BLUE, size=15)
    s.cell(598, 88, 84, 50, BILL, BLUE, .18, bold=True)
    s.text(640, 38, t['cost'], bold=True)
    return s


def cards(t, num):
    s = Sheet(700, 376)

    def names(x, y, w, h):
        for k in (0, 1):
            s.text(x - 12, y + h * (k + .5) + 5, t[('iron', 'brass')[k]], at='end', size=13)
            s.text(x + w * (k + .5), y - 7, t[('round', 'square')[k]], size=13)
    s.text(108, 24, t['ticket'], bold=True)
    s.matrix(58, 54, TICKET, 50, 36, fill=lambda i, j: (KIND[i][j], .22))
    names(58, 54, 50, 36)
    for k, (card, name) in enumerate(zip((DOT, AREA) + POLY, t['cards'], strict=True)):
        x, y = (290, 518)[k] if k < 2 else 58 + 230 * (k - 2), 54 if k < 2 else 248
        s.text(x + 47, y - 30, name, size=15, bold=True)
        names(x, y, 47, 37)
        s.matrix(x, y, [[str(n).replace('-', '−') for n in row] for row in card], 44, 34,
                 lambda i, j, card=card: (KIND[i][j], .22) if card[i][j] else ('#fff', 1))
        s.text(x + 112, y + 44, f'= {str(bill(card, TICKET)).replace("-", "−")}', at='start', size=18, bold=True)
    s.line(20, 180, 680, 180, PALE, 1.5)
    return s


def compare(t, num):
    s, base, unit = Sheet(700, 330), 268, 52
    values = ((BILL, bill(FEES, table(scale(2, LEFT), RIGHT))), (12, 17), (6, 24))
    s.line(40, base, 676, base, INK, 2)
    for k, (a, b) in enumerate(values):
        x = 40 + 194 * k
        fine = b == 2 * a
        s.rect(x, base - unit, 54, unit, GREY, r=2, opacity=.45)
        s.rect(x + 68, base - unit * b / a, 54, unit * b / a, BLUE if fine else ORANGE, r=2, opacity=.75)
        s.text(x + 27, base - unit - 8, a, bold=True)
        s.text(x + 95, base - unit * b / a - 8, b, bold=True)
        s.text(x + 27, base + 20, t['before'], size=14)
        s.text(x + 95, base + 20, t['after'], size=14)
        s.text(x + 61, base + 46, t['rules'][k], size=15, bold=True)
        s.line(x + 62, base - 2 * unit, x + 128, base - 2 * unit, INK, 2, '6 4')
    s.text(602, base - 2 * unit + 5, t['twice'], at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 226)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((counter, dots, tiles, machine, cards, compare, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
