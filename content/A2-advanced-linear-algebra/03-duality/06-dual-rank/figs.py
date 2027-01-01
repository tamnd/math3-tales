"""The six pictures of A2 3.6: one plate from both sides of a wall, gauges that are lost and gauges that come home, and Number Eight."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COLUMN, EIGHT, ONE, RANKS, ROW, THREE, TWO, rank

READER = ('officer', dict(coat='#4a5560', hair='#777777'))
TEXT = {
    'en': dict(
        front='in front: columns', behind='behind: rows', same='(1, 2), (2, 4), (1, 2): one direction', twice='the second is twice the first',
        lost='lost', home='come home', gauges='independent gauges at the exit, m', plates=['plate A', 'plate A₂', 'plate A₃'],
        old='old dials 1 to 8', new='new dials', beats='beats', rank='rank', row='row', column='column',
        road=[('Two counts', '(1, 2) and (1, 2, 1): 1 = 1'), ('Reasons differ', 'plate A₃: 2 and 2'), ('Two subtractions', 'm − (m − r) = r'),
              ('Each field', '1 + 1 = 0: rank 2, not 3'), ('Forgotten push', 'x − z shows 0, x − y 2'), ('Number Eight', 'both sides: 6, 5, 4, 4')],
        titles=['A wall between two copies of the plate 1 2 1, 2 4 2. In front Oliver with coloured columns, behind it the meter reader with coloured rows',
                'Three bars: of 2 gauges 1 is lost and 1 comes home, of 2 none is lost, of 3 one is lost and 2 come home',
                'The plate of Number Eight with eight rows and columns. Ones and minus ones in seven cells, columns 1 and 4 and rows 3 and 4 empty',
                'Pairs of bars of the heights 8, 6, 5, 4 and 4 for the beats 0 to 4',
                'The column 1, 2 on the left and the row 1, 2, 1 on top make the plate 1 2 1, 2 4 2',
                'Six steps with an example each: two counts, reasons differ, two subtractions, each field, forgotten push, Number Eight']),
    'vi': dict(
        front='phía trước: cột', behind='phía sau: hàng', same='(1; 2), (2; 4), (1; 2): một hướng', twice='hàng hai gấp đôi hàng một',
        lost='mất', home='về nhà', gauges='số đồng hồ độc lập ở lối ra, m', plates=['biển A', 'biển A₂', 'biển A₃'],
        old='mặt số cũ 1 đến 8', new='mặt số mới', beats='số nhịp', rank='hạng', row='hàng', column='cột',
        road=[('Hai lần đếm', '(1; 2) và (1; 2; 1): 1 = 1'), ('Lý do khác nhau', 'biển A₃: 2 và 2'), ('Hai phép trừ', 'm − (m − r) = r'),
              ('Trường nào cũng thế', '1 + 1 = 0: hạng 3 còn 2'), ('Cú đẩy bị quên', 'x − z chỉ 0, x − y chỉ 2'), ('Số Tám', 'hai phía: 6, 5, 4, 4')],
        titles=['Bức tường nằm giữa hai bản của tấm biển 1 2 1, 2 4 2. Phía trước là Oliver với các cột tô màu, phía sau là bác ghi số với các hàng tô màu',
                'Ba thanh: trong 2 đồng hồ mất 1 và về 1, trong 2 không mất chiếc nào, trong 3 mất 1 và về 2',
                'Tấm biển của Số Tám có tám hàng tám cột. Bảy ô ghi số 1 hoặc trừ 1, cột 1, cột 4 và hàng 3, hàng 4 trống',
                'Các cặp cột cao 8, 6, 5, 4 và 4 cho các nhịp 0 đến 4',
                'Cột 1, 2 bên trái và hàng 1, 2, 1 phía trên làm ra tấm biển 1 2 1, 2 4 2',
                'Sáu bước, mỗi bước một ví dụ: hai lần đếm, lý do khác nhau, hai phép trừ, trường nào cũng thế, cú đẩy bị quên, Số Tám']),
}


def wall(t, num):
    s = Sheet(700, 340)
    s.line(20, 322, 680, 322, GREY, 2)
    for k in range(15):                                  # bricks, each row moved by half a brick
        y, h = 22 + 20 * k, 20
        for x, w in ((332, 36),) if k % 2 else ((332, 18), (350, 18)):
            s.rect(x, y, w, h, SAND, GREY, 1.2)
    for x, title, line, fill in ((75, 'front', 'same', lambda i, j: (ORANGE, .28)), (445, 'behind', 'twice', lambda i, j: (BLUE, .22))):
        s.text(x + 89, 34, t[title], bold=True)
        rows = [[num(a) for a in row] for row in ONE]
        for i, row in enumerate(rows):
            for j, word in enumerate(row):
                s.rect(x + 61 * j, 62 + 43 * i, 56 if title == 'front' else 61, 43 if title == 'front' else 38, fill(i, j)[0], opacity=fill(i, j)[1])
                s.text(x + 61 * j + 28, 62 + 43 * i + 26, word)
        s.path(f'M{x - 4},56 h-8 v98 h8', 'none', INK, 2.5)
        s.path(f'M{x + 183},56 h8 v98 h-8', 'none', INK, 2.5)
        s.text(x + 89, 182, t[line], size=15)
    s.add(kit.person('oliver', 290, 322, .95, 1, 30), kit.person(READER, 410, 322, .95, -1, 30))
    return s


def home(t, num):
    s = Sheet(700, 250)
    for x, key, colour in ((250, 'lost', GREY), (390, 'home', BLUE)):
        s.rect(x, 14, 20, 16, colour, r=3, opacity=.75)
        s.text(x + 28, 28, t[key], at='start', bold=True)
    for i, (plate, name) in enumerate(zip((ONE, TWO, THREE), t['plates'], strict=True)):
        y, m, r = 52 + 48 * i, len(plate), rank(plate)
        s.text(190, y + 24, name, at='end', bold=True)
        for k in range(m):
            gone = k < m - r
            s.rect(210 + 130 * k, y, 126, 36, GREY if gone else BLUE, r=3, opacity=.45 if gone else .75)
        for x, n in ((210 + 65 * (m - r), m - r), (210 + 130 * (m - r) + 65 * r, r)):
            if n:
                s.rect(x - 14, y + 5, 28, 26, '#fff', r=4)
                s.text(x, y + 24, num(n), bold=True)
    for k in range(4):
        s.text(210 + 130 * k, 214, num(k), GREY, size=14)
    s.text(405, 238, t['gauges'], GREY, size=14)
    return s


def eight(t, num):
    s = Sheet(700, 400)
    x0, y0, w, h = 170, 62, 50, 40
    s.text(x0 + 4 * w, 22, t['old'], bold=True)
    s.text(x0 - 44, y0 - 12, t['new'], bold=True, at='end')
    for k in range(8):
        s.text(x0 + w * (k + .5), y0 - 12, num(k + 1), GREY, size=15)
        s.text(x0 - 18, y0 + h * (k + .5) + 5, num(k + 1), GREY, size=15)
    for i, row in enumerate(EIGHT):
        for j, a in enumerate(row):
            empty = not any(row) or not any(r[j] for r in EIGHT)
            s.rect(x0 + w * j + 1, y0 + h * i + 1, w - 2, h - 2, BLUE if a else PALE if empty else SAND, r=3, opacity=.35 if a else .9 if empty else .5)
            if a:
                s.text(x0 + w * (j + .5), y0 + h * (i + .5) + 6, num(a), bold=True)
    return s


def ranks(t, num):
    s = Sheet(700, 320)
    s.line(110, 260, 650, 260, INK, 1.5)
    s.line(110, 260, 110, 34, INK, 1.5)
    for k in range(0, 9, 2):
        s.line(104, 260 - 26 * k, 110, 260 - 26 * k, INK, 1.5)
        s.text(98, 265 - 26 * k, num(k), at='end', size=14)
    s.text(110, 22, t['rank'], bold=True)
    for k, r in enumerate(RANKS):
        x = 140 + 102 * k
        s.rect(x, 260 - 26 * r, 34, 26 * r, ORANGE, r=2, opacity=.75)
        s.rect(x + 38, 260 - 26 * r, 34, 26 * r, BLUE, r=2, opacity=.75)
        s.text(x + 36, 252 - 26 * r, num(r), bold=True)
        s.text(x + 36, 281, num(k))
    s.text(380, 308, t['beats'], bold=True)
    for x, key, colour in ((370, 'front', ORANGE), (530, 'behind', BLUE)):
        s.rect(x, 20, 18, 16, colour, r=3, opacity=.75)
        s.text(x + 25, 33, t[key].split(':')[0], at='start', size=15)
    return s


def outer(t, num):
    s = Sheet(700, 230)
    x0, y0, w, h = 260, 84, 66, 50
    s.text(x0 + 1.5 * w, 22, t['row'], BLUE, bold=True)
    s.text(x0 - 80, y0 + h + 5, t['column'], ORANGE, bold=True, at='end')
    for j, a in enumerate(ROW):
        s.cell(x0 + w * j + 2, 34, w - 4, 38, num(a), BLUE, .25, bold=True)
    for i, a in enumerate(COLUMN):
        s.cell(x0 - 62, y0 + h * i + 2, 50, h - 4, num(a), ORANGE, .3, bold=True)
        for j, b in enumerate(ROW):
            assert ONE[i][j] == a * b
            s.cell(x0 + w * j + 2, y0 + h * i + 2, w - 4, h - 4, num(a * b), SAND, 1)
    s.text(x0 + 1.5 * w, 212, t['plates'][0], bold=True)
    return s


def way(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((wall, home, eight, ranks, outer, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
