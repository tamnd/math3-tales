"""The six pictures of F1 8.5: the yard, the tub in four steps, one litre more each round, the multiples of 3, the remainder and the map."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LARGE, LEVELS, SMALL, STEPS, WET_LEVELS

WATER = '#9cc3e6'
WOOD = '#8a6b45'
TEXT = {
    'en': dict(
        pump='pump', tub='tub', can='the can', small='3 litres', large='5 litres', inn='3 in', outt='5 out', litres='litres in the tub', round='after each round',
        never='4: never', seen="Oliver's numbers", can15='jug of 5', guess='2 litres', smaller='1 litre: smaller than 2', any='amount m', least='d', rest='r: smaller than d',
        boxes=['8.3: one remainder', 'r = m − q · d, smaller than d', '8.2: sums and differences', 'divides both, so each combination', 'No remainder', 'so d divides all that can be made', 'No common divisor is larger', 'since each one divides d',
               'The smallest amount d', 'is the greatest common divisor', 'What can be made', 'the multiples of d, no others'],
        titles=['A pump, a tub below it, a jug of 3 litres and a jug of 5 litres, and a can with marks on its side and a hole near the bottom',
                'The tub in four steps: 3 litres, 6 litres, 9 litres, and 4 litres after the jug of 5 was taken out',
                'The water in the tub goes up by 3, up by 3 and down by 5. After the rounds there are 1, 2, 3 and 4 litres',
                'A line from 0 to 30. The multiples of 3 have large marks, and the numbers of Oliver lie on them. The 4 lies between two marks',
                'A bar of 5 litres measured with 2 litres leaves 1. A bar of m litres measured with d leaves the remainder r',
                'A map: from the remainder comes that d divides everything, from 8.2 that no common divisor is larger. Both lead to the greatest common divisor']),
    'vi': dict(
        pump='máy bơm', tub='chậu', can='cái ca', small='3 lít', large='5 lít', inn='vào 3', outt='ra 5', litres='số lít trong chậu', round='sau mỗi vòng',
        never='4: không bao giờ', seen='các số của Oliver', can15='bình 5 lít', guess='2 lít', smaller='1 lít: nhỏ hơn 2', any='lượng m', least='d', rest='r: nhỏ hơn d',
        boxes=['8.3: có đúng một số dư', 'r = m − q · d, nhỏ hơn d', '8.2: tổng và hiệu', 'chia hết cả hai thì chia hết mọi tổ hợp', 'Không có số dư', 'nên d chia hết mọi lượng đong được', 'Không ước chung nào lớn hơn', 'vì ước chung nào cũng chia hết d',
               'Lượng nhỏ nhất d', 'là ước chung lớn nhất', 'Những gì đong được', 'là các bội của d, không gì khác'],
        titles=['Máy bơm, bên dưới là chậu, một bình 3 lít và một bình 5 lít, và cái ca có vạch bên thành, bị thủng gần đáy',
                'Cái chậu sau bốn bước: 3 lít, 6 lít, 9 lít, rồi 4 lít khi đã múc ra một bình 5 lít',
                'Nước trong chậu tăng 3, tăng 3 rồi giảm 5. Sau các vòng còn 1, 2, 3 và 4 lít',
                'Trục số từ 0 đến 30. Các bội của 3 có vạch lớn, và các số của Oliver nằm ở đó. Số 4 nằm giữa hai vạch',
                'Thanh 5 lít đo bằng 2 lít thì dư 1. Thanh m lít đo bằng d thì còn số dư r',
                'Sơ đồ: từ số dư suy ra d chia hết mọi lượng, từ 8.2 suy ra không có ước chung nào lớn hơn. Hai điều dẫn đến ước chung lớn nhất']),
}


def jug(s, x, y, w, h):
    """A jug without marks that stands at (x, y): a round belly, a neck with a lip, and a handle on the right."""
    def at(u, v):
        return f'{x + u * w:.1f} {y - v * h:.1f}'

    s.path(f'M{at(.8, .92)}C{at(1.3, 1)} {at(1.35, .5)} {at(.95, .36)}', stroke=INK, width=5)
    s.path(f'M{at(.2, 0)}C{at(-.12, .2)} {at(-.08, .6)} {at(.26, .74)}L{at(.24, .92)}L{at(.06, 1.04)}H{x + .8 * w:.1f}L{at(.76, .74)}'
           f'C{at(1.08, .6)} {at(1.12, .2)} {at(.8, 0)}Z', '#e9dcc6', INK, 2.5)


def can(s, x, y, w, h):
    """The can with marks on its side, a hole below the lowest mark, and a handle."""
    s.path(f'M{x + w} {y - h + 12}h12q10 0 10 10v20q0 10 -10 10h-12', stroke=INK, width=5)
    s.path(f'M{x} {y - h}V{y - 5}q{w / 2} 12 {w} 0V{y - h}', '#dfe3e6', INK, 2.5)
    s.ring(x + w / 2, y - h, w / 2, 7, INK, 2.5, '')
    for k in range(4):
        s.line(x + 6, y - 26 - k * 11, x + 20, y - 26 - k * 11, INK, 2)
    s.dot(x + 14, y - 13, INK, 4)


def tub(s, x, y, w, h, level, top=10):
    """A tub for `top` litres with `level` litres in it."""
    s.rect(x + 3, y - h * level / top, w - 6, h * level / top, WATER)
    s.path(f'M{x} {y - h}V{y}H{x + w}V{y - h}', stroke=WOOD, width=5)


def yard(t, num):
    s, y = Sheet(700, 290), 240
    s.line(8, y, 692, y, GREY, 2)
    s.rect(60, 90, 26, 150, '#7f8c93', INK, 1.5)
    s.path('M86 108h52q12 0 12 12v14', stroke='#7f8c93', width=14)
    s.path('M72 90V70L20 42', stroke=INK, width=6)
    s.text(100, 80, t['pump'], at='start', bold=True)
    for k in range(3):
        s.line(150, 146 + k * 12, 150, 151 + k * 12, BLUE, 4)
    s.path(f'M112 180V{y - 3}H290V180', stroke=WOOD, width=6)
    s.text(201, 216, t['tub'], bold=True)
    jug(s, 350, y - 1, 66, 78)
    s.text(383, y - 22, SMALL, bold=True, size=22)
    s.text(386, 270, t['small'], size=15)
    jug(s, 472, y - 1, 82, 100)
    s.text(513, y - 32, LARGE, bold=True, size=22)
    s.text(513, 270, t['large'], size=15)
    can(s, 612, y - 2, 52, 76)
    s.text(641, 270, t['can'], size=15)
    return s


def four_steps(t, num):
    s = Sheet(700, 250)
    for i, (step, level) in enumerate(zip(STEPS, LEVELS, strict=True)):
        x = 26 + i * 172
        s.text(x + 66, 28, t['inn'] if step > 0 else t['outt'], size=17, bold=True)
        if step > 0:
            s.arrow(x + 66, 38, x + 66, 66, BLUE, 3)
        else:
            s.arrow(x + 66, 66, x + 66, 38, ORANGE, 3)
        tub(s, x, 200, 132, 124, level)

        s.text(x + 66, 188, level, bold=True, size=22)
        if i:
            s.arrow(x - 34, 150, x - 8, 150, INK, 2)
    s.text(350, 236, t['litres'], size=15)
    return s


def rounds(t, num):
    s, w, u, x0, y0 = Sheet(700, 340), 46, 26, 80, 280
    for v in range(10):
        s.line(x0, y0 - v * u, x0 + 12.4 * w, y0 - v * u, PALE, 1)
        s.text(x0 - 12, y0 - v * u + 5, v, at='end', size=15)
    s.text(x0 - 40, 26, t['litres'], at='start', size=15)
    level, stops = 0, []
    for i in range(12):
        step = -LARGE if i % 3 == 2 else SMALL
        a, b = (x0 + i * w, y0 - level * u), (x0 + (i + 1) * w, y0 - (level + step) * u)
        s.arrow(*a, *b, ORANGE if step < 0 else BLUE, 2.5)
        level += step
        if i % 3 == 2:
            stops.append((*b, level))
    for x, y, words in stops:
        s.dot(x, y, INK, 11, words)
    s.rect(x0 + 10, y0 + 22, 22, 4, BLUE)
    s.text(x0 + 40, y0 + 30, t['inn'], at='start', size=15)
    s.rect(x0 + 130, y0 + 22, 22, 4, ORANGE)
    s.text(x0 + 160, y0 + 30, t['outt'], at='start', size=15)
    s.dot(x0 + 262, y0 + 24, INK, 8)
    s.text(x0 + 280, y0 + 30, t['round'], at='start', size=15)
    return s


def threes(t, num):
    s, x0, w, y = Sheet(700, 200), 36, 21, 110
    s.arrow(x0 - 16, y, x0 + 30.8 * w, y, GREY, 2)
    for v in range(31):
        x = x0 + v * w
        big = v % 3 == 0
        s.line(x, y - (14 if big else 6), x, y + (14 if big else 6), BLUE if big else GREY, 4 if big else 2)
        if big:
            s.text(x, y + 36, v, bold=True)
    for v in sorted(set(WET_LEVELS)):
        s.dot(x0 + v * w, y - 26, BLUE, 6)
    s.dot(x0 + 13 * w - 14, 40, BLUE, 6)
    s.text(x0 + 13 * w, 46, t['seen'], at='start', size=15)
    s.ring(x0 + 4 * w, y, 9, colour=ORANGE, width=3, dash='')
    s.line(x0 + 4 * w, y - 10, x0 + 4 * w, 50, ORANGE, 2)
    s.text(x0 + 4 * w - 6, 40, t['never'], at='start', bold=True)
    s.text(x0 + 15 * w, 184, f"{t['litres']}: 6x + 15y", size=15)
    return s


def remainder(t, num):
    s, x = Sheet(700, 300), 120
    s.text(x - 14, 46, t['can15'], at='end')
    s.rect(x, 28, 5 * 100, 26, SAND, INK, 1.3, r=4)
    s.text(x + 250, 47, 5, bold=True)
    for k in range(2):
        s.rect(x + k * 200, 62, 200, 26, BLUE, INK, 1.3, r=4, opacity=.35)
        s.text(x + k * 200 + 100, 81, t['guess'])
    s.rect(x + 400, 62, 100, 26, ORANGE, INK, 1.3, r=4, opacity=.55)
    s.text(x + 500, 114, t['smaller'], at='end', bold=True)
    s.line(10, 144, 690, 144, PALE, 2)
    s.text(x - 14, 192, t['any'], at='end')
    s.rect(x, 174, 540, 26, SAND, INK, 1.3, r=4)
    s.text(x + 270, 193, 'm', italic=True, size=18)
    for k in range(4):
        s.rect(x + k * 120, 208, 120, 26, BLUE, INK, 1.3, r=4, opacity=.35)
        s.text(x + k * 120 + 60, 227, t['least'], italic=True, size=18)
    s.rect(x + 480, 208, 60, 26, ORANGE, INK, 1.3, r=4, opacity=.55)
    s.text(x + 540, 260, t['rest'], at='end', bold=True)
    return s


def lies_on(t, num):
    s, b = Sheet(700, 350), t['boxes']

    def box(x, y, w, k, fill='#fff'):
        s.rect(x, y, w, 66, fill, INK, r=9)
        s.text(x + w / 2, y + 28, b[2 * k], bold=True)
        s.text(x + w / 2, y + 51, b[2 * k + 1], size=14)

    box(30, 12, 280, 0, SAND)
    box(390, 12, 280, 1, SAND)
    box(30, 138, 280, 2)
    box(390, 138, 280, 3)
    box(30, 268, 300, 4, '#fbe3cf')
    box(410, 268, 260, 5)
    for x1, y1, x2, y2 in ((170, 82, 170, 134), (530, 82, 530, 134), (170, 208, 170, 264), (450, 208, 290, 264), (336, 301, 406, 301)):
        s.arrow(x1, y1, x2, y2, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((yard, four_steps, rounds, threes, remainder, lies_on), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
