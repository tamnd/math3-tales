"""The seven pictures of A1 14.5, drawn from the numbers of the tale."""

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import FIVE, LEAVES, W1, A, B, centred, kept, losses, mean, roll, slope, unit

LEAF = '#4f8a4c'
TEXT = {
    'en': dict(
        lamp='lamp', spain='Spain', zealand='New Zealand', wall='the wall', same='one point for both', leaf4='leaf 4', shadow='shadow', middle='middle of the cloud', long='from the middle to the leaf', keep='along the line: kept', lose='across: lost', square='the square is',
        kept='kept', lost='lost', whole='always 40', pairs=['sepal length and sepal width', 'sepal length and petal length', 'petal length and petal width', 'two principal directions'], loss='lost squares',
        principal='principal line', regression='regression line', across='at a right angle', up='straight up and down', width='width', length='length', air='1 cm through the air', paper='16.5 cm along the paper',
        road=[('Centre', 'average at the origin'), ('Directions', 'the first k of them'), ('Project', 'go across to the sheet'), ('Draw', 'scores are the map'), ('Go back', 'average plus k layers'), ('Say what is lost', 'the sum of the others')],
        titles=['A lamp shines through a ball. Spain at the front and New Zealand at the back fall on one point of the wall', 'A right-angled triangle: the squares are 10 from the middle to the leaf, 8 along the line and 2 across',
                'Bars for lines at 0, 45, 90 and 135 degrees. Kept and lost are 20 and 20, 36 and 4, 20 and 20, 4 and 36', 'The lost squares of four maps with two axes: 21.47, 3.73, 2.24 and 0.055',
                'The principal line with short ways at a right angle, and the regression line with ways straight up and down', 'A rolled sheet seen from its end, with two marks on neighbouring turns', 'Six steps: centre, directions, project, draw, go back, say what is lost']),
    'vi': dict(
        lamp='đèn', spain='Tây Ban Nha', zealand='New Zealand', wall='bức tường', same='cả hai chung một điểm', leaf4='lá 4', shadow='bóng', middle='tâm đám mây', long='từ tâm đến chiếc lá', keep='dọc đường thẳng: giữ được', lose='đi ngang: mất đi', square='bình phương bằng',
        kept='giữ được', lost='mất đi', whole='luôn là 40', pairs=['Đài: dài và Đài: rộng', 'Đài: dài và Cánh: dài', 'Cánh: dài và Cánh: rộng', 'hai phương chính'], loss='tổng bình phương bị mất',
        principal='đường theo phương chính', regression='đường hồi quy', across='đo vuông góc', up='đo thẳng đứng', width='rộng', length='dài', air='1 cm nếu bay thẳng', paper='16,5 cm nếu bò theo giấy',
        road=[('Định tâm', 'trung bình về gốc'), ('Tìm hướng', 'lấy k hướng đầu tiên'), ('Chiếu', 'đi vuông góc tới tờ giấy'), ('Vẽ', 'tọa độ là bản đồ'), ('Đi ngược về', 'trung bình cộng k lớp'), ('Ghi phần đã mất', 'tổng của các hướng còn lại')],
        titles=['Ngọn đèn chiếu qua quả bóng. Tây Ban Nha ở phía trước và New Zealand ở phía sau rơi vào cùng một điểm trên tường', 'Một tam giác vuông: các bình phương là 10 từ tâm đến lá, 8 dọc đường thẳng và 2 theo chiều ngang',
                'Các thanh ứng với đường thẳng ở 0, 45, 90 và 135 độ. Giữ được và mất đi là 20 và 20, 36 và 4, 20 và 20, 4 và 36', 'Tổng bình phương bị mất của bốn tấm bản đồ hai trục: 21,47; 3,73; 2,24 và 0,055',
                'Đường theo phương chính với các đoạn vuông góc, và đường hồi quy với các đoạn thẳng đứng', 'Một cuộn giấy nhìn từ đầu cuộn, có hai dấu trên hai vòng kề nhau', 'Sáu bước: định tâm, tìm hướng, chiếu, vẽ, đi ngược về, ghi phần đã mất']),
}


