"""The seven pictures of N2 8.1, calculated from the numbers in sums.py."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALICE, OLIVER, ROUND, chalk

GREEN, STONE = '#398d76', '#cfc8ba'
TEXT = {
    'en': dict(
        pole='pole', hat='hat', snail='snail', east='east', north='north', places='places on the moor', numbers='their two numbers',
        first='first', second='second', onmoor='on the moor', oftable='the two numbers', truth='truth', table='table',
        start='start', round=['start', '1/8', '1/4', '3/8', '1/2'], startend='start and 1/2',
        sheet='before', folded='after the fold', fold='the fold', cube='the cube', root='the way back: the cube root', level='level here', upright='upright here',
        q='Is the determinant 0 here?', no='no', yes='yes', near=['Near here: one way back,', 'and it has slopes'], far=['Far away: no answer.', 'A twin is possible'],
        none=['No way back', 'with slopes'], twins=['Perhaps twins,', 'as near as one likes', '(the fold)'], steep=['Perhaps a way back', 'that stands upright', '(the cube)'],
        titles=['A map of rocks with two numbers on each. Rocks opposite to each other across the pole have the same numbers',
                'Left two small squares on opposite sides of the pole, right one bent patch, to which both of them go',
                'Left a small square with sides of ten paces. Right a slanted square from the table and a slightly bent patch',
                'Left half a circle with five places, right a whole circle with the numbers of these places',
                'Left a sheet with five upright lines and a dashed fold, right the folded sheet on which the lines lie in pairs on each other',
                'Two curves: the cube, level at 0, and the cube root, upright at 0',
                'A chart with one question, is the determinant 0 here, and what follows from no and from yes']),
    'vi': dict(
        pole='cọc', hat='mũ', snail='ốc sên', east='đông', north='bắc', places='các chỗ trên bãi đá', numbers='hai số của chúng',
        first='số thứ nhất', second='số thứ hai', onmoor='trên bãi đá', oftable='hai số tương ứng', truth='sự thật', table='theo bảng',
        start='lúc đầu', round=['lúc đầu', '1/8', '1/4', '3/8', '1/2'], startend='lúc đầu và 1/2',
        sheet='lúc đầu', folded='sau khi gấp', fold='nếp gấp', cube='lập phương', root='đường về: căn bậc ba', level='ở đây bằng phẳng', upright='ở đây dựng đứng',
        q='Định thức ở đây có bằng 0 không?', no='khác 0', yes='bằng 0', near=['Quanh đây: một đường về,', 'và nó có độ dốc'], far=['Nơi xa: không trả lời.', 'Có thể có chỗ sinh đôi'],
        none=['Không có đường về nào', 'có độ dốc'], twins=['Có thể có cặp sinh đôi,', 'gần mấy cũng có', '(nếp gấp)'], steep=['Có thể có đường về', 'dựng đứng', '(lập phương)'],
        titles=['Bản đồ các tảng đá, mỗi tảng có hai số. Hai tảng đối diện nhau qua cọc có hai số giống nhau',
                'Bên trái hai ô vuông nhỏ ở hai phía đối diện của cọc, bên phải một mảnh cong mà cả hai cùng đi tới',
                'Bên trái ô vuông nhỏ cạnh mười bước. Bên phải ô vuông nghiêng theo bảng và một mảnh hơi cong',
                'Bên trái nửa đường tròn với năm chỗ, bên phải cả đường tròn với hai số của năm chỗ ấy',
                'Bên trái tờ giấy có năm đường thẳng đứng và nếp gấp nét đứt, bên phải tờ giấy đã gấp, các đường chồng lên nhau từng đôi',
                'Hai đường cong: lập phương bằng phẳng tại 0, căn bậc ba dựng đứng tại 0',
                'Sơ đồ với một câu hỏi, định thức ở đây có bằng 0 không, và điều suy ra trong mỗi trường hợp']),
}


def rock(s, x, y, r=17):
    s.path(f'M{x - r} {y + r * .55}q{-r * .2} {-r * 1.1} {r * .7} {-r * 1.3}q{r * .8} {-r * .3} {r * 1.15} {r * .55}q{r * .35} {r * .5} {r * .1} {r * .75}z', STONE, INK, 1.5)


def moor(t, num):
    s = Sheet(700, 476)
    s.rect(0, 0, 700, 476, '#f4f6f1')
    p = s.plane(350, 236, 150, (-2, 2), (-1, 1), num=num, names=('', t['north']))
    s.text(690, 226, t['east'], at='end', size=15)
    s.line(*p(0, .16), *p(0, -.1), INK, 7)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(0, 0)[0] + 12, p(0, 0)[1] + 20, t['pole'], at='start', bold=True)
    rocks = [ALICE, OLIVER, (-.5, 1), (.5, -1), (1.7, -.5), (-1.7, .5), (1.3, 1.1), (-1.3, -1.1)]
    for x, y in rocks:
        q = p(float(x), float(y))
        rock(s, *q)
        u, v = chalk(float(x), float(y))
        s.text(q[0], q[1] + 31, f'({num(u)}; {num(v)})' if t['pole'] != 'pole' else f'({num(u)}, {num(v)})', size=16, bold=(x, y) in (ALICE, OLIVER))
    x, y = p(1, .5)
    s.path(f'M{x - 17} {y - 14}h34M{x - 10} {y - 15}v-13h20v13z', ORANGE, ORANGE, 4)
    s.add(kit.person('alice', x + 48, y + 14, .62, -1), kit.person('oliver', *(a + b for a, b in zip(p(-1, -.5), (-50, 14), strict=False)), .62, 1))
    s.text(x - 24, y - 20, t['hat'], at='end', size=15)
    x, y = p(-1, -.5)
    s.path(f'M{x - 15} {y - 13}h26q6 0 6 -9', stroke=BLUE, width=4)
    s.dot(x - 3, y - 21, BLUE, 9)
    s.ring(x - 3, y - 21, 4, colour='#fff', width=2, dash='')
    s.text(x + 26, y - 18, t['snail'], at='start', size=15)
    return s


def patch(n=12, e=.2):
    """The edge of the square round Alice's rock with half side e."""
    k = [-e + 2 * e * i / n for i in range(n + 1)]
    return [(1 + a, .5 - e) for a in k] + [(1 + e, .5 + a) for a in k] + [(1 - a, .5 + e) for a in k] + [(1 - e, .5 - a) for a in k]


