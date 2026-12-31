"""The pictures of D1 14.3, drawn from the cards and the lists in sums.py."""
from itertools import combinations
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, PALE, SAND, Sheet, both
from sums import CARDS, LISTS, colour, combine, pattern

RED, PURPLE = '#c2362b', '#7a4fa3'
LOOK = {'red': (RED, ''), 'blue': (BLUE, '7 6'), 'purple': (PURPLE, '1 7')}
TEXT = {
    'en': dict(
        kinds=['know each other', 'strangers', 'cousins'], guests=['on the one side', 'the guest', 'on the other side'],
        glass=['through the glasses', 'without the glasses'], other='other lines',
        split=['6 cousins', '5 friends', '5 strangers'], cellist='the cellist', sixteen='6 + 5 + 5 = 16 lines', if2='two of the six are cousins:', trio='a purple trio', if0='no two of the six are cousins:', trio0='a red or a blue trio',
        cards=['guest X', 'guest Y', 'guest Z'], place='place', twice='place 4 changes twice', lists=['blue list', 'purple list'],
        one='all lines of one guest', allred='all red lines',
        road=[('A third colour', 'cousins, purple dots'), ('Dark glasses', 'two colours look alike'), ('Two colours left', 'so a number exists'),
              ('Split at one guest', '17 guests are enough'), ('Cards for 16', 'and no trio'), ('Both halves', 'R(3,3,3) = 17')],
        titles=['Three kinds of lines: red full, blue dashed, purple dotted', 'Six guests seen through the glasses with one kind of line, and without them with two kinds',
                'One guest with sixteen lines to six cousins, five friends and five strangers', 'Three place cards with four signs each and the patterns between them',
                'Two triangle tables of combined patterns', 'Sixteen guests: the fifteen lines of one guest, and all forty red lines', 'Six steps from three colours to the number 17']),
    'vi': dict(
        kinds=['quen nhau', 'người lạ', 'họ hàng'], guests=['họ bên nội', 'vị khách', 'họ bên ngoại'],
        glass=['nhìn qua kính', 'bỏ kính ra'], other='nét khác',
        split=['6 người họ hàng', '5 người quen', '5 người lạ'], cellist='cô nhạc công', sixteen='6 + 5 + 5 = 16 nét', if2='hai trong sáu người là họ hàng của nhau:', trio='bộ ba tím', if0='sáu người không ai có họ với ai:', trio0='bộ ba đỏ hoặc xanh',
        cards=['khách X', 'khách Y', 'khách Z'], place='vị trí', twice='vị trí 4 đổi hai lần', lists=['danh sách xanh', 'danh sách tím'],
        one='mọi nét của một vị khách', allred='tất cả các nét đỏ',
        road=[('Màu thứ ba', 'họ hàng, nét tím chấm'), ('Cặp kính râm', 'hai màu trông như một'), ('Còn hai màu', 'nên có một con số'),
              ('Chia theo một người', '17 khách là đủ'), ('Thẻ cho 16 khách', 'không có bộ ba nào'), ('Đủ hai nửa', 'R(3,3,3) = 17')],
        titles=['Ba loại nét: đỏ liền, xanh đứt, tím chấm', 'Sáu vị khách, qua kính chỉ thấy một loại nét, bỏ kính ra thì thấy hai loại',
                'Một vị khách có mười sáu nét, sang sáu người họ hàng, năm người quen và năm người lạ', 'Ba tấm thẻ tên, mỗi thẻ có bốn dấu, và các mẫu khác nhau giữa chúng',
                'Hai bảng tam giác của các mẫu ghép', 'Mười sáu vị khách: mười lăm nét của một người, và cả bốn mươi nét đỏ', 'Sáu bước từ ba màu đến con số 17']),
}


def link(s, p, q, which, width=3):
    c, dash = LOOK[which]
    s.line(*p, *q, c, width + (.8 if which == 'purple' and width > 2 else 0), dash)


