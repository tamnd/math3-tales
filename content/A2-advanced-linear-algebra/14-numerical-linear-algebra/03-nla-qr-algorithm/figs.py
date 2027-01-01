"""The five pictures of A2 14.3, drawn from the plate of the bell and the plate with five dials."""
from math import atan2, cos, hypot, log10, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ARROWS, NONE, QUICK, ROUNDS

TEXT = {
    'en': dict(
        start='the circle', tri='triangle R', turn='turn Q', after='after {} rounds', one='after 1 round', zero='at the start', goal='direction (1, 1)',
        rounds='number of rounds', size='last number under the diagonal', none='without a shift', quick='with the Wilkinson shift',
        mirror='mirror {}', rattle='rattle', big='upper corner', small='lower corner', eig=['eigenvalue 3', 'eigenvalue 1'],
        road=[('Swap the parts', 'QR becomes RQ'), ('Another chair', 'same eigenvalues'), ('Powers of A', 'factor 1/3 a round'),
              ('Mirrors first', 'a map of zeros'), ('Shift', 'rounds become few'), ('Deflation', 'the plate shrinks')],
        titles=['A circle with two marked radii, the slanted ellipse that the triangle makes of it, and the same ellipse after a turn',
                'The corners of the plate after 0 to 4 rounds go to 3 and 1, and the rattle beside the diagonal goes to 0',
                'Four arrows of the same length from (1, 0) by way of (2, 1) and (5, 4) to (14, 13), and the dashed direction (1, 1)',
                'Without a shift the last number falls in a slanting line to about 0.00001 after six rounds, with the shift it is below 10 to the power minus 15 after three rounds',
                'Four maps of five by five cells. After each of the three mirrors more cells below the line under the diagonal are empty',
                'Six steps: swap the parts, another chair, powers of A, mirrors first, shift, deflation']),
    'vi': dict(
        start='đường tròn', tri='tam giác R', turn='phép quay Q', after='sau {} vòng', one='sau 1 vòng', zero='lúc đầu', goal='phương (1; 1)',
        rounds='số vòng', size='số cuối cùng dưới đường chéo', none='không có phép dịch', quick='phép dịch Wilkinson',
        mirror='gương {}', rattle='tiếng rè', big='góc trên', small='góc dưới', eig=['trị riêng 3', 'trị riêng 1'],
        road=[('Đảo hai mảnh', 'QR thành RQ'), ('Chiếc ghế khác', 'trị riêng vẫn thế'), ('Lũy thừa của A', 'mỗi vòng còn 1/3'),
              ('Gương đi trước', 'tấm bản đồ số 0'), ('Phép dịch', 'bớt được nhiều vòng'), ('Cắt bớt', 'tấm biển nhỏ dần')],
        titles=['Một đường tròn có hai bán kính được đánh dấu, hình elip nghiêng mà tam giác làm ra từ nó, và chính elip ấy sau một phép quay',
                'Hai góc của tấm biển sau 0 đến 4 vòng tiến về 3 và 1, tiếng rè bên cạnh đường chéo tiến về 0',
                'Bốn mũi tên dài bằng nhau đi từ (1; 0) qua (2; 1) và (5; 4) đến (14; 13), cùng phương (1; 1) vẽ nét đứt',
                'Không có phép dịch thì số cuối giảm theo một đường xiên, sau sáu vòng còn khoảng 0,00001, có phép dịch thì sau ba vòng đã dưới 10 mũ trừ 15',
                'Bốn tấm bản đồ năm nhân năm ô. Sau mỗi tấm gương trong ba tấm, có thêm ô trống bên dưới đường xiên dưới đường chéo',
                'Sáu chặng: đảo hai mảnh, chiếc ghế khác, lũy thừa của A, gương đi trước, phép dịch, cắt bớt']),
}
POWER = {0: '1', -3: '10\u207b\u00b3', -6: '10\u207b\u2076', -9: '10\u207b\u2079', -12: '10\u207b\u00b9\u00b2', -15: '10\u207b\u00b9\u2075'}


