"""The seven pictures of A2 1.2: the store, the dials of Number Eight, the faulty shelf, a sum that falls off, the plane over five hours."""
from math import cos, radians, sin

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ONES, beat, line, plus, times, value

FORSOLK = ('boris', dict(coat='#5d6b52', hair='#4a4038'))
SUM = plus(ONES, beat(ONES))
TEXT = {
    'en': dict(
        lists='lists', recipes='recipes', dials='dials', rules='Good for all three', axes=('first number', 'second number'), ones='at the start', beat='one beat later', sum='the sum', dial='dial', asked='asked', one='1 times', two='2 times', usual='usual numbers', hours='five hours',
        proof=('one proof', 'with the 8 rules only'), shelves=['lists', 'recipes', 'settings', 'sounds'], new='shelves not yet built', degree='falls off the board',
        road=[('Two orders', 'together, and so often'), ('Eight rules', 'one card for all'), ('Test each rule', '1v = v caught one'),
              ('Stay on the shelf', 'sums and multiples'), ('Name the numbers', 'over which field?'), ('One proof', 'for all shelves')],
        titles=['Three shelves with slips, recipes and dials run into the dark. One card with eight lines hangs on one nail. Forsolk sits at the threshold, Oliver holds a recipe up to the lamp',
                'Three rows of eight dials: all 1, then 1, 1, 0, 0, -1, 1, -1, 0, and the sum 2, 2, 1, 1, 0, 2, 0, 1',
                'A plane with the point (3, 2), and the two answers of the device, (3, 0) and (6, 0), on the first axis',
                'Two parabolas and a straight line, which is the sum of the two at each x',
                'On the left 25 points with the five multiples (0, 0), (1, 2), (2, 4), (3, 1) and (4, 3). On the right the points (0, 0), (1, 2), (2, 4) and (3, 6) on a line',
                'One box with a proof, and arrows from it to the shelves with lists, recipes, settings and sounds, and to shelves that nobody has built yet',
                'Six steps: two orders, eight rules, test each rule, stay on the shelf, name the numbers, one proof']),
    'vi': dict(
        lists='bộ số', recipes='công thức', dials='mặt số', rules='Dùng cho cả ba kệ', axes=('số thứ nhất', 'số thứ hai'), ones='lúc đầu', beat='sau một nhịp', sum='tổng', dial='mặt', asked='bảo máy', one='nhân 1', two='nhân 2', usual='số thông thường', hours='năm giờ',
        proof=('một chứng minh', 'chỉ dùng 8 điều luật'), shelves=['bộ số', 'công thức', 'trạng thái', 'âm thanh'], new='những kệ chưa ai đóng', degree='rơi khỏi tấm ván',
        road=[('Hai kiểu đặt', 'gộp lại, gấp lên'), ('Tám điều luật', 'một thẻ cho mọi kệ'), ('Thử từng điều', '1v = v bắt được lỗi'),
              ('Không rơi khỏi kệ', 'cả tổng lẫn bội'), ('Dùng những số nào', 'trên trường nào?'), ('Một chứng minh', 'cho mọi chiếc kệ')],
        titles=['Ba dãy kệ xếp phiếu, công thức và mặt số chạy vào bóng tối. Một tấm thẻ tám dòng treo trên một cây đinh. Ông Forsolk ngồi ở ngưỡng cửa, Oliver giơ một công thức lên đèn',
                'Ba dòng, mỗi dòng tám mặt số: toàn số 1, rồi 1, 1, 0, 0, -1, 1, -1, 0, và tổng 2, 2, 1, 1, 0, 2, 0, 1',
                'Mặt phẳng có điểm (3, 2), và hai câu trả lời của máy, (3, 0) và (6, 0), nằm trên trục thứ nhất',
                'Hai parabol và một đường thẳng, là tổng của hai parabol tại mỗi x',
                'Bên trái là 25 điểm với năm bội (0, 0), (1, 2), (2, 4), (3, 1) và (4, 3). Bên phải là các điểm (0, 0), (1, 2), (2, 4) và (3, 6) trên một đường thẳng',
                'Một khung ghi chứng minh, có mũi tên tới các kệ bộ số, công thức, trạng thái, âm thanh và tới những kệ chưa ai đóng',
                'Sáu bước: hai kiểu đặt, tám điều luật, thử từng điều, không rơi khỏi kệ, dùng những số nào, một chứng minh']),
}


