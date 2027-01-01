"""The seven pictures of A2 6.2, drawn from the two rooms of the plate P and the parcels between them."""
import sys
from math import log10
from pathlib import Path

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import NEW, PARCELS, P, cut, vanished

sys.path.append(str(Path(__file__).parents[1]))
from stairs import DARK, WOOD, at, less, power

FLOOR = ((1, 2, 1), (4, 7, 3), (2, 1, -1))
TEXT = {
    'en': dict(
        x='first number', y='second number', line='keeps its direction', first='1st weighing', gone='the line is gone at the 2nd', behind='behind door {}',
        rooms=['door 2', 'door 3'], k='weighings', d='dimensions that are gone', size='room of size {}', beats='beats', number='first number',
        road=[('Two rooms', 'G of 2 and G of 3'), ('A parcel in neither', 'cut the string'), ('Direct sum', 'only one way to cut'),
              ('The knife', 'recipes with the sum 1'), ('Blocks', 'one for each room'), ('Use', 'each part by itself')],
        titles=['A corridor with a door 2 and a door 3, parcels with three numbers on the floor, Edmund and the cat',
                'The plane of the first two numbers: the arrow (0, 1) falls onto the line of (1, 1), and this line goes to 0',
                'Three parcels, and each is the sum of a part whose last number is 0 and a part with three equal numbers',
                'A plate of three rows with the block 2 1, 0 2 and the block 3, and zeros outside of the blocks',
                'Two lines over 0 to 3 weighings: for door 2 they go 0, 1, 2, 2, and for door 3 they go 0, 1, 1, 1',
                'Two rows of points over 0 to 10 beats: the powers of 3, and below them the numbers m times 2 to the power m - 1',
                'Six steps: two rooms, a parcel in neither, direct sum, the knife, blocks, the use']),
    'vi': dict(
        x='số thứ nhất', y='số thứ hai', line='giữ nguyên hướng', first='lần cân thứ nhất', gone='đường này mất ở lần thứ hai', behind='sau cửa {}',
        rooms=['cửa 2', 'cửa 3'], k='số lần cân', d='số chiều đã mất', size='căn phòng {} chiều', beats='số nhịp', number='số thứ nhất',
        road=[('Hai căn phòng', 'G của 2 và G của 3'), ('Gói hàng lạc cửa', 'hãy cắt dây'), ('Tổng trực tiếp', 'chỉ có một cách cắt'),
              ('Con dao', 'các đa thức có tổng 1'), ('Các khối', 'mỗi phòng một khối'), ('Dùng', 'tính riêng từng phần')],
        titles=['Hành lang có cửa 2 và cửa 3, những gói hàng ghi ba con số nằm dưới sàn, ông Edmund và con mèo',
                'Mặt phẳng của hai số đầu: mũi tên (0; 1) rơi xuống đường của (1; 1), rồi đường này về 0',
                'Ba gói hàng, mỗi gói là tổng của một phần có số cuối bằng 0 và một phần có ba số bằng nhau',
                'Tấm biển ba hàng có một khối hai hàng (2; 1) và (0; 2), một khối chỉ có số 3, bên ngoài các khối toàn số 0',
                'Hai đường ứng với 0 đến 3 lần cân: với cửa 2 là 0; 1; 2; 2, với cửa 3 là 0; 1; 1; 1',
                'Hai dãy điểm ứng với 0 đến 10 nhịp: các lũy thừa của 3, và bên dưới là m nhân với 2 mũ m - 1',
                'Sáu bước: hai căn phòng, gói hàng lạc cửa, tổng trực tiếp, con dao, các khối, công dụng']),
}


def triple(v, lang):
    return '(' + (', ' if lang == 'en' else '; ').join(str(c).replace('-', '−') for c in v) + ')'


def corridor(lang, t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 232, '#efe6d6')
    s.rect(0, 232, 700, 68, '#c9b08a')
    for x, word, colour in ((60, '2', BLUE), (530, '3', ORANGE)):
        s.rect(x, 62, 110, 170, WOOD, DARK, 3, r=3)
        s.dot(x + 55, 104, colour, 19)
        s.text(x + 55, 111, word, '#fff', size=20, bold=True)
        s.dot(x + (94 if x < 300 else 16), 156, DARK, 5)
    for x, y, v, w in ((70, 246, PARCELS[0], 88), (540, 246, PARCELS[1], 88), (210, 252, PARCELS[2], 88), (318, 252, PARCELS[3], 88)):
        s.rect(x, y - 30, w, 44, SAND, DARK, 2, r=3)
        s.line(x + w / 2, y - 30, x + w / 2, y - 24, DARK, 2)
        s.line(x + w / 2, y + 8, x + w / 2, y + 14, DARK, 2)
        s.text(x + w / 2, y - 3, triple(v, lang), size=15, bold=True)
    s.add(person('edmund', 262, 214, .95, 1, 20), cat(456, 284, .9))
    return s


