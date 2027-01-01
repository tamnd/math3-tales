"""The pictures of D11 4.4: the cloth of two sails, the strip of 32, the stair from 30 and 8, two stairs of numbers and the method."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import packets, partner, stair

TEXT = {
    'en': dict(big='30 × 30', small='8 × 8', cloth='964 squares of cloth', four='4 hammocks with 4 patches: 4 · 241 = 964', hammock='30 × 8', patch='1 × 1',
               **{'and': 'and'}, neg='not negative', less='smaller than 8', keep='the 8 and the 4 stay', turn='the pieces change places', whole='whole numbers', halves='fractions', ends='the stair ends', never='there is always one more',
               road=[('Keep two numbers', 'the 8 and the 4'), ('Find the partner', '4 · 8 − 30 = 2'), ('Check three things', 'whole, not negative, smaller'), ('Go down to 0', 'there you see the square')],
               titles=['Two squares of cloth, and beside them four strips of 30 by 8, each with a small patch', 'A strip 32 hands long, cut into 30 and 2, and below it the same strip turned round',
                       'A stair with three steps, for the pairs 30 and 8, 8 and 2, 2 and 0', 'A line of whole numbers from -3 to 31. The part from 0 to 7 is marked, and the partner 2 lies in it',
                       'On the left bars of the heights 30, 8, 2 and 0. On the right each bar has half the height of the one before',
                       'Four boxes: keep two numbers, find the partner, check three things, go down to 0']),
    'vi': dict(big='30 × 30', small='8 × 8', cloth='964 ô vải', four='4 chiếc võng với 4 miếng vá: 4 · 241 = 964', hammock='30 × 8', patch='1 × 1',
               **{'and': 'và'}, neg='không âm', less='nhỏ hơn 8', keep='giữ nguyên 8 và 4', turn='hai đoạn đổi chỗ', whole='số nguyên', halves='phân số', ends='cầu thang dừng', never='luôn còn một bậc nữa',
               road=[('Giữ lại hai số', 'số 8 và số 4'), ('Tìm số kết đôi', '4 · 8 − 30 = 2'), ('Kiểm tra ba điều', 'nguyên, không âm, nhỏ hơn'), ('Xuống đến 0', 'ở đó thấy số chính phương')],
               titles=['Hai hình vuông bằng vải, bên cạnh là bốn dải 30 nhân 8, mỗi dải kèm một miếng vá nhỏ', 'Một dải vải dài 32 gang cắt thành 30 và 2, phía dưới là chính dải ấy quay ngược lại',
                       'Cầu thang ba bậc, cho các cặp 30 và 8, 8 và 2, 2 và 0', 'Trục số nguyên từ -3 đến 31. Đoạn từ 0 đến 7 được tô màu, và số kết đôi 2 nằm trong đó',
                       'Bên trái là các cột cao 30, 8, 2 và 0. Bên phải mỗi cột cao bằng nửa cột trước',
                       'Bốn chiếc hộp: giữ lại hai số, tìm số kết đôi, kiểm tra ba điều, xuống đến 0']),
}


def grid(s, x, y, w, h, unit, fill):
    """A piece of cloth of w by h hands, with its little squares."""
    s.rect(x, y, w * unit, h * unit, fill)
    for i in range(1, w):
        s.line(x + i * unit, y, x + i * unit, y + h * unit, '#ffffff', .6)
    for j in range(1, h):
        s.line(x, y + j * unit, x + w * unit, y + j * unit, '#ffffff', .6)
    s.rect(x, y, w * unit, h * unit, 'none', INK, 1.5)


def sails(t, num):
    s = Sheet(700, 320)
    grid(s, 24, 44, 30, 30, 7, '#a9cbe8')
    grid(s, 256, 198, 8, 8, 7, '#f0bd8a')
    s.text(129, 32, t['big'], at='middle', bold=True)
    s.text(284, 188, t['small'], at='middle', bold=True)
    s.text(168, 288, t['cloth'], at='middle')
    s.arrow(326, 149, 372, 149, GREY, 2.5)
    for k in range(4):
        grid(s, 400, 22 + 62 * k, 30, 8, 7, '#d3dfcf')
        grid(s, 626, 46 + 62 * k, 1, 1, 9, '#f0bd8a')
    s.text(505, 56, t['hammock'], at='middle', bold=True)
    s.text(646, 55, t['patch'], size=14, at='start')
    s.text(530, 292, t['four'], at='middle', size=15)
    return s


def strip(t, num):
    s, unit = Sheet(700, 250), 18
    for y, left in ((40, 30), (150, 2)):
        for x, w in ((0, left), (left, 32 - left)):
            s.rect(62 + x * unit, y, w * unit, 46, '#a9cbe8' if w == 30 else '#f0bd8a', INK, 1.5)
            s.text(62 + (x + w / 2) * unit, y + 30, str(w), at='middle', bold=True, size=19)
        s.text(350, y + 74, f'{left} · {32 - left} = {left * (32 - left)}', at='middle')
    s.text(62, 30, '32', size=15, colour=GREY, at='start')
    s.line(88, 25, 638, 25, GREY, 1)
    s.text(62, 114, t['turn'], size=15, colour=GREY, at='start')
    s.text(638, 114, t['keep'], size=15, colour=GREY, at='end')
    return s


def down(t, num):
    s, row = Sheet(700, 340), stair(30, 8)
    for k, (a, b) in enumerate(zip(row, row[1:], strict=False)):
        x, y = 24 + 218 * k, 62 + 76 * k
        s.rect(x, y, 216, 312 - y, (PALE, SAND, '#d3dfcf')[k], INK, 1.5)
        s.text(x + 108, y + 32, f"{a} {t['and']} {b}", at='middle', bold=True, size=21)
        s.text(x + 108, y + 62, f'{a * a + b * b} = {packets(a, b)} · {a * b + 1}', at='middle', size=17)
        if k:
            old = row[k - 1]
            s.path(f'M {x - 50} {y - 88} C {x + 30} {y - 90}, {x + 50} {y - 60}, {x + 50} {y - 22}', 'none', ORANGE, 3)
            s.poly([(x + 43, y - 24), (x + 57, y - 24), (x + 50, y - 8)], fill=ORANGE)
            s.text(x + 66, y - 36, f'4 · {a} − {old} = {partner(old, a)}', size=16, colour=ORANGE, at='start')
    return s


def checks(t, num):
    s, y = Sheet(700, 210), 120
    at = lambda v: 84 + 18.6 * v  # noqa: E731
    s.rect(at(-.5), y - 20, at(7.5) - at(-.5), 40, '#d3dfcf', r=6)
    s.line(at(-3.6), y, at(31.6), y, INK, 2)
    for v in range(-3, 32):
        s.dot(at(v), y, {30: BLUE, 8: INK, 2: ORANGE}.get(v, GREY), 8 if v in (2, 8, 30) else 3.5)
    for v, name in ((0, '0'), (2, 'c = 2'), (8, 'b = 8'), (30, 'a = 30')):
        s.text(at(v) + (20 if v == 8 else 0), y + 42, name, at='middle', bold=True)
    s.path(f'M {at(30)} {y - 14} C {at(24)} {y - 100}, {at(8)} {y - 100}, {at(2) + 3} {y - 14}', 'none', ORANGE, 3)
    s.text(at(18), y - 90, '4 · 8 − 30 = 2', at='middle', colour=ORANGE, bold=True)
    s.line(at(-.5), y + 20, at(-.5), y + 58, GREY, 1.5)
    s.line(at(7.5), y + 20, at(7.5), y + 58, GREY, 1.5)
    s.text(at(-.5), y + 74, t['neg'], size=15)
    s.text(at(7.5), y + 74, t['less'], size=15)
    return s


def two_stairs(t, num):
    s, base = Sheet(700, 300), 232
    for k, v in enumerate(stair(30, 8)):
        x = 44 + 62 * k
        s.rect(x, base - 6 * v, 50, 6 * v, BLUE, opacity=.75)
        s.text(x + 25, base - 6 * v - 9, str(v), at='middle', bold=True)
    for k in range(8):
        x, h = 372 + 38 * k, 180 / 2 ** k
        s.rect(x, base - h, 30, h, ORANGE, opacity=.75)
        if k < 4:
            s.text(x + 15, base - h - 9, ('1', '1/2', '1/4', '1/8')[k], at='middle', bold=True)
    s.line(30, base, 300, base, INK, 2)
    s.line(360, base, 680, base, INK, 2)
    for x, head, foot in ((165, t['whole'], t['ends']), (520, t['halves'], t['never'])):
        s.text(x, base + 26, head, at='middle', bold=True)
        s.text(x, base + 50, foot, at='middle', colour=GREY)
    return s


def method(t, num):
    s = Sheet(700, 222)
    s.road(t['road'], each=2, w=300)
    return s


def draw(lang, t, num):
    for k, make in enumerate((sails, strip, down, checks, two_stairs, method)):
        make(t, num).save(f'{k + 1:02}', lang, t['titles'][k])


both(draw, TEXT)
