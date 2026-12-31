"""The six pictures of F1 10.1, drawn from the numbers of the tale."""
from math import cos, radians, sin

import kit
from hotel import DARK, LAMP, box, door, guest, porter, sheets
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import guest_to, on_floor, one_on, passenger_to

TEXT = {
    'en': dict(
        sign='THE ANNEX', small='ALWAYS ONE MORE ROOM', full='FULL', tube='speaking tube', bench='a bench with five seats', off='falls off', hall='a corridor without an end', new='new guest', free='free',
        good='a pairing', bad='not a pairing', shared='shared', empty='empty', cups='cups', saucers='saucers', before='guests, old rooms', after='new rooms', bus='passengers, seats in the bus',
        lamp='lamp', bowl='half circle', floor='the line goes on for ever, to both sides', one='one ray, two partners',
        a=('A pairing', 'one partner for each, none left over'), b=('Three rules', ['itself, backwards,', 'one after the other']),
        e=('Same size', 'there is a pairing, one is enough'), f=('n with n + 1', 'annex and main house'), g=('n with 2n', 'guests and a bus'), h=('To and fro', 'the integers'), i=('Lamp', 'strip and line'),
        titles=['A desk with the night porter, a cat, and a corridor of doors. Door 0 is open and lit, and the guests stand at doors 1, 2 and 3',
                'Above, six people on a bench with five seats, and one falls off. Below, each guest of a corridor goes one door on',
                'Left, four cups on four saucers. Right, two cups on one saucer and one empty saucer',
                'Rooms 0 to 9. Guests 0 to 4 go to the even rooms, and passengers 0 to 4 go to the odd rooms',
                'A half circle on a line with a lamp at its centre. Rays go through points of the half circle to points of the line',
                'Boxes: the pairing at the bottom, same size on it, then three examples and the three rules, and the lamp on the rules']),
    'vi': dict(
        sign='KHU NHÀ PHỤ', small='LUÔN CÒN MỘT PHÒNG', full='HẾT PHÒNG', tube='ống nói', bench='ghế băng năm chỗ', off='bị rơi', hall='hành lang không có điểm cuối', new='khách mới', free='trống',
        good='phép ghép cặp', bad='chưa phải phép ghép cặp', shared='hai tách', empty='trống', cups='tách', saucers='đĩa', before='khách cũ, phòng cũ', after='phòng mới', bus='khách đi xe, số ghế',
        lamp='đèn', bowl='nửa đường tròn', floor='đường thẳng kéo dài mãi về hai phía', one='một tia, hai bạn cặp',
        a=('Phép ghép cặp', 'ai cũng có đúng một bạn, không ai thừa'), b=('Ba quy tắc', ['chính mình, đọc ngược,', 'làm liền nhau']),
        e=('Cùng cỡ', 'có một phép ghép cặp, một là đủ'), f=('n với n + 1', 'nhà phụ và nhà chính'), g=('n với 2n', 'khách và chiếc xe'), h=('Đi qua đi lại', 'các số nguyên'), i=('Ngọn đèn', 'thanh và đường thẳng'),
        titles=['Quầy của bác trực đêm, một con mèo và một hành lang nhiều cửa. Cửa 0 mở và sáng đèn, khách đứng trước các cửa 1, 2 và 3',
                'Trên: sáu người trên ghế băng năm chỗ, một người bị rơi. Dưới: mỗi vị khách trong hành lang sang phòng kế tiếp',
                'Bên trái: bốn tách trên bốn đĩa. Bên phải: hai tách trên một đĩa và một đĩa trống',
                'Các phòng từ 0 đến 9. Khách cũ từ 0 đến 4 vào phòng chẵn, khách đi xe từ 0 đến 4 vào phòng lẻ',
                'Nửa đường tròn đặt trên đường thẳng, tâm có ngọn đèn. Các tia sáng đi qua điểm của nửa đường tròn đến điểm của đường thẳng',
                'Các ô: dưới cùng là phép ghép cặp, trên đó là cùng cỡ, rồi đến ba ví dụ và ba quy tắc, ngọn đèn nằm trên ba quy tắc']),
}