def globe(t, num):
    s, y = Sheet(700, 310), 150
    s.line(20, 296, 640, 296, GREY, 1.5)
    s.line(60, 296, 60, 176, INK, 4)
    s.poly([(36, 178), (84, 178), (72, 122), (48, 122)], SAND, INK, 2)
    s.text(60, 108, t['lamp'], size=15)
    s.add(person('alice', 196, 296, 1.35, 1, 38))
    s.dot(350, y, BLUE, 92)
    s.add(f'<circle cx="350" cy="{y}" r="92" fill="#fff" opacity=".55"/>')
    for r in (34, 68):
        s.ring(350, y, r, 92, BLUE, 1.3, '')
    s.line(258, y, 442, y, BLUE, 1.3)
    s.ring(350, y, 92, 92, INK, 2, '')
    s.line(86, y, 634, y, ORANGE, 2, '7 5')
    s.dot(258, y, ORANGE, 8)
    s.dot(442, y, '#fff', 8)
    s.ring(442, y, 8, 8, ORANGE, 3, '')
    s.text(246, y - 18, t['spain'], at='end', bold=True, size=15)
    s.text(454, y - 18, t['zealand'], at='start', bold=True, size=15)
    s.line(640, 20, 640, 296, INK, 7)
    s.dot(636, y, ORANGE, 8)
    s.text(624, y + 34, t['same'], ORANGE, at='end', bold=True, size=15)
    s.text(628, 36, t['wall'], at='end', size=15)
    return s


def triangle(t, num):
    s = Sheet(700, 330)
    p = Plane(96, 270, 74)
    s.line(*p(-.6, -.6), *p(3.2, 3.2), INK, 2)
    s.line(*p(0, 0), *p(1, 3), LEAF, 4)
    s.line(*p(0, 0), *p(2, 2), ORANGE, 5)
    s.line(*p(1, 3), *p(2, 2), BLUE, 4)
    a, b = p(2, 2)
    s.poly([(a - 11, b + 11), (a - 22, b), (a - 11, b - 11)], stroke=INK, width=1.5, closed=False)
    for q, colour in (((0, 0), INK), ((2, 2), ORANGE), ((1, 3), LEAF)):
        s.dot(*p(*q), colour, 7)
    s.text(p(1, 3)[0] - 14, p(1, 3)[1] + 2, t['leaf4'], at='end', bold=True)
    s.text(p(2, 2)[0] + 14, p(2, 2)[1] + 18, t['shadow'], at='start', bold=True)
    s.text(p(0, 0)[0] + 16, p(0, 0)[1] + 18, t['middle'], at='start', size=15)
    for i, (word, v, colour) in enumerate(((t['long'], 10, LEAF), (t['keep'], 8, ORANGE), (t['lose'], 2, BLUE))):
        y = 78 + 66 * i
        s.line(400, y - 5, 432, y - 5, colour, 5)
        s.text(444, y, word, at='start', bold=True)
        s.text(444, y + 23, f"{t['square']} {num(v)}", at='start')
    return s


