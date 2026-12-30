"""The six pictures of G1 1.3, drawn from the town and the walks in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BACK, LEAVES, WALK

ROOF, WALL, GREEN = '#b5523b', '#fbf3e4', '#398d76'
TEXT = {
    'en': dict(
        library='library', bakery='bakery', post='post office', henry='Henry', district='dashed: a district', near='solid: a neighbourhood of the library',
        board='board', first='the first ant', second='the second ant', table='table', inside='only board', over='some table in it',
        walks=['1, 1/2, 1/3 and so on', '1, 1/2, 1, 1/3 and so on'], step='step', strip='a district round 0', stays='stays inside from step 6 on', leaves='leaves it again and again',
        out='not in the district', on='and so on', goal='the district round house 5', behind='from step 9 on always inside',
        closed='a closed set', limit='a limit outside?', road2='the town of the register', shut='closure: the whole road',
        set01='the set from 0 to 1', reg=['No register has them all.', 'So each district round 7', 'meets the set.'], book='a register', missing='not in it:', steps='a walk in the set',
        road=[('An invitation', 'true, but no help'), ('A neighbourhood', 'has a district inside'), ('Open', 'one for each point'),
              ('Convergence', 'you a district, I a step'), ('Many limits', 'in each house at once'), ('Closed sets', 'walks do not suffice')],
        titles=['Twelve houses. A dashed line runs round the library and the bakery, a solid orange line round these two and the post office',
                'A square board on a table. The patch round the first ant lies on the board. The patch round the second ant, on the edge, sticks out over the table',
                'Two graphs of walks. In the first one the dots go down into a strip round 0 and stay there. In the second one each other dot is at 1',
                'A row of houses 1 to 12. The houses 2, 3 and 8 are outside the district round house 5. An arrow for the walk goes along the row',
                'Left: a closed set with steps of a walk and a point outside in a dashed district. Right: the road with the set from 0 to 1 and the point 7. Below it a register with the lines 0.41, 0.70 and 0.33 and a number that is missing',
                'Six steps: invitation, neighbourhood, open, convergence, many limits, closed sets']),
    'vi': dict(
        library='thư viện', bakery='tiệm bánh', post='bưu điện', henry='Henry', district='nét đứt: khu phố', near='nét liền: một lân cận của thư viện',
        board='tấm thớt', first='con kiến thứ nhất', second='con kiến thứ hai', table='mặt bàn', inside='toàn là thớt', over='dính một phần mặt bàn',
        walks=['1, 1/2, 1/3, ...', '1, 1/2, 1, 1/3, ...'], step='bước', strip='một khu phố quanh 0', stays='ở hẳn bên trong từ bước 6', leaves='cứ đi ra mãi',
        out='không thuộc khu phố', on='còn nữa', goal='khu phố chứa nhà số 5', behind='từ bước 9 luôn ở bên trong',
        closed='một tập đóng', limit='giới hạn ở ngoài?', road2='thị trấn của cuốn sổ', shut='bao đóng: cả con đường',
        set01='tập các số từ 0 đến 1', reg=['Không cuốn sổ nào ghi hết.', 'Vậy khu phố nào chứa 7', 'cũng gặp tập này.'], book='một cuốn sổ', missing='còn thiếu:', steps='chuyến đi trong tập',
        road=[('Tấm thiệp mời', 'đúng mà vô ích'), ('Lân cận', 'có khu phố bên trong'), ('Tập mở', 'điểm nào cũng có một khu'),
              ('Hội tụ', 'bác một khu, cháu một bước'), ('Nhiều giới hạn', 'cùng lúc đến mọi nhà'), ('Tập đóng', 'chuyến đi thì chưa đủ')],
        titles=['Mười hai ngôi nhà. Đường nét đứt bao quanh thư viện và tiệm bánh, đường liền màu cam bao quanh hai nhà ấy và bưu điện',
                'Tấm thớt vuông trên mặt bàn. Miếng tròn quanh con kiến thứ nhất nằm trọn trên thớt. Miếng tròn quanh con kiến thứ hai, ở trên mép, thò ra mặt bàn',
                'Hai đồ thị của chuyến đi. Ở đồ thị thứ nhất các chấm đi xuống vào dải quanh 0 rồi ở lại. Ở đồ thị thứ hai cứ cách một chấm lại có một chấm ở số 1',
                'Dãy nhà từ 1 đến 12. Các nhà 2, 3 và 8 nằm ngoài khu phố chứa nhà số 5. Mũi tên chỉ chuyến đi dọc theo dãy nhà',
                'Bên trái: một tập đóng với các bước của chuyến đi và một điểm ở ngoài, trong khu phố nét đứt. Bên phải: con đường với tập từ 0 đến 1 và điểm 7. Bên dưới là cuốn sổ có các dòng 0,41, 0,70 và 0,33 cùng một số còn thiếu',
                'Sáu bước: tấm thiệp mời, lân cận, tập mở, hội tụ, nhiều giới hạn, tập đóng']),
}


def zone(s, x, y, w, h, colour, opacity=.12, r=22, width=2.2, dash='8 6'):
    """A district: a dashed edge, because it is open."""
    s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" '
          f'stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def house(s, x, y, name='', k=1.0, colour=ROOF):
    """(x, y) is the middle of the floor."""
    s.rect(x - 16 * k, y - 26 * k, 32 * k, 26 * k, WALL, INK, 1.5)
    s.poly([(x - 21 * k, y - 25 * k), (x, y - 43 * k), (x + 21 * k, y - 25 * k)], colour, INK, 1.5)
    if name:
        s.text(x, y - 7 * k, name, bold=True, size=max(14, round(16 * k)))


def patch(s, x, y, r, colour):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{colour}" fill-opacity=".22" stroke="{colour}" stroke-width="2.2" stroke-dasharray="6 5"/>')


def ant(s, x, y):
    for dx in (-7, 0, 7):
        s.line(x + dx, y - 9, x + dx * 1.3, y + 9, INK, 1.4)
    for dx, r in ((-9, 4.5), (0, 4), (10, 5.5)):
        s.dot(x + dx, y, INK, r)


def town(t, num):
    s = Sheet(700, 392)
    zone(s, 34, 34, 354, 124, ORANGE, .1, r=14, width=2.6, dash='')
    zone(s, 46, 46, 212, 100, BLUE)
    xs = (100, 204, 328)
    for x, name in zip(xs, ('library', 'bakery', 'post'), strict=True):
        house(s, x, 112, '', 1.15)
        s.text(x, 134, t[name], size=15)
    for x, y in ((476, 112), (590, 112), (90, 236), (190, 254), (290, 236), (390, 254), (490, 236), (610, 254)):
        house(s, x, y, '', 1.0, '#8d9aa8')
    house(s, 340, 316, '', 1.15, GREEN)
    s.text(340, 338, t['henry'], size=15)
    s.line(30, 374, 70, 374, BLUE, 2.4, '8 6')
    s.text(80, 379, t['district'], at='start', size=15)
    s.line(300, 374, 340, 374, ORANGE, 2.6)
    s.text(350, 379, t['near'], at='start', size=15)
    return s


def ants(t, num):
    s = Sheet(700, 316)
    s.rect(10, 10, 680, 296, '#f1f5f1', None)
    s.rect(110, 46, 250, 224, '#ead2a4', '#8a5a2b', 3)
    s.text(132, 72, t['board'], at='start', bold=True)
    s.text(670, 290, t['table'], at='end', bold=True)
    for x, y, r, colour in ((222, 152, 40, GREEN), (360, 178, 40, ORANGE)):
        patch(s, x, y, r, colour)
        ant(s, x, y)
    s.text(222, 216, t['first'], size=15)
    s.text(222, 236, t['inside'], size=15)
    s.text(414, 174, t['second'], at='start', size=15)
    s.text(414, 194, t['over'], at='start', size=15)
    return s


def walks(t, num):
    s = Sheet(700, 372)
    for side, walk in enumerate((WALK, BACK)):
        x0, y0 = 60 + 340 * side, 262
        x, y = (lambda n, x0=x0: x0 + 21 * n), (lambda v, y0=y0: y0 - 190 * v)
        s.text(x0 + 140, 32, t['walks'][side], bold=True)
        s.rect(x0, y(.18), 282, y(-.18) - y(.18), BLUE, None, opacity=.14)
        for v in (.18, -.18):
            s.line(x0, y(v), x0 + 282, y(v), BLUE, 2, '8 6')
        s.line(x0, y0, x0 + 282, y0, GREY, 1.4)
        s.line(x0, 60, x0, 308, GREY, 1.4)
        for v in (0, 1):
            s.text(x0 - 10, y(v) + 5, num(v), at='end', size=15)
        for n in range(1, 13):
            v = float(walk[n - 1])
            s.dot(x(n), y(v), GREEN if v < .18 else ORANGE, 5.5)
        for n in (1, 6, 12):
            s.text(x(n), 326, num(n), size=14)
        s.text(x0 - 8, 326, t['step'], size=14, at='middle')
        s.text(x0 + 278, y(-.18) - 9, t['strip'], size=14, at='end')
        s.text(x0 + 140, 356, t['stays'] if side == 0 else t['leaves'], size=15)
    return s


def street(t, num):
    s, x = Sheet(700, 268), (lambda n: 4 + 50 * n)
    s.arrow(x(1) - 20, 54, x(12) + 40, 54, INK, 2.5)
    parts, start = [], None
    for n in range(1, 14):
        if n in LEAVES or n == 13:
            if start:
                parts.append((start, n - 1))
            start = None
        elif start is None:
            start = n
    for a, b in parts:
        zone(s, x(a) - 23, 80, x(b) - x(a) + 46 + (30 if b == 12 else 0), 76, BLUE)
    for n in range(1, 13):
        house(s, x(n), 142, num(n), .95, GREEN if n == 5 else ('#8d9aa8' if n in LEAVES else ROOF))
        s.dot(x(n), 54, ORANGE if n in LEAVES else GREEN, 5.5)
    s.text(x(1) - 20, 34, t['step'], at='start', size=15)
    s.text(x(5), 34, '5', size=14)
    s.text(x(9), 34, '9', size=14)
    s.text(x(12) + 40, 34, t['on'], at='end', size=14)
    s.line(x(9) - 20, 178, x(12) + 40, 178, GREEN, 3)
    s.text(x(12) + 40, 200, t['behind'], at='end', size=15)
    zone(s, 30, 222, 40, 26, BLUE, r=8)
    s.text(80, 241, t['goal'], at='start', size=15)
    s.dot(350, 235, ORANGE, 5.5)
    s.text(364, 241, t['out'], at='start', size=15)
    return s


def lost(t, num):
    s = Sheet(700, 310)
    # left: a closed set and a limit outside
    s.text(116, 32, t['closed'], bold=True)
    s.add(f'<ellipse cx="116" cy="160" rx="92" ry="84" fill="{BLUE}" fill-opacity=".16" stroke="{BLUE}" stroke-width="3"/>')
    for i, (x, y) in enumerate(((56, 180), (92, 128), (122, 184), (148, 138), (168, 172), (181, 152))):
        s.dot(x, y, INK, 4.5)
        s.text(x, y - 10, str(i + 1), size=14)
    s.text(116, 270, t['steps'], size=15)
    patch(s, 290, 160, 34, ORANGE)
    s.dot(290, 160, ORANGE, 6)
    s.text(282, 218, t['limit'], size=15)
    s.line(352, 24, 352, 290, GREY, 1.2, '3 5')
    # right: the road with the list of the register, and a register with the number that it does not have
    at = lambda v: 392 + 36 * v
    s.text(532, 32, t['road2'], bold=True)
    s.line(372, 98, 690, 98, GREY, 1.6)
    s.line(at(0), 98, at(1), 98, BLUE, 7)
    for v in (0, 1, 7):
        s.dot(at(v), 98, ORANGE if v == 7 else BLUE, 7)
        s.text(at(v), 126, num(v))
    s.text(372, 72, t['set01'], at='start', size=15)
    s.text(438, 160, t['book'], size=15)
    s.rect(376, 170, 124, 78, '#fbf3e4', INK, 1.5, r=5)
    comma = num(.5)[1]
    for i, digits in enumerate(('413', '704', '332')):
        y = 190 + 23 * i
        s.text(396, y, str(i + 1), size=14, colour=GREY)
        s.text(424, y, '0' + comma, size=15)
        for k, d in enumerate(digits):
            s.text(440 + 13 * k, y, d, size=15, bold=k == i, colour=ORANGE if k == i else INK)
    new = ''.join('5' if d == '4' else '4' for d in ('413'[0], '704'[1], '332'[2]))
    s.text(376, 272, t['missing'], at='start', size=15)
    s.text(464, 272, '0' + comma, size=15)
    for k, d in enumerate(new):
        s.text(480 + 13 * k, 272, d, size=15, bold=True, colour=ORANGE)
    for i, words in enumerate(t['reg']):
        s.text(520, 188 + 21 * i, words, at='start', size=14)
    s.text(520, 272, t['shut'], at='start', size=14, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((town, ants, walks, street, lost, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
