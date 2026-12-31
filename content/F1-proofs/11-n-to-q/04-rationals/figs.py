"""The seven pictures of F1 11.4: tickets and children, rays of tickets, two trams, the ticket in the middle, planks."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import mix, plus, same

GREEN = '#4d7c5a'
TEXT = {
    'en': dict(coins='coins', kids='children', one='1 coin for 2', three='3 coins for 6', nobody='0 for 0', pond='to the pond', station='to the station', c3='3 coins', c2='2 coins', all='together 5 coins for 6 children',
               wrong="Oliver's way", good='the good way', two='the two fares', k='children', middle='middle',
               planks=[[(60, 180, 'The middle', 'no next fraction'), (260, 180, 'Sum and product', 'for each ticket the same'), (460, 180, 'The turned ticket', 'the half of 1')],
                       [(60, 580, 'The class', 'one fraction is a whole ray of tickets')], [(60, 280, 'The cross products', 'a · d = b · c'), (360, 280, 'The lower number', 'is not 0')],
                       [(60, 580, 'Whole numbers and debts', 'tales 11.1 to 11.3')]],
               titles=['Two groups. Two children with one coin, and six children in three pairs with one coin for each pair', 'Dots for tickets: children to the right, coins upwards. Three rays, for 1 half, 1 third and 1',
                       'The same rays with the ticket 0 for 0 in the corner, where all rays start', 'Six children ride to the pond for 3 coins and then to the station for 2 coins, together 5 coins for 6 children',
                       'A line from 0 to 1. The results 2 fifths and 3 sevenths lie left of 1 half, and the good sum 5 sixths lies on the right', 'Three lines from 1 half to 2 thirds, for 6, 12 and 24 children. On each new line there is a ticket in the middle',
                       'Planks: the middle, sum and product, and the turned ticket lie on the class. The class lies on the cross products and on a lower number that is not 0']),
    'vi': dict(coins='đồng xu', kids='trẻ em', one='1 đồng cho 2', three='3 đồng cho 6', nobody='0 cho 0', pond='tới bờ ao', station='ra ga', c3='3 đồng', c2='2 đồng', all='cả thảy 5 đồng cho 6 trẻ em',
               wrong='cách của Oliver', good='cách tốt', two='hai giá vé', k='trẻ em', middle='ở giữa',
               planks=[[(60, 180, 'Số ở giữa', 'không có số kế tiếp'), (260, 180, 'Tổng và tích', 'vé nào cũng ra một số'), (460, 180, 'Vé lật ngược', 'một nửa của 1')],
                       [(60, 580, 'Lớp', 'một phân số là cả một tia những tấm vé')], [(60, 280, 'Hai tích chéo', 'a · d = b · c'), (360, 280, 'Mẫu số', 'khác 0')],
                       [(60, 580, 'Số nguyên, kể cả những món nợ', 'truyện 11.1 đến 11.3')]],
               titles=['Hai nhóm. Hai bạn nhỏ với một đồng xu, và sáu bạn nhỏ đứng thành ba cặp, mỗi cặp một đồng', 'Các chấm là những tấm vé: trẻ em sang phải, đồng xu lên trên. Có ba tia, cho 1 phần 2, 1 phần 3 và 1',
                       'Vẫn các tia ấy với tấm vé 0 cho 0 ở góc, nơi mọi tia xuất phát', 'Sáu bạn nhỏ đi tới bờ ao hết 3 đồng, rồi ra ga hết 2 đồng, cả thảy 5 đồng cho 6 trẻ em',
                       'Một đường từ 0 tới 1. Hai kết quả 2 phần 5 và 3 phần 7 nằm bên trái 1 phần 2, còn tổng tốt 5 phần 6 nằm bên phải', 'Ba đường từ 1 phần 2 tới 2 phần 3, cho 6, 12 và 24 trẻ em. Trên mỗi đường mới có một tấm vé ở giữa',
                       'Những tấm ván: số ở giữa, tổng và tích, vé lật ngược dựa trên lớp. Lớp dựa trên hai tích chéo và trên mẫu số khác 0']),
}


def child(s, x, y, colour=BLUE):
    s.add(f'<circle cx="{x}" cy="{y - 46}" r="10" fill="#f0cba8" stroke="{INK}" stroke-width="1.6"/>')
    s.path(f'M{x - 12} {y}L{x - 9} {y - 28}Q{x} {y - 40} {x + 9} {y - 28}L{x + 12} {y}Z', colour, INK, 1.6)


def coin(s, x, y, r=13):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e3b94a" stroke="{INK}" stroke-width="1.8"/>')
    s.text(x, y + 5, '1', size=15, bold=True)


def groups(t, num):
    s = Sheet(700, 220)
    for k, x in enumerate((90, 330, 450, 570)):
        s.rect(x - 46, 40, 92, 116, SAND, GREY, 1.5, r=8)
        child(s, x - 20, 142, ORANGE if k == 0 else BLUE)
        child(s, x + 20, 142, ORANGE if k == 0 else BLUE)
        coin(s, x, 64)
    s.text(90, 194, t['one'], ORANGE, bold=True)
    s.text(450, 194, t['three'], BLUE, bold=True)
    return s


def rays(t, num, corner=False):
    s = Sheet(700, 352)
    p = s.plane(70, 300, 58, (0, 9), (0, 4), names=(t['kids'], t['coins']))
    for a, b, colour in ((1, 1, GREEN), (1, 2, ORANGE), (1, 3, BLUE)):
        k = min(8.6 / b, 4 / a)
        s.line(*p(0, 0), *p(b * k, a * k), colour, 2)
        for i in range(1, int(k + .01) + 1):
            s.dot(*p(b * i, a * i), colour, 6)
        x, y = p(b * k, a * k)
        s.add(f'<g transform="translate({x + 22} {y - 6})">')
        s.text(0, -5, a, colour, bold=True)
        s.line(-8, 0, 8, 0, colour, 1.8)
        s.text(0, 16, b, colour, bold=True)
        s.add('</g>')
    if corner:
        x, y = p(0, 0)
        s.ring(x, y, 10, colour='#b3261e', width=3, dash='')
        s.dot(x, y, '#b3261e', 5)
        s.text(x - 18, y + 38, t['nobody'], '#b3261e', at='start', bold=True)
    return s


def corner(t, num):
    return rays(t, num, True)


def tram(s, x, y, colour):
    s.rect(x - 128, y - 86, 256, 82, colour, INK, 2, r=10, opacity=.28)
    s.rect(x - 116, y - 74, 232, 46, '#fff', INK, 1.5, r=4)
    for dx in (-80, 80):
        s.add(f'<circle cx="{x + dx}" cy="{y}" r="11" fill="{INK}"/>')
    s.line(x - 158, y + 12, x + 158, y + 12, GREY, 3)
    for k in range(6):
        xx = x - 90 + 36 * k
        s.add(f'<circle cx="{xx}" cy="{y - 54}" r="9" fill="#f0cba8" stroke="{INK}" stroke-width="1.6"/>')
        s.path(f'M{xx - 12} {y - 29}Q{xx} {y - 54} {xx + 12} {y - 29}Z', colour, INK, 1.4)


def two_trams(t, num):
    s = Sheet(700, 270)
    for x, colour, n, name, cost in ((180, ORANGE, 3, 'pond', 'c3'), (520, BLUE, 2, 'station', 'c2')):
        tram(s, x, 130, colour)
        s.text(x, 30, t[name], colour, bold=True)
        for k in range(n):
            coin(s, x - 52 + k * 32 - (n - 3) * 16, 178)
        s.text(x + 30 + (n - 3) * 8 + 20, 184, t[cost], colour, at='start', bold=True)
    s.arrow(330, 90, 370, 90, INK, 2.5)
    a, b = plus((1, 2), (1, 3))
    assert (a, b) == (5, 6)
    s.text(350, 240, t['all'], bold=True, size=18)
    return s


def fraction(s, x, y, a, b, colour=INK, size=17):
    s.text(x, y - 5, a, colour, size=size, bold=True)
    s.line(x - 9 - 4 * (b > 9), y, x + 9 + 4 * (b > 9), y, colour, 1.8)
    s.text(x, y + size, b, colour, size=size, bold=True)


def results(t, num):
    s, at = Sheet(700, 240), lambda a, b: 50 + 600 * a / b
    s.line(36, 124, 664, 124, INK, 2.5)
    for v in (0, 1):
        s.line(at(v, 1), 116, at(v, 1), 132, INK, 2)
        s.text(at(v, 1), 156, v, bold=True)
    for a, b in ((1, 2), (1, 3)):
        s.dot(at(a, b), 124, INK, 6)
        fraction(s, at(a, b), 160, a, b)
    for q in (mix((1, 2), (1, 3)), mix((2, 4), (1, 3))):
        s.dot(at(*q), 124, ORANGE, 7)
        s.line(at(*q), 112, at(*q) + (-14 if q[1] == 5 else 14), 92, ORANGE, 1.6)
        fraction(s, at(*q) + (-18 if q[1] == 5 else 18), 66, *q, ORANGE)
    s.text(at(2, 5) + 8, 28, t['wrong'], ORANGE, bold=True)
    s.dot(at(5, 6), 124, GREEN, 7)
    s.line(at(5, 6), 112, at(5, 6), 92, GREEN, 1.6)
    fraction(s, at(5, 6), 66, 5, 6, GREEN)
    s.text(at(5, 6), 28, t['good'], GREEN, bold=True)
    s.text((at(1, 2) + at(1, 3)) / 2, 216, t['two'], '#666')
    return s


def middle(t, num):
    s, at = Sheet(700, 330), lambda a, b: 170 + (a / b - .5) * 6 * 450
    for i, (n, marks, new) in enumerate(((6, (3, 4), None), (12, (6, 7, 8), 7), (24, (12, 13, 14, 15, 16), 13))):
        y = 50 + i * 104
        s.text(20, y + 6, f'{n} {t["k"]}', at='start')
        s.line(at(*(1, 2)) - 12, y, at(2, 3) + 12, y, INK, 2)
        for a in marks:
            colour, here = ORANGE if a == new or (n, a) == (24, 14) else INK if a * 2 in (n, n * 4 // 3) else GREY, at(a, n)
            s.dot(here, y, colour, 8 if a == new else 6)
            fraction(s, here, y + 32, a, n, colour if colour == ORANGE else INK)
            if a == new:
                s.text(here, y - 14, t['middle'], ORANGE, size=15, bold=True)
    s.line(at(7, 12), 206, at(7, 12), 250, ORANGE, 1.6, '4 4')
    assert same((6, 12), (1, 2)) and same((16, 24), (2, 3)) and same((7, 12), (14, 24))
    return s


def planks(t, num):
    """Each plank lies on the planks that it touches."""
    s, rows = Sheet(700, 14 + 74 * len(t['planks'])), t['planks']
    for i, row in enumerate(rows):
        for x, w, title, line in row:
            s.rect(x, 8 + i * 74, w, 72, SAND, INK, r=5)
            s.text(x + w / 2, 38 + i * 74, title, bold=True)
            s.text(x + w / 2, 61 + i * 74, line, size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((groups, rays, corner, two_trams, results, middle, planks), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
