"""The seven pictures of A1 4.3, drawn from the numbers in sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both

RED = '#b3372f'
TEXT = {
    'en': dict(
        land='world V', small='kingdom U', page=['page forty:', 'one inhabitant'], gates=['Zero?', 'Sums?', 'Multiples?'], ask=['is 0 at home?', 'is u + v at home?', 'is av at home?'],
        part='part U of V', ok='subspace', back='one no: refused', cases=['two streets', 'a quarter', 'a disc', 'the line x + y = 1'],
        why=['sum outside', 'multiple outside', 'multiple outside', 'zero outside'], meadow='(1, 1)',
        clubs=["Alice's club: no cake", "Oliver's club: one cake"], good='a member', bad='two cakes: out', floors=['x + y + z = 0', 'x + y + z = 1', 'x + y + z = 2'],
        zero='0', sum='sum', sub='subspace', nosub='no subspace', kinds=['the point 0', 'a line through 0', 'the whole plane'],
        road=[('A part of V', 'is it a world?'), ('Ten laws', 'most are inherited'), ('Three gates', 'zero, sum, multiple'),
              ('One bad example', 'is enough to refuse'), ('Zeros on the right', 'always a subspace'), ('The plane', 'point, lines, plane')],
        titles=['A map of a large land with a small land in it, and a yet smaller one with one king', 'Three gates in a row, with a way out for those that are refused',
                'Two streets, a quarter of the plane, a disc and a shifted line, each with an arrow that ends outside',
                'Two members without cake and their sum, two members with one cake and their sum with two cakes',
                'Three parallel floors with two arrows to the middle one and their sum to the top one',
                'Three drawings of the plane: a point, some lines through zero, and all of it', 'Six steps from ten laws to the subspaces of the plane']),
    'vi': dict(
        land='thế giới V', small='vương quốc U', page=['trang bốn mươi:', 'một người dân'], gates=['Vector 0?', 'Tổng?', 'Bội?'], ask=['0 có trong U?', 'u + v có trong U?', 'av có trong U?'],
        part='phần U của V', ok='không gian con', back='trượt một cổng: trả lại', cases=['hai con phố', 'góc phần tư', 'hình tròn', 'đường x + y = 1'],
        why=['tổng ở ngoài', 'bội ở ngoài', 'bội ở ngoài', '0 ở ngoài'], meadow='(1; 1)',
        clubs=['Câu lạc bộ của Alice: không bánh', 'Câu lạc bộ của Oliver: một bánh'], good='là hội viên', bad='hai bánh: phải ra', floors=['x + y + z = 0', 'x + y + z = 1', 'x + y + z = 2'],
        zero='0', sum='tổng', sub='không gian con', nosub='không phải không gian con', kinds=['điểm 0', 'đường thẳng qua 0', 'cả mặt phẳng'],
        road=[('Một phần của V', 'có là thế giới?'), ('Mười điều luật', 'phần lớn có sẵn'), ('Ba cái cổng', 'vector-không, tổng, bội'),
              ('Một ví dụ hỏng', 'đủ để từ chối'), ('Vế phải bằng 0', 'luôn là không gian con'), ('Mặt phẳng', 'điểm, đường, tất cả')],
        titles=['Bản đồ một nước lớn, bên trong có một nước nhỏ, và một nước nhỏ hơn nữa chỉ có một ông vua', 'Ba cái cổng nối nhau, có lối ra cho hồ sơ bị trả lại',
                'Hai con phố, một góc phần tư, một hình tròn và một đường thẳng lệch, mỗi hình có một mũi tên ra ngoài',
                'Hai hội viên không bánh và tổng của họ, hai hội viên một bánh và tổng có hai bánh',
                'Ba tầng song song, hai mũi tên lên tầng giữa và tổng của chúng lên tầng trên',
                'Ba hình vẽ mặt phẳng: một điểm, vài đường thẳng qua điểm 0, và tất cả', 'Sáu bước từ mười điều luật đến các không gian con của mặt phẳng']),
}


def blob(s, x, y, rx, ry, fill, waves, size):
    """A coast: an ellipse with bays."""
    points = [(x + (rx + size * sin(waves * a)) * cos(a), y + (ry + size * sin(waves * a + 1)) * sin(a)) for a in (2 * pi * k / 120 for k in range(120))]
    s.poly(points, fill, INK, 2)


def flag(s, x, y, colour, words=''):
    s.line(x, y, x, y - 46, INK, 2.5)
    s.poly([(x, y - 46), (x + 34, y - 37), (x, y - 26)], colour, INK, 1.5)
    if words:
        s.ring(x + 10, y - 36.5, 4.5, colour='#fff', width=2.5, dash='')


def atlas(t, num):
    s = Sheet(700, 330)
    s.rect(8, 8, 684, 314, '#dbe8f1', INK, r=8)
    blob(s, 330, 170, 290, 128, '#efe6cf', 7, 10)
    blob(s, 250, 190, 132, 74, '#cfe0c4', 5, 7)
    flag(s, 470, 134, BLUE)
    flag(s, 180, 182, ORANGE)
    s.text(500, 176, t['land'], bold=True, size=18)
    s.text(256, 238, t['small'], bold=True, size=17)
    s.rect(262, 148, 72, 60, '#fff', INK, r=4)
    s.path('M286 176l0 -14l7 7l5 -10l5 10l7 -7l0 14z', '#e2b23b', INK, 1.5)
    s.dot(298, 188, '#f0cba8', 9)
    s.line(338, 162, 406, 214, INK, 1.5, '4 4')
    s.text(412, 226, t['page'][0], at='start', size=15)
    s.text(412, 245, t['page'][1], at='start', size=15)
    return s


def gates(t, num):
    s = Sheet(700, 250)
    xs = [190, 330, 470]
    s.rect(6, 74, 114, 60, SAND, INK, r=9)
    s.text(63, 110, t['part'], size=14, bold=True)
    s.arrow(122, 104, xs[0] - 38, 104, INK)
    for k, x in enumerate(xs):
        s.rect(x - 34, 54, 14, 86, '#b9a98a', INK, r=2)
        s.rect(x + 20, 54, 14, 86, '#b9a98a', INK, r=2)
        s.rect(x - 40, 42, 80, 14, '#8f7f60', INK, r=2)
        s.text(x, 112, k + 1, size=24, bold=True)
        s.text(x, 28, t['gates'][k], bold=True)
        s.text(x, 162, t['ask'][k], size=14)
        s.arrow(x, 172, x, 204, RED, 2, '5 4')
        s.arrow(x + 38, 104, (xs[k + 1] - 38 if k < 2 else 552), 104, INK)
    s.line(xs[0] - 60, 210, xs[2] + 60, 210, RED, 2)
    s.text(330, 234, t['back'], size=15)
    s.rect(556, 74, 138, 60, BLUE, INK, r=9, opacity=.18)
    s.text(625, 110, t['ok'], bold=True, size=15)
    return s


def refused(t, num):
    s, u = Sheet(700, 270), 34
    for k in range(4):
        x0, y0 = 92 + 172 * k, 150
        s.arrow(x0 - 78, y0, x0 + 78, y0, GREY, 1.2, head=7)
        s.arrow(x0, y0 + 74, x0, y0 - 88, GREY, 1.2, head=7)
        if k == 0:
            s.line(x0 - 76, y0, x0 + 70, y0, BLUE, 5)
            s.line(x0, y0 + 72, x0, y0 - 78, BLUE, 5)
            s.arrow(x0, y0, x0 + 1.5 * u, y0, INK, 3)
            s.arrow(x0, y0, x0, y0 - 1.5 * u, INK, 3)
            s.arrow(x0, y0, x0 + 1.5 * u, y0 - 1.5 * u, ORANGE, 3)
            s.text(x0 + 1.5 * u + 2, y0 - 1.5 * u - 8, t['meadow'], size=14)
        elif k == 1:
            s.rect(x0, y0 - 80, 72, 80, BLUE, opacity=.3)
            s.arrow(x0, y0, x0 + u, y0 - u, INK, 3)
            s.arrow(x0, y0, x0 - u, y0 + u, ORANGE, 3)
        elif k == 2:
            s.add(f'<circle cx="{x0}" cy="{y0}" r="{1.3 * u:.0f}" fill="{BLUE}" fill-opacity="0.3"/>')
            s.arrow(x0, y0, x0 + 2 * u, y0 - .9 * u, ORANGE, 3)
            s.arrow(x0, y0, x0 + u, y0 - .45 * u, INK, 3)
        else:
            s.line(x0 - 1.1 * u, y0 - 2.1 * u, x0 + 2.1 * u, y0 + 1.1 * u, BLUE, 5)
            s.arrow(x0, y0, x0 + u, y0, INK, 3)
            s.dot(x0, y0, ORANGE, 7)
        s.text(x0, 30, t['cases'][k], size=15, bold=True)
        s.text(x0, 256, t['why'][k], size=15)
    return s


def cake(s, x, y):
    s.path(f'M{x - 15} {y}v-14q15 -10 30 0v14z', '#e9b98f', INK, 1.5)
    s.path(f'M{x - 15} {y - 14}q15 -10 30 0q-4 8 -8 2q-4 7 -8 1q-4 7 -8 0q-4 5 -6 -3z', '#fff', INK, 1.2)
    s.dot(x, y - 22, RED, 4)


def clubs(t, num):
    s = Sheet(700, 300)
    for k, (words, cakes) in enumerate(((('x + 3x²', f'2x {num(-1)[0]} x²', '3x + 2x²'), (0, 0, 0)), (('1 + x', '1 + 2x', '2 + 3x'), (1, 1, 2)))):
        y = 44 + 146 * k
        s.text(20, y - 14, t['clubs'][k], at='start', bold=True)
        for j in range(3):
            x = 20 + 190 * j
            out = k == 1 and j == 2
            s.rect(x, y, 150, 82, ORANGE if out else BLUE, INK if j == 2 else None, 2, 8, .2 if out else .14)
            s.text(x + 75, y + 70, words[j], size=17, italic=True)
            for c in range(cakes[j]):
                cake(s, x + 75 + 40 * (c - (cakes[j] - 1) / 2), y + 44)
            if j < 2:
                s.text(x + 170, y + 50, '+='[j], size=24, bold=True)
        s.text(566, y + 48, t['bad'] if k else t['good'], at='start', size=15)
    return s


def floors(t, num):
    s = Sheet(700, 320)
    ox, oy, skew, gap = 210, 270, 40, 92
    for k in (0, 1, 2):
        y = oy - gap * k
        s.poly([(60, y + 22), (400, y + 22), (400 + 2 * skew, y - 22), (60 + 2 * skew, y - 22)], BLUE if k == 0 else GREY, INK, 1.5, .3 if k == 0 else .16)
        s.text(500, y - 2, t['floors'][k], at='start', size=17, bold=True)
        s.text(500, y + 20, t['nosub'] if k else t['sub'], at='start', size=15)
    a, b = (-70, -gap + 6), (120, -gap - 4)
    s.arrow(ox, oy, ox + a[0], oy + a[1], INK, 3)
    s.arrow(ox, oy, ox + b[0], oy + b[1], INK, 3)
    s.arrow(ox, oy, ox + a[0] + b[0], oy + a[1] + b[1], ORANGE, 3)
    for p in (a, b):
        s.line(ox + p[0], oy + p[1], ox + a[0] + b[0], oy + a[1] + b[1], GREY, 1.5, '5 4')
    s.dot(ox, oy, INK, 5)
    s.text(ox + 14, oy + 14, t['zero'], bold=True)
    s.text(ox + a[0] + b[0] + 12, oy + a[1] + b[1] - 2, t['sum'], at='start', bold=True)
    return s


def plane(t, num):
    s = Sheet(700, 240)
    for k in range(3):
        x0, y0 = 120 + 230 * k, 106
        s.rect(x0 - 96, y0 - 90, 192, 180, BLUE if k == 2 else '#ffffff', GREY, 1.5, 4, .3 if k == 2 else 1)
        s.line(x0 - 96, y0, x0 + 96, y0, PALE if k < 2 else '#fff', 1.5)
        s.line(x0, y0 - 90, x0, y0 + 90, PALE if k < 2 else '#fff', 1.5)
        if k == 1:
            s.line(x0 - 96, y0 + 48, x0 + 96, y0 - 48, BLUE, 5)
            for dx, dy in ((40, 90), (-70, 90)):
                s.line(x0 - dx, y0 + dy, x0 + dx, y0 - dy, BLUE, 2, '6 5')
        if k == 2:
            s.arrow(x0, y0, x0 + 60, y0 - 24, INK, 3)
            s.arrow(x0, y0, x0 + 14, y0 - 60, INK, 3)
            s.text(x0 + 70, y0 - 24, 'v', bold=True)
            s.text(x0 + 16, y0 - 68, 'w', bold=True)
        s.dot(x0, y0, INK, 7)
        s.text(x0, 226, t['kinds'][k], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [atlas, gates, refused, clubs, floors, plane, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
