"""The six pictures of A2 4.4, drawn from the plates in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ASK, ORDER, SHEAR, W2, T, U, W, apply, asks, plate, shuffled

GREEN = '#3f7f5f'
SLAT = '#e6d6b0'
TEXT = {
    'en': dict(
        sep=', ', room='the room', answer='the answer to', polished='the polished machine', shear='the other machine',
        fu='rods of U', fw='rods of W', need='taken from U', needw='taken from W', a='A: the room by itself', b='B: what W asks of U', z='zeros: U never asks W', d='D: the others among themselves',
        good='slats along the room', bad='slats along (1, 0)', start='before', after='after a beat',
        road=[('Rods', 'first those of the room'), ('Zeros', 'U never asks W'), ('B', 'what the others ask'), ('Slats', 'D, the quotient operator'),
              ('Volume', 'det A times det D'), ('Two factors', 'eigenvalues piece by piece')],
        titles=['A plane with the line along (1, 1): the rod u goes to 3u on the line, the rod w goes to u + w beside it',
                'Three circles e1, e2, e3 with arrows for who asks whom, and beside them the plate with the rows 6 4 5, 0 1 2, 0 0 3',
                'A square cut by a cross: A at the upper left, B at the upper right, zeros at the lower left, D at the lower right',
                'Two planes with rods before and after a beat: on the left two lines stay, on the right only the line along (1, 0)',
                'Two planes with slanted and with level slats, each with two marks before and after a beat',
                'Six boxes: rods, zeros, B, slats, volume, two factors']),
    'vi': dict(
        sep='; ', room='căn phòng', answer='kết quả của', polished='máy vừa đánh bóng', shear='cỗ máy kia',
        fu='các thanh của U', fw='các thanh của W', need='lấy từ U', needw='lấy từ W', a='A: riêng căn phòng', b='B: W nhờ U bao nhiêu', z='toàn số 0: U không nhờ W', d='D: các thanh còn lại với nhau',
        good='nan theo căn phòng', bad='nan theo (1; 0)', start='trước', after='sau một nhịp',
        road=[('Các thanh', 'của phòng lên trước'), ('Số 0', 'U không nhờ W'), ('B', 'các thanh khác nhờ U'), ('Nan mành', 'D, toán tử thương'),
              ('Thể tích', 'det A nhân det D'), ('Hai thừa số', 'trị riêng từng phần')],
        titles=['Mặt phẳng với đường thẳng theo (1; 1): thanh u sang 3u trên đường ấy, thanh w sang u + w ở bên cạnh',
                'Ba vòng tròn e1, e2, e3 với mũi tên cho biết ai nhờ ai, bên cạnh là tấm biển có các hàng 6 4 5, 0 1 2, 0 0 3',
                'Hình vuông bị một chữ thập chia bốn: A ở trên bên trái, B ở trên bên phải, số 0 ở dưới bên trái, D ở dưới bên phải',
                'Hai mặt phẳng với các thanh trước và sau một nhịp: bên trái có hai đường ở lại, bên phải chỉ có đường theo (1; 0)',
                'Hai mặt phẳng, một có nan nghiêng, một có nan nằm ngang, mỗi mặt có hai vết phấn trước và sau một nhịp',
                'Sáu ô: các thanh, số 0, B, nan mành, thể tích, hai thừa số']),
}


def name(t, v):
    return '(' + t['sep'].join(str(x).replace('-', '\u2212') for x in v) + ')'


def minus(v):
    return str(v).replace('-', '\u2212')


def band(s, a, b, c, d, colour, width):
    s.path(f'M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}', stroke=colour, width=width, extra='stroke-opacity=".25"')


def the_room(t, num):
    s = Sheet(700, 370)
    p = s.plane(210, 320, 80, (-1, 4), (0, 3), num=minus)
    band(s, *p(-.35, -.35), *p(3.55, 3.55), BLUE, 12)
    s.arrow(*p(0, 0), *p(*apply(T, U)), BLUE, 3)
    s.arrow(*p(0, 0), *p(*U), INK, 4)
    s.arrow(*p(0, 0), *p(*W), ORANGE, 4)
    s.arrow(*p(0, 0), *p(*apply(T, W)), ORANGE, 2.5, '7 5')
    s.arrow(*p(*W), *p(*apply(T, W)), GREY, 2, '3 5')
    s.text(p(1, 1)[0] + 12, p(1, 1)[1] + 16, 'u', at='start', bold=True, italic=True, size=19)
    s.text(p(3, 3)[0] + 14, p(3, 3)[1] + 14, '3u', at='start', bold=True, italic=True, size=19)
    s.text(p(0, 1)[0] - 14, p(0, 1)[1] - 8, 'w', at='end', bold=True, italic=True, size=19)
    s.text(p(1, 2)[0], p(1, 2)[1] - 32, 'u + w', bold=True, italic=True, size=19)
    s.text(p(1, 2)[0], p(1, 2)[1] - 12, f"{t['answer']} w", size=14)
    s.text(p(3.6, 3)[0], p(3, 2.35)[1], t['room'], at='start', size=16)
    return s


def who_asks(t, num):
    s = Sheet(700, 290)
    at = [(80, 210), (190, 60), (300, 210)]
    r = 28
    for j in range(3):
        for i in sorted(asks(ASK, j) - {j}):
            (x, y), (a, b) = at[j], at[i]
            q = ((a - x) ** 2 + (b - y) ** 2) ** .5
            s.arrow(x + (a - x) / q * (r + 3), y + (b - y) / q * (r + 3), a - (a - x) / q * (r + 5), b - (b - y) / q * (r + 5), GREY, 3)
    for j, (x, y) in enumerate(at):
        s.dot(x, y, (ORANGE, GREEN, BLUE)[j], r)
        s.text(x, y + 7, f'e{j + 1}', 'white', bold=True, size=19)
    new = shuffled(ASK, ORDER)
    x0, y0, w, h = 440, 72, 66, 52
    for i in range(3):
        for j in range(3):
            c = (BLUE, ORANGE, GREEN)[j]
            zero = i > j
            s.cell(x0 + j * w, y0 + i * h, w, h, new[i][j], PALE if zero else c, .9 if zero else .2, bold=zero)
        s.text(x0 - 26, y0 + i * h + 33, f'e{ORDER[i] + 1}', bold=True)
        s.text(x0 + (i + .5) * w, y0 - 14, f'e{ORDER[i] + 1}', bold=True)
    s.path(f'M{x0} {y0 + h}H{x0 + w}V{y0 + 2 * h}H{x0 + 2 * w}V{y0 + 3 * h}', stroke=INK, width=3)
    return s


def blocks(t, num):
    s = Sheet(700, 340)
    x, y, a, b, h, k = 130, 50, 210, 330, 100, 150
    for X, Y, w, q, words, c, o in ((x, y, a, h, t['a'], BLUE, .25), (x + a, y, b, h, t['b'], SAND, .6), (x, y + h, a, k, t['z'], PALE, .5), (x + a, y + h, b, k, t['d'], ORANGE, .25)):
        s.rect(X, Y, w, q, c, 'none', 0, 0, o)
        letter = words.split(':')[0] if len(words.split(':')[0]) == 1 else '0'
        s.text(X + w / 2, Y + q / 2 + 2, letter, bold=True, size=30)
        s.text(X + w / 2, Y + q / 2 + 30, words.split(': ', 1)[1], size=15)
    s.rect(x, y, a + b, h + k, 'none', INK, 2, 0)
    s.line(x + a, y, x + a, y + h + k, INK, 2)
    s.line(x, y + h, x + a + b, y + h, INK, 2)
    s.text(x + a / 2, y - 14, t['fu'], size=16)
    s.text(x + a + b / 2, y - 14, t['fw'], size=16)
    s.text(x - 12, y + h / 2 + 5, t['need'], at='end', size=16)
    s.text(x - 12, y + h + k / 2 + 5, t['needw'], at='end', size=16)
    return s


def two_machines(t, num):
    s = Sheet(700, 360)
    for x0, m, words, keep, rods in ((170, T, t['polished'], (U, W2), (U, W2, (1, 0), W)), (520, SHEAR, t['shear'], ((1, 0),), ((1, 0), W, (-2, 1), (1, -2)))):
        p = s.plane(x0, 200, 48, (-3, 3), (-3, 3), num=minus, numbers=False)
        for v in keep:
            q = 3 / max(map(abs, v))
            band(s, *p(-q * v[0], -q * v[1]), *p(q * v[0], q * v[1]), GREEN, 10)
        for v in rods:
            stay = v in keep
            s.arrow(*p(0, 0), *p(*apply(m, v)), GREEN if stay else ORANGE, 2.5, '' if stay else '6 4')
            if not stay:
                s.line(*p(*v), *p(*apply(m, v)), GREY, 2, '2 4')
        for v in rods:
            s.arrow(*p(0, 0), *p(*v), INK, 3.2)
        s.text(x0, 20, words, bold=True, size=16)
    return s


def slats(t, num):
    s = Sheet(700, 385)
    for x0, d, words, two in ((40, U, t['good'], (W, (1, 2))), (400, (1, 0), t['bad'], (W, (1, 1)))):
        p = s.plane(x0 + 10, 320, 52, (0, 5), (0, 5), step=1, num=minus)
        for k in range(6):
            if d == (1, 0):
                s.line(*p(0, k), *p(5, k), SLAT, 7)
            else:
                s.line(*p(0, k), *p(5 - k, 5), SLAT, 7)
                if k:
                    s.line(*p(k, 0), *p(5, 5 - k), SLAT, 7)
        for k, v in enumerate(two):
            c = (BLUE, ORANGE)[k]
            a = apply(T, v)
            s.arrow(*p(*v), *p(v[0] + .93 * (a[0] - v[0]), v[1] + .93 * (a[1] - v[1])), c, 2.5)
            s.ring(*p(*v), 7, colour=c, width=3)
        for k, v in enumerate(two):
            s.dot(*p(*apply(T, v)), (BLUE, ORANGE)[k], 8)
        if apply(T, two[0]) == two[1]:  # the start of the orange mark would lie under the blue end
            s.ring(*p(*two[1]), 13, colour=ORANGE, width=3)
        s.text(x0 + 140, 24, words, bold=True, size=16)
    s.ring(230, 372, 6, colour=GREY, width=3)
    s.text(244, 377, t['start'], at='start', size=15)
    s.dot(350, 372, GREY, 7)
    s.text(364, 377, t['after'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert plate(T, (U, W)) == ((3, 1), (0, 1))
    for k, (make, title) in enumerate(zip((the_room, who_asks, blocks, two_machines, slats, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{k:02}', lang, title)


both(draw, TEXT)
