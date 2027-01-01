"""The pictures of tale 11.5."""
from itertools import pairwise
from math import cos, pi, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import NOLBREN as STINGY
from sums import OLIVER, bound, numbers, raw

NOLBREN = ('bernard', dict(coat='#7c8a4a', hair='#a8713c'))
LEFT = (1, 1, 1, 1, 1, 1)
TEXT = {
    'en': dict(
        titles=['The stairs with all red lamps at the left edge', 'Red lamps at the right and the left by turns', 'Two are sure and three are found', 'The numbers beside the lamps', 'A step hands its numbers down', 'The least sums of six steps', 'The arrangement in which nobody meets four', 'Three parts of the stairs', 'The road of this tale'],
        name='Nolbren', red='red lamp', white='white lamp', left='left edge: {}', right='right edge: {}', sure='sure', steps='step {}', first='These two are always sure.',
        bound='for every arrangement: at least 2', found='nineteen arrangements: 3, 4 or 5', old='numbers of one step', down='what comes down', cap='with the red lamp', sum='sum {}', least='least sum', most='largest number at least', tin='biscuits',
        part=['first part', 'second part', 'third part'], move='red lamp: 2 places', visitor='visitor: 0 or 1',
        road=[('All at the left', 'six biscuits'), ('By turns', 'the right edge has four'), ('Two are sure', 'but nobody finds two'), ('Ask every lamp', 'the sums must grow'), ('The sum is 17', 'three are sure'), ('Places 1, 1, 3, 1, 3, 5', 'nobody gets four')]),
    'vi': dict(
        titles=['Cầu thang có mọi đèn đỏ ở mép trái', 'Đèn đỏ lần lượt ở bên phải và bên trái', 'Hai là chắc chắn và ba là thấy được', 'Các con số cạnh ngọn đèn', 'Một bậc trao các số xuống dưới', 'Tổng nhỏ nhất của sáu bậc', 'Cách bày mà không ai gặp bốn ngọn đỏ', 'Ba phần của cầu thang', 'Con đường của truyện này'],
        name='bác Nolbren', red='đèn đỏ', white='đèn trắng', left='mép trái: {}', right='mép phải: {}', sure='chắc chắn', steps='bậc {}', first='Hai ngọn này thì luôn chắc chắn.',
        bound='với mọi cách bày: ít nhất 2', found='mười chín cách bày: 3, 4 hoặc 5', old='các số của một bậc', down='những số trao xuống', cap='khi có đèn đỏ', sum='tổng {}', least='tổng ít nhất', most='số lớn nhất ít nhất là', tin='bánh',
        part=['phần thứ nhất', 'phần thứ hai', 'phần thứ ba'], move='đèn đỏ: 2 vị trí', visitor='khách: 0 hoặc 1',
        road=[('Đỏ hết bên trái', 'sáu cái bánh'), ('Khi phải, khi trái', 'mép phải có bốn'), ('Hai là chắc chắn', 'mà chẳng ai thấy hai'), ('Hỏi từng ngọn đèn', 'các tổng phải lớn lên'), ('Tổng là 17', 'chắc chắn có ba'), ('Vị trí 1, 1, 3, 1, 3, 5', 'không ai được bốn')]),
}


def lamp(s, x, y, red, r=13, word=None):
    """A red lamp is filled and has rays, a white one is a ring. A word is a number in the lamp."""
    if red:
        for i in range(8):
            a = i * pi / 4 + pi / 8
            s.line(x + (r + 2) * cos(a), y + (r + 2) * sin(a), x + r * 1.42 * cos(a), y + r * 1.42 * sin(a), ORANGE, 2)
        s.dot(x, y, ORANGE, r)
    else:
        s.dot(x, y, '#fff', r)
        s.ring(x, y, r, colour=INK, width=2, dash='')
    if word is not None:
        s.text(x, y + 6, word, '#fff' if red else INK, bold=True, size=17)