def corridor(t, num):
    s = Sheet(700, 300)
    s.rect(0, 246, 700, 54, '#efe6d3')
    s.line(0, 246, 700, 246, DARK, 2)
    s.rect(24, 16, 226, 88, SAND, DARK, 2, r=6)
    s.text(137, 42, t['sign'], bold=True)
    s.text(137, 64, t['small'], size=14)
    s.rect(84, 74, 106, 24, '#fff', DARK, 1.2)
    s.text(137, 91, t['full'], size=14, bold=True)
    porter(s, 92, 246, .98, 1, 8)
    s.rect(114, 178, 122, 68, DARK, INK, 1.5, r=4)
    s.rect(106, 168, 138, 12, '#a9834f', INK, 1.5, r=3)
    s.path('M139 156C190 150 220 134 262 132H700', stroke='#b8902f', width=5)
    s.path('M128 146L144 152L144 162L128 168z', fill='#b8902f', stroke=INK, width=1)
    s.text(560, 122, t['tube'], size=14)
    for i in range(5):
        door(s, 292 + i * 88, 160, i, free=i == 0, h=86)
    for i in range(3):
        guest(s, 368 + i * 88, 286, i)
    s.add(kit.cat(300, 288, .62))
    s.text(676, 280, '. . .', bold=True)
    return s


def bench(t, num):
    s = Sheet(700, 330)
    s.text(20, 26, t['bench'], at='start', bold=True)
    for i in range(6):
        x, y = 150 + i * 62, 92
        if i < 5:
            guest(s, x, y, colour=ORANGE if i == 0 else BLUE, r=11)
        else:
            s.add('<g transform="rotate(62 470 118)">')
            guest(s, 470, 126, colour=BLUE, r=11)
            s.add('</g>')
    s.rect(120, 94, 308, 12, DARK, INK, 1.2, r=3)
    for x in (140, 408):
        s.rect(x, 106, 9, 28, DARK)
    s.text(150, 158, t['new'], size=14)
    s.text(500, 126, t['off'], at='start', size=15)
    s.line(20, 172, 680, 172, PALE, 1.5)
    s.text(20, 198, t['hall'], at='start', bold=True)
    for n in range(7):
        x = 40 + n * 92
        door(s, x, 236, n, w=46, h=70, free=n == 0, size=15)
        if n < 6:
            x2 = 40 + one_on(n) * 92 + 23
            s.path(f'M{x + 25} 232C{x + 40} 206 {x2 - 24} 206 {x2 - 5} 226', stroke=BLUE, width=2.5)
            s.poly([(x2, 233), (x2 - 11, 227), (x2 - 3, 220)], fill=BLUE)
    s.path('M617 232C632 206 655 206 684 212', stroke=BLUE, width=2.5)
    s.text(680, 278, '. . .', bold=True)
    return s


def cup(s, x, y, colour=BLUE):
    s.path(f'M{x - 17} {y - 24}h34c0 16 -8 24 -17 24s-17 -8 -17 -24z', colour, INK, 1.5, opacity=.35)
    s.path(f'M{x + 16} {y - 20}c12 -2 12 13 -3 12', stroke=INK, width=2)


def saucer(s, x, y):
    s.path(f'M{x - 32} {y}h64c-6 8 -14 9 -32 9s-26 -1 -32 -9z', '#fff', INK, 1.6)


