"""The seven pictures of A1 6.1, drawn from the arrows of sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import B, F, O, T, U, V, W, add, times

BRASS = '#b58b45'
RED = '#b23a2e'
TEXT = {
    'en': dict(
        inn='before the gate', out='after the gate', right='steps to the right', fwd='steps forward', push='push', shapes=['a square', 'a wheel', 'a cube'],
        outs=['a rectangle', 'an oval', 'a flat square'], gate='gate', add='add', two=['u and v', 'u + v', 'T(u) and T(v)', 'the same arrow'],
        skip='a quick look first', oliver='Oliver pushes once', alice='Alice pushes twice', stretch='3 times', once='added after the gate', bundle='added before the gate', missing='one step is missing',
        stick='broomstick', twice=['twice', '(2, 1)'], really='what (4, 0) becomes', nail='nail', nothing='Nothing',
        road=[('Zero', 'does it stay zero?'), ('Rule 1', 'add before = after'), ('Rule 2', 'stretch before = after'), ('Linear', 'pushes for free')], fail='not linear', no='no', yes='yes',
        titles=['Three brass gates turn a square into a rectangle, a wheel into an oval and a cube into a flat square',
                'Three arrows before the stretch gate and the same arrows after it, twice as wide and just as high',
                'A diagram with two roads from the arrows u and v to the arrow (8, 3)',
                'The arrow (2, 1) and the arrow three times as long, before and after the gate, with a dashed line for each unit of length',
                'The red gate: the results of two pushes end at (6, 3), the result of one push ends at (5, 3)',
                'A straight broomstick before the bending gate and a curved one after it',
                'Three questions in a row that lead to the word linear, with a way out for each no']),
    'vi': dict(
        inn='trước cổng', out='sau cổng', right='số bước sang phải', fwd='số bước lên trước', push='đẩy', shapes=['miếng gỗ vuông', 'bánh xe', 'khối lập phương'],
        outs=['hình chữ nhật', 'hình bầu dục', 'hình vuông bẹp'], gate='cổng', add='cộng', two=['u và v', 'u + v', 'T(u) và T(v)', 'cùng một mũi tên'],
        skip='thử nhanh trước', oliver='Oliver đẩy một lần', alice='Alice đẩy hai lần', stretch='gấp 3', once='cộng sau khi qua cổng', bundle='cộng trước khi qua cổng', missing='thiếu mất một bước',
        stick='cán chổi', twice=['gấp đôi', '(2, 1)'], really='(4, 0) thật ra thành', nail='đinh', nothing='Cái không',
        road=[('Vector 0', 'có đứng yên không?'), ('Điều 1', 'cộng trước = sau'), ('Điều 2', 'kéo trước = sau'), ('Tuyến tính', 'đỡ phải đẩy nhiều')], fail='không tuyến tính', no='không', yes='có',
        titles=['Ba cánh cổng đồng biến miếng gỗ vuông thành hình chữ nhật, bánh xe thành hình bầu dục, khối lập phương thành hình vuông bẹp',
                'Ba mũi tên trước cổng kéo giãn và chính ba mũi tên ấy sau cổng, rộng gấp đôi mà cao như cũ',
                'Sơ đồ hai lối đi từ hai mũi tên u, v đến mũi tên (8, 3)',
                'Mũi tên (2, 1) và mũi tên dài gấp ba, trước và sau cổng, có vạch chia từng đoạn bằng nhau',
                'Cổng đỏ: đẩy hai lần thì tới (6, 3), đẩy một lần chỉ tới (5, 3)',
                'Cán chổi thẳng trước cổng uốn cong và cán chổi cong sau cổng',
                'Ba câu hỏi nối tiếp dẫn đến chữ tuyến tính, mỗi câu trả lời không có một lối ra']),
}


def arch(s, x, y, w=50, h=96, colour=BRASS):
    """A gate that stands on the floor at (x, y)."""
    r = w / 2
    s.path(f'M{x-r} {y}V{y-h+r}A{r} {r} 0 0 1 {x+r} {y-h+r}V{y}', '#fbf3df', colour, 7)
    s.line(x, y - 4, x, y - h + 6, colour, 1.5)
    s.dot(x + 7, y - h * .42, colour, 3)


def pt(v):
    return f'({v[0]:g}, {v[1]:g})'.replace('-', '−')


def three_gates(t, num):
    s, y = Sheet(700, 210), 150
    for i, x in enumerate((8, 242, 476)):
        s.rect(x, 14, 216, 184, SAND, r=8)
        arch(s, x + 92, y, 44, 92)
        a, b = x + 38, x + 164
        if i == 0:
            s.rect(a - 20, y - 60, 40, 40, BLUE, INK, opacity=.5)
            s.rect(b - 40, y - 60, 80, 40, BLUE, INK, opacity=.5)
        elif i == 1:
            for cx, rx, ry in ((a, 22, 22), (b, 40, 22)):
                s.add(f'<ellipse cx="{cx}" cy="{y-40}" rx="{rx}" ry="{ry}" fill="{ORANGE}" fill-opacity=".35" stroke="{INK}" stroke-width="2"/>')
                for u, w in ((1, 0), (0, 1), (.7, .7), (.7, -.7)):
                    s.line(cx - rx * u, y - 40 - ry * w, cx + rx * u, y - 40 + ry * w, INK, 1.2)
        else:
            s.poly([(a - 24, y - 56), (a + 10, y - 56), (a + 10, y - 22), (a - 24, y - 22)], BLUE, INK, 1.5, .45)
            s.poly([(a - 24, y - 56), (a - 10, y - 70), (a + 24, y - 70), (a + 10, y - 56)], BLUE, INK, 1.5, .2)
            s.poly([(a + 10, y - 56), (a + 24, y - 70), (a + 24, y - 36), (a + 10, y - 22)], BLUE, INK, 1.5, .65)
            s.poly([(b - 31, y - 22), (b - 17, y - 36), (b + 17, y - 36), (b + 3, y - 22)], BLUE, INK, 1.5, .2)
        s.text(x + 14, 38, t['shapes'][i], at='start', size=15)
        s.text(x + 204, 184, t['outs'][i], at='end', size=15)
    return s


def floor(s, x0, y0, unit, xs, ys, name, t, num, step=1):
    p = s.plane(x0, y0, unit, xs, ys, step=step, num=num)
    s.text((p(xs[0], 0)[0] + p(xs[1], 0)[0]) / 2, y0 + 42, t['right'], GREY, size=14)
    s.text((p(xs[0], 0)[0] + p(xs[1], 0)[0]) / 2, p(0, ys[1])[1] - 46, name, size=16, bold=True)
    s.text(x0 + 10, p(0, ys[1])[1] - 18, t['fwd'], GREY, at='start', size=14)
    s.dot(*p(0, 0), INK, 4)
    return p


def stretch(t, num):
    s = Sheet(700, 272)
    p = floor(s, 82, 212, 34, (-1, 4), (0, 4), t['inn'], t, num)
    q = floor(s, 420, 212, 34, (-2, 7), (0, 4), t['out'], t, num)
    arch(s, 292, 212, 60, 130)
    s.text(292, 238, 'T', size=18, bold=True)
    for v, c, dx in (((3, 2), BLUE, 22), ((-1, 4), ORANGE, 0), ((0, 3), INK, 26)):
        for f, w in ((p, v), (q, T(v))):
            s.arrow(*f(0, 0), *f(*w), c)
            x, y = f(*w)
            s.text(x + dx, y + (5 if v == (0, 3) else -10), pt(w), c, size=15)
    return s


def two_roads(t, num):
    s = Sheet(700, 372)
    boxes = [(16, 40), (430, 40), (16, 214), (430, 214)]
    unit = 24
    sets = [[(O, U, BLUE, 'u'), (O, V, ORANGE, 'v')], [(O, U, BLUE, 'u'), (U, V, ORANGE, 'v'), (O, add(U, V), INK, 'u + v')],
            [(O, T(U), BLUE, 'T(u)'), (O, T(V), ORANGE, 'T(v)')], [(O, T(U), BLUE, 'T(u)'), (T(U), T(V), ORANGE, 'T(v)'), (O, T(add(U, V)), INK, '')]]
    for (x, y), arrows in zip(boxes, sets, strict=True):
        s.rect(x, y, 254, 126, '#ffffff', PALE, r=6)
        x0, y0 = x + 24, y + 104
        for i in range(10):
            s.line(x0 + i * unit, y0, x0 + i * unit, y0 - 3.4 * unit, PALE, 1)
        for j in range(4):
            s.line(x0, y0 - j * unit, x0 + 9 * unit, y0 - j * unit, PALE, 1)
        for a, d, c, word in arrows:
            b = add(a, d)
            side = -1 if word[-2:] in ('u', 'u)') or (word[-2:] in ('v', 'v)') and a != O) else 1
            s.text(x0 + (a[0] + d[0] / 2) * unit + side * 5, y0 - (a[1] + d[1] / 2) * unit + (-6 if side < 0 else 18), word, c, at='end' if side < 0 else 'start', size=14)
            s.arrow(x0 + a[0] * unit, y0 - a[1] * unit, x0 + b[0] * unit, y0 - b[1] * unit, c)
        s.dot(x0, y0, INK, 4)
    s.text(143, 30, f'u = {pt(U)}, v = {pt(V)}', size=16, bold=True)
    s.text(557, 30, f'u + v = {pt(add(U, V))}', size=16, bold=True)
    s.text(143, 362, f'T(u) = {pt(T(U))}, T(v) = {pt(T(V))}', size=16, bold=True)
    s.text(557, 362, f'T(u + v) = {pt(T(add(U, V)))}', size=16, bold=True)
    s.arrow(282, 103, 418, 103, INK, 3)
    s.text(350, 92, t['add'], size=16)
    s.arrow(282, 277, 418, 277, INK, 3)
    s.text(350, 266, t['add'], size=16)
    for x in (143, 557):
        s.arrow(x, 170, x, 210, BRASS, 4)
    s.text(157, 196, t['alice'], BRASS, at='start', size=16, bold=True)
    s.text(543, 196, t['oliver'], BRASS, at='end', size=16, bold=True)
    return s


def rule_two(t, num):
    s = Sheet(700, 262)
    p = floor(s, 36, 204, 25, (0, 7), (0, 4), t['inn'], t, num)
    q = floor(s, 346, 204, 25, (0, 13), (0, 4), t['out'], t, num)
    arch(s, 280, 204, 50, 100)
    s.text(280, 230, 'T', size=18, bold=True)
    for f, w in ((p, W), (q, T(W))):
        big = times(3, w)
        s.arrow(*f(0, 0), *f(*big), ORANGE, 2.5)
        for k in (1, 2):
            x, y = f(*times(k, w))
            s.line(x - 4, y - 9, x + 4, y + 9, ORANGE, 2)
        s.arrow(*f(0, 0), *f(*w), BLUE, 5, head=13)
        x, y = f(*w)
        s.text(x - 8, y - 14, pt(w), BLUE, size=16, bold=True)
        x, y = f(*big)
        s.text(x - 8, y - 12, pt(big), ORANGE, size=16, bold=True)
    return s


def red_gate(t, num):
    s = Sheet(700, 312)
    p = floor(s, 60, 248, 46, (0, 7), (0, 4), t['out'], t, num)
    a, b, one = F(U), F(V), F(add(U, V))
    two = add(a, b)
    s.arrow(*p(0, 0), *p(*a), BLUE)
    s.arrow(*p(*a), *p(*two), BLUE)
    s.arrow(*p(0, 0), *p(*one), RED, 2.5, '7 5')
    s.dot(*p(*two), BLUE, 6)
    s.dot(*p(*one), RED, 6)
    x, y = p(*a)
    s.text(x - 8, y - 12, f'F(u) = {pt(a)}', BLUE, size=15)
    x, y = p(*add(a, (2, .5)))
    s.text(x - 4, y - 12, '+ F(v)', BLUE, size=15)
    s.arrow(p(*one)[0] + 8, p(*one)[1] - 14, p(*two)[0] - 8, p(*two)[1] - 14, INK, 1.8, head=8)
    s.text((p(*one)[0] + p(*two)[0]) / 2, p(*one)[1] - 24, t['missing'], size=14)
    s.rect(420, 96, 270, 64, SAND, r=8)
    s.line(434, 116, 466, 116, BLUE, 3)
    s.text(474, 121, f"{t['once']}: {pt(two)}", BLUE, at='start', size=14)
    s.line(434, 142, 466, 142, RED, 3, '7 5')
    s.text(474, 147, f"{t['bundle']}: {pt(one)}", RED, at='start', size=14)
    s.add(kit.person('oliver', 470, 296, .85, arm=0))
    s.line(500, 226, 556, 226, INK, 4)
    s.text(528, 216, t['nothing'], GREY, size=15, italic=True)
    return s


def bending(t, num):
    s = Sheet(700, 280)
    p = floor(s, 150, 224, 29, (-4, 4), (0, 4), t['inn'], t, num)
    q = floor(s, 512, 224, 29, (-4, 4), (0, 4), t['out'], t, num)
    arch(s, 340, 224, 56, 118)
    s.text(340, 250, 'B', size=18, bold=True)
    s.line(*p(-4, 0), *p(4, 0), ORANGE, 7)
    s.text(p(-2, 0)[0], p(0, 0)[1] - 14, t['stick'], ORANGE, size=15)
    pts = [B((x / 8, 0)) for x in range(-32, 33)]
    s.curve([q(*v) for v in pts], ORANGE, 7)
    for x in (2, 4):
        s.dot(*p(x, 0), BLUE, 5)
        s.dot(*q(*B((x, 0))), BLUE, 6)
    s.text(q(2, 1)[0] + 12, q(2, 1)[1] + 18, pt(B((2, 0))), BLUE, size=14, at='start')
    s.text(q(4, 4)[0] - 14, q(4, 4)[1] + 6, pt(B((4, 0))), BLUE, size=14, at='end')
    s.ring(*q(4, 2), 6, colour=INK, dash='', width=2)
    for k, word in enumerate(t['twice']):
        s.text(q(4, 2)[0] + 14, q(4, 2)[1] + 2 + 18 * k, word, INK, size=14, at='start')
    return s


def questions(t, num):
    s = Sheet(700, 214)
    s.add('<g transform="translate(0 14)">')
    s.text(83, 14, t['skip'], GREY, size=14, italic=True)
    w, h = 150, 74
    for i, (a, b) in enumerate(t['road']):
        x = 8 + i * 178
        last = i == 3
        s.rect(x, 24, w, h, BLUE if last else SAND if i else 'none', None if i == 0 else BLUE if last else GREY, r=10, opacity=.18 if last else 1)
        if i == 0:
            s.path(f'M{x} 24h{w}v{h}h{-w}z', 'none', GREY, 1.5, extra='stroke-dasharray="6 5"')
        s.text(x + w / 2, 54, a, size=17, bold=True)
        s.text(x + w / 2, 80, b, size=14)
        if not last:
            s.arrow(x + w + 2, 61, x + 177, 61, INK)
            s.text(x + w + 14, 50, t['yes'], size=14)
            s.arrow(x + w / 2, 100, x + w / 2, 150, RED, 2.2)
            s.text(x + w / 2 + 10, 130, t['no'], RED, at='start', size=14)
    s.rect(8, 152, 506, 36, RED, RED, r=8, opacity=.12)
    s.text(261, 176, t['fail'], RED, size=16, bold=True)
    s.add('</g>')
    return s


PICTURES = [three_gates, stretch, two_roads, rule_two, red_gate, bending, questions]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
