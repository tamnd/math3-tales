"""The seven pictures of D11 1.3, drawn from the games in sums.py."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import TABLE, last, play

HOST = ('dealer', dict(coat='#b3262e', hair='#3a2a22', h=150, legs='#2b2b2b'))
TEXT = {
    'en': dict(
        passes='passes', goes='goes first', winner='stays', children='number of children', stool='winning stool', before='stools', after='on the backs', go='go', again='the host passes 1 again',
        first='first round', one='goes too', passes3='the host passes 3',
        road=[('Last time', 'the stool that won'), ('The table', 'a new line at each 1'), ('The guess', 'double the rest, add one'), ('One round', 'half the children, new numbers'),
              ('Recursion', 'from small to large'), ('Induction', 'from line to line')],
        titles=['Ten stools in a ring with the numbers 1 to 10. The host stands in the middle with his hat. An arrow shows that he goes from 1 to 2',
                'Ten stools in a ring. Beside them stands the order in which the children go: 2, 4, 6, 8, 10, 3, 7, 1, 9. Stool 5 is orange',
                'Sixteen dots. They stand at 1 for 1, 2, 4, 8 and 16 children, and between these they climb by two',
                'A row of ten stools. Those with even numbers are empty. Under 1, 3, 5, 7 and 9 stand the new numbers 1 to 5',
                'A row of five stools. Those with the numbers 2, 4 and 1 are empty. Under 3 and 5 stand the new numbers 1 and 2',
                'Boxes for 1 to 15 children in four lines. Each box has lines to the two boxes with twice as many children. In each box stands the winner',
                'Six boxes: last time, the table, the guess, one round, recursion, induction']),
    'vi': dict(
        passes='bỏ qua', goes='ra đầu tiên', winner='ở lại', children='số trẻ', stool='ghế thắng', before='số ghế', after='số trên lưng', go='ra', again='ông chủ phố lại bỏ qua ghế 1',
        first='vòng đầu', one='cũng ra', passes3='ông chủ phố bỏ qua ghế 3',
        road=[('Ván trước', 'chiếc ghế vừa thắng'), ('Cái bảng', 'gặp số 1 thì xuống dòng'), ('Dự đoán', 'nhân đôi phần dư, cộng một'), ('Một vòng', 'còn một nửa, mang số mới'),
              ('Hệ thức truy hồi', 'từ nhỏ đến lớn'), ('Quy nạp', 'dòng này trao dòng sau')],
        titles=['Mười chiếc ghế thành vòng, đánh số từ 1 đến 10. Ông chủ phố đội mũ đứng ở giữa. Mũi tên cho thấy ông đi từ ghế 1 sang ghế 2',
                'Mười chiếc ghế thành vòng. Bên cạnh ghi thứ tự các em đi ra: 2, 4, 6, 8, 10, 3, 7, 1, 9. Ghế 5 màu cam',
                'Mười sáu chấm. Các chấm nằm ở mức 1 khi có 1, 2, 4, 8 và 16 đứa trẻ, ở giữa thì leo lên từng nấc hai đơn vị',
                'Một hàng mười chiếc ghế. Ghế mang số chẵn bỏ trống. Dưới 1, 3, 5, 7, 9 là các số mới từ 1 đến 5',
                'Một hàng năm chiếc ghế. Các ghế 2, 4 và 1 bỏ trống. Dưới 3 và 5 là các số mới 1 và 2',
                'Các ô cho 1 đến 15 đứa trẻ xếp thành bốn dòng. Mỗi ô nối với hai ô có số trẻ gấp đôi. Trong mỗi ô có ghi ghế thắng',
                'Sáu ô: ván trước, cái bảng, dự đoán, một vòng, hệ thức truy hồi, quy nạp']),
}


def stool(s, x, y, words, fill=SAND, r=21, empty=False):
    for d in (-.55, .55):
        s.line(x + r * d, y + r * .6, x + r * d * 1.45, y + r * 1.5, GREY if empty else INK, 3)
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{"#fff" if empty else fill}" stroke="{GREY if empty else INK}" stroke-width="2"'
          + (' stroke-dasharray="5 4"' if empty else '') + '/>')
    s.text(x, y + 6, words, GREY if empty else INK if fill == SAND else '#fff', bold=not empty)


def ring(n, x, y, rx, ry):
    return [(x + rx * cos(radians(90 - 360 * k / n)), y - ry * sin(radians(90 - 360 * k / n))) for k in range(n)]


def start(t, num):
    s = Sheet(700, 362)
    for k, (x, y) in enumerate(ring(10, 350, 186, 236, 138), 1):
        stool(s, x, y, k)
    s.add(kit.person(HOST, 350, 268, 1, 1, 52))
    (x, y), (u, v) = ring(10, 350, 186, 236, 138)[:2]
    s.text(x - 32, y - 2, t['passes'], at='end', size=15)
    s.text(u + 32, v + 4, t['goes'], at='start', size=15)
    s.arrow(x + 28, y + 6, u - 24, v - 8, ORANGE, 3)
    return s


def order(t, num):
    s = Sheet(700, 400)
    out, stays = play(10)
    spots, outside = ring(10, 350, 184, 190, 128), ring(10, 350, 192, 246, 178)
    for k, ((x, y), (u, v)) in enumerate(zip(spots, outside, strict=True), 1):
        stool(s, x, y, k, ORANGE if k == stays else SAND)
        if k == stays:
            s.text(x, y + 58, t['winner'], bold=True)
        else:
            s.text(u, v + 5, f'{out.index(k) + 1}.', BLUE, size=17, bold=True)
    return s


def steps(t, num):
    s = Sheet(700, 370)
    p = s.plane(66, 310, 36, xs=(0, 16), ys=(0, 16), unit_y=16.4, numbers=False)
    for i in range(1, 17):
        s.text(p(i, 0)[0], 330, i, size=14)
    for j in (1, 3, 5, 7, 9, 11, 13, 15):
        s.text(56, p(0, j)[1] + 5, j, at='end', size=14)
    s.text(354, 358, t['children'], size=15)
    s.text(78, 22, t['stool'], size=15, at='start')
    lines = [[1], [2, 3], [4, 5, 6, 7], list(range(8, 16)), [16]]
    for line in lines:
        s.curve([p(n, TABLE[n - 1]) for n in line] if len(line) > 1 else [p(line[0], 1)] * 2, BLUE, 2)
        for n in line:
            s.dot(*p(n, TABLE[n - 1]), ORANGE if n == line[0] else BLUE, 6)
    return s


def halves(t, num):
    s = Sheet(700, 250)
    s.text(12, 78, t['before'], at='start', size=15)
    for k in range(1, 11):
        x = 142 + 57 * (k - 1)
        stool(s, x, 72, k, empty=k % 2 == 0)
        if k % 2:
            s.arrow(x, 116, x, 158, BLUE, 2)
            s.dot(x, 180, BLUE, 17, (k + 1) // 2)
    s.text(12, 186, t['after'], at='start', size=15)
    s.text(427, 24, f"{t['first']}: 2, 4, 6, 8, 10 {t['go']}", size=15)
    s.text(142 - 18, 234, t['again'], at='start', size=15)
    return s


def odd(t, num):
    s = Sheet(700, 250)
    s.text(12, 78, t['before'], at='start', size=15)
    for k in range(1, 6):
        x = 190 + 96 * (k - 1)
        stool(s, x, 72, k, empty=k in (1, 2, 4))
        if k in (3, 5):
            s.arrow(x, 116, x, 158, BLUE, 2)
            s.dot(x, 180, BLUE, 17, (k - 1) // 2)
    s.text(190, 134, t['one'], size=15)
    s.text(12, 186, t['after'], at='start', size=15)
    s.text(382, 24, f"{t['first']}: 2, 4, 1 {t['go']}", size=15)
    s.text(382, 234, t['passes3'], size=15)
    return s


def tree(t, num):
    s = Sheet(700, 372)
    at = {}
    for row, (a, b) in enumerate(((1, 1), (2, 3), (4, 7), (8, 15))):
        for n in range(a, b + 1):
            at[n] = (118 + 572 * (n - a + .5) / (b - a + 1), 46 + 92 * row)
    for n in range(2, 16):
        (x, y), (u, v) = at[n // 2], at[n]
        on = n in (2, 5, 10)
        s.line(x, y + 26, u, v - 26, ORANGE if on else GREY, 4 if on else 1.5)
    for n, (x, y) in at.items():
        on = n in (1, 2, 5, 10)
        s.rect(x - 27, y - 26, 54, 52, '#fbeedd' if on else SAND, ORANGE if on else INK, 3 if on else 1.5, r=7)
        s.text(x, y - 5, n, size=17, bold=True)
        s.text(x, y + 17, last(n), size=17)
    s.text(12, 41, t['children'], at='start', size=14, bold=True)
    s.text(12, 63, t['stool'], at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 222)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((start, order, steps, halves, odd, tree, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
