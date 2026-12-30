"""Pictures of tale 2.2: machines, half an afternoon, a bridge from two sides, a bridge of dust and a roof."""
from fractions import Fraction as F
from math import sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import back_double, back_plus, double, left, plus, right, wrong

TEXT = {
    'en': dict(const='the constant machine', ident='the identity', button='one button', glove='the same glove', inyes='button in the paint: everything leads there', inno='button not in the paint: nothing does',
               idback='the painted set leads to itself', dbl='double', add='add three', number='the number', question='the question', back='back', whole='the whole afternoon', part='the part B, from 2 to 4',
               notopen='from 2 to 2:30: not open, there is no room before 2', isopen='from 2 to 2:30: open, nothing before 2 belongs to B', clock='o\'clock', before='as it was built', after='after the repair',
               two='two heights', one='one height, 2', gap='54 cm', bank='left bank', bankr='right bank', dust='a plank for each point', free='each at any height', openp='open pieces', agree='equal where they overlap',
               l='left slope', r='right slope', above='above 1.5: both slopes are', below='below 1.5: at least one slope is', place='place over the brook', height='height',
               road=[('Bricks', 'each tested once'), ('A larger map', 'how is it made?'), ('Its values are numbers', 'test only the rays'), ('In a row', 'first f, then g'), ('On a part', 'open sets U ∩ A'), ('In pieces', 'equal where they overlap'), ('Closed pieces', 'finitely many'), ('Open pieces', 'any number')],
               titles=['Two machines. The first gives one button for a hat, a clock and an umbrella. The second gives back a glove.',
                       'Three lines of numbers. The number 3 goes to 6 and 9. The interval from 7 to 11 leads back to 4 to 8 and to 2 to 4.',
                       'The piece of time from 2 to half past two in the whole afternoon and in the part from 2 to 4.',
                       'Two bridges. In the first the right half is 54 centimetres higher at the middle. In the second the halves meet at the height 2.',
                       'A cloud of points at wild heights, and a curve that is covered by three overlapping pieces.',
                       'Two crossing slopes and the lower of the two. The places where it is above and below 1.5 are marked.',
                       'A chart. Bricks lead to a larger map. It is made in a row, on a part, or in pieces, which are closed and finitely many or open. If its values are numbers, one tests the rays.']),
    'vi': dict(const='máy hằng', ident='máy đồng nhất', button='một chiếc cúc', glove='vẫn chiếc găng ấy', inyes='cúc nằm trong mảng sơn: mọi thứ dẫn đến', inno='cúc nằm ngoài mảng sơn: không gì dẫn đến',
               idback='mảng sơn dẫn về chính mảng sơn', dbl='nhân đôi', add='cộng ba', number='con số đi', question='câu hỏi về', back='về', whole='cả buổi chiều', part='phần B, từ 2 đến 4 giờ',
               notopen='từ 2 giờ đến 2 giờ 30: không mở, thiếu khoảng trước 2 giờ', isopen='từ 2 giờ đến 2 giờ 30: mở, trước 2 giờ không có gì thuộc B', clock='giờ', before='lúc mới dựng', after='sau khi sửa',
               two='hai độ cao', one='một độ cao, 2', gap='54 cm', bank='bờ trái', bankr='bờ phải', dust='mỗi điểm một tấm ván', free='cao thấp tùy ý', openp='các mảnh mở', agree='chỗ chồng lên nhau thì bằng nhau',
               l='dốc trái', r='dốc phải', above='trên 1,5: cả hai dốc đều trên', below='dưới 1,5: ít nhất một dốc ở dưới', place='vị trí trên con suối', height='độ cao',
               road=[('Gạch', 'mỗi viên thử một lần'), ('Ánh xạ lớn hơn', 'được dựng thế nào?'), ('Giá trị là số', 'chỉ cần thử các tia'), ('Nối thành hàng', 'f trước, g sau'), ('Lấy một phần', 'tập mở là U ∩ A'), ('Ghép từ các mảnh', 'chỗ chồng phải khớp'), ('Các mảnh đóng', 'chỉ hữu hạn mảnh'), ('Các mảnh mở', 'bao nhiêu tùy ý')],
               titles=['Hai chiếc máy. Máy thứ nhất nhả một chiếc cúc cho cả mũ, đồng hồ và ô. Máy thứ hai trả lại chiếc găng.',
                       'Ba trục số. Số 3 đi đến 6 rồi 9. Khoảng từ 7 đến 11 dẫn về khoảng từ 4 đến 8 rồi khoảng từ 2 đến 4.',
                       'Quãng thời gian từ 2 giờ đến 2 giờ 30 trong cả buổi chiều và trong phần từ 2 đến 4 giờ.',
                       'Hai cây cầu. Ở cây thứ nhất nửa phải cao hơn 54 xentimét tại giữa cầu. Ở cây thứ hai hai nửa gặp nhau ở độ cao 2.',
                       'Một đám điểm cao thấp tùy ý, và một đường cong được phủ bởi ba mảnh chồng lên nhau.',
                       'Hai dốc cắt nhau và phần thấp hơn. Những chỗ cao trên 1,5 và dưới 1,5 được đánh dấu.',
                       'Sơ đồ. Từ gạch dựng ánh xạ lớn hơn: nối thành hàng, lấy một phần, hoặc ghép từ các mảnh, hữu hạn mảnh đóng hoặc các mảnh mở. Nếu giá trị là số thì chỉ cần thử các tia.']),
}