def circle(n, cx, cy, r, turn=0):
    return [(cx + r * sin(2 * pi * (i + turn) / n), cy - r * cos(2 * pi * (i + turn) / n)) for i in range(n)]


def kinds(t):
    s = Sheet(700, 250)
    a, b, c = (200, 70), (350, 150), (500, 70)
    link(s, a, b, 'purple')
    link(s, b, c, 'purple')
    link(s, a, c, 'blue')
    for p in (a, b, c):
        s.dot(*p, INK, 14)
    s.text(110, 76, t['guests'][0], size=15)
    s.text(350, 188, t['guests'][1], size=15)
    s.text(590, 76, t['guests'][2], size=15)
    for x, which, word in ((50, 'red', t['kinds'][0]), (290, 'blue', t['kinds'][1]), (500, 'purple', t['kinds'][2])):
        link(s, (x, 228), (x + 56, 228), which)
        s.text(x + 68, 233, word, at='start', size=15)
    return s


def glasses(t):
    s = Sheet(700, 310)
    purple = {(0, 1), (0, 2), (1, 2), (3, 4), (2, 3), (4, 5)}
    for cx, open_, word in ((180, False, t['glass'][0]), (520, True, t['glass'][1])):
        at = circle(6, cx, 130, 100)
        if open_:
            s.poly([at[0], at[1], at[2]], fill=PURPLE, opacity=.16)
        for e in combinations(range(6), 2):
            if open_:
                link(s, at[e[0]], at[e[1]], 'purple' if e in purple else 'blue', 3 if e in ((0, 1), (0, 2), (1, 2)) else 2)
            else:
                s.line(*at[e[0]], *at[e[1]], GREY, 2)
        for p in at:
            s.dot(*p, INK, 12)
        s.text(cx, 268, word, bold=True)
    s.text(180, 292, t['other'], size=15)
    s.text(520, 292, f"{t['kinds'][1]}, {t['kinds'][2]}", size=15)
    return s


def split(t):
    s = Sheet(700, 480)
    c = (350, 40)
    for x0, n, which, word in ((130, 6, 'purple', t['split'][0]), (380, 5, 'red', t['split'][1]), (590, 5, 'blue', t['split'][2])):
        at = [(x0 + 36 * (i - (n - 1) / 2), 140) for i in range(n)]
        for p in at:
            link(s, c, p, which, 2.4)
        for p in at:
            s.dot(*p, GREY, 11)
        s.text(x0, 174, word, bold=True)
    s.dot(*c, INK, 16, 'C')
    s.text(376, 32, t['cellist'], at='start', bold=True)
    s.text(350, 204, t['sixteen'], bold=True)
    s.line(20, 222, 680, 222, PALE, 1.5)
    # below on the left: two of the six cousins are cousins of each other
    c, at = (175, 292), [(175 + 44 * (i - 2.5), 394) for i in range(6)]
    s.poly([c, at[1], at[4]], fill=PURPLE, opacity=.14)
    for p in at:
        link(s, c, p, 'purple', 2.4)
    link(s, at[1], at[4], 'purple', 3)
    for p in at:
        s.dot(*p, GREY, 11)
    s.dot(*c, INK, 14, 'C')
    # below on the right: only red and blue lines among the six, for example the plan of 14.1
    six, red = circle(6, 525, 354, 82), {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (0, 5), (2, 5)}
    s.poly([six[1], six[3], six[5]], fill=BLUE, opacity=.14)
    for e in combinations(range(6), 2):
        link(s, six[e[0]], six[e[1]], 'red' if e in red else 'blue', 2.4)
    for p in six:
        s.dot(*p, GREY, 11)
    for x, first, second in ((175, t['if2'], t['trio']), (525, t['if0'], t['trio0'])):
        s.text(x, 250, first, size=15)
        s.text(x, 466, second, bold=True)
    return s


