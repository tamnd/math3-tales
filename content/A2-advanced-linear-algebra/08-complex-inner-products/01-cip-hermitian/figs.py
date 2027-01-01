"""The pictures of A2 8.1: hands on dials, the old rule, the new ruler, the two orders, a quarter turn of the box, the plate that is turned over."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOX, PLATE, I, U, V, Z, dot, star, times

TEXT = {
    'en': dict(
        turn='times i', t1='Multiplying by i is a quarter turn against the clock', z='z = 2 + i', bar='conjugate 2 − i', size='size √5', level='level line', t2='The number 2 + i as a hand, its size and its mirror image',
        first='first entry 1', second='second entry i', add='sum', old1='1 · 1 = 1', old2='i · i = −1', olds='1 − 1 = 0', t3='The old rule: the two squares cancel each other', new1='mirror image of 1 is 1', new2='mirror image of i is −i',
        p1='1 · 1 = 1', p2='(−i) · i = 1', news='1 + 1 = 2', t4='The new rule: both products point to the right, and the sum is 2', uv='⟨u, v⟩ = 2 − 6i', vu='⟨v, u⟩ = 2 + 6i', t5='The answers of the ruler for the two orders are mirror images',
        u='u = (1, i)', iu='iu = (i, −1)', real='as four real numbers', four1='(1, 0, 0, 1)', four2='(0, 1, −1, 0)', rules='between the two arrows: old rule 0, new ruler 2i', t6='The box and the box with both hands turned by a quarter turn',
        a='A', at='turned over', astar='mirrored: A*', t7='The conjugate transpose of a plate in two steps',
        road=[('Old rule', '(1, i) has length 0'), ('Mirror one factor', 'one hand turned back'), ('Length', 'its square: 1 + 1 = 2'), ('Two arrows', 'the order matters'), ('Three rules', 'what a ruler must do'), ('Conjugate transpose', 'turn over and mirror')], t8='The steps of the tale'),
    'vi': dict(
        turn='nhân với i', t1='Nhân với i là quay một phần tư vòng ngược chiều kim đồng hồ', z='z = 2 + i', bar='số liên hợp 2 − i', size='độ lớn √5', level='đường ngang', t2='Số 2 + i như một chiếc kim, độ lớn và ảnh trong gương của nó',
        first='số thứ nhất: 1', second='số còn lại: i', add='tổng', old1='1 · 1 = 1', old2='i · i = −1', olds='1 − 1 = 0', t3='Quy tắc cũ: hai bình phương triệt tiêu nhau', new1='ảnh của 1 là 1', new2='ảnh của i là −i',
        p1='1 · 1 = 1', p2='(−i) · i = 1', news='1 + 1 = 2', t4='Quy tắc mới: cả hai tích đều chỉ sang phải, tổng bằng 2', uv='⟨u, v⟩ = 2 − 6i', vu='⟨v, u⟩ = 2 + 6i', t5='Hai kết quả của thước ứng với hai thứ tự là ảnh của nhau trong gương',
        u='u = (1, i)', iu='iu = (i, −1)', real='viết bằng bốn số thực', four1='(1, 0, 0, 1)', four2='(0, 1, −1, 0)', rules='đo giữa hai mũi tên: quy tắc cũ 0, thước mới 2i', t6='Chiếc hộp, và chiếc hộp sau khi cả hai kim quay một phần tư vòng',
        a='A', at='đã lật', astar='đã soi gương: A*', t7='Lập ma trận chuyển vị liên hợp qua hai bước',
        road=[('Quy tắc cũ', '(1, i) có độ dài 0'), ('Soi gương một thừa số', 'gỡ bỏ phần quay'), ('Độ dài', 'bình phương: 1 + 1 = 2'), ('Hai mũi tên', 'thứ tự có ý nghĩa'), ('Ba tính chất', 'thế nào là cây thước'), ('Chuyển vị liên hợp', 'lật rồi soi gương')], t8='Các bước của câu chuyện'),
}


def dial(s, x, y, r, z, unit, colour=ORANGE):
    """A round dial with one hand. The hand is the complex number z, and unit is the length of 1 on the sheet."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.line(x - r, y, x + r, y, PALE, 1.5)
    s.line(x, y - r, x, y + r, PALE, 1.5)
    s.arrow(x, y, x + float(z.re) * unit, y - float(z.im) * unit, colour, 4, head=12)
    s.dot(x, y, INK, 3.5)


def box(s, x, y, hands, r=40, unit=28, colour=ORANGE):
    """The flat box with its dials. (x, y) is the left upper corner. It returns the width."""
    wide = len(hands) * (2 * r + 14) + 14
    s.rect(x, y, wide, 2 * r + 28, SAND, INK, 2, r=8)
    for k, z in enumerate(hands):
        dial(s, x + 14 + r + k * (2 * r + 14), y + 14 + r, r, z, unit, colour)
    return wide


def says(z):
    """2 - 6i as words with a real minus sign."""
    re, im = z.re, z.im
    part = {1: 'i', -1: '−i'}.get(im, f'{im}i'.replace('-', '−'))
    if not im:
        return str(re).replace('-', '−')
    if not re:
        return part
    return f'{re} {"+" if im > 0 else "−"} {part.lstrip("−")}'.replace('-', '−')


