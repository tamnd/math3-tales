"""Pictures of tale 2.6: an ant, its shadow, the second postman, one road with four lists, and a witness made out of rings."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ant, look, postman, shadow

GREEN = '#3d7a4a'

TEXT = {
    'en': dict(sugar='sugar', stop='stop {}', big='six times as large', candle='candle', road1='the road of the ant', wall='the wall', wallmarks='metres on the wall', stops='stops',
               v='1.  V on the wall is given', u='2.  back: f⁻¹(V) on the road', n='3.  the ant is in it from stop 6 on', w='4.  so her shadow is in V', road='road', scale='the road is drawn twice as large', off='{} away', time='time', place='place', looks='the looks of Alice', at2='here he is at 2',
               none='no look in here', rows=['only ∅ and the line', 'the usual sets', 'numbered points left out', 'all sets'], walks='walks', sleeps='sleeps', yes='arrives', no='does not', key='open set', keystop='a stop of the ant',
               rings='rings round x', out='the images stay outside V', no_='no', yes_='yes', way=[('A sequence arrives', 'at a point x'), ('Its images too?', 'at the point f(x)'), ('A witness', 'the map is torn'), ('Never a witness', 'whatever the sequence'), ('Rings are numbered', 'the map is continuous'), ('No such rings', 'this proves nothing')],
               titles=['A road with the stops 1, 1/2, 1/4, 1/8 before the sugar and a ring of radius 0.5. Below, larger, a ring of radius 0.1.',
                       'A candle, the road of the ant and the wall seen from above. Rays go from the candle through the ant and the sugar to the marks 1, 2 and 3.',
                       'Two lines. On the wall the piece from 2.9 to 3.1, on the road the piece 0.05 to both sides of the sugar, and the stops with their shadows.',
                       'Graph of the second postman with the looks at 1, 1.5, 1.67, 1.75 and so on. The strip from 3.5 to 4.5 holds none of them.',
                       'Four rows with the same road and stops. The painted open set is the whole line, an interval, the line without the stops, and the sugar alone.',
                       'Dashed rings round x with one point in each. Their images lie outside the dashed ring V round f(x).',
                       'A chart. A sequence arrives. If its images do not, it is a witness and the map is torn. If no sequence is ever a witness, the map is continuous where round each point there are numbered rings, and otherwise nothing is proved.']),
    'vi': dict(sugar='viên đường', stop='trạm {}', big='to gấp sáu lần', candle='nến', road1='lối đi của kiến', wall='bức tường', wallmarks='mét trên tường', stops='trạm',
               v='1.  cho trước V trên tường', u='2.  trở về: f⁻¹(V) trên lối đi', n='3.  kiến ở trong từ trạm 6', w='4.  nên bóng ở trong V', road='lối đi', scale='lối đi vẽ to gấp đôi tường', off='cách {}', time='giờ', place='vị trí', looks='những lần Alice nhìn', at2='lúc 2 giờ ông ở đây',
               none='không lần nào ở đây', rows=['chỉ ∅ và cả đường thẳng', 'các tập quen thuộc', 'chỉ bỏ điểm đánh số được', 'tất cả các tập'], walks='kiến đi', sleeps='kiến ngủ', yes='tới nơi', no='không tới', key='tập mở', keystop='một trạm của kiến',
               rings='các vòng quanh x', out='ảnh đều ở ngoài V', no_='không', yes_='có', way=[('Một dãy tới nơi', 'tới một điểm x'), ('Ảnh cũng tới chứ?', 'tới điểm f(x)'), ('Một nhân chứng', 'ánh xạ bị rách'), ('Không có nhân chứng', 'dù lấy dãy nào'), ('Có vòng đánh số', 'ánh xạ liên tục'), ('Không có vòng ấy', 'chưa chứng minh được gì')],
               titles=['Lối đi với các trạm 1, 1/2, 1/4, 1/8 trước viên đường và vòng bán kính 0,5. Bên dưới, vẽ to hơn, là vòng bán kính 0,1.',
                       'Cây nến, lối đi của kiến và bức tường nhìn từ trên. Các tia đi từ nến qua kiến và viên đường đến vạch 1, 2 và 3.',
                       'Hai đường thẳng. Trên tường là quãng từ 2,9 đến 3,1, trên lối đi là quãng 0,05 về hai phía viên đường, cùng các trạm và bóng.',
                       'Đồ thị của người đưa thư thứ hai với những lần nhìn lúc 1; 1,5; 1,67; 1,75 và tiếp nữa. Dải từ 3,5 đến 4,5 không chứa lần nào.',
                       'Bốn hàng với cùng lối đi và các trạm. Tập mở được tô là cả đường thẳng, một khoảng, đường thẳng bỏ các trạm, và riêng viên đường.',
                       'Các vòng nét đứt quanh x, mỗi vòng có một điểm. Ảnh của các điểm nằm ngoài vòng nét đứt V quanh f(x).',
                       'Sơ đồ. Một dãy tới nơi. Nếu ảnh của dãy không tới thì đó là nhân chứng và ánh xạ bị rách. Nếu không dãy nào là nhân chứng thì ánh xạ liên tục khi quanh mỗi điểm có các vòng đánh số, còn không thì chưa chứng minh được gì.']),
}


def bug(s, x, y, k=1, colour=INK):
    """A small ant that looks to the right, with its feet at y."""
    for dx in (-5, 0, 5):
        s.line(x + dx * k, y - 7 * k, x + dx * 1.7 * k, y, colour, 1.3)
    for dx, rx, ry in ((-9, 6, 4.4), (0, 4, 3), (8, 4, 3.6)):
        s.add(f'<ellipse cx="{x + dx * k:.1f}" cy="{y - 8 * k:.1f}" rx="{rx * k}" ry="{ry * k}" fill="{colour}"/>')
    s.line(x + 10 * k, y - 11 * k, x + 15 * k, y - 17 * k, colour, 1.3)


def lump(s, x, y, w=18):
    s.rect(x - w / 2, y - w, w, w, '#fff', INK, 2, r=2)


def piece(s, y, a, b, colour=BLUE, tall=16):
    """An open piece of a line: painted, with two dashed edges."""
    s.rect(a, y - 7, b - a, 14, colour, opacity=.3)
    for x in (a, b):
        s.line(x, y - tall, x, y + tall, INK, 2.5, '4 5')


def way(t, num):
    s = Sheet(700, 330)
    y, u, o = 96, 400, 460
    s.line(24, y, 684, y, INK, 2)
    piece(s, y, o - .5 * u, o + .5 * u, tall=44)
    for n in (1, 2, 3, 4, 5, 6):
        s.dot(o - u * float(ant(n)), y, ORANGE, 5)
    for n, d in ((1, '1'), (2, '½'), (3, '¼'), (4, '⅛')):
        s.text(o - u * float(ant(n)) - (0 if n != 2 else 0), y + (28 if n != 2 else 62), d, size=16)
    bug(s, o - u, y - 8, 1.2)
    s.text(o - u, y - 38, t['stop'].format(1), size=14)
    lump(s, o, y - 1)
    s.text(o + 14, y - 26, t['sugar'], at='start', size=14)
    s.text(o + .25 * u, y + 34, 'r = ' + num(.5, 1), size=15)
    y, u, o = 250, 2400, 400
    s.text(24, 192, t['big'], at='start', size=14, italic=True)
    s.line(24, y, 684, y, INK, 2)
    piece(s, y, o - .1 * u, o + .1 * u, tall=44)
    for n in range(4, 11):
        s.dot(o - u * float(ant(n)), y, ORANGE, 5)
    for n in (4, 5, 6):
        s.text(o - u * float(ant(n)), y + 28, t['stop'].format(n), size=14)
    lump(s, o, y - 1)
    s.text(o + 14, y - 26, t['sugar'], at='start', size=14)
    s.text(o + .05 * u, y + 34, 'r = ' + num(.1, 1), size=15)
    return s


def candle(t, num):
    s = Sheet(700, 366)
    wall, line, flame, c, u = 64, 180, 296, 350, 170
    mark = lambda m: 60 + u * float(m)
    sugar = (mark(3) + c) / 2
    s.rect(30, wall - 14, 640, 14, SAND, INK)
    for m in range(4):
        s.line(mark(m), wall - 14, mark(m), wall, INK, 2)
        s.text(mark(m), wall - 22, m, size=15)
    s.text(30, wall + 26, t['wall'], at='start', size=14)
    s.line(110, line, 560, line, GREY, 2)
    s.text(110, line + 26, t['road1'], at='start', size=14)
    for d, colour in ((float(ant(1)), ORANGE), (float(ant(2)), ORANGE), (0, BLUE)):
        x = sugar - u * d
        s.line(c, flame, mark(shadow(d)), wall, colour, 2)
        assert abs((c + mark(shadow(d))) / 2 - x) < 1e-9
        s.add(f'<ellipse cx="{mark(shadow(d))}" cy="{wall - 7}" rx="11" ry="5" fill="{INK}" opacity=".55"/>')
        if d:
            s.add(f'<g transform="translate({x} {line + 8})">')
            bug(s, 0, 0, 1)
            s.add('</g>')
        else:
            s.rect(x - 9, line - 9, 18, 18, '#fff', INK, 2, r=2)
            s.text(x + 18, line + 24, t['sugar'], at='start', size=14)
    s.dot(c, flame, '#f0b030', 9)
    s.text(c + 18, flame + 6, t['candle'], at='start', size=14)
    for a, b in ((wall, line), (line, flame)):
        s.arrow(640, (a + b) / 2, 640, a + 2, GREY, 1.5)
        s.arrow(640, (a + b) / 2, 640, b - 2, GREY, 1.5)
    s.line(600, line, 660, line, GREY, 1.5)
    s.line(600, flame, 660, flame, GREY, 1.5)
    return s


def back(t, num):
    s = Sheet(700, 300)
    u, o = 1300, 384
    top, low = 84, 214
    x = lambda d: o - u * float(d)
    s.text(14, top + 5, t['wall'], at='start', size=14)
    s.text(14, low + 5, t['road'], at='start', size=14)
    s.line(84 if t['wall'] == 'the wall' else 92, top, 474, top, INK, 2)
    s.line(84 if t['wall'] == 'the wall' else 92, low, 474, low, INK, 2)
    piece(s, top, x(.05), x(-.05), BLUE, 22)
    piece(s, low, x(.05), x(-.05), ORANGE, 22)
    for n in (4, 5, 6, 7):
        inside = n >= 6
        s.arrow(x(ant(n)), low - 8, x(ant(n)), top + 10, INK if inside else GREY, 1.8, head=8)
        s.dot(x(ant(n)), low, INK if inside else GREY, 4.5)
        s.dot(x(ant(n)), top, INK if inside else GREY, 4.5)
    s.text(x(ant(4)), low + 28, t['stop'].format(4), size=14)
    s.text(x(ant(5)) - 12, low + 28, '5', size=14)
    s.text(x(ant(6)), low + 28, '6', size=14)
    s.text(x(ant(4)), top - 14, num(2.75, 2), size=14)
    s.text(x(.05), top - 30, num(2.9, 1), size=15)
    s.text(x(-.05), top - 30, num(3.1, 1), size=15)
    s.text(o, top - 30, '3', size=15)
    s.text(o, low + 28, '0', size=15)
    for d, words in ((.05, num(.05, 2)), (-.05, num(.05, 2))):
        s.text(x(d), low + 52, t['off'].format(words), size=14)
    s.text(486, 282, t['scale'], at='start', size=14, italic=True)
    for i, k in enumerate('vunw'):
        s.text(486, 72 + 50 * i, t[k], at='start', size=14)
    return s


def looks(t, num):
    s = Sheet(700, 380)
    x0, y0, ux, uy = 90, 330, 130, 56
    s.rect(x0, y0 - uy * 4.5, ux * 2.9, uy, BLUE, opacity=.2)
    for v in (3.5, 4.5):
        s.line(x0, y0 - uy * v, x0 + 2.9 * ux, y0 - uy * v, INK, 1.8, '4 5')
    p = s.plane(x0, y0, ux, (0, 3), (0, 5), grid=False, unit_y=uy, names=(t['time'], t['place']), num=num)
    s.line(*p(0, 0), *p(2, 2), PALE, 4)
    s.line(*p(2, 4), *p(3, 5), PALE, 4)
    for n in range(1, 13):
        moment = float(look(n))
        s.dot(*p(moment, float(postman(look(n)))), ORANGE, 5)
        if n < 5:
            s.line(*p(moment, 0), *p(moment, moment), ORANGE, 1.4, '2 5')
    s.add(f'<circle cx="{p(2, 2)[0]}" cy="{p(2, 2)[1]}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.dot(*p(2, 4), INK, 6)
    s.text(p(0, 4)[0] + 14, p(0, 4)[1] + 6, 'V', at='start', size=17, bold=True)
    s.text(p(.9, 4)[0], p(0, 4)[1] + 6, t['none'], size=14)
    s.arrow(500, p(0, 4)[1] + 44, p(2, 4)[0] + 14, p(0, 4)[1] + 6, INK, 1.6)
    s.text(508, p(0, 4)[1] + 50, t['at2'], at='start', size=14)
    s.arrow(500, p(0, 1.75)[1] + 16, p(1.75, 1.75)[0] + 18, p(0, 1.75)[1] + 8, ORANGE, 1.6)
    s.text(508, p(0, 1.75)[1] + 22, t['looks'], at='start', size=14)
    return s


def lists(t, num):
    s = Sheet(700, 384)
    left, right, o, u = 196, 500, 446, 236
    s.text(556, 28, t['walks'], size=14, bold=True)
    s.text(646, 28, t['sleeps'], size=14, bold=True)
    for i, name in enumerate(t['rows']):
        y = 76 + 74 * i
        s.text(14, y + 5, name, at='start', size=14)
        s.line(left, y, right, y, GREY, 2)
        if i in (0, 2):
            s.rect(left, y - 7, right - left, 14, BLUE, opacity=.45)
        elif i == 1:
            piece(s, y, o - 40, o + 40, tall=18)
        else:
            s.rect(o - 4, y - 14, 8, 28, BLUE, opacity=.45)
        for n in range(1, 8):
            x = o - u * float(ant(n))
            if i == 2:
                s.add(f'<circle cx="{x:.1f}" cy="{y}" r="{5 if n < 6 else 3}" fill="#fff" stroke="{ORANGE}" stroke-width="2"/>')
            else:
                s.dot(x, y, ORANGE, 4 if n < 6 else 2.5)
        s.dot(o, y, INK, 5)
        s.text(o, y - 20, '0', size=14)
        s.text(556, y + 5, t['yes'] if i < 2 else t['no'], size=14, colour=GREEN if i < 2 else INK, bold=i < 2)
        s.text(646, y + 5, t['yes'], size=14, colour=GREEN, bold=True)
        s.line(14, y + 36, 686, y + 36, PALE, 1)
    s.rect(196, 354, 30, 14, BLUE, opacity=.45)
    s.text(234, 366, t['key'], at='start', size=14)
    s.dot(340, 361, ORANGE, 5)
    s.text(352, 366, t['keystop'], at='start', size=14)
    return s


def witness(t, num):
    s = Sheet(700, 330)
    a, b, y, r = 176, 520, 160, 138
    spots = [(150, .8, (-12, -8)), (35, .42, (24, -4)), (245, .29, (-8, 18)), (160, .2, (11, -3))]
    images = [(150, 1.5), (100, 1.35), (215, 1.4), (265, 1.45)]
    for n in range(1, 5):
        s.ring(a, y, r / n, r / n, GREY, 1.8, '4 5')
    s.ring(b, y, 62, 62, BLUE, 2.5, '4 5')
    s.add(f'<circle cx="{b}" cy="{y}" r="62" fill="{BLUE}" opacity=".15"/>')
    for n, ((d, q, tag), (e, w)) in enumerate(zip(spots, images, strict=True), 1):
        assert q < 1 / n and w > 1
        x1, y1 = a + r * q * cos(d * pi / 180), y - r * q * sin(d * pi / 180)
        x2, y2 = b + 62 * w * cos(e * pi / 180), y - 62 * w * sin(e * pi / 180)
        s.dot(x1, y1, ORANGE, 5)
        s.dot(x2, y2, ORANGE, 5)
        s.text(x1 + tag[0], y1 + tag[1], n, size=14, bold=True)
        s.text(x2 - 12, y2 - 8, n, size=14, bold=True)
    s.dot(a, y, INK, 5)
    s.text(a + 12, y + 15, 'x', size=16, italic=True)
    s.dot(b, y, INK, 5)
    s.text(b + 10, y + 20, 'f(x)', at='start', size=16, italic=True)
    s.text(b + 34, y - 24, 'V', size=17, bold=True)
    s.arrow(328, y, 408, y, INK, 2.5)
    s.text(368, y - 12, 'f', size=17, italic=True)
    s.text(a, 320, t['rings'] + ':  1, ½, ⅓, ¼', size=14)
    s.text(b, 320, t['out'], size=14)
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
    at = [(257, 14), (257, 126), (12, 126), (502, 126), (257, 238), (502, 238)]
    chart(s, [(x, y, PALE if i in (2, 4, 5) else SAND, words) for i, ((x, y), words) in enumerate(zip(at, t['way'], strict=True))],
          [(0, 1, ''), (1, 2, t['no_']), (1, 3, t['yes_']), (3, 4, ''), (3, 5, '')], w=186)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((way, candle, back, looks, lists, witness, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
