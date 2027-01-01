"""The seven pictures of A2 1.6: the shelf with the machines, a sum of two, two free answers, six small ones, the desk, endless answers, the road."""
from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PAIR, UNITS, S, T, add, answer, at, read, run

FORSOLK = ('boris', dict(coat='#5d6b52', hair='#4a4038'))
TEXT = {
    'en': dict(
        crate='one machine from outside', voice='singer', horn='trumpet', speaker='loudspeaker {}', list1='put 1 for x', mix='a mixture of E₀ to E₃', zeros='from here on only 0', chosen='chosen', follows='follows',
        road=[('One crate', 'two machines, one sum'), ('Eight rules', 'the answers keep them'), ('Free on a basis', '2 and 5, but not 6'),
              ('Six small ones', 'one hole, one drawer'), ('The number', '2 · 3, and not 2 + 3'), ('Without end', 'the small ones are too few')],
        titles=['A shelf with five small machines, each with a funnel with two holes and three drawers. The sixth stands on the floor, the professor stands behind it, Oliver points at it and Forsolk sits beside a door with a chalked 5',
                'The pair (1, 2) goes into S and into T. S gives 1, 4, 6, T gives 2, 1, -1, and together they give 3, 5, 5',
                'The points of the plane from (0, 0) to (4, 3), each with its answer 2x + 5y. The 2 at (1, 0) and the 5 at (0, 1) are marked, at (1, 1) there is a 7',
                'Six machines, each with an orange line from one of its two holes to one of its three drawers, and beside each its plate with a single 1 and otherwise 0',
                'Two microphones with lines down and three loudspeakers with lines across. On the six crossings are knobs with 1 and 0, 2 and 1, 0 and 3',
                'Two rows of answers to 1, x, x² and so on. Above 1 everywhere, below 3, -1, 2, 5 and then only 0', 'Six steps: one crate, eight rules, free on a basis, six small ones, the number, without end']),
    'vi': dict(
        crate='nhìn từ ngoài là một cỗ máy', voice='ca sĩ', horn='trumpet', speaker='loa {}', list1='thay x bằng 1', mix='pha từ E₀ đến E₃', zeros='từ đây trở đi toàn số 0', chosen='tự chọn', follows='suy ra',
        road=[('Một cái thùng', 'hai máy, một tổng'), ('Tám điều luật', 'câu trả lời tuân theo'), ('Tự do trên cơ sở', '2 và 5, không thêm 6'),
              ('Sáu máy nhỏ', 'một miệng, một ngăn'), ('Số chiều', '2 · 3, không phải 2 + 3'), ('Không có tận cùng', 'máy nhỏ không đủ')],
        titles=['Kệ có năm máy nhỏ, mỗi máy có phễu hai miệng và ba ngăn kéo. Máy thứ sáu đứng dưới sàn, giáo sư đứng sau máy, Oliver chỉ tay vào máy, ông Forsolk ngồi cạnh cánh cửa có số 5 viết phấn',
                'Cặp (1, 2) đi vào S và vào T. S cho 1, 4, 6, T cho 2, 1, -1, cộng lại được 3, 5, 5',
                'Các điểm của mặt phẳng từ (0, 0) đến (4, 3), mỗi điểm có câu trả lời 2x + 5y. Số 2 ở (1, 0) và số 5 ở (0, 1) được đánh dấu, ở (1, 1) là số 7',
                'Sáu cỗ máy, mỗi máy có một đường màu cam nối một trong hai miệng với một trong ba ngăn kéo, bên cạnh là tấm biển có một số 1, còn lại là 0',
                'Hai micro với các đường dọc và ba loa với các đường ngang. Ở sáu chỗ giao nhau là các núm 1 và 0, 2 và 1, 0 và 3',
                'Hai hàng câu trả lời cho 1, x, x² và cứ thế. Hàng trên toàn số 1, hàng dưới là 3, -1, 2, 5 rồi toàn số 0', 'Sáu bước: một cái thùng, tám điều luật, tự do trên cơ sở, sáu máy nhỏ, số chiều, không có tận cùng']),
}


def machine(s, x, y, w=76, h=62, colour=SAND):
    """A machine whose foot is at y: a funnel with two holes, three drawers."""
    s.poly([(x - w * .42, y - h - 20), (x + w * .42, y - h - 20), (x + w * .2, y - h), (x - w * .2, y - h)], '#b9b3a6', INK, 1.5)
    for k in (-1, 1):
        s.ring(x + k * w * .17, y - h - 20, w * .12, 4, INK, 1.5, '')
    s.rect(x - w / 2, y - h, w, h, colour, INK, 1.8, 6)
    for k in range(3):
        s.rect(x - w * .43 + k * w * .29, y - 24, w * .26, 18, '#fff', INK, 1.2, 2)


