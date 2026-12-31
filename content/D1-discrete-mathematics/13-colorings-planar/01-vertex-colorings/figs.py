"""The pictures of D1 13.1: the painter at the school, and the graph of the six exams."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EXAMS, MORNINGS, RING, SHARED, bucket, chart, painter, ring, spot

TEXT = {
    'en': dict(
        exams=dict(M='mathematics', P='physics', C='chemistry', B='biology', H='history', D='drawing'), room='great room', exam='Exams',
        days=['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], small=['a line', 'all joined', 'a square', 'wrong'], days4=['Monday', 'Tuesday', 'Wednesday', 'Thursday'],
        two='two chosen', three='three chosen', full='all joined: 3', free='no line: 2',
        road=[('A dot', 'one exam'), ('A line', 'a common pupil'), ('A paint', 'one morning'), ('Four paints', 'a plan shows it'), ('Not three', 'the ring of five'), ('χ = 4', 'both together')],
        titles=['A painter with a paper hat stands beside five buckets. Two children look at a list of six exams on a door',
                'Mathematics in the middle with lines to five other exams, which stand in a ring around it',
                'Two joined dots with two paints, three joined dots with three, a square with two, and a square where two lines have the same paint at both ends',
                'The six exams with paints: physics and biology red, chemistry and history white, drawing blue, mathematics yellow',
                'Two rings of five dots. In the first two dots are chosen that are not neighbours. In the second three are chosen, and two of them are neighbours',
                'The six exams twice. First mathematics, physics and chemistry are marked, which are all joined. Then physics and biology are marked, which have no line',
                'Six boxes: a dot is an exam, a line is a common pupil, a paint is a morning, four paints are enough, three are not, so the number is four']),
    'vi': dict(
        exams=dict(M='Toán', P='Lý', C='Hóa', B='Sinh', H='Sử', D='Vẽ'), room='phòng lớn', exam='Lịch thi',
        days=['T2', 'T3', 'T4', 'T5', 'T6', 'T7'], small=['một đường', 'nối hết', 'hình vuông', 'sai'], days4=['thứ Hai', 'thứ Ba', 'thứ Tư', 'thứ Năm'],
        two='chọn hai', three='chọn ba', full='nối hết với nhau: 3', free='không có đường nối: 2',
        road=[('Một chấm', 'một môn thi'), ('Một đường', 'có học trò chung'), ('Một màu', 'một buổi sáng'), ('Bốn màu', 'có lịch thi làm chứng'), ('Không thể ba', 'vì vòng năm môn'), ('χ = 4', 'nhờ cả hai điều')],
        titles=['Bác thợ sơn đội mũ giấy đứng cạnh năm thùng sơn. Hai bạn nhỏ nhìn tờ lịch sáu môn thi trên cửa',
                'Môn Toán ở giữa có đường nối với năm môn kia, năm môn ấy đứng thành một vòng xung quanh',
                'Hai chấm nối nhau với hai màu, ba chấm nối hết với ba màu, hình vuông với hai màu, và một hình vuông có hai đường mà hai đầu cùng màu',
                'Sáu môn thi đã có màu: Lý và Sinh đỏ, Hóa và Sử trắng, Vẽ xanh, Toán vàng',
                'Hai vòng năm chấm. Ở vòng thứ nhất chọn hai chấm không cạnh nhau. Ở vòng thứ hai chọn ba chấm, và có hai chấm cạnh nhau',
                'Đồ thị sáu môn thi vẽ hai lần. Lần đầu đánh dấu Toán, Lý, Hóa, ba môn nối hết với nhau. Lần sau đánh dấu Lý và Sinh, hai môn không có đường nối',
                'Sáu ô: chấm là môn thi, đường là học trò chung, màu là buổi sáng, bốn màu là đủ, ba màu thì không, nên con số là bốn']),
}


def wheel(x, y, r):
    """The places of the exams: mathematics in the middle, physics at the top, then with the clock."""
    return {'M': (x, y)} | {d: (x + r * sin(2 * pi * i / 5), y - r * cos(2 * pi * i / 5)) for i, d in enumerate(RING)}


def names(s, places, t, x, y, r=17, size=16):
    """The name of each exam outside the ring."""
    for d, (a, b) in places.items():
        if d == 'M':
            wide = .55 * size * len(t['exams'][d]) + 4
            s.rect(a - wide / 2, b + r + 5, wide, size + 5, '#fff')
            s.text(a, b + r + 5 + size, t['exams'][d], bold=True, size=size)
        elif abs(a - x) < 5:
            s.text(a, b - r - 9, t['exams'][d], bold=True, size=size)
        else:
            s.text(a + (r + 8) * (1 if a > x else -1), b + (6 if b < y else 16), t['exams'][d], at='start' if a > x else 'end', bold=True, size=size)


def scene(lang, t):
    s = Sheet(700, 300)
    s.rect(328, 34, 194, 230, '#dcd3bf', INK, 2)
    s.rect(342, 50, 166, 214, '#b98a55', INK, 2)
    s.text(425, 26, t['room'], bold=True)
    s.rect(356, 66, 138, 150, '#fffdf5', INK, 1.5)
    s.text(425, 88, t['exam'], bold=True)
    for i, d in enumerate(EXAMS):
        s.text(364, 109 + 18.5 * i, t['days'][i], at='start', size=14)
        s.text(400, 109 + 18.5 * i, t['exams'][d], at='start', size=14)
    s.line(20, 264, 680, 264, INK, 2)
    s.add(painter(292, 264, 1.05, 1, 12))
    for k in range(1, 6):
        bucket(s, 44 + 44 * (k - 1), 262, k, lang, .85)
    s.add(kit.person('alice', 560, 264, 1.0, -1, 20), kit.person('oliver', 620, 264, 1.0, -1, -40), kit.cat(662, 262, .8))
    s.save('01', lang, t['titles'][0])


def small(s, lang, x, places, lines, paint, words, bad=()):
    at = {d: (x + a, 78 + b) for d, (a, b) in places.items()}
    chart(s, at, lines, lang, paint)
    for a, b in bad:
        s.line(*at[a], *at[b], INK, 8)
    for d in at if bad else ():
        spot(s, *at[d], paint[d], lang)
    s.text(x, 176, words, bold=True)


def draw(lang, t, num):
    scene(lang, t)

    s = Sheet(700, 330)
    at = wheel(350, 185, 125)
    chart(s, at, SHARED, lang)
    names(s, at, t, 350, 185)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 200)
    box = dict(a=(-42, -42), b=(42, -42), c=(42, 42), d=(-42, 42))
    small(s, lang, 90, dict(a=(-42, 0), b=(42, 0)), [('a', 'b')], dict(a=1, b=2), t['small'][0])
    small(s, lang, 262, dict(a=(0, -42), b=(46, 36), c=(-46, 36)), ring('abc'), dict(a=1, b=2, c=3), t['small'][1])
    small(s, lang, 434, box, ring('abcd'), dict(a=1, b=2, c=1, d=2), t['small'][2])
    s.line(520, 20, 520, 184, GREY, 1.5, '6 5')
    small(s, lang, 612, box, ring('abcd'), dict(a=1, b=1, c=2, d=2), t['small'][3], [('a', 'b'), ('c', 'd')])
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 330)
    at = wheel(250, 185, 125)
    chart(s, at, SHARED, lang, MORNINGS)
    names(s, at, t, 250, 185)
    for k, day in enumerate(t['days4'], 1):
        spot(s, 548, 80 + 52 * (k - 1), k, lang)
        s.text(576, 86 + 52 * (k - 1), day, at='start')
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 280)
    for x, chosen, words in ((180, 'PB', t['two']), (520, 'PBH', t['three'])):
        at = {d: p for d, p in wheel(x, 135, 88).items() if d != 'M'}
        chart(s, at, ring(RING), lang)
        near = [e for e in ring(RING) if e[0] in chosen and e[1] in chosen]
        for a, b in near:
            s.line(*at[a], *at[b], INK, 8)
        for d in at:
            s.dot(*at[d], ORANGE if d in chosen else SAND, 17)
            s.ring(*at[d], 17, colour=INK, width=2, dash='')
            if d in chosen:
                s.path(f'M{at[d][0] - 7:.1f} {at[d][1]:.1f}l5 6l9 -12', stroke='#fff', width=3.5)
        s.text(x, 262, words, bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 330)
    for x, chosen, words in ((172, 'MPC', t['full']), (516, 'PB', t['free'])):
        at = wheel(x, 165, 80)
        chart(s, at, SHARED, lang, colour='#b5b5b5')
        for a, b in SHARED:
            if a in chosen and b in chosen:
                s.line(*at[a], *at[b], INK, 5)
        for d in at:
            s.dot(*at[d], BLUE if d in chosen else PALE, 17)
            s.ring(*at[d], 17, colour=INK, width=2 if d in chosen else 1, dash='')
        names(s, at, t, x, 165, size=14)
        s.text(x, 312, words, bold=True)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
