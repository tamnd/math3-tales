"""The six pictures of T1 8.2. The numbers come from sums.py. Blue is a step up or a parent, orange is the place where two roots meet, or a step back."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CHAIN, DIGITS, SQUARED, miss, wed

TEXT = {
    'en': dict(sep=', ', nine='9 + 8 = 17', roots='6√2 + 6√2 = 12√2', together='17 + 12√2', mult='multiply', mirror='mirror', forth='times 3 + 2√2', back='times 3 − 2√2',
               miss='miss', half='halve', done='finished', third='125 : 3 is not whole', wed='marries itself', digits='correct digits', d='d =',
               titles=['A square with the side 3 + 2√2, cut into four parts with the areas 9, 6√2, 6√2 and 8.',
                       'A square of four numbers. Above, 3 + 2√2 is multiplied by itself and gives 17 + 12√2. Below are the mirror pictures 3 − 2√2 and 17 − 12√2.',
                       'A staircase of the pairs (3, −2), (1, 0), (3, 2), (17, 12) and (99, 70), with arrows up and arrows down.',
                       'Three rows. For 2 the pair (1, 1) becomes (3, 2). For 83 the pair (9, 1) becomes (164, 18) and then (82, 9). For 61 the pair (8, 1) becomes (125, 16) and stops.',
                       'Four bars with 1, 3, 6 and 12 correct digits.',
                       'Six boxes: adding fails, multiply the numbers, the mirror, a staircase, repair, the first pair is missing.'],
               road=[('Adding fails', 'the miss is 8'), ('x + y√d', 'two such numbers multiply'), ('The mirror', 'misses multiply'),
                     ('A staircase', 'up, down, and no top'), ('Repair', 'for −1, 2 and −2'), ('The first pair?', '61 still has none')]),
    'vi': dict(sep='; ', nine='9 + 8 = 17', roots='6√2 + 6√2 = 12√2', together='17 + 12√2', mult='nhân', mirror='soi gương', forth='nhân với 3 + 2√2', back='nhân với 3 − 2√2',
               miss='độ lệch', half='chia đôi', done='xong', third='125 không chia hết cho 3', wed='cưới chính nó', digits='chữ số đúng', d='d =',
               titles=['Hình vuông cạnh 3 + 2√2, chia thành bốn phần có diện tích 9, 6√2, 6√2 và 8.',
                       'Bốn số ở bốn góc. Hàng trên, 3 + 2√2 nhân với chính nó thành 17 + 12√2. Hàng dưới là hình trong gương 3 − 2√2 và 17 − 12√2.',
                       'Cầu thang gồm các cặp (3; −2), (1; 0), (3; 2), (17; 12) và (99; 70), có mũi tên đi lên và mũi tên đi xuống.',
                       'Ba hàng. Với 2, cặp (1; 1) thành (3; 2). Với 83, cặp (9; 1) thành (164; 18) rồi (82; 9). Với 61, cặp (8; 1) thành (125; 16) rồi dừng.',
                       'Bốn thanh ứng với 1, 3, 6 và 12 chữ số đúng.',
                       'Sáu ô: cộng thì hỏng, nhân hai số, chiếc gương, cầu thang, chữa, còn thiếu cặp đầu tiên.'],
               road=[('Cộng thì hỏng', 'độ lệch bằng 8'), ('x + y√d', 'hai số ấy nhân được'), ('Chiếc gương', 'độ lệch nhân với nhau'),
                     ('Cầu thang', 'lên, xuống, không có đỉnh'), ('Chữa', 'khi lệch −1, 2 và −2'), ('Cặp đầu tiên?', 'số 61 vẫn chưa có')]),
}


def pair(p, t):
    return f'({p[0]}{t["sep"]}{p[1]})'.replace('-', '−')


def box(t):
    s = Sheet(700, 330)
    u, x, y = 40, 90, 50
    a, b = 3 * u, 2 * 2 ** .5 * u
    for px, py, w, h, words, colour, o in ((x, y, a, a, '9', BLUE, .3), (x + a, y, b, a, '6√2', BLUE, .1), (x, y + a, a, b, '6√2', BLUE, .1), (x + a, y + a, b, b, '8', ORANGE, .45)):
        s.rect(px, py, w, h, colour, INK, 1.5, opacity=o)
        s.text(px + w / 2, py + h / 2 + 7, words, size=20, bold=True)
    s.text(x + a / 2, y - 12, '3')
    s.text(x + a + b / 2, y - 12, '2√2')
    s.text(x - 14, y + a / 2 + 6, '3', at='end')
    s.text(x - 14, y + a + b / 2 + 6, '2√2', at='end')
    s.rect(400, 92, 20, 20, BLUE, INK, 1, opacity=.3)
    s.rect(424, 92, 20, 20, ORANGE, INK, 1, opacity=.45)
    s.text(458, 108, t['nine'], at='start')
    s.rect(400, 134, 20, 20, BLUE, INK, 1, opacity=.1)
    s.rect(424, 134, 20, 20, BLUE, INK, 1, opacity=.1)
    s.text(458, 150, t['roots'], at='start')
    s.line(400, 176, 620, 176, GREY, 1.5)
    s.text(458, 206, t['together'], at='start', size=20, bold=True)
    return s


def mirror(t):
    s = Sheet(700, 270)
    for x, y, words, colour in ((40, 40, '3 + 2√2', BLUE), (460, 40, '17 + 12√2', BLUE), (40, 180, '3 − 2√2', ORANGE), (460, 180, '17 − 12√2', ORANGE)):
        s.rect(x, y, 200, 54, colour, INK, 1.5, r=8, opacity=.18)
        s.text(x + 100, y + 34, words, size=20, bold=True)
    for y in (67, 207):
        s.arrow(250, y, 450, y, INK)
        s.text(350, y - 12, t['mult'])
    for x in (140, 560):
        s.arrow(x, 100, x, 174, INK, dash='6 5')
        s.text(x + (12 if x < 300 else -12), 142, t['mirror'], at='start' if x < 300 else 'end')
    return s


def stairs(t):
    s = Sheet(700, 370)
    pairs = [(3, -2)] + CHAIN[:4]
    for i, p in enumerate(pairs):
        x, y = 20 + i * 134, 300 - i * 60
        s.rect(x, y, 122, 44, SAND, INK, 1.5, r=6)
        s.text(x + 61, y + 28, pair(p, t), size=18, bold=True)
        if i < 4:
            s.path(f'M{x + 50} {y - 4}C{x + 55} {y - 40} {x + 90} {y - 50} {x + 124} {y - 44}', stroke=BLUE, width=2.5)
            s.arrow(x + 118, y - 45, x + 131, y - 42, BLUE)
            s.path(f'M{x + 200} {y - 12}C{x + 200} {y + 18} {x + 165} {y + 26} {x + 138} {y + 24}', stroke=ORANGE, width=2.5)
            s.arrow(x + 142, y + 24.5, x + 127, y + 22, ORANGE)
    s.arrow(40, 40, 90, 40, BLUE)
    s.text(102, 46, t['forth'], at='start')
    s.arrow(90, 74, 40, 74, ORANGE)
    s.text(102, 80, t['back'], at='start')
    return s


def repairs(t):
    s = Sheet(700, 330)
    for i, (d, p) in enumerate(((2, (1, 1)), (83, (9, 1)), (61, (8, 1)))):
        y = 40 + i * 100
        q = wed(d, p, p)
        s.text(14, y + 30, f'{t["d"]} {d}', at='start', bold=True)
        for x, w, r, good in ((90, 96, p, False), (300, 120, q, miss(d, q) == 1)):
            s.rect(x, y, w, 46, BLUE if good else SAND, INK, 1.5, r=6, opacity=.25 if good else 1)
            s.text(x + w / 2, y + 29, pair(r, t), size=17, bold=True)
            s.text(x + w / 2, y + 66, f'{t["miss"]} {miss(d, r)}'.replace('-', '−'), size=15)
        s.arrow(192, y + 23, 294, y + 23, INK)
        if i == 0:
            s.text(243, y + 12, t['wed'], size=14)
            s.text(440, y + 29, t['done'], at='start')
        elif i == 1:
            s.arrow(426, y + 23, 534, y + 23, INK)
            s.text(480, y + 12, t['half'], size=15)
            s.rect(540, y, 110, 46, BLUE, INK, 1.5, r=6, opacity=.25)
            s.text(595, y + 29, pair((82, 9), t), size=17, bold=True)
            s.text(595, y + 66, f'{t["miss"]} {miss(83, (82, 9))}', size=15)
        else:
            s.line(426, y + 23, 452, y + 23, ORANGE, 3)
            s.line(452, y + 9, 452, y + 37, ORANGE, 5)
            s.text(466, y + 29, t['third'], at='start')
    return s


def digits(t):
    s = Sheet(700, 230)
    for i, (p, n) in enumerate(zip(SQUARED, DIGITS, strict=True)):
        y = 44 + i * 46
        s.text(200, y + 20, f'{p[0]:,}/{p[1]:,}'.replace(',', ',' if t['sep'] == ', ' else '\u2009'), at='end')
        for k in range(n):
            s.rect(214 + k * 34, y, 30, 28, BLUE, r=4, opacity=.8)
        s.text(214 + n * 34 + 8, y + 20, n, at='start', bold=True)
    s.text(214, 26, t['digits'], at='start', size=15)
    s.line(208, 36, 208, 222, GREY, 1.5)
    return s


def road(t):
    s = Sheet(700, 208)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((box, mirror, stairs, repairs, digits, road), t['titles'], strict=True), 1):
        make(t).save(f'{n:02d}', lang, title)


both(draw, TEXT)
