"""The six pictures of A2 14.4, drawn from the two walls and the bowl."""
from math import cos, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ANSWERS, BOWL, LONG, RITZ, STEPS

TEXT = {
    'en': dict(
        push='PUSH', answer='ANSWER', again='and in again', unseen='nobody sees A', knock='after {} knocks', one='after 1 knock', start='the push', dial='dial',
        old='old arrow', got='answer', shadow='shadow', rest='the rest is new', knocks='number of knocks', values='Ritz values', true='true', first='first step', second='second step', x='dial 1', y='dial 2',
        road=[('Push it in again', 'b, Ab, A²b, ...'), ('The mixture', 'a recipe, eigenvalues'), ('What it missed', 'parts without a push'),
              ('Strike out', 'right angles'), ('Small plate', 'outer values first'), ('The bowl', 'solves Ax = b')],
        titles=['A wall with two holes, a push goes in on the left and the answer comes out on the right and goes round to the left again',
                'Groups of three bars. At first all have the height 1, after ten knocks only the third bar is left',
                'The answer 1, 2, 3 is the sum of its shadow 2, 2, 2 on the old arrow and the rest -1, 0, 1 at a right angle',
                'For 1 to 20 knocks the Ritz values as dots. The top one reaches 3 after about 7 knocks, the next one 2.5 after about 9',
                'Ellipses of equal height round the point (1/11, 7/11). The steps go from (0, 0) to (1/4, 1/2) and then to the centre',
                'Six steps: push it in again, the mixture, what it missed, strike out, small plate, the bowl']),
    'vi': dict(
        push='ĐẨY', answer='ĐÁP', again='rồi lại đẩy vào', unseen='không ai thấy A', knock='sau {} cú gõ', one='sau 1 cú gõ', start='cú đẩy', dial='mặt số',
        old='mũi tên cũ', got='câu đáp', shadow='cái bóng', rest='phần dư: phương mới', knocks='số cú gõ', values='các giá trị Ritz', true='trị riêng thật', first='bước một', second='bước hai', x='mặt số 1', y='mặt số 2',
        road=[('Lại đẩy vào', 'b, Ab, A²b, ...'), ('Tổ hợp', 'đa thức, trị riêng'), ('Điều bỏ sót', 'phương chưa được đẩy'),
              ('Gạch điều đã biết', 'các góc vuông'), ('Tấm biển nhỏ', 'ngoài rìa ra trước'), ('Cái bát', 'giải Ax = b')],
        titles=['Một bức tường có hai lỗ, cú đẩy vào ở bên trái, câu đáp ra ở bên phải rồi vòng lại bên trái',
                'Các nhóm ba cột. Lúc đầu đều cao 1, sau mười cú gõ chỉ còn cột thứ ba',
                'Câu đáp 1, 2, 3 là tổng của cái bóng 2, 2, 2 trên mũi tên cũ và phần dư -1, 0, 1 vuông góc với nó',
                'Các giá trị Ritz vẽ thành chấm cho 1 đến 20 cú gõ. Giá trị trên cùng đến 3 sau chừng 7 cú, giá trị kế tiếp đến 2,5 sau chừng 9 cú',
                'Các elip cùng độ cao quanh điểm (1/11; 7/11). Các bước đi từ (0; 0) đến (1/4; 1/2) rồi vào tâm',
                'Sáu chặng: lại đẩy vào, tổ hợp, điều bỏ sót, gạch điều đã biết, tấm biển nhỏ, cái bát']),
}


