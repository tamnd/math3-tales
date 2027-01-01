"""The seven pictures of A2 3.5: a belt that runs back below, a gauge that goes home, and the same number found from two sides."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BLIND, HILL, MISSED, PLATE, area, read, run, slope, turned, value

GREEN = '#398d76'
BRASS = '#a9873a'
READER = ('officer', dict(coat='#4a5560', hair='#777777'))
TEXT = {
    'en': dict(
        entrance='entrance', exit='exit', handles='handles x, y', pointers='pointers p, q, r', gauge='gauge p − r',
        pushes='pushes', places='places of the pointers', number='number', machine='machine T', after='first T, then ψ: the gauge y',
        plate='plate of T', back='plate of T′', right='right handle', q='pointer q',
        forward='the push', home='the gauge', one='T', two='S',
        left='(1, 0, 1)', up='(1, 2, 0)', reached='reached by pushes', missed='(0, 0, 1): the gauge shows −2',
        road='height h = t² + 3t', slope='steepness 2t + 3', area='area 4', climb='climbs by 4',
        way=[('Exit gauge', 'p − r is y'), ('Back is not undo', '(1, 1) and (3, 1) give 1'), ('Rows as columns', 'A is 3 by 2, Aᵀ is 2 by 3'),
             ('Two machines', 's − t, p + r, 2x + y'), ('Home as nothing', '2p − q − 2r becomes 0'), ('A thousand handles', 'one row of 1,000 numbers')],
        titles=['A long belt on two drums between entrance and exit, with a cap on the lower side that travels back to the entrance',
                'Pushes go by T to the places of the pointers and by psi to a number. A curved arrow goes from the pushes to the number at once',
                'The plate of T with rows 1 1, 0 2, 1 0 and the plate of its dual with rows 1 0 1, 1 2 0. The number 2 is marked in both',
                'Three rows of names joined by arrows: x, y through T to p, q, r and through S to s, t. Below, s − t comes home as p + r and as 2x + y',
                'A plane through the origin in the space of p, q and r, and the point (0, 0, 1) outside it',
                'Left the curve t² + 3t from 0 to 4, right the line 2t + 3 from 3 to 5 with the area 4 under it',
                'Six steps with an example each: exit gauge, back is not undo, rows as columns, two machines, home as nothing, a thousand handles']),
    'vi': dict(
        entrance='lối vào', exit='lối ra', handles='tay gạt x, y', pointers='ba kim p, q, r', gauge='đồng hồ p − r',
        pushes='cú đẩy', places='vị trí ba kim', number='con số', machine='máy T', after='T trước, ψ sau: đồng hồ y',
        plate='tấm biển của T', back='tấm biển của T′', right='tay gạt phải', q='kim q',
        forward='cú đẩy', home='đồng hồ', one='T', two='S',
        left='(1; 0; 1)', up='(1; 2; 0)', reached='cú đẩy với tới', missed='(0; 0; 1): đồng hồ chỉ −2',
        road='độ cao h = t² + 3t', slope='độ dốc 2t + 3', area='diện tích 4', climb='lên thêm 4',
        way=[('Đồng hồ ở lối ra', 'p − r chính là y'), ('Không hoàn lại', '(1; 1) và (3; 1) cùng ra 1'), ('Hàng thành cột', 'A cỡ 3 × 2, Aᵀ cỡ 2 × 3'),
             ('Hai cỗ máy', 's − t, p + r, 2x + y'), ('Về tay không', '2p − q − 2r thành 0'), ('Nghìn tay gạt', 'một hàng 1.000 số')],
        titles=['Dây đai dài vòng qua hai cái trống giữa lối vào và lối ra, trên tầng dưới có chiếc mũ đang chạy về lối vào',
                'Cú đẩy đi qua T tới vị trí ba kim rồi qua psi tới một con số. Một mũi tên cong đi thẳng từ cú đẩy tới con số',
                'Tấm biển của T có các hàng 1 1, 0 2, 1 0 và tấm biển của ánh xạ đối ngẫu có các hàng 1 0 1, 1 2 0. Số 2 được tô ở cả hai',
                'Các tên nối bằng mũi tên: x, y qua T tới p, q, r rồi qua S tới s, t. Bên dưới, s − t về nhà thành p + r rồi thành 2x + y',
                'Một mặt phẳng qua gốc trong không gian của p, q, r và điểm (0; 0; 1) nằm ngoài',
                'Bên trái là đường cong t² + 3t từ 0 tới 4, bên phải là đường thẳng 2t + 3 từ 3 tới 5 với diện tích 4 phía dưới',
                'Sáu bước, mỗi bước một ví dụ: đồng hồ ở lối ra, không hoàn lại, hàng thành cột, hai cỗ máy, về tay không, nghìn tay gạt']),
}


def cap(s, x, y):
    s.path(f'M{x - 20},{y} a20,18 0 0 1 40,0 z', BLUE, INK, 1.5)
    s.line(x - 34, y, x - 18, y, INK, 5)


def belt(t, num):
    s = Sheet(700, 330)
    s.line(20, 310, 680, 310, GREY, 2)
    left, right, y, r = 150, 550, 150, 46
    s.path(f'M{left},{y - r} H{right} A{r},{r} 0 0 1 {right},{y + r} H{left} A{r},{r} 0 0 1 {left},{y - r} z', 'none', INK, 5)
    for x in (left, right):
        s.dot(x, y, SAND, 34)
        s.ring(x, y, 34, INK, 2)
        s.dot(x, y, INK, 4)
    s.arrow(250, y - r + 20, 440, y - r + 20, ORANGE, 3)
    s.text(345, y - r - 22, t['forward'], ORANGE, bold=True)
    s.arrow(330, y + r - 20, 230, y + r - 20, BLUE, 3)
    for x in (200, 290, 380, 470):                       # the hooks stand on the outer side of the belt
        for side in (-1, 1):
            s.line(x, y + side * r, x, y + side * (r + 9), INK, 3)
    cap(s, 380, y + r + 27)
    s.text(left, 34, t['entrance'], bold=True)
    s.text(left, 56, t['handles'])
    s.text(right, 34, t['exit'], bold=True)
    s.text(right, 56, t['pointers'])
    s.text(right, 78, t['gauge'])
    s.add(kit.person(READER, 70, 310, .95, 1, 20), kit.person('oliver', 632, 310, .95, -1, 30))
    return s


def triangle(t, num):
    s = Sheet(700, 250)
    for x, w, name, under in ((20, 150, 'V', 'pushes'), (270, 190, 'W', 'places'), (560, 120, 'F', 'number')):
        s.rect(x, 50, w, 74, SAND, INK, 1.5, r=10)
        s.text(x + w / 2, 82, name, bold=True, size=20)
        s.text(x + w / 2, 108, t[under], size=15)
    s.arrow(176, 87, 264, 87, ORANGE, 3)
    s.text(220, 76, t['machine'], bold=True, size=15)
    s.arrow(466, 87, 554, 87, BLUE, 3)
    s.text(510, 76, 'ψ = p − r', bold=True, size=15)
    s.path('M95,130 C95,215 620,215 620,146', 'none', GREEN, 3)
    s.poly([(620, 128), (613, 147), (627, 147)], fill=GREEN)
    s.text(357, 226, t['after'], bold=True)
    return s


def plates(t, num):
    s = Sheet(700, 270)
    marked = {(1, 1): (ORANGE, .45)}
    for x, y, title, rows, columns, names in ((110, 90, 'plate', PLATE, 'xy', 'pqr'), (440, 111, 'back', turned(PLATE), 'pqr', 'xy')):
        w = 61 * len(columns) - 5
        s.text(x + w / 2, 28, t[title], bold=True)
        s.matrix(x, y, [[num(a) for a in row] for row in rows], fill=lambda i, j: marked.get((i, j), (PALE, .5)))
        for j, name in enumerate(columns):
            s.text(x + 28 + 61 * j, y - 14, name, BLUE if len(columns) == 3 else ORANGE, bold=True)
        for i, name in enumerate(names):
            s.text(x - 24, y + 25 + 43 * i, name, BLUE if len(names) == 3 else ORANGE, bold=True)
    s.arrow(275, 152, 385, 152, GREY, 3)
    s.text(350, 248, f'{t["q"]}, {t["right"]}: 2', bold=True)
    return s


def chain(t, num):
    s = Sheet(700, 250)
    for x, w, up, down in ((130, 130, 'x, y', '2x + y'), (340, 130, 'p, q, r', 'p + r'), (550, 130, 's, t', 's − t')):
        s.rect(x, 40, w, 50, ORANGE, r=8, opacity=.2)
        s.text(x + w / 2, 72, up, bold=True, size=18)
        s.rect(x, 160, w, 50, BLUE, r=8, opacity=.2)
        s.text(x + w / 2, 192, down, bold=True, size=18)
    s.text(118, 71, t['forward'], at='end', bold=True)
    s.text(118, 191, t['home'], at='end', bold=True)
    for x, name in ((265, 'one'), (475, 'two')):
        s.arrow(x, 65, x + 70, 65, ORANGE, 3)
        s.text(x + 35, 52, t[name], bold=True)
        s.arrow(x + 70, 185, x, 185, BLUE, 3)
        s.text(x + 35, 172, t[name] + '′', bold=True)
    return s


def reach(t, num):
    s = Sheet(700, 330)

    def at(p, q, r):
        return 262 + 62 * (p + .5 * q), 285 - 62 * (r + .32 * q)

    def push(x, y):
        return at(*run(PLATE, (x, y)))

    hidden = 6.375                                       # the axis of q is behind the plane up to here, and then it comes out at the edge
    s.line(*at(0, 0, 0), *at(0, hidden, 0), INK, 2, '6 5')
    for name, start, end in (('p', (0, 0, 0), (5.6, 0, 0)), ('q', (0, hidden, 0), (0, 7.6, 0)), ('r', (0, 0, 0), (0, 0, 3.2))):
        x, y = at(*end)
        s.arrow(*at(*start), x, y, INK, 2)
        s.text(x + (12 if name == 'p' else 0), y + (4 if name == 'p' else -10), name, bold=True)
    s.poly([push(0, 0), push(1.5, 0), push(1.5, 1.5), push(0, 1.5)], fill=ORANGE, stroke=ORANGE, width=2, opacity=.25)
    s.line(*push(1, 0), *push(1, 1.5), ORANGE, 1.5)
    s.line(*push(0, 1), *push(1.5, 1), ORANGE, 1.5)
    for v in ((1, 0), (0, 1)):
        s.arrow(*at(0, 0, 0), *push(*v), ORANGE, 4)
    x, y = push(1, 0)
    s.text(x - 1, y - 16, t['left'], at='end', size=15)
    x, y = push(0, 1)
    s.text(x + 8, y + 20, t['up'], size=15, at='start')
    x, y = at(*MISSED)
    assert read(BLIND, MISSED) == -2
    s.dot(x, y, BLUE, 8)
    s.text(x - 14, y + 5, t['missed'], at='end', bold=True)
    x, y = push(1.5, 1.5)
    s.text(x - 6, y + 52, t['reached'], ORANGE, at='start', bold=True)
    return s


def slopes(t, num):
    s = Sheet(700, 360)
    steep = slope(HILL)
    for x0, title in ((70, 'road'), (420, 'slope')):
        s.text(x0 + 110, 26, t[title], bold=True)
        s.arrow(x0, 320, x0 + 250, 320, INK, 1.5)
        s.arrow(x0, 320, x0, 44, INK, 1.5)
        s.text(x0 + 262, 325, 't')
        for k in (0, 1):
            s.text(x0 + 200 * k, 342, num(k), size=14)
        for k in range(1, 6):
            s.line(x0 - 4, 320 - 50 * k, x0 + 4, 320 - 50 * k, INK, 1.5)
            s.text(x0 - 12, 325 - 50 * k, num(k), size=14, at='end')
    s.curve([(70 + 10 * k, 320 - 50 * value(HILL, k / 20)) for k in range(21)], ORANGE, 4)
    s.arrow(270, 320, 270, 126, GREEN, 3)
    s.text(278, 230, t['climb'], at='start', bold=True)
    s.poly([(420, 320), (620, 320), (620, 320 - 50 * value(steep, 1)), (420, 320 - 50 * value(steep, 0))], fill=GREEN, opacity=.25)
    s.line(420, 320 - 50 * value(steep, 0), 620, 320 - 50 * value(steep, 1), ORANGE, 4)
    assert area(steep) == 4
    s.text(520, 240, t['area'], bold=True)
    return s


def way(t, num):
    s = Sheet(700, 214)
    s.road(t['way'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((belt, triangle, plates, chain, reach, slopes, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
