"""The pictures of A2 2.6: the row of halls, three second machines, sizes as bars, Number Eight, two ways back, three clocks."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import LONG, alice, f, g, oliver, passes, split

GREEN, SKY, PEACH = '#4d7c5a', '#a9c3ef', '#f3c9a5'
TEXT = {
    'en': dict(halls=('first hall', 'middle hall', 'last hall'), small='small room', zero='always 0', gone='gone', turn='in pairs',
               sizes='dimension', twins='twins', came='brought', goes='goes on', clocks=('two hours', 'four hours', 'two hours'),
               doubles='double', parity='even or odd',
               road=[('A dial at 0', 'nothing is broken'), ('Exact', 'im f = ker g'), ('Small rooms', 'injective, surjective'),
                     ('Stuck door', '5 = 2 + 3'), ('Longer row', '1 − 3 + 4 − 2 = 0'), ('Way back', 'a choice')],
               titles=['A small room, three halls with one, two and one dial, and again a small room. The dials show 3, then 3 and 3, then 0',
                       'The plane of pairs, three times, with the line of twins in blue and what the second machine forgets in orange',
                       'Three bars of the heights 2, 5 and 3. The bar in the middle has a part of 2 and a part of 3',
                       'Eight dials in a row. 3 goes to 2, 2 goes to 1, 1 and 4 are gone, 5 with 6 and 7 with 8 work in pairs',
                       'Four bars of the heights 1, 3, 4 and 2, joined by bands of the heights 1, 2 and 2',
                       'The pair (5, 2), reached from the twin (2, 2) with (3, 0) and from the twin (5, 5) with (0, −3)',
                       'Clocks with two, four and two hours and arrows from hour to hour',
                       'Six steps from a dial at 0 to the choice of a way back']),
    'vi': dict(halls=('gian đầu', 'gian giữa', 'gian cuối'), small='buồng nhỏ', zero='luôn cho 0', gone='mất', turn='từng đôi',
               sizes='số chiều', twins='sinh đôi', came='gửi đến', goes='đi tiếp', clocks=('hai giờ', 'bốn giờ', 'hai giờ'),
               doubles='nhân đôi', parity='chẵn hay lẻ',
               road=[('Mặt số chỉ 0', 'chẳng có gì hỏng'), ('Khớp', 'im f = ker g'), ('Hai buồng nhỏ', 'đơn ánh, toàn ánh'),
                     ('Cửa bị kẹt', '5 = 2 + 3'), ('Dãy dài hơn', '1 − 3 + 4 − 2 = 0'), ('Đường về', 'một lựa chọn')],
               titles=['Một buồng nhỏ, ba gian lớn có một, hai và một mặt số, rồi lại một buồng nhỏ. Các mặt số chỉ 3, rồi 3 và 3, rồi 0',
                       'Mặt phẳng các cặp số, vẽ ba lần, với đường các cặp sinh đôi màu xanh và những gì máy thứ hai quên màu cam',
                       'Ba thanh cao 2, 5 và 3. Thanh ở giữa có một phần cao 2 và một phần cao 3',
                       'Tám mặt số xếp hàng. Số ở 3 sang 2, ở 2 sang 1, ở 1 và 4 thì mất, 5 với 6 và 7 với 8 chạy từng đôi',
                       'Bốn thanh cao 1, 3, 4 và 2, nối với nhau bằng các dải cao 1, 2 và 2',
                       'Cặp (5, 2), tới được từ cặp sinh đôi (2, 2) cùng với (3, 0) và từ cặp sinh đôi (5, 5) cùng với (0, −3)',
                       'Các đồng hồ hai, bốn và hai giờ với những mũi tên từ giờ này sang giờ kia',
                       'Sáu bước từ một mặt số chỉ 0 đến việc chọn một đường về']),
}


def dial(s, x, y, n, fill='#fffdf7'):
    s.ring(x, y, 24, colour=INK, width=2, dash='')
    s.dot(x, y, fill, 23)
    s.text(x, y + 8, n, size=22, bold=True)


def halls(t, num):
    s, x, edges = Sheet(700, 280), 12, []
    for w in (62, 124, 168, 124, 62):
        s.rect(x, 62, w, 150, SAND if w > 62 else '#fffdf7', INK, 2.2, r=3)
        edges.append((x, x + w))
        x += w + 34
    for a, b in zip(edges, edges[1:], strict=False):
        s.arrow(a[1] + 3, 102, b[0] - 3, 102, GREY, 4, head=12)
    for k, (a, b) in enumerate(edges):
        if k in (0, 4):
            s.text((a + b) / 2, 145, 0, size=22, bold=True)
            s.text((a + b) / 2 + (8 if k == 0 else -8), 238, t['small'], size=15)
        else:
            s.text((a + b) / 2, 46, t['halls'][k - 1], size=17, bold=True)
    mid = [(a + b) / 2 for a, b in edges]
    dial(s, mid[1], 102, 3)
    for dx, n in zip((-38, 38), f(3), strict=True):
        dial(s, mid[2] + dx, 102, n)
    dial(s, mid[3], 102, g(f(3)))
    s.text((edges[1][1] + edges[2][0]) / 2, 252, 'x \u21a6 (x, x)', BLUE, size=17, bold=True)
    s.text((edges[2][1] + edges[3][0]) / 2, 252, '(x, y) \u21a6 x \u2212 y', BLUE, size=17, bold=True)
    for k in (1, 2):
        m = (edges[k][1] + edges[k + 1][0]) / 2
        s.line(m, 110, m, 234, BLUE, 1.4, '3 4')
    s.add(person('oliver', mid[3] + 14, 209, .6, -1), person('alice', mid[2], 209, .68, 1))
    return s


def planes(t, num):
    s, u = Sheet(700, 275), 18
    for k, word in enumerate(('x \u2212 y', t['zero'], 'x')):
        p = Plane(118 + 232 * k, 135, u)
        r = 5.6
        s.rect(*p(-r, r), 2 * r * u, 2 * r * u, PEACH if k == 1 else '#fffdf7', GREY, 1.2)
        s.line(*p(-r, 0), *p(r, 0), GREY, 1.2)
        s.line(*p(0, -r), *p(0, r), GREY, 1.2)
        if k == 0:
            s.line(*p(-5.2, -5.2), *p(5.2, 5.2), PEACH, 15)
        if k == 2:
            s.line(*p(0, -5.3), *p(0, 5.3), PEACH, 15)
        s.line(*p(-5.2, -5.2), *p(5.2, 5.2), BLUE, 3.5)
        if k == 1:
            s.dot(*p(5, 2), INK, 5)
            s.text(p(5, 2)[0] - 4, p(5, 2)[1] + 22, '(5, 2)', at='end', size=16)
        if k == 2:
            s.dot(*p(3, 3), INK, 5)
            s.text(p(3, 3)[0] + 6, p(3, 3)[1] + 20, '(3, 3)', at='start', size=16)
        s.text(p(r, 0)[0] - 8, p(0, 0)[1] + 16, 'x', size=16, italic=True)
        s.text(p(0, r)[0] + 17, p(0, r)[1] + 14, 'y', size=16, italic=True)
        s.text(p(0, 0)[0], 264, word, size=18, bold=True)
    return s


def bars(s, row, left, step, unit, base, t, width=74, tints=(BLUE, ORANGE, GREEN)):
    """Bars of an exact row: below what was brought, above what goes on; bands join the equal parts."""
    out = passes(row)
    for k, n in enumerate(row):
        x, came = left + step * k, out[k - 1] if k else 0
        if k + 1 < len(row):
            y, c, x2 = base - unit * came, out[k], left + step * (k + 1)
            s.poly([(x + width, y), (x + width, y - unit * c), (x2, base - unit * c), (x2, base)], tints[k], opacity=.16)
            s.rect(x, y - unit * c, width, unit * c, tints[k], INK, 1.5, opacity=.55)
        if came:
            s.rect(x, base - unit * came, width, unit * came, tints[k - 1], INK, 1.5, opacity=.55)
        for i in range(1, n):
            s.line(x, base - unit * i, x + width, base - unit * i, INK, .8)
        s.text(x + width / 2, base + 26, n, size=20, bold=True)
    return out


def three(t, num):
    s = Sheet(700, 290)
    bars(s, (2, 5, 3), 150, 180, 40, 235, t, 90)
    for k, word in enumerate(t['halls']):
        s.text(195 + 180 * k, 283, word, size=16)
    s.text(112, 261, t['sizes'], at='end', size=16)
    s.text(375, 181, t['came'], size=16, bold=True)
    s.text(375, 100, t['goes'], size=16, bold=True)
    return s


def eight(t, num):
    s, xs = Sheet(700, 210), [50 + 86 * k for k in range(8)]
    for k, x in enumerate(xs):
        lost = k in (0, 3)
        s.rect(x - 30, 70, 60, 60, PEACH if lost else SAND, INK, 2, r=30)
        s.text(x, 108, k + 1, size=22, bold=True)
        if lost:
            s.arrow(x, 134, x, 172, ORANGE, 3)
            s.text(x, 196, t['gone'], ORANGE, size=17, bold=True)
    for a, b in ((2, 1), (1, 0)):
        s.arrow(xs[a] - 31, 100, xs[b] + 32, 100, BLUE, 3)
    for a in (4, 6):
        s.arrow(xs[a] + 31, 92, xs[a + 1] - 32, 92, BLUE, 3)
        s.arrow(xs[a + 1] - 31, 110, xs[a] + 32, 110, BLUE, 3)
        s.text((xs[a] + xs[a + 1]) / 2, 50, t['turn'], size=16)
    return s


def four(t, num):
    s = Sheet(700, 250)
    bars(s, LONG, 112, 155, 42, 205, t, 76)
    s.text(96, 231, t['sizes'], at='end', size=15)
    return s


def ways(t, num):
    s, p = Sheet(700, 440), Plane(260, 285, 43)
    for k in range(-3, 7):
        s.line(*p(-3.3, k), *p(6.6, k), PALE, 1) if k > -4 else None
        s.line(*p(k, -3.4), *p(k, 6.3), PALE, 1)
    s.line(*p(-3.3, 0), *p(6.6, 0), PEACH, 7)
    s.line(*p(0, -3.4), *p(0, 6.3), PEACH, 7)
    s.line(*p(-3.2, -3.2), *p(6.1, 6.1), SKY, 7)
    v = (5, 2)
    for back, dx, dy, at in ((oliver, -12, -12, 'end'), (alice, -12, -8, 'end')):
        twin, way = split(v, back)
        s.arrow(*p(0, 0), *p(*twin), BLUE, 3.4)
        s.arrow(*p(*twin), *p(*v), ORANGE, 3.4)
        s.dot(*p(*way), ORANGE, 6)
        s.text(p(*twin)[0] + dx, p(*twin)[1] + dy, f'({twin[0]}, {twin[1]})', BLUE, at, 18, bold=True)
    s.dot(*p(0, 0), INK, 5)
    s.dot(*p(*v), INK, 7)
    s.text(p(*v)[0] + 14, p(*v)[1] + 6, '(5, 2)', at='start', size=19, bold=True)
    s.text(p(3, 0)[0], p(3, 0)[1] + 27, '(3, 0)', ORANGE, size=18, bold=True)
    s.text(p(0, -3)[0] - 12, p(0, -3)[1] + 6, '(0, \u22123)', ORANGE, 'end', 18, bold=True)
    s.text(p(6.2, 6.1)[0] + 2, p(6.2, 6.1)[1] + 12, t['twins'], BLUE, 'start', 17, bold=True)
    s.text(p(6.6, 0)[0] + 10, p(0, 0)[1] + 6, 's', ORANGE, 'start', 20, bold=True, italic=True)
    s.text(p(0, 6.3)[0] - 10, p(0, 6.3)[1] + 16, 'r', ORANGE, 'end', 20, bold=True, italic=True)
    return s


def clocks(t, num):
    s = Sheet(700, 330)
    spots = [[(100, 110), (100, 210)], [(350, 70), (440, 160), (350, 250), (260, 160)], [(600, 110), (600, 210)]]
    for (x, y, r), word in zip(((100, 160, 50), (350, 160, 90), (600, 160, 50)), t['clocks'], strict=True):
        s.ring(x, y, r, colour=GREY, width=2, dash='')
        s.text(x, 312, word, size=17, bold=True)

    def go(a, b, colour):
        (x, y), (u, v) = a, b
        d = ((u - x) ** 2 + (v - y) ** 2) ** .5
        c, e = (u - x) / d, (v - y) / d
        s.arrow(x + 21 * c, y + 21 * e, u - 22 * c, v - 22 * e, colour, 2.6)

    for h in range(2):
        go(spots[0][h], spots[1][2 * h % 4], BLUE)
    for h in (3, 1, 0, 2):
        go(spots[1][h], spots[2][h % 2], GREY if h % 2 else BLUE)
    for k, hours in enumerate(spots):
        for h, (x, y) in enumerate(hours):
            s.dot(x, y, INK, 19)
            s.dot(x, y, SKY if k == 1 and h % 2 == 0 else '#fffdf7', 17.4)
            s.text(x, y + 7, h, size=20, bold=True)
    s.text(205, 40, t['doubles'], size=17)
    s.text(495, 40, t['parity'], size=17)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((halls, planes, three, eight, four, ways, clocks, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