def signs(s, x, y, card, r=9, gap=34):
    for i, v in enumerate(card):
        s.path(f'M{x + i * gap - r} {y} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0', fill=INK if v else '#fff', stroke=INK, width=2)


def cards(t):
    s = Sheet(700, 320)
    x, y = (1, 0, 0, 1), (1, 1, 0, 0)
    z = tuple(v ^ (i + 1 in (3, 4)) for i, v in enumerate(y))
    x0 = 300
    s.text(x0 - 40, 34, t['place'], at='end', size=15)
    for i in range(4):
        s.text(x0 + 34 * i, 34, i + 1, GREY)
    s.rect(x0 + 34 * 3 - 17, 46, 34, 236, SAND, None)
    for k, (card, word) in enumerate(zip((x, y, z), t['cards'], strict=True)):
        yy = 72 + 92 * k
        s.rect(x0 - 28, yy - 24, 158, 48, 'none', INK, 1.5, 6)
        signs(s, x0, yy, card)
        s.text(x0 - 40, yy + 5, word, at='end', bold=True)
    for k, (p, q) in enumerate(((x, y), (y, z))):
        yy = 72 + 92 * k + 46
        for i in pattern(p, q):
            s.arrow(x0 + 34 * (i - 1), yy - 18, x0 + 34 * (i - 1), yy + 18, INK, 2, head=8)
        s.text(x0 + 146, yy + 5, ','.join(map(str, pattern(p, q))), bold=True, at='start')
    s.line(490, 72, 520, 72, INK, 1.5)
    s.line(520, 72, 520, 256, INK, 1.5)
    s.line(490, 256, 520, 256, INK, 1.5)
    s.text(534, 169, ','.join(map(str, pattern(x, z))), bold=True, at='start')
    s.text(x0 + 51, 306, t['twice'], size=15)
    assert combine(pattern(x, y), pattern(y, z)) == pattern(x, z)
    return s


def pairs(t):
    s = Sheet(700, 290)
    for x0, name, word, c in ((30, 'blue', t['lists'][0], BLUE), (364, 'purple', t['lists'][1], PURPLE)):
        some = [','.join(map(str, p)) for p in LISTS[name]]
        w, h = 62, 36
        s.text(x0 + 183, 28, word, bold=True)
        for j in range(1, 5):
            s.text(x0 + 24 + (j + .5) * w - 26, 62, some[j], c, bold=True)
        for i in range(4):
            s.text(x0 + 14, 98 + i * (h + 8), some[i], c, bold=True)
            for j in range(i + 1, 5):
                got = combine(LISTS[name][i], LISTS[name][j])
                s.cell(x0 + 24 + j * w - 24, 74 + i * (h + 8), w - 6, h, ','.join(map(str, got)), PALE, 1)
    return s


def sixteen(t):
    s = Sheet(700, 380)
    order = sorted(CARDS, key=lambda c: (sum(v << i for i, v in enumerate(c)) ^ (sum(v << i for i, v in enumerate(c)) >> 1)))
    for cx, first, word in ((178, True, t['one']), (522, False, t['allred'])):
        at = dict(zip(CARDS, circle(16, cx, 176, 140), strict=True))
        for p, q in combinations(order, 2):
            which = colour(p, q)
            if first and CARDS[0] in (p, q):
                link(s, at[p], at[q], which, 2.8)
            elif not first and which == 'red':
                link(s, at[p], at[q], 'red', 1.5)
        for card, (x, y) in at.items():
            s.rect(x - 21, y - 9, 42, 18, '#fff', INK, 1.2, 4)
            signs(s, x - 13.5, y, card, 3, 9)
        s.text(cx, 364, word, bold=True)
    return s


def draw(lang, t, num):
    road = Sheet(700, 206)
    road.road(t['road'])
    for i, s in enumerate((kinds(t), glasses(t), split(t), cards(t), pairs(t), sixteen(t), road)):
        s.save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
