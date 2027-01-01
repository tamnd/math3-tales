"""The six pictures of A2 5.7: a clean cut, a cut in the wrong place, and the cut that the rooms show."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import A, C, N, N3, S3, go

TEXT = {
    'en': dict(
        double='a doubling', dies='dies after 2 beats', first='first', start='push', end='end', same='not the same', x='dial 1', y='dial 2', once='times 1', twice='times 2', good='only multiplies', gone='dies',
        room2='room of 2', room3='room of 3', road=[('Recipe in factors', '(x − 2)² (x − 3)'), ('Rooms', 'one for each number'), ('S', 'the number of the room'), ('N', 'the rest, it dies')], note='two recipes in A, so SN = NS',
        titles=['Oliver holds scissors. Beside him the plate 2 1 over 0 2 as the sum of 2 0 over 0 2 and 0 1 over 0 0',
                'The push (0, 1) goes through N and then D to (1, 0), or through D and then N to (2, 0)',
                'A plane with the lines of (1, 0) and (1, 1). On the first a beat is times 1, on the second times 2',
                'The plate A as the sum of S and N. The 1 at the right belongs to S, the 1 in the middle to N',
                'Four boxes: recipe in factors, rooms, S, N',
                'The cat Euclid sits between the two halves of a paper collar']),
    'vi': dict(
        double='nhân đôi', dies='tắt sau 2 nhịp', first='trước', start='cú đẩy', end='nơi đến', same='không bằng nhau', x='mặt số 1', y='mặt số 2', once='nhân 1', twice='nhân 2', good='chỉ biết nhân', gone='sẽ tắt',
        room2='phòng của số 2', room3='phòng của số 3', road=[('Công thức tách ra', '(x − 2)² (x − 3)'), ('Các phòng', 'mỗi số một phòng'), ('S', 'nhân với số của phòng'), ('N', 'phần còn lại, sẽ tắt')], note='hai công thức theo A, nên SN = NS',
        titles=['Oliver cầm kéo. Bên cạnh là ma trận 2 1 trên 0 2 viết thành tổng của 2 0 trên 0 2 và 0 1 trên 0 0',
                'Cú đẩy (0, 1) đi qua N rồi D thì đến (1, 0), đi qua D rồi N thì đến (2, 0)',
                'Mặt phẳng có hai đường thẳng của (1, 0) và (1, 1). Trên đường thứ nhất một nhịp là nhân 1, trên đường thứ hai là nhân 2',
                'Ma trận A viết thành tổng của S và N. Số 1 bên phải thuộc S, số 1 ở giữa thuộc N',
                'Bốn ô: công thức tách ra, các phòng, S, N',
                'Mèo Euclid ngồi giữa hai nửa của cái cổ áo giấy']),
}


def scissors(s, x, y, size, turn):
    """Open scissors: two blades that cross, and two rings for the fingers."""
    for a in (turn - 14, turn + 14):
        c, d = cos(radians(a)), -sin(radians(a))
        s.line(x - .55 * size * c, y - .55 * size * d, x + size * c, y + size * d, INK, 5)
        s.ring(x - .8 * size * c, y - .8 * size * d, .22 * size, colour=ORANGE, width=5, dash='')
    s.dot(x, y, GREY, 4)


def scene(t, num):
    s = Sheet(700, 300)
    s.line(20, 284, 680, 284, GREY, 1.5)
    s.add(kit.person('oliver', 62, 284, 1.25, 1, 30))
    scissors(s, 136, 158, 44, 25)
    for x, rows, colour in ((200, [[2, 1], [0, 2]], None), (366, [[2, 0], [0, 2]], BLUE), (532, N, ORANGE)):
        s.matrix(x, 110, [[num(v) for v in row] for row in rows], 52, 48,
                 fill=lambda i, j: ((colour or (ORANGE if i < j else BLUE)), .4 if rows[i][j] else .07))
    s.text(338, 168, '=', size=26)
    s.text(504, 168, '+', size=26)
    s.text(420, 242, t['double'], BLUE, size=16, bold=True)
    s.text(586, 242, t['dies'], ORANGE, size=16, bold=True)
    return s


def orders(t, num):
    s = Sheet(700, 270)
    d = [[1, 0], [0, 2]]
    for k, (one, two) in enumerate(((('N', N), ('D', d)), (('D', d), ('N', N)))):
        y, v = 40 + 120 * k, (0, 1)
        xs = (40, 270, 500)
        for step in range(3):
            s.matrix(xs[step] + 7, y, [[num(u) for u in v]], 50, 46, fill=lambda i, j, v=v: ((BLUE, ORANGE)[j], .45 if v[j] else .07))
            if step < 2:
                name, a = (one, two)[step]
                s.arrow(xs[step] + 124, y + 23, xs[step] + 222, y + 23, INK, 2.5)
                s.text(xs[step] + 172, y + 12, name, size=20, bold=True)
                v = go(a, v)
        assert v == ((1, 0), (2, 0))[k]
    s.text(99, 20, t['start'], size=15)
    s.text(559, 20, t['end'], size=15)
    s.text(559, 130, '≠', ORANGE, size=30, bold=True)
    s.text(590, 127, t['same'], ORANGE, at='start', size=14) if len(t['same']) < 13 else s.text(559, 232, t['same'], ORANGE, size=15)
    s.text(99, 232, '(' + t['x'] + ', ' + t['y'] + ')', '#666', size=15)
    return s


def lines(t, num):
    s = Sheet(700, 360)
    p = s.plane(170, 292, 80, xs=(-1, 4), ys=(0, 3), step=1, names=(t['x'], t['y']))
    s.line(*p(-.5, -.5), *p(3, 3), ORANGE, 1.5, '7 6')
    s.line(*p(-1, 0), *p(4, 0), BLUE, 3)
    s.arrow(*p(0, 0), *p(*go(C, (1, 1))), ORANGE, 4)
    s.arrow(*p(0, 0), *p(1, 1), INK, 4)
    s.arrow(*p(0, 0), *p(1, 0), BLUE, 5)
    s.text(p(1, 1)[0] + 12, p(1, 1)[1] + 8, '(1, 1)', at='start', size=16, bold=True)
    s.text(p(2, 2)[0] + 12, p(2, 2)[1] + 8, '(2, 2)', ORANGE, at='start', size=16, bold=True)
    s.text(p(3, 3)[0] + 14, p(3, 3)[1] + 20, t['twice'], ORANGE, at='start', size=17, bold=True)
    s.text(p(1, 0)[0], p(1, 0)[1] - 12, '(1, 0)', BLUE, at='start', size=16, bold=True)
    s.text(p(3, 0)[0], p(3, 0)[1] - 14, t['once'], BLUE, size=17, bold=True)
    return s


def parts(t, num):
    s = Sheet(700, 260)
    colours = [[BLUE, ORANGE, '#5b8c5a'], [GREY, BLUE, GREY], [GREY, GREY, '#5b8c5a']]
    for x, rows, word in ((24, A, 'A'), (262, S3, 'S'), (500, N3, 'N')):
        s.matrix(x, 50, [[num(v) for v in row] for row in rows], 50, 44, fill=lambda i, j, rows=rows: (colours[i][j], .45 if rows[i][j] else .07))
        s.text(x + 80, 30, word, size=20, bold=True)
    s.text(224, 130, '=', size=26)
    s.text(462, 130, '+', size=26)
    s.text(342, 232, t['good'], size=16)
    s.text(580, 232, t['gone'], ORANGE, size=16, bold=True)
    return s


def way(t, num):
    s = Sheet(700, 250)
    s.road(t['road'], each=2, w=235)
    s.text(350, 236, t['note'], size=16, bold=True)
    return s


def collar(t, num):
    s = Sheet(700, 220)
    s.line(60, 190, 640, 190, GREY, 1.5)
    s.add(kit.cat(350, 190, 2.2, INK, 1))
    for x, k in ((190, 1), (510, -1)):
        s.path(f'M {x - 50 * k} 150 C {x - 46 * k} 196, {x + 20 * k} 200, {x + 50 * k} 178 L {x + 40 * k} 152 C {x + 10 * k} 168, {x - 20 * k} 164, {x - 26 * k} 138 Z', SAND, INK, 2)
    s.text(190, 120, 'S', BLUE, size=20, bold=True)
    s.text(510, 120, 'N', ORANGE, size=20, bold=True)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((scene, orders, lines, parts, way, collar)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


if __name__ == '__main__':
    both(draw, TEXT)
