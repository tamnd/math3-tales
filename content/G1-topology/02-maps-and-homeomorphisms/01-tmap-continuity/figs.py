"""Pictures of tale 2.1: two postmen, a blue piece of the street, and a doll's house whose list of open sets is all that it has."""
from fractions import Fraction as F

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HONEST, QUICK, RENT, back, lands, place

RED = '#b3392b'
ONE = ('edmund', dict(coat='#2a6fbb', hair='#3b3a36'))
TWO = ('edmund', dict(coat='#d9730d', hair='#7b4b2a'))

TEXT = {
    'en': dict(first='the first postman', second='the second postman', gate='gate', tile='red tile', noon='noon', lunch='2 to 3, lunch', hour='{} o\'clock', jump='at 2 o\'clock',
               time='time', street='place', hears='V', whens='the moments', room='room on both sides: open', noroom='no room before 2: not open', keyd='dashed edge: not in the set', keys='solid edge: in the set',
               times='moments', places='places', lunchtitle='at lunch', turntitle='turning round at house 3', onepoint='one point: not open', edge='3 is reached, 3.1 is not: not open', uopen='open',
               attic='c  attic', landing='b  landing', kitchen='a  kitchen', door='front door', none='nothing', refuse='not on the list',
               home='home', tonight='tonight', who='who comes to the kitchen?', bad='{b} is not open: torn', good='{a} is open, and so are the others',
               road=[('A map', 'from X to Y'), ('Paint a piece', 'an open set V of Y'), ('Who arrives?', 'the set f⁻¹(V)'), ('Look in the list', 'is it open in X?'), ('Paint the next', 'a basis is enough'), ('No piece is bad', 'f is continuous'), ('One bad piece', 'f is torn')], yes='yes', no='no',
               titles=['Two rows of houses with the gate at 0. The first postman passes all houses. The second vanishes at house 2 and stands at house 4.',
                       'Two graphs of place against time with a painted strip from 3.5 to 4.5 and the moments that lead into it.',
                       'Two pairs of lines. An open piece of time goes to one point at lunch, and to a piece with one end included when the postman turns round.',
                       'A house with the rooms a, b, c from bottom to top, and four small houses with the rooms that can be rented together.',
                       'Two nights of the dolls with arrows from home to bed. The rooms that lead to the kitchen are marked.',
                       'A chart: a map, paint a piece, who arrives, look in the list. Yes leads to the next piece and at last to a continuous map, no leads to a torn map.']),
    'vi': dict(first='người đưa thư thứ nhất', second='người đưa thư thứ hai', gate='cổng', tile='gạch đỏ', noon='12 giờ trưa', lunch='2 đến 3 giờ, ăn trưa', hour='{} giờ', jump='lúc 2 giờ',
               time='giờ', street='vị trí', hears='V', whens='các thời điểm', room='hai bên đều còn khoảng trống: mở', noroom='thiếu khoảng trước 2 giờ: không mở', keyd='mép đứt: không thuộc tập', keys='mép liền: thuộc tập',
               times='thời gian', places='vị trí', lunchtitle='lúc ăn trưa', turntitle='quay lại ở nhà số 3', onepoint='một điểm: không mở', edge='tới 3 mà không tới 3,1: không mở', uopen='mở',
               attic='c  gác mái', landing='b  chiếu nghỉ', kitchen='a  bếp', door='cửa vào', none='không gì cả', refuse='không có trong danh sách',
               home='ở nhà', tonight='đêm nay', who='ai đến ngủ ở bếp?', bad='{b} không mở: rách', good='{a} mở, các tập khác cũng vậy',
               road=[('Một ánh xạ', 'từ X đến Y'), ('Tô một mảng', 'tập mở V của Y'), ('Ai đến đó?', 'tập f⁻¹(V)'), ('Tra danh sách', 'có mở trong X không?'), ('Tô mảng khác', 'chỉ cần một cơ sở'), ('Mảng nào cũng tốt', 'f liên tục'), ('Một mảng hỏng', 'f bị rách')], yes='có', no='không',
               titles=['Hai dãy nhà, cổng ở số 0. Người đưa thư thứ nhất đi qua mọi nhà. Người thứ hai biến mất ở nhà số 2 và hiện ra ở nhà số 4.',
                       'Hai đồ thị vị trí theo thời gian, có dải sơn từ 3,5 đến 4,5 và các thời điểm dẫn vào dải ấy.',
                       'Hai cặp đường thẳng. Một khoảng thời gian mở đi vào một điểm lúc ăn trưa, và vào một khoảng có lấy một đầu khi người đưa thư quay lại.',
                       'Ngôi nhà có ba phòng a, b, c từ dưới lên, và bốn ngôi nhà nhỏ với những phòng thuê được cùng nhau.',
                       'Hai đêm của búp bê, mũi tên đi từ nhà đến chỗ ngủ. Các phòng dẫn đến bếp được đánh dấu.',
                       'Sơ đồ: một ánh xạ, tô một mảng, ai đến đó, tra danh sách. Nếu có thì tô mảng khác, cuối cùng ánh xạ liên tục. Nếu không thì ánh xạ bị rách.']),
}


