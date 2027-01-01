"""The eight pictures of D11 9.6: the cork board and its nets in two colours, drawn from sums.py."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HALVES, RED, RING, corners, degree, same

CRIMSON, WOOD = '#c0392b', '#c9a574'
TEXT = {
    'en': dict(story='the cork board', net='the net', mixed='mixed: two corners', one='one colour: none', odd='the odd string', total='{} mixed corners, so {} mixed triangles',
               each='each nail: 2 red, 3 blue', five='the loop is red', star='the star is blue', whole='all ten triangles are mixed', knows='knows 4', strange='does not know 5',
               pots='two pots', promise='the promised triangle', red='red', blue='blue', slip=['at one guest', 'at ten guests', 'mixed groups', 'of one kind'],
               road=[('A promise', 'one triangle, somewhere'), ('Nail 6', 'has none of its own'), ('The odd string', 'two mixed corners'),
                     ('Red times blue', 'at most 2 · 3 = 6'), ('20 minus 18', 'at least two'), ('Three against three', 'two are reached')],
               titles=['Left Magnus with a bandaged thumb next to a cork board with six nails and red and blue strings. Right the same net with six points',
                       'The net of six nails. Only the strings of nail 6 and the red triangle 3, 4, 5 are strong, the others are pale',
                       'Left a triangle with two blue strings and a red one, two corners are marked. Right a red triangle without a mark',
                       'The net of six nails with the numbers 4, 6, 6, 6, 6, 6 at the nails, and below the sum 34 and the half 17',
                       'Three nails on the left and three on the right, each side a red triangle, nine blue strings across, and two soup pots',
                       'Five nails as a red loop, the same five nails with a blue star, and both together',
                       'Left a guest with four red and five blue strings. Right four lines: 20, 200, 100 and 120 minus 100 is 20',
                       'Six steps: a promise, nail 6, the odd string, red times blue, 20 minus 18, three against three']),
    'vi': dict(story='tấm bảng bần', net='tấm lưới', mixed='lẫn màu: hai góc', one='cùng màu: không có góc nào', odd='sợi lạc màu', total='{} góc lẫn màu, vậy có {} tam giác lẫn màu',
               each='mỗi đinh: 2 đỏ, 3 xanh', five='vòng ngoài màu đỏ', star='ngôi sao màu xanh', whole='mười tam giác đều lẫn màu', knows='quen 4 người', strange='lạ 5 người',
               pots='hai chiếc nồi', promise='tam giác được hứa', red='đỏ', blue='xanh', slip=['ở một người khách', 'ở mười người khách', 'nhóm lẫn màu', 'nhóm cùng một kiểu'],
               road=[('Một lời hứa', 'một tam giác ở đâu đó'), ('Đinh số 6', 'không có tam giác nào'), ('Sợi lạc màu', 'hai góc lẫn màu'),
                     ('Đỏ nhân xanh', 'nhiều nhất 2 · 3 = 6'), ('20 trừ 18', 'ít nhất là hai'), ('Ba đối ba', 'đạt tới số hai')],
               titles=['Bên trái là Magnus với ngón tay quấn băng, cạnh tấm bảng bần có sáu đinh và dây đỏ, dây xanh. Bên phải là tấm lưới sáu điểm tương ứng',
                       'Tấm lưới sáu đinh. Chỉ các sợi dây của đinh 6 và tam giác đỏ 3, 4, 5 vẽ đậm, các sợi khác vẽ nhạt',
                       'Bên trái là tam giác có hai sợi xanh và một sợi đỏ, hai góc được đánh dấu. Bên phải là tam giác đỏ không có dấu nào',
                       'Tấm lưới sáu đinh có ghi các số 4, 6, 6, 6, 6, 6 ở các đinh, phía dưới là tổng 34 và một nửa là 17',
                       'Ba đinh bên trái, ba đinh bên phải, mỗi bên một tam giác đỏ, chín sợi dây xanh chăng ngang, và hai chiếc nồi súp',
                       'Năm đinh nối thành vòng đỏ, năm đinh ấy với ngôi sao xanh, và cả hai chồng lên nhau',
                       'Bên trái là một người khách với bốn sợi đỏ và năm sợi xanh. Bên phải là bốn dòng: 20, 200, 100 và 120 trừ 100 bằng 20',
                       'Sáu bước: một lời hứa, đinh số 6, sợi lạc màu, đỏ nhân xanh, 20 trừ 18, ba đối ba']),
}


def string(s, p, q, red, width=3, pale=False):
    if red:
        s.line(*p, *q, '#ecc8c3' if pale else CRIMSON, width)
    else:
        s.line(*p, *q, '#cddbea' if pale else BLUE, width, '9 5')


def board(s, at, red, strong=None, r=13, dots=INK):
    """All strings between the nails; those outside of `strong` are pale."""
    names = sorted(at)
    pairs = [(a, b) for a in names for b in names if a < b]
    for p in sorted(pairs, key=lambda p: strong is None or p in strong):
        out = strong is not None and p not in strong
        string(s, at[p[0]], at[p[1]], p in red, 2 if out else 3, out)
    for n, p in at.items():
        s.dot(*p, dots, r, n)


def circle(n, x, y, r):
    return {k + 1: (x + r * sin(radians(360 * k / n)), y - r * cos(radians(360 * k / n))) for k in range(n)}


def mark(s, v, p, q, r=26):
    """A small orange bow in the corner at v between the strings to p and q."""
    ends = []
    for w in (p, q):
        d = hypot(w[0] - v[0], w[1] - v[1])
        ends.append((v[0] + (w[0] - v[0]) * r / d, v[1] + (w[1] - v[1]) * r / d))
    (a, b), (c, d) = ends
    s.path(f'M{v[0]:.1f} {v[1]:.1f}L{a:.1f} {b:.1f}Q{(a + c) / 2 + ((a + c) / 2 - v[0]) * .5:.1f} {(b + d) / 2 + ((b + d) / 2 - v[1]) * .5:.1f} {c:.1f} {d:.1f}Z', ORANGE, 'none', 0, .75)


def cork(t, num):
    s = Sheet(700, 330)
    s.add(kit.person('magnus', 56, 306, 1.1, 1, 25))
    s.line(106, 149, 107, 137, INK, 10)
    s.line(106, 149, 107, 137, '#fff', 7.5)
    s.path('M107 140L98 134V146ZM107 140L116 134V146Z', '#fff', INK, 1.2)
    s.rect(126, 50, 256, 236, '#d9b98a', '#8a6a3c', 5, 4)
    at = {1: (262, 74), 2: (352, 120), 3: (340, 236), 4: (236, 262), 5: (150, 214), 6: (158, 104)}
    board(s, at, RED, r=11)
    board(s, circle(6, 550, 170, 112), RED)
    s.text(254, 34, t['story'], size=16, bold=True)
    s.text(550, 34, t['net'], size=16, bold=True)
    s.line(440, 312, 480, 312, CRIMSON, 3)
    s.text(488, 317, t['red'], CRIMSON, 'start', 15)
    s.line(560, 312, 600, 312, BLUE, 3, '9 5')
    s.text(608, 317, t['blue'], BLUE, 'start', 15)
    return s


def six(t, num):
    s = Sheet(700, 300)
    at = circle(6, 250, 152, 120)
    assert (3, 4, 5) in same(RED, 6) and not any(6 in x for x in same(RED, 6))
    s.poly([at[n] for n in (3, 4, 5)], CRIMSON, None, 0, .16)
    board(s, at, RED, [(v, 6) for v in range(1, 6)] + [(3, 4), (3, 5), (4, 5)])
    s.dot(*at[6], ORANGE, 16, 6)
    s.text(470, 246, t['promise'], CRIMSON, 'start', 16, True)
    s.arrow(462, 241, 312, 236, CRIMSON, 2)
    return s


def odd(t, num):
    s = Sheet(700, 290)
    for k, x in enumerate((60, 420)):
        a, b, c = (x, 220), (x + 220, 220), (x + 110, 70)
        if not k:
            mark(s, a, b, c)
            mark(s, b, a, c)
        string(s, a, b, True, 4)
        string(s, a, c, k, 4)
        string(s, b, c, k, 4)
        for p in (a, b, c):
            s.dot(*p, INK, 9)
        s.text(x + 110, 34, t['one'] if k else t['mixed'], size=16, bold=True)
    s.text(170, 250, t['odd'], CRIMSON, size=16)
    return s


def counted(t, num):
    s = Sheet(700, 350)
    at, far = circle(6, 350, 160, 104), circle(6, 350, 160, 148)
    board(s, at, RED)
    n = corners(RED, 6)
    for v, (x, y) in far.items():
        side = {1: 52, 4: 52}.get(v, 0)
        x, y = x + side + (26 if v in (2, 3) else -26 if v in (5, 6) else 0), y + (34 if v == 1 else -34 if v == 4 else 0)
        r = degree(RED, v)
        s.text(x, y + 6, f'{r} · {5 - r} = {n[v]}', ORANGE, size=18, bold=True)
    s.text(350, 334, t['total'].format(sum(n.values()), sum(n.values()) // 2), size=17, bold=True)
    return s


def pot(s, x, y):
    s.path(f'M{x - 34} {y}V{y + 34}Q{x - 34} {y + 44} {x - 24} {y + 44}H{x + 24}Q{x + 34} {y + 44} {x + 34} {y + 34}V{y}Z', '#8fa3b5', INK, 1.5)
    s.rect(x - 39, y - 6, 78, 9, '#b7c5d1', INK, 1.5, 4)
    for d in (-1, 1):
        s.path(f'M{x + d * 34} {y + 12}q{d * 12} 0 {d * 12} 8q0 8 {-d * 12} 8', 'none', INK, 3)


def halves(t, num):
    s = Sheet(700, 300)
    at = {1: (120, 60), 2: (60, 150), 3: (120, 240), 4: (360, 60), 5: (420, 150), 6: (360, 240)}
    for tri in same(HALVES, 6):
        s.poly([at[n] for n in tri], CRIMSON, None, 0, .16)
    board(s, at, HALVES)
    s.text(240, 286, t['each'], size=16)
    pot(s, 540, 130)
    pot(s, 636, 130)
    s.text(588, 212, t['pots'], size=16, bold=True)
    return s


def five(t, num):
    s = Sheet(700, 270)
    star = {(a, b) for a in range(1, 6) for b in range(a + 1, 6)} - RING
    for k, (x, ropes, name) in enumerate(((125, RING, 'five'), (350, star, 'star'), (575, RING | star, 'whole'))):
        at = circle(5, x, 138, 86)
        for a, b in sorted(ropes):
            string(s, at[a], at[b], (a, b) in RING)
        for n, p in at.items():
            s.dot(*p, INK, 12, n)
        s.text(x, 250, t[name], [CRIMSON, BLUE, INK][k], size=16, bold=k == 2)
        if k < 2:
            s.text(x + 112, 144, '+=?'[k], size=26, bold=True)
    return s


def guest(t, num):
    s = Sheet(700, 290)
    m = (180, 150)
    for k in range(4):
        p = (62 + 79 * k, 54)
        string(s, m, p, True)
        s.dot(*p, GREY, 11)
    for k in range(5):
        p = (40 + 70 * k, 236)
        string(s, m, p, False)
        s.dot(*p, GREY, 11)
    s.dot(*m, ORANGE, 17)
    s.text(180, 30, t['knows'], CRIMSON, size=16, bold=True)
    s.text(180, 270, t['strange'], BLUE, size=16, bold=True)
    for k, (sum_, name) in enumerate(zip(('4 · 5 = 20', '10 · 20 = 200', '200 : 2 = 100', '120 − 100 = 20'), t['slip'], strict=True)):
        y = 62 + 52 * k
        if k == 3:
            s.rect(384, y - 28, 306, 42, SAND, ORANGE, 1.5, 6)
        s.text(532, y, sum_, INK, 'end', 18, True)
        s.text(546, y, name, INK, 'start', 15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, f in enumerate((cork, six, odd, counted, halves, five, guest, road)):
        f(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
