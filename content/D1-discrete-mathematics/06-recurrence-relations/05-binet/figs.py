"""The pictures of D1 6.5, drawn from the two roots and the Fibonacci numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import PHI, PSI, ROOT, F, P

WARM, LONG = '#f0b98a', '#a9c6e4'
UP = '¹²³⁴⁵⁶'
TEXT = {
    'en': dict(
        phi='a stone of φ metres', one='a stone of 1 metre', rest='what is left', same='the same in both',
        joint='with a joint in the middle', across='with a long stone across the middle', any5='any 5 metres', any4='any 4 metres', ways='paths',
        road=[('An order for x metres', 'x is not whole'), ('Exchange the square', 'φ² = φ + 1'), ('Two equal tables', 'for φ and for ψ'),
              ('Subtract', 'only √5 is left'), ('The nearest number', 'the small root is small'), ('Cut in the middle', '100 metres')],
        titles=['The curve of x squared and the line of x plus 1 cross at about minus 0.618 and 1.618',
                'Bars for phi to phi to the sixth: 1 and 0, 1 and 1, 2 and 1, 3 and 2, 5 and 3, 8 and 5 stones of the two kinds',
                'Phi to the fifth is 5 phi and 3, psi to the fifth is 5 psi and 3. The difference is 5 times the root of 5',
                'The distances minus 0.276, 0.171, minus 0.106, 0.065, minus 0.040, 0.025, inside the band from minus a half to a half',
                'Two paths of ten metres: 5 metres and 5 metres with a joint, or 4 metres, a long stone and 4 metres',
                'Six steps: an order for x metres, the exchanged square, two tables, subtraction, the nearest number, the cut in the middle']),
    'vi': dict(
        phi='viên dài φ mét', one='viên dài 1 mét', rest='phần còn lại', same='giống nhau ở hai dòng',
        joint='có mạch ở giữa', across='có viên dài nằm vắt qua giữa', any5='5 mét tùy ý', any4='4 mét tùy ý', ways='lối',
        road=[('Đơn đặt x mét', 'x không nguyên'), ('Đổi bình phương', 'φ² = φ + 1'), ('Hai bảng giống nhau', 'cho φ và cho ψ'),
              ('Đem trừ', 'chỉ còn lại √5'), ('Số nguyên gần nhất', 'nghiệm kia rất nhỏ'), ('Cắt ở giữa', 'dài 100 mét')],
        titles=['Đường cong x bình và đường thẳng x cộng 1 cắt nhau ở khoảng âm 0,618 và 1,618',
                'Các thanh từ phi đến phi mũ 6: 1 và 0, 1 và 1, 2 và 1, 3 và 2, 5 và 3, 8 và 5 viên của hai loại',
                'Phi mũ 5 bằng 5 phi và 3, psi mũ 5 bằng 5 psi và 3. Hiệu bằng 5 lần căn bậc hai của 5',
                'Các độ lệch âm 0,276, 0,171, âm 0,106, 0,065, âm 0,040, 0,025, nằm trong dải từ âm nửa đến nửa đơn vị',
                'Hai lối đi mười mét: 5 mét và 5 mét có mạch ở giữa, hoặc 4 mét, một viên dài và 4 mét',
                'Sáu chặng: đơn đặt x mét, đổi bình phương, hai bảng, phép trừ, số nguyên gần nhất, cắt ở giữa']),
}


def crossing(t, num):
    s, u = Sheet(700, 300), 54

    def at(x, y):
        return 300 + x * 1.6 * u, 250 - y * u * .92

    s.line(*at(-1.9, 0), *at(2.6, 0), INK, 2)
    for x in range(-1, 3):
        s.line(*at(x, 0), at(x, 0)[0], at(x, 0)[1] + 7, INK, 2)
        s.text(at(x, 0)[0], at(x, 0)[1] + 28, num(x))
    s.curve([at(-1.75 + i * .065, (-1.75 + i * .065)**2) for i in range(60)], BLUE, 3)
    s.line(*at(-1.3, -.3), *at(2.5, 3.5), INK, 2.5)
    for r in (float(PSI), float(PHI)):
        x, y = at(r, r + 1)
        s.line(x, y, x, 250, ORANGE, 2, '5 4')
        s.dot(x, y, ORANGE, 7)
    s.text(at(-1.15, 0)[0], at(0, .75)[1], 'ψ ≈ ' + num(-.618, 3), bold=True, at='end')
    s.text(at(float(PHI), 0)[0] - 18, at(0, 2.7)[1] - 4, 'φ ≈ ' + num(1.618, 3), bold=True, at='end')
    s.text(at(2.5, 3.5)[0] + 8, at(0, 3.35)[1], 'x + 1', at='start')
    s.text(at(-1.75, 0)[0] + 16, at(0, 3.0)[1], 'x²', at='start', colour=BLUE)
    return s


def powers(t, num):
    s, k, x0 = Sheet(700, 306), 34, 66
    for i, n in enumerate(range(1, 7)):
        y, x = 12 + i * 42, x0
        s.text(x0 - 12, y + 24, 'φ' + UP[n - 1], at='end', size=19, bold=True)
        for count, length, fill, word in ((F[n], float(PHI), WARM, 'φ'), (F[n - 1], 1, SAND, '1')):
            for _ in range(count):
                s.rect(x, y, length * k - 2, 34, fill, INK, 1.4, r=4)
                s.text(x + length * k / 2 - 1, y + 23, word, size=16)
                x += length * k
    for x, fill, word in ((120, WARM, t['phi']), (390, SAND, t['one'])):
        s.rect(x, 272, 24, 18, fill, INK, 1.3)
        s.text(x + 34, 287, word, at='start')
    return s


def subtract(t, num):
    s, k = Sheet(700, 266), 48
    for y, name, fill in ((40, 'φ', WARM), (102, 'ψ', LONG)):
        s.text(94, y + 27, f'{name}⁵ =', at='end', size=20, bold=True)
        for i in range(5):
            s.rect(110 + i * k, y, k - 4, 40, fill, INK, 1.4, r=4)
            s.text(110 + i * k + k / 2 - 2, y + 27, name, size=18)
        s.text(110 + 5 * k + 12, y + 28, '+', size=20)
        for i in range(3):
            s.rect(110 + 5 * k + 30 + i * k, y, k - 4, 40, SAND, INK, 1.4, r=4)
            s.text(110 + 5 * k + 30 + i * k + k / 2 - 2, y + 27, '1', size=18)
    s.rect(372, 30, 156, 122, 'none', GREY, 2, r=8)
    s.text(450, 22, t['same'], size=15)
    s.text(28, 100, '−', size=26, bold=True)
    s.line(30, 166, 560, 166, INK, 2)
    for i in range(5):
        s.rect(110 + i * k, 180, k - 4, 40, '#f7d9bf', ORANGE, 2.5, r=4)
        s.text(110 + i * k + k / 2 - 2, 207, '√5', size=18, bold=True)
    s.text(110 + 5 * k + 14, 207, t['rest'], at='start')
    s.text(110 + 2.5 * k, 248, 'φ − ψ = √5')
    return s


def distance(t, num):
    s, k, zero = Sheet(700, 268), 190, 124
    s.rect(80, zero - k / 2, 590, k, '#eef4fa', None)
    for v in (-.5, 0, .5):
        s.line(80, zero - v * k, 670, zero - v * k, INK if v == 0 else BLUE, 2, '' if v == 0 else '7 5')
        s.text(70, zero - v * k + 6, num(v, 1) if v else '0', at='end')
    for n in range(1, 9):
        x, v = 50 + n * 76, float(PHI**n / ROOT) - F[n]
        s.line(x, zero, x, zero - v * k, ORANGE, 4)
        s.dot(x, zero - v * k, ORANGE, 6)
        if n < 7:
            s.text(x, zero - v * k + (24 if v < 0 else -12), num(v, 3), size=15)
        s.text(x, 246, f'n = {n}', size=15)
    return s


def middle(t, num):
    s, k, x = Sheet(700, 300), 50, 100
    for y, parts, word, ways in ((44, ((0, 5, t['any5']), (5, 5, t['any5'])), t['joint'], f'{P[5]} · {P[5]} = {P[5]**2}'),
                                 (176, ((0, 4, t['any4']), (4, 2, ''), (6, 4, t['any4'])), t['across'], f'{P[4]} · {P[4]} = {P[4]**2}')):
        s.text(x + 5 * k, y - 16, word, bold=True)
        s.line(x - 7, y - 4, x - 7, y + 46, INK, 4)
        for a, n, label in parts:
            s.rect(x + a * k, y, n * k - 2, 42, LONG if n == 2 else SAND, ORANGE if n == 2 else INK, 3 if n == 2 else 1.4, r=4)
            s.text(x + (a + n / 2) * k, y + 27, label)
        s.text(x + 5 * k, y + 76, f"{ways} {t['ways']}")
    s.line(x + 5 * k - 1, 36, x + 5 * k - 1, 94, ORANGE, 5)
    s.line(x + 5 * k - 1, 168, x + 5 * k - 1, 226, ORANGE, 2, '5 4')
    return s


def the_road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((crossing, powers, subtract, distance, middle, the_road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
