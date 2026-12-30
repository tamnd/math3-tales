"""The six pictures of N1 14.1, drawn from the models in sums.py."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import cliff, model

yard = runpy.run_path(str(Path(__file__).parent.parent / 'yard.py'))
frame, hole, fork = yard['frame'], yard['hole'], yard['fork']

TEXT = {
    'en': dict(
        place='place x (m)', height='height (m)', day='day {}', days='day', pin='pin at {}', plan='the plan', floor='the floor, height 0', last='the last point, height 1', gone='no floor here', half='one point halfway', models='the models', top='height 1',
        row='along a row', col='down a column',
        titles=['Four curves from height 0 at the left end to height 1 at the right end. The later the day, the longer the curve stays near the floor',
                'Three rows of points over the days. At 0.5 they fall to 0 at once, at 0.9 in about forty days, at 0.99 they are still at a third after a hundred days',
                'A line at height 0 from 0 to 1 with an empty ring at its end, and a single point at height 1 above the ring',
                'A table with the days 1, 20, 100 and the places 0.9, 0.99, 0.9999. An arrow along each row ends at 1, an arrow down each column ends at 0, and a question mark stands in the corner',
                'Left: four curves that all go through the point at 1 metre and height one half, each steeper than the one before. Right: a line at 0, a single point at one half and a line at 1',
                'A map: one place, its list, the limit at each place. From there one way goes to what is kept, one to what can be lost, and that one goes on to the question of one day for all'],
        road=[('One pin', 'one place, one list'), ('Each list settles', 'the pointwise limit'), ('Kept', '"at least", "at most"'), ('Can be lost', 'a jump comes in'), ('Two orders', 'row first, column first'), ('Still open', 'one day for all places?')]),
    'vi': dict(
        place='vị trí x (m)', height='độ cao (m)', day='ngày {}', days='ngày', pin='ghim ở {}', plan='bản vẽ', floor='đáy phẳng, độ cao 0', last='điểm cuối, độ cao 1', gone='đáy không tới đây', half='một điểm lưng chừng', models='các mô hình', top='độ cao 1',
        row='đi dọc hàng', col='đi xuống cột',
        titles=['Bốn đường cong từ độ cao 0 ở đầu trái đến độ cao 1 ở đầu phải. Ngày càng muộn, đường cong càng nằm sát đáy lâu hơn',
                'Ba hàng điểm theo ngày. Tại 0,5 tụt ngay về 0, tại 0,9 mất khoảng bốn mươi ngày, tại 0,99 sau một trăm ngày vẫn còn hơn một phần ba',
                'Một đoạn thẳng ở độ cao 0 từ 0 đến 1, cuối đoạn là vòng tròn rỗng, và một điểm đứng một mình ở độ cao 1 phía trên',
                'Bảng có các ngày 1, 20, 100 và các vị trí 0,9, 0,99, 0,9999. Mũi tên theo mỗi hàng đi đến 1, mũi tên theo mỗi cột đi đến 0, góc bảng có dấu hỏi',
                'Bên trái: bốn đường cong cùng đi qua điểm ở 1 mét, độ cao một nửa, đường sau dốc hơn đường trước. Bên phải: đoạn thẳng ở độ cao 0, một điểm ở một nửa, và đoạn thẳng ở độ cao 1',
                'Sơ đồ: một chỗ, dãy số của chỗ ấy, giới hạn tại từng chỗ. Từ đó một nhánh đi đến điều giữ được, một nhánh đến điều có thể mất, rồi đến câu hỏi về một ngày cho mọi chỗ'],
        road=[('Một cái ghim', 'một chỗ, một dãy số'), ('Dãy nào cũng ổn định', 'giới hạn điểm'), ('Giữ được', '"ít nhất", "nhiều nhất"'), ('Có thể mất', 'bước nhảy lọt vào'), ('Hai thứ tự', 'hàng trước, cột trước'), ('Còn để ngỏ', 'một ngày cho mọi chỗ?')]),
}


def models(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 560, 250), (0, .2, .4, .6, .8, 1), (0, .5, 1), t['place'], t['height'], num)
    for n, colour, x, y in ((1, GREY, .37, .42), (2, BLUE, .565, .36), (5, ORANGE, .765, .30), (20, INK, .9, .17)):
        s.curve([at(k / 200, model(n, k / 200)) for k in range(201)], colour, 3)
        s.text(*at(x, y), t['day'].format(n), at='end', size=15, bold=True)
    s.dot(*at(1, 1), INK, 6)
    return s


def pins(t, num):
    s = Sheet(700, 350)
    at = frame(s, (70, 50, 570, 230), (0, 20, 40, 60, 80, 100), (0, .5, 1), t['days'], t['height'], num)
    for x, colour in ((.5, GREY), (.9, BLUE), (.99, ORANGE)):
        for n in range(1, 101, 1 if x < .9 else 2):
            if x > .5 or n < 13:
                s.dot(*at(n, model(n, x)), colour, 3.6)
    for i, (x, colour) in enumerate(((.99, ORANGE), (.9, BLUE), (.5, GREY))):
        u, v = at(72, .96 - .12 * i)
        s.dot(u, v, colour, 6)
        s.text(u + 14, v + 5, t['pin'].format(num(x)), at='start', size=15, bold=True)
    return s


def corner(t, num):
    s = Sheet(700, 330)
    xs, ys = (150, 270, 390), (62, 122, 182)
    s.text(270, 24, t['place'], size=15)
    for x, p in zip(xs, (.9, .99, .9999), strict=True):
        s.text(x, 48, num(p, len(str(p)) - 2), '#666', size=15)
    for y, n in zip(ys, (1, 20, 100), strict=True):
        s.text(84, y + 25, t['day'].format(n), '#666', at='end', size=15)
        for x, p in zip(xs, (.9, .99, .9999), strict=True):
            s.cell(x - 56, y, 112, 40, num(model(n, p), 3))
        s.arrow(455, y + 20, 520, y + 20, BLUE, 2.5)
        s.text(543, y + 26, '1', BLUE, bold=True, size=20)
    for x in xs:
        s.arrow(x, 228, x, 262, ORANGE, 2.5)
        s.text(x, 288, '0', ORANGE, bold=True, size=20)
    s.text(543, 290, '?', bold=True, size=30)
    s.text(570, 100, t['row'], BLUE, at='start', size=15, bold=True)
    s.text(270, 316, t['col'], ORANGE, size=15, bold=True)
    return s


def plan(t, num):
    s = Sheet(700, 330)
    at = frame(s, (70, 50, 480, 210), (0, .25, .5, .75, 1), (0, .5, 1), t['place'], t['height'], num)
    s.line(*at(0, 0), *at(1, 0), BLUE, 5)
    hole(s, *at(1, 0), BLUE, 7)
    s.dot(*at(1, 1), ORANGE, 8)
    s.text(at(1, 0)[0] - 16, at(0, 1)[1] + 26, t['last'], at='end', bold=True)
    s.text(at(.45, 0)[0], at(0, 0)[1] - 16, t['floor'], bold=True)
    s.text(at(1, 0)[0] + 14, at(0, 0)[1] - 14, t['gone'], at='start', size=14)
    return s


def long_board(t, num):
    s = Sheet(700, 330)
    s.text(195, 24, t['models'], bold=True)
    at = frame(s, (60, 66, 270, 190), (0, 1, 2), (0, .5, 1), t['place'], t['height'], num)
    for n, colour in ((1, GREY), (5, BLUE), (20, ORANGE), (100, INK)):
        s.curve([at(k / 200, cliff(n, k / 200)) for k in range(401)], colour, 2.8)
    for i, (n, colour) in enumerate(((1, GREY), (5, BLUE), (20, ORANGE), (100, INK))):
        u, v = at(1.32, .42 - .115 * i)
        s.line(u, v, u + 22, v, colour, 3.5)
        s.text(u + 30, v + 5, t['day'].format(n), at='start', size=15)
    s.text(530, 24, t['plan'], bold=True)
    at = frame(s, (400, 66, 250, 190), (0, 1, 2), (0, .5, 1), t['place'], t['height'], num)
    s.line(*at(0, 0), *at(1, 0), BLUE, 5)
    s.line(*at(1, 1), *at(2, 1), BLUE, 5)
    hole(s, *at(1, 0), BLUE)
    hole(s, *at(1, 1), BLUE)
    s.dot(*at(1, .5), ORANGE, 7)
    s.text(at(1, 0)[0] + 14, at(0, .5)[1] + 5, t['half'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 266)
    r = t['road']
    fork(s, [(0, .5, *r[0]), (1, .5, *r[1]), (2, 0, *r[2]), (2, 1, *r[3]), (1, 2, *r[4]), (2, 2, *r[5])], [(0, 1), (1, 2), (1, 3), (4, 3), (3, 5)], down=88)
    return s


PICTURES = [models, pins, plan, corner, long_board, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