def draw(lang, t, num):
    title = iter(t['titles'])
    # 1 the wall
    s = Sheet(700, 300)
    s.rect(200, 30, 300, 190, SAND, INK, 2, 4)
    for i in range(6):
        s.line(200, 62 + i * 32 if i < 5 else 220, 500, 62 + i * 32 if i < 5 else 220, PALE, 2)
        for j in range(5):
            x = 230 + j * 60 + (i % 2) * 30
            if x < 500:
                s.line(x, 30 + i * 32, x, min(62 + i * 32, 220), PALE, 2)
    for x, word in ((250, 'push'), (450, 'answer')):
        s.add(f'<ellipse cx="{x}" cy="125" rx="17" ry="20" fill="{INK}"/>')
        s.rect(x - 42, 154, 84, 26, '#fff', GREY, 1, 4)
        s.text(x, 173, t[word], bold=True)
    s.text(350, 120, 'A', GREY, size=34, bold=True)
    s.text(350, 146, t['unseen'], GREY, size=14)
    s.arrow(150, 125, 228, 125, BLUE, 4)
    s.arrow(472, 125, 552, 125, ORANGE, 4)
    s.text(140, 131, 'b', BLUE, 'end', 20, True)
    s.text(562, 131, 'Ab', ORANGE, 'start', 20, True)
    s.path('M575 145Q575 262 350 262Q125 262 125 150', stroke=GREY, width=2.5)
    s.poly([(125, 142), (119, 155), (131, 155)], fill=GREY)
    s.text(350, 288, t['again'])
    s.add(kit.person('oliver', 62, 215, .62))
    s.save('01', lang, next(title))

    # 2 the answers
    s = Sheet(700, 230)
    s.line(25, 170, 675, 170, INK, 1.5)
    for g, k in enumerate((0, 1, 2, 3, 10)):
        a = ANSWERS[k]
        for i, v in enumerate(a):
            high = 110 * v / max(a)
            s.rect(42 + g * 130 + i * 32, 170 - high, 26, max(high, 1), (GREY, BLUE, ORANGE)[i], r=2, opacity=.8)
            s.text(55 + g * 130 + i * 32, 188, i + 1, GREY, size=14)
        s.text(87 + g * 130, 34, t['start'] if k == 0 else t['one'] if k == 1 else t['knock'].format(k), bold=True, size=15)
    s.text(350, 216, t['dial'], size=15)
    s.save('02', lang, next(title))

    # 3 shadow and rest, true lengths: |(1,2,3)| = sqrt 14, shadow sqrt 12, rest sqrt 2
    s = Sheet(700, 270)
    k, ox, oy = 125, 110, 215
    a, b = k * sqrt(12), k * sqrt(2) * .999
    s.line(ox, oy, ox + a + 70, oy, PALE, 2)
    s.arrow(ox, oy, ox + a, oy - b, INK, 3.5)
    s.arrow(ox, oy, ox + a, oy, GREY, 3.5)
    s.arrow(ox + a, oy, ox + a, oy - b, ORANGE, 3.5)
    s.arrow(ox, oy, ox + k * sqrt(3), oy, BLUE, 5)
    s.path(f'M{ox + a - 15} {oy}v-15h15', stroke=GREY, width=1.5)
    c = ';' if lang == 'vi' else ','
    s.text(ox + k * sqrt(3) - 20, oy + 28, f"{t['old']} (1{c} 1{c} 1)", BLUE, 'end', bold=True)
    s.text(ox + a, oy + 28, f"{t['shadow']} (2{c} 2{c} 2)", GREY, 'end', bold=True)
    s.text(ox + a / 2 - 20, oy - b / 2 - 16, f"{t['got']} (1{c} 2{c} 3)", INK, 'end', bold=True)
    s.text(ox + a + 12, oy - b / 2 - 4, f'(\u22121{c} 0{c} 1)', ORANGE, 'start', bold=True)
    s.text(ox + a + 130, oy - b - 14, t['rest'], ORANGE, 'end', bold=True)
    s.save('03', lang, next(title))

    # 4 Ritz values
    s = Sheet(700, 400)

    def at(n, v):
        return 50 + 27 * n, 330 - 98 * v
    for v in (0, 1, 2, 3):
        s.line(60, at(0, v)[1], 610, at(0, v)[1], PALE, 1.5)
        s.text(48, at(0, v)[1] + 5, v, GREY, 'end', 15)
    for n in (1, 5, 10, 15, 20):
        s.text(at(n, 0)[0], 356, n, GREY, size=15)
    s.text(at(10, 0)[0], 384, t['knocks'], size=15)
    s.text(60, 18, t['values'], at='start', size=15)
    for n, row in enumerate(RITZ, 1):
        for j, v in enumerate(row):
            s.dot(*at(n, v), ORANGE if j >= len(row) - 2 and v > 2.01 else BLUE, 4)
    for v in LONG:
        s.line(628, at(0, v)[1], 660, at(0, v)[1], INK, 1.2 if v <= 2 else 3)
    s.text(644, 18, t['true'], size=15)
    for v in (2.5, 3):
        s.text(666, at(0, v)[1] + 5, num(v), at='start', size=15)
    s.save('04', lang, next(title))

    # 5 the bowl: curves of equal height
    s = Sheet(700, 400)
    k, ox, oy = 225, 300, 350

    def q(x, y):
        return ox + k * float(x), oy - k * float(y)
    s.arrow(60, oy, 660, oy, GREY, 1.5)
    s.arrow(ox, 385, ox, 12, GREY, 1.5)
    s.text(662, oy + 24, t['x'], GREY, 'end', 15)
    s.text(ox - 10, 24, t['y'], GREY, 'end', 15)
    centre = STEPS[-1]
    (a, b), (_, d) = BOWL
    # with A = L L^T the curve c + r L^-T (cos, sin) has one height
    l11 = sqrt(a)
    l21 = b / l11
    l22 = sqrt(d - l21 ** 2)
    low = [.5 * sum(x * sum(BOWL[i][j] * y for j, y in enumerate(p)) for i, x in enumerate(p)) - p[0] - 2 * p[1] for p in ([0, 0], STEPS[0], centre)]
    for r in (sqrt(2 * float(low[0] - low[2])), .8, .5, sqrt(2 * float(low[1] - low[2]))):
        pts = []
        for n in range(121):
            u, v = r * cos(n * pi / 60), r * sin(n * pi / 60)
            y = v / l22
            pts.append(q(float(centre[0]) + (u - l21 * y) / l11, float(centre[1]) + y))
        s.curve(pts, '#c9c5ba', 1.5)
    for v in (.5,):
        s.line(*q(v, 0), q(v, 0)[0], oy + 6, GREY, 1.5)
        s.text(q(v, 0)[0], oy + 24, num(v), GREY, size=14)
        s.line(ox - 6, q(0, v)[1], ox, q(0, v)[1], GREY, 1.5)
        s.rect(ox - 32, q(0, v)[1] - 9, 24, 18, '#fff', 'none')
        s.text(ox - 10, q(0, v)[1] + 5, num(v), GREY, 'end', 14)
    p0, p1, p2 = q(0, 0), q(*STEPS[0]), q(*centre)
    s.arrow(*p0, *p1, BLUE, 3.5)
    s.arrow(*p1, *p2, ORANGE, 3.5)
    s.dot(*p0, INK, 5)
    c = ';' if lang == 'vi' else ','
    for (px, py), ty, name, where, colour in ((p2, 120, 'second', f'(1/11{c} 7/11)', ORANGE), (p1, 220, 'first', f'(1/4{c} 1/2)', BLUE)):
        s.line(px + 8, py - (4 if colour == ORANGE else 0), 496, ty, colour, 1.2, '3 4')
        s.text(504, ty + 5, f'{t[name]}: {where}', colour, 'start', bold=True)
    s.save('05', lang, next(title))

    s = Sheet(700, 218)
    s.road(t['road'])
    s.save('06', lang, next(title))


both(draw, TEXT)