def edge(s, x, y1, y2, solid, width=3):
    s.line(x, y1, x, y2, INK, width, '' if solid else '4 5')


def machine(s, x, y, w=120, h=84, words=''):
    s.poly([(x + 14, y - 26), (x + 62, y - 26), (x + 48, y), (x + 28, y)], fill=SAND, stroke=INK)
    s.rect(x, y, w, h, SAND, INK, 2, r=6)
    s.rect(x + w - 6, y + h - 32, 26, 20, '#fff', INK, 2)
    s.text(x + w / 2 - 4, y + 34, words, bold=True)


def hat(s, x, y):
    s.path(f'M{x - 20} {y}H{x + 20}M{x - 12} {y}V{y - 16}Q{x} {y - 24} {x + 12} {y - 16}V{y}Z', fill=INK, stroke=INK, width=3)


def umbrella(s, x, y):
    s.path(f'M{x - 20} {y - 12}A20 20 0 0 1 {x + 20} {y - 12}Z', fill=BLUE, stroke=INK, width=1.5)
    s.path(f'M{x} {y - 12}V{y + 8}q0 6 6 6', stroke=INK, width=2.5)


def clock(s, x, y):
    s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    s.path(f'M{x} {y - 9}V{y}H{x + 7}', stroke=INK, width=2)


def button(s, x, y):
    s.add(f'<circle cx="{x}" cy="{y}" r="13" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/>')
    for dx in (-4, 4):
        for dy in (-4, 4):
            s.dot(x + dx, y + dy, '#fff', 2)


def glove(s, x, y):
    s.path(f'M{x - 11} {y + 16}V{y - 4}Q{x - 11} {y - 20} {x - 7} {y - 20}T{x - 3} {y - 8}Q{x - 3} {y - 24} {x + 1} {y - 24}T{x + 4} {y - 8}Q{x + 5} {y - 20} {x + 9} {y - 19}T{x + 10} {y - 2}L{x + 16} {y - 8}Q{x + 22} {y - 8} {x + 10} {y + 8}V{y + 16}Z',
           fill=BLUE, stroke=INK, width=1.5)


def bricks(t, num):
    s = Sheet(700, 292)
    s.text(172, 26, t['const'], bold=True)
    hat(s, 40, 80)
    clock(s, 40, 118)
    umbrella(s, 40, 174)
    s.arrow(70, 118, 108, 96, GREY, 2)
    machine(s, 118, 108, 116, 84)
    s.arrow(262, 170, 286, 170, GREY, 2, head=8)
    button(s, 306, 170)
    s.text(296, 210, t['button'], size=14)
    s.text(172, 246, t['inyes'], size=14)
    s.text(172, 270, t['inno'], size=14)
    s.line(352, 20, 352, 272, PALE, 2)
    s.text(526, 26, t['ident'], bold=True)
    glove(s, 398, 126)
    s.arrow(422, 118, 452, 96, GREY, 2)
    machine(s, 468, 108, 116, 84)
    s.arrow(612, 170, 634, 170, GREY, 2, head=8)
    glove(s, 656, 168)
    s.text(630, 214, t['glove'], size=14)
    s.text(526, 250, t['idback'], size=14)
    return s