def place(x, y, i, j, dx, dy):
    """Where lamp j of step i is. Steps and lamps begin with 1, and x, y is the first lamp."""
    return x + (j - (i + 1) / 2) * dx, y + (i - 1) * dy


def stairs(s, x, y, reds, dx=50, dy=42, r=12, words=None, way=None, steps=True):
    """The triangle of lamps, with steps under it. The way is a list of places."""
    for i in range(1, len(reds) + 1):
        a, b = place(x, y, i, 1, dx, dy)
        if steps:
            s.rect(a - dx * .55, b - dy / 2 + 1, (i - 1) * dx + dx * 1.1, dy - 2, SAND if i % 2 else PALE, r=4)
    if way:
        s.curve([place(x, y, i, j, dx, dy) for i, j in enumerate(way, 1)], BLUE, 6)
    for i, red in enumerate(reds, 1):
        for j in range(1, i + 1):
            lamp(s, *place(x, y, i, j, dx, dy), j == red, r, None if words is None else words[i - 1][j - 1])


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 300)
    stairs(s, 400, 34, LEFT, 56, 46, 13, way=[1] * 6)
    a, b = place(400, 34, 4, 3, 56, 46)
    for k in (3, 4):
        c, d = place(400, 34, 5, k, 56, 46)
        s.arrow(a + (c - a) * .34, b + (d - b) * .34, a + (c - a) * .68, b + (d - b) * .68, INK, 3)
    s.add(person(NOLBREN, 90, 262, 1.35, 1, 10))
    s.text(90, 290, t['name'], bold=True)
    s.rect(140, 232, 54, 30, GREY, r=4, opacity=.5)
    s.text(167, 285, t['tin'], size=14)
    lamp(s, 540, 40, True, 11)
    s.text(562, 46, t['red'], at='start')
    lamp(s, 540, 76, False, 11)
    s.text(562, 82, t['white'], at='start')
    s.save('01', lang, next(names))

    s = Sheet(700, 300)
    for x, way, line in ((175, [1] * 6, t['left'].format(3)), (525, [1, 2, 3, 4, 5, 6], t['right'].format(4))):
        stairs(s, x, 30, OLIVER, 50, 42, 12, way=way)
        s.text(x, 285, line, bold=True)
    s.save('02', lang, next(names))

    s = Sheet(700, 250)
    for x, reds in ((90, (1, 1)), (230, (1, 2))):
        stairs(s, x, 50, reds, 62, 52, 15, way=reds)
    s.text(160, 160, t['first'], size=15)
    s.line(330, 180, 660, 180, INK, 2.5)
    for k in range(1, 7):
        x = 300 + k * 52
        s.line(x, 174, x, 186, INK, 2)
        s.text(x, 210, k)
    s.arrow(404, 110, 404, 168, BLUE, 3)
    s.text(404, 58, t['bound'], BLUE, at='middle', bold=True, size=15)
    s.text(404, 96, t['sure'], BLUE)
    for k in (3, 4, 5):
        s.dot(300 + k * 52, 180, ORANGE, 8)
    s.text(508, 242, t['found'], bold=True, size=15)
    s.text(430, 160, '?', ORANGE, bold=True, size=26)
    s.save('03', lang, next(names))

    s = Sheet(700, 320)
    stairs(s, 350, 36, OLIVER, 66, 50, 15, words=numbers(OLIVER))
    for i in range(1, 7):
        s.text(60, 42 + (i - 1) * 50, t['steps'].format(i), at='start')
    s.save('04', lang, next(names))

    old = [1, 3, 2]
    down = raw(old)
    new = [2, 3, 3, 2]
    s = Sheet(700, 300)
    for j, n in enumerate(old):
        lamp(s, 394 + j * 84, 50, False, 20, n)
    for j, n in enumerate(down):
        lamp(s, 352 + j * 84, 150, False, 20, n)
        lamp(s, 352 + j * 84, 244, j == 0, 20, new[j])
    for a, b in ((0, 0), (1, 1), (1, 2), (2, 3)):
        x, u = 394 + a * 84, 352 + b * 84
        s.arrow(x + (u - x) * .24, 74, x + (u - x) * .74, 124, ORANGE if a == 1 else INK, 3)
    s.line(300, 197, 660, 197, GREY, 1.5, '6 5')
    for y, word, row in ((50, 'old', old), (150, 'down', down), (244, 'cap', new)):
        s.text(30, y, t[word], at='start', size=15)
        s.text(30, y + 22, t['sum'].format(sum(row)), at='start', bold=True)
    s.save('05', lang, next(names))

    s = Sheet(700, 320)
    s.line(60, 260, 660, 260, INK, 2)
    chain = bound(6)
    for i, (total, most) in enumerate(chain):
        x = 75 + i * 98
        s.rect(x, 260 - total * 12, 62, total * 12, BLUE, opacity=.25)
        if i:
            last, big = chain[i - 1]
            s.line(x, 260 - last * 12, x + 62, 260 - last * 12, INK, 1.5, '4 3')
            s.rect(x, 260 - total * 12, 62, 12, ORANGE)
            s.text(x + 31, 260 - (last + big / 2) * 12 + 5, f'+{big}', size=14, bold=True)
        s.text(x + 31, 252 - total * 12, total, bold=True, size=18)
        s.text(x + 31, 281, t['steps'].format(i + 1), size=15)
        s.text(x + 31, 306, f'≥ {most}', bold=True)
    s.text(60, 30, t['least'], at='start', bold=True)
    s.rect(60, 46, 16, 12, ORANGE)
    s.text(84, 57, f"+1: {t['red']}", at='start', size=15)
    s.text(60, 82, f"≥ 3: {t['most']} 3", at='start', size=15)
    s.save('06', lang, next(names))

    s = Sheet(700, 320)
    rows = numbers(STINGY[:6])
    stairs(s, 320, 36, STINGY[:6], 66, 50, 15, words=rows)
    for i, row in enumerate(rows, 1):
        s.text(20, 42 + (i - 1) * 50, t['steps'].format(i), at='start')
        s.text(680, 42 + (i - 1) * 50, t['sum'].format(sum(row)), at='end', bold=True)
    s.save('07', lang, next(names))

    s = Sheet(700, 360)
    x, y, dx, dy = 310, 40, 62, 50
    tops = [0, 62, 174]
    for k, (word, a, b) in enumerate(zip(t['part'], (1, 2, 4), (1, 3, 6), strict=True)):
        s.rect(14, y - 24 + tops[k], 500, (b - a) * dy + 48, (PALE, SAND, PALE)[k], INK, 1.5, 8)
        s.text(26, y + 6 + tops[k], word, at='start', bold=True, size=15)
        spots = []
        for i in range(a, b + 1):
            for j in range(1, i + 1):
                u, v = place(x, y + tops[k], i - a + 1, j, dx, dy)
                u = x + (j - (i + 1) / 2) * dx
                lamp(s, u, v, j == STINGY[i - 1], 13)
                if j == STINGY[i - 1]:
                    spots.append((u, v))
        for (c, d), (e, f) in pairwise(spots):
            s.arrow(c + (e - c) * .24, d + (f - d) * .24, c + (e - c) * .74, d + (f - d) * .74, ORANGE, 3)
    # a visitor who has met the red lamp of step 4 and keeps to the right
    way = [(x + (j - (i + 1) / 2) * dx, y + tops[2] + (i - 4) * dy) for i, j in ((4, 1), (5, 2), (6, 3))]
    for (c, d), (e, f) in pairwise(way):
        s.arrow(c + (e - c) * .3, d + (f - d) * .3, c + (e - c) * .72, d + (f - d) * .72, BLUE, 3)
    s.arrow(532, 222, 572, 222, ORANGE, 3)
    s.text(532, 250, t['move'], at='start', size=15)
    s.arrow(532, 286, 552, 306, BLUE, 3)
    s.text(532, 334, t['visitor'], at='start', size=15)
    s.save('08', lang, next(names))

    s = Sheet(700, 205)
    s.road(t['road'])
    s.save('09', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