def twosquares(t, num):
    s = Sheet(700, 350)
    p = s.plane(166, 190, 110, (-1, 1), (-1, 1), num=num, names=('x', 'y'))
    w = s.plane(450, 300, 110, (0, 2), (0, 2), num=num, names=('', ''))
    edge = patch()
    s.poly([p(*a) for a in edge], BLUE, BLUE, 2, .3)
    s.poly([p(-a, -b) for a, b in edge], ORANGE, ORANGE, 2, .3)
    s.poly([w(*chalk(*a)) for a in edge], GREEN, GREEN, 2, .25)
    s.dot(*p(1, .5), BLUE, 4)
    s.dot(*p(-1, -.5), ORANGE, 4)
    s.dot(*w(.75, 1), GREEN, 4)
    s.dot(*p(0, 0), INK, 5)
    s.text(p(1, .5)[0] + 4, p(1, .72)[1] - 4, 'V', bold=True)
    s.text(p(-1, -.5)[0], p(-1, -.72)[1] + 18, '−V', bold=True)
    s.text(w(.88, 1.32)[0], w(.88, 1.32)[1], 'W', bold=True)
    s.path(f'M{p(1.25, .62)[0]} {p(1.25, .62)[1]}Q400 60 {w(.3, 1.3)[0]} {w(.3, 1.3)[1]}', stroke=BLUE, width=2)
    s.arrow(w(.25, 1.33)[0], w(.25, 1.33)[1] - 1, w(.38, 1.25)[0], w(.38, 1.25)[1], BLUE, 2)
    s.path(f'M{p(-.72, -.6)[0]} {p(-.72, -.6)[1]}Q350 350 {w(.5, .62)[0]} {w(.5, .62)[1]}', stroke=ORANGE, width=2)
    s.arrow(w(.45, .55)[0], w(.45, .55)[1], w(.58, .74)[0], w(.58, .74)[1], ORANGE, 2)
    s.text(166, 28, t['places'], bold=True)
    s.text(540, 28, t['numbers'], bold=True)
    s.text(p(0, 0)[0] + 10, p(0, 0)[1] - 8, t['pole'], at='start', size=14)
    return s


