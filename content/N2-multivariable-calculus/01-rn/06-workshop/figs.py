"""The seven pictures of the workshop of N2 Chapter 1, drawn from the numbers in sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import GLASSES, HUTS, longest, oval, pull

TEXT = {
    'en': dict(
        pin='pin', string='string, 10 cm', glass='glass {}', allowed='6 may stay', now='now: 13', hidden='?', before='before', after='after',
        crow='the crow: 10 cm', mule='the mule: 7', direct='6 cm', out='pour out 7',
        titles=['A kitchen table with four glasses, a string between two pins, and an old shirt with a circle on it. A mule looks in at the window',
                'Two pins 6 centimetres apart on squared paper, with a slack string of 10 centimetres between them and a pencil that pulls it tight',
                'A circle on a cloth with an arrow of length 1 in it, and beside it an empty frame with a question mark',
                'Four glasses with 1, 3, 4 and 5 spoonfuls, 13 in all, and a note that 7 go out and 6 may stay',
                'Left an oval round two pins, 10 centimetres wide and 8 high. Right a rectangle of 5 times 4 dots between two huts',
                'A circle with two arrows at a right angle, and a long leaning oval with the same arrows of the lengths 2.414 and 0.414',
                'A window with a white field behind it. Three posts of a fence are seen, each paler than the one before']),
    'vi': dict(
        pin='đinh ghim', string='sợi dây, 10 cm', glass='cốc {}', allowed='được giữ lại: 6', now='đang có: 13', hidden='?', before='trước', after='sau',
        crow='con quạ: 10 cm', mule='con la: 7', direct='6 cm', out='đổ đi 7',
        titles=['Bàn bếp có bốn cái cốc, một sợi dây giữa hai đinh ghim và chiếc áo thun cũ có vẽ hình tròn. Một con la ngó vào qua cửa sổ',
                'Hai đinh ghim cách nhau 6 xăng-ti-mét trên giấy kẻ ô, giữa hai đinh là sợi dây 10 xăng-ti-mét và cây bút chì kéo dây căng ra',
                'Hình tròn trên vải với một mũi tên dài 1, bên cạnh là khung trống có dấu hỏi',
                'Bốn cái cốc đựng 1, 3, 4 và 5 thìa nước, tất cả 13 thìa, và lời ghi: đổ đi 7, được giữ lại 6',
                'Bên trái: hình bầu dục quanh hai đinh ghim, rộng 10 và cao 8 xăng-ti-mét. Bên phải: hình chữ nhật 5 nhân 4 chấm giữa hai căn nhà gỗ',
                'Đường tròn với hai mũi tên vuông góc, và hình bầu dục dài, nghiêng, với hai mũi tên ấy dài 2,414 và 0,414',
                'Cửa sổ nhìn ra cánh đồng trắng xóa. Thấy ba cây cọc rào, cây sau mờ hơn cây trước']),
}
CIRCLE = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 4)]


def glass(s, x, y, spoons, unit=14, w=54, h=92):
    """A glass whose foot stands at (x, y), with so many spoonfuls in it."""
    def wide(up):
        return w / 2 * (.78 + .22 * up / h)
    top = spoons * unit
    s.poly([(x - wide(0), y), (x - wide(top), y - top), (x + wide(top), y - top), (x + wide(0), y)], BLUE, opacity=.4)
    s.poly([(x - wide(h), y - h), (x - wide(0), y), (x + wide(0), y), (x + wide(h), y - h)], 'none', INK, 2.5, closed=False)


def table(t, num):
    s = Sheet(700, 300)
    s.rect(430, 18, 180, 120, '#eef3f7', INK, 3), s.line(520, 18, 520, 138, INK, 2)
    # the mule looks in: two ears, a long face and a pale muzzle, cut off by the sill
    for x, lean in ((456, -10), (488, 10)):
        s.path(f'M{x - 7} 66 C{x - 10 + lean} 52 {x - 5 + lean} 36 {x + lean} 24 C{x + 8 + lean} 38 {x + 9 + lean} 54 {x + 7} 66 Z', GREY, INK, 2)
    s.path('M447 70 C452 56 492 56 497 70 C496 92 488 112 490 138 L454 138 C456 112 448 92 447 70 Z', GREY, INK, 2)
    s.path('M455 118 C464 110 480 110 489 118 L490 137 L454 137 Z', SAND)
    for x in (459, 485):
        s.dot(x, 82, INK, 3)
    for x in (465, 479):
        s.dot(x, 126, INK, 2)
    s.rect(20, 212, 660, 16, SAND, INK, 2), s.line(56, 228, 48, 292, INK, 5), s.line(644, 228, 652, 292, INK, 5)
    for k, n in enumerate(GLASSES):
        glass(s, 70 + 66 * k, 211, n, unit=12, w=48, h=80)
    # two pins in a board, with a string
    s.rect(330, 200, 130, 12, '#d8b98a', INK, 1.5)
    for x in (350, 440):
        s.line(x, 200, x, 180, INK, 2), s.dot(x, 177, ORANGE, 6)
    s.path('M350 184 C372 206 418 206 440 184', 'none', ORANGE, 2.5)
    # the shirt hangs over the edge
    s.path('M540 205 C552 216 578 216 590 205 L612 210 L640 240 L622 256 L609 243 L609 296 L521 296 L521 243 L508 256 L490 240 L518 210 Z', '#ffffff', INK, 2)
    s.ring(565, 256, 21, 21, ORANGE, 2.5, '')
    return s


def paper(s, x0, y0, u, across, up):
    for i in range(across + 1):
        s.line(x0 + u * i, y0, x0 + u * i, y0 - u * up, PALE, 1.2)
    for j in range(up + 1):
        s.line(x0, y0 - u * j, x0 + u * across, y0 - u * j, PALE, 1.2)


def string(t, num):
    s = Sheet(700, 300)
    u = 42
    paper(s, 98, 276, u, 12, 6)

    def at(x, y):
        return 98 + u * (x + 3), 234 - u * y
    tip = at(*oval(62))
    s.line(*at(0, 0), *tip, ORANGE, 3), s.line(*tip, *at(6, 0), ORANGE, 3)
    for x in (0, 6):
        s.dot(*at(x, 0), INK, 7)
        s.text(at(x, 0)[0] + (-14 if x == 0 else 14), at(x, 0)[1] + 22, t['pin'], at='end' if x == 0 else 'start', size=15)
    s.size(*at(0, 0), *at(6, 0), t['direct'], gap=18)
    # the pencil
    x, y = tip
    s.poly([(x, y), (x + 4, y - 17), (x + 15, y - 9)], '#f0d9b5', INK, 1.5)
    s.poly([(x + 4, y - 17), (x + 15, y - 9), (x + 49, y - 59), (x + 38, y - 67)], SAND, INK, 1.5)
    s.text(at(1.2, 1.9)[0] - 30, at(1.2, 1.9)[1] - 10, t['string'], ORANGE, at='end', bold=True)
    return s


def cloth(t, num):
    s = Sheet(700, 300)
    cx, cy, u = 165, 160, 92
    s.rect(cx - 125, cy - 115, 250, 230, '#ffffff', GREY, 1.5), s.line(cx - 125, cy - 115, cx + 125, cy - 115, GREY, 6), s.line(cx - 125, cy + 115, cx + 125, cy + 115, GREY, 6)
    s.line(cx - 112, cy, cx + 112, cy, PALE, 1.5), s.line(cx, cy - 106, cx, cy + 106, PALE, 1.5)
    s.ring(cx, cy, u, u, ORANGE, 3, '')
    s.arrow(cx, cy, cx + u * math.cos(math.radians(30)), cy - u * math.sin(math.radians(30)), INK, 4, head=14)
    s.arc(cx, cy, 34, 0, 30, INK, 1.5), s.text(cx + 50, cy - 9, '30°', size=14)
    s.text(cx, 30, t['before'], bold=True), s.text(500, 30, t['after'], bold=True)
    s.arrow(318, 54, 360, 54, GREY, 4, head=12)
    s.rect(375, cy - 115, 250, 230, '#f6f1e6', GREY, 1.5), s.text(500, cy + 22, t['hidden'], GREY, size=64, bold=True)
    return s


def glasses(t, num):
    s = Sheet(700, 250)
    s.line(60, 196, 640, 196, INK, 3)
    for k, n in enumerate(GLASSES):
        x = 130 + 105 * k
        glass(s, x, 194, n, unit=20, w=70, h=130)
        s.text(x, 222, t['glass'].format(k + 1), GREY, size=15), s.text(x, 194 - 20 * n - 8, num(n), size=17, bold=True)
    s.text(600, 88, t['now'], at='middle', bold=True), s.text(600, 120, t['out'], ORANGE, bold=True), s.text(600, 152, t['allowed'], size=14)
    return s


def inns(t, num):
    s = Sheet(700, 330)
    u = 30

    def at(x, y):
        return 92 + u * (x + 2), 176 - u * y
    paper(s, 62, 326 - 30, u, 12, 8)
    s.poly([at(*oval(a)) for a in range(0, 360, 4)], 'none', ORANGE, 3)
    s.line(*at(0, 0), *at(3, 4), INK, 2), s.line(*at(3, 4), *at(6, 0), INK, 2), s.line(*at(3, 0), *at(3, 4), GREY, 2, dash='5 5'), s.line(*at(0, 0), *at(6, 0), GREY, 2)
    for x in (0, 6):
        s.dot(*at(x, 0), INK, 6)
    for (x, y), word in (((1.1, 2.3), 5), ((4.9, 2.3), 5), ((3.35, 1.3), 4), ((1.5, -.65), 3), ((4.5, -.65), 3)):
        s.text(*at(x, y), num(word), size=16, bold=True)
    s.text(at(3, 0)[0], 34, t['crow'], ORANGE, bold=True)
    v = 46

    def to(x, y):
        return 464 + v * x, 248 - v * y
    for i in range(5):
        s.line(*to(i, -.6), *to(i, 3.6), PALE, 1.4)
    for j in range(4):
        s.line(*to(-.6, j), *to(4.6, j), PALE, 1.4)
    for q, dx, dy in zip(HUTS, (-25, 25), (14, -12), strict=True):
        x, y = to(*q)[0] + dx, to(*q)[1] + dy
        s.poly([(x - 11, y + 10), (x - 11, y - 5), (x, y - 16), (x + 11, y - 5), (x + 11, y + 10)], SAND, INK, 2)
    for i in range(5):
        for j in range(4):
            s.dot(*to(i, j), BLUE, 6)
    s.text(to(2, 0)[0], 34, t['mule'], BLUE, bold=True)
    return s


def square(t, num):
    s = Sheet(700, 250)
    u = 66
    angle, most = longest(2)
    first = [math.cos(math.radians(angle)), math.sin(math.radians(angle))]
    second = [-first[1], first[0]]
    for cx, rule, name in ((140, lambda x, y: (x, y), 'before'), (455, lambda x, y: pull(2, x, y), 'after')):
        def at(x, y, cx=cx, rule=rule):
            a, b = rule(x, y)
            return cx + u * a, 142 - u * b
        s.poly([at(*q) for q in CIRCLE], ORANGE, ORANGE, 2.5, opacity=.16)
        s.arrow(*at(0, 0), *at(*first), BLUE, 4, head=13), s.arrow(*at(0, 0), *at(*second), INK, 4, head=11 if name == 'before' else 10)
        s.text(cx, 28, t[name], bold=True)
    s.text(455 + 168, 142 - 72, num(most, 3), BLUE, bold=True), s.text(455 + 2, 142 - 40, num(1 / most, 3), at='middle', bold=True)
    s.text(140 + 44, 142 - 72, num(1), BLUE, at='start', bold=True), s.text(140 - 72, 142 - 30, num(1), at='end', bold=True)
    s.arrow(262, 142, 292, 142, GREY, 4, head=12)
    return s


def window(t, num):
    s = Sheet(700, 290)
    s.rect(150, 20, 400, 230, '#f7f8f8', INK, 5)
    for x, y, h, shade in ((215, 236, 92, '#8c8c8c'), (300, 218, 74, '#b9bcbd'), (372, 205, 58, '#dadddd')):
        s.rect(x - 7, y - h, 14, h, shade, r=3)
    s.line(215, 168, 300, 164, '#a9acad', 5), s.line(300, 164, 372, 163, '#cfd2d2', 4), s.line(372, 163, 420, 162, '#e6e8e8', 3)
    s.line(350, 20, 350, 250, INK, 4), s.line(150, 120, 550, 120, INK, 4)
    s.rect(134, 250, 432, 14, SAND, INK, 2)
    s.text(470, 196, t['hidden'], '#b9bcbd', size=40, bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((table, string, cloth, glasses, inns, square, window)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
