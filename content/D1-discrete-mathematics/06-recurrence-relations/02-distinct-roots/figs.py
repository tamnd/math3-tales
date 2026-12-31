"""The pictures of D1 6.2, drawn from the coloured paths and the two rows of sums.py."""
from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import ONES, TWOS, A, B, C, paths

LONG, WARM = '#a9c6e4', '#f0b98a'
FILL = {'s': SAND, 'b': LONG, 'o': WARM}
TEXT = {
    'en': dict(
        unit='metres', one='metre', divide='divide by', same='the same question each time', twos='powers of 2', ones='powers of −1', total='sum', rule='The rule at place 4:',
        blue='two thirds of the power of 2', plus='one third more', minus='one third less', paths='paths',
        road=[('Two colours', 'a new rule'), ('Nearly double', 'so guess a power'), ('One question', 'two roots: 2 and −1'),
              ('Mix the rows', 'the rule still holds'), ('Hit the beginning', 'two amounts'), ('20 metres', '699 051 paths')],
        titles=['The coloured paths: one of one metre, three of two metres, five of three metres',
                'Three lines, 8 = 4 + 2 times 2, 16 = 8 + 2 times 4, 32 = 16 + 2 times 8, which all lead to 4 = 2 + 2 after dividing',
                'The powers of 2, the powers of minus one and their sum 1, 5, 7, 17, each with the rule at place 4',
                'Bars for one to four metres: a line at two thirds of the power of 2, and one third taken away or added, make 1, 3, 5 and 11',
                'The quotients 1/2, 3/4, 5/8, 11/16 and so on lie by turns below and above two thirds and come closer and closer',
                'Six steps: two colours, nearly double, one question, mixed rows, two amounts, twenty metres']),
    'vi': dict(
        unit='mét', one='mét', divide='chia cho', same='lần nào cũng một câu hỏi', twos='lũy thừa của 2', ones='lũy thừa của −1', total='tổng', rule='Quy tắc ở chỗ thứ 4:',
        blue='hai phần ba của lũy thừa của 2', plus='thêm một phần ba', minus='bớt một phần ba', paths='lối',
        road=[('Hai màu sơn', 'quy tắc mới'), ('Gần gấp đôi', 'nên đoán lũy thừa'), ('Một câu hỏi', 'hai nghiệm: 2 và −1'),
              ('Trộn hai dãy', 'quy tắc vẫn đúng'), ('Sửa phần đầu', 'nhờ hai số phần'), ('Dài 20 mét', '699 051 lối')],
        titles=['Các lối đi có màu: một lối dài một mét, ba lối dài hai mét, năm lối dài ba mét',
                'Ba dòng 8 = 4 + 2 nhân 2, 16 = 8 + 2 nhân 4, 32 = 16 + 2 nhân 8, chia xong đều thành 4 = 2 + 2',
                'Các lũy thừa của 2, các lũy thừa của âm một và tổng 1, 5, 7, 17, mỗi dãy kèm quy tắc ở chỗ thứ 4',
                'Các thanh cho một đến bốn mét: hai phần ba của lũy thừa của 2, bớt hoặc thêm một phần ba, thành 1, 3, 5 và 11',
                'Các thương 1/2, 3/4, 5/8, 11/16, ... lần lượt nằm dưới và trên mức hai phần ba, mỗi lúc một gần hơn',
                'Sáu chặng: hai màu, gần gấp đôi, một câu hỏi, trộn hai dãy, hai số phần, hai mươi mét']),
}


def path(s, x, y, stones, k, h):
    s.line(x - 7, y - 4, x - 7, y + h + 4, INK, 4)
    for c in stones:
        length = 1 if c == 's' else 2
        s.rect(x, y, length * k - 2, h, FILL[c], INK, 1.4, r=4)
        x += length * k


def coloured(t, num):
    s, k, x = Sheet(700, 250), 56, 70
    for n in range(1, 4):
        s.text(x + n * k / 2, 24, f"{n} {t['one'] if n == 1 else t['unit']}", bold=True, size=15)
        for i, w in enumerate(sorted(paths(n), key=lambda w: (-len(w), w))):
            path(s, x, 40 + i * 34, w, k, 24)
        s.text(x + n * k / 2, 232, str(A[n]), size=20, bold=True)
        x += n * k + 110
    return s