def four(t, num):
    s = Sheet(700, 372)
    u = 960
    x0, y0 = 90, 270
    s.rect(x0, y0 - 110, 110, 110, BLUE, BLUE, 2, opacity=.25)
    s.arrow(x0, y0, x0 + 110, y0, ORANGE, 4, head=14)
    s.arrow(x0, y0, x0, y0 - 110, INK, 4, head=14)
    s.dot(x0, y0, INK, 5)
    s.text(x0 + 55, y0 + 26, num(.1) + ' ' + t['east'], size=15)
    s.text(x0 - 4, y0 - 124, num(.1) + ' ' + t['north'], size=15)
    s.text(x0 + 50, y0 + 54, '(1, 0.5)' if t['pole'] == 'pole' else '(1; 0,5)', GREY, size=15)
    s.text(145, 30, t['onmoor'], bold=True)
    a, b = 410, 336

    def q(x, y):
        n = chalk(1 + x, .5 + y)
        return a + (n[0] - .75) * u, b - (n[1] - 1) * u
    k = [i / 100 for i in range(11)]
    s.poly([q(i, 0) for i in k] + [q(.1, i) for i in k] + [q(.1 - i, .1) for i in k] + [q(0, .1 - i) for i in k], BLUE, BLUE, 2, .25)
    e, n = (.2 * u, .1 * u), (-.1 * u, .2 * u)
    s.line(a + e[0], b - e[1], a + e[0] + n[0], b - e[1] - n[1], INK, 1.5, '6 4')
    s.line(a + n[0], b - n[1], a + e[0] + n[0], b - e[1] - n[1], INK, 1.5, '6 4')
    s.arrow(a, b, a + e[0], b - e[1], ORANGE, 4, head=14)
    s.arrow(a, b, a + n[0], b - n[1], INK, 4, head=14)
    s.dot(a, b, INK, 5)
    semi = ', ' if t['pole'] == 'pole' else '; '
    s.text(a + e[0] + 34, b - e[1] + 32, f'({num(.2)}{semi}{num(.1)})', at='middle', size=15)
    s.text(a + n[0] - 12, b - n[1] + 22, f'({num(-.1)}{semi}{num(.2)})', at='end', size=15)
    s.text(a + 12, b + 24, f'({num(.75)}{semi}1)', GREY, size=15)
    s.text(385, 30, t['oftable'], bold=True)
    s.arrow(228, 215, 272, 215, GREY, 3)
    return s


def winding(t, num):
    s, r = Sheet(700, 340), 100
    marks = [INK, BLUE, ORANGE, GREEN, INK]
    for x0, end, word in ((160, pi, t['onmoor']), (480, 2 * pi, t['numbers'])):
        y0 = 190
        s.line(x0 - 142, y0, x0 + 130, y0, PALE, 2)
        s.line(x0, y0 - 128, x0, y0 + 128, PALE, 2)
        s.ring(x0, y0, r, colour=PALE, dash='', width=3)
        s.curve([(x0 + r * cos(end * i / 90), y0 - r * sin(end * i / 90)) for i in range(91)], BLUE, 3.5)
        b = end * .44
        s.arrow(x0 + r * cos(b - .03), y0 - r * sin(b - .03), x0 + r * cos(b + .06), y0 - r * sin(b + .06), BLUE, 3.5, head=15)
        s.text(x0, 30, word, bold=True)
        s.dot(x0, y0, INK, 5)
    for k, place, n in ROUND:
        for x0, (x, y) in ((160, place), (480, n)):
            if x0 == 480 and k == 4:
                continue
            s.dot(x0 + r * x, 190 - r * y, marks[k], 7)
            word = t['startend'] if x0 == 480 and k == 0 else t['round'][k]
            far = 16 if abs(x) > .1 else 0
            at = 'start' if x > .1 else 'end' if x < -.1 else 'start'
            dx, dy = (far if x > 0 else -far) + (12 if not far else 0), -12 if y > -.1 else 22
            s.text(x0 + r * x + (dx if x0 == 160 or k else 8), 190 - r * y + (dy if x0 == 160 or k else -14), word, at=at, size=15)
    return s