def cups(t, num):
    s = Sheet(700, 190)
    s.line(350, 20, 350, 170, PALE, 1.5)
    s.text(174, 34, t['good'], bold=True)
    s.text(526, 34, t['bad'], bold=True)
    for i in range(4):
        saucer(s, 54 + i * 80, 120)
        cup(s, 54 + i * 80, 118)
        saucer(s, 406 + i * 80, 120)
    for x in (406, 646):
        cup(s, x, 118)
    cup(s, 486, 118)
    cup(s, 486, 92)
    s.text(486, 154, t['shared'], size=15)
    s.text(566, 154, t['empty'], size=15)
    return s


def bus(t, num):
    s = Sheet(700, 330)
    at = [38 + 66 * i for i in range(10)]
    s.text(20, 22, t['before'], at='start', size=15)
    s.text(20, 322, t['bus'], at='start', size=15)
    for n in range(5):
        x = 70 + n * 66
        a, b = at[guest_to(n)] + 21, at[passenger_to(n)] + 21
        guest(s, x, 64, n, BLUE, 11)
        s.arrow(x, 72, a, 122, BLUE, 2)
        guest(s, x + 20, 296, n, ORANGE, 11)
        s.arrow(x + 20, 256, b, 214, ORANGE, 2)
    for r, x in enumerate(at):
        door(s, x, 126, r, w=42, h=62, size=15)
        (s.dot if r % 2 else s.rect)(*((x + 21, 201, ORANGE, 5) if r % 2 else (x + 16, 196, 10, 10, BLUE)))
    s.text(676, 64, '. . .', bold=True, at='end')
    s.text(676, 296, '. . .', bold=True, at='end')
    return s


def lamp(t, num):
    s, cx, floor, r = Sheet(700, 300), 350, 240, 170
    cy = floor - r
    s.arrow(cx, floor, 20, floor, INK, 2)
    s.arrow(cx, floor, 680, floor, INK, 2)
    for angle in (-158, -138, -115, -90, -69, -53.13, -38, -28):
        x, y = cos(radians(angle)), 1 + sin(radians(angle))
        far = cx + on_floor(x, y) * r
        if not 24 < far < 676:
            k = (r * 1.72 * (1 if x > 0 else -1)) / x / r
            s.line(cx, cy, cx + k * x * r, cy + k * (1 - y) * r, ORANGE, 1.4, '5 5')
        else:
            s.line(cx, cy, far, floor, ORANGE, 1.6)
            s.dot(far, floor, INK, 5)
        s.dot(cx + x * r, floor - y * r, BLUE, 5)
    s.path(f'M{cx - r} {cy}A{r} {r} 0 0 0 {cx + r} {cy}', stroke=BLUE, width=3)
    for x in (cx - r, cx + r):
        s.dot(x, cy, '#fff', 6)
        s.ring(x, cy, 6, colour=BLUE, width=2, dash='')
    s.dot(cx, cy, LAMP, 11)
    s.ring(cx, cy, 11, colour=DARK, width=2, dash='')
    s.text(cx, cy - 22, t['lamp'], bold=True)
    s.text(cx + r + 14, cy + 5, t['bowl'], at='start', size=15)
    s.text(cx, 272, t['floor'], size=15)
    return s


def rests(t, num):
    s = Sheet(700, 400)
    for x, k in zip((14, 180, 346), 'fgh', strict=True):
        s.arrow(330, 222, x + 78, 186, GREY, 2)
        box(s, x, 120, 156, 64, *t[k], fill='#fff')
    s.arrow(370, 222, 580, 186, GREY, 2)
    box(s, 512, 104, 174, 80, *t['b'])
    s.arrow(599, 104, 599, 80, GREY, 2)
    box(s, 512, 14, 174, 64, *t['i'], fill='#fff')
    s.arrow(350, 330, 350, 290, GREY, 2)
    box(s, 160, 224, 380, 64, *t['e'], fill='#dfeaf6', stroke=BLUE)
    box(s, 160, 330, 380, 60, *t['a'], fill='#fdeedd', stroke=ORANGE)
    return s


both(lambda lang, t, num: sheets((corridor, bench, cups, bus, lamp, rests), t, num, lang), TEXT)
