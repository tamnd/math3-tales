"""The six pictures of N2 13.1, drawn from the bed, the winds and the sums of sums.py."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from fields import EARTH, FARMER, vane, walk, wheel
from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import BED, ROUNDS, SIDES, TILES, WINDS, evening

TEXT = {
    'en': dict(
        keep='KEEP OFF', start='start', east='east', north='north', wind='the wind', path='the walk', names=['south', 'east', 'north', 'west'],
        book='in the book', metres='metres walked', perm=['grows by 1.5', 'for each metre', 'grows by 3', 'for each metre'], strength='The number is the strength of the wind to the north.',
        sums=['upper row: 12/16', 'lower row: 4/16'], total='together 16/16 = 1', round='round', curl='curl',
        road=[('The wheel', 'counts wind along the path'), ('Bed on the left', 'the other way: minus 1'), ('Opposite sides', 'only the change is left'),
              ('Slope minus slope', 'a number at each place'), ('Green’s theorem', 'edge = sum of the inside'), ('What the edge knows', 'the sum, not the place')],
        titles=['A bed of two by one metres with small orange arrows that grow to the north-east corner. A blue line goes round it counterclockwise',
                'A curve over the metres walked: 0 for two metres, up to 3, down to 1 in two metres, and then level at 1',
                'A bed with two rows. On each row arrows to the north grow from the west side to the east side',
                'A bed in eight tiles. The four lower tiles hold 1/16 each, the four upper tiles 3/16 each',
                'Three beds with the winds (y, x), (-y, x) and (y squared, 3xy), the numbers of the four sides and the rounds 0, 4 and 1',
                'Six steps: the wheel, bed on the left, opposite sides, slope minus slope, Green’s theorem, what the edge knows']),
    'vi': dict(
        keep='CẤM GIẪM', start='xuất phát', east='đông', north='bắc', wind='gió', path='đường đi', names=['nam', 'đông', 'bắc', 'tây'],
        book='ghi trong sổ', metres='số mét đã đi', perm=['tăng 1,5', 'mỗi mét', 'tăng 3', 'mỗi mét'], strength='Con số là sức mạnh của gió thổi về phía bắc.',
        sums=['hàng trên: 12/16', 'hàng dưới: 4/16'], total='tất cả: 16/16 = 1', round='số của vòng', curl='rot',
        road=[('Bánh xe', 'kể phần gió dọc đường đi'), ('Luống ở bên trái', 'đi chiều kia: âm 1'), ('Hai cạnh đối nhau', 'chỉ còn phần thay đổi'),
              ('Độ dốc trừ độ dốc', 'mỗi điểm có một số'), ('Định lý Green', 'biên = tổng bên trong'), ('Mép luống biết gì', 'biết tổng, không biết chỗ')],
        titles=['Luống hai mét nhân một mét, các mũi tên cam lớn dần về góc đông bắc. Nét xanh đi quanh luống ngược chiều kim đồng hồ',
                'Đường biểu diễn theo số mét đã đi: bằng 0 trong hai mét, lên 3, trong hai mét xuống 1, rồi nằm ngang ở 1',
                'Luống rau có hai hàng. Trên mỗi hàng, các mũi tên chỉ về phía bắc dài dần từ cạnh tây sang cạnh đông',
                'Luống chia thành tám ô. Bốn ô dưới ghi 1/16, bốn ô trên ghi 3/16',
                'Ba luống với gió (y; x), (−y; x) và (y bình phương; 3xy), số của bốn cạnh và số của vòng 0, 4 và 1',
                'Sáu bước: bánh xe, luống ở bên trái, hai cạnh đối nhau, độ dốc trừ độ dốc, định lý Green, mép luống biết gì']),
}


def around(p, gap):
    """The corners of the bed on the sheet, moved out by gap."""
    return [(p(x, y)[0] + (gap if x else -gap), p(x, y)[1] + (-gap if y else gap)) for x, y in BED]


def bed(s, p, opacity=.75):
    (x0, y0), (x1, y1) = p(0, 1), p(2, 0)
    s.rect(x0, y0, x1 - x0, y1 - y0, EARTH, INK, 1.5, opacity=opacity)


def first(t, num):
    s = Sheet(700, 430)
    p = Plane(150, 350, 215)
    s.add(kit.person(FARMER, 62, 300, .95, look=1))
    bed(s, p)
    for k in range(3):   # three of the eleven notices, outside the walk. The third one leans
        x = 190 + 110 * k
        s.add(f'<g transform="rotate({11 if k == 2 else 0} {x} 100)">')
        s.line(x, 100, x, 62, '#8a5a2b', 4)
        s.rect(x - 47, 34, 94, 30, '#fff', INK, r=4)
        s.text(x, 54, t['keep'], size=14, bold=True)
        s.add('</g>')
    for i in range(5):
        for j in range(3):
            vane(s, p, evening, i / 2, j / 2, .08, width=2.8, head=12)
    walk(s, around(p, 18))
    wheel(s, 132, 368, .8)
    s.text(96, 396, t['start'], size=15)
    for x, label in ((0, '(0, 0)'), (2, '(2, 0)')):
        s.text(p(x, 0)[0] + (26 if x == 0 else -26), 396, label.replace(',', ';') if t is TEXT['vi'] else label, GREY, size=14)
    s.arrow(250, 408, 320, 408, GREY, 1.8)
    s.text(330, 413, t['east'] + ', x', size=15, at='start')
    s.arrow(655, 330, 655, 260, GREY, 1.8)
    s.text(655, 248, t['north'] + ', y', size=15)
    s.line(440, 408, 468, 408, BLUE, 3.5)
    s.text(476, 413, t['path'], size=15, at='start')
    s.arrow(560, 408, 592, 408, ORANGE, 2.2)
    s.text(600, 413, t['wind'], size=15, at='start')
    return s


def second(t, num):
    s = Sheet(700, 330)
    p = s.plane(90, 260, 88, (0, 6), (0, 3), unit_y=62, num=num)
    s.text(360, 312, t['metres'], size=15)
    s.text(90, 42, t['book'], size=15)
    ends = [0]
    for v in SIDES:
        ends.append(ends[-1] + v)
    points = [p(0, 0), p(2, 0)] + [p(2 + k / 20, 3 * (k / 20) ** 2) for k in range(1, 21)] + [p(5, 1), p(6, 1)]
    for a, b, name in ((0, 2, 0), (2, 3, 1), (3, 5, 2), (5, 6, 3)):
        if a:
            s.line(*p(a, 0), *p(a, 3), GREY, 1.2, '4 4')
        s.text(p((a + b) / 2, 0)[0], 58, t['names'][name], size=15, bold=True)
    s.curve(points, BLUE, 3.5)
    for m, v in ((2, ends[1]), (3, ends[2]), (5, ends[3]), (6, ends[4])):
        s.dot(*p(m, float(v)), BLUE, 5)
    s.text(p(1, 0)[0], 248, num(0), bold=True)
    s.text(p(2.4, 0)[0], p(0, 1.5)[1], '+3', bold=True)
    s.text(p(4.25, 0)[0], p(0, 2)[1], num(-2), bold=True)
    s.text(p(5.5, 0)[0], p(0, 1)[1] - 12, num(0), bold=True)
    s.text(p(6, 1)[0] + 14, p(6, 1)[1] + 6, num(1), bold=True, at='start')
    return s


def third(t, num):
    s = Sheet(700, 380)
    p = Plane(110, 320, 215)
    bed(s, p, .5)
    for y, words in ((.5, t['perm'][:2]), (1, t['perm'][2:])):
        s.line(*p(0, y), *p(2, y), GREY, 1.5, '5 5')
        s.text(p(0, y)[0] - 10, p(0, y)[1] + 5, f'y = {num(y)}', size=15, at='end')
        for i in range(5):
            x = i / 2
            v = evening(x, y)[1]
            vane(s, p, lambda a, b: (0, 3 * a * b), x, y, .068, width=3, head=11)
            s.text(p(x, y)[0] + 9, p(x, y)[1] + 19, num(v), size=14, at='start', bold=True)
        s.text(p(2, y)[0] + 60, p(2, y)[1] - 8, words[0], size=14, at='start')
        s.text(p(2, y)[0] + 60, p(2, y)[1] + 10, words[1], size=14, at='start')
    s.text(p(0, 0)[0], 342, t['names'][3], size=15)
    s.text(p(2, 0)[0], 342, t['names'][1], size=15)
    s.text(p(1, 0)[0], 366, t['strength'], size=15)
    return s


def fourth(t, num):
    s = Sheet(700, 330)
    p = Plane(60, 276, 220)
    for j, row in enumerate(TILES):
        for i, v in enumerate(row):
            x, y = p(i / 2, (j + 1) / 2)
            s.rect(x, y, 110, 110, ORANGE, '#fff', 2, opacity=.12 if j == 0 else .36)
            s.text(x + 55, y + 62, str(v), size=20, bold=True)
    (x0, y0), (x1, y1) = p(0, 1), p(2, 0)
    s.rect(x0, y0, x1 - x0, y1 - y0, 'none', INK, 2)
    s.text(520, p(0, .75)[1] + 5, t['sums'][0], at='start')
    s.text(520, p(0, .25)[1] + 5, t['sums'][1], at='start')
    s.line(520, 270, 660, 270, INK, 1.5)
    s.text(520, 296, t['total'], at='start', bold=True)
    for x in (0, .5, 1, 1.5, 2):
        s.text(p(x, 0)[0], 298, num(x), GREY, size=14)
    for y in (0, .5, 1):
        s.text(50, p(0, y)[1] + 5, num(y), GREY, size=14, at='end')
    s.text(280, 320, 'x', size=15)
    s.text(50, 36, 'y', size=15, at='end')
    return s


def fifth(t, num):
    s = Sheet(700, 300)
    semi = ';' if t is TEXT['vi'] else ','
    names = [f'(y{semi} x)', f'(−y{semi} x)', f'(y²{semi} 3xy)']
    for k, (wind, scale, curl) in enumerate(zip(WINDS, (.17, .17, .075), (num(0), num(2), 'y'), strict=True)):
        p = Plane(42 + 232 * k, 180, 76)
        bed(s, p, .6)
        s.text(p(1, 0)[0], 42, names[k], size=18, bold=True)
        for i in range(5):
            for j in range(3):
                vane(s, p, wind, i / 2, j / 2, scale, width=1.8, head=7)
        for v, (x, y) in zip(ROUNDS[k], ((1, 0), (2, .5), (1, 1), (0, .5)), strict=True):
            px, py = p(x, y)
            dx, dy = {(1, 0): (0, 26), (2, .5): (22, 6), (1, 1): (0, -34), (0, .5): (-22, 6)}[x, y]
            s.text(px + dx, py + dy, num(v, sign=True), bold=True, size=16)
        s.text(p(1, 0)[0], 240, f"{t['round']}: {num(sum(ROUNDS[k]))}", bold=True)
        s.text(p(1, 0)[0], 264, f"{t['curl']}: {curl}", size=15)
    return s


def sixth(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = (first, second, third, fourth, fifth, sixth)


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
