"""The seven pictures of D11 2.4, drawn from the bills of sums.py."""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BIG, BILLS, LITTLE, mean

TEXT = {
    'en': dict(
        alice='Alice', oliver='Oliver', add='with', product='the product so far', first='first', then='then', hour='in one hour', tap=['first tap', 'second tap', 'both taps'],
        tub='the whole tub', corner='corner 1',
        road=[('18 orders', 'always 4'), ('A rectangle', 'without its corner'), ('Lend a crown', 'x + 1 for each bill'),
              ('The product 5', 'never moves'), ('The fair till', 'three different ends'), ('The right dress', 'x + 1 or 1/x')],
        titles=['A till. The bills a and b go in on the left, and one bill a + b + ab comes out on the right',
                'Two rows. Alice: 1 and 1/2 make 2, with 1/3 it is 3, with 1/4 it is 4. Oliver: 1/3 and 1/4 make 2/3, with 1/2 it is 3/2, with 1 it is 4',
                'A rectangle of width 3 and height 4/3, cut into the pieces ab, a, b and a corner with the area 1',
                'A staircase from 1 to 5. The steps are times 2, times 3/2, times 4/3 and times 5/4',
                'A number line from 1 to 3 with the three ends 7/4, 2 and 9/4',
                'Three bars: a third of the tub, a sixth of the tub, and together a half',
                'Six steps: 18 orders, a rectangle, lend a crown, the product 5, the fair till, the right dress']),
    'vi': dict(
        alice='Alice', oliver='Oliver', add='với', product='tích đến lúc này', first='trước', then='rồi', hour='trong một giờ', tap=['vòi thứ nhất', 'vòi thứ hai', 'cả hai vòi'],
        tub='cả bồn', corner='góc 1',
        road=[('18 thứ tự', 'lần nào cũng 4'), ('Hình chữ nhật', 'thiếu một góc'), ('Cho vay một đồng', 'mỗi tờ thành x + 1'),
              ('Tích bằng 5', 'luôn đứng yên'), ('Máy công bằng', 'ba kết quả khác nhau'), ('Chiếc áo vừa vặn', 'x + 1 hoặc 1/x')],
        titles=['Một chiếc máy tính tiền. Hai tờ a và b vào bên trái, một tờ a + b + ab ra bên phải',
                'Hai hàng. Alice: 1 với 1/2 được 2, gộp 1/3 được 3, gộp 1/4 được 4. Oliver: 1/3 với 1/4 được 2/3, gộp 1/2 được 3/2, gộp 1 được 4',
                'Hình chữ nhật rộng 3, cao 4/3, cắt thành các mảnh ab, a, b và một góc có diện tích 1',
                'Cầu thang từ 1 đến 5. Các bậc là nhân 2, nhân 3/2, nhân 4/3 và nhân 5/4',
                'Trục số từ 1 đến 3 với ba kết quả 7/4, 2 và 9/4',
                'Ba thanh: một phần ba bồn, một phần sáu bồn, và cộng lại là một nửa',
                'Sáu bước: 18 thứ tự, hình chữ nhật, cho vay một đồng, tích bằng 5, máy công bằng, chiếc áo vừa vặn']),
}


def show(s, x, y, value, size=18, bold=True):
    """A number with its middle at (x, y). A fraction stands with its bar."""
    value = F(value)
    if value.denominator == 1:
        return s.text(x, y + 6, value, size=size, bold=bold)
    s.text(x, y - 5, value.numerator, size=size, bold=bold)
    s.text(x, y + size - 1, value.denominator, size=size, bold=bold)
    return s.line(x - 9 - 3 * (value.numerator > 9), y, x + 9 + 3 * (value.numerator > 9), y, INK, 1.5)


def bill(s, x, y, value, fill='#fff', w=46, opacity=1):
    """A bill with a wavy lower edge, its middle at (x, y)."""
    h = 60
    a, b, c, d = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    wave = ''.join(f'l{-w / 6:.1f} {4 if k % 2 else -4}' for k in range(6))
    shape = f'M{a:.1f} {c:.1f}H{b:.1f}V{d:.1f}{wave}z'
    s.path(shape, '#fff', INK, 1.5)
    if fill != '#fff':
        s.path(shape, fill, None, 1, opacity)
    if isinstance(value, str):
        s.text(x, y + 6, value, bold=True, size=19)
    else:
        show(s, x, y, value)


