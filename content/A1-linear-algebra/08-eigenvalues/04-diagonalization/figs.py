"""Pictures of A1 8.4: a counter with two clerks, an arrow in two parts, three desks and two rooms."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import WARM, passes, rooms

TEXT = {
    'en': dict(sep=',', cut='cut', tie='tie', three='times 3', one='times 1', goes='goes in', out='comes out', first='first part', second='second part',
               ties='ties up', stretch='stretches', cuts='cuts', off='tie and cut: nothing', stay='remains',
               hours='hours', degrees='degrees', front='front office', back='back office', mean='average',
               road=[('Eigenvalues', 'from the equation'), ('Eigenvectors', 'n independent ones?'), ('P and D', 'same order'),
                     ('A = PDP⁻¹', 'cut, stretch, tie'), ('Powers', 'only D is raised')],
               titles=['A counter with a girl who cuts parcels, two clerks and a woman who ties them up', 'The arrow (3, 1) in two parts before and after the machine',
                       'Three desks that are read from the right', 'Three rounds in a row, in which the inner knots fall away',
                       'Two temperatures that approach their average', 'The road from the eigenvalues to the powers']),
    'vi': dict(sep=';', cut='cắt', tie='buộc', three='nhân 3', one='nhân 1', goes='đi vào', out='đi ra', first='phần thứ nhất', second='phần thứ hai',
               ties='buộc lại', stretch='kéo giãn', cuts='cắt ra', off='buộc rồi cắt: bỏ', stay='giữ lại',
               hours='giờ', degrees='độ', front='phòng ngoài', back='phòng trong', mean='trung bình',
               road=[('Trị riêng', 'từ phương trình'), ('Vector riêng', 'n vector độc lập?'), ('P và D', 'cùng thứ tự'),
                     ('A = PDP⁻¹', 'cắt, kéo, buộc'), ('Lũy thừa', 'chỉ lũy thừa D')],
               titles=['Quầy hàng có cô gái cắt gói, hai nhân viên và người buộc gói', 'Mũi tên (3; 1) tách làm hai phần, trước và sau khi qua máy',
                       'Ba chiếc bàn đọc từ phải sang trái', 'Ba vòng liền nhau, các nút ở giữa được bỏ đi',
                       'Hai nhiệt độ tiến dần về trung bình', 'Con đường từ trị riêng đến lũy thừa']),
}


def counter(t, num):
    s = Sheet(700, 470)
    (a, b), (c, d) = passes(0)[0], passes(1)[0]
    pair = lambda p: f'({num(p[0])}{t["sep"]} {num(p[1])})'  # noqa: E731
    s.add(person(('nell', dict(h=118, coat='#8f4a5a', hair='#5a3a22')), 100, 285, 1, 1, 10))
    s.add(person(('dealer', dict(coat='#6a6f7a', hair='#444', h=140)), 350, 182, 1, 1, 20))
    s.add(person(('bernard', dict(coat='#5b7a5f', h=128)), 350, 396, 1, 1))
    s.add(person(('clara', dict(coat='#4d6480', hair='#7a5a3a')), 600, 285, 1, -1, 10))
    # the knife of the girl and the two halves of a parcel, the knot of the woman
    s.poly([(153, 192), (184, 186), (186, 191), (156, 199)], '#dfe3e6', INK, 1.2)
    for x in (134, 160):
        s.rect(x, 228, 22, 24, '#d9b98a', INK, 1.4, r=2)
    s.rect(518, 226, 50, 26, '#d9b98a', INK, 1.4, r=2)
    s.line(543, 226, 543, 252, ORANGE, 2.5)
    s.line(518, 239, 568, 239, ORANGE, 2.5)
    # the newspaper of the second clerk
    s.rect(356, 302, 42, 34, '#fbfaf5', INK, 1.2, r=2)
    s.line(377, 302, 377, 336, GREY, 1)
    for k in range(4):
        for x in (360, 381):
            s.line(x, 309 + 7 * k, x + 12, 309 + 7 * k, GREY, 1)
    for x, y, words in ((100, 252, t['cut']), (350, 152, t['three']), (350, 366, t['one']), (600, 252, t['tie'])):
        s.rect(x - 78, y + 8, 156, 56, '#c9a36b', INK, r=4)
        s.rect(x - 86, y, 172, 12, '#a97f47', INK, r=3)
        s.rect(x - 48, y + 20, 96, 34, SAND, INK, r=5)
        s.text(x, y + 43, words, bold=True)
    s.text(100, 340, pair(passes(0)[1]), bold=True)
    s.text(600, 340, pair(passes(1)[1]), bold=True)
    for x1, y1, x2, y2, value, colour, dy in ((196, 236, 256, 200, a, ORANGE, -14), (196, 330, 256, 366, b, BLUE, 26),
                                             (444, 200, 504, 236, c, ORANGE, -14), (444, 366, 504, 330, d, BLUE, 26)):
        s.arrow(x1, y1, x2, y2, colour, 3)
        s.text((x1 + x2) / 2, (y1 + y2) / 2 + dy, num(value), bold=True, size=18)
    return s


def parts(t, num):
    s, u = Sheet(700, 430), 42
    for x0, k in ((35, 0), (320, 1)):
        (a, b), whole = passes(k)

        def at(x, y, x0=x0):
            return x0 + x * u, 330 - y * u
        top = 3 if k == 0 else 7
        s.line(*at(0, 0), *at(top + .5 if k == 0 else 8, 0), GREY, 1.2)
        s.line(*at(0, 0), *at(0, top - .2 if k == 0 else 6.8), GREY, 1.2)
        s.line(*at(0, 0), *at(top + .3 if k else 3, top + .3 if k else 3), GREY, 1, '4 4')
        s.arrow(*at(0, 0), *at(a, a), ORANGE, 3.5)
        for j in range(1, a):
            s.dot(*at(j, j), ORANGE, 4)
        s.arrow(*at(a, a), *at(a + b, a - b), BLUE, 3.5)
        s.arrow(*at(0, 0), *at(*whole), INK, 3)
        s.text(at(*whole)[0] + 10, at(*whole)[1] + 26, f'({num(whole[0])}{t["sep"]} {num(whole[1])})', bold=True, at='start' if k == 0 else 'middle')
        s.text(x0 + (70 if k == 0 else 150), 375, t['goes'] if k == 0 else t['out'], bold=True)
    s.line(60, 410, 95, 410, ORANGE, 3.5)
    s.text(104, 415, t['first'], at='start')
    s.line(270, 410, 305, 410, BLUE, 3.5)
    s.text(314, 415, t['second'], at='start')
    s.text(at(3, 3)[0] - 14, at(3, 3)[1] - 14, 'λ = 3', at='end')
    s.text(at(6.5, 5.5)[0] + 16, at(6.5, 5.5)[1] - 4, 'λ = 1', at='start')
    return s


def desks(t, num):
    s = Sheet(700, 250)
    rows = {'P': [['1', '1'], ['1', '−1']], 'D': [['3', '0'], ['0', '1']], 'P⁻¹': [['½', '½'], ['½', '−½']]}
    for x, (name, words) in zip((130, 312, 494), ((n, w) for n, w in zip(rows, (t['ties'], t['stretch'], t['cuts']), strict=True)), strict=True):
        s.matrix(x, 80, rows[name], w=40, h=36)
        s.text(x + 42, 60, name, bold=True, size=18)
        s.text(x + 42, 188, words)
    (a, b), first = passes(0)
    (c, d), last = passes(1)
    for x, p in ((648, first), (457, (a, b)), (275, (c, d)), (62, last)):
        s.text(x, 222, f'({num(p[0])}{t["sep"]} {num(p[1])})', bold=True)
    for x1, x2 in ((612, 494), (420, 312), (238, 100)):
        s.arrow(x1, 217, x2, 217, ORANGE, 2.5)
    return s


def rounds(t, num):
    s = Sheet(700, 190)
    names = ['P', 'D', 'P⁻¹', 'P', 'D', 'P⁻¹', 'P', 'D', 'P⁻¹']
    for i, name in enumerate(names):
        x, gone = 14 + 76 * i, i in (2, 3, 5, 6)
        s.rect(x, 50, 64, 54, '#ffffff' if gone else SAND, GREY if gone else INK, r=6)
        s.text(x + 32, 84, name, GREY if gone else INK, bold=not gone, size=18)
        if gone:
            s.line(x + 8, 98, x + 56, 56, ORANGE, 3)
    for x in (14 + 76 * 2, 14 + 76 * 5):
        s.line(x, 118, x + 140, 118, ORANGE, 2)
        s.text(x + 70, 140, t['off'])
    s.text(350, 178, 'P D D D P⁻¹ = P D³ P⁻¹', bold=True, size=18)
    return s


def temperatures(t, num):
    s = Sheet(700, 350)
    q = s.plane(90, 290, 70, xs=(0, 7), ys=(0, 30), step=5, unit_y=8, names=(t['hours'], t['degrees']), numbers=False, grid=False)
    for k in range(8):
        s.line(*q(k, 0), *q(k, .7), GREY, 1.5)
        s.text(q(k, 0)[0], 310, num(k), GREY, size=14)
    for d in (10, 18, 26):
        s.text(78, q(0, d)[1] + 5, num(d), GREY, at='end', size=14)
    s.line(*q(0, 18), *q(7, 18), GREY, 2, '7 5')
    for i, colour in ((0, ORANGE), (1, BLUE)):
        half = (WARM[i] - 18)
        s.curve([q(k / 20, 18 + half * .6 ** (k / 20)) for k in range(141)], colour, 2)
        for k in range(8):
            s.dot(*q(k, rooms(k)[i]), colour, 5)
    s.text(q(1, 24)[0] + 6, q(1, 24)[1], t['front'], at='start', bold=True)
    s.text(q(1, 11.2)[0] + 6, q(1, 11.2)[1] + 5, t['back'], at='start', bold=True)
    s.text(q(7, 18)[0] + 8, q(7, 18)[1] + 5, t['mean'], at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = counter, parts, desks, rounds, temperatures, road
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