def shelf(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#2f3040')
    s.path('M300 12L40 296H600Z', fill='#fdf6de', opacity=.9)
    s.rect(0, 296, 700, 34, '#4a4438')
    for k in range(5):
        machine(s, 66 + 88 * k, 140)
    s.rect(20, 140, 444, 10, '#8a6a45', INK, 1.5)
    s.rect(590, 70, 92, 226, '#8a6a45', INK, 2, 3)
    s.dot(602, 190, '#f2b632', 5)
    s.text(636, 150, 5, '#fff', size=34)
    s.add(person('abel', 88, 322, .92, 1, 20))
    machine(s, 168, 316)
    s.add(person('oliver', 276, 314, 1.0, -1, -30), person('alice', 356, 312, 1.0, -1), cat(430, 314, .8, INK, -1))
    s.rect(500, 284, 60, 7, '#6b4a2c', INK, 1.5, 2)
    for x in (506, 554):
        s.line(x, 291, x, 312, '#6b4a2c', 5)
    s.add(person(FORSOLK, 530, 306, .9, -1))
    return s


def crate(t, num):
    s = Sheet(700, 330)
    s.rect(196, 52, 330, 226, PALE, GREY, 2, 8, .45)
    s.text(361, 310, t['crate'], bold=True)
    pair = '({}, {})'.format(*PAIR)
    s.text(70, 171, pair, BLUE, size=22, bold=True)
    for name, plate, y in (('S', S, 108), ('T', T, 222)):
        s.arrow(112, 165, 212, y, BLUE, 2.5)
        s.rect(222, y - 40, 76, 80, SAND, INK, 1.8, 6)
        s.text(260, y + 9, name, size=26, bold=True)
        for k, a in enumerate(run(plate, PAIR)):
            s.cell(332 + 44 * k, y - 18, 40, 36, num(a), BLUE, .15, bold=True)
        s.line(298, y, 328, y, INK, 2)
        s.arrow(466, y, 510, 165 + (-14 if y < 165 else 14), INK, 2.5)
    s.text(511, 173, '+', size=26, bold=True)
    s.arrow(528, 165, 546, 165, INK, 2.5)
    for k, a in enumerate(run(add(S, T), PAIR)):
        s.cell(554 + 46 * k, 145, 42, 40, num(a), ORANGE, .3, bold=True)
    return s


def wishes(t, num):
    s = Sheet(700, 330)
    p = s.plane(90, 268, 68, (0, 4), (0, 3), names=('x', 'y'), numbers=False)
    for x in range(5):
        s.text(p(x, 0)[0], 306, x, GREY, size=14)
        for y in range(4):
            if x == 0:
                s.text(60, p(0, y)[1] + 5, y, GREY, size=14)
            free = (x, y) in ((1, 0), (0, 1))
            hit = (x, y) == (1, 1)
            s.dot(*p(x, y), ORANGE if free else INK if hit else BLUE, 17, answer((x, y)))
    for y, colour, words in ((120, ORANGE, t['chosen']), (164, BLUE, t['follows'])):
        s.dot(500, y, colour, 12)
        s.text(522, y + 5, words, at='start')
    s.text(488, 218, '2x + 5y', at='start', size=20, bold=True)
    return s


def six(t, num):
    s = Sheet(700, 330)
    for (i, j), plate in UNITS.items():
        x, y = 54 + 230 * (i - 1), 16 + 160 * (j - 1)
        machine(s, x, y + 88)
        s.line(x + (12.9 if j == 2 else -12.9), y + 6, x - 22 + 22 * (i - 1), y + 73, ORANGE, 4)
        s.dot(x - 22 + 22 * (i - 1), y + 73, ORANGE, 6)
        s.text(x, y + 116, 'E' + '₁₂₃'[i - 1] + '₁₂'[j - 1], size=20, bold=True)
        s.matrix(x + 54, y, plate, 46, 40, lambda a, b, u=plate: (ORANGE, .4) if u[a][b] else ('#fff', 1))
    return s


def desk(t, num):
    s = Sheet(700, 330)
    for j, (x, name) in enumerate(((250, t['voice']), (400, t['horn']))):
        s.text(x, 22, f'{j + 1}: {name}', bold=True)
        s.rect(x - 8, 32, 16, 26, GREY, INK, 1.5, 8)
        s.line(x, 58, x, 300, BLUE, 3)
    for i, row in enumerate(S):
        y = 100 + 84 * i
        s.arrow(180, y, 526, y, GREY, 2.5)
        s.path(f'M536 {y - 10}h14l18 -14v48l-18 -14h-14z', SAND, INK, 1.8)
        s.text(580, y + 6, t['speaker'].format(i + 1), at='start', size=15)
        for x, a in zip((250, 400), row, strict=True):
            s.dot(x, y, ORANGE if a else '#fff', 24)
            s.ring(x, y, 24, colour=INK, width=2, dash='')
            s.text(x, y + 7, a, '#fff' if a else INK, size=20, bold=True)
    return s


def endless(t, num):
    s = Sheet(700, 210)
    for k, name in enumerate(('1', 'x', 'x²', 'x³', 'x⁴', 'x⁵', 'x⁶', 'x⁷')):
        s.text(228 + 54 * k, 26, name, GREY, bold=True)
    for r, (name, row, colour) in enumerate(((t['list1'], read(at(1), 8), BLUE), (t['mix'], [3, -1, 2, 5, 0, 0, 0, 0], ORANGE))):
        y = 42 + 76 * r
        s.text(12, y + 30, name, at='start', size=15, bold=True)
        for k, a in enumerate(row):
            s.cell(204 + 54 * k, y, 48, 48, num(a), colour if a else PALE, .25 if a else .5, INK if a else GREY, bold=bool(a))
        s.text(654, y + 30, '...', GREY, size=20, bold=True)
    s.text(534, 194, t['zeros'], GREY, size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((shelf, crate, wishes, six, desk, endless, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
