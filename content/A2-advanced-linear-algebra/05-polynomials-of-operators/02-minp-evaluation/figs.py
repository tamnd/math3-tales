"""The seven pictures of A2 5.2: a recipe with a machine inside."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AB, BA, LESS_ONE, LESS_THREE, PUSH, READINGS, STEP, SWAP, WRONG

TEXT = {
    'en': dict(
        push='push', one='after 1 beat', two='after 2 beats', times='times', total='sum', quiet='silence', hum='hums', oliver='Oliver', card='the card',
        sofar='A² − 4A', line='line of (1, 1)', makes='makes {0} of {1}', first='A − I', second='A − 3I', same='the order does not matter', other='the order matters',
        keep='kept: p(3) = 1', turn='turned around: p(1) = −1', x='dial 1', y='dial 2', xx='x', yy='y', zz='z', floor='floor: silenced by x² + 1', axis='axis: silenced by x − 1',
        road=[('Beats', 'a power of x counts them'), ('3 becomes 3I', 'the push as it is'), ('One machine', 'recipes commute'), ('A room', 'what a recipe silences')],
        titles=['Three columns: the push 1, 0, the reading 2, 1 and the reading 5, 4, multiplied by 3, −4 and 1. The sum is 0, 0',
                'Two sums with matrices. With 3 in each entry the result is 0, 3, 3, 0. With 3 times the identity the result is 0 everywhere',
                'A plane with two arrows from the origin, the push (5, 1) and the push (6, 6) on the line of (1, 1). A dotted line joins their tips',
                'Two rows. A − I and A − 3I give 0 in both orders. AB and BA are two different matrices',
                'A plane with (1, 1), which stays, and (1, −1), which goes to (−1, 1)',
                'A floor with a quarter turn on it and a vertical axis',
                'Four boxes: beats, 3 becomes 3I, one machine, a room']),
    'vi': dict(
        push='cú đẩy', one='sau 1 nhịp', two='sau 2 nhịp', times='nhân', total='tổng', quiet='im lặng', hum='kêu ù ù', oliver='Oliver', card='tấm thẻ',
        sofar='A² − 4A', line='đường thẳng của (1, 1)', makes='biến {1} thành {0}', first='A − I', second='A − 3I', same='thứ tự nào cũng thế', other='đổi thứ tự thì khác',
        keep='giữ nguyên: p(3) = 1', turn='lật ngược: p(1) = −1', x='mặt số 1', y='mặt số 2', xx='x', yy='y', zz='z', floor='sàn: x² + 1 làm im', axis='trục: x − 1 làm im',
        road=[('Nhịp máy', 'mũ của x đếm nhịp'), ('3 thành 3I', 'cú đẩy để nguyên'), ('Cùng một máy', 'đổi chỗ được'), ('Một phòng', 'những gì đã im')],
        titles=['Ba cột: cú đẩy 1, 0, số đọc 2, 1 và số đọc 5, 4, nhân với 3, −4 và 1. Tổng là 0, 0',
                'Hai phép cộng ma trận. Cộng 3 vào từng ô thì được 0, 3, 3, 0. Cộng 3 lần ma trận đơn vị thì ô nào cũng bằng 0',
                'Mặt phẳng có hai mũi tên từ gốc, cú đẩy (5, 1) và cú đẩy (6, 6) trên đường thẳng của (1, 1). Một đường chấm nối hai đầu mũi tên',
                'Hai hàng. A − I và A − 3I theo thứ tự nào cũng cho 0. AB và BA là hai ma trận khác nhau',
                'Mặt phẳng có (1, 1) đứng nguyên và (1, −1) chạy sang (−1, 1)',
                'Mặt sàn có một phần tư vòng quay và một trục thẳng đứng',
                'Bốn ô: nhịp máy, 3 thành 3I, cùng một máy, một phòng']),
}


def plate(s, x, y, rows, num, colour=BLUE, w=52, h=38):
    return s.matrix(x, y, [[num(v) for v in row] for row in rows], w, h, fill=lambda i, j: (colour, .3 if rows[i][j] else .08))


def readings(t, num):
    s = Sheet(700, 250)
    push, one, two = READINGS[(1, 0)]
    for x, v, k, word in ((60, push, 3, t['push']), (235, one, -4, t['one']), (410, two, 1, t['two'])):
        s.text(x + 45, 28, word, size=15)
        s.cell(x, 42, 90, 44, num(v[0]), BLUE, .2)
        s.cell(x, 92, 90, 44, num(v[1]), BLUE, .2)
        s.text(x + 45, 172, f"{t['times']} {num(k)}", ORANGE, size=19, bold=True)
        s.text(x + 45, 210, f'({num(k * v[0])}, {num(k * v[1])})', size=18)
    for x in (192, 367):
        s.text(x, 210, '+', size=20)
    s.text(538, 210, '=', size=20)
    s.rect(566, 185, 104, 38, SAND, ORANGE, 2, 8)
    s.text(618, 210, '(0, 0)', size=18, bold=True)
    s.text(618, 172, t['quiet'], size=15)
    return s


def last_step(t, num):
    s = Sheet(700, 290)
    for y, who, add, out, colour, word in ((50, t['oliver'], [[3, 3], [3, 3]], WRONG, ORANGE, t['hum']), (190, t['card'], [[3, 0], [0, 3]], [[0, 0], [0, 0]], BLUE, t['quiet'])):
        s.text(62, y + 46, who, size=17, bold=True)
        plate(s, 140, y, [[-3, 0], [0, -3]], num, GREY)
        s.text(283, y + 48, '+', size=22)
        plate(s, 315, y, add, num, colour)
        s.text(458, y + 48, '=', size=22)
        plate(s, 490, y, out, num, colour)
        s.text(652, y + 46, word, size=15)
    s.text(196, 32, t['sofar'], size=16)
    s.text(371, 172, '3I', size=16)
    return s


def two_steps(t, num):
    s = Sheet(700, 430)
    p = s.plane(130, 390, 48, xs=(-1, 8), ys=(0, 7), names=(t['x'], t['y']))
    s.line(*p(0, 0), *p(7, 7), GREY, 1.5, '6 5')
    s.text(p(7, 7)[0] + 10, p(7, 7)[1] + 18, t['line'], '#666', at='start', size=15)
    s.arrow(*p(0, 0), *p(*PUSH), BLUE, 3)
    s.text(p(*PUSH)[0] + 10, p(*PUSH)[1] + 20, f'({PUSH[0]}, {PUSH[1]})', BLUE, at='start', size=17, bold=True)
    s.arrow(*p(0, 0), *p(*STEP), ORANGE, 3)
    s.line(*p(5.06, 1.3), *p(5.94, 5.65), GREY, 2, '3 5')
    s.text(p(5.6, 3.4)[0] + 14, p(5.6, 3.4)[1], t['first'] + ': ' + t['makes'].format(f'({STEP[0]}, {STEP[1]})', f'({PUSH[0]}, {PUSH[1]})'), at='start', size=15)
    s.text(p(*STEP)[0] - 14, p(*STEP)[1] - 6, f'({STEP[0]}, {STEP[1]})', ORANGE, at='end', size=17, bold=True)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(0, 5.6)[0] + 14, p(0, 5.6)[1], t['second'] + ': ', at='start', size=15)
    s.text(p(0, 5.6)[0] + 14, p(0, 5.6)[1] + 20, t['makes'].format('(0, 0)', f'({STEP[0]}, {STEP[1]})'), at='start', size=15)
    return s


def orders(t, num):
    s = Sheet(700, 330)
    zero = [[0, 0], [0, 0]]
    for x, a, b, names in ((10, LESS_ONE, LESS_THREE, ('A − I', 'A − 3I')), (365, LESS_THREE, LESS_ONE, ('A − 3I', 'A − I'))):
        plate(s, x + 10, 50, a, num, w=34, h=34)
        plate(s, x + 116, 50, b, num, w=34, h=34)
        s.text(x + 214, 92, '=', size=20)
        plate(s, x + 238, 50, zero, num, w=34, h=34)
        s.text(x + 46, 34, names[0], size=15)
        s.text(x + 152, 34, names[1], size=15)
    s.text(350, 156, t['same'], BLUE, size=16, bold=True)
    s.line(30, 176, 670, 176, PALE, 2)
    for x, name, m in ((170, 'AB', AB), (410, 'BA', BA)):
        s.text(x - 34, 248, name + ' =', size=18, bold=True)
        plate(s, x + 10, 205, m, num, ORANGE, w=48, h=34)
    s.text(350, 312, t['other'], ORANGE, size=16, bold=True)
    return s


def swap(t, num):
    s = Sheet(700, 470)
    p = s.plane(330, 240, 95, xs=(-2, 2), ys=(-2, 2), step=1, names=(t['x'], t['y']))
    s.arrow(*p(0, 0), *p(1, 1), BLUE, 3.5)
    s.text(p(1, 1)[0] + 12, p(1, 1)[1] - 8, t['keep'], BLUE, at='start', size=16, bold=True)
    s.arrow(*p(0, 0), *p(1, -1), GREY, 3)
    image = [sum(a * b for a, b in zip(row, (1, -1), strict=True)) for row in SWAP]
    s.arrow(*p(0, 0), *p(*image), ORANGE, 3.5)
    s.text(p(1, -1)[0] + 12, p(1, -1)[1] + 18, '(1, −1)', '#666', at='start', size=16)
    s.text(p(*image)[0] - 12, p(*image)[1] - 8, t['turn'], ORANGE, at='end', size=16, bold=True)
    return s


def rooms(t, num):
    s, cx, cy = Sheet(700, 330), 300, 225
    s.poly([(70, 290), (420, 290), (545, 165), (195, 165)], BLUE, INK, 1.5, .14)
    s.arrow(cx, cy, cx, 40, ORANGE, 4)
    s.text(cx + 12, 48, t['zz'], at='start', size=16, italic=True)
    s.arrow(cx, cy, cx + 150, cy, BLUE, 3)
    s.arrow(cx, cy, cx + 58, cy - 54, BLUE, 3)
    s.text(cx + 160, cy + 6, t['xx'], at='start', size=16, italic=True)
    s.text(cx + 68, cy - 44, t['yy'], at='start', size=16, italic=True)
    s.path(f'M {cx + 78} {cy - 4} A 80 40 0 0 0 {cx + 40} {cy - 30}', 'none', INK, 2)
    s.poly([(cx + 34, cy - 34), (cx + 47, cy - 33), (cx + 41, cy - 23)], INK)
    s.text(cx + 34, 104, t['axis'], ORANGE, at='start', size=16, bold=True)
    s.text(cx - 60, 276, t['floor'], BLUE, size=16, bold=True)
    s.dot(cx, cy, INK, 4)
    return s


def way(t, num):
    s = Sheet(700, 250)
    s.road(t['road'], each=2, w=235)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((readings, last_step, two_steps, orders, swap, rooms, way)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


if __name__ == '__main__':
    both(draw, TEXT)