def row(t, num):
    s = Sheet(700, 330)
    w = (7, 11)
    v = back_plus(*w)
    u = tuple(int(e) for e in back_double(*v))
    x = lambda n: 150 + 42 * n
    ys = (56, 160, 264)
    for y, (a, b) in zip(ys, (u, v, w), strict=True):
        s.line(x(0) - 10, y, x(12) + 14, y, GREY, 2)
        for k in range(13):
            s.line(x(k), y - 4, x(k), y + 4, GREY, 1.5)
            s.text(x(k), y + 26, k, size=14)
        s.rect(x(a), y - 8, x(b) - x(a), 16, BLUE, opacity=.35)
        for e in (a, b):
            edge(s, x(e), y - 13, y + 11, False)
    q = 3
    for y1, y2, n, m, words in ((ys[0], ys[1], q, double(q), t['dbl']), (ys[1], ys[2], double(q), plus(double(q)), t['add'])):
        s.dot(x(n), y1, ORANGE, 6)
        s.arrow(x(n), y1 + 34, x(m) - 3, y2 - 16, ORANGE, 2.5)
        s.dot(x(m), y2, ORANGE, 6)
        s.text(x(0) - 26, (y1 + y2) / 2 + 6, words, at='end', bold=True)
    s.text(52, 24, t['number'], size=14)
    s.arrow(100, 19, 138, 19, ORANGE, 2.5)
    for y1, y2 in ((ys[2], ys[1]), (ys[1], ys[0])):
        s.path(f'M{x(12) + 18} {y1 - 4}Q{x(12) + 44} {(y1 + y2) / 2} {x(12) + 22} {y2 + 8}', stroke=BLUE, width=2.5)
        s.poly([(x(12) + 16, y2 + 1), (x(12) + 30, y2 + 8), (x(12) + 19, y2 + 15)], fill=BLUE)
    s.text(560, 24, t['question'], at='end', size=14)
    s.arrow(606, 19, 568, 19, BLUE, 2.5)
    return s


def halves(t, num):
    s = Sheet(700, 236)
    x = lambda h: 60 + 145 * float(h)
    for y, first, name, words in ((74, 0, 'whole', 'notopen'), (178, 2, 'part', 'isopen')):
        s.text(20, y - 40, t[name], at='start', bold=True)
        if first:
            s.line(x(0), y, x(2), y, PALE, 2)
        s.line(x(first), y, x(4), y, INK, 3)
        s.rect(x(2), y - 9, x(F(5, 2)) - x(2), 18, ORANGE, opacity=.6)
        edge(s, x(2), y - 14, y + 14, True)
        edge(s, x(F(5, 2)), y - 14, y + 14, False)
        if first:
            edge(s, x(4), y - 14, y + 14, True)
        else:
            edge(s, x(0), y - 14, y + 14, True)
            edge(s, x(4), y - 14, y + 14, True)
        for k in range(5):
            s.text(x(k), y + 34, k if k else 12, GREY if k < first else INK, size=14)
        s.text(690, y - 40, t[words], at='end', size=14)
    s.text(690, 226, t['clock'], at='end', size=14)
    return s


def span(s, x, y, fn, a, b, colour):
    for k in range(9):
        p = a + (b - a) * F(k, 8)
        s.line(x(p), y(fn(p)), x(p), y(fn(p)) + 26, colour, 2)
    s.line(x(a), y(fn(a)), x(b), y(fn(b)), colour, 7)
    s.line(x(a), y(fn(a)) + 26, x(b), y(fn(b)) + 26, colour, 3)


