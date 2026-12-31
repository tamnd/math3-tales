"""The six pictures of P1 4.1, drawn from the tables in sums.py."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BIG, BOOK, GRAND, MEAN, first_head, hiccups

BRASS, SKIN = '#c9a24a', '#f0c9a4'
TEXT = {
    'en': dict(
        quiet='90 umbrellas: 0 pennies', rib='6 with a broken rib: 10 pennies', sea='4 lost at sea: 50 pennies',
        at='finger at {}', gram='{} g', left='pull to the left: 90 × 2.6 = {}', right='pull to the right: 6 × 7.4 + 4 × 47.4 = {}', far='distance {}',
        before='the book as it is', after='one line changed: a grand umbrella',
        coin='coin until the first head', hic='hiccups', hooks='hooks added so far', total='sum of the pulls, measured from 0',
        road=[('What can happen?', 'one list of all cases'), ('How much weight?', 'chances, sum 1'), ('Hang them up', 'each at its value'),
              ('The finger', 'value times chance, added'), ('Check the pulls', 'left equals right'), ('Check the far end', 'is the sum finite?')],
        titles=['A hundred small umbrellas in rows. Ninety are grey, six are orange, four are blue',
                'Two brass rods with weights at 0, 10 and 50. With the finger at 0 the rod falls to the right, with the finger at 25 to the left',
                'A level brass rod with the finger at 2.6. The pull to the left is 234, the pull to the right is 234',
                'Two rods. The finger stands at 2.6 on the short one and at 7.6 on the one that goes to 500',
                'Two curves of points over the number of hooks. One stays under the line at 2, the other goes on rising',
                'Six steps from the list of the cases to the check of the far end']),
    'vi': dict(
        quiet='90 chiếc không sao: 0 xu', rib='6 chiếc gãy gọng: 10 xu', sea='4 chiếc bay ra biển: 50 xu',
        at='ngón tay ở {}', gram='{} g', left='sức kéo bên trái: 90 × 2,6 = {}', right='sức kéo bên phải: 6 × 7,4 + 4 × 47,4 = {}', far='cách {}',
        before='cuốn sổ lúc đầu', after='đổi một dòng: chiếc ô sang trọng',
        coin='tung đến mặt ngửa đầu tiên', hic='cơn nấc cụt', hooks='số móc đã cộng', total='tổng các sức kéo, đo từ vạch 0',
        road=[('Điều gì có thể xảy ra?', 'liệt kê mọi trường hợp'), ('Nặng bao nhiêu?', 'các xác suất, tổng là 1'), ('Treo lên thanh', 'mỗi quả ở giá trị của nó'),
              ('Đặt ngón tay', 'nhân với xác suất rồi cộng'), ('Thử sức kéo', 'trái bằng phải'), ('Nhìn ra đầu xa', 'tổng có hữu hạn không?')],
        titles=['Một trăm chiếc ô nhỏ xếp hàng. Chín mươi chiếc màu xám, sáu chiếc màu cam, bốn chiếc màu xanh',
                'Hai thanh đồng treo quả cân ở 0, 10 và 50. Ngón tay ở 0 thì thanh đổ sang phải, ở 25 thì đổ sang trái',
                'Thanh đồng nằm ngang, ngón tay ở 2,6. Sức kéo bên trái là 234, bên phải cũng là 234',
                'Hai thanh. Ngón tay ở 2,6 trên thanh ngắn và ở 7,6 trên thanh dài đến 500',
                'Hai dãy điểm theo số móc. Một dãy nằm dưới vạch 2, dãy kia tăng mãi',
                'Sáu bước, từ liệt kê các trường hợp đến nhìn ra đầu xa']),
}


def umbrella(s, x, y, colour, broken=False):
    s.path(f'M{x - 13} {y}a13 12 0 0 1 26 0q-3.2 -3.5 -6.5 0t-6.5 0t-6.5 0t-6.5 0z', fill=colour)
    s.path(f'M{x} {y - 1}v11q0 4 -5 3', stroke=INK, width=1.6)
    if broken:
        s.line(x + 6, y - 3, x + 15, y - 9, INK, 2)


def finger(s, x, y):
    """A finger whose tip is at (x, y)."""
    s.path(f'M{x - 7} {y + 44}v-36q0 -8 7 -8q7 0 7 8v36z', fill=SKIN, stroke=INK, width=1.5)
    s.path(f'M{x - 3.5} {y + 12}q0 -7 3.5 -7q3.5 0 3.5 7z', fill='#fbe6d3', stroke=INK, width=1)


def weight(s, x, y, grams, words, string=22):
    """A weight on a string below the point (x, y) of the rod. Its area goes with the grams."""
    side = max(12, 4.6 * grams ** .5)
    s.line(x, y, x, y + string, GREY, 1.5)
    s.rect(x - side / 2, y + string, side, side, INK, r=3)
    if side > 30:
        s.text(x, y + string + side / 2 + 5, words, '#fff', size=15, bold=True)
    else:
        s.text(x, y + string + side + 17, words, size=15, bold=True)


def rod(s, x, y, long, at, table, t, num, top=50, tilt=0, step=10, marks=True, strings=None):
    """A rod with marks 0 to top. The finger at the value `at` stays at its place and the rod turns round it."""
    u, a = long / top, radians(tilt)
    fx = x + at * u

    def p(v, up=0):
        d = (v - at) * u
        return fx + d * cos(a) + up * sin(a), y + d * sin(a) - up * cos(a)
    s.poly([p(-top * .025, 0), p(top * 1.03, 0), p(top * 1.03, 9), p(-top * .025, 9)], BRASS, INK, 1.5)
    for v in range(0, top + 1, step):
        s.line(*p(v, 0), *p(v, 9), INK, 1.5)
        if marks:
            s.text(*p(v, 16), num(v), size=14)
    finger(s, fx, y + 1)
    strings = strings or {}
    for v, g in sorted(table.items(), key=lambda r: -strings.get(r[0], 22)):
        weight(s, *p(v), g, t['gram'].format(g), strings.get(v, 22))
    return p


def book(t, num):
    s, k = Sheet(700, 236), 0
    for v, n in BOOK.items():
        for _ in range(n):
            umbrella(s, 32 + 33.5 * (k % 20), 30 + 36 * (k // 20), {0: '#b9b9b9', 10: ORANGE, 50: BLUE}[v], v == 10)
            k += 1
    for x, c, w in ((24, '#b9b9b9', 'quiet'), (232, ORANGE, 'rib'), (478, BLUE, 'sea')):
        s.rect(x, 207, 14, 14, c, r=3)
        s.text(x + 20, 219, t[w], at='start', size=14)
    return s


def offers(t, num):
    s = Sheet(700, 330)
    rod(s, 40, 130, 265, 0, BOOK, t, num, tilt=17, strings={0: 50})
    rod(s, 395, 130, 265, 25, BOOK, t, num, tilt=-17)
    for x, v in ((172, 0), (527, 25)):
        s.text(x, 34, t['at'].format(num(v)), size=17, bold=True)
    s.line(350, 20, 350, 310, PALE, 2)
    # the ink pot under the 90 grams
    s.path('M372 312v-22h12v-8h22v8h12v22z', fill='#fff', stroke=INK, width=2)
    s.rect(374, 298, 42, 13, BLUE)
    return s


def level(t, num):
    s = Sheet(700, 284)
    p = rod(s, 60, 124, 580, float(MEAN), BOOK, t, num)
    x, y = p(float(MEAN))
    s.text(x - 8, 206, t['at'].format(num(float(MEAN))), at='start', bold=True)
    s.arrow(x, 54, p(0)[0], 54, BLUE, 3)
    s.arrow(x, 80, p(10)[0], 80, ORANGE, 3)
    s.arrow(x, 54, p(50)[0], 54, ORANGE, 3)
    s.line(x, 50, x, 92, GREY, 1.5, '4 4')
    s.text(p(0)[0] - 8, 40, t['far'].format(num(float(MEAN))), BLUE, 'middle', 14)
    s.text(p(28)[0], 42, t['far'].format(num(50 - float(MEAN))), ORANGE, 'middle', 14)
    s.text(p(10)[0] + 8, 85, t['far'].format(num(10 - float(MEAN))), ORANGE, 'start', 14)
    s.text(30, 264, t['left'].format(num(90 * float(MEAN), 0)), BLUE, 'start', 16, True)
    s.text(670, 264, t['right'].format(num(sum(w * (v - float(MEAN)) for v, w in BOOK.items() if v), 0)), ORANGE, 'end', 16, True)
    return s


def grand(t, num):
    s, low = Sheet(700, 470), {0: 50, 10: 112}
    s.text(40, 26, t['before'], at='start', bold=True)
    rod(s, 40, 78, 58, float(MEAN), BOOK, t, num, step=50, strings=low)
    s.text(136, 118, t['at'].format(num(float(MEAN))), at='start', size=15)
    s.text(40, 256, t['after'], at='start', bold=True)
    rod(s, 40, 308, 580, float(BIG), GRAND, t, num, top=500, step=50, strings=low)
    s.text(136, 348, t['at'].format(num(float(BIG))), at='start', size=15)
    return s


def sums_(t, num):
    s = Sheet(700, 330)
    p = s.plane(70, 280, 14, (0, 40), (0, 4), step=10, unit_y=60, num=num, numbers=False)
    for i in range(0, 41, 10):
        s.text(*p(i, 0)[:1], 300, num(i), GREY, size=14)
    for j in range(1, 5):
        s.line(*p(0, j), *p(40, j), PALE, 1)
        s.text(58, p(0, j)[1] + 5, num(j), GREY, 'end', 14)
    s.line(*p(0, 2), *p(40, 2), BLUE, 1.5, '6 5')
    for n in range(1, 41):
        s.dot(*p(n, float(first_head(n))), BLUE, 4)
        s.dot(*p(n, hiccups(n)), ORANGE, 4)
    s.text(p(40, 2)[0], p(0, 2)[1] + 24, t['coin'], BLUE, 'end', 16, True)
    s.text(p(28, 0)[0], p(0, 3.35)[1], t['hic'], ORANGE, 'end', 16, True)
    s.text(p(40, 0)[0], 322, t['hooks'], at='end', size=15)
    s.text(84, 30, t['total'], at='start', size=15)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((book, offers, level, grand, sums_, way)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
