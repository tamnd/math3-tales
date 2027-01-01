"""The six pictures of A2 5.5: two shares of a push, and three curtains for Number Eight."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LEFT, ONES, PUSH, SHARE2, SHARE3, SIX, TWELVE, shares

THIRD = '#5b8c5a'

TEXT = {
    'en': dict(
        x='dial 1', y='dial 2', two='room of x − 2: times 2', three='room of x − 3: times 3', only='the room of both', push='push', left='what x − 2 leaves', out='left out', hums='hums',
        rows=['push', 'after 6 beats', 'after 12 beats'], parts=['push − 12 beats', '½ (12 beats − 6 beats)', '½ (12 beats + 6 beats)'], dial='dial', stair='power 3: three beats', alone='one beat', width='width: 4 dials',
        road=[('Recipe in parts', 'no common piece'), ('A mixture gives 1', 'the line on the cuff'), ('Shares of a push', 'each is a recipe'), ('Rooms', 'one for each part')],
        titles=['A plane with the lines of (1, 1) and (2, 1). The push (5, 3) is the sum of (1, 1) and (4, 2)',
                'A plane with the line of dial 1. Three pushes are sent by x − 2 to points of this line',
                'Three rows with eight dials. With x³ left out the dials 1 to 4 hum, with x² + 1 left out the dials 5 and 6, and with x² + x + 1 left out dial 7',
                'Six rows with eight dials: the push, the readings after 6 and 12 beats, and the three shares',
                'Four boxes: recipe in parts, a mixture gives 1, shares of a push, rooms',
                'The draughtswoman before a wall with eight dials and three curtains']),
    'vi': dict(
        x='mặt số 1', y='mặt số 2', two='phòng của x − 2: nhân 2', three='phòng của x − 3: nhân 3', only='phòng của cả hai', push='cú đẩy', left='phần x − 2 để sót', out='để ngoài', hums='còn kêu',
        rows=['cú đẩy', 'sau 6 nhịp', 'sau 12 nhịp'], parts=['cú đẩy − 12 nhịp', '½ (12 nhịp − 6 nhịp)', '½ (12 nhịp + 6 nhịp)'], dial='mặt số', stair='số mũ 3: ba nhịp', alone='một nhịp', width='bề rộng: 4 mặt số',
        road=[('Cắt công thức', 'không mảnh nào chung'), ('Tổ hợp cho số 1', 'dòng chữ trên tay áo'), ('Các phần', 'mỗi phần một công thức'), ('Các phòng', 'mỗi khối một phòng')],
        titles=['Mặt phẳng có hai đường thẳng của (1, 1) và (2, 1). Cú đẩy (5, 3) là tổng của (1, 1) và (4, 2)',
                'Mặt phẳng có đường thẳng của mặt số 1. Ba cú đẩy bị x − 2 đưa về các điểm trên đường thẳng ấy',
                'Ba hàng, mỗi hàng tám mặt số. Để x³ ở ngoài thì mặt số 1 đến 4 còn kêu, để x² + 1 ở ngoài thì mặt số 5 và 6, để x² + x + 1 ở ngoài thì mặt số 7',
                'Sáu hàng, mỗi hàng tám mặt số: cú đẩy, số đọc sau 6 và 12 nhịp, và ba phần',
                'Bốn ô: cắt công thức, tổ hợp cho số 1, các phần, các phòng',
                'Bà họa viên đứng trước bức tường có tám mặt số và ba tấm rèm']),
}
ROOM = [BLUE] * 4 + [ORANGE] * 2 + [THIRD] * 2


def two_shares(t, num):
    s = Sheet(700, 425)
    p = s.plane(90, 375, 78, xs=(0, 6), ys=(0, 4), step=1, names=(t['x'], t['y']))
    s.line(*p(0, 0), *p(3.9, 3.9), BLUE, 1.5, '7 6')
    s.line(*p(0, 0), *p(6.3, 3.15), ORANGE, 1.5, '7 6')
    s.text(p(3.3, 3.9)[0] + 20, p(3.3, 3.9)[1] + 2, t['two'], BLUE, at='end', size=16, bold=True)
    s.text(p(4.6, 1.75)[0], p(4.6, 1.75)[1] + 4, t['three'], ORANGE, at='start', size=16, bold=True)
    s.line(*p(*SHARE2), *p(*PUSH), GREY, 2, '6 5')
    s.line(*p(*SHARE3), *p(*PUSH), GREY, 2, '6 5')
    s.arrow(*p(0, 0), *p(*SHARE2), BLUE, 4)
    s.arrow(*p(0, 0), *p(*SHARE3), ORANGE, 4)
    s.arrow(*p(0, 0), *p(*PUSH), INK, 3)
    s.text(p(*SHARE2)[0] - 8, p(*SHARE2)[1] - 12, '(1, 1)', BLUE, at='end', size=16, bold=True)
    s.text(p(*SHARE3)[0] - 2, p(*SHARE3)[1] + 26, '(4, 2)', ORANGE, size=16, bold=True)
    s.text(p(*PUSH)[0] + 10, p(*PUSH)[1] - 8, '(5, 3)', at='start', size=17, bold=True)
    return s


def one_line(t, num):
    s = Sheet(700, 360)
    p = s.plane(170, 290, 70, xs=(-1, 5), ys=(0, 3), step=1, names=(t['x'], t['y']))
    s.line(*p(-1.2, 0), *p(5, 0), ORANGE, 4)
    s.text(p(2.6, 0)[0], p(2.6, 0)[1] + 52, t['only'], ORANGE, size=16, bold=True)
    for a, b in ((1, 3), (2, 2), (4, 1)):
        s.dot(*p(a, b), BLUE, 6)
        s.text(p(a, b)[0] + 10, p(a, b)[1] - 8, f'({a}, {b})', BLUE, at='start', size=15)
        x1, y1 = p(a, b)
        x2, y2 = p(b, 0)
        s.arrow(x1 + .08 * (x2 - x1), y1 + .08 * (y2 - y1), x2, y2 - 3, GREY, 2)
    s.text(660, 30, t['left'] + ': (a, b) → (b, 0)', at='end', size=15)
    return s


def strip(s, x, y, values, num, w=52, h=40, shade=None):
    for i, v in enumerate(values):
        gap = 10 * ((i >= 4) + (i >= 6))
        s.cell(x + gap + (w + 4) * i, y, w, h, num(float(v)), ROOM[i], .45 if v else .08, bold=bool(v))


def numbers(s, x, y, w=52):
    for i in range(8):
        s.text(x + 10 * ((i >= 4) + (i >= 6)) + (w + 4) * i + w / 2, y, str(i + 1), '#666', size=14)


def left_out(t, num):
    s = Sheet(700, 250)
    s.text(90, 30, t['out'], size=16, bold=True)
    s.text(192, 30, t['dial'], '#666', at='end', size=14)
    numbers(s, 200, 30)
    for k, (name, word) in enumerate((('stair', 'x³'), ('turn', 'x² + 1'), ('third', 'x² + x + 1'))):
        y = 48 + 64 * k
        s.text(90, y + 27, word, size=18, bold=True)
        strip(s, 200, y, LEFT[name], num)
    return s


def readings(t, num):
    s = Sheet(700, 370)
    s.text(192, 24, t['dial'], '#666', at='end', size=14)
    numbers(s, 200, 24)
    for k, (word, row) in enumerate(list(zip(t['rows'], (ONES, SIX, TWELVE), strict=True)) + list(zip(t['parts'], shares(ONES), strict=True))):
        y = 36 + 52 * k + (18 if k > 2 else 0)
        s.text(188, y + 26, word, at='end', size=15, bold=k > 2)
        strip(s, 200, y, row, num)
    s.line(20, 200, 680, 200, PALE, 2)
    return s


def way(t, num):
    s = Sheet(700, 250)
    s.road(t['road'], each=2, w=235)
    return s


def curtains(t, num):
    s = Sheet(700, 300)
    s.line(20, 284, 680, 284, GREY, 1.5)
    s.rect(150, 60, 530, 200, SAND, INK, 2, 8)
    s.line(160, 76, 670, 76, '#7a5a3a', 6)
    for i in range(8):
        x = 190 + 60 * i + 10 * ((i >= 4) + (i >= 6)) - 6
        s.ring(x, 224, 20, colour=INK, width=2, dash='')
        s.text(x, 230, str(i + 1), size=16, bold=True)
    for a, n, colour in ((154, 4, BLUE), (404, 2, ORANGE), (534, 2, THIRD)):
        w = 60 * n
        s.rect(a + 4, 78, w, 112, colour, None, 1, 3, .55)
        for k in range(1, 2 * n):
            s.line(a + 4 + 30 * k, 84, a + 4 + 30 * k, 184, '#ffffff', 1.5)
    s.add(kit.person(('clara', dict(coat='#446', hair='#222')), 80, 284, 1.15, 1, 15))
    return s


def draw(lang, t, num):
    order = ((curtains, 5), (two_shares, 0), (one_line, 1), (left_out, 2), (readings, 3), (way, 4))
    for i, (picture, title) in enumerate(order):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][title])


if __name__ == '__main__':
    both(draw, TEXT)
