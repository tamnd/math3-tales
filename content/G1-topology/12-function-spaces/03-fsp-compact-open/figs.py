"""The eight pictures of G1 12.3: the endless road, the three inspectors, the gate over K and the library with three machines."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import MAPS, pieces, warm

TEXT = {
    'en': dict(
        mile='mile', bad='map 60: wrong by 1 degree', deg='error in degrees', one='1 degree', stretch='stretch K', map='map', k='K', u='U',
        who=['first inspector', 'second inspector', 'third inspector'], sees=['single inputs', 'one compact stretch', 'the whole road'],
        ok='passes', no='does not pass', base='1/x', moved='1/x − 1/5', room='room 1/10', temp='degrees', win='one degree', open='open set',
        machines=['A: a, a', 'I: a, b', 'B: b, b'], sets=['{A}', '{A, I}', '{A, I, B}'],
        road=[('The bad mile', 'it runs away'), ('A stretch', 'good maps for each'), ('Three inspectors', 'point, stretch, all'),
              ('Gate', 'K below, U at the side'), ('Compact', 'some room is left'), ('Two views', 'the same open sets')],
        titles=['Oliver on a bicycle on a long straight road with milestones 30, 40, 50 and 60; at mile 60 a red flag', 'Four straight lines from 0 that reach one degree at mile 10, 20, 50 and 100, and a grey stretch from 0 to 10',
                'Three roads: with marked points, with a marked stretch, and marked as a whole', 'A rectangular opening over a stretch K; a blue curve goes through it, an orange curve bulges out above',
                'The curve 1/x above the axis and the same curve lowered by one fifth, which crosses the axis at 5', 'A temperature curve over ten miles that runs through six windows, each one degree high',
                'Three frames inside each other with the machines A, I and B', 'Six steps: the bad mile, a stretch, three inspectors, gate, compact, two views']),
    'vi': dict(
        mile='dặm', bad='bản đồ 60: sai 1 độ', deg='sai số tính bằng độ', one='1 độ', stretch='đoạn K', map='bản đồ', k='K', u='U',
        who=['viên thanh tra thứ nhất', 'viên thanh tra thứ hai', 'viên thanh tra thứ ba'], sees=['từng số riêng lẻ', 'một đoạn compact', 'cả con đường'],
        ok='chui lọt', no='không lọt', base='1/x', moved='1/x − 1/5', room='khoảng hở 1/10', temp='nhiệt độ', win='một độ', open='tập mở',
        machines=['A: a, a', 'I: a, b', 'B: b, b'], sets=['{A}', '{A, I}', '{A, I, B}'],
        road=[('Chỗ sai', 'nó cứ chạy xa'), ('Một đoạn', 'đoạn nào cũng ổn'), ('Ba viên thanh tra', 'từng số, từng đoạn, tất cả'),
              ('Cánh cổng', 'K ở dưới, U ở bên'), ('Compact', 'luôn còn khoảng hở'), ('Hai cách nhìn', 'cùng những tập mở')],
        titles=['Oliver đạp xe trên con đường thẳng dài có các cột mốc 30, 40, 50 và 60; ở dặm 60 là lá cờ đỏ', 'Bốn đường thẳng đi từ 0 và chạm mức một độ ở các dặm 10, 20, 50 và 100, cùng một đoạn màu xám từ 0 đến 10',
                'Ba con đường: đánh dấu vài điểm, đánh dấu một đoạn, và đánh dấu toàn bộ', 'Một lòng cổng hình chữ nhật trên đoạn K; đường cong xanh chui qua, đường cong cam phình ra phía trên',
                'Đường cong 1/x ở trên trục và chính nó hạ xuống một phần năm, cắt trục ở 5', 'Đường nhiệt độ dọc mười dặm chạy qua sáu ô cửa, mỗi ô cao một độ',
                'Ba khung lồng nhau với các máy A, I và B', 'Sáu bước: chỗ sai, một đoạn, ba thanh tra, cánh cổng, compact, hai cách nhìn']),
}


def one(t, num):
    s = Sheet(700, 280)
    s.path('M0 214C160 204 300 212 420 206S640 200 700 204V280H0z', '#cfe0b6')
    s.poly([(0, 236), (700, 214), (700, 222), (0, 258)], '#d9c39a', '#a58a5a', 1.5)
    for x, n in ((40, 30), (256, 40), (425, 50), (566, 60)):
        y, k = 236 - x * .031, 1 - x / 1100
        s.rect(x - 9 * k, y - 34 * k, 18 * k, 34 * k, '#fff', INK, 1.5, r=4)
        s.text(x, y - 42 * k, n, size=15, bold=True)
    s.add(kit.person(('oliver', dict(h=112)), 148, 214, 1, 1, 0))
    for x in (108, 190):
        s.ring(x, 224, 25, colour=INK, width=3.5, dash='')
        s.ring(x, 224, 3, colour=INK, width=3, dash='')
    s.path('M108 224L132 184H176L148 224zM176 184L190 224M176 184L172 168L188 164M132 184L128 176', 'none', '#b5472f', 4)
    s.line(116, 175, 140, 175, INK, 6)
    s.line(596, 217, 596, 128, INK, 3)
    s.poly([(598, 128), (634, 140), (598, 152)], '#c0392b')
    s.text(690, 112, t['bad'], at='end')
    s.text(40, 172, t['mile'], size=15)
    return s


def two(t, num):
    s = Sheet(700, 340)
    x, y = lambda m: 80 + 5.4 * m, lambda d: 280 - 190 * d
    s.rect(x(0), 40, 54, 240, GREY, opacity=.2)
    s.text(x(5), 30, t['stretch'])
    s.arrow(80, 280, 655, 280, GREY, 1.5, head=8)
    s.arrow(80, 280, 80, 40, GREY, 1.5, head=8)
    s.line(80, y(1), 640, y(1), INK, 1.5, '6 5')
    s.text(72, y(1) + 5, '1', at='end')
    s.text(68, 285, '0', at='end')
    for n in MAPS:
        top = min(1.22 * n, 100)
        s.line(80, 280, x(top), y(top / n), BLUE, 2.5)
        s.dot(x(n), y(1), ORANGE, 6)
        s.line(x(n), y(1), x(n), 280, GREY, 1.2, '3 5')
        s.text(x(n), 302, n)
        s.text(x(n) + 12, y(1) + 24, f"{t['map']} {n}" if n == 50 else n, at='start', size=15, colour=BLUE, bold=True)
    s.text(360, 328, t['mile'])
    s.text(655, 30, t['deg'], at='end')
    return s


def three(t, num):
    s = Sheet(700, 250)
    for i, (who, sees) in enumerate(zip(t['who'], t['sees'], strict=True)):
        y = 50 + i * 78
        s.text(20, y, who, at='start', bold=True)
        s.text(20, y + 22, sees, at='start', size=15)
        s.arrow(240, y, 680, y, GREY, 2, head=10)
        s.line(240, y - 9, 240, y + 9, GREY, 2)
        if i == 0:
            for x in (282, 390, 455, 590):
                s.dot(x, y, ORANGE, 8)
        elif i == 1:
            s.line(330, y, 520, y, ORANGE, 12)
            for x in (330, 520):
                s.line(x, y - 14, x, y + 14, ORANGE, 5)
        else:
            s.line(242, y, 664, y, ORANGE, 12)
            s.line(240, y - 14, 240, y + 14, ORANGE, 5)
    return s


def four(t, num):
    from math import exp, sin
    s = Sheet(700, 350)
    a, b, top, low = 240, 500, 110, 220
    s.arrow(70, 300, 670, 300, GREY, 1.5, head=8)
    s.arrow(70, 300, 70, 30, GREY, 1.5, head=8)
    s.rect(a, top, b - a, low - top, BLUE, opacity=.12)
    for y in (top, low):
        s.line(70, y, b, y, GREY, 1.5, '6 5')
    for x in (a, b):
        s.line(x, top, x, 300, GREY, 1.2, '3 5')
    s.rect(a, 48, b - a, top - 48, '#c9a26b', '#8a5a2b', 1.5)
    s.rect(a, low, b - a, 64, '#c9a26b', '#8a5a2b', 1.5)
    s.line(a, 300, b, 300, INK, 7)
    s.line(70, top + 6, 70, low - 6, INK, 7)
    for y in (top, low):
        s.dot(70, y, '#fff', 6)
        s.ring(70, y, 6, colour=INK, width=2, dash='')
    s.text((a + b) / 2, 328, t['k'], italic=True, bold=True, size=18)
    s.text(48, (top + low) / 2 + 6, t['u'], italic=True, bold=True, size=18)
    s.curve([(x, 178 + 26 * sin(x / 48) - .02 * x) for x in range(90, 651, 5)], BLUE, 3.5)
    s.curve([(x, 206 - .02 * x - 118 * exp(-((x - 380) / 44) ** 2)) for x in range(90, 651, 5)], ORANGE, 3.5)
    s.text(660, 146, t['ok'], at='end', colour=BLUE, bold=True)
    s.text(660, 216, t['no'], at='end', colour=ORANGE, bold=True)
    return s


def five(t, num):
    s = Sheet(700, 330)
    x, y = lambda m: 60 + 48 * m, lambda v: 240 - 190 * v
    s.arrow(60, 240, 670, 240, GREY, 1.5, head=8)
    s.arrow(60, 310, 60, 30, GREY, 1.5, head=8)
    s.curve([(x(1 + i / 40), y(1 / (1 + i / 40))) for i in range(441)], BLUE, 3)
    s.curve([(x(1 + i / 40), y(1 / (1 + i / 40) - .2)) for i in range(441)], ORANGE, 3)
    for m in (1, 5, 10):
        s.line(x(m), 236, x(m), 244, INK, 2)
        s.text(x(m) + (10 if m == 5 else 0), {1: 262, 5: 230, 10: 272}[m], m, size=15)
    s.dot(x(5), 240, ORANGE, 6)
    s.text(50, y(1) + 5, '1', at='end', size=15)
    s.line(56, y(1), 64, y(1), INK, 2)
    s.text(50, 246, '0', at='end', size=15)
    s.text(x(2) + 14, y(.5) - 8, t['base'], at='start', colour=BLUE, bold=True)
    s.text(x(7.4), 298, t['moved'], at='start', colour=ORANGE, bold=True)
    s.rect(x(1), y(.1), x(10) - x(1), 240 - y(.1), GREY, opacity=.3)  # the room that is there up to mile 10
    s.line(x(10), y(.1), x(10), 240, INK, 3)
    s.text(x(10), y(.1) - 14, t['room'])
    s.text(672, 230, t['mile'], at='end', size=15)
    return s


def six(t, num):
    s = Sheet(700, 340)
    x, y = lambda m: 80 + 56 * m, lambda v: 300 - 68 * v
    cuts, windows = pieces()
    for i, (a, b, (low, high)) in enumerate(zip(cuts, cuts[1:], windows, strict=False)):
        s.rect(x(a), y(high), x(b) - x(a), y(low) - y(high), (BLUE, ORANGE)[i % 2], (BLUE, ORANGE)[i % 2], 1.5, opacity=.18)
        s.line(x(a), y(high), x(b), y(high), (BLUE, ORANGE)[i % 2], 1.5, '5 4')
        s.line(x(a), y(low), x(b), y(low), (BLUE, ORANGE)[i % 2], 1.5, '5 4')
    s.curve([(x(i / 20), y(warm(i / 20))) for i in range(201)], INK, 3)
    s.arrow(80, 300, 672, 300, GREY, 1.5, head=8)
    s.arrow(80, 300, 80, 36, GREY, 1.5, head=8)
    for m in (0, 2, 4, 6, 8, 10):
        s.text(x(m), 320, m, size=14)
    for v in (0, 1, 2, 3):
        s.text(70, y(v) + 5, 10 + v, at='end', size=14)
        s.line(76, y(v), 84, y(v), INK, 1.5)
    low, high = windows[-1]
    s.size(x(10) + 14, y(high), x(10) + 14, y(low), '')
    s.text(x(10) + 20, y(high) - 12, t['win'], at='end')
    s.text(90, 36, t['temp'], at='start', size=15)
    s.text(690, 322, t['mile'], at='end', size=15)
    return s


def seven(t, num):
    s = Sheet(700, 290)
    for i, w in reversed(list(enumerate((190, 390, 590)))):
        s.rect(60 - i * 14, 62 - i * 20, w + i * 14, 146 + i * 44, SAND if i % 2 == 0 else '#fff', INK, 2, r=14)
        s.text(60 + w - 14, 192 + i * 24, t['sets'][i], at='end', bold=True)
    for i, name in enumerate(t['machines']):
        x = 72 + i * 200
        s.rect(x, 92, 156, 62, '#d8b25c', '#8a6a24', 2.5, r=8)
        s.text(x + 78, 130, name, bold=True, size=18)
    return s


def eight(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, (pic, title) in enumerate(zip((one, two, three, four, five, six, seven, eight), t['titles'], strict=True), 1):
        pic(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
