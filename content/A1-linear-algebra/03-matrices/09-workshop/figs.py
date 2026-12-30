"""The three pictures of the workshop A1 3.9: the five wishes, the window and the scissors, the positions of the biscuit."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HOUSE, MIRROR, NEXT, ROOF, SLEEP, WIND, det, go, positions

TEXT = {
    'en': dict(
        cut1='first cut', cut2='second cut', out='6 wide, 3 high', up='pattern side up', down='smooth side up', start='start',
        turn='turn', over='turn over', wishes=['in the mirror', 'asleep', 'in the wind', 'two steps to the right', 'a higher roof'],
        titles=['Five dashed houses beside the small house, numbered from 1 to 5: in the mirror, lying, leaning, two steps to the right, and with a higher roof',
                'A leaning window is cut twice and its pieces are moved, until it is a rectangle, 6 wide and 3 high',
                'Eight positions of a biscuit with a bitten corner, four with the pattern side up and four with the smooth side up, joined by arrows']),
    'vi': dict(
        cut1='nhát cắt thứ nhất', cut2='nhát cắt thứ hai', out='rộng 6, cao 3', up='mặt hoa ngửa lên', down='mặt nhẵn ngửa lên', start='bắt đầu',
        turn='quay', over='lật', wishes=['trong gương', 'nằm ngủ', 'trong gió', 'sang phải hai bước', 'mái cao hơn'],
        titles=['Năm ngôi nhà nét đứt bên cạnh ngôi nhà nhỏ, đánh số từ 1 đến 5: trong gương, nằm, nghiêng, dời sang phải hai ô, và mái cao hơn',
                'Một khung cửa nghiêng được cắt hai lần và ghép lại thành hình chữ nhật rộng 6, cao 3',
                'Tám tư thế của chiếc bánh quy bị cắn một góc, bốn tư thế mặt hoa văn ở trên, bốn tư thế mặt nhẵn ở trên, nối với nhau bằng mũi tên']),
}


def net(s, x0, y0, u, xs, ys):
    (a, b), (c, d) = xs, ys
    for i in range(a, b + 1):
        s.line(x0 + i * u, y0 - c * u, x0 + i * u, y0 - d * u, PALE, 1)
    for j in range(c, d + 1):
        s.line(x0 + a * u, y0 - j * u, x0 + b * u, y0 - j * u, PALE, 1)
    return lambda q: (x0 + q[0] * u, y0 - q[1] * u)


def dashed(s, points, colour=INK):
    for p, q in zip(points, points[1:] + points[:1], strict=True):
        s.line(*p, *q, colour, 2.4, dash='6 5')


def wishes(t, num):
    s, u, left = Sheet(700, 216), 32, 28
    goals = [[go(m, p) for p in HOUSE] for m in (MIRROR, SLEEP, WIND)] + [list(NEXT), list(ROOF)]
    for n, (goal, (a, b)) in enumerate(zip(goals, ((-2, 2), (-2, 2), (0, 3), (0, 4), (0, 2)), strict=True), 1):
        p = net(s, left - a * u, 158, u, (a, b), (0, 4))
        s.poly([p(q) for q in HOUSE], BLUE, BLUE, 1.5, .25)
        dashed(s, [p(q) for q in goal])
        s.dot(*p((0, 0)), INK, 4.5)
        s.text(left + (b - a) * u / 2, 186, str(n), size=18, bold=True)
        s.text(left + (b - a) * u / 2, 207, t['wishes'][n - 1], size=14)
        left += (b - a) * u + 24
    return s


def scissors(t, num):
    s, u = Sheet(700, 230), 21
    stages = ((0, 9), (3, 9), (3, 9))
    lefts = (24, 262, 478)
    for n, ((a, b), left) in enumerate(zip(stages, lefts, strict=True)):
        p = net(s, left - a * u, 180, u, (a, b), (0, 7))

        def poly(points, colour, p=p):
            s.poly([p(q) for q in points], colour, INK, 1.8, .35)

        if n == 0:
            poly(((3, 1), (6, 2), (9, 6), (3, 4)), SAND)
            poly(((0, 0), (3, 1), (3, 4)), BLUE)
            s.line(*p((3, 4)), *p((3, 1)), ORANGE, 3.5, dash='7 4')
            s.text(left + 4.5 * u, 212, t['cut1'])
        elif n == 1:
            poly(((3, 1), (6, 2), (9, 6), (3, 4)), SAND)
            poly(((6, 2), (9, 3), (9, 6)), BLUE)
            s.line(*p((3, 3)), *p((9, 3)), ORANGE, 3.5, dash='7 4')
            s.text(left + 3 * u, 212, t['cut2'])
        else:
            x = 6.75  # the seam (6, 2) to (9, 6) meets the second cut here
            poly(((3, 3), (x, 3), (9, 6), (3, 4)), SAND)
            poly(((x, 3), (9, 3), (9, 6)), BLUE)
            poly(((3, 4), (6, 5), (x, 6), (3, 6)), SAND)
            poly(((6, 5), (9, 6), (x, 6)), BLUE)
            s.poly([p(q) for q in ((3, 4), (9, 6), (3, 6))], 'none', ORANGE, 3.5)
            s.text(left + 3 * u, 212, t['out'], bold=True)
    for x in (232, 424):
        s.arrow(x - 8, 110, x + 22, 110, INK, 2.5)
    return s


def biscuit(s, x, y, m, r=27):
    """The biscuit after the matrix m, seen from above, with dots on the pattern side."""
    b = .42  # the size of the bite
    s.poly([(x + r * a, y - r * c) for a, c in (go(m, q) for q in ((-1, -1), (1, -1), (1, 1 - b), (1 - b, 1 - b), (1 - b, 1), (-1, 1)))],
           SAND if det(m) > 0 else '#fff', INK, 2, 1)
    if det(m) > 0:
        for i in (-.5, 0, .5):
            for j in (-.5, 0, .5):
                if (i, j) != (.5, .5):
                    a, c = go(m, (i, j))
                    s.dot(x + r * a, y - r * c, GREY, 2.6)


def eight(t, num):
    s, words = Sheet(700, 300), positions()
    for col in range(4):
        x = 185 + col * 135
        top = next(m for m, w in words.items() if w == 'T' * col)
        low = next(m for m in words if det(m) < 0 and m == tuple(tuple(v) for v in _over(top)))
        biscuit(s, x, 90, top)
        biscuit(s, x, 215, low)
        s.arrow(x - 6, 125, x - 6, 180, ORANGE, 2.5)
        s.arrow(x + 6, 180, x + 6, 125, ORANGE, 2.5)
        if col < 3:
            s.arrow(x + 36, 90, x + 99, 90, BLUE, 2.5)
            s.arrow(x + 99, 215, x + 36, 215, BLUE, 2.5)
    s.path('M 590 52 C 560 14 222 10 196 40', stroke=BLUE, width=2.5)
    s.arrow(195, 42, 186, 54, BLUE, 2.5)
    s.path('M 185 250 C 215 284 553 288 579 264', stroke=BLUE, width=2.5)
    s.arrow(580, 264, 589, 252, BLUE, 2.5)
    return s


def _over(m):
    return (tuple(-v for v in m[0]), m[1])


def draw(lang, t, num):
    for n, picture in enumerate((wishes, scissors, eight), 1):
        s = picture(t, num)
        if picture is eight:
            s.text(12, 84, t['up'].split(' ', 2)[0] + ' ' + t['up'].split(' ', 2)[1], at='start', size=15)
            s.text(12, 104, t['up'].split(' ', 2)[2], at='start', size=15)
            s.text(12, 209, t['down'].split(' ', 2)[0] + ' ' + t['down'].split(' ', 2)[1], at='start', size=15)
            s.text(12, 229, t['down'].split(' ', 2)[2], at='start', size=15)
            s.text(118, 40, t['start'], at='middle', size=15, bold=True)
            s.line(140, 45, 154, 58, INK, 1.5)
            s.text(252, 80, t['turn'], size=15, colour=BLUE)
            s.text(200, 158, t['over'], size=15, colour=ORANGE, at='start')
        s.save(f'{n:02d}', lang, t['titles'][n - 1])


if __name__ == '__main__':
    both(draw, TEXT)
