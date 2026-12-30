"""Pictures of tale 2.4: the dolls in one room, the box with eight compartments, a wire, squares, and a circle that is made straight."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOX, ROOMS, SHOWN, height, stamps

TEXT = {
    'en': dict(stamps='COK', yes='yes', no='no', kitchen='all in the kitchen', landing='all on the landing', attic='all in the attic', start='start', end='arrival', empty='still empty', none='no stamp', rooms='a kitchen, b landing, c attic',
               rect='an open rectangle', interval='an open interval', wire='the closed wire', hole='0 is missing', low='on the line y = 0', x='x', y='y', from_='start', to='arrival', noroom='nothing below 0', fold='x goes to x · x',
               circle='the circle', strip='the strip', seam='the seam', straight='straighten', arc='an open arc', parts='two open pieces',
               road=[('C: where from?', 'inverse images'), ('O: where to?', 'images of open sets'), ('K: where to?', 'images of closed sets'), ('Is it a bijection?', 'one partner each'), ('All eight ways', 'two do not give the third'), ('O and K agree', 'both, or none'), ('With C as well', 'a homeomorphism')],
               titles=['The doll\'s house three times. The dolls of all rooms go to the kitchen, to the landing, and to the attic, with the stamps CO, C, and CK.',
                       'Eight compartments with the stamps and the maps abc, aab, ccc, bbb, an empty one, aba, cbc and bac.',
                       'An open rectangle is pressed to an open interval. The two branches of the wire are pressed to the line without the point 0.',
                       'The interval from minus 1 to 1 on one line, and its image from 0 to 1 on a second line, with 0 and without 1.',
                       'An open arc around the seam of the circle goes to a piece at the beginning and a piece at the end of the strip.',
                       'A chart. After the three questions C, O and K one asks: is it a bijection? If not, all eight ways occur. If so, O and K agree, and with C as well it is a homeomorphism.']),
    'vi': dict(stamps='LMĐ', yes='có', no='không', kitchen='tất cả vào bếp', landing='tất cả ra chiếu nghỉ', attic='tất cả lên gác mái', start='nơi đi', end='nơi đến', empty='còn trống', none='không có dấu', rooms='a bếp, b chiếu nghỉ, c gác mái',
               rect='một hình chữ nhật mở', interval='một khoảng mở', wire='sợi dây là tập đóng', hole='thiếu số 0', low='trên đường y = 0', x='x', y='y', from_='nơi đi', to='nơi đến', noroom='dưới 0 không có gì', fold='x đi đến x · x',
               circle='đường tròn', strip='dải đồng', seam='mối nối', straight='duỗi thẳng', arc='một cung mở', parts='hai mảnh mở',
               road=[('L: từ đâu đến?', 'ảnh ngược của tập mở'), ('M: đi đến đâu?', 'ảnh của tập mở'), ('Đ: đi đến đâu?', 'ảnh của tập đóng'), ('Có là song ánh?', 'mỗi điểm một bạn'), ('Đủ tám cách', 'hai dấu chưa rõ dấu ba'), ('M và Đ như nhau', 'cùng được, cùng trượt'), ('Thêm dấu L', 'là phép đồng phôi')],
               titles=['Nhà búp bê vẽ ba lần. Búp bê của mọi phòng vào bếp, ra chiếu nghỉ, hoặc lên gác mái, với các dấu LM, L và LĐ.',
                       'Tám ngăn với các con dấu và các ánh xạ abc, aab, ccc, bbb, một ngăn trống, aba, cbc và bac.',
                       'Một hình chữ nhật mở bị ép thành khoảng mở. Hai nhánh của sợi dây bị ép thành đường thẳng thiếu điểm 0.',
                       'Khoảng từ âm 1 đến 1 trên một đường, và ảnh từ 0 đến 1 trên đường thứ hai, có 0 và không có 1.',
                       'Một cung mở quanh mối nối của đường tròn đi đến một mảnh ở đầu và một mảnh ở cuối dải đồng.',
                       'Sơ đồ. Sau ba câu hỏi L, M và Đ, ta hỏi có phải song ánh không. Nếu không thì đủ tám cách đều có. Nếu có thì M và Đ như nhau, và thêm dấu L thì là phép đồng phôi.']),
}


def edge(s, x, y1, y2, solid, width=3):
    s.line(x, y1, x, y2, INK, width, '' if solid else '4 5')


def seal(s, x, y, letter, on, r=13):
    """A stamp that was given is a full disc, one that was refused is a pale letter in a dashed ring."""
    if on:
        s.dot(x, y, ORANGE, r)
        s.text(x, y + 5, letter, '#fff', size=15, bold=True)
    else:
        s.ring(x, y, r, r, GREY, 1.2, '3 4')
        s.text(x, y + 5, letter, GREY, size=14)


def dolls(s, x, y, w, h, m, colour=BLUE):
    """The rooms on the left and on the right, kitchen at the bottom, and an arrow for each doll."""
    level = {r: y + h - (i + .5) * h / 3 for i, r in enumerate(ROOMS)}
    for x0 in (x, x + w - 34):
        for r in ROOMS:
            s.rect(x0, level[r] - h / 6, 34, h / 3, SAND, INK, 1.4)
            s.text(x0 + 17, level[r] + 5, r, size=15, bold=True)
    for r, bed in zip(ROOMS, m, strict=True):
        s.arrow(x + 38, level[r], x + w - 38, level[bed] + 4 * (ROOMS.index(r) - ROOMS.index(bed)) * -1, colour, 2.2, head=8)


def oneroom(t, num):
    s = Sheet(700, 254)
    for k, (m, name) in enumerate((('aaa', 'kitchen'), ('bbb', 'landing'), ('ccc', 'attic'))):
        x = 40 + 226 * k
        s.text(x + 84, 26, f'{m}: {t[name]}', bold=True, size=15)
        dolls(s, x, 44, 168, 132, m)
        for j, (letter, on) in enumerate(zip(t['stamps'], stamps(m), strict=True)):
            seal(s, x + 50 + 34 * j, 206, letter, on)
    s.text(350, 246, t['rooms'], size=14)
    return s


def box(t, num):
    s = Sheet(700, 400)
    w, h = 168, 190
    s.rect(10, 8, 4 * w + 8, 2 * h + 6, 'none', INK, 3, r=6)
    for k, (key, m) in enumerate(zip(BOX, SHOWN, strict=True)):
        x, y = 14 + w * (k % 4), 11 + h * (k // 4)
        s.rect(x, y, w, h, '#fff', INK, 1.5)
        for j, (letter, on) in enumerate(zip(t['stamps'], key, strict=True)):
            seal(s, x + 50 + 34 * j, y + 24, letter, on)
        if m:
            s.text(x + w / 2, y + 64, m, bold=True)
            dolls(s, x + 24, y + 76, 120, 102, m)
        else:
            s.text(x + w / 2, y + 118, t['empty'], GREY, italic=True)
            s.ring(x + w / 2, y + 113, 52, 24, GREY, 1.5)
    return s


def wire(t, num):
    s = Sheet(700, 372)
    k = 34
    for x0, side in ((172, 'rect'), (528, 'wire')):
        p = lambda x, y, x0=x0: (x0 + k * x, 190 - k * y)
        s.arrow(*p(-4.2, 0), *p(4.4, 0), INK, 1.6, head=8)
        s.arrow(*p(0, -3.8), *p(0, 4.3), INK, 1.6, head=8)
        s.text(p(4.4, 0)[0], p(0, 0)[1] + 20, t['x'], italic=True)
        s.text(p(0, 0)[0] - 14, p(0, 4.2)[1] + 6, t['y'], italic=True)
        s.text(x0, 24, t[side], bold=True, size=15)
        if side == 'rect':
            (a, b), (c, d) = (1, 3), (1.4, 3)
            s.rect(*p(a, d), k * (b - a), k * (d - c), BLUE, opacity=.3)
            for u, v in ((p(a, c), p(b, c)), (p(b, c), p(b, d)), (p(b, d), p(a, d)), (p(a, d), p(a, c))):
                s.line(*u, *v, BLUE, 2, '4 5')
            for x in (1.5, 2, 2.5):
                s.arrow(*p(x, c - .15), *p(x, .3), GREY, 2, head=8)
            s.line(*p(a, 0), *p(b, 0), ORANGE, 7)
            for e in (a, b):
                edge(s, p(e, 0)[0], p(0, 0)[1] - 11, p(0, 0)[1] + 11, False)
                s.text(p(e, 0)[0], p(0, 0)[1] + 30, e, size=14)
        else:
            for sign in (1, -1):
                s.curve([p(sign * x / 20, sign * float(height(1)) * 20 / x) for x in range(5, 80)], BLUE, 3.5)
                s.line(*p(sign * .13, 0), *p(sign * 3.9, 0), ORANGE, 7)
                for x in (.32, .5, .75, 1.05, 1.5):
                    s.arrow(*p(sign * x, sign * (1 / x - .12)), *p(sign * x, sign * .16), GREY, 1.8, head=6)
                s.text(p(sign, 0)[0] + 2 * sign, p(0, 0)[1] + (24 if sign > 0 else -14), num(sign), size=14)
            s.dot(*p(0, 0), '#fff', 8)
            s.ring(*p(0, 0), 8, 8, INK, 2.5, '')
    s.text(172, 362, t['interval'], ORANGE, size=15)
    s.text(528, 362, t['hole'], ORANGE, size=15)
    return s


def squares(t, num):
    s = Sheet(700, 236)
    x = lambda v: 330 + 130 * v
    for y, name in ((62, 'from_'), (176, 'to')):
        s.line(x(-1.4), y, x(1.6), y, INK, 2.5)
        s.text(24, y + 5, t[name], at='start', bold=True)
    y1, y2 = 62, 176
    s.line(x(-1), y1, x(1), y1, BLUE, 8)
    s.line(x(0), y2, x(1), y2, ORANGE, 8)
    for v in (-1, 1):
        edge(s, x(v), y1 - 14, y1 + 14, False)
        s.text(x(v), y1 - 24, num(v), size=15)
    edge(s, x(0), y2 - 14, y2 + 14, True)
    edge(s, x(1), y2 - 14, y2 + 14, False)
    s.text(x(0), y1 - 24, 0, size=15)
    for v in (0, 1):
        s.text(x(v), y2 + 34, v, size=15)
    for v in (-.8, -.5, 0, .5, .8):
        s.arrow(x(v), y1 + 8, x(v * v), y2 - (16 if v == 0 else 9), GREY, 1.8, head=8)
    s.text(x(-.08), y2 + 34, t['noroom'], ORANGE, 'end', 15)
    s.text(x(1.1), 124, t['fold'], at='start', size=15)
    return s


def straight(t, num):
    s = Sheet(700, 260)
    cx, cy, r = 130, 136, 80
    a = 2 * pi / 8
    s.text(cx, 26, t['circle'], bold=True)
    s.ring(cx, cy, r, r, INK, 3, '')
    pt = lambda u, q=r: (cx + q * cos(u), cy - q * sin(u))
    for lo, hi, colour in ((0, a, BLUE), (-a, 0, ORANGE)):
        s.curve([pt(lo + (hi - lo) * j / 20) for j in range(21)], colour, 11)
    s.line(*pt(0, r - 14), *pt(0, r + 14), INK, 2)
    for u in (a, -a):
        s.line(*pt(u, r - 14), *pt(u, r + 14), INK, 3, '4 5')
    s.text(cx + r - 20, cy + 5, t['seam'], at='end', size=14)
    s.text(cx + r + 22, cy + 46, t['arc'], at='start', size=14)
    s.arrow(248, cy, 316, cy, GREY, 2.5)
    s.text(282, cy - 14, t['straight'], size=15)
    x = lambda v: 356 + 310 * v
    s.text(x(.5), 26, t['strip'], bold=True)
    s.line(x(0), cy, x(1), cy, INK, 3)
    s.line(x(0), cy, x(1 / 8), cy, BLUE, 11)
    s.line(x(7 / 8), cy, x(1), cy, ORANGE, 11)
    for v, solid in ((0, True), (1 / 8, False), (7 / 8, False), (1, False)):
        edge(s, x(v), cy - 15, cy + 15, solid)
    for v, w in ((0, '0'), (1 / 8, '⅛'), (7 / 8, '⅞'), (1, '1')):
        s.text(x(v), cy + 38, w, size=16)
    s.text(x(.5), cy + 78, t['parts'], size=15)
    s.line(x(.5) - 62, cy + 70, x(.06), cy + 46, GREY, 1.2)
    s.line(x(.5) + 62, cy + 70, x(.94), cy + 46, GREY, 1.2)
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
    at = [(12, 14), (257, 14), (502, 14), (257, 126), (12, 126), (502, 126), (502, 238)]
    chart(s, [(x, y, PALE if i in (4, 6) else SAND, words) for i, ((x, y), words) in enumerate(zip(at, t['road'], strict=True))],
          [(0, 3, ''), (1, 3, ''), (2, 3, ''), (3, 4, t['no']), (3, 5, t['yes']), (5, 6, '')], w=186)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((oneroom, box, wire, squares, straight, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