def edge(s, x1, y1, x2, y2, solid, width=2.5):
    s.line(x1, y1, x2, y2, INK, width, '' if solid else '4 5')


def house(s, x, y, n, w=34):
    s.poly([(x - w / 2, y - 26), (x, y - 46), (x + w / 2, y - 26)], fill=SAND, stroke=INK, width=1.5)
    s.rect(x - w / 2, y - 26, w, 26, SAND, INK)
    s.text(x, y - 7, n, size=16, bold=True)


def street(t, num):
    s = Sheet(700, 412)
    for top, day, who, name in ((0, HONEST, ONE, 'first'), (206, QUICK, TWO, 'second')):
        ground = top + 160
        s.text(20, top + 24, t[name], at='start', bold=True)
        x = lambda p: 62 + 96 * float(p)
        s.line(30, ground, 676, ground, INK, 2)
        s.line(x(0) - 10, ground, x(0) - 10, ground - 34, INK, 4)
        s.line(x(0) + 10, ground, x(0) + 10, ground - 34, INK, 4)
        s.text(x(0), ground - 42, t['gate'], size=14)
        for n in range(1, 7):
            house(s, x(n), ground - 1, n)
        s.rect(x(2) - 14, ground + 1, 28, 9, RED)
        if day is QUICK:
            s.text(x(2) + 20, ground + 24, t['tile'], at='start', size=14)
            s.path(f'M{x(2)} {ground - 54}C{x(2) + 40} {ground - 118} {x(4) - 40} {ground - 118} {x(4)} {ground - 54}', stroke=GREY, width=2, extra='stroke-dasharray="3 6"')
            s.text(x(3), ground - 112, t['jump'], size=14)
        marks = [(0, t['noon']), (1, t['hour'].format(1))] + ([(2, t['lunch']), (4, t['hour'].format(4)), (6, t['hour'].format(5))] if day is HONEST else
                                                              [(4, t['hour'].format(2)), (5, t['hour'].format(3)), (6, t['hour'].format(4))])
        for p, words in marks:
            s.text(x(p), ground + 24, words, size=14)
        s.add(kit.person(who, round(x(1.5) if day is HONEST else x(1.5)), ground, .72, 1))
        if day is QUICK:
            s.add(kit.person(who, round(x(4.5)), ground, .72, 1))
    assert place(HONEST, 4) == 4 and place(QUICK, 3) == 5
    return s


