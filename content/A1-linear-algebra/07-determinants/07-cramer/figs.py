"""The eight pictures of A1 7.7, drawn from the slips of paper about the stones."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FIVES, THREE, A, B, cofactors, tops, turned

GRASS, RED, STONE = '#7fa65a', '#c0503a', '#a7a7b3'
A1, A2 = [r[0] for r in A], [r[1] for r in A]
TEXT = {
    'en': dict(hands='hands', secret=['Secret method,', 'see the appendix'], red='a red stone: x', grey='a grey stone: y', rs='one red step (2, 1)', gs='one grey step (1, 3)', b='b = (7, 11)', right='the first row, in hands', upward='the second row, in hands', field='number', rail='the rail', first='as on the slip', two='b instead of red', three='b instead of grey',
               push='push', one='one point: (2, 3)', all='the same line twice', none='no point', rowa='first row', rowb='second row', cof='cofactors', turn='turn', adj='turned table', slip='the slip', by='divide by 7', len='lengths',
               rule="Cramer's rule: 101 times", elim='Elimination: once', steps='670,000 steps',
               road=[('Columns', 'as sides of a field'), ('First field', 'not 0? go on'), ('Exchange', 'b for one column'), ('Divide', 'new field by first'), ('Next stone', 'or use elimination')],
               titles=['A slip of paper with two rows: two red stones and a grey one are 7 hands, a red stone and three grey ones are 11 hands',
                       'A plane with one red step (2, 1), one grey step (1, 3) and the point (7, 11) that is to be reached', 'Three parallelograms with the numbers 5, 10 and 15',
                       'The side b slides along a line parallel to the second side until it lies along the first side. The area stays 10', 'Three pairs of lines: they meet in (2, 3), they are the same, they are parallel',
                       'The table of cofactors is turned, multiplied by (5, 5, 2) and divided by 7. The result is (1, 2, 1)', 'A block of 101 small squares and one single square', 'Five steps: columns, first field, exchange, divide, next stone']),
    'vi': dict(hands='gang', secret=['Phương pháp bí mật,', 'xem phụ lục'], red='viên đá đỏ: x', grey='viên đá xám: y', rs='một bước đỏ (2, 1)', gs='một bước xám (1, 3)', b='b = (7, 11)', right='hàng thứ nhất, bằng gang', upward='hàng thứ hai, bằng gang', field='con số', rail='đường ray', first='như trên giấy', two='b thay cho đỏ', three='b thay cho xám',
               push='đẩy', one='một điểm: (2, 3)', all='hai đường trùng nhau', none='không gặp nhau', rowa='hàng thứ nhất', rowb='hàng thứ hai', cof='phần bù đại số', turn='chuyển vị', adj='đã chuyển vị', slip='mảnh giấy', by='chia cho 7', len='chiều dài',
               rule='Quy tắc Cramer: 101 lần', elim='Phép khử: một lần', steps='670\u00a0000 phép tính',
               road=[('Các cột', 'làm cạnh mảnh đất'), ('Mảnh thứ nhất', 'khác 0 thì đi tiếp'), ('Thay chỗ', 'đặt b vào chỗ một cột'), ('Chia', 'mảnh mới chia mảnh đầu'), ('Viên tiếp theo', 'hoặc dùng phép khử')],
               titles=['Mảnh giấy có hai hàng đá: hai đỏ một xám dài 7 gang, một đỏ ba xám dài 11 gang',
                       'Mặt phẳng có một bước đỏ (2, 1), một bước xám (1, 3) và điểm (7, 11) cần đi tới', 'Ba hình bình hành có các con số 5, 10 và 15',
                       'Cạnh b trượt trên đường thẳng song song với cạnh thứ hai cho đến khi nằm dọc theo cạnh thứ nhất. Diện tích vẫn là 10', 'Ba cặp đường thẳng: cắt nhau tại (2, 3), trùng nhau, song song',
                       'Bảng phần bù đại số được chuyển vị, nhân với (5, 5, 2) rồi chia cho 7. Kết quả là (1, 2, 1)', 'Một khối 101 ô vuông nhỏ và một ô vuông đứng riêng', 'Năm bước: các cột, mảnh thứ nhất, thay chỗ, chia, viên tiếp theo']),
}


def grid(x0, y0, k):
    return lambda x, y: (x0 + k * x, y0 - k * y)


def field(s, at, u, v, cu, cv, opacity=.35):
    s.poly([at(0, 0), at(*u), at(u[0] + v[0], u[1] + v[1]), at(*v)], GRASS, INK, 1.3, opacity)
    s.arrow(*at(0, 0), *at(*u), cu, 4, head=11)
    s.arrow(*at(0, 0), *at(*v), cv, 4, head=11)


def slip(t, num):
    s, k, x0 = Sheet(700, 300), 34, 50
    s.poly([(18, 24), (470, 14), (476, 268), (30, 276)], '#fbf5e4', GREY, 1.5, 1)
    for x, y, rx, ry in ((400, 60, 34, 20), (110, 246, 26, 14)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#e9d58d" opacity=".55"/>')
    for y, (reds, greys), total in ((40, A[0], B[0]), (134, A[1], B[1])):
        x = x0
        for n, length, colour, name in ((reds, 2, RED, 'x'), (greys, 3, STONE, 'y')):
            for _ in range(n):
                s.rect(x, y, length * k, 34, colour, INK, 1.5, 6, .7)
                s.text(x + length * k / 2, y + 23, name, bold=True, size=18)
                x += length * k
        s.size(x0, y + 48, x, y + 48, f"{total} {t['hands']}", 22)
    s.text(380, 232, t['secret'][0], GREY, italic=True, size=15)
    s.text(380, 252, t['secret'][1], GREY, italic=True, size=15)
    s.rect(520, 60, 26, 18, RED, INK, 1.2, 4, .7)
    s.text(556, 75, t['red'], at='start', size=16)
    s.rect(520, 92, 26, 18, STONE, INK, 1.2, 4, .7)
    s.text(556, 107, t['grey'], at='start', size=16)
    s.text(600, 200, '?', RED, bold=True, size=60)
    return s


def steps(t, num):
    s = Sheet(700, 380)
    at = s.plane(70, 345, 27, (0, 9), (0, 12), num=num)
    for (dx, dy), colour in ((A1, RED), (A2, '#7d7d8c')):
        s.arrow(*at(0, 0), *at(dx, dy), colour, 5, head=12)
    s.arrow(*at(0, 0), *at(*B), BLUE, 3, dash='7 5', head=12)
    s.dot(*at(*B), INK, 5)
    s.text(at(*B)[0] + 12, at(*B)[1] + 4, t['b'], BLUE, at='start', bold=True)
    for i, (colour, word) in enumerate(((RED, t['rs']), ('#7d7d8c', t['gs']), (BLUE, 'b'))):
        s.rect(410, 120 + 32 * i, 18, 5, colour)
        s.text(440, 127 + 32 * i, word, at='start', size=17)
    s.text(330, 340, t['right'] + ' →', at='start', size=15, colour=GREY)
    s.text(86, 18, '↑ ' + t['upward'], at='start', size=15, colour=GREY)
    s.text(410, 240, 'x · (2, 1) + y · (1, 3) = (7, 11)', at='start', bold=True, size=17)
    return s


def three(t, num):
    s, k, y = Sheet(700, 310), 16, 250
    dark = '#7d7d8c'
    for x, u, v, cu, cv, word, value in ((50, A1, A2, RED, dark, t['first'], 5), (235, B, A2, BLUE, dark, t['two'], 10), (480, A1, B, RED, BLUE, t['three'], 15)):
        field(s, grid(x, y, k), u, v, cu, cv)
        s.text(x + 60, 276, word, size=16)
        s.text(x + 60, 300, f"{t['field']} {value}", bold=True, size=18)
    for i, (colour, word) in enumerate(((RED, 'a₁'), (dark, 'a₂'), (BLUE, 'b'))):
        s.rect(20, 24 + 26 * i, 16, 5, colour)
        s.text(44, 31 + 26 * i, word, at='start', bold=True)
    return s


def rail(t, num):
    s, k, y = Sheet(700, 310), 16, 262
    for x, back in ((30, 0), (270, 1.5), (510, 3)):
        at, u = grid(x, y, k), (B[0] - back * A2[0], B[1] - back * A2[1])
        s.line(*at(3.4, .2), *at(8.3, 14.9), GREY, 1.6, '7 5')
        field(s, at, u, A2, BLUE, '#7d7d8c')
        s.dot(*at(*u), INK, 5)
        if back == 3:
            s.line(*at(*A1), *at(A1[0] + A2[0], A1[1] + A2[1]), INK, 1.5)
            for i in range(2):
                s.text(*at(2 * i + 1.5, i + 2.05), '5', bold=True, size=16)
        else:
            s.arrow(*at(u[0] - .1 + .9, u[1] - .3), *at(u[0] + .9 - .8, u[1] - 2.7), INK, 2.2, head=9)
        s.text(x + 90, 294, f"{t['field']} 10", bold=True, size=17)
    s.text(30 + 16 * 8.3 + 10, 40, t['rail'], GREY, at='start', size=15)
    s.text(30 + 16 * 7.6 + 8, 122, t['push'], at='start', size=15)
    s.text(612, 236, '2a₁', BLUE, at='start', bold=True, size=16)
    s.text(505, 200, 'a₂', '#7d7d8c', at='end', bold=True, size=16)
    s.text(75, 150, 'b', BLUE, at='end', bold=True, size=18)
    s.text(26, 210, 'a₂', '#7d7d8c', at='end', bold=True, size=16)
    return s


def lines(t, num):
    s, k = Sheet(700, 330), 24
    for x0, second, word in ((40, (1, 3, 11), t['one']), (272, None, t['all']), (504, (4, 2, 15), t['none'])):
        at = s.plane(x0, 272, k, (0, 6), (0, 8), numbers=False, names=('x', 'y'))
        s.line(*at(0, 7), *at(3.5, 0), RED, 7 if second is None else 3)
        if second is None:
            s.line(*at(0, 7), *at(3.5, 0), BLUE, 2.5, '9 7')
        else:
            a, b, c = second
            right = min(6, c / a)
            s.line(*at(0, c / b), *at(right, (c - a * right) / b), BLUE, 3)
        if word == t['one']:
            s.dot(*at(2, 3), INK, 6)
        if second is None:
            for p in ((1, 5), (2, 3), (3, 1)):
                s.dot(*at(*p), INK, 5)
        s.text(x0 + 80, 316, word, bold=True, size=16)
    s.rect(180, 18, 18, 5, RED)
    s.text(206, 25, t['rowa'], at='start', size=15)
    s.rect(390, 18, 18, 5, BLUE)
    s.text(416, 25, t['rowb'], at='start', size=15)
    return s


def table(t, num):
    s, w, h = Sheet(700, 210), 38, 36

    def words(m):
        return [[str(c).replace('-', '−') for c in r] for r in m]
    shades = (BLUE, ORANGE, GRASS)
    c = cofactors(THREE)
    s.matrix(20, 40, words(c), w, h, lambda i, j: (shades[j], .3))
    s.arrow(162, 98, 222, 98, INK, 2.5, head=11)
    s.text(192, 84, t['turn'], size=14)
    s.matrix(242, 40, words(turned(c)), w, h, lambda i, j: (shades[i], .3))
    s.text(388, 104, '×', bold=True, size=20)
    s.matrix(410, 40, [[str(b)] for b in FIVES], w, h, lambda i, j: ('#fbf5e4', 1))
    s.text(474, 104, '=', bold=True, size=20)
    top = tops(THREE, FIVES)
    s.matrix(496, 40, [[str(v)] for v in top], w, h, lambda i, j: (shades[i], .3))
    s.arrow(550, 98, 628, 98, INK, 2.5, head=11)
    s.text(589, 84, t['by'], size=14)
    s.matrix(646, 40, [[str(v // 7)] for v in top], w, h, lambda i, j: (shades[i], .6))
    for x, word in ((81, t['cof']), (303, t['adj']), (429, t['slip'])):
        s.text(x, 192, word, size=15)
    s.text(692, 192, t['len'], at='end', size=15, bold=True)
    return s


def cost(t, num):
    s, k = Sheet(700, 210), 17
    for n in range(101):
        s.rect(30 + (n % 17) * (k + 3), 50 + (n // 17) * (k + 3), k, k, BLUE, r=2, opacity=.7)
    s.rect(480, 50, k, k, ORANGE, r=2)
    s.text(30, 32, t['rule'], at='start', bold=True)
    s.text(480, 32, t['elim'], at='start', bold=True)
    s.text(508, 64, t['steps'], at='start', size=15)
    s.rect(30, 186, 14, 14, BLUE, r=2, opacity=.7)
    s.text(54, 199, t['steps'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (slip, steps, three, rail, lines, table, cost, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