def question(t, num):
    s = Sheet(700, 226)
    for i in range(3):
        a, b, c = TWOS[i + 3], TWOS[i + 2], TWOS[i + 1]
        x = 20 + i * 230
        s.rect(x, 18, 200, 46, '#eef4fa', INK, 1.5, r=8)
        s.text(x + 100, 48, f'{a} = {b} + 2 · {c}', size=18)
        s.arrow(x + 100, 68, x + 100, 126, GREY)
        s.text(x + 110, 102, f"{t['divide']} {c}", at='start', size=15)
        s.rect(x, 132, 200, 46, SAND, ORANGE, 2.5, r=8)
        s.text(x + 100, 162, f'{a // c} = {b // c} + 2', size=20, bold=True)
    s.text(350, 210, t['same'])
    return s


def adding(t, num):
    s = Sheet(700, 246)
    rows = [(t['twos'], TWOS[1:5], '#dce9f5'), (t['ones'], ONES[1:5], '#f7e3d2'), (t['total'], [a + b for a, b in zip(TWOS[1:5], ONES[1:5], strict=True)], SAND)]
    s.text(570, 26, t['rule'], bold=True, size=15)
    for i, (name, row, fill) in enumerate(rows):
        y = 42 + i * 58 + (14 if i == 2 else 0)
        s.text(166, y + 27, name, at='end')
        for j, v in enumerate(row):
            s.rect(180 + j * 70, y, 62, 42, fill, INK, 1.5, r=6)
            s.text(211 + j * 70, y + 27, num(v), size=18, bold=i == 2)
        s.text(570, y + 27, f'{num(row[3])} = {num(row[2])} + 2 · {num(row[1])}', size=18, bold=i == 2)
    s.line(60, 156, 660, 156, INK, 2)
    s.text(40, 98, '+', size=22, bold=True)
    return s


def mixture(t, num):
    s, k, floor = Sheet(700, 292), 17, 220
    s.line(30, floor, 430, floor, INK, 2)
    for n in range(1, 5):
        x, blue = 50 + (n - 1) * 100, float(B * TWOS[n]) * k
        third = float(C) * k
        if n % 2:
            s.rect(x, floor - blue + third, 60, blue - third, LONG, INK, 1.5)
            s.rect(x, floor - blue, 60, third, 'none', ORANGE, 2)
        else:
            s.rect(x, floor - blue, 60, blue, LONG, INK, 1.5)
            s.rect(x, floor - blue - third, 60, third, WARM, ORANGE, 2)
        s.line(x - 8, floor - blue, x + 68, floor - blue, INK, 4)
        s.text(x + 30, floor - blue - (12 if n % 2 else third + 8), str(A[n]), size=19, bold=True)
        s.text(x + 30, floor + 24, f"{n} {t['one'] if n == 1 else t['unit']}", size=15)
        s.text(x + 30, floor + 50, f'{(B * TWOS[n]).numerator}/3 {"−" if n % 2 else "+"} 1/3', size=16)
    for y, fill, edge, word in ((50, None, INK, t['blue']), (92, WARM, ORANGE, t['plus']), (134, 'none', ORANGE, t['minus'])):
        if fill is None:
            s.line(442, y - 5, 474, y - 5, INK, 4)
        else:
            s.rect(446, y - 13, 26, 16, fill, edge, 2)
        s.text(480, y, word, at='start', size=15)
    return s


def wobble(t, num):
    s, high = Sheet(700, 270), 460
    base = 214 + high * .4
    level = base - high * 2 / 3
    s.line(70, 214, 660, 214, INK, 2)
    s.line(70, 214, 70, 30, INK, 2)
    s.line(70, level, 660, level, GREY, 2, '7 5')
    s.text(60, level + 6, '2/3', at='end')
    s.text(60, 219, num(.4), at='end', size=15)
    points = [(20 + n * 78, base - high * A[n] / TWOS[n]) for n in range(1, 9)]
    s.curve(points, '#7fa8cc', 2)
    for n, (x, y) in enumerate(points, 1):
        s.dot(x, y, ORANGE, 6)
        s.text(x, y + (24 if n % 2 else -14), f'{A[n]}/{TWOS[n]}', size=15)
        s.text(x, 236, str(n), size=15)
    s.text(660, 260, t['unit'], at='end', size=15)
    return s


def the_road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((coloured, question, adding, mixture, wobble, the_road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
