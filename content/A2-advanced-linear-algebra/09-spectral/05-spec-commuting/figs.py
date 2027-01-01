"""The six pictures of A2 9.5. The numbers on the rods, the crossings and the ring come from sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import RODS, WAVES, A, B, C, D, lines, number, run

TEXT = {
    'en': dict(
        rod='rod along', end='end of the rod', one='B first, then D', two='D first, then B', stay='D: stays', room='room of E for the number 3', third='third rod', swap='F exchanges the grey pair', bad='good for E only', more='more pairs for E only', good='good for E and F',
        c='c', value='number on the rod', stool='at each step to the next stool: times',
        road=[('Common rods', 'one number each'), ('Free order', '3 · 8 = 8 · 3'), ('Rooms are kept', 'E(Fv) = 3 Fv'), ('Look inside', 'fewer dials each time'), ('Common rods again', 'in each room'), ('One mixture', 'shows them at once')],
        titles=['Two rods at a right angle. On the first one the marks B at 1, A at 3 and C at 8, on the second one B at −1, A at 1 and C at 2',
                'Two paths from (1, 0). The first goes over (0, 1) to (0, 3), the second stays and then goes to (0, 1)',
                'A disc with several pairs of rods at right angles. Only the pair on the two diagonals is blue',
                'Three straight lines over the values of c. Two of them meet at 0, at one third and at one half',
                'Four rings with four stools and the numbers 1, 1, 1, 1; 1, −1, 1, −1; 1, i, −1, −i; 1, −i, −1, i',
                'Six steps from common rods to free order and back']),
    'vi': dict(
        rod='thanh dọc theo', end='đầu thanh', one='B trước, D sau', two='D trước, B sau', stay='D: ở yên', room='phòng của E dành cho số 3', third='thanh thứ ba', swap='F đổi chỗ cặp màu xám đậm', bad='chỉ hợp với E', more='cặp khác, chỉ hợp với E', good='hợp với E và F',
        c='c', value='số trên thanh', stool='sang mỗi ghế kế tiếp: nhân với',
        road=[('Thanh chung', 'mỗi máy một con số'), ('Giao hoán', '3 · 8 = 8 · 3'), ('Phòng giữ nguyên', 'E(Fv) = 3 Fv'), ('Nhìn vào trong', 'mỗi lần ít mặt số hơn'), ('Lại có thanh chung', 'trong từng phòng'), ('Một máy trộn', 'cho thấy ngay các thanh')],
        titles=['Hai thanh vuông góc. Trên thanh thứ nhất có dấu B ở 1, A ở 3, C ở 8, trên thanh thứ hai có B ở −1, A ở 1, C ở 2',
                'Hai lối đi từ (1, 0). Lối thứ nhất qua (0, 1) đến (0, 3), lối thứ hai ở yên rồi đến (0, 1)',
                'Một đĩa tròn có nhiều cặp thanh vuông góc. Chỉ cặp nằm trên hai đường chéo có màu xanh',
                'Ba đường thẳng theo giá trị của c. Có hai đường gặp nhau tại 0, tại một phần ba và tại một phần hai',
                'Bốn vòng, mỗi vòng bốn ghế, với các số 1, 1, 1, 1; 1, −1, 1, −1; 1, i, −1, −i; 1, −i, −1, i',
                'Sáu bước từ thanh chung đến giao hoán rồi quay lại']),
}


def cross(t, num):
    s = Sheet(700, 330)
    x, y, u = 250, 232, 25
    for rod, a, b, colour in ((RODS[0], -.7, 8.8, BLUE), (RODS[1], -2.2, 3.4, ORANGE)):
        s.line(x + u * a * rod[0], y - u * a * rod[1], x + u * b * rod[0], y - u * b * rod[1], PALE, 9)
        s.arrow(x, y, x + u * rod[0], y - u * rod[1], colour, 4, head=9)
        for name, m in (('A', A), ('B', B), ('C', C)):
            n = int(number(m, rod))
            px, py = x + u * n * rod[0], y - u * n * rod[1]
            s.dot(px, py, colour, 5)
            right = rod[1] > 0
            s.text(px + (14 if right else -14), py + (16 if n > 0 else 5), f'{name}: {num(n)}', at='start' if right else 'end', size=15, bold=True)
    s.text(x + u * 5.6 - 20, y - u * 5.6, t['rod'] + ' (1, 1)', BLUE, 'end', 15)
    s.text(x + u * 3.4 + 12, y + u * 3.4 - 6, t['rod'] + ' (1, −1)', ORANGE, 'start', 15)
    s.dot(x, y, INK, 5)
    return s


def orders(t, num):
    s = Sheet(700, 330)
    for x0, word in ((110, t['one']), (450, t['two'])):
        p = s.plane(x0, 260, 72, (0, 2), (0, 3), num=num)
        s.text(x0 + 72, 316, word, size=15, bold=True)
        s.dot(*p(1, 0), INK, 6)
        a, b = p(1, 0), p(*run(B, (1, 0)))
        s.arrow(a[0] - 7, a[1] - 7, b[0] + 7, b[1] + 7, BLUE, 3.5)
        s.text((a[0] + b[0]) / 2 + 14, (a[1] + b[1]) / 2 - 4, 'B', BLUE, 'start', 16, True)
        if x0 < 200:
            end = p(*run(D, run(B, (1, 0))))
            s.dot(*b, INK, 4)
            s.arrow(b[0], b[1] - 6, end[0], end[1] + 7, ORANGE, 3.5)
            s.text(b[0] + 12, (b[1] + end[1]) / 2, 'D', ORANGE, 'start', 16, True)
        else:
            end = b
            s.ring(*a, 13, 13, ORANGE, 3, '')
            s.text(a[0] + 22, a[1] - 12, t['stay'], ORANGE, 'start', 15)
        s.dot(*end, INK, 7)
        s.text(end[0] + 14, end[1] - 6, '(' + ', '.join(num(k) for k in (run(D, run(B, (1, 0))) if x0 < 200 else run(B, run(D, (1, 0))))) + ')', at='start', size=15, bold=True)
    return s


def room(t, num):
    s = Sheet(700, 330)
    x, y, r = 220, 165, 145
    s.ring(x, y, r, r, INK, 1.5, '')
    for degree, colour, width in ((0, GREY, 4), (20, PALE, 4), (70, PALE, 4), (45, BLUE, 6)):
        for k in (0, 1) if degree != 45 else (0, -1):
            a = (degree + 90 * k) * pi / 180
            if degree in (20, 70) and k == 1 and degree == 70:
                a = (70 - 90) * pi / 180
            q = x + 110 * cos(a), y - 110 * sin(a)
            s.arrow(x, y, *q, colour, width, head=12)
    s.arc(x, y, 122, 6, 84, ORANGE, 2.5)
    s.arrow(x + 122 * cos(1.45), y - 122 * sin(1.45), x + 4, y - 122, ORANGE, 2.5, head=10)
    s.arrow(x + 122 * sin(1.45), y - 122 * cos(1.45), x + 122, y - 4, ORANGE, 2.5, head=10)
    s.dot(x, y, INK, 8)
    s.text(400, 50, t['room'], at='start', size=15, bold=True)
    for k, (colour, width, word) in enumerate(((GREY, 4, t['bad']), (PALE, 4, t['more']), (BLUE, 6, t['good']), (ORANGE, 2.5, t['swap']))):
        s.line(400, 90 + 36 * k, 440, 90 + 36 * k, colour, width)
        s.text(454, 95 + 36 * k, word, at='start', size=15)
    s.dot(420, 234, INK, 8)
    s.text(454, 239, t['third'], at='start', size=15)
    return s


def mixtures(t, num):
    s = Sheet(700, 370)
    x0, y0, u, v = 90, 316, 420, 40

    def p(c, n):
        return x0 + u * c, y0 - v * n
    for n in range(1, 8):
        s.line(x0, p(0, n)[1], x0 + u * 1.2, p(0, n)[1], PALE, 1)
        s.text(x0 - 12, p(0, n)[1] + 5, num(n), GREY, 'end', 14)
    s.arrow(x0, y0, x0 + u * 1.2 + 16, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, 18, GREY, 1.5, head=8)
    s.text(x0 + 12, 24, t['value'], at='start', size=15)
    s.text(x0 + u * 1.2 + 24, y0 + 5, t['c'], at='start', size=15, italic=True)
    for k, (colour, dash) in enumerate(((BLUE, ''), (ORANGE, ''), (INK, '9 6'))):
        a, b = lines(0)[k], lines(1)[k]
        end = 1.15
        s.line(*p(0, a), *p(end, a + end * (b - a)), colour, 3.2, dash)
        s.text(p(end, 0)[0] + 10, p(0, a + end * (b - a))[1] + 5, ('3 + c', '3 − c', '1 + 5c')[k], colour, 'start', 15, True)
    for c, word in ((0, '0'), (1 / 3, '1/3'), (1 / 2, '1/2'), (1, '1')):
        s.text(p(c, 0)[0], y0 + 24, word, size=14, bold=c < 1)
        if c < 1:
            n = sorted(lines(c))
            meet = n[1] if abs(n[1] - n[0]) > 1e-9 else n[0]
            s.line(*p(c, 0), *p(c, meet), GREY, 1.5, '4 4')
            s.ring(*p(c, meet), 10, 10, INK, 2.5, '')
    return s


def stools(t, num):
    s = Sheet(700, 226)
    for n, (wave, z) in enumerate(zip(WAVES, ('1', '−1', 'i', '−i'), strict=True)):
        x, y, r = 92 + 172 * n, 92, 52
        s.ring(x, y, r, r, GREY, 1.5)
        for k, value in enumerate(wave):
            a = pi / 2 - k * pi / 2
            px, py = x + r * cos(a), y - r * sin(a)
            word = {1: '1', -1: '−1', 1j: 'i', -1j: '−i'}[value]
            s.dot(px, py, INK, 19)
            s.dot(px, py, SAND if value == 1 else '#f3c9a0' if value == -1 else '#bcd3ee', 17.5)
            s.text(px, py + 6, word, size=16, bold=True)
        s.text(x, y + 6, f'z = {z}', size=15)
    s.text(350, 206, t['stool'] + ' z', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (cross, orders, room, mixtures, stools, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