def shares(t, num):
    s = Sheet(700, 330)
    for i, a in enumerate((0, 45, 90, 135)):
        y, w = 26 + 60 * i, unit(a)
        s.ring(60, y + 20, 24, 24, GREY, 1, '')
        s.line(60 - 24 * w[0], y + 20 + 24 * w[1], 60 + 24 * w[0], y + 20 - 24 * w[1], INK, 3)
        s.text(136, y + 26, f'{a}°', at='end')
        k = sum(kept(LEAVES, w))
        s.rect(160, y, k * 12, 40, ORANGE, '#fff', opacity=.5)
        s.rect(160 + k * 12, y, (40 - k) * 12, 40, BLUE, '#fff', opacity=.45)
        s.text(160 + k * 6, y + 26, num(round(k, 9)), bold=True)
        s.text(160 + k * 12 + (40 - k) * 6, y + 26, num(round(40 - k, 9)), bold=True)
    s.size(160, 268, 640, 268)
    s.text(400, 290, t['whole'], size=15)
    for x, colour, word in ((250, ORANGE, t['kept']), (410, BLUE, t['lost'])):
        s.rect(x, 302, 20, 16, colour, opacity=.5)
        s.text(x + 28, 315, word, at='start', size=15)
    return s


def pairs(t, num):
    s = Sheet(700, 230)
    c = [sum(r[j] ** 2 for r in centred(FIVE)) for j in range(4)]
    v = [c[2] + c[3], c[1] + c[3], c[0] + c[1], losses(FIVE)[2]]
    s.text(260, 28, t['loss'], at='start', size=15, colour=GREY)
    for i, (name, a) in enumerate(zip(t['pairs'], v, strict=True)):
        y = 42 + 44 * i
        s.text(246, y + 21, name, at='end', size=15, bold=i == 3)
        s.rect(260, y, max(2, a * 17), 30, ORANGE if i == 3 else GREY, opacity=1 if i == 3 else .45)
        s.text(270 + a * 17, y + 21, num(a, 3 if i == 3 else 2), at='start', bold=i == 3)
    s.line(260, 36, 260, 212, INK, 1.5)
    return s


def lines(t, num):
    s = Sheet(700, 360)
    a, b = slope(LEAVES)
    for k, (x0, name, sub, m, c) in enumerate(((60, t['principal'], t['across'], 1, 1), (410, t['regression'], t['up'], a, b))):
        p = Plane(x0, 320, 29)
        s.text(x0 + 116, 26, name, ORANGE if k == 0 else BLUE, bold=True)
        s.text(x0 + 116, 48, sub, size=15)
        s.arrow(*p(0, 0), *p(8.6, 0), GREY, 1.5, head=8)
        s.arrow(*p(0, 0), *p(0, 8.9), GREY, 1.5, head=8)
        s.text(p(8.6, 0)[0], 340, t['width'], at='end', size=14, colour=GREY)
        s.text(x0 - 8, p(0, 8.9)[1] + 12, t['length'], at='end', size=14, colour=GREY)
        s.line(*p(0, c), *p(7.6, m * 7.6 + c), ORANGE if k == 0 else BLUE, 3)
        for x, y in LEAVES:
            f = (x + m * (y - c)) / (1 + m * m) if k == 0 else x
            s.line(*p(x, y), *p(f, m * f + c), INK, 2.5)
            s.dot(*p(x, y), LEAF, 6)
        s.dot(*p(*mean(LEAVES)), INK, 3)
    return s


def paper(t, num):
    s, k = Sheet(700, 330), 38
    at = lambda a: (170 + k * roll(a)[0], 165 - k * roll(a)[1])
    turns = lambda a, b: [at(a + (b - a) * i / 300) for i in range(301)]
    s.curve(turns(0, 3), '#b9a98c', 4)
    s.curve(turns(A, B), ORANGE, 5)
    (x1, y1), (x2, y2) = at(A), at(B)
    s.line(x1, y1, x2, y2, BLUE, 4)
    for x, y in ((x1, y1), (x2, y2)):
        s.dot(x, y, INK, 7)
    s.line(x2 + 6, (y1 + y2) / 2 - 2, 380, 92, GREY, 1.2)
    s.text(390, 97, t['air'], BLUE, at='start', bold=True)
    ex, ey = at(B - .27)
    s.line(ex + 6, ey + 6, 380, 262, GREY, 1.2)
    s.text(390, 268, t['paper'], ORANGE, at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((globe, triangle, shares, pairs, lines, paper, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
