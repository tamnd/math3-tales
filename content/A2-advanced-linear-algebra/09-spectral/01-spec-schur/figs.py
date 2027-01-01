"""The seven pictures of A2 9.1. The arrows and the plates are calculated in sums.py."""
from math import atan2, cos, degrees, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import NEAR, PLATE, SCHUR, STEEP, run, squares

TEXT = {
    'en': dict(
        kept='kept line', sep=', ', push='push', answer='answer', first='first rod', second='second rod', oliver='The rods of Oliver', square='With the square',
        dials='the old dials', rods='along the rods', old='plate A', new='plate T', measure='measure: Q*', back='go back: Q',
        three='three dials', two='two are left', one='one is left', done='finished', sum='sum 12', along='first rod along', corner='lower corner',
        entries=['upper left', 'upper right', 'lower left', 'lower right'],
        road=[('Kept line', 'one is enough'), ('Square', 'next rod at 90°'), ('New plate', '0 below the diagonal'), ('One dial fewer', 'begin again'), ('Schur form', 'A = QTQ*')],
        titles=['Eight blue arrows in eight directions, and beside each one an orange arrow that is turned to the right. On one dashed line the two arrows lie on each other',
                'Left two rods that nearly lie on each other, right two rods at a right angle',
                'A plane with the push (−1, 1) and the answer (0, 4), which is the long diagonal of a square with sides along the two rods',
                'The push (0, 1) goes to (1, 3) in two ways: with the old plate, or with the readings 0.71, 0.71 and then 2.83, 1.41 along the rods',
                'Three plates with three rows. In the first one the lower part is unknown, in the last one all numbers below the diagonal are 0',
                'Three bars of equal length. Each one is divided into the squares of the four numbers of a plate',
                'Five steps: kept line, square, new plate, one dial fewer, Schur form']),
    'vi': dict(
        kept='đường máy giữ nguyên', sep='; ', push='cú đẩy', answer='câu trả lời', first='thanh thứ nhất', second='thanh thứ hai', oliver='Hai thanh của Oliver', square='Đặt theo ê ke',
        dials='theo mặt số cũ', rods='theo hai thanh', old='tấm biển A', new='tấm biển T', measure='đo: Q*', back='trở về: Q',
        three='ba mặt số', two='còn lại hai', one='còn lại một', done='xong', sum='tổng 12', along='thanh thứ nhất dọc theo', corner='ô góc dưới',
        entries=['ô trên bên trái', 'ô góc trên', 'ô góc dưới', 'ô dưới bên phải'],
        road=[('Đường giữ nguyên', 'chỉ cần một'), ('Ê ke', 'thanh sau vuông góc'), ('Tấm biển mới', 'dưới đường chéo là 0'), ('Bớt một mặt số', 'làm lại từ đầu'), ('Dạng Schur', 'A = QTQ*')],
        titles=['Tám mũi tên xanh theo tám hướng, cạnh mỗi mũi tên là một mũi tên cam lệch sang phải. Trên một đường nét đứt, hai mũi tên trùng nhau',
                'Bên trái là hai thanh gần như trùng nhau, bên phải là hai thanh vuông góc',
                'Mặt phẳng có cú đẩy (−1, 1) và câu trả lời (0, 4). Câu trả lời là đường chéo của hình vuông có các cạnh dọc theo hai thanh',
                'Cú đẩy (0, 1) đến (1, 3) theo hai lối: dùng tấm biển cũ, hoặc dùng số đo 0,71 và 0,71 rồi 2,83 và 1,41 theo hai thanh',
                'Ba tấm biển ba hàng. Ở tấm đầu, phần dưới chưa biết; ở tấm cuối, mọi số dưới đường chéo đều bằng 0',
                'Ba thanh dài bằng nhau, mỗi thanh chia thành bình phương của bốn số trên một tấm biển',
                'Năm bước: đường máy giữ nguyên, ê ke, tấm biển mới, bớt một mặt số, dạng Schur']),
}


def tip(x, y, angle, r):
    return x + r * cos(angle), y - r * sin(angle)


