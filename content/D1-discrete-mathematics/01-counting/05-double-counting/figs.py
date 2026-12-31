"""The seven pictures of D1 1.5: the table of the baskets, counted by rows and by columns, and three other tables."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ASLEEP, CREW, EACH, MISSED, TABLE, WORKERS, columns, handfuls, plan, rows, without

TEXT = {
    'en': dict(
        tools=['hammer', 'saw', 'file', 'pliers', 'drill'], basket='basket', nail='nail', empty='empty',
        broad='broad clerk, by rows', tall='tall clerk, by columns', sum='sum', worker='10 workers', team='teams: how many?', each='6 marks', four='4 marks each, so 60/4 = 15 teams', all='60 marks',
        plan='15 teams', w='worker',
        road=[('A table', 'a mark for each pair'), ('By rows', 'sum rule'), ('By columns', 'sum rule'),
              ('The same marks', 'so the sums are equal'), ('One side known?', 'then so is the other')],
        titles=['A table with four baskets as rows and hammer, saw, file, pliers and drill as columns. Eleven boxes have a mark',
                'The same table with the sums 3, 2, 4, 2 on the right and 4, 2, 3, 1, 1 below. The corner says 11',
                'The table twice. On the left the file of basket 1 is not counted, on the right the saw of basket 3. Both sums are 10',
                'An empty table with ten rows. Beside each row stands 6, and the number of columns is a question mark',
                'A table with ten rows and fifteen columns. Each row has six blue boxes and each column has four. A thick line stands after column 10',
                'A table with three nails as rows and eight handfuls as columns. The row sums are 4, 4, 4, the column sums 0, 1, 1, 1, 2, 2, 2, 3',
                'Five steps: a table, by rows, by columns, the same marks, one side tells about the other']),
    'vi': dict(
        tools=['búa', 'cưa', 'giũa', 'kìm', 'khoan'], basket='giỏ', nail='đinh', empty='rỗng',
        broad='ông to ngang, theo hàng', tall='ông cao, theo cột', sum='tổng', worker='10 người thợ', team='các đội: bao nhiêu đội?', each='6 dấu', four='mỗi cột 4 dấu, nên 60/4 = 15 đội', all='60 dấu',
        plan='15 đội', w='thợ',
        road=[('Lập bảng', 'mỗi cặp một dấu'), ('Đếm theo hàng', 'quy tắc cộng'), ('Đếm theo cột', 'quy tắc cộng'),
              ('Vẫn những dấu ấy', 'nên hai tổng bằng nhau'), ('Biết một bên?', 'thì biết bên kia')],
        titles=['Bảng có bốn giỏ là bốn hàng và búa, cưa, giũa, kìm, khoan là năm cột. Mười một ô có dấu',
                'Bảng ấy với các tổng 3, 2, 4, 2 ở bên phải và 4, 2, 3, 1, 1 ở dưới. Ô góc ghi 11',
                'Hai lần cùng một bảng. Bên trái sót cái giũa của giỏ 1, bên phải sót cái cưa của giỏ 3. Cả hai tổng là 10',
                'Một bảng trống có mười hàng. Bên mỗi hàng có số 6, còn số cột là dấu hỏi',
                'Bảng có mười hàng và mười lăm cột. Mỗi hàng có sáu ô xanh, mỗi cột có bốn ô xanh. Có một nét đậm sau cột 10',
                'Bảng có ba đinh là ba hàng và tám nắm là tám cột. Tổng các hàng là 4, 4, 4, tổng các cột là 0, 1, 1, 1, 2, 2, 2, 3',
                'Năm bước: lập bảng, đếm theo hàng, đếm theo cột, vẫn những dấu ấy, bên này cho biết bên kia']),
}


def mark(s, x, y, colour=INK, r=9):
    s.line(x - r, y - r, x + r, y + r, colour, 4)
    s.line(x + r, y - r, x - r, y + r, colour, 4)


def baskets(s, t, x0, y0, w, h, table, lost=None):
    size = 15 if w > 60 else 14
    for j, name in enumerate(t['tools']):
        s.text(x0 + (j + .5) * w, y0 - 10, name, size=size, bold=w > 60)
    for i, r in enumerate(table):
        s.text(x0 - 12, y0 + (i + .5) * h + 6, f"{t['basket']} {i + 1}", at='end', size=15, bold=True)
        for j, v in enumerate(r):
            s.rect(x0 + j * w, y0 + i * h, w, h, SAND, GREY, 1.3)
            if v:
                mark(s, x0 + (j + .5) * w, y0 + (i + .5) * h)
            if (i, j) == lost:
                mark(s, x0 + (j + .5) * w, y0 + (i + .5) * h, '#c9c4b8')
                s.ring(x0 + (j + .5) * w, y0 + (i + .5) * h, 17, 17, ORANGE, 2.5)


def table(t, sums):
    s, w, h, x0, y0 = Sheet(700, 270 if sums else 220), 92, 42, 120, 36
    baskets(s, t, x0, y0, w, h, TABLE)
    if sums:
        for i, n in enumerate(rows(TABLE)):
            s.arrow(x0 + 5 * w + 4, y0 + (i + .5) * h, x0 + 5 * w + 32, y0 + (i + .5) * h, BLUE, 2)
            s.text(x0 + 5 * w + 50, y0 + (i + .5) * h + 7, str(n), bold=True, size=20, colour=BLUE)
        for j, n in enumerate(columns(TABLE)):
            s.arrow(x0 + (j + .5) * w, y0 + 4 * h + 4, x0 + (j + .5) * w, y0 + 4 * h + 26, ORANGE, 2)
            s.text(x0 + (j + .5) * w, y0 + 4 * h + 50, str(n), bold=True, size=20, colour=ORANGE)
        s.rect(x0 + 5 * w + 26, y0 + 4 * h + 26, 50, 34, '#fff', INK, 2, r=6)
        s.text(x0 + 5 * w + 51, y0 + 4 * h + 50, str(sum(rows(TABLE))), bold=True, size=20)
    return s


def hidden(t):
    s, w, h, y0 = Sheet(700, 250), 45, 38, 60
    for x0, lost, words in ((78, MISSED, t['broad']), (424, ASLEEP, t['tall'])):
        seen = without(TABLE, lost)
        s.text(x0 + 2.5 * w, 22, words, bold=True)
        baskets(s, t, x0, y0, w, h, seen, lost)
        if lost == MISSED:
            for i, n in enumerate(rows(seen)):
                s.text(x0 + 5 * w + 18, y0 + (i + .5) * h + 6, str(n), bold=True, size=18, colour=ORANGE if i == lost[0] else INK)
        else:
            for j, n in enumerate(columns(seen)):
                s.text(x0 + (j + .5) * w, y0 + 4 * h + 22, str(n), bold=True, size=18, colour=ORANGE if j == lost[1] else INK)
        s.text(x0 + 5 * w + (18 if lost == MISSED else 22), y0 + 4 * h + 22, f"= {sum(rows(seen))}", bold=True, size=18)
    return s


def unknown(t):
    s, h, x0, y0, w = Sheet(700, 310), 23, 160, 40, 400
    s.text(x0 + w / 2, 24, t['team'], bold=True)
    s.text(x0 - 16, y0 + 5 * h + 6, t['worker'], at='end', bold=True)
    s.rect(x0, y0, w, WORKERS * h, SAND, GREY, 1.4)
    for i in range(1, WORKERS):
        s.line(x0, y0 + i * h, x0 + w, y0 + i * h, GREY, 1)
    for j in (1, 2, 3, 13, 14, 15):
        s.line(x0 + j * 25, y0, x0 + j * 25, y0 + WORKERS * h, GREY, 1)
    s.rect(x0 + 160, y0 + 70, 80, 84, '#fff', INK, 2, r=8)
    s.text(x0 + 200, y0 + 126, '?', bold=True, size=40, colour=ORANGE)
    for i in range(WORKERS):
        s.text(x0 + w + 12, y0 + (i + .5) * h + 6, t['each'], at='start', size=15, colour=BLUE, bold=True)
    s.text(x0 + w / 2, y0 + WORKERS * h + 26, t['four'], bold=True, colour=ORANGE)
    s.text(x0 + w + 12, y0 + WORKERS * h + 26, t['all'], bold=True, at='start')
    return s


def teams(t):
    s, h, w, x0, y0 = Sheet(700, 310), 23, 34, 110, 40
    s.text(x0 + 7.5 * w, 24, t['plan'], bold=True)
    for i in range(WORKERS):
        s.text(x0 - 12, y0 + (i + .5) * h + 6, f"{t['w']} {i + 1}", at='end', size=15)
        s.text(x0 + 15 * w + 12, y0 + (i + .5) * h + 6, str(EACH), at='start', size=15, bold=True, colour=BLUE)
        for j, team in enumerate(plan()):
            s.rect(x0 + j * w, y0 + i * h, w, h, BLUE if i in team else SAND, GREY, 1.2)
    s.line(x0 + 10 * w, y0 - 6, x0 + 10 * w, y0 + WORKERS * h + 6, INK, 4)
    for j in range(15):
        s.text(x0 + (j + .5) * w, y0 + WORKERS * h + 22, str(CREW), size=15, bold=True, colour=ORANGE)
    s.text(x0 + 15 * w + 12, y0 + WORKERS * h + 22, '= 60', at='start', bold=True)
    return s


def nails(t):
    s, h, w, x0, y0 = Sheet(700, 210), 40, 62, 100, 40
    for j, hand in enumerate(handfuls(3)):
        s.text(x0 + (j + .5) * w, 26, ', '.join(map(str, hand)) if hand else t['empty'], size=15, bold=True)
        for i in range(3):
            s.rect(x0 + j * w, y0 + i * h, w, h, SAND, GREY, 1.3)
            if i + 1 in hand:
                mark(s, x0 + (j + .5) * w, y0 + (i + .5) * h)
        s.text(x0 + (j + .5) * w, y0 + 3 * h + 27, str(len(hand)), bold=True, size=18, colour=ORANGE)
    for i in range(3):
        s.text(x0 - 12, y0 + (i + .5) * h + 6, f"{t['nail']} {i + 1}", at='end', bold=True)
        s.text(x0 + 8 * w + 18, y0 + (i + .5) * h + 6, '4', bold=True, size=18, colour=BLUE)
    s.text(x0 + 8 * w + 8, y0 + 3 * h + 27, '= 12', at='start', bold=True, size=18)
    return s


def draw(lang, t, num):
    pictures = [table(t, False), table(t, True), hidden(t), unknown(t), teams(t), nails(t)]
    road = Sheet(700, 220)
    road.road(t['road'])
    for i, s in enumerate([*pictures, road]):
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