def store(t, num):
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#2f3040')
    s.path('M350 20L70 290H630Z', fill='#fdf6de')
    s.rect(0, 290, 700, 30, '#4a4438')
    s.path('M330 22L342 8H358L370 22Z', fill='#d8d2c2')
    # three shelves that run into the dark
    goods = ((t['lists'], ('(1, 2)', '(3, 1)', '(4, 3)')), (t['recipes'], ('', '', '3 + x²')), (t['dials'], None))
    for i, (name, slips) in enumerate(goods):
        x = 14 + i * 203
        s.rect(x, 206, 190, 9, '#8a6a45', INK, 1.5)
        s.rect(x, 262, 190, 9, '#8a6a45', INK, 1.5)
        for k in range(3):
            u = x + 6 + k * 61 - (24 if k == 2 and i == 1 else 0)
            if slips and not slips[k]:
                continue
            if slips:
                s.rect(u, 176, 56, 29, SAND, INK, 1.2, 3)
                s.text(u + 28, 196, slips[k], size=14)
            else:
                s.ring(u + 28, 190, 15, colour=INK, width=2, dash='')
                s.rect(u + 14, 176, 28, 28, SAND, r=14, opacity=.9)
                s.arrow(u + 28, 190, u + 28 + 11 * sin(.7 * k - .7), 190 - 11 * cos(.7 * k - .7), BLUE, 2.5, head=6)
        u = x + 45 - (20 if i == 0 else 0)
        s.rect(u, 222, 100, 26, '#fff', r=3)
        s.text(u + 50, 241, name, bold=True)
    s.dot(350, 74, GREY, 4)
    s.poly([(350, 74), (296, 92), (404, 92)], stroke=GREY, width=1.5, closed=True)
    s.rect(274, 92, 152, 70, '#fff', INK, 1.5, 3)
    s.text(350, 111, t['rules'], size=14, bold=True)
    for k in range(8):
        s.line(286 + 70 * (k // 4), 121 + 10 * (k % 4), 342 + 70 * (k // 4), 121 + 10 * (k % 4), '#b9b3a6', 2)
    s.add(person('oliver', 232, 304, .82, 1, 66), person('alice', 188, 306, .82, 1), person('abel', 409, 304, .8, -1), cat(560, 308, .5, INK, -1))
    s.rect(238, 154, 56, 29, '#fff', INK, 1.2, 3)
    s.text(266, 174, '2 + 3x', size=14)
    s.rect(626, 262, 60, 7, '#6b4a2c', INK, 1.5, 2)
    for x in (632, 680):
        s.line(x, 269, x, 290, '#6b4a2c', 5)
    s.add(person(FORSOLK, 656, 286, .9, -1))
    return s


def dial(s, x, y, v, label, colour=BLUE):
    """A dial from -2 to 2 with its hand, and its number below."""
    s.arc(x, y, 24, -10, 190, INK, 2)
    for k in range(-2, 3):
        a = radians(90 - 45 * k)
        s.line(x + 19 * cos(a), y - 19 * sin(a), x + 24 * cos(a), y - 24 * sin(a), INK, 1.5)
    a = radians(90 - 45 * v)
    s.arrow(x, y, x + 17 * cos(a), y - 17 * sin(a), colour, 3, head=7)
    s.text(x, y + 22, label, colour, bold=True)


def eight(t, num):
    s = Sheet(700, 300)
    for r, (name, v, colour) in enumerate(((t['ones'], ONES, BLUE), (t['beat'], beat(ONES), BLUE), (t['sum'], SUM, ORANGE))):
        y = 62 + r * 88
        s.text(12, y + 2, name, at='start', size=15, bold=r == 2)
        for k, a in enumerate(v):
            dial(s, 164 + k * 70, y, a, num(a), colour)
    for k in range(8):
        s.text(164 + k * 70, 20, k + 1, GREY, size=14)
    s.text(12, 20, t['dial'], GREY, at='start', size=14)
    s.line(12, 206, 688, 206, '#b9b3a6', 1.5)
    return s


def faulty(t, num):
    s = Sheet(700, 230)
    p = s.plane(130, 184, 62, (0, 7), (0, 2), names=t['axes'])
    s.arrow(*p(3, 1.86), *p(3, .14), GREY, 2, '6 5')
    s.arrow(*p(3.1, 1.92), *p(5.9, .13), GREY, 2, '6 5')
    s.dot(*p(3, 2), BLUE, 8)
    s.text(p(3, 2)[0] - 14, p(3, 2)[1] - 8, '(3, 2)', BLUE, at='end', bold=True)
    s.dot(*p(3, 0), ORANGE, 8)
    s.dot(*p(6, 0), ORANGE, 8)
    s.text(p(3, 0)[0] - 10, p(0, 1)[1] + 6, f"{t['one']}: (3, 0)", at='end')
    s.text(p(4.8, 0)[0] + 10, p(0, 1)[1] - 2, f"{t['two']}: (6, 0)", at='start')
    return s


def falls(t, num):
    s = Sheet(700, 330)
    p = s.plane(210, 208, 62, (-2, 2), (-1, 2), unit_y=56, names=('x', ''), numbers=False)
    xs = [k / 20 - 2 for k in range(81)]
    cut = lambda f: [p(x, value(f, x)) for x in xs if -1.8 <= value(f, x) <= 2.7]  # noqa: E731
    a, b = (0, 1, 1), (1, 0, -1)
    s.curve(cut(a), BLUE)
    s.curve(cut(b), GREY)
    s.curve(cut(plus(a, b)), ORANGE, 4)
    for k in (-2, -1, 1, 2):      # the numbers stand in front of the curves
        for x, y, side in ((p(k, 0)[0], 228, 'middle'), (200, p(0, k)[1] + 5, 'end')):
            if k > -2 or side == 'middle':
                s.add(f'<text x="{x:.0f}" y="{y:.0f}" fill="{GREY}" text-anchor="{side}" font-size="14" stroke="#fff" stroke-width="5" paint-order="stroke">{num(k)}</text>')
    for k, (name, colour, y) in enumerate((('x + x²', BLUE, 96), ('1 − x²', GREY, 140), ('1 + x', ORANGE, 208))):
        s.line(430, y - 5, 470, y - 5, colour, 4 if k == 2 else 2.5)
        s.text(486, y, name, colour, at='start', size=18, bold=True)
    s.text(410, 140, '+', at='middle', size=20)
    s.line(400, 166, 600, 166, INK, 1.5)
    s.text(486, 236, t['degree'], at='start', size=15)
    return s


def planes(t, num):
    s = Sheet(700, 330)
    p = s.plane(60, 270, 46, (0, 4), (0, 4), grid=False)
    for x in range(5):
        for y in range(5):
            s.dot(*p(x, y), '#cfc9bb', 5)
    for k, v in enumerate(line((1, 2))):
        s.dot(*p(*v), ORANGE, 13, str(k))
    s.text(p(2, 0)[0], 318, t['hours'], bold=True)
    q = s.plane(430, 270, 34, (0, 6), (0, 6))
    s.line(*q(0, 0), *q(3.2, 6.4), ORANGE, 2)
    for k in range(4):
        s.dot(*q(*times(k, (1, 2))), ORANGE, 13, str(k))
    s.ring(*q(3, 1), 9, colour=BLUE, width=2.5, dash='')
    s.text(q(3, 1)[0] + 16, q(3, 1)[1] + 5, '(3, 1)', BLUE, at='start', bold=True)
    s.text(q(3, 0)[0], 318, t['usual'], bold=True)
    return s


def proof(t, num):
    s = Sheet(700, 230)
    s.rect(20, 66, 220, 96, SAND, INK, 2, 9)
    s.text(130, 98, t['proof'][0], bold=True, size=18)
    s.text(130, 122, t['proof'][1], size=14)
    s.text(130, 148, '0v = 0v + 0v', BLUE)
    for k, name in enumerate(t['shelves'] + [t['new']]):
        y, last = 14 + k * 42, k == 4
        s.arrow(246, 114, 414, y + 17, GREY if last else BLUE, 2, '6 5' if last else '')
        s.rect(420, y, 250, 34, '#fff' if last else BLUE, GREY if last else None, 1.5, 6, 1 if last else .14)
        s.text(545, y + 23, name, GREY if last else INK, bold=not last)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((store, eight, faulty, falls, planes, proof, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
