"""The seven pictures of A2 14.6: the shaft, the two doublings, the lattices, the barrel, the endless row and the road."""
from itertools import product
from math import exp

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import THIRD, steps, use

TEXT = {
    'en': dict(
        doors=[('A6', 'The Arrow Workshops', 'without Division'), ('N4', 'The Mill That Runs', 'by Itself'), ('N7', 'The Ocean', 'of Functions')],
        cabin='signal cabin', clock='clock with five hours', whole='whole numbers', into='becomes', never='left out',
        litres='litres', minute='minutes', beats=['1 beat', '2 beats', '4 beats', 'no beats'],
        right='to the right', left='to the left', before='before', after='after', gone='{} falls out', zero='only 0',
        half='half of each',
        road=[('The card', 'from Chapter 2'), ('Door A6', 'no halves'), ('Door N4', 'no beats'),
              ('Door N7', 'no end'), ('The back', 'what the reason needs'), ('The axes', 'simple, if allowed')],
        titles=['A shaft with a cage in which Alice, Oliver and Professor Abel stand, and three doors above it: A6, N4 and N7',
                'Above, the hours 0 to 4 and arrows to their doubles, each hour is hit. Below, the numbers 0 to 4 and arrows to 0, 2, 4, 6, 8, and the odd numbers stay empty',
                'A grid of pairs from -4 to 4. Full dots where the sum of the two numbers can be divided by 3, and two arrows to (2, 1) and (1, 2)',
                'The water falls from 1 litre in one, two and four steps and along a smooth curve. At the end 0, 0.25, 0.32 and 0.37 are left',
                'Two rows of dials that go on to the right. In the first each number moves to the right, in the second to the left',
                'A grid of pairs with the arrows (1, 1) and (1, \u22121). Full dots where the sum is even, and the pair (1, 0) as a ring between the halves of the arrows',
                'Six steps: the card, door A6, door N4, door N7, the back, the axes']),
    'vi': dict(
        doors=[('A6', 'Xưởng Mũi Tên', 'Không Phép Chia'), ('N4', 'Cối Xay', 'Tự Chạy'), ('N7', 'Đại Dương', 'Hàm Số')],
        cabin='buồng báo hiệu', clock='đồng hồ năm giờ', whole='số nguyên', into='thành', never='bị sót',
        litres='lít', minute='phút', beats=['1 nhịp', '2 nhịp', '4 nhịp', 'không nhịp'],
        right='sang phải', left='sang trái', before='trước', after='sau', gone='{} rơi mất', zero='chỉ có 0',
        half='mỗi trục một nửa',
        road=[('Tấm thẻ', 'từ Chương 2'), ('Cửa A6', 'không bán nửa mũi tên'), ('Cửa N4', 'không có nhịp'),
              ('Cửa N7', 'không có điểm cuối'), ('Mặt sau', 'lý do cần những gì'), ('Hai trục', 'đơn giản, nếu được')],
        titles=['Giếng thang máy với buồng thang chở Alice, Oliver và Giáo sư Abel, phía trên có ba cánh cửa: A6, N4 và N7',
                'Hàng trên là các giờ từ 0 đến 4 với mũi tên tới giờ gấp đôi, giờ nào cũng có mũi tên tới. Hàng dưới là các số từ 0 đến 4 với mũi tên tới 0, 2, 4, 6, 8, còn các số lẻ thì trống',
                'Lưới các cặp số từ -4 đến 4. Chấm đặc ở nơi tổng hai số chia hết cho 3, và hai mũi tên tới (2; 1) và (1; 2)',
                'Nước giảm từ 1 lít theo một, hai, bốn bậc và theo một đường trơn. Cuối cùng còn 0; 0,25; 0,32 và 0,37',
                'Hai hàng mặt số kéo dài mãi sang phải. Ở hàng đầu các con số dời sang phải, ở hàng sau dời sang trái',
                'Lưới các cặp số với hai mũi tên (1; 1) và (1; \u22121). Chấm đặc ở nơi tổng là số chẵn, còn cặp (1; 0) là một vòng tròn nằm giữa nửa của hai mũi tên',
                'Sáu chặng: tấm thẻ, cửa A6, cửa N4, cửa N7, mặt sau, hai trục']),
}