def fold(t, num):
    s = Sheet(700, 318)
    p = s.plane(190, 166, 120, (-1, 1), (-1, 1), grid=False, num=num, numbers=False, names=('x', ''))
    w = s.plane(450, 166, 150, (0, 1), (0, 0), grid=False, numbers=False, names=('x²', ''))
    s.rect(p(-1, 1)[0], p(0, 1)[1], 240, 240, SAND, GREY, 1, opacity=.55)
    s.rect(*w(0, .8), 150, 240, SAND, GREY, 1, opacity=.9)
    for x, colour in ((.5, BLUE), (-.5, BLUE), (1, ORANGE), (-1, ORANGE)):
        s.line(*p(x, -1), *p(x, 1), colour, 4)
        s.text(p(x, 0)[0] + (6 if x > 0 else 7), p(0, -1)[1] + 22, num(x), size=15)
        s.dot(*p(x, .5), colour, 6)
        s.line(*w(x * x, .8), *w(x * x, -.8), colour, 4)
        s.dot(*w(x * x, .4), colour, 6)
    s.line(*p(0, 1), *p(0, -1), INK, 2.5, '7 5')
    s.line(*w(0, .8), *w(0, -.8), INK, 2.5, '7 5')
    s.text(190, 22, t['sheet'], bold=True)
    s.text(530, 22, t['folded'], bold=True)
    s.text(p(0, -1)[0], p(0, -1)[1] + 22, t['fold'], size=15)
    s.text(w(.25, 0)[0], w(0, -.8)[1] + 22, num(.25), size=15)
    s.text(w(1, 0)[0], w(0, -.8)[1] + 22, '1', size=15)
    s.text(w(0, 0)[0] - 12, w(0, -.8)[1] + 22, t['fold'], size=15, at='end')
    s.arrow(330, 90, 400, 90, GREY, 3)
    return s


def cube(t, num):
    s = Sheet(700, 330)
    for x0, power, word, spot, names in ((180, 3, t['cube'], t['level'], ('x', 'x³')), (530, 1 / 3, t['root'], t['upright'], ('u', 'x'))):
        p = s.plane(x0, 180, 105, (-1, 1), (-1, 1), num=num, names=('', ''))
        ts = [i / 60 for i in range(-64, 65)]
        pts = [(a, a ** 3) for a in ts]
        s.curve([p(*(q if power == 3 else q[::-1])) for q in pts if abs(q[1]) <= 1.2], BLUE, 3.5)
        s.line(*(p(-.3, 0) if power == 3 else p(0, -.35)), *(p(.3, 0) if power == 3 else p(0, .35)), ORANGE, 5)
        s.dot(x0, 180, ORANGE, 6)
        s.text(x0, 26, word, bold=True)
        s.text(x0 + (20 if power == 3 else -18), 180 + (48 if power == 3 else -20), spot, size=15, at='start' if power == 3 else 'end')
        s.text(x0 + 126, 200, names[0], size=15, italic=True)
        s.text(x0 - 16, 66, names[1], size=15, italic=True, at='end')
    return s


def chart(t, num):
    s = Sheet(700, 352)

    def box(x, y, w, h, words, fill=SAND, opacity=1):
        s.rect(x, y, w, h, fill, INK, r=9, opacity=opacity)
        for i, word in enumerate(words):
            s.text(x + w / 2, y + h / 2 + 6 + 22 * (i - (len(words) - 1) / 2), word)
    box(190, 14, 320, 46, [t['q']])
    s.arrow(270, 62, 160, 124, INK, 2)
    s.arrow(430, 62, 535, 124, INK, 2)
    s.text(196, 88, t['no'], at='end', bold=True)
    s.text(506, 88, t['yes'], at='start', bold=True)
    box(20, 128, 260, 66, t['near'], BLUE, .15)
    box(20, 262, 260, 66, t['far'], '#fff')
    s.line(150, 198, 150, 258, GREY, 2, '6 5')
    box(430, 128, 220, 66, t['none'], ORANGE, .15)
    box(310, 256, 182, 86, t['twins'], '#fff')
    box(506, 256, 182, 86, t['steep'], '#fff')
    s.arrow(510, 198, 420, 258, INK, 2)
    s.arrow(560, 198, 592, 258, INK, 2)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((moor, twosquares, four, winding, fold, cube, chart)):
        picture(t, num).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