def draw(lang, t, num):
    # 1: quarter turns
    s = Sheet(700, 214)
    z = Z(1)
    for k in range(3):
        x = 110 + k * 240
        dial(s, x, 96, 66, z, 52)
        s.text(x, 194, says(z), bold=True, size=18)
        if k < 2:
            s.arrow(x + 82, 96, x + 158, 96, INK, 2)
            s.text(x + 120, 82, t['turn'], size=15)
        z = I * z
    s.save('01', lang, t['t1'])

    # 2: 2 + i and its mirror image
    s = Sheet(700, 280)
    p = s.plane(180, 142, 90, (-1, 3), (-1, 1), num=num)
    s.line(*p(0, 0), *p(2, 0), INK, 2, '5 5')
    s.line(*p(2, 0), *p(2, 1), INK, 2, '5 5')
    s.arrow(*p(0, 0), *p(2, 1), ORANGE, 4)
    s.arrow(*p(0, 0), *p(2, -1), BLUE, 4)
    s.text(p(2, 1)[0] + 14, p(2, 1)[1] + 2, t['z'], at='start', bold=True)
    s.text(p(2, -1)[0] + 14, p(2, -1)[1] + 8, t['bar'], at='start', bold=True)
    s.text(258, 80, t['size'], at='middle')
    s.text(p(1, 0)[0] + 24, 134, '2')
    s.text(p(2, .5)[0] + 12, p(2, .5)[1] + 5, '1', at='start')
    s.text(p(3, 0)[0] + 26, 147, t['level'], at='start', size=15)
    s.save('02', lang, t['t2'])

    # 3 and 4: the rule on the box, row by row
    for name, left, words, sums, title in (('03', BOX, (t['old1'], t['old2']), t['olds'], t['t3']), ('04', tuple(a.conj() for a in BOX), (t['p1'], t['p2']), t['news'], t['t4'])):
        s = Sheet(700, 250)
        unit = 42
        for k in range(2):
            y = 66 + k * 112
            dial(s, 70, y, 48, left[k], unit, BLUE if name == '04' else ORANGE)
            s.text(134, y + 7, '·', size=26, bold=True)
            dial(s, 198, y, 48, BOX[k], unit)
            s.text(268, y + 7, '=', size=22)
            dial(s, 338, y, 48, left[k] * BOX[k], unit, INK)
            s.text(400, y + 6, words[k], at='start')
        s.line(512, 20, 512, 228, PALE, 2)
        s.text(600, 40, t['add'], bold=True)
        whole = left[0] * BOX[0] + left[1] * BOX[1]
        x0 = 556
        s.line(524, 122, 690, 122, PALE, 1.5)
        s.arrow(x0, 104, x0 + unit, 104, INK, 4)
        end = x0 + unit + unit * float((left[1] * BOX[1]).re)
        s.arrow(x0 + unit, 122 if name == '03' else 104, end, 122 if name == '03' else 104, INK, 4)
        s.dot(x0, 104, INK, 4)
        s.text(604, 172, sums, bold=True, size=18)
        assert whole == Z(0 if name == '03' else 2)
        s.save(name, lang, title)

    # 5: the two answers
    s = Sheet(700, 330)
    p = s.plane(250, 165, 21, (-4, 10), (-6, 6), num=num, step=2)
    a, b = dot(U, V), dot(V, U)
    s.arrow(*p(0, 0), *p(float(a.re), float(a.im)), ORANGE, 4)
    s.arrow(*p(0, 0), *p(float(b.re), float(b.im)), BLUE, 4)
    s.line(*p(2, -5.4), *p(2, 5.4), GREY, 1.5, '5 5')
    s.text(p(2, 6)[0] + 14, p(2, 6)[1] + 12, t['vu'], at='start', bold=True)
    s.text(p(2, -6)[0] + 14, p(2, -6)[1] - 2, t['uv'], at='start', bold=True)
    s.save('05', lang, t['t5'])

    # 6: the box and i times the box
    s = Sheet(700, 250)
    box(s, 30, 44, BOX, 46, 38)
    box(s, 440, 44, times(I, BOX), 46, 38, BLUE)
    s.text(30 + 110, 30, t['u'], bold=True)
    s.text(440 + 110, 30, t['iu'], bold=True)
    s.arrow(270, 104, 422, 104, INK, 2)
    s.text(346, 92, t['turn'], size=15)
    s.text(346, 194, t['real'], size=14)
    s.text(140, 194, t['four1'])
    s.text(550, 194, t['four2'])
    s.line(30, 208, 670, 208, PALE, 1.5)
    s.text(350, 234, t['rules'], bold=True)
    s.save('06', lang, t['t6'])

    # 7: turning a plate over
    s = Sheet(700, 190)
    flipped = [[PLATE[j][i] for j in range(2)] for i in range(2)]
    paint = {(0, 0): (SAND, 1), (1, 1): (SAND, 1), (0, 1): (ORANGE, .25), (1, 0): (BLUE, .22)}
    for x, rows, label, turned in ((40, PLATE, t['a'], False), (278, flipped, t['at'], True), (516, star(PLATE), t['astar'], True)):
        s.matrix(x, 54, [[says(c) for c in row] for row in rows], w=70, h=46, fill=lambda i, j, turned=turned: paint[(j, i) if turned else (i, j)])
        s.text(x + 72, 34, label, bold=True)
    for x in (206, 444):
        s.arrow(x, 102, x + 52, 102, INK, 2)
    s.save('07', lang, t['t7'])

    # 8: the road
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['t8'])


both(draw, TEXT)
assert abs(sqrt(5) - 2.236) < .001
