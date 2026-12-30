"""The eight pictures of G1 5.2: lamps, small rooms, the twins, the extra rug, the smallest lamp, rugs carried back and the ring."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PAIRS, RUGS, X, back, lamps, tent

LIGHT = '#f6d978'
TEXT = {
    'en': dict(
        edge='A dashed edge does not belong to the light.', dark='3.5 is dark', room=['First room', 'Second room', 'Third room'], yes='kept apart', no='not kept apart',
        one='the lamp of one brother', other='the lamp of the other', both='in both lights', enlarged='Two points at the place 0, drawn in two rows', same='the same places',
        part='the closed part C', own="Bernard's rug", outside='outside C', few='A few of the rugs that the customer brought', string='string',
        ylamps='lamps of points of the string', xlamps='lamps of x', least='the smallest', K='K', x='x', y='y', machine='number that the machine gives', place='place on the string', kept='kept', homes='sent home',
        bend='bend', wayback='way back', torn='torn', tied='touches itself nowhere', fine='nothing is torn', oneend='The end 1 is missing: a ring', twoends='Both ends are there: a letter S',
        road=[('Two lamps', 'that do not meet'), ('Twins', 'one worm, two bills'), ('One more rug', 'closed parts go in'),
              ('The smallest lamp', 'packed parts are closed'), ('Rugs go back', 'a highest value exists'), ('The way back', 'one check, not two')],
        titles=['Two readers on the chairs 2 and 5. The lights reach from 0.5 to 3.5 and from 3.5 to 6.5',
                'Three rooms with the chairs a and b. In the first each chair has its own light, in the second only a has, in the third one light covers both',
                'A line with two points at the place 0. A lamp for each of them lights the same piece of the bench on both sides',
                'A string with a closed part C in orange, three rugs over C and one large grey rug over the outside of C',
                'The string from 0 to 1 under three lamps, the point x at 1.2 and its three lamps. The smallest reaches from 1.1 to 1.3',
                'The graph of a machine that folds a string. Four numbered rugs beside the vertical axis are carried back to the string below',
                'A string without the end 1 is bent into a ring and tears on the way back. A string with both ends is laid as a letter S and is pulled straight on the way back',
                'Six steps from two lamps to the theorem about the way back']),
    'vi': dict(
        edge='Mép kẻ nét đứt không thuộc về vùng sáng.', dark='chỗ 3,5 thì tối', room=['Phòng một', 'Phòng hai', 'Phòng ba'], yes='tách được', no='không tách được',
        one='đèn của người anh', other='đèn của người em', both='nằm trong cả hai', enlarged='Hai điểm ở cùng chỗ 0, vẽ tách thành hai hàng', same='cùng một chỗ',
        part='phần đóng C', own='Tấm thảm của ông Bernard', outside='phía ngoài C', few='Vài tấm trong số thảm khách mang đến', string='sợi dây',
        ylamps='đèn của các điểm trên dây', xlamps='đèn của x', least='ngọn nhỏ nhất', K='K', x='x', y='y', machine='con số máy cho ra', place='chỗ trên sợi dây', kept='giữ lại', homes='trả về',
        bend='uốn', wayback='đường về', torn='bị xé', tied='không tự chạm vào mình', fine='không gì bị xé', oneend='Đầu 1 đã mất: thành vòng', twoends='Đủ hai đầu: thành chữ S',
        road=[('Hai ngọn đèn', 'không gặp nhau'), ('Anh em sinh đôi', 'một con mọt, đền hai lần'), ('Thêm một tấm thảm', 'phần đóng xếp vào được'),
              ('Ngọn đèn nhỏ nhất', 'phần compact thì đóng'), ('Thảm đi ngược', 'có giá trị cao nhất'), ('Đường về', 'chỉ xét một chiều')],
        titles=['Hai độc giả ở ghế 2 và ghế 5. Vùng sáng đi từ 0,5 đến 3,5 và từ 3,5 đến 6,5',
                'Ba căn phòng có hai ghế a và b. Phòng một mỗi ghế có đèn riêng, phòng hai chỉ a có, phòng ba một ngọn đèn chiếu cả hai',
                'Đường thẳng có hai điểm ở cùng chỗ 0. Đèn của mỗi điểm chiếu cùng một đoạn ghế ở hai bên',
                'Sợi dây có phần đóng C màu cam, ba tấm thảm trên C và một tấm lớn màu xám trùm phía ngoài C',
                'Sợi dây từ 0 đến 1 dưới ba ngọn đèn, điểm x ở 1,2 cùng ba ngọn đèn của x. Ngọn nhỏ nhất chiếu từ 1,1 đến 1,3',
                'Đồ thị của cỗ máy gấp đôi sợi dây. Bốn tấm thảm có đánh số bên trục đứng được mang ngược về sợi dây ở dưới',
                'Dây mất đầu 1 được uốn thành vòng, đường về xé vòng ra. Dây đủ hai đầu được đặt thành chữ S, và đường về kéo thẳng ra',
                'Sáu bước từ hai ngọn đèn đến định lý về đường về']),
}


def lay(s, a, b, y, colour=BLUE, h=22, opacity=.22, left=True, right=True):
    """A rug or a light from a to b whose lower side is at y. A dashed edge is open."""
    s.rect(a, y - h, b - a, h, colour, opacity=opacity)
    s.line(a, y - h, b, y - h, colour, 1.5)
    s.line(a, y, b, y, colour, 1.5)
    for x, there in ((a, left), (b, right)):
        if there:
            s.line(x, y - h, x, y, INK, 2, '4 4')


def readers(t, num):
    s = Sheet(700, 344)
    def at(v):
        return 30 + 90 * v
    for v in (2, 5):
        s.add(f'<circle cx="{at(v)}" cy="166" r="135" fill="{LIGHT}" fill-opacity=".45"/>')
        s.ring(at(v), 166, 135, colour=INK, width=2)
    s.line(at(0), 166, 690, 166, INK, 2.5)
    for v in range(8):
        s.line(at(v), 161, at(v), 171, INK, 1.5)
        s.text(at(v), 190, v, size=15)
    for v, side in ((2, -1), (5, 1)):  # the chairs
        x = at(v)
        s.path(f'M{x + 15 * side} 165V132H{x - 13 * side}V165', 'none', '#9a7a4a', 5)
        s.line(x + 15 * side, 134, x + 15 * side, 98, '#9a7a4a', 5)
    s.add(kit.person(('dealer', dict(coat='#4a5560')), at(2), 165, .88, 1, 10), kit.person('nell', at(5), 165, .88, -1, 10))
    s.line(at(3.5), 166, at(3.5), 300, GREY, 1.5)
    s.text(at(3.5), 324, t['dark'], bold=True)
    s.text(690, 336, t['edge'], at='end', size=14)
    return s


def rooms(t, num):
    s = Sheet(700, 214)
    for i, name in enumerate(t['room']):
        x = 14 + 230 * i
        s.rect(x, 44, 212, 124, SAND, GREY, r=8)
        s.text(x + 106, 28, name, bold=True)
        a, b = x + 58, x + 154
        def oval(cx, rx, ry):
            s.add(f'<ellipse cx="{cx}" cy="106" rx="{rx}" ry="{ry}" fill="{LIGHT}" fill-opacity=".55"/>')
            s.ring(cx, 106, rx, ry, INK, 2)
        oval(x + 106, 100, 54)
        if i < 2:
            oval(a, 32, 32)
        if i < 1:
            oval(b, 32, 32)
        for p, c in ((a, 'a'), (b, 'b')):
            s.dot(p, 106, INK, 12, c)
        s.text(x + 106, 194, t['yes'] if i == 0 else t['no'])
    return s


def twins(t, num):
    s = Sheet(700, 330)
    def at(v):
        return 350 + 2600 * v
    s.text(24, 28, t['enlarged'], at='start', bold=True)
    for y, r, name, other in ((130, 1 / 10, t['one'], 0), (250, 1 / 20, t['other'], 1)):
        lay(s, at(-r), at(r), y + 14, LIGHT, 28, .55)
        s.text(at(0) - 30, y - 22, name, at='end', bold=True, size=15)
        s.arrow(350, y, 690, y, INK, 3)
        s.arrow(350, y, 10, y, INK, 3)
        s.dot(at(0), y, '#fff', 11)
        s.dot(at(0), y, ORANGE if not other else BLUE, 9)
        s.text(at(0), y - 24, '0')
        s.dot(at(1 / 40), y, INK, 5)
    s.line(at(1 / 40), 136, at(1 / 40), 300, GREY, 1.5)
    s.text(at(1 / 40) + 6, 316, t['both'], bold=True, size=15)
    for x in (60, 640):
        s.line(x, 138, x, 242, GREY, 1.5, '3 5')
    s.text(68, 196, t['same'], at='start', size=15)
    s.text(632, 196, t['same'], at='end', size=15)
    return s


def extra(t, num):
    s = Sheet(700, 290)
    def at(v):
        return 60 + 560 * v
    parts = ((.15, .4), (.62, .86))
    s.text(24, 30, t['few'], at='start', bold=True)
    for a, b in ((.1, .3), (.25, .45), (.57, .9)):
        lay(s, at(a), at(b), 74, ORANGE, 24)
    s.text(24, 105, t['own'], at='start', bold=True)
    for a, b, left, right in ((0, .15, 0, 1), (.4, .62, 1, 1), (.86, 1, 1, 0)):
        lay(s, at(a), at(b), 154, GREY, 24, .3, left, right)
    for a, b in ((.15, .4), (.62, .86)):
        s.path(f'M{at(a)} 130 C{at(a) + 20} 112 {at(b) - 20} 112 {at(b)} 130', stroke=GREY, width=1.5)
    s.line(at(0), 208, at(1), 208, INK, 4)
    s.dot(at(0), 208, INK)
    s.dot(at(1), 208, INK)
    s.text(at(0), 234, '0', size=15)
    s.text(at(1), 234, '1', size=15)
    for a, b in parts:
        s.line(at(a), 208, at(b), 208, ORANGE, 10)
        for v in (a, b):
            s.line(at(v), 198, at(v), 218, INK, 3)
    s.text(at(.275), 240, t['part'], bold=True, size=15)
    s.text(at(.74), 240, t['part'], bold=True, size=15)
    s.text(at(.51), 240, t['outside'], size=15)
    return s


def quarrel(t, num):
    s = Sheet(700, 344)
    def at(v):
        return 186 + 270 * float(v)
    s.text(24, 28, t['ylamps'], at='start', bold=True, size=15)
    s.text(690, 28, t['xlamps'], at='end', bold=True, size=15)
    for i, y in enumerate(PAIRS):
        _, u, v = lamps(y)
        top = 68 + 44 * i
        lay(s, at(u[0]), at(u[1]), top, LIGHT, 24, .55)
        s.dot(at(y), top - 12, INK, 5)
        name = f'y = {num(float(y))}'
        if i == 0:
            s.text(at(y) + 10, top - 7, name, at='start', size=14)
        else:
            s.text(at(u[0]) - 8, top - 7, name, at='end', size=14)
        lay(s, at(v[0]), at(v[1]), top, BLUE, 24)
    s.text(at(1.3) + 10, 149, t['least'], at='start', size=15, bold=True)
    small = lamps(PAIRS[-1])[2]
    for v in small:
        s.line(at(v), 156, at(v), 236, GREY, 1.5)
    s.line(at(-.55), 236, at(1.8), 236, PALE, 3)
    s.line(at(0), 236, at(1), 236, ORANGE, 8)
    for v in (0, 1):
        s.dot(at(v), 236, ORANGE, 8)
    s.dot(at(X), 236, BLUE, 8)
    for v in (0, 1, X):
        s.text(at(v) - (6 if v == 1 else 0), 264, num(float(v)), size=15)
    s.text(at(.5), 268, t['K'], bold=True, italic=True)
    s.text(at(X), 220, t['x'], bold=True, italic=True)
    s.size(at(small[0]), 292, at(small[1]), 292, f"{num(float(small[0]))} … {num(float(small[1]))}")
    return s


def machine(t, num):
    s = Sheet(700, 416)
    def px(v):
        return 230 + 380 * v
    def py(v):
        return 250 - 190 * v
    s.line(px(0), py(0), px(1), py(0), INK, 4)
    s.line(px(0), py(0), px(0), py(1), INK, 4)
    s.curve([(px(k / 40), py(tent(k / 40))) for k in range(41)], INK, 3)
    s.text(px(0), 26, t['machine'], size=15, bold=True)
    for i, (a, b) in enumerate(RUGS):
        colour, x = (ORANGE, 188) if i == 0 else (BLUE, 160) if i == 1 else (GREY, 126)
        s.rect(x, py(b), 22, py(a) - py(b), colour, opacity=.3 if i < 2 else .2)
        for v in (a, b):
            s.line(x, py(v), x + 22, py(v), INK, 2, '4 4')
        s.text(x + 11, (py(a) + py(b)) / 2 + 5, i + 1, size=15, bold=True)
        for p, q in back((a, b)):
            p, q = max(p, 0), min(q, 1)
            low = 296 + (i * 30 if i < 2 else 66)
            left, right = px(p) if p else px(0) - 16, px(q) if q < 1 else px(1) + 16
            lay(s, left, right, low, colour, 22, .3 if i < 2 else .2)
            s.text((left + right) / 2, low - 6, i + 1, size=15, bold=True)
            if i < 2:
                for v in (p, q):
                    if 0 < v < 1:
                        s.line(px(v), py(tent(v)), px(v), low - 22, colour, 1.2, '2 5')
        if i < 2:
            v = b if i == 0 else a
            s.line(x + 22, py(v), px(1 - v / 2), py(v), colour, 1.2, '2 5')
    s.text(118, py(.3) + 5, t['homes'], at='end', size=15)
    s.text(118, py(.7) + 5, t['homes'], at='end', size=15)
    s.text(px(0) - 34, 304, t['kept'], at='end', size=15, bold=True)
    s.text(px(0) - 34, 357, t['homes'], at='end', size=15)
    s.text(px(.5), 400, t['place'], size=15, bold=True)
    return s


def ring(t, num):
    s = Sheet(700, 420)
    def circle(cx, cy, r, a, b, colour=INK):
        pts = [(cx + r * cos(2 * pi * (a + (b - a) * k / 80)), cy - r * sin(2 * pi * (a + (b - a) * k / 80))) for k in range(81)]
        s.curve(pts, colour, 4)
        return pts[0], pts[-1]
    for y, head, full in ((36, t['oneend'], False), (246, t['twoends'], True)):
        s.text(24, y, head, at='start', bold=True)
        c = y + 90
        s.line(30, c, 190, c, INK, 4)
        s.dot(30, c, ORANGE, 8)
        s.dot(190, c, ORANGE if full else INK, 8)
        if not full:
            s.dot(190, c, '#fff', 5)
        s.text(30, c + 30, '0')
        s.text(190, c + 30, '1')
        s.arrow(214, c, 286, c, INK)
        s.text(250, c - 12, t['bend'], size=15)
        if full:
            r = 25
            s.curve([(360 + r * cos(v), c - r - r * sin(v)) for v in (pi / 9 + (3 * pi / 2 - pi / 9) * k / 40 for k in range(41))]
                    + [(360 + r * cos(v), c + r - r * sin(v)) for v in (pi / 2 - (3 * pi / 2 - pi / 9) * k / 40 for k in range(41))], INK, 4)
            for name, side in (('0', 1), ('1', -1)):
                p = 360 + side * r * cos(pi / 9), c - side * (r + r * sin(pi / 9))
                s.dot(*p, ORANGE, 8)
                s.text(p[0] + 16 * side, p[1] + 6, name, size=15)
        else:
            circle(360, c, 48, 0, 1)
            s.dot(408, c, ORANGE, 8)
            s.text(420, c + 6, '0', at='start', size=15)
            q = (360 + 48 * cos(2 * pi * .95), c - 48 * sin(2 * pi * .95))
            s.dot(*q, BLUE, 6)
            s.text(q[0] + 12, q[1] + 14, num(.99), at='start', size=15)
        x0 = 480
        s.arrow(x0, c, x0 + 66, c, INK)
        s.text(x0 + 33, c - 12, t['wayback'], size=15)
        if full:
            s.line(560, c, 676, c, INK, 4)
            for x, name in ((560, '0'), (676, '1')):
                s.dot(x, c, ORANGE, 8)
                s.text(x, c + 30, name, size=15)
        else:
            p, q = circle(620, c, 48, 0, .86)
            s.dot(*p, ORANGE, 8)
            s.dot(*q, INK, 8)
            s.dot(*q, '#fff', 5)
        s.text(620, c + 76, t['fine'] if full else t['torn'], bold=True, size=15)
        if full:
            s.text(360, c + 76, t['tied'], size=15)
    s.line(20, 218, 680, 218, PALE, 2)
    return s


def way(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, (picture, title) in enumerate(zip((readers, rooms, twins, extra, quarrel, machine, ring, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
