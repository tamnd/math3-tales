"""The eight pictures of G1 8.1, drawn from the ants, the box of cards and the long road."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ANT, LIST, RESTLESS, STAYS

RED = '#b3261e'
TEXT = {
    'en': dict(
        second='second', metre='distance in metres', sugar='sugar', radius='radius 1/10', dashed='dashed edge: does not belong to the set', solid='solid edge: belongs to it',
        tired='tired ant', restless='forgetful ant', seconds='seconds', distance='distance (metres)',
        ring='ring', rad='radius', crumb='crumb', more='and so on',
        box='in the box', out='taken out', some='Some list is taken out', his='Oliver’s list is taken out', whites='White cards are still there.', none='None of his cards is there.',
        camp='camp', gate='gate', near='a neighbourhood of the gate',
        card='card in', lamp='lamp on', lampset='The red lamp alone is open.', cardset='The red card alone is not open.',
        kinds=['all spaces', 'sequential', 'first countable'], where=['the box with cards', 'the long road with its gate', 'a space in the handbook', 'each world with a ruler'],
        road=[('A trip without an end', 'second after second'), ('Each ring', 'inside from some number on'), ('One crumb a ring', 'first countable'),
              ('The red card', 'no list gets there'), ('The gate', 'a stone behind all camps'), ('Sequential spaces', 'the test with lists is true')],
        titles=['A lump of sugar in a dashed ring. Five ants at the distances 1, 1/2, 1/4, 1/8 and 1/16. Only the last one is in the ring',
                'Two zigzag lines over the seconds 0 to 9. One falls into a grey band and stays there. The other goes back to 1 each second time',
                'Many crumbs round the point p. Four dashed rings with numbers, one inside the other. One numbered crumb is in each ring',
                'Two boxes with the red card 0 and many white cards. On the left four other cards are missing, on the right 1, 1/2, 1/4 and 1/8',
                'A road with the stones 0, 1, 2, 3, omega, omega + 1, gamma and a gate at its end. Three camps stand before gamma. A dashed area after gamma contains the gate',
                'The cards 5, 3, 0, 0, 0 go into a machine. The lamps are white, white, red, red, red',
                'Three boxes, one inside the other: all spaces, sequential spaces, first countable spaces, with an example in each',
                'Six steps: trip, each ring, one crumb a ring, the red card, the gate, sequential spaces']),
    'vi': dict(
        second='giây', metre='khoảng cách tính bằng mét', sugar='đường', radius='bán kính 1/10', dashed='mép nét đứt: không thuộc tập hợp', solid='mép liền: thuộc tập hợp',
        tired='kiến mệt', restless='kiến hay quên', seconds='giây', distance='khoảng cách (mét)',
        ring='vòng', rad='bán kính', crumb='mẩu vụn', more='cứ thế mãi',
        box='trong hộp', out='đã lấy ra', some='Lấy ra một danh sách nào đó', his='Lấy ra danh sách của Oliver', whites='Vẫn còn nhiều thẻ trắng.', none='Không còn tấm nào của cậu.',
        camp='trại', gate='cổng', near='một lân cận của cổng',
        card='thẻ cho vào', lamp='đèn sáng', lampset='Một mình đèn đỏ thì mở.', cardset='Một mình thẻ đỏ thì không mở.',
        kinds=['mọi không gian', 'không gian dãy', 'thỏa tiên đề đếm được thứ nhất'],
        where=['chiếc hộp đựng thẻ', 'con đường dài với cổng', 'một ví dụ trong cẩm nang', 'mọi thế giới có thước'],
        road=[('Chuyến đi mãi', 'hết giây này đến giây khác'), ('Vòng nào cũng vậy', 'từ lúc nào đó ở hẳn lại'), ('Mỗi vòng một mẩu', 'đếm được thứ nhất'),
              ('Tấm thẻ đỏ', 'không danh sách nào tới'), ('Cánh cổng', 'cột mốc sau mọi trại'), ('Không gian dãy', 'tin được phép thử')],
        titles=['Viên đường trong một vòng nét đứt. Năm con kiến ở các khoảng cách 1, 1/2, 1/4, 1/8 và 1/16. Chỉ con cuối ở trong vòng',
                'Hai đường gấp khúc theo giây 0 đến 9. Một đường xuống dải xám và ở lại. Đường kia cứ cách một giây lại về 1',
                'Nhiều vụn bánh quanh điểm p. Bốn vòng nét đứt lồng nhau, có đánh số. Mỗi vòng có một mẩu được đánh số',
                'Hai chiếc hộp có thẻ đỏ 0 và nhiều thẻ trắng. Bên trái thiếu bốn thẻ khác, bên phải thiếu 1, 1/2, 1/4 và 1/8',
                'Con đường có các cột 0, 1, 2, 3, omega, omega + 1, gamma và cánh cổng ở cuối. Ba trại đứng trước gamma. Miền nét đứt sau gamma chứa cổng',
                'Các thẻ 5, 3, 0, 0, 0 đi vào máy. Đèn lần lượt trắng, trắng, đỏ, đỏ, đỏ',
                'Ba khung lồng nhau: mọi không gian, không gian dãy, không gian thỏa tiên đề đếm được thứ nhất, mỗi khung một ví dụ',
                'Sáu bước: chuyến đi, mỗi vòng, mỗi vòng một mẩu, thẻ đỏ, cánh cổng, không gian dãy']),
}


def ant(s, x, y, colour=INK, k=1.0):
    """An ant that walks to the left. Its head is at x."""
    for dx in (9, 13, 17):
        s.line(x + dx * k, y, x + (dx - 4) * k, y + 8 * k, colour, 1.2)
        s.line(x + dx * k, y, x + (dx + 4) * k, y - 8 * k, colour, 1.2)
    s.line(x + 2 * k, y - 2 * k, x - 4 * k, y - 8 * k, colour, 1.2)
    for dx, rx, ry in ((3, 4, 3.4), (12, 5, 3), (23, 7, 4.6)):
        s.add(f'<ellipse cx="{x + dx * k:.1f}" cy="{y}" rx="{rx * k:.1f}" ry="{ry * k:.1f}" fill="{colour}"/>')


def frac(x):
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'


def trip(t, num):
    s, x0, y, u = Sheet(700, 250), 90, 110, 550
    s.add(f'<circle cx="{x0}" cy="{y}" r="{u / 10}" fill="{SAND}"/>')
    s.ring(x0, y, u / 10, colour=GREY, width=2.5)
    s.line(x0, y + 72, x0 + u, y + 72, GREY, 1.5)
    s.rect(x0 - 9, y - 9, 18, 18, '#fff', INK, 2, 3)
    s.text(x0 - 6, y + 32, t['sugar'], size=14)
    s.text(x0, y - 66, t['radius'], size=14)
    for n, d in enumerate(ANT[:5]):
        x = x0 + float(d) * u
        ant(s, x, y, BLUE, .8 if n < 4 else .5)
        s.line(x, y + 67, x, y + 77, INK, 1.5)
        s.text(x, y + 94, frac(d), size=14)
        s.text(x + (8 if n < 4 else 6), y - (20 if n < 4 else 44), f"{t['second']} {n}" if n < 1 else n, size=15, bold=True)
    s.text(x0 + .75 * u, y + 94, t['metre'], GREY, size=14)
    s.line(90, 236, 130, 236, GREY, 2.5, '6 5')
    s.text(140, 241, t['dashed'], at='start', size=14)
    return s


def zigzag(t, num):
    s = Sheet(700, 320)
    x0, y0, u, v = 70, 260, 58, 200
    s.rect(x0, y0 - v / 10, u * 9.4, v / 10, GREY, opacity=.28)
    for i in range(10):
        s.text(x0 + i * u, y0 + 20, i, size=14)
    for d, w in ((1, '1'), (.5, '1/2'), (.25, '1/4'), (.1, '1/10')):
        s.line(x0, y0 - d * v, x0 + 9.4 * u, y0 - d * v, PALE, 1)
        s.text(x0 - 10, y0 - d * v + 5, w, at='end', size=14)
    s.arrow(x0, y0, x0 + 9.7 * u, y0, GREY, 1.5)
    s.arrow(x0, y0, x0, 30, GREY, 1.5)
    s.text(x0 + 9 * u + 8, y0 + 40, t['seconds'], size=14)
    s.text(x0 + 10, 34, t['distance'], at='start', size=14)
    for walk, colour in ((RESTLESS, ORANGE), (ANT, BLUE)):
        p = [(x0 + n * u, y0 - float(d) * v) for n, d in enumerate(walk[:10])]
        s.curve(p, colour, 2.5)
        for q in p:
            s.dot(*q, colour, 5)
    for x, colour, words in ((330, BLUE, t['tired']), (460, ORANGE, t['restless'])):
        s.line(x, 29, x + 30, 29, colour, 2.5)
        s.dot(x + 15, 29, colour, 5)
        s.text(x + 38, 34, words, at='start', size=15, bold=True)
    return s


def crumbs(t, num):
    s, x, y, u = Sheet(700, 380), 215, 190, 172
    for n in (1, 2, 3, 4):
        s.ring(x, y, u / n, colour=GREY, width=2)
    numbers = [(x + u / n * cos(radians(a)), y - u / n * sin(radians(a))) for n, a in ((1, 70), (2, 62), (3, 170), (4, 262))]
    seed = 7
    for _ in range(95):
        seed = (seed * 1103515245 + 12345) % 2**31
        a = seed % 360
        seed = (seed * 1103515245 + 12345) % 2**31
        r = 14 + 164 * (seed % 1000) / 1000
        s.dot(x + r * cos(radians(a)), y - r * sin(radians(a)), '#c9b48c', 3)
    chosen = ((.78, 28), (.40, 118), (.27, 215), (.17, 325))
    p = [(x + u * r * cos(radians(a)), y - u * r * sin(radians(a))) for r, a in chosen]
    s.curve([*p, (x, y)], ORANGE, 1.5)
    for n, q in enumerate(p, 1):
        s.dot(*q, ORANGE, 10)
        s.text(q[0], q[1] + 5, n, '#fff', size=14, bold=True)
    for n, q in enumerate(numbers, 1):
        s.dot(*q, '#fff', 9)
        s.text(q[0], q[1] + 5, n, GREY, size=14, bold=True)
    s.dot(x, y, INK, 5)
    s.text(x + 4, y - 9, 'p', size=17, bold=True, italic=True)
    for i, words in enumerate((t['ring'], t['rad'], t['crumb'])):
        s.text(462 + i * 88, 86, words, size=15, bold=True)
    for n in (1, 2, 3, 4):
        yy = 94 + (n - 1) * 44
        s.rect(420, yy, 260, 38, SAND, r=5)
        s.text(462, yy + 25, n)
        s.text(550, yy + 25, '1' if n == 1 else f'1/{n}')
        s.dot(638, yy + 19, ORANGE, 11)
        s.text(638, yy + 24.5, n, '#fff', size=15, bold=True)
    s.text(550, 296, t['more'], size=15)
    return s


GRID = [['5', '1', '−3', '√2', '1/3', '9'], ['1/2', '7', '12', '0', '1/4', '−1'], ['π', '1/8', '4/7', '60', '−2', '3']]


def boxes(t, num):
    s = Sheet(700, 330)
    his = [frac(x) for x in LIST]
    for k, gone in enumerate((['5', '−3', '7', '1/3'], his)):
        x, y = 18 + k * 346, 50
        s.text(x + 160, 32, t['his' if k else 'some'], bold=True)
        s.rect(x, y, 320, 160, SAND, INK, 2.5, 8)
        for i, row in enumerate(GRID):
            for j, w in enumerate(row):
                cx, cy = x + 13 + j * 50, y + 14 + i * 46
                if w in gone:
                    s.path(f'M{cx} {cy}h44v38h-44z', stroke=GREY, width=1.2, extra='stroke-dasharray="3 5"')
                else:
                    s.rect(cx, cy, 44, 38, RED if w == '0' else '#fff', INK, 1.2, 4)
                    s.text(cx + 22, cy + 25, w, '#fff' if w == '0' else INK, size=16, bold=w == '0')
        s.text(x, 240, f"{t['out']}:", at='start', size=15)
        for j, w in enumerate(gone):
            s.rect(x + 90 + j * 50, 220, 44, 34, '#fff', INK if k == 0 else ORANGE, 2, 4)
            s.text(x + 112 + j * 50, 243, w)
        s.text(x + 302, 243, '…', bold=True)
        s.text(x + 160, 292, t['none' if k else 'whites'], size=16)
    return s


def flag(s, x, y, label):
    s.line(x, y - 8, x, y - 58, INK, 2)
    s.poly([(x, y - 58), (x + 28, y - 49), (x, y - 40)], fill=ORANGE)
    s.text(x, y - 66, label, size=16)


def longroad(t, num):
    s, y = Sheet(700, 270), 150
    s.rect(496, y - 74, 190, 112, BLUE, opacity=.13)
    s.path(f'M686 {y - 74}H496V{y + 38}H686', stroke=BLUE, width=2.5, extra='stroke-dasharray="7 6"')
    s.line(20, y, 640, y, '#c9b48c', 9)
    for x, w in ((34, '0'), (74, '1'), (114, '2'), (154, '3'), (244, 'ω'), (292, 'ω+1'), (470, 'γ')):
        s.dot(x, y, BLUE if w == 'γ' else INK, 7)
        s.text(x, y + 28, w, size=18 if w in 'ωγ' else 15, bold=w == 'γ')
    for x in (199, 382, 560):
        s.rect(x - 16, y - 8, 32, 16, '#fff')
        s.text(x, y + 4, '. . .', bold=True)
    for x, w in ((114, 'α₁'), (292, 'α₂'), (350, 'α₃')):
        flag(s, x, y, w)
    s.dot(350, y, INK, 7)
    s.text(420, y - 45, '. . .', bold=True)
    for x in (632, 664):
        s.rect(x - 4, y - 46, 8, 54, INK)
    s.path(f'M628 {y - 44}Q648 {y - 70} 668 {y - 44}', stroke=INK, width=5)
    s.text(648, y + 28, 'ω₁', size=18, bold=True)
    s.text(591, y - 84, t['near'], size=15)
    s.text(616, y - 26, t['gate'], at='end', size=15)
    s.text(60, y - 60, t['camp'], size=15)
    s.arrow(80, y - 60, 106, y - 50, GREY, 1.5, head=7)
    s.line(20, y + 74, 60, y + 74, BLUE, 2.5, '6 5')
    s.text(70, y + 79, t['dashed'], at='start', size=14)
    return s


def machine(t, num):
    s = Sheet(700, 340)
    s.text(20, 48, t['card'], at='start', size=15)
    s.text(20, 168, t['lamp'], at='start', size=15)
    for k, w in enumerate(STAYS[:5]):
        x = 170 + k * 100
        s.rect(x - 22, 22, 44, 40, RED if w == 0 else '#fff', INK, 1.5, 4)
        s.text(x, 48, w, '#fff' if w == 0 else INK, size=17, bold=True)
        s.arrow(x, 66, x, 84, GREY, 2, head=8)
        s.arrow(x, 122, x, 138, GREY, 2, head=8)
        lamp(s, x, 162, w == 0)
    s.rect(130, 86, 480, 36, '#c9d3d9', INK, 2, 6)
    s.text(370, 110, 'f', size=19, bold=True, italic=True)
    s.text(650, 48, '. . .', bold=True)
    s.text(650, 168, '. . .', bold=True)
    s.line(20, 208, 680, 208, PALE, 2)
    lamp(s, 100, 262, True)
    s.ring(100, 262, 38, colour=INK, width=2.5)
    s.text(154, 267, t['lampset'], at='start', size=15)
    s.rect(398, 242, 44, 40, RED, INK, 1.5, 4)
    s.text(420, 268, 0, '#fff', size=17, bold=True)
    s.ring(420, 262, 38, colour=INK, width=2.5, dash='')
    s.text(470, 267, t['cardset'], at='start', size=15)
    s.line(110, 322, 150, 322, INK, 2.5, '6 5')
    s.text(160, 327, t['dashed'], at='start', size=14)
    s.line(450, 322, 490, 322, INK, 2.5)
    s.text(500, 327, t['solid'], at='start', size=14)
    return s


def lamp(s, x, y, red):
    s.rect(x - 7, y + 10, 14, 12, GREY)
    s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="{RED if red else "#fff"}" stroke="{INK}" stroke-width="2"/>')


def kinds(t, num):
    s = Sheet(700, 310)
    for k, (x, y, w, h, o) in enumerate(((12, 12, 676, 286, .06), (36, 100, 450, 182, .12), (60, 178, 330, 88, .2))):
        s.rect(x, y, w, h, BLUE, INK, 2, 14, o)
        s.text(x + 18, y + 29, t['kinds'][k], at='start', size=17, bold=True)
    for x, y, w in ((460, 46, t['where'][0]), (460, 76, t['where'][1]), (250, 154, t['where'][2]), (90, 240, t['where'][3])):
        s.dot(x, y - 5, ORANGE, 6)
        s.text(x + 14, y, w, at='start', size=15)
    return s


def draw(lang, t, num):
    road = Sheet(700, 215)
    road.road(t['road'], w=206)
    pictures = (trip, zigzag, crumbs, boxes, longroad, machine, kinds, lambda t, num: road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
