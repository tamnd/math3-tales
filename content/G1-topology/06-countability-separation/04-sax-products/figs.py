"""The seven pictures of G1 6.4: a stamp, two strips, one list for pairs, the two clocks, the note of a representative, the road, and the Moore plane."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GROUPS, MOMENT, NOTES, QS, side, turn

DASH = 'stroke-dasharray="7 6"'
TEXT = {
    'en': dict(
        houses='houses (X)', moments='moments (Y)', stamp='the stamp U × V', now='today', later='in 40 years', page1='page m of the houses', page2='page n of the moments',
        roof='the clock on the roof', office='the other clock', only='only (3, −3) is on L', line='L', close='much closer', yes='yes', no='no', window='[3, 4) × [−3, −2)', corner='the pair of a = 0.25', square='in the band of A, outside the band of B',
        beach='the beach', water='over the water', door='the door',
        road=[('A stamp', 'open districts of pairs'), ('One difference', 'Hausdorff passes'), ('Diagonals', 'one book for all pairs'), ('Closed parts only', 'normal and Lindelöf'), ('Two clocks', 'a line of hermits'), ('Too few notes', 'some fence is missing')],
        titles=['A plane with houses to the right and moments upwards. A dashed rectangle stands over the interval U and beside the interval V, with one pair in it',
                'The same house at two moments, each moment in its own dashed strip along the whole street',
                'A table of page pairs with the numbers 1 to 15 along the diagonals. The pair 3 and 2 has the number 8',
                'The falling line L with dashed squares above and to the right of three of its points. Each square meets L only in its lower left corner. The square of 3 is large',
                'Left: the line L with the groups A and B, a band along each group, and four representatives. Right: the square of the moment 0.25 with the representative at 0.3 and -0.2 inside',
                'Six boxes joined by arrows: a stamp, one difference, diagonals, closed parts only, two clocks, too few notes',
                'A half plane over a beach. Two houses have round ponds that touch the beach at their doors, and a point over the water has two small circles around it']),
    'vi': dict(
        houses='nhà (X)', moments='thời điểm (Y)', stamp='con dấu U × V', now='hôm nay', later='40 năm nữa', page1='trang m của các ngôi nhà', page2='trang n của các thời điểm',
        roof='đồng hồ trên nóc', office='đồng hồ kia', only='chỉ (3; −3) nằm trên L', line='L', close='nhìn thật gần', yes='có', no='không', window='[3; 4) × [−3; −2)', corner='cặp của a = 0,25', square='trong dải của A, ngoài dải của B',
        beach='bờ biển', water='trên mặt nước', door='cửa nhà',
        road=[('Con dấu', 'khu mở của các cặp'), ('Khác một chỗ', 'Hausdorff truyền được'), ('Đường chéo', 'một cuốn cho mọi cặp'), ('Chỉ phần đóng', 'chuẩn tắc và Lindelöf'), ('Hai đồng hồ', 'một hàng ẩn sĩ'), ('Thiếu tờ khai', 'thiếu một hàng rào')],
        titles=['Mặt phẳng có các ngôi nhà theo chiều ngang và các thời điểm theo chiều dọc. Hình chữ nhật nét đứt đứng trên khoảng U và cạnh khoảng V, trong đó có một cặp',
                'Cùng một ngôi nhà ở hai thời điểm, mỗi thời điểm nằm trong một dải nét đứt dài bằng cả con phố',
                'Bảng các cặp trang với các số từ 1 đến 15 theo đường chéo. Cặp 3 và 2 mang số 8',
                'Đường thẳng L dốc xuống với những hình vuông ở phía trên bên phải ba điểm của nó. Mỗi hình vuông chỉ gặp L ở góc dưới bên trái. Hình vuông của số 3 là lớn nhất',
                'Bên trái: đường thẳng L với hai nhóm A, B, mỗi nhóm một dải dọc theo nó, và bốn người đại diện. Bên phải: hình vuông của thời điểm 0,25 chứa người đại diện ở 0,3 và -0,2',
                'Sáu ô nối bằng mũi tên: con dấu, khác một chỗ, đường chéo, chỉ phần đóng, hai đồng hồ, thiếu tờ khai',
                'Nửa mặt phẳng phía trên bờ biển. Hai ngôi nhà có những mặt hồ tròn chạm bờ ở cửa nhà, một điểm trên mặt nước có hai vòng tròn nhỏ quanh nó']),
}


def zone(s, x, y, w, h, colour=BLUE, opacity=.14):
    s.rect(x, y, w, h, colour, opacity=opacity)
    s.path(f'M{x} {y}h{w}v{h}h{-w}z', stroke=colour, width=2, extra=DASH)


def slot(s, x, y, size, colour=ORANGE, opacity=.22):
    """A stamp of two slots with its corner at (x, y): the left and the lower edge are solid, the other two are dashed."""
    s.rect(x, y - size, size, size, colour, opacity=opacity)
    s.path(f'M{x} {y - size}h{size}v{size}', stroke=colour, width=2, extra=DASH)
    s.path(f'M{x} {y - size}v{size}h{size}', stroke=colour, width=3.2)


def axes(s, x0, y0, right, top, across, up):
    s.arrow(x0, y0, right, y0, INK, 2)
    s.arrow(x0, y0, x0, top, INK, 2)
    s.text(right, y0 + 26, across, at='end', size=15)
    s.text(x0 + 12, top + 8, up, at='start', size=15)


def small_house(s, x, y, colour=ORANGE):
    s.rect(x - 9, y - 13, 18, 13, colour)
    s.poly([(x - 13, y - 12), (x, y - 25), (x + 13, y - 12)], INK)


def stamp(t, num):
    s = Sheet(700, 300)
    axes(s, 90, 252, 660, 20, t['houses'], t['moments'])
    zone(s, 250, 88, 220, 104)
    for x in (250, 470):
        s.line(x, 192, x, 252, BLUE, 1.2, '3 4')
    for y in (88, 192):
        s.line(90, y, 250, y, BLUE, 1.2, '3 4')
    s.line(250, 252, 470, 252, BLUE, 6)
    s.line(90, 88, 90, 192, BLUE, 6)
    s.text(360, 282, 'U', bold=True, size=18)
    s.text(64, 146, 'V', bold=True, size=18)
    s.dot(400, 128, ORANGE, 7)
    s.text(400, 156, '(x, y)', bold=True)
    s.text(360, 74, t['stamp'], bold=True)
    s.line(400, 252, 400, 166, ORANGE, 1.5, '2 4')
    s.line(90, 128, 392, 128, ORANGE, 1.5, '2 4')
    return s


def strips(t, num):
    s = Sheet(700, 300)
    axes(s, 110, 262, 660, 14, '', '')
    s.text(596, 290, t['houses'], size=15)
    for y, k, name, colour in ((176, 1, 'now', BLUE), (54, 2, 'later', ORANGE)):
        s.rect(110, y, 530, 62, colour, opacity=.16)
        s.line(110, y, 640, y, colour, 2, '7 6')
        s.line(110, y + 62, 640, y + 62, colour, 2, '7 6')
        s.text(98, y + 28, t[name], at='end', size=14)
        s.text(98, y + 48, f'V{"₁₂"[k - 1]}', at='end', bold=True)
        s.dot(330, y + 31, colour, 7)
        s.text(344, y + 37, f'(5, y{"₁₂"[k - 1]})', at='start', bold=True)
        s.text(560, y + 37, f'X × V{"₁₂"[k - 1]}', bold=True)
    s.line(330, 262, 330, 60, GREY, 1.4, '2 4')
    small_house(s, 330, 262, GREY)
    s.text(330, 288, 5, bold=True)
    return s


def diagonals(t, num):
    s = Sheet(700, 276)
    x0, y0, w, h = 226, 58, 62, 40
    for m in range(1, 6):
        s.text(x0 + w * (m - .5), 44, m, bold=True)
        s.text(x0 - 16, y0 + h * (m - .5) + 6, m, bold=True)
    s.text(x0 + w * 2.5, 20, t['page1'], size=15)
    s.text(x0 - 40, y0 + h * 2.5 + 5, t['page2'], at='end', size=14)
    for m in range(1, 6):
        for n in range(1, 6):
            k = turn(m, n)
            shown = m + n <= 6
            eight = (m, n) == (3, 2)
            s.rect(x0 + w * (m - 1), y0 + h * (n - 1), w, h, ORANGE if eight else SAND if shown else '#fff', GREY, 1, opacity=.45 if eight else 1)
            s.text(x0 + w * (m - .5), y0 + h * (n - .5) + 6, k if shown else '...', bold=eight, size=17)
    for d in range(2, 6):
        s.arrow(x0 + w * .5 + 30, y0 + h * (d - 1.5) + 11, x0 + w * .5 + 15, y0 + h * (d - .5) - 9, BLUE, 1.6, head=8)
    return s


def hands(s, x, y, r, back=False):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    for turned, long in ((-.25 if back else .25, .5), (0, .78)):
        s.line(x, y, x + r * long * sin(2 * pi * turned), y - r * long * cos(2 * pi * turned), INK, 2)


def clocks(t, num):
    s = Sheet(700, 430)
    x0, y0, u = 110, 60, 76

    def at(a, b):
        return x0 + u * a, y0 - u * b
    s.arrow(x0 - 60, y0, 684, y0, INK, 2)
    s.arrow(x0, 420, x0, 14, INK, 2)
    s.text(684, y0 - 12, t['roof'], at='end', size=15)
    s.text(x0 + 12, 24, t['office'], at='start', size=15)
    hands(s, 480, 28, 15)
    hands(s, 58, 28, 15, True)
    for k in range(1, 6):
        s.line(at(k, 0)[0], y0 - 5, at(k, 0)[0], y0 + 5, INK, 1.5)
        s.text(at(k, 0)[0], y0 + 24, k, size=15)
        if k < 5:
            s.line(x0 - 5, at(0, -k)[1], x0 + 5, at(0, -k)[1], INK, 1.5)
            s.text(x0 - 14, at(0, -k)[1] + 5, f'−{k}', at='end', size=15)
    for m, size in ((1.4, .7), (4.1, .55), (MOMENT, 1)):
        x, y = at(m, -m)
        slot(s, x, y, u * size, ORANGE if m == MOMENT else GREY, .3 if m == MOMENT else .16)
    a, b = at(-.35, .35), at(4.65, -4.65)
    s.line(*a, *b, BLUE, 3)
    s.text(b[0] + 16, b[1] - 4, t['line'], BLUE, bold=True, size=20)
    for m in (1.4, 2.5, 2.9, MOMENT, 3.1, 3.5, 4.1):
        s.dot(*at(m, -m), ORANGE if m == MOMENT else BLUE, 7 if m == MOMENT else 4.5)
    x, y = at(MOMENT, -MOMENT)
    s.text(x - 14, y + 20, f'({MOMENT}, −{MOMENT})' if t['yes'] == 'yes' else f'({MOMENT}; −{MOMENT})', at='end', bold=True)
    s.text(x + u + 14, y - u / 2 + 5, t['window'], at='start', bold=True, size=15)
    s.text(x + u + 14, y - u / 2 + 28, t['only'], at='start', size=15)
    return s


def note(t, num):
    s = Sheet(700, 372)
    x0, y0, u = 40, 52, 122

    def at(a, b):
        return x0 + u * a, y0 - u * b
    s.line(*at(-.15, .15), *at(2.5, -2.5), INK, 1.6)
    s.text(*[v + d for v, d in zip(at(2.5, -2.5), (14, 4), strict=True)], 'L', bold=True, size=18)
    for name, colour, below in (('A', ORANGE, 5), ('B', BLUE, 12)):
        a, b = (float(v) for v in GROUPS[name])
        steps = [a + (b - a) * k / 60 for k in range(1, 60)]
        sizes = [float(side(name, x)) for x in steps]
        # The band of a group is the union of the stamps of its moments, drawn as one shape: the upper right corners, and back along L.
        band = [at(a, -a), *(at(x + r, -x + r) for x, r in zip(steps, sizes, strict=True)), at(b, -b)]
        s.poly(band, colour, opacity=.3)
        p, q = at(a, -a), at(b, -b)
        s.line(p[0] - below, p[1] + below, q[0] - below, q[1] + below, colour, 6)
        middle = .25 if name == 'A' else 1.25
        x, y = at(middle, -middle)
        s.text(x - 36, y + 30, name, colour, bold=True, size=20)
    names = '₁₂₃₄'
    for k, (p, q) in enumerate(QS):
        x, y = at(float(p), float(q))
        s.dot(x, y, INK, 4.5)
        answers = ', '.join(f'{n}: {t["yes"] if NOTES[n][k] else t["no"]}' for n in 'AB')
        if k < 3:
            s.text(x + 18, y - 8, f'q{names[k]}  {answers}', at='start', size=14)
        else:
            s.text(x - 34, y + 22, f'q{names[k]}  {answers}', at='end', size=14)
    a = .25
    r = float(side('A', a))
    zx, zy, size = 470, 262, 176
    s.rect(404, 22, 284, 322, 'none', GREY, 1.2, r=8)
    s.text(546, 46, t['close'], bold=True)
    slot(s, zx, zy, size, ORANGE, .2)
    s.rect(zx, zy - size, size, size, BLUE, opacity=.1)
    s.line(zx - 36, zy - 36, zx + 36, zy + 36, INK, 1.6)
    s.dot(zx, zy, ORANGE, 7)
    q = [zx + size * (float(QS[0][0]) - a) / r, zy - size * (float(QS[0][1]) + a) / r]
    s.dot(*q, INK, 5)
    s.text(q[0], q[1] - 16, f'q₁ = ({num(.3, 1)}, −{num(.2, 1)})' if t['yes'] == 'yes' else f'q₁ = ({num(.3, 1)}; −{num(.2, 1)})', size=15)
    s.text(zx + 50, zy + 28, t['corner'], at='start', size=14)
    s.text(546, 330, t['square'], size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def moore(t, num):
    s = Sheet(700, 290)
    base = 236
    s.rect(20, 18, 660, base - 18, BLUE, opacity=.06)
    s.line(20, base, 680, base, INK, 3)
    s.text(676, base + 28, t['beach'], at='end', size=15)
    for x, radii in ((170, (84, 46)), (400, (62,))):
        for r in radii:
            s.add(f'<circle cx="{x}" cy="{base - r}" r="{r}" fill="{BLUE}" fill-opacity=".13" stroke="{BLUE}" stroke-width="2" {DASH}/>')
        s.dot(x, base, ORANGE, 7)
        s.path(f'M{x - 9} {base + 26}v-10h18v10z', ORANGE, INK, 1)
        s.poly([(x - 13, base + 17), (x, base + 7), (x + 13, base + 17)], INK)
    for r in (44, 24):
        s.add(f'<circle cx="570" cy="104" r="{r}" fill="{ORANGE}" fill-opacity=".13" stroke="{ORANGE}" stroke-width="2" {DASH}/>')
    s.dot(570, 104, INK, 5)
    s.text(570, 176, t['water'], size=15)
    s.text(170, 284, 'a', bold=True)
    s.text(400, 284, 'b', bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((stamp, strips, diagonals, clocks, note, road, moore), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
