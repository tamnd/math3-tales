"""The seven pictures of G1 10.3, drawn from the rooms, the cut, the weights and the walking lamp in sums.py."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROOMS, cut, lamp, parts, weight, with_weights

LIGHT = '#f2b632'
TEXT = {
    'en': dict(
        rooms=['1, drawing room', '2, corridor', '3, kitchen', '4, map room', '5, attic'], units=['3 metres', '0.4 cat lengths', 'not at all', '0.8 paces', '2.5 broom lengths'],
        things=['candlestick', 'slipper', 'teapot', 'globe', 'broom'],
        first='first night', second='second night', long='the long ruler d', short='the short ruler min(d, 1)', d='true distance', says='it says',
        most='the most it can count', did='what it counted', room='room', total='together 0.68125, and all later rooms at most 0.03125',
        hand='hand', weight='weight', night='night', dark='all dark', with_='with weights', big='largest difference',
        clerk='clerk', edge='the edge of the school ruler: one room for each point', lit='the lamp burns here, on no slip',
        road=[('One midnight', 'a point of the product'), ('Cut at 1', 'the open sets stay'), ('Halve the weights', '1/2, 1/4, 1/8, …'),
              ('One bill', 'never more than 1'), ('Demands', 'in finitely many rooms'), ('Too many rooms', 'no ruler at all')],
        titles=['Five rooms, each with a ring for the first night and a dot for the second night on a line, and below it the distance',
                'A graph that rises with the straight line up to the height 1 and then stays at 1',
                'Bars for the rooms 1 to 5. The pale bars have the heights 1/2, 1/4, 1/8, 1/16 and 1/32, the dark parts 0.5, 0.1, 0, 0.05 and 0.03125',
                'Six dials that get smaller, with the hands 1, 2, 3, 4, 5 and, after a gap, hand 40',
                'Five rows of lamps. In the first all are dark, then the burning lamp moves one room to the right each night. The distance is 1/2, 1/4, 1/8, 1/16',
                'A line from 0 to 1 with the points of the slips of four clerks and one orange point that is on no slip',
                'Six steps: one midnight, cut at 1, halve the weights, one bill, demands in finitely many rooms, too many rooms']),
    'vi': dict(
        rooms=['1, phòng khách', '2, hành lang', '3, nhà bếp', '4, phòng bản đồ', '5, gác mái'], units=['3 mét', '0,4 con mèo', 'đứng yên', '0,8 bước chân', '2,5 cán chổi'],
        things=['cây nến', 'chiếc dép', 'ấm trà', 'quả địa cầu', 'cái chổi'],
        first='đêm trước', second='đêm sau', long='thước dài d', short='thước ngắn min(d, 1)', d='khoảng cách thật', says='thước nói',
        most='mức cao nhất được tính', did='mức đã tính', room='phòng', total='cộng lại 0,68125, còn mọi phòng sau nhiều nhất 0,03125',
        hand='kim', weight='trọng số', night='đêm', dark='tối om', with_='theo trọng số', big='độ lệch lớn nhất',
        clerk='người gác', edge='mép thước học trò: mỗi điểm một căn phòng', lit='đèn sáng ở đây, không mẩu giấy nào ghi',
        road=[('Một nửa đêm', 'một điểm của tích'), ('Cắt ở 1', 'tập mở vẫn như cũ'), ('Trọng số giảm nửa', '1/2, 1/4, 1/8, …'),
              ('Một hóa đơn', 'không bao giờ quá 1'), ('Yêu cầu', 'ở hữu hạn phòng'), ('Quá nhiều phòng', 'không có thước nào')],
        titles=['Năm căn phòng, mỗi phòng có một vòng tròn cho đêm trước và một chấm cho đêm sau trên một đoạn thẳng, bên dưới là khoảng cách',
                'Đồ thị đi lên theo đường thẳng đến độ cao 1 rồi nằm ngang ở 1',
                'Các thanh cho phòng 1 đến phòng 5. Thanh nhạt cao 1/2, 1/4, 1/8, 1/16 và 1/32, phần đậm là 0,5; 0,1; 0; 0,05 và 0,03125',
                'Sáu mặt đồng hồ nhỏ dần, có kim 1, 2, 3, 4, 5 và, sau một quãng trống, kim 40',
                'Năm hàng đèn. Hàng đầu tối hết, sau đó mỗi đêm ngọn đèn sáng dời sang phải một phòng. Khoảng cách là 1/2, 1/4, 1/8, 1/16',
                'Một đoạn từ 0 đến 1 có các điểm trên mẩu giấy của bốn người gác và một điểm màu cam không mẩu giấy nào ghi',
                'Sáu bước: một nửa đêm, cắt ở 1, trọng số giảm nửa, một hóa đơn, yêu cầu ở hữu hạn phòng, quá nhiều phòng']),
}
SLIPS = ((.5,), (.33, .75), (.2, .6), (.11, .88))      # what the first four clerks ask for, on the edge from 0 to 1
FREE = .42


def rooms(t, num):
    s = Sheet(700, 250)
    longest = float(max(ROOMS))
    for k, d in enumerate(ROOMS):
        x, y = 14 + 136 * k, 44
        s.rect(x, y, 128, 124, SAND, INK, 1.5, 4)
        s.text(x + 64, y - 12, t['rooms'][k], size=15, bold=True)
        a, b = x + 22, x + 22 + 84 * float(d) / longest
        s.line(x + 12, y + 72, x + 116, y + 72, GREY, 1.5)
        s.ring(a, y + 72, 11, 11, BLUE, 3, '')
        s.dot(b, y + 72, ORANGE, 6.5)
        if d > 1:
            s.arrow(a + 14, y + 48, b, y + 48, INK, 1.5, head=8)
        s.text(x + 64, y + 26, t['things'][k], size=15)
        s.text(x + 64, y + 148, t['units'][k], size=15)
    s.ring(200, 230, 9, 9, BLUE, 3, '')
    s.text(218, 235, t['first'], at='start')
    s.dot(400, 230, ORANGE, 6.5)
    s.text(416, 235, t['second'], at='start')
    return s


def short(t, num):
    s = Sheet(700, 300)
    p = s.plane(70, 250, 120, (0, 4), (0, 2), grid=False, unit_y=90, names=(t['d'], t['says']), num=num)
    s.line(*p(0, 0), *p(2.1, 2.1), GREY, 2.5, '7 6')
    s.text(p(2.1, 0)[0] + 12, p(0, 2)[1] + 8, t['long'], at='start', size=16)
    s.curve([p(x / 20, cut(x / 20)) for x in range(81)], BLUE, 4.5)
    s.text(*p(2.9, 1.13), t['short'], size=16, bold=True)
    for x in (.4, 3):
        s.line(*p(x, 0), *p(x, cut(x)), ORANGE, 1.5, '3 5')
        s.dot(*p(x, cut(x)), ORANGE, 6.5)
        if x < 1:
            s.text(p(x, 0)[0] + 8, p(x, 0)[1] - 10, num(x), at='start', size=14)
    return s


def bill(t, num):
    s = Sheet(700, 344)
    base, high = 262, 430
    s.line(50, base, 660, base, INK, 2)
    for k, part in enumerate(parts(ROOMS)):
        x, h, q = 64 + 122 * k, high * float(weight(k + 1)), high * float(part)
        s.rect(x, base - h, 82, h, BLUE, BLUE, 1.5, opacity=.16)
        if q:
            s.rect(x, base - q, 82, q, BLUE)
        s.text(x + 41, base - h - 10, f'1/{2 ** (k + 1)}', size=15)
        s.text(x + 41, base + 22, f'{t["room"]} {k + 1}', size=15)
        s.text(x + 41, base + 44, num(float(part), 5 if k == 4 else None), size=16, bold=True)
    s.rect(330, 34, 26, 18, BLUE, BLUE, 1.5, opacity=.16)
    s.text(366, 49, t['most'], at='start')
    s.rect(330, 64, 26, 18, BLUE)
    s.text(366, 79, t['did'], at='start')
    s.text(350, 334, t['total'], size=15)
    return s


def clock(t, num):
    s = Sheet(700, 240)
    x = 20
    for n, r, angle in ((1, 72, 60), (2, 56, 200), (3, 44, 330), (4, 34, 110), (5, 27, 15), (40, 15, 90)):
        x += r
        cy = 172 - r
        s.add(f'<circle cx="{x}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
        for q in range(12):
            a = radians(30 * q)
            s.line(x + (r - 2) * cos(a), cy + (r - 2) * sin(a), x + r * .86 * cos(a), cy + r * .86 * sin(a), GREY, 1.2)
        a = radians(angle)
        s.arrow(x, cy, x + r * .72 * cos(a), cy - r * .72 * sin(a), ORANGE if n == 40 else BLUE, 3.5, head=min(11, r * .5))
        s.text(x, 198, f'{t["hand"]} {n}', size=15, bold=n == 40)
        s.text(x, 222, f'1/2{"⁴⁰"}' if n == 40 else f'1/{2 ** n}', size=15)
        x += r + (18 if n < 5 else 82)
        if n == 5:
            s.text(x - 40, 150, '…', size=24)
    s.text(690, 24, f'{t["hand"]} / {t["weight"]}', at='end', size=15)
    return s


def corridor(t, num):
    s = Sheet(700, 330)
    count = 7
    for k in range(count):
        s.text(148 + 46 * k, 46, k + 1, GREY, size=15)
    s.text(148 + 46 * 3, 24, t['room'], size=15)
    s.text(500, 46, t['with_'], size=15, bold=True)
    s.text(624, 46, t['big'], size=15, bold=True)
    dark = (0,) * count
    for n in range(5):
        y = 84 + 50 * n
        state = lamp(n, count) if n else dark
        s.text(20, y + 5, f'{t["night"]} {n}' if n else t['dark'], at='start', bold=True)
        s.line(124, y + 18, 448, y + 18, PALE, 1.5)
        for k, on in enumerate(state):
            x = 148 + 46 * k
            if on:
                for q in range(8):
                    a = radians(45 * q)
                    s.line(x + 14 * cos(a), y + 14 * sin(a), x + 19 * cos(a), y + 19 * sin(a), ORANGE, 2)
            s.add(f'<circle cx="{x}" cy="{y}" r="10" fill="{LIGHT if on else "#4a4a4a"}" stroke="{INK}" stroke-width="1.5"/>')
        d = with_weights(dark, state)
        s.text(500, y + 5, f'{d.numerator}/{d.denominator}' if d else '0', size=17, bold=True)
        s.text(624, y + 5, max(state), size=17)
    return s


def clerks(t, num):
    s = Sheet(700, 330)
    x0, w, y = 40, 620, 262

    def at(v):
        return x0 + w * v
    s.rect(x0, y, w, 26, SAND, INK, 1.5)
    for k in range(11):
        s.line(at(k / 10), y, at(k / 10), y + 9, INK, 1)
    s.text(x0, y + 46, 0, size=15)
    s.text(x0 + w, y + 46, 1, size=15)
    s.text(350, y + 58, t['edge'], size=15)
    for k, slip in enumerate(SLIPS):
        cx = (106, 268, 432, 594)[k]
        s.rect(cx - 66, 20, 132, 56, '#fff', INK, 1.5, 4)
        s.text(cx, 44, f'{t["clerk"]} {k + 1}', size=15, bold=True)
        s.text(cx, 66, '; '.join(num(v) for v in slip), size=15)
    owner = {v: k for k, slip in enumerate(SLIPS) for v in slip}
    for v, k in sorted(owner.items()):
        s.dot(at(v), y, BLUE, 11, k + 1)
    s.line(at(FREE), 150, at(FREE), y - 8, ORANGE, 2, '3 5')
    s.add(f'<circle cx="{at(FREE):.1f}" cy="138" r="13" fill="{LIGHT}" stroke="{INK}" stroke-width="1.5"/>')
    for q in range(8):
        a = radians(45 * q)
        s.line(at(FREE) + 18 * cos(a), 138 + 18 * sin(a), at(FREE) + 25 * cos(a), 138 + 25 * sin(a), ORANGE, 2.5)
    s.dot(at(FREE), y, ORANGE, 8)
    s.text(at(FREE) + 36, 143, t['lit'], at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, picture in enumerate((rooms, short, bill, clock, corridor, clerks, road)):
        picture(t, num).save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