def paint(t, num):
    s = Sheet(700, 424)
    low, high = F(7, 2), F(9, 2)
    for x0, day, colour, name, verdict in ((62, HONEST, INK, 'first', 'room'), (412, QUICK, INK, 'second', 'noroom')):
        y0 = 310
        s.text(x0 + 116, 26, t[name], bold=True)
        s.rect(x0, y0 - 40 * 4.5, 238, 40, BLUE, opacity=.2)
        for v in (low, high):
            edge(s, x0, y0 - 40 * float(v), x0 + 238, y0 - 40 * float(v), False, 1.8)
        p = s.plane(x0, y0, 44, (0, 5), (0, 6), grid=False, unit_y=40, names=(t['time'] if day is QUICK else '', t['street']), num=num)
        s.text(x0 + 16, y0 - 40 * 4 + 6, 'V', at='start', size=17, bold=True)
        for a, b, start, speed in day:
            s.line(*p(float(a), float(start)), *p(float(b), float(start + speed * (b - a))), colour, 3)
        (a, ain, b, bin), = lands(day, low, high)
        ya, yb = place(day, a), place(day, b)
        for u, v in ((a, ya), (b, yb)):
            s.line(*p(float(u), float(v)), *p(float(u), 0), ORANGE, 1.5, '2 5')
        s.rect(p(float(a), 0)[0], y0 - 7, 44 * float(b - a), 14, ORANGE, opacity=.55)
        edge(s, p(float(a), 0)[0], y0 - 13, p(float(a), 0)[0], y0 + 6, ain, 3)
        edge(s, p(float(b), 0)[0], y0 - 13, p(float(b), 0)[0], y0 + 6, bin, 3)
        if day is QUICK:
            s.dot(*p(2, 4), INK, 5)
            s.add(f'<circle cx="{p(2, 2)[0]}" cy="{p(2, 2)[1]}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        s.text(x0 + 116, y0 + 50, t[verdict], size=15)
    s.line(120, 396, 120, 416, INK, 3, '4 5')
    s.text(132, 411, t['keyd'], at='start', size=14)
    s.line(420, 396, 420, 416, INK, 3)
    s.text(432, 411, t['keys'], at='start', size=14)
    return s


def forward(t, num):
    s = Sheet(700, 264)
    u = 66
    for x0, (a, b), (c, d), title, words, walk in ((54, (2.25, 2.75), (2, 2), 'lunchtitle', 'onepoint', lambda v: 2), (396, (2, 4), (2, 3), 'turntitle', 'edge', lambda v: 3 - abs(v - 3))):
        x = lambda v: x0 + u * (v - 1)
        s.text(x0 + 1.5 * u + 6, 24, t[title], bold=True)
        for y, name in ((70, 'times'), (184, 'places')):
            s.line(x(.8), y, x(4.3), y, GREY, 2)
            for n in (1, 2, 3, 4):
                s.line(x(n), y - 5, x(n), y + 5, GREY, 2)
                s.text(x(n), y - 19 if y == 70 else y + 24, n, size=14)
            s.text(x(4.3) + 6, y + 5, t[name], at='start', size=14)
        s.rect(x(a), 63, x(b) - x(a), 14, ORANGE, opacity=.55)
        for v in (a, b):
            edge(s, x(v), 58, x(v), 82, False, 3)
        for k in range(1, 6):
            v = a + (b - a) * k / 6
            s.arrow(x(v), 84, x(walk(v)), 172, GREY, 1.5, head=8)
        if c == d:
            s.dot(x(c), 184, BLUE, 7)
        else:
            s.rect(x(c), 177, x(d) - x(c), 14, BLUE, opacity=.4)
            edge(s, x(c), 172, x(c), 196, False, 3)
            edge(s, x(d), 172, x(d), 196, True, 3)
        s.text(x0 + 1.5 * u + 6, 240, t[words], size=15)
    return s


def rooms(s, x, y, w, h, painted=(), labels=None, colour=BLUE):
    """The house with its lowest line at y. The rooms are a, b, c from below."""
    s.poly([(x - 10, y - 3 * h), (x + w / 2, y - 3 * h - w * .32), (x + w + 10, y - 3 * h)], fill=SAND, stroke=INK)
    for i, r in enumerate('abc'):
        s.rect(x, y - (i + 1) * h, w, h, colour if r in painted else '#fff', INK, 2, opacity=.35 if r in painted else 1)
        s.text(x + (w / 2 if labels is None else 16), y - (i + .5) * h + 6, labels[i] if labels else r, at='middle' if labels is None else 'start', bold=labels is None)


def dolls(t, num):
    s = Sheet(700, 300)
    rooms(s, 40, 262, 190, 58, labels=[t['kitchen'], t['landing'], t['attic']])
    s.rect(206, 222, 24, 40, INK)
    s.text(218, 284, t['door'], size=14)
    for i, room in enumerate(sorted(RENT, key=len)):
        x = 292 + 100 * i
        rooms(s, x, 142, 56, 28, room)
        s.text(x + 28, 168, '∅' if not room else '{' + ', '.join(sorted(room)) + '}', size=15)
    rooms(s, 392, 278, 56, 24, 'b', colour=ORANGE)
    s.line(384, 282, 456, 206, INK, 3)
    s.text(470, 244, '{b}   ' + t['refuse'], at='start', size=15)
    return s


def nights(t, num):
    s = Sheet(700, 322)
    for x0, order, words in ((28, 'bac', 'bad'), (380, 'acc', 'good')):
        source = back(order, 'a')
        s.text(x0 + 60, 24, t['home'], bold=True)
        s.text(x0 + 232, 24, t['tonight'], bold=True)
        rooms(s, x0 + 25, 262, 70, 62, source, colour=ORANGE)
        rooms(s, x0 + 197, 262, 70, 62, 'a')
        for i, bed in enumerate(order):
            y1, y2 = 262 - (i + .5) * 62, 262 - ('abc'.index(bed) + .5) * 62
            s.arrow(x0 + 102, y1, x0 + 190, y2 + (6 if order == 'acc' and i == 1 else 0), INK, 2.5)
        s.text(x0 + 146, 300, t[words], size=15)
    s.line(350, 20, 350, 300, PALE, 2)
    return s


def chart(s, boxes, links, w=196, h=62):
    """Boxes with a title and a short line at (x, y), and arrows between them. An arrow leaves on the side that looks at the other box."""
    for x, y, fill, (title, line) in boxes:
        s.rect(x, y, w, h, fill, INK, r=9)
        s.text(x + w / 2, y + 26, title, bold=True)
        s.text(x + w / 2, y + 47, line, size=14)
    for i, j, words in links:
        (x1, y1), (x2, y2) = boxes[i][:2], boxes[j][:2]
        if y1 == y2:
            right = x2 > x1
            a, b = (x1 + w + 4, x2 - 4) if right else (x1 - 4, x2 + w + 4)
            s.arrow(a, y1 + h / 2, b, y2 + h / 2, INK, 2)
            s.text((a + b) / 2, y1 + h / 2 - 9, words, size=14, bold=True)
        else:
            a, b = (y1 + h + 4, y2 - 4) if y2 > y1 else (y1 - 4, y2 + h + 4)
            s.arrow(x1 + w / 2, a, x2 + w / 2, b, INK, 2)
            s.text((x1 + x2 + w) / 2 + 12, (a + b) / 2 + 5, words, at='start', size=14, bold=True)


def road(t, num):
    s = Sheet(700, 312)
    at = [(12, 14), (252, 14), (492, 14), (492, 126), (252, 126), (12, 126), (492, 238)]
    chart(s, [(x, y, PALE if i > 4 else SAND, words) for i, ((x, y), words) in enumerate(zip(at, t['road'], strict=True))],
          [(0, 1, ''), (1, 2, ''), (2, 3, ''), (3, 4, t['yes']), (4, 1, ''), (4, 5, ''), (3, 6, t['no'])])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((street, paint, forward, dolls, nights, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
