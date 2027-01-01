"""The seven pictures of A2 14.1, drawn from the numbers of the three-digit engine."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOX, BOXES, LIMIT, SMALL_FIRST, WHEEL, WHEEL_FIRST, fl

BRASS = '#c9a24a'
TEXT = {
    'en': dict(
        true='true number', shown='in the window', lost='lost', tens='tens', gap='gap', 
        was='was', half='1005 is half-way', here='true sum 1004', boxes='boxes', weight='kilograms', real='true load', big='wheel first', small='boxes first',
        limit='the lift carries 1200', gate='gate', stamps=['1 stamp', '2 stamps', '3 stamps'], sum='sum',
        paper='On paper', engine='In the engine', same='equal digits', differ='where they differ', diff='difference',
        road=[('Three digits', '1234 becomes 1230'), ('One turn', 'at most 0.5 % off'), ('Large first', '1000 for ever'),
              ('Small first', '1400, all right'), ('n stamps', '10 stamps: 5.3 %'), ('Subtraction', '8 becomes 0')],
        titles=['Alice at the counting engine: the window shows 1, 2 and 3, a small wheel says tens, and the digit 4 falls off',
                'Three rulers from 1 to 10, from 10 to 100 and from 100 to 1000. The beginning of each is enlarged: marks with the gaps 0.01, 0.1 and 1',
                'The number line near 1000: marks at every whole number below 1000 and at every ten above. 1004 goes back to 1000',
                'The true load rises to 1400. With the wheel first the window stays at 1000, with the boxes first it reaches 1400',
                'Four numbers a, b, c and d go through three gates. a and b pass three, c two and d one',
                'The wheels 1234 and 1226 on paper with the difference 8, and both as 1230 in the engine with the difference 0',
                'Six steps: three digits, one turn, large first, small first, n stamps, subtraction']),
    'vi': dict(
        true='số thật', shown='trong ô kính', lost='bị mất', tens='chục', gap='khoảng', 
        was='vốn là', half='1005 ở chính giữa', here='tổng đúng 1004', boxes='số hộp', weight='ki-lô-gam', real='tải trọng thật', big='bánh xe trước', small='hộp trước',
        limit='thang chở được 1200', gate='cửa', stamps=['1 con dấu', '2 con dấu', '3 con dấu'], sum='tổng',
        paper='Trên giấy', engine='Trong máy', same='chữ số giống nhau', differ='chỗ khác nhau', diff='hiệu',
        road=[('Ba chữ số', '1234 thành 1230'), ('Một lần quay', 'lệch tối đa 0,5 %'), ('Số lớn trước', 'mãi vẫn 1000'),
              ('Số nhỏ trước', '1400, đúng cả'), ('n con dấu', '10 con dấu: 5,3 %'), ('Phép trừ', '8 thành 0')],
        titles=['Alice bên cỗ máy tính: ô kính hiện 1, 2 và 3, bánh nhỏ ghi hàng chục, còn chữ số 4 rơi ra ngoài',
                'Ba cây thước từ 1 đến 10, từ 10 đến 100 và từ 100 đến 1000. Đoạn đầu mỗi cây được phóng to: các vạch cách nhau 0,01, 0,1 và 1',
                'Trục số gần 1000: dưới 1000 mỗi đơn vị một vạch, trên 1000 mỗi chục một vạch. Số 1004 lùi về 1000',
                'Tải trọng thật tăng đến 1400. Cộng bánh xe trước thì ô kính đứng ở 1000, cộng hộp trước thì lên đến 1400',
                'Bốn số a, b, c và d đi qua ba cửa. a và b qua ba cửa, c qua hai, d qua một',
                'Hai bánh xe 1234 và 1226 trên giấy có hiệu 8, còn trong máy cả hai là 1230 và hiệu là 0',
                'Sáu chặng: ba chữ số, một lần quay, số lớn trước, số nhỏ trước, n con dấu, phép trừ']),
}


def draw(lang, t, num):
    title = iter(t['titles'])
    # 1 the engine
    s = Sheet(700, 320)
    s.add(kit.person('alice', 90, 296, 1.35, 1, 20))
    s.text(385, 34, f"{t['true']}: 1234", bold=True)
    for x in (258, 338, 418):
        s.arrow(x + 32, 48, x + 32, 92, GREY, 2)
    s.rect(200, 74, 400, 200, BRASS, INK, r=16, opacity=.45)
    s.rect(236, 98, 330, 104, '#fff', INK, r=8)
    for x, d in zip((258, 338, 418), str(fl(1234))[:3], strict=True):
        s.rect(x, 110, 64, 80, SAND, INK, r=6)
        s.text(x + 32, 164, d, size=42, bold=True)
    s.rect(500, 128, 52, 46, SAND, INK, r=6)
    s.text(526, 157, t['tens'], size=15)
    s.text(385, 234, f"{t['shown']}: {fl(1234)}", bold=True)
    s.path('M600 150h34v-40', stroke=INK, width=6)
    s.dot(634, 106, INK, 9)
    s.rect(622, 210, 42, 50, SAND, ORANGE, r=6)
    s.text(643, 246, '4', size=30, bold=True)
    s.arrow(574, 190, 618, 222, ORANGE, 2.5)
    s.text(643, 284, t['lost'])
    s.save('01', lang, next(title))

    # 2 three rulers
    s = Sheet(700, 330)
    for k, (unit, gap) in enumerate(((1, .01), (10, .1), (100, 1))):
        y = 44 + k * 106
        s.rect(316, y, 364, 46, SAND, INK, r=4)
        for i in range(1, 11):
            x = 336 + (i - 1) * 36
            s.line(x, y, x, y + 16, INK, 2)
            s.text(x, y + 36, i * unit, size=14)
        # the beginning of the ruler, enlarged: these marks are the numbers of the engine
        s.line(264, y - 8, 332, y, GREY, 1.2)
        s.line(264, y + 54, 332, y + 18, GREY, 1.2)
        s.rect(20, y - 8, 244, 62, '#fff', INK, r=10)
        for j in range(4):
            x = 52 + j * 60
            s.line(x, y - 8, x, y + 14, INK, 2)
            s.text(x, y + 36, num(unit + j * gap, {1: 2, 10: 1, 100: 0}[unit]), size=15, bold=j == 0)
        s.text(142, y - 16, f"{t['gap']} {num(gap)}", size=15)
    s.save('02', lang, next(title))

    # 3 the line near 1000
    s = Sheet(700, 230)

    def at(v):
        return 90 + (v - 990) * 17
    s.line(60, 150, 660, 150, INK, 2)
    for v in range(990, 1001):
        s.line(at(v), 142, at(v), 158, INK, 1.5)
    for v in (1010, 1020):
        s.line(at(v), 136, at(v), 164, INK, 2.5)
    s.line(at(1000), 136, at(1000), 164, INK, 2.5)
    for v in (990, 1000, 1010, 1020):
        s.text(at(v), 186, v, bold=v == 1000)
    s.line(at(1005), 112, at(1005), 162, GREY, 1.5, '4 4')
    s.text(at(1005), 212, t['half'], size=15)
    s.dot(at(1004), 150, ORANGE, 6)
    s.text(at(1004) + 6, 60, t['here'], at='start', bold=True)
    s.path(f'M{at(1004)} 140C{at(1004)} 80 {at(1000)} 80 {at(1000)} 122', stroke=ORANGE, width=2.5)
    s.poly([(at(1000), 132), (at(1000) - 5, 121), (at(1000) + 5, 121)], fill=ORANGE)
    s.save('03', lang, next(title))

    # 4 the load and the window
    s = Sheet(700, 390)
    p = s.plane(80, 340, 4.6, (0, 100), (0, 1400), unit_y=.21, grid=False, numbers=False, names=(t['boxes'], t['weight']))
    for x in range(0, 101, 20):
        s.text(p(x, 0)[0], 360, x, GREY, size=14)
    for y in range(200, 1401, 200):
        s.line(*p(0, y), *p(100, y), PALE, 1)
        s.text(70, p(0, y)[1] + 5, y, GREY, 'end', 14)
    s.line(*p(0, LIMIT), *p(100, LIMIT), INK, 1.5, '6 5')
    s.text(p(0, 0)[0] + 8, p(0, LIMIT)[1] - 7, t['limit'], at='start', size=15)
    s.curve([p(k, WHEEL + BOX * k) for k in range(BOXES + 1)], INK, 2)
    s.curve([p(0, WHEEL)] + [p(k + 1, v) for k, v in enumerate(WHEEL_FIRST)], ORANGE, 3.5)
    boxes = [(1, BOX)] + [(k + 2, v) for k, v in enumerate(SMALL_FIRST[:-1])]
    s.curve([p(*b) for b in boxes] + [p(BOXES, SMALL_FIRST[-1])], BLUE, 3.5)
    s.dot(*p(BOXES, SMALL_FIRST[-1]), BLUE, 6)
    s.text(p(48, 1310)[0], p(48, 1310)[1], t['real'], at='end')
    s.text(p(55, 940)[0], p(55, 900)[1], t['big'], bold=True)
    s.text(p(60, 160)[0], p(60, 110)[1], t['small'], at='start', bold=True)
    s.save('04', lang, next(title))

    # 5 the gates
    s = Sheet(700, 320)
    gates, rows = (190, 330, 470), dict(a=60, b=110, c=165, d=220)
    for g in gates:
        s.rect(g - 9, 34, 18, 214, BRASS, INK, r=3, opacity=.6)
        s.text(g, 272, f"{t['gate']} {gates.index(g) + 1}", size=15)
    for name, first in (('a', 0), ('b', 0), ('c', 1), ('d', 2)):
        y, x0 = rows[name], 60 if first == 0 else gates[first] - 90
        s.text(x0 - 14, y + 6, name, bold=True, italic=True, size=18)
        s.arrow(x0, y, 556, y, INK, 2)
        for g in gates[first:]:
            s.dot(g, y, ORANGE, 8)
        s.text(570, y + 6, t['stamps'][2 - first], at='start')
    for g, words in zip(gates, ('a + b', '+ c', '+ d'), strict=True):
        s.text(g, 296, words, italic=True, size=15)
    s.save('05', lang, next(title))

    # 6 cancellation
    s = Sheet(700, 290)
    for x, head, pair, low in ((50, 'paper', ('1234', '1226'), 8), (370, 'engine', ('1230', '1230'), 0)):
        s.text(x + 104, 30, t[head], bold=True)
        for r, number in enumerate(pair):
            for j, d in enumerate(number):
                equal = pair[0][j] == pair[1][j]
                s.cell(x + j * 54, 48 + r * 50, 48, 42, d, BLUE if equal else ORANGE, .15 if equal else .4, bold=True)
            if head == 'engine':
                s.text(x + 222, 75 + r * 50, f"{t['was']} {(1234, 1226)[r]}", GREY, 'start', 15)
        s.text(x - 20, 100 + 27, '\u2212', size=24)
        s.line(x - 28, 152, x + 214, 152, INK, 2)
        s.rect(x + 162, 164, 48, 42, SAND, INK, r=4)
        s.text(x + 186, 193, low, bold=True, size=20)
        s.text(x + 150, 191, t['diff'], at='end', size=15)
    s.rect(120, 240, 26, 22, BLUE, r=4, opacity=.15)
    s.text(156, 257, t['same'], at='start', size=15)
    s.rect(390, 240, 26, 22, ORANGE, r=4, opacity=.4)
    s.text(426, 257, t['differ'], at='start', size=15)
    s.save('06', lang, next(title))

    s = Sheet(700, 218)
    s.road(t['road'])
    s.save('07', lang, next(title))


both(draw, TEXT)