def room_two(lang, t, num):
    s = Sheet(700, 320)
    p = s.plane(190, 260, 92, (0, 2), (0, 2), names=(t['x'], t['y']))
    s.line(*p(0, 0), *p(2.2, 2.2), BLUE, 3)
    low = less(P, 2)
    v = (0, 1, 0)
    w = at(low, v)
    s.arrow(*p(0, 0), *p(*v[:2]), ORANGE, 5, head=16)
    s.arrow(*p(0, 0), *p(*w[:2]), INK, 5, head=16)
    s.arrow(p(0, 1)[0] + 10, p(0, 1)[1] - 6, p(1, 1)[0] - 12, p(1, 1)[1] - 6, GREY, 2, '5 4')
    s.text(p(.5, 1)[0] + 8, p(.5, 1)[1] - 18, t['first'], size=14)
    s.text(p(1.7, 1.7)[0] + 24, p(1.7, 1.7)[1] + 6, t['line'], at='start', bold=True)
    s.text(p(2, 1)[0] + 16, p(2, 1)[1] + 5, t['gone'], at='start', size=15)
    s.text(p(0, 1)[0] - 28, p(0, 1)[1] + 5, triple(v, lang), at='end', bold=True)
    return s


def cutting(lang, t, num):
    s, w, h = Sheet(700, 236), 50, 38
    for j in range(2):
        s.text(350 + 230 * j, 30, t['behind'].format(j + 2), bold=True)
    for i, v in enumerate(FLOOR):
        y, two, three = 46 + i * 62, *cut(v)
        for k, (row, colour, opacity) in enumerate(((v, SAND, 1), (two, BLUE, .2), (three, ORANGE, .22))):
            x = 38 + k * 234
            for j, c in enumerate(row):
                s.cell(x + j * (w + 4), y, w, h, num(c), colour, opacity, bold=k > 0 and (j == 2 or k == 2))
        s.text(235, y + 26, '=', size=22)
        s.text(469, y + 26, '+', size=22)
    return s


def blocks(lang, t, num):
    s = Sheet(700, 200)
    s.matrix(230, 30, [[num(c) for c in row] for row in NEW], 64, 42,
             fill=lambda i, j: (BLUE, .25) if i < 2 and j < 2 else (ORANGE, .28) if i == j == 2 else (SAND, 1))
    s.text(204, 80, t['rooms'][0], at='end', bold=True)
    s.text(204, 152, t['rooms'][1], at='end', bold=True)
    return s


def growth(lang, t, num):
    s = Sheet(700, 250)
    p = s.plane(130, 196, 104, (0, 3), (0, 2), unit_y=60, names=(t['k'], t['d']))
    for c, colour in ((3, ORANGE), (2, BLUE)):
        points = [p(k, v) for k, v in enumerate(vanished(P, c))]
        s.poly(points, stroke=colour, width=2.5, closed=False)
        for q in points:
            s.dot(*q, colour, 6)
        word = t['rooms'][c - 2] + ': ' + t['size'].format(vanished(P, c)[-1])
        s.text(points[-1][0] + 14, points[-1][1] + 5, word, at='start', size=15)
    return s


def two_parts(lang, t, num):
    s, x0, y0, u, v = Sheet(700, 330), 110, 280, 46, 44
    s.arrow(x0, y0, x0 + 10 * u + 18, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, y0 - 5 * v - 18, GREY, 1.5, head=8)
    for m in range(0, 11):
        s.text(x0 + m * u, y0 + 20, str(m), GREY, size=14)
    for j in range(6):
        s.text(x0 - 10, y0 - j * v + 5, f'{10 ** j:,}'.replace(',', ' ' if j > 3 else ''), GREY, at='end', size=14)
        if j:
            s.line(x0, y0 - j * v, x0 + 10 * u, y0 - j * v, '#e6e6e6', 1)
    s.text(x0 + 10 * u + 24, y0 + 5, t['beats'], at='start', size=15)
    s.text(x0, y0 - 5 * v - 26, t['number'], size=15)
    for push, colour, word in (((1, 1, 1), ORANGE, t['rooms'][1]), ((0, 1, 0), BLUE, t['rooms'][0])):
        values = [(m, at(power(P, m), push)[0]) for m in range(11)]
        points = [(x0 + m * u, y0 - v * log10(c)) for m, c in values if c]
        s.poly(points, stroke=colour, width=2, closed=False)
        for q in points:
            s.dot(*q, colour, 5)
        s.text(points[-1][0] + 14, points[-1][1] + 5, word, at='start', bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((corridor, room_two, cutting, blocks, growth, two_parts)):
        make(lang, t, num).save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 212)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
