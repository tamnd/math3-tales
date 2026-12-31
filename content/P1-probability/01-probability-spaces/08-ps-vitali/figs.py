"""The six pictures of P1 1.8: a turned stretch, three families, a small corridor, the two halves of the reason, the cabinet."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import NAILS, STRETCH, TURN, copies, fractions

RED = '#c0392b'
TEXT = {
    'en': dict(
        bucket='fire bucket', before='before', after='after the turn', length='length 0.2', two='0.05 + 0.15 = 0.2',
        family=['family of 0', 'family of √2 − 1', 'family of π − 3'], turn='turned by {}', together='together',
        some='in some copy', two_='never in two', red='red', way='a fraction', same='one family', nail='y',
        sets='all sets of nails', cabinet='the cabinet', rows=['stretches', 'single nails, lists of nails', 'made from these with “not” and “or”'], out='the red nails',
        road=[('The ring', 'turning changes nothing'), ('Families', 'a fraction apart'), ('One red nail', 'from each family'), ('Copies', 'fill the wall once'), ('The box', 'too much or too little'), ('The cabinet', 'not every set is in it')],
        titles=['Two rings. On the first an arc from 0.7 to 0.9, on the second the same arc turned to 0.95 to 1 and 0 to 0.15',
                'Three rows with points of three families, spread over the whole length. In each row one point is red',
                'Five small rings with twelve nails. Four show the red pattern after turns by 0, 3, 6 and 9 nails, the fifth shows all four together',
                'Two rings. On the left an arrow from a red nail to the nail y. On the right two arrows from two red nails to the same nail y, and the second one is crossed out',
                'A large field for all sets, in it a frame for the cabinet with three drawers. The red nails lie outside the frame',
                'Six steps: the ring, families, one red nail, copies, the box, the cabinet']),
    'vi': dict(
        bucket='xô nước', before='trước', after='sau khi xoay', length='dài 0,2', two='0,05 + 0,15 = 0,2',
        family=['họ của 0', 'họ của √2 − 1', 'họ của π − 3'], turn='xoay {}', together='gộp lại',
        some='nằm trong một bản', two_='không nằm trong hai bản', red='đỏ', way='một phân số', same='cùng một họ', nail='y',
        sets='mọi tập hợp đinh', cabinet='cái tủ', rows=['các quãng', 'từng cái đinh, từng danh sách đinh', 'làm từ các thứ ấy bằng “không”, “hoặc”'], out='nhóm đinh đỏ',
        road=[('Vòng tròn', 'xoay đi vẫn thế'), ('Các họ', 'cách nhau một phân số'), ('Một đinh đỏ', 'cho mỗi họ'), ('Các bản chép', 'phủ kín tường một lần'), ('Cái ô', 'không thừa thì thiếu'), ('Cái tủ', 'không chứa mọi tập hợp')],
        titles=['Hai vòng tròn. Trên vòng thứ nhất có cung từ 0,7 đến 0,9, trên vòng thứ hai chính cung ấy xoay thành từ 0,95 đến 1 và từ 0 đến 0,15',
                'Ba hàng điểm của ba họ, rải khắp chiều dài. Mỗi hàng có một điểm đỏ',
                'Năm vòng tròn nhỏ có mười hai đinh. Bốn vòng cho thấy nhóm đinh đỏ sau khi xoay 0, 3, 6 và 9 đinh, vòng thứ năm gộp cả bốn',
                'Hai vòng tròn. Bên trái có mũi tên từ một đinh đỏ đến đinh y. Bên phải có hai mũi tên từ hai đinh đỏ đến cùng đinh y, mũi tên thứ hai bị gạch chéo',
                'Một khung lớn cho mọi tập hợp, trong đó có khung của cái tủ với ba ngăn kéo. Nhóm đinh đỏ nằm ngoài cái tủ',
                'Sáu bước: vòng tròn, các họ, một đinh đỏ, các bản chép, cái ô, cái tủ']),
}


def at(cx, cy, r, part):
    """The point of a ring at a part of its length, from the top on, in the sense of the clock."""
    a = 2 * pi * part
    return cx + r * sin(a), cy - r * cos(a)


def bend(cx, cy, r, a, b):
    return [at(cx, cy, r, a + (b - a) * i / 40) for i in range(41)]


def rings(s, t, num):
    a, b = STRETCH
    for cx, name, arcs, word, colour, marks in ((175, t['before'], [(a, b)], t['length'], BLUE, (a, b)), (525, t['after'], [(a + TURN, b + TURN)], t['two'], ORANGE, (a + TURN, b + TURN - 1))):
        s.ring(cx, 142, 84, colour=GREY, width=2, dash='')
        for c, d in arcs:
            s.curve(bend(cx, 142, 84, c, d), colour, 11)
        x, y = at(cx, 142, 84, 0)
        s.line(x, y - 10, x, y + 12, INK, 2)
        s.text(x, y + 28, '0', size=15)
        s.text(x, y + 46, t['bucket'], GREY, size=14)
        for m in marks:
            x, y = at(cx, 142, 110, m)
            s.text(x, y + 5, num(round(m, 2)), size=14)
        s.text(cx, 152, name, bold=True)
        s.text(cx, 174, word, colour, size=15)


def families(s, t, num):
    x0, w = 170, 490
    for k, base in enumerate((0, sqrt(2) - 1, pi - 3)):
        y = 36 + 50 * k
        s.line(x0, y, x0 + w, y, SAND, 14)
        s.text(x0 - 14, y + 5, t['family'][k], at='end', size=15)
        for f in fractions(9):
            s.dot(x0 + w * ((base + float(f)) % 1), y, BLUE if k % 2 else GREY, 3.2)
        s.dot(x0 + w * ((base + (1 / 3, 1 / 4, 5 / 7)[k]) % 1), y, RED, 8)
    for v in (0, .25, .5, .75, 1):
        s.line(x0 + w * v, 154, x0 + w * v, 162, INK, 1.5)
        s.text(x0 + w * v, 180, num(v), size=14)


def small(s, t, _):
    shades = [RED, BLUE, ORANGE, GREY]
    for k in range(5):
        cx, cy, r = 74 + 138 * k, 84, 44
        s.ring(cx, cy, r, colour=GREY, width=1.5, dash='')
        for n in range(NAILS):
            x, y = at(cx, cy, r, n / NAILS)
            owner = next(i for i, c in enumerate(copies()) if n in c)
            if k in (owner, 4):
                s.dot(x, y, shades[owner], 7)
            else:
                s.dot(x, y, INK, 2.5)
            if k == 0:
                x, y = at(cx, cy, r + 19, n / NAILS)
                s.text(x, y + 5, n, GREY, size=14)
        s.text(cx, 172, t['turn'].format(3 * k) if k < 4 else t['together'], bold=k == 4, size=15)


def reason(s, t, _):
    for cx, name in ((175, t['some']), (525, t['two_'])):
        s.ring(cx, 142, 78, colour=GREY, width=2, dash='')
        s.text(cx, 262, name, bold=True)
    s.curve(bend(175, 142, 96, .62, 1.13), ORANGE, 2.5)
    head(s, 175, 142, 96, 1.16)
    s.dot(*at(175, 142, 78, .62), RED, 8)
    s.text(at(175, 142, 78, .62)[0] + 14, at(175, 142, 78, .62)[1] + 2, t['red'], RED, at='start', size=15)
    s.text(168, 142, t['way'], ORANGE, size=15)
    s.curve(bend(525, 142, 96, .62, 1.13), ORANGE, 2.5)
    head(s, 525, 142, 96, 1.16)
    s.curve(bend(525, 142, 96, .42, .21), BLUE, 2.5)
    head(s, 525, 142, 96, .19, back=True)
    for p in (.62, .42):
        s.dot(*at(525, 142, 78, p), RED, 8)
    x, y = at(525, 142, 96, .32)
    s.line(x - 9, y - 9, x + 9, y + 9, INK, 3)
    s.line(x - 9, y + 9, x + 9, y - 9, INK, 3)
    s.text(525, 176, t['same'], RED, size=15)
    for cx in (175, 525):
        x, y = at(cx, 142, 78, .175)
        s.dot(x, y, INK, 8)
        s.text(x - 16, y + 6, t['nail'], at='end', italic=True, bold=True)


def head(s, cx, cy, r, p, back=False):
    """The tip of a bent arrow."""
    step = .05 if back else -.05
    tip, foot = at(cx, cy, r, p), at(cx, cy, r, p + step)
    mid = at(cx, cy, r, p + step)
    out, inn = at(cx, cy, r + 7, p + step), at(cx, cy, r - 7, p + step)
    s.poly([tip, out, mid, inn], BLUE if back else ORANGE)
    return foot


def cabinet(s, t, _):
    s.rect(16, 16, 668, 214, '#fff', GREY, 2, r=12)
    s.text(36, 44, t['sets'], GREY, at='start', bold=True)
    s.rect(36, 62, 430, 150, SAND, INK, 2.5, r=6)
    s.text(251, 86, t['cabinet'], bold=True)
    for i, row in enumerate(t['rows']):
        s.rect(52, 98 + 36 * i, 398, 29, '#fff', INK, 1.5, r=3)
        s.text(251, 118 + 36 * i, row, size=14)
    for i, (dx, dy) in enumerate(((0, 0), (38, -22), (74, 8), (20, 30), (58, 42), (104, -14), (110, 34), (-18, 14))):
        s.dot(530 + dx, 120 + dy, RED, 6)
    s.text(575, 202, t['out'], RED, bold=True)


def draw(lang, t, num):
    for i, (make, height) in enumerate([(rings, 262), (families, 192), (small, 188), (reason, 278), (cabinet, 246)]):
        s = Sheet(700, height)
        make(s, t, num)
        s.save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