def fan(t, num):
    s, r = Sheet(700, 360), 58
    for k in range(8):
        x, y = 90 + 173 * (k % 4), 80 + 150 * (k // 4)
        v = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))[k]
        w = run(PLATE, v)
        a, b = atan2(v[1], v[0]), atan2(w[1], w[0])
        turn = (degrees(a) - degrees(b)) % 360
        assert 0 <= turn < 180
        if turn < 1:
            s.line(*tip(x, y, a, r + 14), *tip(x, y, a + pi, r + 14), GREY, 1.5, '6 5')
            s.arrow(x, y, *tip(x, y, b, r), ORANGE, 7, head=16)
        else:
            s.arc(x, y, 24, degrees(a) - turn, degrees(a), GREY, 1.5)
            s.arrow(x, y, *tip(x, y, b, r), ORANGE, 2.5)
        s.arrow(x, y, *tip(x, y, a, r * (.6 if turn < 1 else 1)), BLUE, 2.5)
        s.dot(x, y, INK, 4)
    for k, (colour, word) in enumerate(((BLUE, t['push']), (ORANGE, t['answer']))):
        s.arrow(60 + 180 * k, 335, 115 + 180 * k, 335, colour)
        s.text(126 + 180 * k, 340, word, at='start', size=15)
    s.line(450, 335, 500, 335, GREY, 1.5, '6 5')
    s.text(511, 340, t['kept'], at='start', size=15)
    return s


def rods(t, num):
    s = Sheet(700, 290)
    n = hypot(*STEEP)
    for x, title in ((150, t['oliver']), (500, t['square'])):
        s.text(x + 20, 30, title, bold=True)
    a, b = tip(120, 240, pi / 4, 230), (120 + 230 * STEEP[0] / n, 240 - 230 * STEEP[1] / n)
    s.arrow(120, 240, *a, BLUE, 3)
    s.arrow(120, 240, *b, ORANGE, 2)
    s.text(a[0] + 12, a[1] + 34, '(1, 1)', at='start', size=15)
    s.text(a[0] - 26, a[1] + 6, '(99, 100)', at='end', size=15)
    o = (500, 240)
    c, d = tip(*o, pi / 4, 150), tip(*o, 3 * pi / 4, 150)
    s.line(*tip(*o, pi / 4, 26), *tip(*o, pi / 2, 26 * 2 ** .5), INK, 1.5)
    s.line(*tip(*o, 3 * pi / 4, 26), *tip(*o, pi / 2, 26 * 2 ** .5), INK, 1.5)
    s.arrow(*o, *c, BLUE, 3)
    s.arrow(*o, *d, ORANGE, 3)
    s.text(c[0] + 4, c[1] - 12, t['first'], size=15)
    s.text(d[0] - 4, d[1] - 12, t['second'], size=15)
    return s


def drag(t, num):
    s = Sheet(700, 400)
    p = s.plane(330, 340, 66, (-3, 3), (0, 4), num=num)
    s.poly([p(0, 0), p(2, 2), p(0, 4), p(-2, 2)], SAND, GREY, 1.2, .7)
    for v, w, colour in (((0, 0), (1, 1), BLUE), ((1, 1), (2, 2), BLUE), ((2, 2), (1, 3), ORANGE), ((1, 3), (0, 4), ORANGE)):
        s.arrow(*p(*v), *p(*w), colour, 3)
    s.arrow(*p(0, 0), *p(-1, 1), INK, 3)
    s.arrow(*p(0, 0), *p(0, 4), INK, 3)
    s.text(p(-1, 1)[0] - 12, p(-1, 1)[1] + 20, f"{t['push']} (−1, 1)", at='end', size=15)
    s.text(p(0, 4)[0] - 34, p(0, 4)[1] - 10, f"{t['answer']} (0, 4)", at='end', size=15)
    s.text(p(1.6, 1)[0] + 22, p(1, 1)[1] + 4, '2 · (1, 1)', at='start', size=15)
    s.text(p(1.1, 3.1)[0] + 16, p(1.1, 3.1)[1], '2 · (−1, 1)', at='start', size=15)
    return s