def bridge(t, num):
    s = Sheet(700, 330)
    for x0, fn, name in ((44, wrong, 'before'), (394, right, 'after')):
        x = lambda v, x0=x0: x0 + 66 * float(v)
        y = lambda h: 272 - 74 * float(h)
        s.text(x0 + 132, 26, t[name], bold=True)
        s.path(f'M{x0 - 2} 306Q{x0 + 66} 296 {x0 + 132} 306T{x0 + 266} 306', stroke=BLUE, width=3)
        s.rect(x0 - 34, y(1) + 0, 34, 112, SAND, INK)
        s.rect(x0 + 264, y(fn(4)), 34, 112 + y(1) - y(fn(4)), SAND, INK)
        span(s, x, y, left, F(0), F(2), INK)
        span(s, x, y, fn, F(2), F(4), ORANGE)
        for k in range(5):
            s.text(x(k), 326, k, size=14)
        if fn is wrong:
            s.size(x(2) - 26, y(wrong(2)), x(2) - 26, y(left(2)))
            s.text(x(2) - 38, (y(wrong(2)) + y(left(2))) / 2 + 5, t['gap'], at='end', size=15)
            s.text(x(2) + 40, y(wrong(2)) - 12, num(wrong(2)), size=15)
        else:
            s.text(x(2), y(2) - 16, t['one'], size=15)
            s.dot(x(2), y(2), BLUE, 6)
    return s


def dust(t, num):
    s = Sheet(700, 270)
    s.text(170, 26, t['dust'], bold=True)
    s.text(170, 256, t['free'], size=15)
    for k in range(76):
        x, y = 24 + 3.9 * k, 122 + 70 * sin(k * k * 1.7 + k)
        s.line(x, y, x, 226, PALE, 1)
        s.line(x - 1.6, y, x + 1.6, y, INK, 5)
    s.line(20, 227, 322, 227, GREY, 2)
    s.line(350, 20, 350, 250, PALE, 2)
    s.text(526, 26, t['openp'], bold=True)
    s.text(526, 256, t['agree'], size=15)
    c = lambda x: 124 - 42 * sin((x - 380) / 46)
    s.curve([(x, c(x)) for x in range(382, 676, 4)], INK, 3)
    for (a, b), colour, y in (((382, 498), BLUE, 192), ((466, 594), ORANGE, 206), ((560, 674), BLUE, 192)):
        s.rect(a, 50, b - a, y - 40, colour, opacity=.14)
        for e in (a, b):
            s.line(e, 50, e, y + 10, INK, 1.8, '4 5')
        s.line(a, y + 14, b, y + 14, colour, 4)
    return s


def roof(t, num):
    s = Sheet(700, 392)
    a = F(3, 2)
    for x0, words, pieces in ((48, 'above', ((1, 3),)), (402, 'below', ((0, 1), (3, 4)))):
        p = s.plane(x0, 300, 58, (0, 4), (0, 3), grid=False, unit_y=78, numbers=True, num=num)
        s.line(*p(0, left(0)), *p(4, left(4)), BLUE, 2, '7 6')
        s.line(*p(0, right(0)), *p(4, right(4)), ORANGE, 2, '7 6')
        s.poly([p(0, 1), p(2, 2), p(4, 1)], stroke=INK, width=5, closed=False)
        s.line(*p(0, a), *p(4, a), GREY, 1.5)
        s.text(p(4, a)[0] + 8, p(0, a)[1] + 5, num(a), at='start', size=14)
        for u, v in pieces:
            for e in (u, v):
                if 0 < e < 4:
                    s.line(*p(e, a), *p(e, 0), GREY, 1.5, '2 5')
                edge(s, p(e, 0)[0], 288, 306, e in (0, 4))
            s.rect(p(u, 0)[0], 293, 58 * (v - u), 14, INK, opacity=.35)
        s.text(x0 + 116, 352, t[words], size=15)
        for v, name in ((.65, 'l'), (3.35, 'r')):
            s.text(p(v, 0)[0], p(0, 1.95)[1], t[name], size=14)
            s.arrow(*p(v, 1.88), *p(v, 1.42), INK, 1.5, head=8)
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
    at = [(12, 14), (252, 14), (492, 14), (12, 126), (252, 126), (492, 126), (252, 238), (492, 238)]
    chart(s, [(x, y, PALE if i == 1 else SAND, words) for i, ((x, y), words) in enumerate(zip(at, t['road'], strict=True))],
          [(0, 1, ''), (1, 2, ''), (1, 3, ''), (1, 4, ''), (1, 5, ''), (5, 6, ''), (5, 7, '')])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((bricks, row, halves, bridge, dust, roof, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
