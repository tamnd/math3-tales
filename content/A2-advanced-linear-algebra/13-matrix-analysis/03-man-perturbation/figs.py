"""The six pictures of A2 13.3, drawn from the two rods and the moth in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ANSWERS, NEAREST, SHIFT, A, C, G, inverse, plus, push

TEXT = {
    'en': dict(
        handles=['first handle', 'second handle'], dials=['first dial', 'second dial'], rods=['x + y', 'x + 1.01 y'], turns=['x turns', 'y turns'],
        two=['the two rods', 'the machine next door'], right='right', moth='with the moth', scales=['x', 'y'],
        three=['all pushes', 'crossed rods', 'the two rods'], plates=['no inverse', 'the two rods', '(2, 0) is exact'], far=['1/201 away', '1/200 away'],
        digits='good digits', kap='condition', left='left',
        road=[('A moth', '0.01 on the needle'), ('A wrong answer', '(2, 0), not (1, 1)'), ('The inverse', 'it holds the hundreds'),
              ('Condition number', 'the greatest factor'), ('Residual', 'a small one can deceive'), ('Backward error', 'a neighbour’s answer')],
        titles=['Two handles below, two rods, and two dials above. The dials show x + y and x + 1.01 y. A moth sits at the needle of the second',
                'Two planes. On the left two lines that nearly coincide, with the points (1, 1) and (2, 0). On the right two lines at a right angle through (1, 1)',
                'A square, a diamond and a strip as thin as a line',
                'Three plates in a row: 200/201 1 over 202/201 1.01, then 1 1 over 1 1.01, then 1 1 over 1.005 1.01',
                'Three rows of sixteen boxes. For the condition 1 all are blue, for 1000 thirteen, for ten to the eighth eight',
                'Six steps: moth, wrong answer, inverse, condition number, residual, backward error']),
    'vi': dict(
        handles=['tay quay thứ nhất', 'tay quay thứ hai'], dials=['mặt số thứ nhất', 'mặt số thứ hai'], rods=['x + y', 'x + 1,01 y'], turns=['x vòng', 'y vòng'],
        two=['hai thanh sắt', 'cỗ máy phòng bên'], right='đúng', moth='khi có bướm', scales=['x', 'y'],
        three=['mọi cú đẩy', 'máy phòng bên', 'hai thanh sắt'], plates=['không có nghịch đảo', 'hai thanh sắt', '(2; 0) thành đúng'], far=['cách 1/201', 'cách 1/200'],
        digits='chữ số còn tin được', kap='số điều kiện', left='còn',
        road=[('Con bướm đêm', '0,01 trên cây kim'), ('Kết quả sai', '(2; 0) thay cho (1; 1)'), ('Ma trận nghịch đảo', 'chứa những số hàng trăm'),
              ('Số điều kiện', 'lớn lên nhiều nhất mấy lần'), ('Phần dư', 'nhỏ mà vẫn có thể lừa'), ('Sai số lùi', 'đúng cho nhà hàng xóm')],
        titles=['Hai tay quay ở dưới, hai thanh, hai mặt số ở trên. Hai mặt số chỉ x + y và x + 1,01 y. Con bướm đậu ở kim mặt số thứ hai',
                'Hai mặt phẳng. Bên trái hai đường gần như trùng nhau, có điểm (1; 1) và (2; 0). Bên phải hai đường vuông góc đi qua (1; 1)',
                'Một hình vuông, một hình thoi và một dải mỏng như một đoạn thẳng',
                'Ba tấm biển cạnh nhau: 200/201 1 và 202/201 1,01, rồi 1 1 và 1 1,01, rồi 1 1 và 1,005 1,01',
                'Ba hàng, mỗi hàng mười sáu ô. Với số điều kiện 1 cả hàng xanh, với 1000 còn mười ba ô, với mười mũ tám còn tám ô',
                'Sáu bước: con bướm, kết quả sai, ma trận nghịch đảo, số điều kiện, phần dư, sai số lùi']),
}


def pair(num, v):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def moth(s, x, y):
    for side in (-1, 1):
        s.add(f'<ellipse cx="{x + side * 9}" cy="{y - 3}" rx="10" ry="6.5" fill="#b9a68a" stroke="{INK}" stroke-width="1" transform="rotate({side * -24} {x + side * 9} {y - 3})"/>')
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="3" ry="8" fill="#6b5a45"/>')
    s.line(x - 1, y - 7, x - 5, y - 15, INK, 1)
    s.line(x + 1, y - 7, x + 5, y - 15, INK, 1)


def machine(t, num):
    s = Sheet(700, 370)
    dials, handles = ((190, 92), (510, 92)), ((190, 290), (510, 290))
    for k, (x, y) in enumerate(dials):
        for j, (hx, hy) in enumerate(handles):
            s.line(x + (-14 if j == 0 else 14), y + 60, hx + (-14 if k == 0 else 14), hy - 30, (BLUE, ORANGE)[k], 5)
    for k, (x, y) in enumerate(dials):
        s.add(f'<circle cx="{x}" cy="{y}" r="58" fill="{SAND}" stroke="{INK}" stroke-width="2.5"/>')
        s.arrow(x, y + 14, x + 36, y - 16, INK, 4, head=13)
        s.dot(x, y + 14, INK, 5)
        s.text(x, y + 44, t['rods'][k], size=15, bold=True)
        s.text(x - 72 if k == 0 else x + 72, y + 5, t['dials'][k], at='end' if k == 0 else 'start', size=15)
    moth(s, 510 + 34, 92 - 26)
    for k, (x, y) in enumerate(handles):
        s.add(f'<circle cx="{x}" cy="{y}" r="28" fill="#e3c982" stroke="{INK}" stroke-width="2.5"/>')
        s.line(x, y, x + 38, y + 14, INK, 6)
        s.dot(x + 38, y + 14, INK, 8)
        s.text(x - 42 if k == 0 else x + 60, y + 2, t['handles'][k], at='end' if k == 0 else 'start', size=15)
        s.text(x - 42 if k == 0 else x + 60, y + 24, t['turns'][k], at='end' if k == 0 else 'start', size=15, bold=True)
    return s


def crossing(t, num):
    s = Sheet(700, 360)
    for k in range(2):
        p = s.plane(60 + 345 * k, 290, 86, (0, 3), (0, 2), num=num, names=t['scales'])
        s.text(60 + 345 * k + 130, 28, t['two'][k], bold=True)
        s.line(*p(0, 2), *p(2, 0), BLUE, 3.5)
        if k == 0:
            y0, x1 = (2 + C) / (1 + C), 2 + C
            s.line(*p(0, float(y0)), *p(float(x1), 0), ORANGE, 2)
            for x, word in ((ANSWERS[0], t['right']), (ANSWERS[1], t['moth'])):
                s.dot(*p(*map(float, x)), INK if x == (1, 1) else ORANGE, 7)
                s.text(p(*map(float, x))[0] + 14, p(*map(float, x))[1] - 26, pair(num, x), at='start', bold=True)
                s.text(p(*map(float, x))[0] + 14, p(*map(float, x))[1] - 7, word, at='start', size=15)
        else:
            s.line(*p(0, 0), *p(2, 2), ORANGE, 3.5)
            y = push(inverse(G), (2, -C))
            s.dot(*p(*map(float, y)), ORANGE, 7)
            s.dot(*p(1, 1), INK, 5)
            s.text(p(1, 1)[0] + 16, p(1, 1)[1] + 5, pair(num, (1, 1)), at='start', bold=True)
    return s


def strips(t, num):
    s = Sheet(700, 300)
    square = ((1, 1), (-1, 1), (-1, -1), (1, -1))
    for k, m in enumerate((((1, 0), (0, 1)), G, A)):
        p = s.plane(118 + 232 * k, 162, 44, (-2, 2), (-2, 2), numbers=False)
        for i in (-2, 2):
            s.text(p(i, 0)[0] - (0 if i < 0 else 4), p(0, 0)[1] + 20, num(i), GREY, size=14)
        s.poly([p(*map(float, push(m, v))) for v in square], (SAND, BLUE, ORANGE)[k], (INK, BLUE, ORANGE)[k], 2.5, 1 if k == 0 else .3)
        s.text(118 + 232 * k, 28, t['three'][k], bold=True)
    return s


def neighbours(t, num):
    def words(v):
        return num(float(v), 3) if abs(v) != 1 and v.denominator not in (1, 100) else num(float(v))
    s = Sheet(700, 236)
    assert plus(A, NEAREST)[0][0].denominator == 201
    left, right = plus(A, NEAREST), plus(A, SHIFT)
    rows = ([['200/201', '1'], ['202/201', num(1.01)]], [[words(a) for a in r] for r in A], [[words(a) for a in r] for r in right])
    assert [round(float(a), 3) for r in left for a in r] == [.995, 1, 1.005, 1.01]
    for k, m in enumerate(rows):
        x, w = 24 + 238 * k, 80
        s.matrix(x, 76, m, w, 44, lambda i, j, k=k: (SAND, 1) if k == 1 or j == 1 or (k == 2 and i == 0) else (ORANGE, .3))
        s.text(x + 82, 48, t['plates'][k], bold=True)
    s.text(106, 206, t['far'][0], size=15)
    s.text(582, 206, t['far'][1], size=15)
    s.arrow(330, 184, 200, 200, INK, 2)
    s.arrow(360, 184, 490, 200, INK, 2)
    return s


def digits(t, num):
    s = Sheet(700, 236)
    s.text(176, 30, t['kap'], at='end', size=15)
    s.text(196, 30, t['digits'], at='start', size=15)
    for r, (name, lost) in enumerate((('1', 0), ('1000', 3), ('10⁸', 8))):
        y = 48 + 58 * r
        s.text(176, y + 26, name, at='end', size=18, bold=True)
        for c in range(16):
            good = c < 16 - lost
            s.rect(196 + 27 * c, y, 24, 40, BLUE if good else PALE, r=3, opacity=.85 if good else 1)
        s.text(642, y + 26, num(16 - lost), size=18, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (machine, crossing, strips, neighbours, digits, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
