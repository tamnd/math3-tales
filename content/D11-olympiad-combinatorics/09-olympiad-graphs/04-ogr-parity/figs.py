"""The eight pictures of D11 9.4: the practice ring, the tub, and the walks of Magnus."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import NET, OLIVER, POSTS, SWAP, TWO, WALKS, bad, walk

ROPE, WOOD = '#a8763e', '#c9a574'
FLAT = {'A': (0, 0), 'B': (150, 0), 'C': (150, 150), 'D': (0, 150), 'E': (75, 75), 'F': (255, 150)}
TEXT = {
    'en': dict(ring='the practice ring', net='the net', first="Oliver's first tags", swap='4 and 5 exchanged', falls='falls', day='day', number='number of the rope',
               walks=['first walk: 1 to 4', 'second walk: 5 and 6', 'third walk: 7'], new='for the first time', start='where he began', free='no number yet', never='never washed',
               odd='four odd posts', two='two walks', kids='day 2',
               road=[('One post falls', '2, 4 and 6 in the tub'), ('One repair', 'spoils another post'), ('6 and 7', 'never washed together'),
                     ('A walk', 'in on j, out on j + 1'), ('The first post', 'has the 1'), ('Two loose pieces', 'no numbering at all')],
               titles=['Left a ring with posts A to D at the corners, E in the middle and F with a bell outside. Right the same as points and lines',
                       'The net twice with numbers on the ropes. Left post B has lost all ropes 2, 4, 6. Right post E has lost 4 and 6',
                       'A table with the numbers 1 to 7 as columns and the days 2 to 7 as rows. Squares are filled where the day divides the number',
                       'Three stages: from A round to A with 1 to 4, from B over E to D with 5 and 6, from C to F with 7',
                       'Left a post with one arrow in, one arrow out and a free rope. Right a post with one arrow out that has the 1',
                       'Left the net with the number of ropes at each post. Right the walk F C B A D E B and the walk C D',
                       'Two triangles with the numbers 1, 2, 3 and 4, 5, 6. The ropes 2, 4 and 6 are dashed, and one post of the second triangle falls',
                       'Six steps: one post falls, one repair, 6 and 7, a walk, the first post, two loose pieces']),
    'vi': dict(ring='võ đài tập', net='tấm lưới', first='thẻ Oliver treo lúc đầu', swap='đổi chỗ 4 và 5', falls='đổ', day='ngày số', number='số của sợi dây',
               walks=['chặng đầu: 1 đến 4', 'chặng hai: 5 và 6', 'chặng ba: 7'], new='đến lần đầu', start='nơi anh bắt đầu', free='chưa có số', never='không phải giặt',
               odd='bốn cọc lẻ', two='hai chặng đi', kids='ngày số 2',
               road=[('Một cọc đổ', '2, 4, 6 ở trong chậu'), ('Chữa một cọc', 'lại hỏng cọc khác'), ('6 và 7', 'không giặt cùng ngày'),
                     ('Một chuyến đi', 'vào bằng j, ra bằng j + 1'), ('Cọc đầu tiên', 'có số 1'), ('Hai mảnh rời', 'không có cách nào')],
               titles=['Bên trái là võ đài có cọc A đến D ở bốn góc, E ở giữa, F treo chuông ở ngoài. Bên phải là các điểm và đoạn nối tương ứng',
                       'Hai lần vẽ tấm lưới có ghi số trên dây. Bên trái cọc B mất hết dây 2, 4, 6. Bên phải cọc E mất cả 4 và 6',
                       'Bảng có các số từ 1 đến 7 làm cột, các ngày số 2 đến 7 làm hàng. Ô được tô màu khi số ngày là ước của số dây',
                       'Ba chặng: từ A đi vòng về A với 1 đến 4, từ B qua E tới D với 5 và 6, từ C đến F với 7',
                       'Bên trái là cọc có một mũi tên vào, một mũi tên ra và một sợi còn trống. Bên phải là cọc chỉ có mũi tên ra, mang số 1',
                       'Bên trái là tấm lưới có ghi số dây ở mỗi cọc. Bên phải là chặng F C B A D E B và chặng C D',
                       'Hai tam giác mang số 1, 2, 3 và 4, 5, 6. Dây 2, 4, 6 vẽ nét đứt, một cọc của tam giác thứ hai đổ',
                       'Sáu bước: một cọc đổ, chữa một cọc, 6 và 7, một chuyến đi, cọc đầu tiên, hai mảnh rời']),
}


def put(x, y, k=1):
    return {v: (x + k * a, y + k * b) for v, (a, b) in FLAT.items()}


def trim(a, b, r):
    d = hypot(b[0] - a[0], b[1] - a[1])
    u, v = (b[0] - a[0]) / d * r, (b[1] - a[1]) / d * r
    return a[0] + u, a[1] + v, b[0] - u, b[1] - v


def tag(s, p, q, n, colour=INK, f=.5):
    x, y = p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1])
    s.rect(x - 11, y - 12, 22, 24, '#fff', colour, 1.5, 4)
    s.text(x, y + 6, n, colour, size=16, bold=True)


def ring(t, num):
    s = Sheet(700, 310)
    s.poly([(30, 268), (100, 150), (300, 150), (340, 268)], SAND, GREY, 1.5)
    at = {'A': (105, 166), 'B': (290, 166), 'C': (312, 264), 'D': (50, 264), 'E': (192, 212), 'F': (380, 272)}

    def rope(r):
        (x, y), (u, v) = at[r[0]], at[r[1]]
        for h in (26, 50):
            s.line(x, y - h, u, v - h, ROPE, 3)

    def post(v):
        x, y = at[v]
        s.rect(x - 7, y - 68, 14, 72, WOOD, INK, 1.5, 3)
        s.text(x + 18 * (v == 'C'), y - 74 if v != 'F' else y + 24, v, size=16, bold=True)
    for r in ('AB',):
        rope(r)
    for v in 'AB':
        post(v)
    for r in ('BE', 'ED', 'DA', 'BC'):
        rope(r)
    post('E')
    s.add(kit.person('magnus', 246, 250, .66, 1, 30))
    for r in ('CD', 'CF'):
        rope(r)
    for v in 'DCF':
        post(v)
    x, y = at['F']
    s.path(f'M{x - 15} {y - 70}Q{x - 11} {y - 76} {x - 10} {y - 88}Q{x} {y - 102} {x + 10} {y - 88}Q{x + 11} {y - 76} {x + 15} {y - 70}Z', '#e3b341', INK, 1.5)
    s.dot(x, y - 67, INK, 3)
    s.text(190, 32, t['ring'], size=16, bold=True)
    flat = put(420, 92)
    for a, b in NET:
        s.line(*flat[a], *flat[b], ROPE, 3)
    for v, p in flat.items():
        s.dot(*p, INK, 14, v)
    s.text(550, 32, t['net'], size=16, bold=True)
    return s


def tub(t, num):
    s = Sheet(700, 290)
    for x, tags, name in ((50, OLIVER, 'first'), (400, SWAP, 'swap')):
        at = put(x, 88)
        down = bad(tags)
        for r, n in tags.items():
            wet = n % 2 == 0
            s.line(*at[r[0]], *at[r[1]], '#c3b6a5' if wet else ROPE, 2 if wet else 4, '6 6' if wet else '')
            tag(s, at[r[0]], at[r[1]], n, BLUE if wet else INK)
        for v, p in at.items():
            if v in down:
                s.ring(*p, 21, 21, ORANGE, 3)
            s.dot(*p, ORANGE if v in down else INK, 14, v)
            if v in down:
                s.text(p[0] + 26 if v == 'B' else p[0], p[1] + 6 if v == 'B' else p[1] - 28, t['falls'], ORANGE, 'start' if v == 'B' else 'middle', 16, True)
        s.text(x + 110, 32, t[name], size=16, bold=True)
    return s


def grid(t, num):
    s = Sheet(700, 350)
    a, x0, y0 = 42, 210, 70
    for n in range(1, 8):
        s.text(x0 + (n - .5) * a, y0 - 12, n, size=17, bold=True)
        for d in range(2, 8):
            s.rect(x0 + (n - 1) * a, y0 + (d - 2) * a, a, a, '#fff' if n % d else '#8fb7dd', GREY, 1)
            if n % d == 0:
                s.ring(x0 + (n - .5) * a, y0 + (d - 1.5) * a, 11, 11, BLUE, 3)
    for d in range(2, 8):
        s.text(x0 - 14, y0 + (d - 1.5) * a + 6, f"{t['day']} {d}", at='end', size=15)
    s.text(x0 + 3.5 * a, 30, t['number'], size=15, bold=True)
    s.rect(x0 + 5 * a + 3, y0 + 3, 2 * a - 6, 6 * a - 6, 'none', ORANGE, 4, 6)
    return s


def strolls(t, num):
    s = Sheet(700, 260)
    tags = walk(NET, WALKS)
    done = {}
    for k, w in enumerate(WALKS):
        at = put(20 + 230 * k, 84, .76)
        new = {}
        for a, b in zip(w, w[1:], strict=False):
            r = a + b if a + b in tags else b + a
            new[r] = (a, b)
        for r in NET:
            if r in new:
                s.arrow(*trim(at[new[r][0]], at[new[r][1]], 15), ORANGE, 4)
            else:
                s.line(*at[r[0]], *at[r[1]], ROPE if r in done else '#dccdb8', 2.5, '' if r in done else '5 6')
        for r in done:
            tag(s, at[r[0]], at[r[1]], tags[r], GREY)
        for r in new:
            tag(s, at[new[r][0]], at[new[r][1]], tags[r], INK, .45)
        for v, p in at.items():
            if v == w[0]:
                s.rect(p[0] - 18, p[1] - 18, 36, 36, 'none', INK, 2.5, 3)
            s.dot(*p, INK, 13, v)
        s.text(20 + 230 * k + 84, 32, t['walks'][k], size=15, bold=True)
        done |= new
    return s


def reason(t, num):
    s = Sheet(700, 250)
    p = (190, 130)
    s.arrow(40, 130, 168, 130, BLUE, 4)
    s.arrow(210, 120, 318, 66, ORANGE, 4)
    s.line(208, 144, 310, 198, ROPE, 3, '6 6')
    s.dot(*p, INK, 17)
    tag(s, (40, 130), (168, 130), 'j', BLUE, .45)
    s.rect(238, 78, 50, 26, '#fff', ORANGE, 1.5, 4)
    s.text(263, 97, 'j + 1', ORANGE, size=16, bold=True)
    s.text(300, 222, t['free'], GREY, size=15)
    s.text(185, 32, t['new'], size=16, bold=True)
    q = (470, 130)
    s.rect(446, 106, 48, 48, 'none', INK, 2.5, 3)
    s.dot(*q, INK, 17)
    s.arrow(494, 120, 622, 66, ORANGE, 4)
    s.line(490, 146, 594, 198, ROPE, 3, '6 6')
    tag(s, (494, 120), (622, 66), 1, ORANGE, .45)
    s.text(612, 128, t['never'], ORANGE, size=15)
    s.text(600, 222, t['free'], GREY, size=15)
    s.text(530, 32, t['start'], size=16, bold=True)
    return s


def parity(t, num):
    s = Sheet(700, 290)
    at = put(60, 88)
    for a, b in NET:
        s.line(*at[a], *at[b], ROPE, 3)
    for v in POSTS:
        d = sum(v in r for r in NET)
        x, y = at[v]
        s.dot(x, y, ORANGE if d % 2 else INK, 14, v)
        if d % 2:
            s.ring(x, y, 20, 20, ORANGE, 2.5)
        dx, dy = dict(A=(-30, 6), B=(32, 6), C=(0, 42), D=(-34, 6), E=(0, -22), F=(36, 6))[v]
        s.text(x + dx, y + dy, d, ORANGE if d % 2 else INK, size=18, bold=True)
    s.text(170, 32, t['odd'], size=16, bold=True)
    at, tags = put(400, 88), walk(NET, TWO)
    for w, colour, dash in zip(TWO, (BLUE, ORANGE), ('', '8 5'), strict=True):
        for a, b in zip(w, w[1:], strict=False):
            s.arrow(*trim(at[a], at[b], 16), colour, 4, dash)
            tag(s, at[a], at[b], tags.get(a + b) or tags[b + a], colour, .45)
        s.rect(at[w[0]][0] - 19, at[w[0]][1] - 19, 38, 38, 'none', colour, 2.5, 3)
    for v, p in at.items():
        s.dot(*p, INK, 14, v)
    s.text(520, 32, t['two'], size=16, bold=True)
    return s


def loose(t, num):
    s = Sheet(700, 260)
    for x, first in ((200, 1), (500, 4)):
        p = [(x + 96 * sin(radians(120 * i)), 168 - 96 * cos(radians(120 * i))) for i in range(3)]
        for i in range(3):
            a, b, n = p[i], p[(i + 1) % 3], first + i
            wet = n % 2 == 0
            s.line(*a, *b, '#c3b6a5' if wet else ROPE, 2 if wet else 4, '6 6' if wet else '')
            tag(s, a, b, n, BLUE if wet else INK)
        for i, q in enumerate(p):
            gone = first == 4 and i == 0
            s.dot(*q, ORANGE if gone else INK, 13)
            if gone:
                s.ring(*q, 20, 20, ORANGE, 3)
                s.text(q[0] + 28, q[1] + 2, t['falls'], ORANGE, 'start', 16, True)
    s.text(350, 32, t['kids'], BLUE, size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, f in enumerate((ring, tub, grid, strolls, reason, parity, loose, road)):
        f(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