def machine(t, num):
    s = Sheet(700, 230)
    for y, name in ((70, 'a'), (150, 'b')):
        bill(s, 80, y, name)
        s.arrow(114, y, 232, y + (110 - y) * .5, INK, 2.5)
    s.rect(240, 40, 200, 150, SAND, INK, 2, 14)
    s.rect(266, 62, 148, 44, '#fff', INK, 1.5, 6)
    s.text(340, 91, '+   \u00d7', bold=True, size=24)
    for k in range(4):
        for j in range(2):
            s.add(f'<circle cx="{280 + 40 * k}" cy="{130 + 30 * j}" r="9" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    s.line(440, 120, 470, 120, INK, 6)
    s.line(470, 120, 470, 40, INK, 6)
    s.dot(470, 34, ORANGE, 12)
    s.arrow(448, 160, 528, 160, INK, 2.5)
    bill(s, 600, 160, 'a + b + ab', w=124)
    return s


def orders(t, num):
    s = Sheet(700, 270)
    rows = ((t['alice'], BIG, [F(1), F(1, 2), F(1, 3), F(1, 4)]), (t['oliver'], LITTLE, [F(1, 3), F(1, 4), F(1, 2), F(1)]))
    for r, (name, row, fed) in enumerate(rows):
        y = 66 + 134 * r
        s.text(16, y + 6, name, at='start', bold=True)
        values = [fed[0]] + [now[0] for now in row[1:]]
        for k, v in enumerate(values):
            x = 130 + 176 * k
            bill(s, x, y, v, '#fff' if k < 3 and k == 0 else ORANGE if k == 3 else BLUE, opacity=.25)
            if k < 3:
                s.arrow(x + 32, y, x + 142, y, INK, 2)
                s.text(x + 62, y - 24, t['add'], size=15)
                show(s, x + 94, y - 30, fed[k + 1], 16, False)
    return s


def rectangle(t, num):
    s = Sheet(700, 300)
    u, x, y = 120, 170, 60
    w, h = 2 * u, u / 3
    s.rect(x, y + u, w, h, BLUE, INK, 1.5, 0, .45)
    s.rect(x, y, w, u, BLUE, INK, 1.5, 0, .2)
    s.rect(x + w, y + u, u, h, ORANGE, INK, 1.5, 0, .35)
    s.add(f'<rect x="{x + w}" y="{y}" width="{u}" height="{u}" fill="#fff" stroke="{GREY}" stroke-width="2" stroke-dasharray="6 5"/>')
    s.text(x + w / 2, y + u / 2 + 6, 'a', bold=True, size=20)
    s.text(x + w / 2, y + u + h / 2 + 6, 'ab', bold=True, size=20)
    s.text(x + w + u / 2, y + u + h / 2 + 6, 'b', bold=True, size=20)
    s.text(x + w + u / 2, y + u / 2 + 6, t['corner'], bold=True)
    s.size(x, y + u + h + 16, x + w, y + u + h + 16, 'a = 2')
    s.size(x + w, y + u + h + 16, x + w + u, y + u + h + 16, '1')
    s.size(x - 16, y, x - 16, y + u, '1', gap=-10, at='end')
    s.size(x - 16, y + u, x - 16, y + u + h, 'b = 1/3', gap=-10, at='end')
    s.text(x + (w + u) / 2, 36, 'a + 1 = 3', bold=True)
    s.text(x + w + u + 18, y + (u + h) / 2 + 6, 'b + 1 = 4/3', at='start', bold=True)
    return s


def stairs(t, num):
    s = Sheet(700, 310)
    s.text(16, 24, t['product'], at='start', size=15)
    for k in range(1, 6):
        x, y = 40 + 120 * (k - 1), 282 - 46 * k
        s.rect(x, y, 112, 282 - y, BLUE, INK, 1.5, 0, .1 + .07 * k)
        s.text(x + 56, 268, k, bold=True, size=20)
        if k < 5:
            s.path(f'M{x + 56} {y - 6}C{x + 56} {y - 62} {x + 150} {y - 70} {x + 172} {y - 54}', stroke=ORANGE, width=2.5)
            s.poly([(x + 176, y - 48), (x + 175, y - 61), (x + 164, y - 52)], ORANGE)
            top = BILLS[k - 1] + 1
            s.text(x + 82, y - 70, '\u00d7', bold=True, size=18)
            show(s, x + 102, y - 76, top, 16)
    return s


def fair(t, num):
    s = Sheet(700, 220)

    def at(v):
        return 90 + 520 * float(v - 1) / 2
    s.line(at(1) - 30, 150, at(3) + 30, 150, INK, 2)
    for v in (1, 2, 3):
        s.line(at(v), 142, at(v), 158, INK, 2)
        s.text(at(v), 182, v, bold=True)
    for a, b, c in ((F(2), F(3), F(1)), (F(1), F(3), F(2)), (F(1), F(2), F(3))):
        end = mean(mean(a, b), c)
        x = at(end)
        s.dot(x, 150, ORANGE, 8)
        s.arrow(x, 88, x, 136, ORANGE, 2.5)
        shift = {F(7, 4): -46, F(9, 4): 46}.get(end, 0)
        s.text(x + shift, 30, f'{a}, {b}', bold=True)
        s.text(x + shift, 52, f"{t['then']} {c}", size=15)
        if end.denominator > 1:
            s.line(x + shift, 60, x, 86, ORANGE, 2)
            show(s, x, 184, end, 16)
        else:
            s.line(x, 60, x, 88, ORANGE, 2)
    return s


def tub(t, num):
    s = Sheet(700, 240)
    x, w = 210, 420
    s.text(x + w / 2, 26, t['hour'], size=15)
    parts = ([(0, F(1, 3), BLUE)], [(0, F(1, 6), ORANGE)], [(0, F(1, 3), BLUE), (F(1, 3), F(1, 6), ORANGE)])
    for i, (name, part) in enumerate(zip(t['tap'], parts, strict=True)):
        y = 44 + 56 * i
        s.text(16, y + 24, name, at='start', bold=True)
        s.rect(x, y, w, 38, '#fff', INK, 1.5, 4)
        for start, share, colour in part:
            a = x + w * float(start)
            s.rect(a, y, w * float(share), 38, colour, INK, 1.5, 0, .35)
            s.text(a + w * float(share) / 2, y + 25, str(share), bold=True)
        if i == 2:
            s.text(x + w * .5 + 14, y + 25, '= 1/2', at='start', bold=True)
    s.size(x, 210, x + w, 210, t['tub'], gap=4)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


PICTURES = (machine, orders, rectangle, stairs, fair, tub, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
