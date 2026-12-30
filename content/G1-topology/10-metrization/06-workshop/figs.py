"""The four pictures of the workshop of G1 10, drawn from the lumps, the kitchen, the corridors and the walk in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import THINGS, corridor, kitchen, lumps, walk

GREEN = '#2f7d6b'
UPPER = (1, 0, 1, 1, 0, 0, 1, 0)
RIGHT = (1, 4, 8)
TEXT = {
    'en': dict(
        who=[('Postman', 'postman'), ('Crow', 'crow'), ('Crane', 'crane')], lumps='lumps',
        things=dict(salt='salt', sugar='sugar', flour='flour', lentils='lentils'), sep=', ',
        upper='upper corridor', lower='lower corridor', rest=['all lamps', 'after 8'], lamp='lamp', weight='weight', on='on', off='off', right='right', wrong='wrong',
        gap='no fraction here',
        titles=['Three balls of radius 3 on squared paper: 25 lumps in a square on its corner, 29 in a circle, 49 in a square that lies flat',
                'A map of salt, sugar, flour and lentils with the six distances',
                'Two corridors with eight lamps each and a box for all the others. Lamps 1, 4 and 8 are the same in both',
                'Three number lines, each ten times as large as the one above. The steps 1, 1.4, 1.41 and 1.414 come nearer to a ring']),
    'vi': dict(
        who=[('Người đưa thư', 'postman'), ('Con quạ', 'crow'), ('Cần cẩu', 'crane')], lumps='viên',
        things=dict(salt='muối', sugar='đường', flour='bột mì', lentils='đậu lăng'), sep='; ',
        upper='hành lang trên', lower='hành lang dưới', rest=['mọi đèn', 'sau đèn 8'], lamp='đèn', weight='trọng số', on='sáng', off='tắt', right='đúng', wrong='sai',
        gap='không có phân số nào',
        titles=['Ba quả cầu bán kính 3 trên giấy kẻ ô: 25 viên trong hình vuông đứng trên một góc, 29 viên trong hình tròn, 49 viên trong hình vuông nằm ngang',
                'Bản đồ của muối, đường, bột mì và đậu lăng với sáu khoảng cách',
                'Hai hành lang, mỗi hành lang có tám ngọn đèn và một khung thay cho mọi đèn còn lại. Đèn 1, 4 và 8 ở hai hành lang giống nhau',
                'Ba trục số, trục sau phóng to mười lần so với trục trước. Các bước 1, 1,4, 1,41 và 1,414 tới gần một vòng tròn']),
}


def sugar(t, num):
    s = Sheet(700, 300)
    u = 26
    for k, ((name, who), colour) in enumerate(zip(t['who'], (ORANGE, BLUE, GREEN), strict=True)):
        cx, cy = 120 + 230 * k, 150
        s.text(cx, 30, name, bold=True)
        for j in range(-3, 4):
            s.line(cx + j * u, cy - 3.6 * u, cx + j * u, cy + 3.6 * u, '#ddd', 1)
            s.line(cx - 3.6 * u, cy + j * u, cx + 3.6 * u, cy + j * u, '#ddd', 1)
        r = 3 * u
        if who == 'postman':
            s.poly([(cx - r, cy), (cx, cy - r), (cx + r, cy), (cx, cy + r)], 'none', colour, 2.5)
        elif who == 'crow':
            s.ring(cx, cy, r, r, colour, 2.5, None)
        else:
            s.rect(cx - r, cy - r, 2 * r, 2 * r, 'none', colour, 2.5)
        points = lumps(who, 3)
        for x, y in points:
            s.rect(cx + x * u - 6, cy - y * u - 6, 12, 12, INK if x == y == 0 else '#fff', colour if (x or y) else INK, 2, 2)
        s.text(cx, 282, f'{len(points)} {t["lumps"]}', size=18, bold=True)
    return s


def shelf(t, num):
    s = Sheet(700, 380)
    at = dict(lentils=(120, 190), sugar=(500, 82), salt=(500, 190), flour=(500, 298))
    s.path('M518 82C660 82 660 298 518 298', 'none', GREY, 2.5)
    for a, b, x, y in (('lentils', 'sugar', 310, 122), ('lentils', 'salt', 310, 184), ('lentils', 'flour', 310, 272), ('sugar', 'salt', 482, 142), ('salt', 'flour', 482, 250), ('sugar', 'flour', 650, 196)):
        if (a, b) != ('sugar', 'flour'):
            s.line(*at[a], *at[b], GREY, 2.5)
        s.text(x, y, str(kitchen(a, b)), size=18, bold=True, colour=BLUE)
    for name, (x, y) in at.items():
        fill = dict(lentils='#b98a5a', sugar='#fff', salt='#fff', flour=SAND)[name]
        s.rect(x - 17, y - 16, 34, 36, fill, INK, 2, 6)
        s.rect(x - 13, y - 25, 26, 9, PALE, INK, 2, 2)
        tx, ty = {'lentils': (x, y + 44), 'sugar': (x, y - 58), 'salt': (x + 62, y - 4), 'flour': (x, y + 42)}[name]
        s.text(tx, ty, t['things'][name], bold=True)
        s.text(tx, ty + 21, t['sep'].join(num(float(v)) for v in THINGS[name]), size=15)
    return s


def bulb(s, x, y, on, r=15):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#f5c84b" if on else "#fff"}" stroke="{INK}" stroke-width="2"/>')
    if on:
        for dx, dy in ((0, -1), (-.8, -.6), (.8, -.6)):
            s.line(x + dx * (r + 4), y + dy * (r + 4), x + dx * (r + 9), y + dy * (r + 9), INK, 1.8)


def two(t, num):
    s = Sheet(700, 330)

    def x(n):
        return 150 + 56 * (n - 1)
    for y, words in ((66, t['upper']), (146, t['lower'])):
        first, *more = words.rsplit(' ', 1)
        s.text(20, y - 4, first, at='start', bold=True)
        s.text(20, y + 16, *more, at='start', bold=True)
    for n in range(1, 9):
        same = n in RIGHT
        s.text(x(n), 24, str(n), size=15)
        bulb(s, x(n), 66, UPPER[n - 1])
        bulb(s, x(n), 146, UPPER[n - 1] if same else 1 - UPPER[n - 1])
        s.text(x(n), 194, t['right'] if same else t['wrong'], size=15, bold=not same, colour=GREEN if same else ORANGE)
        s.text(x(n), 222, f'1/{2 ** n}', size=15)
    s.rect(590, 34, 92, 140, PALE, GREY, 1.5, 8)
    s.text(636, 24, '9, 10, ...' if t['sep'] == ', ' else '9; 10; ...', size=15)
    for k, on in enumerate((1, 0, 1)):
        bulb(s, 608 + 28 * k, 70, on, 9)
        bulb(s, 608 + 28 * k, 150, 1 - on, 9)
    s.text(636, 194, t['wrong'], size=15, bold=True, colour=ORANGE)
    s.text(636, 222, '1/256', size=15)
    s.text(20, 222, t['weight'], at='start', bold=True, size=15)
    d = corridor(set(range(1, 9)) - set(RIGHT), True)
    a, w, y = 150, 500, 264
    s.rect(a, y, w, 18, '#fff', INK, 1.5)
    s.rect(a, y, w * float(d), 18, ORANGE, INK, 1.5)
    s.line(a + w / 4, y - 8, a + w / 4, y + 26, INK, 3)
    s.text(a + w / 4, y + 46, '1/4', bold=True)
    s.text(a, y + 46, '0')
    s.text(a + w, y + 46, '1')
    s.text(a + w * float(d), y + 46, str(d), bold=True, colour=ORANGE)
    return s


def steps(t, num):
    s = Sheet(700, 410)
    a, w = 60, 580
    for k, (lo, y) in enumerate(((1, 60), (1.4, 200), (1.41, 340))):
        size = .5 / 10 ** k

        def x(v, lo=lo, size=size):
            return a + w * (v - lo) / size
        s.line(a, y, a + w, y, INK, 2)
        for j in range(6):
            v = lo + size * j / 5
            s.line(x(v), y - 6, x(v), y + 6, INK, 2)
            s.text(x(v), y + 26, num(v, k + 1), size=15)
        for j in range(5):
            v = float(walk(j))
            if v >= lo - 1e-9 and j <= k + 1:
                s.dot(x(v), y, BLUE, 6)
        if k < 2:
            lo2, hi2 = (1.4, 1.45) if k == 0 else (1.41, 1.415)
            below = y + 140
            s.line(x(lo2), y + 34, a, below - 46, GREY, 1.3, '5 5')
            s.line(x(hi2), y + 34, a + w, below - 46, GREY, 1.3, '5 5')
        r2 = 2 ** .5
        s.ring(x(r2), y, 9, 9, ORANGE, 3)
        for j in range(k + 1):
            p, q = float(walk(j)), float(walk(j + 1))
            if p >= lo - 1e-9:
                h = min(46, 12 + .12 * (x(q) - x(p)))
                s.path(f'M{x(p) + 2:.1f} {y - 8}Q{(x(p) + x(q)) / 2:.1f} {y - 8 - 2 * h * .7:.1f} {x(q) - 2:.1f} {y - 8}', 'none', BLUE, 2.5)
        if k == 2:
            s.text(x(r2) + 4, y + 52, t['gap'], colour=ORANGE, bold=True, size=15, at='middle')
    return s


def draw(lang, t, num):
    for k, picture in enumerate((sugar, shelf, two, steps)):
        picture(t, num).save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