def draw(lang, t, num):
    title = iter(t['titles'])
    c = ';' if lang == 'vi' else ','

    # 1 the shaft
    s = Sheet(700, 470)
    s.rect(60, 20, 280, 440, SAND, INK, 2)
    s.line(200, 20, 200, 302, INK, 3)
    s.rect(80, 302, 240, 140, '#fff', INK, 2.5, 4)
    s.line(80, 302, 200, 282, INK, 2)
    s.line(320, 302, 200, 282, INK, 2)
    s.add(kit.person('alice', 120, 438, .72))
    s.add(kit.person('abel', 200, 438, .72))
    s.add(kit.person('oliver', 282, 438, .72))
    for k, (name, first, second) in enumerate(t['doors']):
        y = 226 - 98 * k
        s.line(340, y + 62, 670, y + 62, GREY, 2)
        s.rect(352, y - 20, 50, 82, '#fff', BLUE, 2.5, 3)
        s.dot(394, y + 24, BLUE, 3)
        s.text(422, y + 6, name, ORANGE, 'start', 22, True)
        s.text(422, y + 30, first, at='start', size=16)
        s.text(422, y + 50, second, at='start', size=16)
    s.arrow(40, 250, 40, 150, ORANGE, 3)
    s.save('01', lang, next(title))

    # 2 the two doublings
    s = Sheet(700, 420)
    for y, name in ((40, t['clock']), (230, t['whole'])):
        s.text(30, y - 14, name, at='start', bold=True)
    x = [60 + 70 * i for i in range(9)]
    for i in range(5):
        for y in (60, 250):
            s.cell(x[i] - 17, y - 17, 34, 34, i, fill=BLUE, opacity=.18)
        s.cell(x[i] - 17, 143, 34, 34, i, fill=BLUE, opacity=.18)
        s.arrow(x[i], 80, x[2 * i % 5], 140, BLUE, 2)
        s.arrow(x[i], 270, x[2 * i], 336, BLUE, 2)
    for i in range(9):
        s.cell(x[i] - 17, 339, 34, 34, i, fill=BLUE if i % 2 == 0 else '#fff', opacity=.18 if i % 2 == 0 else 1, colour=INK if i % 2 == 0 else ORANGE)
    s.text(x[1], 402, t['never'], ORANGE, bold=True)
    s.text(x[3], 402, t['never'], ORANGE, bold=True)
    s.text(x[5], 402, t['never'], ORANGE, bold=True)
    s.text(x[7], 402, t['never'], ORANGE, bold=True)
    s.save('02', lang, next(title))

    # 3 each third pair
    s = Sheet(700, 360)
    p = s.plane(350, 180, 38, (-4, 4), (-4, 4), numbers=False, names=('', ''))
    for v in product(range(-4, 5), repeat=2):
        hit = sum(v) % 3 == 0
        s.add(f'<circle cx="{p(*v)[0]}" cy="{p(*v)[1]}" r="{6 if hit else 3.5}" fill="{BLUE if hit else "#fff"}" stroke="{BLUE if hit else GREY}" stroke-width="1.5"/>')
    for v, dx, dy in (((1, 0), 12, 20), ((0, 1), 10, -10)):
        w = use(THIRD, v)
        assert sum(w) % 3 == 0
        s.arrow(*p(0, 0), *p(*w), ORANGE, 3)
        s.text(p(*w)[0] + dx, p(*w)[1] + dy, f'({w[0]}{c} {w[1]})', ORANGE, 'start', 15, True)
    s.save('03', lang, next(title))

    # 4 the barrel
    s = Sheet(700, 360)
    p = s.plane(90, 300, 420, (0, 1), (0, 1), unit_y=240, grid=False, numbers=False, names=('', ''))
    s.text(104, 34, t['litres'], at='start', size=15)
    s.text(p(.5, 0)[0], 346, t['minute'], size=15)
    for v in (0, .5, 1):
        s.text(p(v, 0)[0], 322, num(v) if v % 1 else int(v), GREY, size=15)
        s.text(80, p(0, v)[1] + 5, num(v) if v % 1 else int(v), GREY, 'end', 15)
    for n, colour, width in ((1, GREY, 2), (2, INK, 2), (4, BLUE, 2)):
        pts, left = [p(0, 1)], 1
        for k in range(n):
            pts.append(p((k + 1) / n, left))
            left *= 1 - 1 / n
            pts.append(p((k + 1) / n, left))
        if n == 1:
            for a, b in zip(pts, pts[1:], strict=False):
                s.line(*a, *b, colour, 2.5, '8 6')
        else:
            s.curve(pts, colour, width)
        assert abs(left - steps(n)) < 1e-12
    s.curve([p(i / 50, exp(-i / 50)) for i in range(51)], ORANGE, 3.5)
    for v, name, colour, dy in ((0, 0, GREY, -6), (.25, 1, INK, 8), (steps(4), 2, BLUE, 5), (exp(-1), 3, ORANGE, -2)):
        s.text(p(1, v)[0] + 14, p(1, v)[1] + dy, f"{t['beats'][name]}: {num(v, 2) if v else 0}", colour, 'start', 15, True)
    s.save('04', lang, next(title))

    # 5 the endless row
    s = Sheet(700, 400)
    names = ['x\u2081', 'x\u2082', 'x\u2083', 'x\u2084', 'x\u2085']
    x = [170 + 92 * i for i in range(5)]
    for y, head, after, step in ((60, t['right'], ['0'] + names[:4], 1), (260, t['left'], names[1:] + ['x\u2086'], -1)):
        s.text(20, y - 26, head, at='start', bold=True)
        for dy, word, row in ((0, t['before'], names), (90, t['after'], after)):
            s.text(20, y + dy + 6, word, at='start', size=15)
            for i in range(5):
                odd = (step == 1 and dy and i == 0) or (step == -1 and not dy and i == 0)
                s.ring(x[i], y + dy, 24, 24, ORANGE if odd else INK, 2.5 if odd else 1.5, None)
                s.text(x[i], y + dy + 6, row[i], ORANGE if odd else INK, size=17, bold=True)
            s.text(x[4] + 66, y + dy + 4, '. . .', GREY, size=22, bold=True)
        for i in range(5 if step == 1 else 6):
            a, b = x[0] + 92 * i, x[0] + 92 * (i + step)
            if step == 1 and i == 4:
                continue
            if step == -1 and i == 0:
                continue
            if step == -1 and i == 5:
                continue
            s.arrow(a + 16 * step, y + 24, b - 16 * step, y + 64, BLUE, 2)
    s.text(x[0] - 32, 127, t['zero'], ORANGE, 'end', 15, True)
    s.arrow(x[0] - 16, 286, x[0] - 52, 314, ORANGE, 2)
    s.text(x[0] - 58, 322, t['gone'].format('x\u2081'), ORANGE, 'end', 15, True)
    s.save('05', lang, next(title))

    # 6 the axes
    s = Sheet(700, 340)
    p = s.plane(350, 170, 64, (-3, 3), (-2, 2), numbers=False, names=('', ''))
    for v in product(range(-3, 4), range(-2, 3)):
        even = sum(v) % 2 == 0
        s.add(f'<circle cx="{p(*v)[0]}" cy="{p(*v)[1]}" r="{6 if even else 4}" fill="{BLUE if even else "#fff"}" stroke="{BLUE if even else GREY}" stroke-width="1.5"/>')
    for v, dy in (((1, 1), -12), ((1, -1), 24)):
        s.arrow(*p(0, 0), *p(*v), BLUE, 3)
        s.text(p(*v)[0] + 10, p(*v)[1] + dy, f'({v[0]}{c} {v[1]})'.replace('-', '\u2212'), BLUE, 'start', 15, True)
    s.line(*p(.5, .5), *p(1, 0), ORANGE, 2, '5 4')
    s.line(*p(.5, -.5), *p(1, 0), ORANGE, 2, '5 4')
    for v in ((.5, .5), (.5, -.5)):
        s.dot(*p(*v), ORANGE, 4.5)
    s.ring(*p(1, 0), 9, 9, ORANGE, 2.5, None)
    s.text(p(1, 0)[0] + 14, p(1, 0)[1] - 10, f'(1{c} 0)', ORANGE, 'start', 15, True)
    s.text(p(.4, .5)[0] - 6, p(0, .72)[1], '\u00bd', ORANGE, 'end', 17, True)
    s.text(p(.4, .5)[0] - 6, p(0, -.86)[1], '\u00bd', ORANGE, 'end', 17, True)
    s.save('06', lang, next(title))

    s = Sheet(700, 218)
    s.road(t['road'])
    s.save('07', lang, next(title))


both(draw, TEXT)
