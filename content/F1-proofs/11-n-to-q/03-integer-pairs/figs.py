"""The seven pictures of F1 11.3: pages of the fish shop, the slanting rows, the street both ways, torn bills, planks."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import plus, same, times

GREEN = '#4d7c5a'
TEXT = {
    'en': dict(has='has', owes='owes', cat='the cat', loose='the loose page', painter='the painter', sum='together', more='more fish on credit', new='the new houses', old='the houses of Monday',
               before='the page', bills='two debt slips torn up', after='the page now', like='the same as',
               planks=[[(60, 180, 'The opposite', 'to take away'), (260, 180, 'The sum', 'two pages in one'), (460, 180, 'The product', 'a page, many times')],
                       [(60, 580, 'The class', 'one number is a whole slanting row of pages')], [(60, 280, 'The cross sums', 'a + d = b + c'), (360, 280, 'Cancelling', 'tale 11.2')],
                       [(60, 580, 'The street and plus', 'tales 11.1 and 11.2')]],
               titles=['Two pages: 2 and 5 with seven more fish, 4 and 7 with five more fish. Both end with 9 and 12', 'The pages 2, 5 and 4, 7 with two crossing lines. Both sums are 9',
                       'Dots on squared paper, and three slanting lines through them. One of them is the account of the cat', 'Two sums of pages: 2, 5 plus 6, 2 gives 8, 7, and 0, 3 plus 4, 0 gives 4, 3. Both results lie on one slanting line',
                       'A street from house minus 4 to house 4, with one page under each house. The cat sits at house minus 3', 'The page of the dog, has 4 and owes 9. Two debt slips of 3 are torn up, and then the page says has 4 and owes 3',
                       'Planks: opposite, sum and product lie on the class, the class lies on the cross sums and on cancelling, and these on the street and plus']),
    'vi': dict(has='có', owes='nợ', cat='chú mèo', loose='trang rời', painter='bác thợ sơn', sum='gộp lại', more='mua chịu thêm', new='những nhà mới', old='những nhà hôm thứ Hai',
               before='trang sổ', bills='xé hai tờ giấy nợ', after='trang sổ bây giờ', like='cũng như',
               planks=[[(60, 180, 'Số đối', 'để bớt đi'), (260, 180, 'Tổng', 'hai trang gộp làm một'), (460, 180, 'Tích', 'một trang, lấy nhiều lần')],
                       [(60, 580, 'Lớp', 'một con số là cả một hàng chấm nằm xiên')], [(60, 280, 'Hai tổng chéo', 'a + d = b + c'), (360, 280, 'Giản ước', 'truyện 11.2')],
                       [(60, 580, 'Con phố và phép cộng', 'truyện 11.1 và 11.2')]],
               titles=['Hai trang sổ: 2 và 5 thêm bảy con cá, 4 và 7 thêm năm con cá. Cả hai thành 9 và 12', 'Hai trang 2, 5 và 4, 7 với hai đường chéo. Cả hai tổng đều là 9',
                       'Các chấm trên giấy kẻ ô, và ba đường xiên đi qua chúng. Một trong ba đường là tài khoản của chú mèo', 'Hai phép cộng các trang: 2, 5 cộng 6, 2 được 8, 7, còn 0, 3 cộng 4, 0 được 4, 3. Hai kết quả nằm trên cùng một đường xiên',
                       'Con phố từ nhà âm 4 tới nhà 4, dưới mỗi nhà có một trang sổ. Chú mèo ngồi ở nhà âm 3', 'Trang sổ của con chó, có 4 và nợ 9. Hai tờ giấy nợ ba con bị xé, và trang sổ thành có 4, nợ 3',
                       'Những tấm ván: số đối, tổng và tích dựa trên lớp, lớp dựa trên hai tổng chéo và việc giản ước, tất cả dựa trên con phố và phép cộng']),
}


def page(s, t, x, y, has, owes, colour=INK, w=150):
    """A page of the book with its two columns; (x, y) is the corner."""
    s.rect(x, y, w, 76, SAND, colour, 2, r=4)
    s.line(x + w / 2, y + 6, x + w / 2, y + 70, GREY, 1.5)
    for k, (word, value) in enumerate(((t['has'], has), (t['owes'], owes))):
        s.text(x + w * (1 + 2 * k) / 4, y + 24, word, '#666', size=15)
        s.text(x + w * (1 + 2 * k) / 4, y + 58, value, colour, size=26, bold=True)


def same_debt(t, num):
    s, u = Sheet(700, 330), 26
    for i, (name, (a, b), k) in enumerate(((t['cat'], (2, 5), 7), (t['loose'], (4, 7), 5))):
        y0 = 30 + i * 142
        s.text(16, y0 + 50, name, at='start', bold=True)
        for j, (word, v) in enumerate(((t['has'], a), (t['owes'], b))):
            y, colour = y0 + j * 44, (BLUE, ORANGE)[j]
            s.text(214, y + 23, word, at='end')
            for c in range(v + k):
                s.rect(226 + c * u, y, u - 3, 34, colour, colour if c >= v else None, 1.5, r=3, opacity=1 if c < v else .22)
            s.text(226 + (v + k) * u + 10, y + 24, f'{v} + {k} = {v + k}', colour, at='start', bold=True)
        s.line(14, y0 + 106, 686, y0 + 106, GREY, 1) if i == 0 else None
    s.rect(226, 296, 20, 20, ORANGE, ORANGE, 1.5, r=3, opacity=.22)
    s.rect(252, 296, 20, 20, BLUE, BLUE, 1.5, r=3, opacity=.22)
    s.text(284, 312, t['more'], at='start', size=15)
    return s


def cross(t, num):
    s = Sheet(700, 200)
    page(s, t, 60, 62, 2, 5)
    page(s, t, 400, 62, 4, 7)
    s.path('M97 134C130 196 470 196 512 140', stroke=BLUE, width=2.5)
    s.path('M172 62C210 6 400 6 438 60', stroke=ORANGE, width=2.5)
    s.rect(262, 160, 104, 30, '#fff')
    s.text(314, 182, '2 + 7 = 9', BLUE, bold=True)
    s.rect(256, 6, 104, 28, '#fff')
    s.text(308, 27, '5 + 4 = 9', ORANGE, bold=True)
    s.text(628, 108, '9 = 9', bold=True, size=20)
    return s


def rows(t, num):
    s = Sheet(700, 470)
    p = s.plane(100, 420, 41, (0, 10), (0, 9), names=(t['has'], t['owes']))
    for d, colour in ((-3, ORANGE), (0, INK), (2, BLUE)):
        dots = [(a, a - d) for a in range(10) if 0 <= a - d <= 8]
        s.line(*p(*dots[0]), *p(dots[-1][0] + .6, dots[-1][1] + .6), colour, 2)
        for a, b in dots:
            s.dot(*p(a, b), colour, 6)
        x, y = p(dots[-1][0] + .6, dots[-1][1] + .6)
        if d == -3:
            s.text(x + 8, y + 4, t['cat'], colour, at='start', bold=True)
    for q in ((2, 5), (4, 7)):
        assert same(q, (0, 3))
        x, y = p(*q)
        s.rect(x - 58, y - 24, 48, 20, '#fff')
        s.text(x - 12, y - 8, f'({q[0]}, {q[1]})', ORANGE, at='end', bold=True)
    return s


def sums(t, num):
    s = Sheet(700, 250)
    for i, (p, q) in enumerate((((2, 5), (6, 2)), ((0, 3), (4, 0)))):
        y, r = 40 + i * 120, plus(p, q)
        for x, v, name, colour in ((20, p, t['cat'], ORANGE), (196, q, t['painter'], BLUE), (372, r, t['sum'], GREEN)):
            page(s, t, x, y, *v, colour, 140)
            if i == 0:
                s.text(x + 70, 26, name, colour, bold=True)
        s.text(178, y + 46, '+', size=26, bold=True)
        s.text(354, y + 46, '=', size=26, bold=True)
    s.path('M526 78C580 90 580 184 526 198', stroke=GREEN, width=2.5)
    s.text(578, 132, '8 + 3 = 7 + 4', GREEN, at='start', bold=True, size=15)

    return s


def house(s, x, y, label, w=46, fill=SAND):
    h = w * .72
    s.rect(x - w / 2, y - h, w, h, fill, INK, 1.8)
    s.poly([(x - w * .62, y - h), (x, y - h - w * .48), (x + w * .62, y - h)], ORANGE, INK, 1.8, .55)
    s.text(x, y - h / 2 + 7, label, size=18, bold=True)


def street(t, num):
    s, gap = Sheet(700, 220), 74
    for k in range(-4, 5):
        x = 350 + k * gap
        house(s, x, 130, str(k).replace('-', '−'), 44, '#fbe3cf' if k < 0 else SAND)
        s.text(x, 160, f'({max(k, 0)}, {max(-k, 0)})', ORANGE if k < 0 else INK, size=15)
        if k < 4:
            s.arrow(x + 28, 112, x + gap - 28, 112, INK, 2, head=8)
    s.add(kit.cat(350 - 3 * gap, 77, .62))
    s.text(680, 118, '...', bold=True)
    s.text(16, 118, '...', bold=True)
    s.line(64, 180, 276, 180, ORANGE, 3)
    s.line(350, 180, 636, 180, INK, 3)
    s.text(170, 206, t['new'], ORANGE, size=15)
    s.text(493, 206, t['old'], size=15)
    return s


def torn(t, num):
    s = Sheet(700, 250)
    page(s, t, 30, 70, 4, 9)
    page(s, t, 520, 70, 4, 3)
    s.text(105, 54, t['before'], bold=True)
    s.text(350, 54, t['bills'], bold=True)
    s.text(595, 54, t['after'], bold=True)
    s.arrow(188, 108, 226, 108, INK, 2.5)
    s.arrow(474, 108, 512, 108, INK, 2.5)
    for k in range(2):
        x = 236 + k * 118
        s.poly([(x, 70), (x + 50, 70), (x + 42, 88), (x + 52, 106), (x + 42, 124), (x + 50, 146), (x, 146)], '#fff', ORANGE, 2)
        s.poly([(x + 60, 76), (x + 110, 82), (x + 102, 152), (x + 54, 148), (x + 48, 128), (x + 60, 110), (x + 50, 92)], '#fff', ORANGE, 2)
        s.text(x + 24, 100, t['owes'], ORANGE, size=15)
        s.text(x + 78, 124, 3, ORANGE, size=26, bold=True)
    assert times((0, 2), (0, 3)) == (6, 0)
    s.text(350, 190, '(−2) · (−3) = 6', GREEN, bold=True, size=20)
    s.text(350, 222, '(4, 9) + (6, 0) = (10, 9),   10 + 3 = 9 + 4', GREEN, size=16)
    return s


def planks(t, num):
    """Each plank lies on the planks that it touches."""
    s, rows = Sheet(700, 14 + 74 * len(t['planks'])), t['planks']
    for i, row in enumerate(rows):
        for x, w, title, line in row:
            s.rect(x, 8 + i * 74, w, 72, SAND, INK, r=5)
            s.text(x + w / 2, 38 + i * 74, title, bold=True)
            s.text(x + w / 2, 61 + i * 74, line, size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((same_debt, cross, rows, sums, street, torn, planks), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
