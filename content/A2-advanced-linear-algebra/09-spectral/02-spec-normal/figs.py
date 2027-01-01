"""The eight pictures of A2 9.2. Machines, partners and lengths come from sums.py."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BLOCKS, EIGHT, KNOCKS, SHEAR, SPREAD, flip, run, size

TEXT = {
    'en': dict(
        machine='machine', partner='partner', push='push', start='before', first='machine first', other='partner first',
        length='length of the answer', dial=['dial 7', 'dial 8', 'both'], normal='normal', bad='not normal',
        dials=['dials 1, 2, 3', 'dial 4', 'dials 5, 6', 'dials 7, 8'],
        knock='The same push', knock2='on machine and partner', ask='Equal lengths', ask2='each dial, each pair?', yes='yes', no='no',
        good='A*A = AA*', order='the order does not matter', wrong='A*A and AA* differ', one='one failing knock is enough',
        titles=['A bench with squares. The bread stays on the place (1, 0) under the machine and goes to (1, 1) with the partner',
                'A square, the same square pushed over to the right, and the same square pushed up',
                'From (1, 0) the upper way goes over (1, 0) to (1, 1), the lower way over (1, 1) to (2, 1)',
                'Two closed curves around the middle, one long to the upper right and flat, the other one steep. They cross in four directions',
                'The push (1, 0) as a black arrow, the answer (1, 1) above it in blue and the answer (1, −1) below it in orange',
                'A plate of eight rows and eight columns with four blocks on the diagonal',
                'Six bars in three pairs: 1 and 1, 2 and 2, 1 and 5',
                'A plan: the same push on both machines, a question about equal lengths, and two results']),
    'vi': dict(
        machine='cỗ máy', partner='máy bạn', push='cú đẩy', start='lúc đầu', first='cỗ máy đi trước', other='máy bạn đi trước',
        length='độ dài câu trả lời', dial=['mặt số 7', 'mặt số 8', 'cả hai'], normal='chuẩn tắc', bad='không chuẩn tắc',
        dials=['mặt số 1, 2, 3', 'mặt số 4', 'mặt số 5, 6', 'mặt số 7, 8'],
        knock='Cùng một cú đẩy', knock2='cho máy và máy bạn', ask='Dài bằng nhau?', ask2='từng mặt số, từng cặp', yes='bằng', no='không bằng',
        good='A*A = AA*', order='thứ tự không ảnh hưởng', wrong='A*A khác AA*', one='một cú không khớp là đủ',
        titles=['Mặt bàn kẻ ô. Cỗ máy để bánh ở ô (1, 0), còn máy bạn chuyển bánh đến ô (1, 1)',
                'Một hình vuông, hình ấy bị xô sang phải, và hình ấy bị đẩy lên trên',
                'Từ (1, 0), lối trên đi qua (1, 0) đến (1, 1), lối dưới đi qua (1, 1) đến (2, 1)',
                'Hai đường cong khép kín quanh tâm, một đường dài về phía trên bên phải và dẹt, đường kia dốc đứng. Chúng cắt nhau ở bốn hướng',
                'Cú đẩy (1, 0) là mũi tên đen, câu trả lời (1, 1) màu xanh ở trên, câu trả lời (1, −1) màu cam ở dưới',
                'Tấm biển tám hàng tám cột với bốn khối trên đường chéo',
                'Sáu thanh xếp thành ba cặp: 1 và 1, 2 và 2, 1 và 5',
                'Sơ đồ: cùng một cú đẩy cho hai máy, câu hỏi về độ dài, và hai kết luận']),
}
PARTNER = flip(SHEAR)


def bread(t, num):
    s = Sheet(700, 330)
    p = s.plane(130, 270, 95, (0, 4), (0, 2), num=num)
    x, y = p(1, 0)
    for (a, b), opacity in (((1, 0), 1), ((1, 1), .55)):
        s.rect(p(a, b)[0] - 30, p(a, b)[1] - 15, 60, 30, SAND, INK, 2, 12, opacity)
    s.path(f'M {x - 14:.1f} {y - 20:.1f} C {x - 62:.1f} {y - 84:.1f} {x - 118:.1f} {y - 16:.1f} {x - 40:.1f} {y - 5:.1f}', 'none', BLUE, 2.5)
    s.arrow(x - 48, y - 7, x - 32, y - 3, BLUE, 2.5)
    s.text(x - 53, y - 62, t['machine'], BLUE, size=15)
    s.arrow(x, y - 20, x, p(1, 1)[1] + 18, ORANGE, 3)
    s.text(x + 14, (y + p(1, 1)[1]) / 2 + 6, t['partner'], ORANGE, 'start', 15)
    s.text(x + 40, p(1, 1)[1] - 14, '(1, 1)', at='start', size=15, bold=True)
    s.text(x + 40, y - 14, '(1, 0)', at='start', size=15, bold=True)
    return s


def two_pushes(t, num):
    s, u = Sheet(700, 250), 78
    corners = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for x, m, colour, word in ((60, [[1, 0], [0, 1]], INK, t['start']), (260, SHEAR, BLUE, t['machine']), (535, PARTNER, ORANGE, t['partner'])):
        places = [(x + u * run(m, c)[0], 190 - u * run(m, c)[1]) for c in corners]
        s.poly([(x + u * a, 190 - u * b) for a, b in corners], 'none', GREY, 1.2)
        s.poly(places, colour if colour != INK else PALE, colour, 2.5, .3 if colour != INK else 1)
        s.dot(*places[2], colour, 5)
        s.text(x + u / 2, 225, word, size=15, bold=True)
    return s


def ways(t, num):
    s = Sheet(700, 260)
    lines = ((70, t['first'], [('A', BLUE), ('A*', ORANGE)], [run(SHEAR, (1, 0)), run(PARTNER, run(SHEAR, (1, 0)))]),
             (190, t['other'], [('A*', ORANGE), ('A', BLUE)], [run(PARTNER, (1, 0)), run(SHEAR, run(PARTNER, (1, 0)))]))
    s.rect(40, 105, 100, 50, PALE, INK, r=8)
    s.text(90, 136, '(1, 0)', size=18, bold=True)
    for y, word, steps, places in lines:
        x = 90
        s.text(415, y - 42 if y < 100 else y + 50, word, size=15)
        for k, ((name, colour), place) in enumerate(zip(steps, places, strict=True)):
            target = 320 + 230 * k
            start = (146, 118 if y < 100 else 142) if k == 0 else (x + 56, y)
            s.arrow(*start, target - 58, y, colour, 3)
            s.text((start[0] + target - 58) / 2, (start[1] + y) / 2 - 12 if y < 100 or k else (start[1] + y) / 2 + 24, name, size=16, bold=True)
            s.rect(target - 50, y - 25, 100, 50, SAND, INK, r=8)
            s.text(target, y + 6, f'({place[0]}, {place[1]})', size=18, bold=True)
            x = target
    return s


def lengths(t, num):
    s = Sheet(700, 440)
    p = s.plane(270, 226, 95, (-2, 2), (-2, 2), num=num)
    for m, colour, width in ((SHEAR, BLUE, 3), (PARTNER, ORANGE, 3)):
        path = []
        for k in range(181):
            a = 2 * pi * k / 180
            r = size(run(m, (cos(a), sin(a)))) ** .5
            path.append(p(r * cos(a), r * sin(a)))
        s.curve(path, colour, width)
    for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        r = size(run(SHEAR, (a, b))) ** .5 / 2
        s.dot(*p(a * r, b * r), INK, 5)
        s.line(*p(0, 0), *p(a * r, b * r), GREY, 1.5, '6 5')
    for k, (colour, word) in enumerate(((BLUE, t['machine']), (ORANGE, t['partner']))):
        s.line(500, 170 + 34 * k, 540, 170 + 34 * k, colour, 3)
        s.text(552, 175 + 34 * k, word, at='start', size=15)
    for (a, b), at in (((1, 1), 'start'), ((1, -1), 'start'), ((-1, 1), 'end'), ((-1, -1), 'end')):
        r = size(run(SHEAR, (a, b))) ** .5 / 2
        s.text(p(a * r, b * r)[0] + 16 * a, p(a * r, b * r)[1] - 6 * b + 5, num(round(r * 2 ** .5, 2)), at=at, size=14, bold=True)
    return s


def spread(t, num):
    s = Sheet(700, 370)
    p = s.plane(240, 185, 120, (-1, 2), (-1, 1), num=num)
    up, down = run(SPREAD, (1, 0)), run(flip(SPREAD), (1, 0))
    s.arrow(*p(0, 0), *p(*up), BLUE, 4)
    s.arrow(*p(0, 0), *p(*down), ORANGE, 4)
    s.arrow(*p(0, 0), *p(1, 0), INK, 4)
    s.arc(*p(0, 0), 46, 0, 45, BLUE, 2)
    s.arc(*p(0, 0), 46, -45, 0, ORANGE, 2)
    s.text(p(1, 0)[0] + 12, p(1, 0)[1] - 10, t['push'] + ' (1, 0)', at='start', size=15)
    s.text(p(1, 1)[0] + 12, p(1, 1)[1] + 20, t['machine'] + ' (1, 1)', BLUE, 'start', 15)
    s.text(p(1, -1)[0] + 12, p(1, -1)[1] - 10, t['partner'] + ' (1, −1)', ORANGE, 'start', 15)
    assert hypot(*up) == hypot(*down)
    return s


def plate(t, num):
    s = Sheet(700, 370)
    rows = [['' for _ in range(8)] for _ in range(8)]
    room = {}
    for k, (dials, _) in enumerate(BLOCKS):
        for a in dials:
            for b in dials:
                room[a - 1, b - 1] = k
                rows[a - 1][b - 1] = num(EIGHT[a - 1][b - 1])
    colours = [(BLUE, .35), (GREY, .35), (ORANGE, .4), (SAND, 1)]
    s.matrix(60, 14, rows, 42, 38, lambda i, j: colours[room[i, j]] if (i, j) in room else ('#fff', 1))
    y = [14 + 43 * 1.5, 14 + 43 * 3.5, 14 + 43 * 5, 14 + 43 * 7]
    for k, word in enumerate(t['dials']):
        s.rect(480, y[k] - 10, 20, 20, colours[k][0], INK, 1, 3, colours[k][1])
        s.text(512, y[k] + 5, word, at='start', size=15)
    return s


def last(t, num):
    s, m = Sheet(700, 300), BLOCKS[3][1]
    for k, knock in enumerate(KNOCKS):
        y = 40 + 78 * k
        s.text(140, y + 32, t['dial'][k], at='end', bold=True)
        for j, (plate_, colour) in enumerate(((m, BLUE), (flip(m), ORANGE))):
            value = size(run(plate_, knock))
            s.rect(160, y + 28 * j, 84 * value, 24, colour, r=3, opacity=.75)
            s.text(160 + 84 * value + 12, y + 28 * j + 18, num(value), at='start', bold=True)
    for k, (colour, word) in enumerate(((BLUE, t['machine']), (ORANGE, t['partner']))):
        s.rect(200 + 180 * k, 272, 16, 16, colour, r=3, opacity=.75)
        s.text(224 + 180 * k, 285, word, at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 246)

    def box(x, y, w, a, b, fill):
        s.rect(x, y, w, 68, fill, INK, r=10)
        s.text(x + w / 2, y + 29, a, size=16, bold=True)
        s.text(x + w / 2, y + 52, b, size=14)
    box(12, 92, 190, t['knock'], t['knock2'], SAND)
    box(240, 92, 190, t['ask'], t['ask2'], SAND)
    box(488, 32, 200, t['good'], t['order'], '#c9daee')
    box(488, 154, 200, t['wrong'], t['one'], '#f6dcc2')
    s.arrow(204, 126, 236, 126, INK, 2)
    s.arrow(432, 112, 484, 74, INK, 2)
    s.arrow(432, 140, 484, 180, INK, 2)
    s.text(450, 84, t['yes'], size=15)
    s.text(450, 180, t['no'], size=15, at='end' if len(t['no']) > 3 else 'middle')
    s.text(588, 24, t['normal'], size=14)
    s.text(588, 146, t['bad'], size=14)
    return s


def draw(lang, t, num):
    pictures = (bread, two_pushes, ways, lengths, spread, plate, last, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
