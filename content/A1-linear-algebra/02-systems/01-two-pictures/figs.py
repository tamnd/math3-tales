"""The nine pictures of A1 2.1, drawn from the two weighings."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SOLUTION, A, B, solve

TEA, CIN = '#398d76', '#b0683a'  # each sack also has its letter
TEXT = {
    'en': dict(
        tea='T', cin='C', first='First weighing', second='Second weighing', x='kilograms of tea', y='kilograms of cinnamon', right='1 right', down='1 down',
        oliver='x + y = 10', alice='2x + y = 16', x2='first weighing (kg)', y2='second weighing (kg)', target='target', onetea='1 kg of tea',
        onecin='1 kg of cinnamon', sixtea='6 × tea', fourcin='4 × cinnamon', row='along a row: 2x + 1y = 16', col='down a column: the arrow of the tea',
        rows='rows', cols='columns', heads=['2 T + 1 C = 16 kg', '2 T + 2 C = 21 kg', '2 T + 2 C = 20 kg'],
        ends=['one solution', 'no solution', 'infinitely many'], corner='common point', floor='third plane', wall1='first plane',
        wall2='second plane', edge='common line of the first two planes', sep=',',
        road=[('The slip', 'two weighings'), ('Two equations', 'letters for unknowns'), ('Row picture', 'lines that cross'),
              ('Column picture', 'a walk with arrows'), ('Solution', 'tea 6, cinnamon 4')],
        titles=['Two pairs of scales: one tea sack and one cinnamon sack balance 10 kilograms, two tea sacks and one cinnamon sack balance 16 kilograms',
                'The line x + y = 10 with the points (5, 5), (6, 4) and (7, 3) and a step of one right and one down',
                'Two lines that cross at the point (6, 4)', 'The arrows (1, 2) and (1, 1) at the origin, and the target (10, 16)',
                'Six arrows (1, 2) and then four arrows (1, 1) from the origin to (10, 16)',
                'The matrix with the rows 1 1 and 2 1. One row and one column have a frame',
                'Three pairs of small pictures: crossing lines, parallel lines, and one line, with the walk of the arrows below',
                'Two walls and a floor that meet in one point',
                'A map: the slip, two equations, then the row picture or the column picture, and the solution']),
    'vi': dict(
        tea='T', cin='Q', first='Lần thứ nhất', second='Lần thứ hai', x='ki-lô-gam trà', y='ki-lô-gam quế', right='sang phải 1', down='xuống 1',
        oliver='x + y = 10', alice='2x + y = 16', x2='lần cân thứ nhất (kg)', y2='lần cân thứ hai (kg)', target='đích', onetea='1 kg trà',
        onecin='1 kg quế', sixtea='6 × trà', fourcin='4 × quế', row='đọc ngang một hàng: 2x + 1y = 16', col='đọc dọc một cột: mũi tên của trà',
        rows='hàng', cols='cột', heads=['2 T + 1 Q = 16 kg', '2 T + 2 Q = 21 kg', '2 T + 2 Q = 20 kg'],
        ends=['một nghiệm', 'vô nghiệm', 'vô số nghiệm'], corner='điểm chung', floor='mặt thứ ba', wall1='mặt thứ nhất',
        wall2='mặt thứ hai', edge='đường chung của hai mặt đầu', sep=';',
        road=[('Mảnh giấy', 'hai lần cân'), ('Hai phương trình', 'chữ cái là ẩn'), ('Tranh theo hàng', 'hai đường cắt nhau'),
              ('Tranh theo cột', 'đi bằng mũi tên'), ('Nghiệm', 'trà 6, quế 4')],
        titles=['Hai chiếc cân: một bao trà và một bao quế nặng 10 ki-lô-gam, hai bao trà và một bao quế nặng 16 ki-lô-gam',
                'Đường x + y = 10 với các điểm (5; 5), (6; 4), (7; 3) và một bước sang phải, một bước xuống',
                'Hai đường thẳng cắt nhau tại điểm (6; 4)', 'Hai mũi tên (1; 2) và (1; 1) đặt ở gốc, và đích (10; 16)',
                'Sáu mũi tên (1; 2) rồi bốn mũi tên (1; 1) đi từ gốc đến (10; 16)',
                'Ma trận có hai hàng 1 1 và 2 1. Một hàng và một cột được đóng khung',
                'Ba cặp hình nhỏ: hai đường cắt nhau, hai đường song song, hai đường trùng nhau, bên dưới là các mũi tên',
                'Hai bức tường và sàn nhà gặp nhau tại một điểm',
                'Bản đồ: mảnh giấy, hai phương trình, rồi bức tranh theo hàng hoặc theo cột, và nghiệm']),
}


def sack(s, x, y, letter, colour, k=1.0):
    """A sack that stands at (x, y)."""
    s.add(f'<g transform="translate({x} {y}) scale({k})"><path d="M-17 0q-9 -20 6 -36l-6 -10h34l-6 10q15 16 6 36z" fill="{colour}" stroke="{INK}" '
          'stroke-width="1.5" stroke-linejoin="round"/></g>')
    s.text(x, y - 10 * k, letter, '#fff', bold=True)


def scales(s, x, sacks, words, title):
    """A balance that is level. The sacks are on the left, the iron weight is on the right."""
    s.text(x, 26, title, bold=True)
    s.line(x, 62, x, 226, INK, 4)
    s.poly([(x - 34, 236), (x, 220), (x + 34, 236)], fill=INK)
    s.line(x - 92, 70, x + 92, 70, INK, 4)
    s.dot(x, 70, INK, 7)
    for side in (-92, 92):
        s.line(x + side, 70, x + side - 56, 176, GREY, 1.5)
        s.line(x + side, 70, x + side + 56, 176, GREY, 1.5)
        s.path(f'M{x + side - 62} 176h124q-14 18 -62 18t-62 -18z', SAND, INK, 1.5)
    start = x - 92 - (len(sacks) - 1) * 19
    for i, (letter, colour) in enumerate(sacks):
        sack(s, start + i * 38, 176, letter, colour, .86)
    s.poly([(x + 60, 176), (x + 68, 132), (x + 116, 132), (x + 124, 176)], fill='#5b6470', stroke=INK)
    s.text(x + 92, 161, words, '#fff', size=15, bold=True)


def weighings(t, num):
    s = Sheet(700, 250)
    tea, cin = (t['tea'], TEA), (t['cin'], CIN)
    scales(s, 180, [tea, cin], f'{B[0]} kg', t['first'])
    scales(s, 520, [tea, tea, cin], f'{B[1]} kg', t['second'])
    return s


def first_line(t, num):
    s = Sheet(700, 440)
    p = s.plane(150, 385, 34, (0, 11), (0, 10), names=(t['x'], t['y']))
    s.line(*p(0, 10), *p(10, 0), BLUE, 3)
    for x in (5, 6, 7):
        s.dot(*p(x, 10 - x), BLUE, 6)
        s.text(p(x, 0)[0] + 12, p(0, 10 - x)[1] - 8, f"({x}{t['sep']} {10 - x})", at='start', size=15)
    s.arrow(*p(2, 8), *p(3, 8), INK, 2, head=8)
    s.arrow(*p(3, 8), *p(3, 7), INK, 2, head=8)
    s.text(p(2.2, 0)[0], p(0, 8)[1] - 10, t['right'], at='start', size=15)
    s.text(p(3, 0)[0] + 10, p(0, 7.5)[1] + 5, t['down'], at='start', size=15)
    s.text(p(8.6, 0)[0] + 16, p(0, 1.6)[1], t['oliver'], at='start', bold=True)
    return s


def row_picture(t, num):
    s = Sheet(700, 440)
    p = s.plane(150, 385, 34, (0, 11), (0, 10), names=(t['x'], t['y']))
    s.line(*p(0, 10), *p(10, 0), BLUE, 3)
    s.line(*p(3, 10), *p(8, 0), ORANGE, 3)
    x, y = SOLUTION
    s.line(*p(x, 0), *p(x, y), GREY, 1.5, '5 5')
    s.line(*p(0, y), *p(x, y), GREY, 1.5, '5 5')
    s.dot(*p(x, y), INK, 7)
    s.text(p(x, 0)[0] + 14, p(0, y)[1] - 6, f"({x}{t['sep']} {y})", at='start', size=17, bold=True)
    s.text(p(8.6, 0)[0] + 16, p(0, 1.6)[1], t['oliver'], at='start', bold=True)
    s.text(p(3.6, 0)[0] + 10, p(0, 9.2)[1], t['alice'], bold=True, at='start')
    s.add(person('oliver', 590, 210, 1.0, -1), person('alice', 648, 210, 1.0, -1))
    s.line(572, 226, 608, 226, BLUE, 4)
    s.line(630, 226, 666, 226, ORANGE, 4)
    return s


def second_plane(s, t):
    return s.plane(210, 400, 21, (0, 12), (0, 17), step=2, names=(t['x2'], t['y2']))


def two_arrows(t, num):
    s = Sheet(700, 440)
    p = second_plane(s, t)
    s.arrow(*p(0, 0), *p(1, 2), TEA, 3.5)
    s.arrow(*p(0, 0), *p(1, 1), CIN, 3.5)
    s.text(p(1, 0)[0] + 2, p(0, 2)[1] - 8, t['onetea'], at='start', size=15)
    s.text(p(1, 0)[0] + 10, p(0, 1)[1] + 4, t['onecin'], at='start', size=15)
    s.ring(*p(*B), 11, 11, INK, 2, '')
    s.dot(*p(*B), INK, 4)
    s.text(p(10, 0)[0] + 18, p(0, 16)[1] + 5, f"{t['target']} ({B[0]}{t['sep']} {B[1]})", at='start', bold=True)
    return s


def walk(t, num):
    s = Sheet(700, 440)
    p = second_plane(s, t)
    for i in range(6):
        s.arrow(*p(i, 2 * i), *p(i + 1, 2 * i + 2), TEA, 3.5)
    for i in range(4):
        s.arrow(*p(6 + i, 12 + i), *p(7 + i, 13 + i), CIN, 3.5)
    s.ring(*p(*B), 11, 11, INK, 2, '')
    s.text(p(3.5, 0)[0] + 14, p(0, 6)[1], t['sixtea'], at='start', bold=True)
    s.text(p(8, 0)[0] + 6, p(0, 13)[1], t['fourcin'], at='start', bold=True)
    s.text(p(6, 0)[0] + 12, p(0, 12)[1] + 22, f"(6{t['sep']} 12)", at='start', size=15)
    s.text(p(10, 0)[0] + 18, p(0, 16)[1] + 5, f"({B[0]}{t['sep']} {B[1]})", at='start', size=15)
    return s


def table(t, num):
    s = Sheet(700, 300)
    x, y = 250, 104
    s.matrix(x, y, A, 62, 46)
    for place, word in ((x + 64, 'A'), (x + 199, 'x'), (x + 316, 'b')):
        s.text(place, 40, word, size=20, bold=True, italic=word == 'A')
    s.rect(x - 1, y - 1, 64, 99, 'none', TEA, 3, r=6)
    s.rect(x - 4, y + 47, 137, 52, 'none', BLUE, 3, r=6)
    s.text(x + 31, y - 14, t['tea'], TEA, bold=True)
    s.text(x + 98, y - 14, t['cin'], CIN, bold=True)
    s.matrix(x + 176, y, [['x'], ['y']], 46, 46)
    s.text(x + 252, y + 54, '=', size=20, bold=True)
    s.matrix(x + 288, y, [[v] for v in B], 56, 46)
    s.text(x + 20, 252, t['col'], bold=True, size=15, at='start')
    s.arrow(x + 31, 234, x + 31, y + 104, TEA, 2, head=8)
    s.text(200, 286, t['row'], bold=True, size=15, at='start')
    s.path(f'M{190} 280H{160}V{y + 73}H{x - 20}', stroke=BLUE, width=2)
    s.arrow(x - 30, y + 73, x - 13, y + 73, BLUE, 2, head=8)
    return s


def fates(t, num):
    s = Sheet(700, 470)
    for k, (coeff, right) in enumerate((((2, 1), 16), ((2, 2), 21), ((2, 2), 20))):
        x0 = 82 + k * 216
        s.text(x0 + 80, 24, t['heads'][k], size=15, bold=True)
        p = s.plane(x0, 212, 13, (0, 12), (0, 12), grid=False, numbers=False)
        s.line(*p(0, 10), *p(10, 0), BLUE, 7 if k == 2 else 3)
        a, b = coeff
        if k == 0:
            s.line(*p(2.2, 11.6), *p(8, 0), ORANGE, 3)
            s.dot(*p(*solve(((1, 1), coeff), (10, right))), INK, 6)
        else:
            s.line(*p(0, right / b), *p(right / a, 0), ORANGE, 3)
        q = s.plane(x0, 412, 13, (0, 12), (0, 22), grid=False, numbers=False, unit_y=7)
        if k:
            s.line(*q(0, 0), *q(11.4, 22.8), GREY, 1.5, '4 4')
        teas = 5 if k else SOLUTION[0]
        turn, end = (teas, 2 * teas), (10, 2 * teas + (10 - teas) * coeff[1])
        s.arrow(*q(0, 0), *q(*turn), TEA, 3, head=9)
        s.arrow(*q(*turn), *q(*end), CIN, 3, head=9)
        s.text(q(teas / 2, 0)[0] + 12, q(0, teas)[1] + 8, f"{teas} {t['tea']}", TEA, size=15, bold=True, at='start')
        s.text(q((teas + 10) / 2, 0)[0] + 10, q(0, (turn[1] + end[1]) / 2)[1] + 10, f"{10 - teas} {t['cin']}", CIN, size=15, bold=True, at='start')
        s.dot(*q(10, right), INK, 3.8)
        s.text(q(10, 0)[0] - 8, q(0, right)[1] - 5, f"(10{t['sep']} {right})", at='end', size=14)
        s.text(x0 + 80, 450, t['ends'][k], bold=True)
    s.text(10, 130, t['rows'], size=14, colour='#666', at='start')
    s.text(10, 336, t['cols'], size=14, colour='#666', at='start')
    return s


def corner(t, num):
    s = Sheet(700, 360)
    cx, cy = 340, 220
    s.poly([(cx, cy), (cx, 30), (130, 80), (130, 300)], BLUE, INK, 1.5, .18)
    s.poly([(cx, cy), (cx, 30), (560, 80), (560, 300)], ORANGE, INK, 1.5, .18)
    s.poly([(cx, cy), (130, 300), (350, 350), (560, 300)], TEA, INK, 1.5, .22)
    s.line(cx, cy, cx, 30, INK, 4)
    s.dot(cx, cy, INK, 8)
    s.text(230, 160, t['wall1'], bold=True)
    s.text(455, 160, t['wall2'], bold=True)
    s.text(350, 312, t['floor'], bold=True)
    s.text(cx, 20, t['edge'], size=15)
    s.line(cx + 10, cy + 4, 580, cy + 4, INK, 1.2)
    s.text(588, cy + 9, t['corner'], at='start', size=15)
    return s


def road(t, num):
    s, w, h = Sheet(700, 230), 150, 68
    boxes = [(8, 80), (184, 80), (368, 14), (368, 146), (542, 80)]
    for (x, y), (title, line) in zip(boxes, t['road'], strict=True):
        s.rect(x, y, w, h, SAND, INK, r=9)
        s.text(x + w / 2, y + 29, title, bold=True)
        s.text(x + w / 2, y + 51, line, size=14)
    for a, b in (((160, 114), (182, 114)), ((336, 104), (366, 62)), ((336, 124), (366, 166)), ((520, 62), (546, 78)), ((520, 166), (546, 150))):
        s.arrow(*a, *b, INK, 2, head=9)
    return s


PICTURES = [weighings, first_line, row_picture, two_arrows, walk, table, fates, corner, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