def draw(lang, t, num):
    title = iter(t['titles'])
    # 1 circle, R, QR
    s = Sheet(700, 290)
    k, r5 = 33, sqrt(5)
    R, A = ((r5, 4 / r5), (0, 3 / r5)), ((2, 1), (1, 2))
    for cx, M, name in ((75, ((1, 0), (0, 1)), t['start']), (300, R, t['tri']), (572, A, '')):
        s.line(cx - 108 if cx > 75 else 18, 145, cx + 108 if cx > 75 else 132, 145, PALE, 1.5)
        s.line(cx, 42, cx, 248, PALE, 1.5)

        def at(x, y, M=M, cx=cx):
            return cx + k * (M[0][0] * x + M[0][1] * y), 145 - k * (M[1][0] * x + M[1][1] * y)
        s.poly([at(cos(a * pi / 60), sin(a * pi / 60)) for a in range(120)], SAND, INK, 2, .6)
        s.arrow(cx, 145, *at(1, 0), BLUE, 3, head=9)
        s.arrow(cx, 145, *at(0, 1), ORANGE, 3, head=9)
    s.text(75, 278, t['start'])
    for x, name in ((170, t['tri']), (437, t['turn'])):
        s.arrow(x - 24, 66, x + 24, 66, INK, 2.5)
        s.text(x, 48, name, bold=True)
    s.save('01', lang, next(title))

    # 2 the corners and the rattle
    s = Sheet(700, 300)
    p = s.plane(90, 250, 105, (0, 4), (0, 3), unit_y=68, grid=False, numbers=False, names=('', ''))
    for v in range(4):
        s.line(*p(0, v), *p(4.1, v), PALE, 1.5)
        s.text(78, p(0, v)[1] + 5, v, GREY, 'end', 15)
    for n in range(5):
        s.text(p(n, 0)[0], 272, n, GREY, size=15)
    s.text(p(2, 0)[0], 294, t['rounds'], size=15)
    for i, j, c, name in ((0, 0, BLUE, 'big'), (1, 1, INK, 'small'), (0, 1, ORANGE, 'rattle')):
        pts = [p(n, float(P[i][j])) for n, P in enumerate(ROUNDS)]
        s.curve(pts, c, 2)
        for q in pts:
            s.dot(*q, c, 6)
        s.text(pts[4][0] + 18, pts[4][1] + (-12 if name == 'rattle' else 6), t[name], c, 'start', bold=True)
    s.save('02', lang, next(title))

    # 3 the arrows of the chair
    s = Sheet(700, 330)
    L, ox, oy = 360, 120, 290
    s.line(ox + 272, oy - 272, ox, oy, GREY, 2, '7 6')
    s.text(ox + 258, oy - 264, t['goal'], GREY, 'end')
    names = (t['zero'], t['one'], t['after'].format(2), t['after'].format(3))
    semi = ';' if lang == 'vi' else ','
    for n, (x, y) in enumerate(ARROWS):
        a = atan2(y, x)
        s.arrow(ox, oy, ox + L * cos(a), oy - L * sin(a), (BLUE, ORANGE)[n % 2], 3)
        ty = oy - L * sin(a) + (6, 6, 12, -4)[n]
        s.text(ox + L * cos(a) + 12, ty, f'({x}{semi} {y}), {names[n]}', at='start', bold=True)
    s.save('03', lang, next(title))

    # 4 speed
    s = Sheet(700, 360)
    p = s.plane(110, 50, 75, (0, 6), (0, 0), grid=False, numbers=False, names=('', ''))

    def q(n, v):
        return 110 + 75 * n, 50 - 16 * log10(v)
    for e, name in POWER.items():
        s.line(110, 50 - 16 * e, 575, 50 - 16 * e, PALE, 1.5)
        s.text(98, 55 - 16 * e, name, GREY, 'end', 15)
    s.text(110, 24, t['size'], at='start', size=15)
    for n in range(7):
        s.text(110 + 75 * n, 326, n, GREY, size=15)
    s.text(335, 350, t['rounds'], size=15)
    for data, c, dx in ((NONE[:7], BLUE, 0), (QUICK[:4], ORANGE, 0)):
        pts = [q(n, v) for n, v in enumerate(data)]
        s.curve(pts, c, 2)
        for z in pts:
            s.dot(*z, c, 6)
    s.text(q(4, NONE[4])[0] + 4, q(4, NONE[4])[1] - 20, t['none'], BLUE, 'start', bold=True)
    s.text(q(3, QUICK[3])[0] + 16, q(3, QUICK[3])[1] - 14, t['quick'], ORANGE, 'start', bold=True)
    s.save('04', lang, next(title))

    # 5 the map of zeros
    s = Sheet(700, 210)
    for g in range(4):
        x0 = 24 + g * 176
        for i in range(5):
            for j in range(5):
                gone = i > j + 1 and j < g
                s.rect(x0 + j * 25, 44 + i * 25, 23, 23, '#fff' if gone else BLUE if i <= j else ORANGE, GREY if gone else 'none', 1, 3, 1 if gone else .75 if i <= j + 1 else .35)
        s.text(x0 + 61, 28, t['zero'] if g == 0 else t['mirror'].format(g), bold=True)
        if g < 3:
            s.arrow(x0 + 132, 106, x0 + 166, 106, INK, 2.5)
    s.save('05', lang, next(title))

    s = Sheet(700, 218)
    s.road(t['road'])
    s.save('06', lang, next(title))


assert hypot(*ARROWS[1]) == sqrt(5)
both(draw, TEXT)
