"""The pictures of tale 7.2. The floors are laid by sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HOLE, LOW, tile

BROWN = '#8a5a2b'
TEXT = {
    'en': dict(first='the first', second='the second, upside down', wide='5 wide', high='6 high', old='counted already: 15', new='new: 6', s5='step 5', s6='step 6',
               three='three hats', two='two hats', a='without the last', b='without the first', mid='in both heaps', none='no hat is in both', post='the lamp post', tile='one L-tile', from_='21 of these',
               cut='cut into four', lay='one tile round the middle', whole='whole',
               r2='The step', r2b='Work only on what is new', r3='The step holds always', r3b='Also from 1 to 2', r4='A claim worth having', r4b='Any square, not only the middle', res='A proof by induction', resb='The floor of 8 by 8 with 21 tiles',
               t1='A staircase of cubes and the same staircase upside down make a wall', t2='A staircase up to step 5 and the new column of step 6', t3='A square of 5 by 5 made of five L shapes', t4='Three hats and two hats, each with two heaps marked',
               t5='A floor of 8 by 8 squares with a lamp post, and one L-tile beside it', t6='A floor of 4 by 4: cut into quarters, then with one tile round the middle', t7='The floor of 8 by 8 covered with 21 L-tiles', t8='Boxes that carry the result'),
    'vi': dict(first='cái thứ nhất', second='cái thứ hai, lật ngược', wide='rộng 5', high='cao 6', old='đã đếm rồi: 15', new='mới: 6', s5='bậc 5', s6='bậc 6',
               three='ba chiếc mũ', two='hai chiếc mũ', a='bỏ chiếc cuối', b='bỏ chiếc đầu', mid='có trong cả hai nhóm', none='không chiếc nào có trong cả hai', post='cột đèn', tile='một viên chữ L', from_='có 21 viên như vậy',
               cut='cắt làm bốn phần', lay='một viên quanh tâm', whole='nguyên',
               r2='Bước quy nạp', r2b='Chỉ làm với phần mới thêm', r3='Bước nào cũng được', r3b='Kể cả từ 1 sang 2', r4='Khẳng định đủ rộng', r4b='Ô bất kỳ, không riêng ô giữa', res='Một chứng minh bằng quy nạp', resb='Sàn 8 nhân 8 với 21 viên gạch',
               t1='Một cầu thang bằng khối vuông và một cái y như thế lật ngược ghép thành bức tường', t2='Cầu thang đến bậc 5 và cột mới của bậc 6', t3='Hình vuông 5 nhân 5 gồm năm chữ L', t4='Ba chiếc mũ và hai chiếc mũ, mỗi hàng có hai nhóm được khoanh',
               t5='Cái sàn 8 nhân 8 ô có một cột đèn, bên cạnh là một viên gạch chữ L', t6='Sàn 4 nhân 4: cắt làm bốn phần, rồi đặt một viên quanh tâm', t7='Sàn 8 nhân 8 lát kín bằng 21 viên gạch chữ L', t8='Các ô đỡ lấy kết luận'),
}


def cube(s, x, y, u, c, o=.8):
    s.rect(x, y, u, u, c, '#fff', 2, opacity=o)


def post(s, x, y, u):
    """The lamp post on the square whose corner is at (x, y), seen from above."""
    s.rect(x + 1, y + 1, u - 2, u - 2, '#fff')
    s.dot(x + u / 2, y + u / 2, '#f2c14e', u * .36)
    s.dot(x + u / 2, y + u / 2, INK, u * .17)


def ell(s, x, y, u, p, c, o=1):
    """One L-tile p, a list of three squares, on the floor whose corner is at (x, y)."""
    a, b = min(q[0] for q in p), min(q[1] for q in p)
    i, j = next((i, j) for i in (0, 1) for j in (0, 1) if (a + i, b + j) not in p)
    X, Y, g = x + a * u, y + b * u, 1.6
    pts = [(0, 0), (0, 2), (2, 2), (2, 0)]
    path = []
    for (px, py) in pts:
        if (px, py) == (2 * i, 2 * j):
            turn = [(1, py), (1, 1), (px, 1)] if (px == py) else [(px, 1), (1, 1), (1, py)]
            path += turn
        else:
            path.append((px, py))
    out = []
    for px, py in path:
        # a side that lies on the edge or at the middle is moved a little to the inside, so that the joint is seen
        dx = g if px == 0 else -g if px == 2 else (g if i == 0 else -g)
        dy = g if py == 0 else -g if py == 2 else (g if j == 0 else -g)
        out.append((X + px * u + dx, Y + py * u + dy))
    s.poly(out, c, INK, 1.3, o)


def floor(s, x, y, u, n, hole):
    s.rect(x, y, n * u, n * u, SAND, INK, 2)
    for k in range(1, n):
        s.line(x + k * u, y, x + k * u, y + n * u, '#c9bd98', 1)
        s.line(x, y + k * u, x + n * u, y + k * u, '#c9bd98', 1)
    post(s, x + hole[0] * u, y + hole[1] * u, u)


def hat(s, x, y, c):
    s.path(f'M{x - 27} {y}q27 11 54 0q-27 -9 -54 0z', fill=c, stroke=c, width=3)
    s.path(f'M{x - 16} {y}v-20q16 -10 32 0v20z', fill=c)
    s.line(x - 15, y - 6, x + 15, y - 6, '#fff', 3)


def draw(lang, t, num):
    n, u = LOW, 36
    s = Sheet(700, 290)
    for i in range(n):
        for j in range(n + 1):
            blue = j <= i
            cube(s, 450 + i * u, 246 - (j + 1) * u, u, BLUE if blue else ORANGE)
        for j in range(i + 1):
            cube(s, 14 + i * u, 246 - (j + 1) * u, u, BLUE)
        for j in range(n - i):
            cube(s, 222 + i * u, 66 + j * u, u, ORANGE)
    s.arrow(408, 150, 440, 150, INK, 2.5)
    s.text(104, 272, t['first'])
    s.text(318, 272, t['second'])
    s.size(450, 256, 630, 256)
    s.text(540, 280, t['wide'])
    s.size(640, 30, 640, 246)
    s.text(652, 142, t['high'].split()[0], at='start')
    s.text(652, 162, t['high'].split()[1], at='start')
    s.save('01', lang, t['t1'])

    s = Sheet(700, 290)
    for i in range(6):
        for j in range(i + 1):
            cube(s, 220 + i * 40, 256 - (j + 1) * 40, 40, BLUE if i < 5 else ORANGE, .28 if i < 5 else .9)
    s.text(232, 110, t['old'], bold=True)
    s.line(262, 118, 340, 186, INK, 1.5)
    s.text(476, 100, t['new'], at='start', bold=True)
    s.text(220 + 4.5 * 40, 278, t['s5'], size=15)
    s.text(220 + 5.5 * 40 + 8, 278, t['s6'], at='start', size=15)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 270)
    u = 44
    for i in range(5):
        for j in range(5):
            m = max(i, j)
            cube(s, 240 + i * u, 246 - (j + 1) * u, u, (BLUE, ORANGE)[m % 2], .85 if m % 2 == 0 else .75)
    for m in range(5):
        s.text(240 + (m + .5) * u, 246 - (m + .5) * u + 6, 2 * m + 1, '#fff', bold=True, size=18)
    s.text(480, 140, '1 + 3 + 5 + 7 + 9 = 25', at='start')
    s.save('03', lang, t['t3'])

    s = Sheet(700, 250)
    for x, k, words in ((40, 3, t['three']), (410, 2, t['two'])):
        step = 90
        s.text(x + 125, 28, words, bold=True)
        x0 = x + 35 + (3 - k) * step / 2
        for i in range(k):
            hat(s, x0 + i * step, 128, BROWN if i < k - 1 else BLUE)
        w = (k - 2) * step
        s.rect(x0 - 38, 88, w + 76, 58, stroke=INK, width=2, r=26)
        s.rect(x0 + step - 38, 80, w + 76, 74, stroke=ORANGE, width=2.5, r=30)
        s.text(x0 - 34 if k == 3 else x0, 72, t['a'], size=15, at='start' if k == 3 else 'middle')
        s.text(x0 + (k - 1) * step + 34 if k == 3 else x0 + step, 178, t['b'], ORANGE, size=15, at='end' if k == 3 else 'middle')
        if k == 3:
            s.arrow(x0 + 90, 204, x0 + 90, 160, INK, 1.8, head=8)
            s.text(x0 + 90, 224, t['mid'])
        else:
            s.text(x0 + 45, 224, t['none'])
    s.save('04', lang, t['t4'])

    s = Sheet(700, 290)
    u = 32
    floor(s, 130, 18, u, 8, HOLE)
    s.text(420, 60, t['post'], at='start', bold=True)
    s.line(416, 55, 130 + 6 * u + 4, 18 + 2.5 * u, INK, 1.5)
    ell(s, 440, 130, 32, [(0, 0), (0, 1), (1, 1)], ORANGE)
    s.text(530, 160, t['tile'], at='start', bold=True)
    s.text(530, 184, t['from_'], at='start')
    s.save('05', lang, t['t5'])

    s = Sheet(700, 290)
    u = 48
    hole = (3, 0)
    for x, laid in ((90, False), (420, True)):
        floor(s, x, 52, u, 4, hole)
        if laid:
            ell(s, x, 52, u, tile(2, hole)[0], ORANGE)
        s.line(x + 2 * u, 44, x + 2 * u, 252, INK, 3, '8 6')
        s.line(x - 8, 52 + 2 * u, x + 4 * u + 8, 52 + 2 * u, INK, 3, '8 6')
        s.text(x + 2 * u, 32, t['lay' if laid else 'cut'], bold=True)
    s.arrow(306, 148, 396, 148, INK, 2.5)
    for dx, dy, words in ((1, 1, 'whole'), (1, 3, 'whole'), (3, 3, 'whole')):
        s.text(90 + dx * u, 52 + dy * u + 6, t[words], size=15)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 330)
    u = 38
    floor(s, 198, 13, u, 8, HOLE)
    for i, p in enumerate(tile(3, HOLE)):
        c, o = ('#1f4d7a', 1) if i == 0 else (BLUE, .62) if (i - 1) % 5 == 0 else ('#bfd3e6', 1)
        ell(s, 198, 13, u, p, c, o)
    s.save('07', lang, t['t7'])

    s = Sheet(700, 262)
    for i, k in enumerate(('r2', 'r3', 'r4')):
        x = 8 + 230 * i
        s.rect(x, 172, 224, 72, SAND, INK, r=9)
        s.text(x + 112, 202, t[k], bold=True)
        s.text(x + 112, 226, t[k + 'b'], size=14)
        s.arrow(x + 112, 168, 260 + 90 * i, 100, INK, 2)
    s.rect(190, 18, 320, 78, '#fff', ORANGE, 2.5, r=9)
    s.text(350, 50, t['res'], bold=True, size=18)
    s.text(350, 76, t['resb'], size=15)
    s.save('08', lang, t['t8'])


both(draw, TEXT)