def two_ways(t, num):
    s = Sheet(700, 290)
    up, down, left, right = 72, 232, 215, 565

    def pair(a, b):
        """The readings of (a, b) along the two rods of length 1."""
        return f"({num(round((a + b) / 2 ** .5, 2))}{t['sep']}{num(round((b - a) / 2 ** .5, 2))})"
    s.text(12, up + 6, t['dials'], at='start', size=15)
    s.text(12, down + 6, t['rods'], at='start', size=15)
    for x, y, words in ((left, up, '(0, 1)'), (right, up, '(1, 3)'), (left, down, pair(0, 1)), (right, down, pair(1, 3))):
        s.rect(x - 62, y - 25, 124, 50, SAND, INK, r=8)
        s.text(x, y + 6, words, size=18, bold=True)
    s.arrow(left + 68, up, right - 68, up, BLUE, 3)
    s.arrow(left + 68, down, right - 68, down, ORANGE, 3)
    s.arrow(left, up + 31, left, down - 31, INK, 2)
    s.arrow(right, down - 31, right, up + 31, INK, 2)
    s.text((left + right) / 2, up - 14, t['old'], size=15)
    s.text((left + right) / 2, down - 14, t['new'], size=15)
    s.text(left + 14, 157, t['measure'], at='start', size=15)
    s.text(right - 14, 157, t['back'], at='end', size=15)
    return s


def peel(t, num):
    s = Sheet(700, 230)
    plates = [([['λ₁', '∗', '∗'], ['0', '?', '?'], ['0', '?', '?']], 1), ([['λ₁', '∗', '∗'], ['0', 'λ₂', '∗'], ['0', '0', '?']], 2),
              ([['λ₁', '∗', '∗'], ['0', 'λ₂', '∗'], ['0', '0', 'λ₃']], 3)]
    for n, (rows, k) in enumerate(plates):
        x = 40 + n * 230
        s.text(x + 82, 30, (t['two'], t['one'], t['done'])[n], bold=True)
        s.matrix(x, 58, rows, 52, 42, lambda i, j, k=k: (BLUE, .3) if i == j < k else (SAND, 1) if i < k or j < k else (ORANGE, .28))
        if n < 2:
            s.arrow(x + 178, 126, x + 214, 126, INK, 2)
    return s


def twelve(t, num):
    s, x0, u = Sheet(700, 330), 190, 38
    colours = [(BLUE, .75), (ORANGE, .7), (INK, .8), (BLUE, .3)]
    s.text(x0 - 16, 28, t['along'], at='end', size=14)
    for n, (name, plate) in enumerate((('(1, 0)', PLATE), ('(3, 4)', NEAR), ('(1, 1)', SCHUR))):
        y, x = 44 + n * 62, x0
        s.text(x0 - 16, y + 27, name, at='end', bold=True)
        for (i, j), (colour, opacity) in zip(((0, 0), (0, 1), (1, 0), (1, 1)), colours, strict=True):
            value = float(plate[i][j] ** 2)
            if value * u > .01:
                s.rect(x, y, value * u, 42, colour, '#fff' if value > .1 else None, opacity=opacity)
            if value > .5:
                s.text(x + value * u / 2, y + 27, num(value), '#fff' if opacity > .6 else INK, size=15)
            x += value * u
        assert abs(squares(plate) - 12) == 0
    s.size(x0, 236, x0 + 12 * u, 236)
    s.text(x0 + 6 * u, 257, t['sum'], size=15)
    for k, ((colour, opacity), word) in enumerate(zip(colours, t['entries'], strict=True)):
        x, y = 190 + (k % 2) * 240, 276 + (k // 2) * 26
        s.rect(x, y, 16, 16, colour, r=3, opacity=opacity)
        s.text(x + 24, y + 13, word, at='start', size=14)
    s.line(x0, 40, x0, 214, PALE, 1)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (fan, rods, drag, two_ways, peel, twelve, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
