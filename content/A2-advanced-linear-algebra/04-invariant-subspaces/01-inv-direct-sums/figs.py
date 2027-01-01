"""The seven pictures of A2 4.1, drawn from the addresses in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HOME, RAMPS, SLIPS, walk

GREEN = '#3f7f5f'  # the third corridor; its letter always stands beside it
LAMP = '#e8c24a'
TEXT = {
    'en': dict(
        ab='with A and B', ac='with A and C', slip='slip', lamp='lamp', place='the fitter', and_='and', sep=', ', up='height', right='right', forward='forward',
        reach='reached so far', line='a line', plane='a plane', space='all of space', new='new', same='nothing new', floor='On the floor', shaft='In the shaft',
        first='first ramp', second='second ramp', third='third ramp', drawer='the drawer of slips', hall='places in the hall', walk='the walk',
        start=('Some subspaces', 'through the lamp'), choose='choose one test', yes='yes', no='no',
        tests=[('At the lamp', 'the only walk home is', 'to stand still?'), ('One by one', 'does each new one leave', 'what the old ones reach?'),
               ('Count (finite sizes)', 'the sizes add up to the size', 'of what is reached?')],
        ends=[('Direct', 'one slip for each place'), ('Not direct', 'places with many slips')],
        titles=['Two floor plans with the place (3, 2): on the left 3 steps along A and 2 along B, on the right 1 step along A and 2 along C',
                'Three corridors through the lamp and two walks from the lamp to the place (1, 1)',
                'A triangle: one step along A, one along B and one backwards along C, back to the lamp',
                'Three ramps in space, and the walk with one step along each of them from the lamp to (3, 2, 1)',
                'Two rows of three boxes: in space the reached part grows from a line to a plane to all of space, on the floor it stays a plane at the third step',
                'Slips on the left and places on the right: four slips with arrows to (3, 2) and two with arrows to (1, 1)',
                'Some subspaces, then one of three tests: at the lamp, one by one, or count. Yes leads to direct, no leads to not direct']),
    'vi': dict(
        ab='theo A và B', ac='theo A và C', slip='giấy ghi', lamp='đèn', place='bác thợ', and_='và', sep='; ', up='độ cao', right='sang phải', forward='tới trước',
        reach='phần đã tới được', line='đường thẳng', plane='mặt phẳng', space='cả không gian', new='có chỗ mới', same='không có gì mới', floor='Trên mặt sàn', shaft='Trong giếng thang',
        first='đường dốc 1', second='đường dốc 2', third='đường dốc 3', drawer='ngăn kéo đựng giấy', hall='các chỗ trong phòng', walk='chuyến đi',
        start=('Vài không gian con', 'cùng qua ngọn đèn'), choose='chọn một cách thử', yes='có', no='không',
        tests=[('Hỏi ở chân đèn', 'muốn về đèn thì chỉ có', 'cách đứng yên?'), ('Thêm dần', 'đường mới có ra khỏi nơi', 'các đường cũ tới được?'),
               ('Đếm (cỡ hữu hạn)', 'tổng các cỡ bằng cỡ', 'của nơi tới được?')],
        ends=[('Trực tiếp', 'mỗi chỗ một mẩu giấy'), ('Không trực tiếp', 'có chỗ nhiều mẩu giấy')],
        titles=['Hai sơ đồ mặt sàn có chỗ (3; 2): bên trái đi 3 bước dọc A và 2 bước dọc B, bên phải đi 1 bước dọc A và 2 bước dọc C',
                'Ba hành lang chạy qua ngọn đèn và hai chuyến đi từ đèn tới chỗ (1; 1)',
                'Một tam giác: một bước dọc A, một bước dọc B, lùi một bước dọc C rồi về lại đèn',
                'Ba đường dốc trong không gian và chuyến đi mỗi đường một bước, từ đèn tới (3; 2; 1)',
                'Hai hàng, mỗi hàng ba ô: trong không gian phần tới được lớn dần từ đường thẳng, mặt phẳng đến cả không gian, còn trên mặt sàn thì bước thứ ba vẫn là mặt phẳng',
                'Bên trái là các mẩu giấy, bên phải là các chỗ: bốn mẩu giấy cùng dẫn tới (3; 2), hai mẩu giấy cùng dẫn tới (1; 1)',
                'Vài không gian con, rồi một trong ba cách thử: hỏi ở chân đèn, thêm dần, hoặc đếm. Có thì trực tiếp, không thì không trực tiếp']),
}


def name(t, v):
    return '(' + t['sep'].join(str(x).replace('-', '\u2212') for x in v) + ')'


def lamp(s, x, y, r=9):
    s.dot(x, y, LAMP, r)
    s.ring(x, y, r + 4, colour=LAMP, width=2, dash='2 4')


def strip(s, p, v, a, b, colour, width=15):
    """A corridor: a wide pale strip along the vector v from a times v to b times v."""
    (x1, y1), (x2, y2) = p(a * v[0], a * v[1]), p(b * v[0], b * v[1])
    s.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{colour}" stroke-width="{width}" stroke-opacity=".22"/>')


def two_plans(t, num):
    s = Sheet(700, 330)
    for x0, words, other, slip, colour in ((60, t['ab'], (0, 1), (3, 2), ORANGE), (410, t['ac'], (1, 1), (1, 2), GREEN)):
        p = s.plane(x0, 270, 62, (0, 4), (0, 3))
        strip(s, p, (1, 0), 0, 4, BLUE)
        strip(s, p, other, 0, 3, colour)
        a = p(slip[0], 0)
        s.arrow(*p(0, 0), *a, BLUE, 4, head=14)
        s.arrow(*a, *p(3, 2), colour, 4, head=14)
        s.text(p(4, 0)[0] - 4, 262, 'A', bold=True)
        end = p(3 * other[0], 3 * other[1])
        s.text(end[0] + (-16 if other[0] else 16), end[1] + (4 if other[0] else -2), 'C' if other[0] else 'B', bold=True)
        s.dot(*p(3, 2), INK, 6)
        s.text(p(3, 2)[0] + 14, p(3, 2)[1] + 5, name(t, (3, 2)), at='start', bold=True)
        lamp(s, *p(0, 0))
        s.text(x0 + 135, 28, f"{words}: {slip[0]} {t['and_']} {slip[1]}", size=17, bold=True)
    return s


def three_corridors(t, num):
    s = Sheet(700, 420)
    p = s.plane(270, 265, 122, (-1, 2), (-1, 1), numbers=False, grid=False)
    for v, colour, a, b in (((1, 0), BLUE, -1.2, 2.5), ((0, 1), ORANGE, -1.1, 1.75), ((1, 1), GREEN, -1.1, 1.75)):
        strip(s, p, v, a, b, colour, 22)
    for word, x, y in (('A', 2.62, -.05), ('B', 0, 1.88), ('C', 1.88, 1.8)):
        s.text(*p(x, y), word, bold=True, size=18)
    s.arrow(*p(0, -.05), *p(1, -.05), BLUE, 4, head=14)
    s.arrow(*p(1.03, 0), *p(1.03, .93), ORANGE, 4, head=14)
    s.arrow(*p(0, 0), *p(.96, .96), GREEN, 4, head=14)
    s.dot(*p(1, 1), INK, 9)
    s.text(p(1, 1)[0] + 20, p(1, 1)[1] + 20, f"{t['place']} {name(t, (1, 1))}", at='start', bold=True)
    s.text(p(1, 0)[0] + 16, p(0, .45)[1], f"{t['slip']} 1{t['sep']}1{t['sep']}0", at='start')
    x, y = p(.56, .56)  # along the green arrow, so that it cannot be taken for a label of corridor B
    s.add(f'<g transform="translate({x - 13:.1f} {y - 13:.1f}) rotate(-45)">')
    s.text(0, 0, f"{t['slip']} 0{t['sep']}0{t['sep']}1", size=15)
    s.add('</g>')
    lamp(s, *p(0, 0), 11)
    s.text(p(0, 0)[0] - 20, p(0, 0)[1] + 32, t['lamp'], at='end')
    return s


def round_walk(t, num):
    s = Sheet(700, 330)
    p = s.plane(210, 265, 200, (0, 1), (0, 1), numbers=False, grid=False)
    assert walk(HOME, ((1, 0), (0, 1), (1, 1))) == (0, 0)
    s.arrow(*p(.05, 0), *p(1, 0), BLUE, 5, head=16)
    s.arrow(*p(1, .02), *p(1, 1), ORANGE, 5, head=16)
    s.arrow(*p(.98, .98), *p(.05, .05), GREEN, 5, head=16)
    s.text(p(.5, 0)[0], 290, 'A: 1', bold=True)
    s.text(p(1, .5)[0] + 16, p(1, .5)[1], 'B: 1', at='start', bold=True)
    s.text(p(.45, .5)[0] - 12, p(.5, .52)[1], 'C: \u22121', at='end', bold=True)
    s.dot(*p(1, 0), INK, 5)
    s.text(p(1, 0)[0] + 18, 288, name(t, (1, 0)), at='start', size=15)
    s.dot(*p(1, 1), INK, 5)
    s.text(p(1, 1)[0] + 14, p(1, 1)[1] + 5, name(t, (1, 1)), at='start', size=15)
    lamp(s, *p(0, 0), 11)
    s.text(p(0, 0)[0] - 24, 285, t['lamp'], at='end')
    s.text(620, 150, '1 + 0 \u2212 1 = 0', at='end', size=15)
    s.text(620, 178, '0 + 1 \u2212 1 = 0', at='end', size=15)
    return s


def ramps(t, num):
    s = Sheet(700, 340)

    def at(v):  # an oblique view: the forward direction goes up to the right, at a reduced length
        x, y, z = v
        return 110 + 108 * x + 52 * y, 290 - 40 * y - 124 * z

    s.line(*at((4, 0, 0)), *at((4, 2, 0)), PALE, 1)
    s.line(*at((0, 2, 0)), *at((4, 2, 0)), PALE, 1)
    for v, word, dx, dy, side in (((4.1, 0, 0), t['right'], 0, 22, 'middle'), ((0, 2.6, 0), t['forward'], 6, -8, 'middle'), ((0, 0, 1.6), t['up'], 0, -8, 'middle')):
        s.arrow(*at((0, 0, 0)), *at(v), GREY, 1.5, head=8)
        x, y = at(v)
        s.text(x + dx, y + dy, word, size=15, at=side)
    for i in (1, 2, 3):
        x, y = at((i, 0, 0))
        s.text(x, y + 20, i, GREY, size=14)
    x, y = at((0, 0, 1))
    s.text(x - 10, y + 5, 1, GREY, at='end', size=14)
    here = (0, 0, 0)
    for v, colour, word, dx, dy in zip(RAMPS, (BLUE, ORANGE, GREEN), (t['first'], t['second'], t['third']), (0, -8, -14), (42, -12, -4), strict=True):
        there = tuple(a + b for a, b in zip(here, v, strict=True))
        a, b = at(here), at(there)
        s.arrow(*a, *b, colour, 4, head=14)
        s.text((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, word, size=15, bold=True, at='middle' if not dx else 'end')
        here = there
    top, foot = at(here), at((3, 2, 0))
    s.line(*top, *foot, GREY, 1.5, '4 5')
    s.dot(*foot, GREY, 4)
    s.dot(*top, INK, 7)
    s.text(top[0] - 14, top[1] - 8, name(t, here), at='end', bold=True)
    lamp(s, *at((0, 0, 0)))
    return s


def growing(t, num):
    s = Sheet(700, 330)
    for row, (head, last, note) in enumerate(((t['shaft'], t['space'], t['new']), (t['floor'], t['plane'], t['same']))):
        y = 44 + row * 155
        s.text(14, y - 14, f"{head}: {t['reach']}", at='start', bold=True)
        for k, (word, colour, letter) in enumerate(((t['line'], BLUE, '1' if not row else 'A'), (t['plane'], ORANGE, '2' if not row else 'B'), (last, GREEN, '3' if not row else 'C'))):
            x, fine = 14 + k * 236, not (row and k == 2)
            s.rect(x, y, 190, 96, SAND, INK if fine else GREY, r=8)
            s.dot(x + 26, y + 26, colour, 14, letter)
            s.text(x + 95, y + 58, word, bold=True)
            s.text(x + 95, y + 82, t['new'] if fine else note, size=14)
            if k < 2:
                s.arrow(x + 196, y + 48, x + 230, y + 48, INK, 2)
    return s


def drawer(t, num):
    s = Sheet(700, 360)
    s.text(150, 28, t['drawer'], bold=True)
    s.text(560, 28, t['hall'], bold=True)
    s.text(355, 28, t['walk'], size=15)
    slips = [*SLIPS, (1, 1, 0), (0, 0, 1)]
    ends = {(3, 2): 122, (1, 1): 292}
    for i, slip in enumerate(slips):
        y = 48 + i * 48 + (18 if i > 3 else 0)
        colour = BLUE if i < 4 else ORANGE
        s.rect(60, y, 180, 38, colour, colour, r=5, opacity=.14)
        s.text(150, y + 25, t['sep'].join(str(v).replace('-', '\u2212') for v in slip))
        place = walk(slip, ((1, 0), (0, 1), (1, 1)))
        s.arrow(246, y + 19, 498, ends[place], colour, 2)
    for place, y in ends.items():
        s.dot(512, y, INK, 7)
        s.text(530, y + 6, name(t, place), at='start', bold=True, size=18)
    return s


def road(t, num):
    s = Sheet(700, 330)
    s.rect(12, 131, 150, 68, SAND, INK, r=9)
    s.text(87, 160, t['start'][0], bold=True, size=15)
    s.text(87, 182, t['start'][1], size=14)
    s.arrow(166, 165, 190, 165, INK, 2)
    s.rect(196, 14, 262, 302, 'none', GREY, r=12)
    s.text(327, 38, t['choose'], GREY, size=15)
    for i, (title, first, second) in enumerate(t['tests']):
        y = 50 + 88 * i
        s.rect(210, y, 234, 78, SAND, INK, r=9)
        s.text(327, y + 24, title, bold=True, size=15)
        s.text(327, y + 46, first, size=14)
        s.text(327, y + 65, second, size=14)
    for y, word, colour, (title, line) in ((88, t['yes'], BLUE, t['ends'][0]), (242, t['no'], ORANGE, t['ends'][1])):
        s.arrow(462, y, 510, y, colour, 2.5)
        s.text(485, y - 9, word, colour, bold=True, size=15)
        s.rect(516, y - 34, 172, 68, colour, colour, r=9, opacity=.14)
        s.text(602, y - 5, title, bold=True)
        s.text(602, y + 17, line, size=14)
    return s


def draw(lang, t, num):
    pictures = (two_plans, three_corridors, round_walk, ramps, growing, drawer, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
