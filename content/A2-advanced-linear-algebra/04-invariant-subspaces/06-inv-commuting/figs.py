"""The six pictures of A2 4.6, drawn from the plates in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import CRANK, GOOD, LEVER, MARK, PUSH, STRETCH, apply

GREEN = '#3f7f5f'
WOOD = '#c99b5f'
TEXT = {
    'en': dict(
        sep=', ', lever='lever', crank='crank', push='push', stretch='stretch', floor=('the floor: the lever', 'leaves it alone'), also='the lever stretches only along this line',
        pairs=['lever and crank', 'push and double push', 'push and stretch'], yes='they commute', no='they do not commute',
        shares=['side by side', 'only nested', 'nested in the same way'],
        road=[('ST = TS', 'no mark tells the order'), ('Eigenspaces', 'rooms of the other'), ('In the room', 'one rod for both'), ('Close, go on', 'one set of cupboards'),
              ('Diagonalizable', 'cupboards side by side'), ('A caution', 'a shared flag: not enough')],
        titles=['A square of arrows from (1, 0, 1) to (0, 1, 6): above through (1, 0, 2) with the lever first, below through (0, 1, 3) with the crank first; Oliver and Alice stand beside the two ways',
                'A plane with two paths from (0, 1): through (1, 1) to (1, 2), and through (0, 2) to (2, 2)',
                'Space with the floor as a pale plane: a mark u on it and its answer Tu on it too; a vertical line through the lamp',
                'The floor from above with the lines of (1, 1) and (1, −1), and the rod (1, 0), which goes to (0, 1)',
                'Three groups of cupboards: three side by side for lever and crank, two nested for push and double push, and two nested in the same way for push and stretch, which do not commute',
                'Six boxes: ST = TS, eigenspaces, in the room, close and go on, diagonalizable, a caution']),
    'vi': dict(
        sep='; ', lever='cần gạt', crank='tay quay', push='đẩy', stretch='kéo giãn', floor=('mặt sàn: cần gạt', 'để yên'), also='cần gạt chỉ kéo giãn theo đường này',
        pairs=['cần gạt và tay quay', 'đẩy và đẩy đôi', 'đẩy và kéo giãn'], yes='giao hoán', no='không giao hoán',
        shares=['đặt cạnh nhau', 'chỉ lồng vào nhau', 'cũng lồng y như thế'],
        road=[('ST = TS', 'không biết ai làm trước'), ('Không gian riêng', 'phòng của máy kia'), ('Ở trong phòng', 'một thanh cho cả hai'), ('Đóng, làm tiếp', 'chung một bộ tủ'),
              ('Chéo hóa được', 'các tủ đặt cạnh nhau'), ('Lưu ý', 'chung một cờ: chưa đủ')],
        titles=['Hình vuông mũi tên từ (1; 0; 1) đến (0; 1; 6): đường trên qua (1; 0; 2), gạt trước; đường dưới qua (0; 1; 3), quay trước; Oliver và Alice đứng cạnh hai con đường',
                'Mặt phẳng với hai con đường từ (0; 1): qua (1; 1) đến (1; 2), và qua (0; 2) đến (2; 2)',
                'Không gian với mặt sàn là một mặt phẳng nhạt màu: vết phấn u ở trên sàn và Tu cũng ở trên sàn; một đường thẳng đứng đi qua đèn',
                'Mặt sàn nhìn từ trên xuống với hai đường thẳng của (1; 1) và (1; −1), và thanh (1; 0) sang (0; 1)',
                'Ba nhóm tủ: ba tủ đặt cạnh nhau cho cần gạt và tay quay, hai tủ lồng nhau cho đẩy và đẩy đôi, và hai tủ lồng y như thế cho đẩy và kéo giãn, hai máy không giao hoán',
                'Sáu ô: ST = TS, không gian riêng, ở trong phòng, đóng rồi làm tiếp, chéo hóa được, lưu ý']),
}


def minus(v):
    return str(v).replace('-', '\u2212')


def name(t, v):
    return '(' + t['sep'].join(minus(x) for x in v) + ')'


def band(s, a, b, c, d, colour, width):
    s.path(f'M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}', stroke=colour, width=width, extra='stroke-opacity=".25"')


def two_ways(t, num):
    s = Sheet(700, 330)
    box = {}
    for key, v, x, y in (('a', MARK, 170, 165), ('l', apply(LEVER, MARK), 350, 62), ('c', apply(CRANK, MARK), 350, 268), ('e', apply(CRANK, apply(LEVER, MARK)), 530, 165)):
        s.rect(x - 54, y - 22, 108, 44, '#ffffff', INK, 2, 10)
        s.text(x, y + 6, name(t, v), bold=True, size=18)
        box[key] = (x, y)
    for a, b, c, words, dx, dy in (('a', 'l', BLUE, t['lever'], -34, -20), ('l', 'e', ORANGE, t['crank'], 34, -20), ('a', 'c', ORANGE, t['crank'], -34, 30), ('c', 'e', BLUE, t['lever'], 34, 30)):
        (x, y), (u, v) = box[a], box[b]
        k = 1 if v > y else -1
        s.arrow(x + 40, y + 24 * k, u - 40, v - 24 * k, c, 3)
        s.text((x + u) / 2 + dx, (y + v) / 2 + dy, words, size=16)
    s.add(kit.person('oliver', 52, 150, .85, look=1), kit.person('alice', 52, 318, .85, look=1))
    return s


def two_ends(t, num):
    s = Sheet(700, 330)
    p = s.plane(230, 275, 95, (0, 3), (0, 2), num=minus)
    start = (0, 1)
    for first, second, c, words in ((PUSH, STRETCH, BLUE, ('push', 'stretch')), (STRETCH, PUSH, ORANGE, ('stretch', 'push'))):
        a, b = apply(first, start), apply(second, apply(first, start))
        s.arrow(*p(*start), *p(*a), c, 3)
        if first is PUSH:
            s.arrow(*p(*a), *p(*b), c, 3)
        else:  # a bow, so that this way does not run through the end of the other way
            (x, y), (u, v) = p(*a), p(*b)
            s.path(f'M{x} {y}Q{(x + u) / 2} {y - 62} {u - 12} {v - 10}', stroke=c, width=3)
            s.arrow(u - 22, v - 17, u - 6, v - 5, c, 3, head=13)
        s.dot(*p(*b), c, 9)
        s.dot(*p(*a), c, 4)
        for (x, y), (u, v), w in ((start, a, words[0]), (a, b, words[1])):
            X, Y = p((x + u) / 2, (y + v) / 2)
            if y == v:
                s.text(X + (34 if y == 2 else 0), Y + (-40 if y == 2 else 24), t[w])
            else:
                s.text(X + (14 if x else -14), Y + 5, t[w], at='start' if x else 'end')
        x, y = p(*b)
        s.text(x + (16 if b[0] == 2 else 14), y + (5 if b[0] == 2 else 22), name(t, b), at='start', bold=True)
    s.dot(*p(*start), INK, 8)
    s.text(p(*start)[0] - 34, p(*start)[1] + 24, name(t, start), at='end', bold=True)
    return s


def on_the_floor(t, num):
    s = Sheet(700, 360)
    x0, y0, k = 330, 225, 92

    def p(x, y, z):
        """Oblique view: x to the right, y up to the right, z upwards."""
        return x0 + k * (x + .5 * y), y0 - k * (z + .36 * y)
    s.poly([p(-1.7, -1.3, 0), p(2, -1.3, 0), p(2, 2.5, 0), p(-1.7, 2.5, 0)], BLUE, BLUE, 1.5, .14)
    s.line(*p(0, 0, 0), *p(0, 0, 2.1), ORANGE, 4)
    s.line(*p(0, 0, -.47), *p(0, 0, -1.2), ORANGE, 4)
    s.line(*p(0, 0, 0), *p(0, 0, -.47), ORANGE, 2, '4 4')
    u = (1.5, .5, 0)
    v = apply(CRANK, u)
    s.arrow(*p(0, 0, 0), *p(*u), INK, 4)
    s.arrow(*p(0, 0, 0), *p(*v), GREEN, 4)
    x, y = p(*u)
    s.text(x + 14, y + 6, 'u', at='start', bold=True, italic=True, size=20)
    x, y = p(*v)
    s.text(x + 14, y + 2, 'Tu', at='start', bold=True, italic=True, size=20)
    s.dot(*p(0, 0, 0), INK, 6)
    for row, words in enumerate(t['floor']):
        s.text(x0 - 176, y0 + 16 + 20 * row, words, at='start', size=15)
    s.text(p(0, 0, 1.8)[0] + 14, p(0, 0, 1.8)[1], t['also'], at='start', size=16)
    return s


def good_lines(t, num):
    s = Sheet(700, 345)
    p = s.plane(350, 172, 72, (-2, 2), (-2, 2), num=minus, numbers=False)
    for g in GOOD[:2]:
        band(s, *p(-2 * g[0], -2 * g[1]), *p(2 * g[0], 2 * g[1]), GREEN, 12)
    for v in (*GOOD[:2],):
        s.arrow(*p(0, 0), *p(*v[:2]), INK, 4)
        w = apply(CRANK, v)
        if w != v:
            s.arrow(*p(0, 0), *p(*w[:2]), GREEN, 3, '6 4')
    a, b = (1, 0), (0, 1)
    s.arrow(*p(0, 0), *p(*a), ORANGE, 4)
    s.arrow(*p(0, 0), *p(*b), ORANGE, 3, '6 4')
    for v, dx, dy, at in ((a, 12, 20, 'start'), (b, -10, -10, 'end'), ((1, 1), 16, 8, 'start'), ((1, -1), 16, 0, 'start'), ((-1, 1), -16, 2, 'end')):
        x, y = p(*v)
        s.text(x + dx, y + dy, name(t, v), at=at, bold=True)
    return s


def cupboard(s, x, y, w, h, c, o=.28):
    s.rect(x, y - h, w, h, c, INK, 2, 4, o)
    s.rect(x - 4, y - h - 7, w + 8, 7, WOOD, INK, 2, 2, .6)


def share(t, num):
    s = Sheet(700, 250)
    s.line(20, 165, 680, 165, GREY, 2)
    for k in range(3):
        cupboard(s, 32 + 62 * k, 165, 50, 84, WOOD)
        s.line(57 + 62 * k, 159, 57 + 62 * k, 106, (BLUE, GREEN, ORANGE)[k], 6)
    for x in (290, 526):
        cupboard(s, x, 165, 120, 112, WOOD, .2)
        cupboard(s, x + 14, 163, 50, 80, WOOD, .4)
        s.line(x + 39, 157, x + 39, 104, BLUE, 6)
        s.line(x + 92, 159, x + 92, 84, ORANGE, 6)
    for k, x in enumerate((119, 350, 586)):
        s.text(x, 30, t['pairs'][k], bold=True, size=16)
        s.text(x, 194, t['shares'][k], size=16)
        s.rect(x - 84, 208, 168, 30, GREEN if k < 2 else PALE, 'none', 0, 6, .18 if k < 2 else 1)
        s.text(x, 228, t['yes'] if k < 2 else t['no'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, (make, title) in enumerate(zip((two_ways, two_ends, on_the_floor, good_lines, share, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{k:02}', lang, title)


both(draw, TEXT)
