"""The seven pictures of A2 4.2, drawn from the machine in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import RAILS, THINGS, TRUNK, P, shares, tidy

GREEN = '#3f7f5f'  # the third part; it always has its own words beside it
LAMP = '#e8c24a'
TEXT = {
    'en': dict(
        sep=', ', wall='the wall', bucket='bucket', chair='chair', broom='broom', cat='Euclid', trunk='trunk', keeps='P keeps', takes='P takes away', rails='rails along',
        before='rods (1, 0) and (0, 1)', after='rods (1, 0) and (2, 1)', arrives='arrives at', slant='aslant', right='at a right angle', far='from the lamp: 2', near='from the lamp: 0',
        place='the place', total='the sum', onwall='along the wall', onrail='along the rail',
        road=[('P² = P', 'the second time: nothing'), ('Image', 'the wall'), ('Kernel', 'the rails'), ('Direct sum', 'image ⊕ kernel'),
              ('Many parts', 'one machine for each')],
        aside=('Right angle?', 'only if Pᵀ = P'),
        titles=['A floor in front of a wall: bucket, chair and broom slide aslant to the wall, and a cat sits there already',
                'A parallelogram: the arrow to the chair (3, 2) is the sum of (−1, 0) along the wall and (4, 2) along the rail',
                'Two plates of one machine: rows 1 −2 and 0 0 with the usual rods, rows 1 0 and 0 0 with the rods (1, 0) and (2, 1)',
                'A trunk at (2, 2) and four arrows from it to the wall, to −2, 0, 2 and 4',
                'Two floors: on slanted rails the broom goes from (0, 1) to (−2, 0), at a right angle it goes to (0, 0)',
                'The place (2, 3, 5) goes to three machines; they keep (−1, 0, 0), (−2, −2, 0) and (5, 5, 5), and the sum is (2, 3, 5)',
                'P² = P, image, kernel, direct sum, many parts; and beside this way the question of the right angle']),
    'vi': dict(
        sep='; ', wall='bức tường', bucket='xô', chair='ghế', broom='chổi', cat='Euclid', trunk='rương', keeps='P giữ lại', takes='phần đẩy mất', rails='ray theo',
        before='hai thanh (1; 0) và (0; 1)', after='hai thanh (1; 0) và (2; 1)', arrives='về tới', slant='ray chéo', right='ray vuông góc', far='cách đèn: 2', near='cách đèn: 0',
        place='chỗ ban đầu', total='tổng', onwall='dọc theo tường', onrail='dọc theo ray',
        road=[('P² = P', 'lần hai: không đổi gì'), ('Ảnh', 'bức tường'), ('Hạt nhân', 'các đường ray'), ('Tổng trực tiếp', 'ảnh ⊕ hạt nhân'),
              ('Nhiều phần', 'mỗi phần một máy')],
        aside=('Góc vuông?', 'chỉ khi Pᵀ = P'),
        titles=['Mặt sàn trước một bức tường: xô, ghế và chổi trượt chéo về tường, còn con mèo thì ngồi sẵn ở đó',
                'Hình bình hành: mũi tên tới cái ghế (3; 2) là tổng của (−1; 0) dọc theo tường và (4; 2) dọc theo đường ray',
                'Hai tấm biển của cùng một cái máy: hai hàng 1 −2 và 0 0 với bộ thanh quen thuộc, hai hàng 1 0 và 0 0 với bộ thanh (1; 0) và (2; 1)',
                'Cái rương ở (2; 2) và bốn mũi tên từ rương về tường, tới −2, 0, 2 và 4',
                'Hai mặt sàn: trên đường ray chéo chổi đi từ (0; 1) tới (−2; 0), trên đường ray vuông góc chổi đi tới (0; 0)',
                'Chỗ (2; 3; 5) đi vào ba cái máy; chúng giữ (−1; 0; 0), (−2; −2; 0) và (5; 5; 5), cộng lại được (2; 3; 5)',
                'P² = P, ảnh, hạt nhân, tổng trực tiếp, nhiều phần; và bên cạnh đường ấy là câu hỏi về góc vuông']),
}


def name(t, v):
    return '(' + t['sep'].join(str(x).replace('-', '\u2212') for x in v) + ')'


def lamp(s, x, y, r=8):
    s.dot(x, y, LAMP, r)
    s.ring(x, y, r + 4, colour=LAMP, width=2, dash='2 4')


def floor(s, x0, y0, unit, xs, ys, rail=None):
    """The floor in front of the wall. The wall is the thick line at height 0, with its numbers below."""
    def p(x, y):
        return x0 + unit * x, y0 - unit * y
    a, b = xs
    s.rect(p(a, 0)[0], y0, unit * (b - a), 9, INK, opacity=.75)
    for x in range(a, b + 1):
        s.line(*p(x, 0), *p(x, ys), PALE, 1)
        s.text(p(x, 0)[0], y0 + 28, str(x).replace('-', '\u2212'), size=14)
    for y in range(1, ys + 1):
        s.line(*p(a, y), *p(b, y), PALE, 1)
        s.text(p(a, y)[0] - 12, p(a, y)[1] + 5, y, size=14)
    if rail:
        for c in range(a - ys * rail[0], b + 1):
            q = [(c + rail[0] * k / 40, rail[1] * k / 40) for k in range(40 * ys + 1)]
            q = [v for v in q if a <= v[0] <= b and v[1] <= ys]
            if len(q) > 1:
                s.line(*p(*q[0]), *p(*q[-1]), GREY, 1, '2 6')
    return p


def machine(t, num):
    s = Sheet(700, 300)
    p = floor(s, 240, 235, 70, (-3, 6), 3, (2, 1))
    for (word, v), colour in zip(THINGS.items(), (BLUE, ORANGE, GREEN, INK), strict=True):
        if word == 'cat':
            s.add(kit.cat(*p(*v), .95, INK, -1))
            s.text(p(*v)[0] + 34, p(*v)[1] - 30, t[word], at='start', bold=True)
            continue
        end = p(*tidy(v))
        s.arrow(*p(*v), *end, colour, 3.5, head=13)
        s.dot(*p(*v), colour, 9)
        s.text(p(*v)[0] + 2, p(*v)[1] - 16, f'{t[word]} {name(t, v)}', bold=True, at='middle')
    lamp(s, *p(0, 0))
    s.text(p(6, 0)[0], 290, t['wall'], at='end')
    return s


def splitting(t, num):
    s = Sheet(700, 310)
    p = floor(s, 215, 235, 84, (-2, 5), 2)
    v, keep = (3, 2), tidy((3, 2))
    s.poly([p(0, 0), p(4, 2), p(3, 2), p(*keep)], BLUE, None, opacity=.07)
    s.line(*p(*keep), *p(*v), GREY, 1.5, '5 5')
    s.line(*p(4, 2), *p(*v), GREY, 1.5, '5 5')
    s.arrow(*p(0, 0), *p(*v), INK, 3.5, head=13)
    s.arrow(*p(0, 0), *p(*keep), BLUE, 5, head=15)
    s.arrow(*p(0, 0), *p(4, 2), ORANGE, 4, head=14)
    s.text(p(*v)[0] - 4, p(*v)[1] - 12, f"{t['chair']} {name(t, v)}", bold=True)
    s.text(p(*keep)[0] - 4, p(0, 0)[1] - 34, t['keeps'], at='middle')
    s.text(p(*keep)[0] - 4, p(0, 0)[1] - 14, name(t, keep), at='middle', bold=True)
    s.text(p(4, 1)[0] - 28, p(0, 1)[1] + 4, t['takes'], at='start')
    s.text(p(4, 1)[0] - 28, p(0, 1)[1] + 26, name(t, (4, 2)), at='start', bold=True)
    lamp(s, *p(0, 0))
    s.text(p(5, 0)[0], 290, t['wall'], at='end')
    return s


def two_plates(t, num):
    s = Sheet(700, 262)
    assert P == ((1, -2), (0, 0))
    for x, rows, words, tops in ((110, P, t['before'], (name(t, (1, 0)), name(t, (0, 1)))), (430, ((1, 0), (0, 0)), t['after'], (name(t, (1, 0)), name(t, (2, 1))))):
        s.text(x + 80, 30, words, bold=True)
        rows = [[str(a).replace('-', '\u2212') for a in row] for row in rows]
        s.matrix(x, 92, rows, w=80, h=56, fill=lambda i, j: (BLUE, .2) if i == j == 0 else (SAND, 1))
        for j, word in enumerate(tops):
            s.text(x + 40 + 80 * j, 78, word, size=15)
    s.arrow(300, 148, 396, 148, INK, 2.5)
    s.text(470, 246, t['onwall'], size=14)
    s.text(570, 246, t['onrail'], size=14, at='start')
    s.line(470, 231, 470, 211, GREY, 1.5)
    s.line(555, 211, 590, 231, GREY, 1.5)
    return s


def directions(t, num):
    s = Sheet(700, 310)
    p = floor(s, 285, 245, 82, (-3, 5), 2)
    for rail, colour, dash in zip(RAILS, (ORANGE, BLUE, GREEN, INK), ('', '', '8 5', '3 4'), strict=True):
        end = tidy(TRUNK, rail)
        s.arrow(*p(*TRUNK), *p(*end), colour, 3, dash, head=13)
        where = {2: (12, 'start', .42), -2: (-26, 'end', .62), 0: (-22, 'end', .38), 4: (24, 'start', .5)}[end[0]]
        k = where[2]
        x, y = p(TRUNK[0] * k + end[0] * (1 - k), TRUNK[1] * k)
        s.text(x + where[0], y + 5, name(t, rail), at=where[1], bold=True)
    s.dot(*p(*TRUNK), INK, 9)
    s.text(p(*TRUNK)[0], p(*TRUNK)[1] - 18, f"{t['trunk']} {name(t, TRUNK)}", bold=True)
    lamp(s, *p(0, 0))
    s.text(p(5, 0)[0], 300, t['wall'], at='end')
    return s


def shadow(t, num):
    s = Sheet(700, 280)
    for x0, rail, words, note in ((215, (2, 1), t['slant'], t['far']), (565, (0, 1), t['right'], t['near'])):
        p = floor(s, x0, 200, 88, (-2, 1), 1, rail)
        end = tidy((0, 1), rail)
        s.arrow(*p(0, 1), *p(end[0], end[1] + (.14 if not end[0] else 0)), GREEN, 4, head=14)
        lamp(s, *p(0, 0))
        s.dot(*p(0, 1), GREEN, 9)
        s.text(p(0, 1)[0], p(0, 1)[1] - 16, f"{t['broom']} {name(t, (0, 1))}", bold=True)
        s.text(p(-.5, 0)[0], 30, words, bold=True, size=17)
        s.text(p(-.5, 0)[0], 262, f"{t['arrives']} {name(t, end)}, {note}")
    return s


def family(t, num):
    s = Sheet(700, 300)
    start = (2, 3, 5)
    s.cell(20, 125, 130, 50, name(t, start), INK, .08, bold=True)
    s.text(85, 112, t['place'], size=15)
    for i, (part, colour) in enumerate(zip(shares(start), (BLUE, ORANGE, GREEN), strict=True)):
        y = 30 + i * 90
        s.arrow(154, 150, 226, y + 30, colour, 2.5)
        s.cell(232, y, 70, 60, f'P{"₁₂₃"[i]}', colour, .22, bold=True)
        s.arrow(306, y + 30, 340, y + 30, colour, 2.5)
        s.cell(346, y + 6, 140, 48, name(t, part), colour, .1)
        s.arrow(490, y + 30, 548, 150, colour, 2.5)
    s.cell(554, 125, 130, 50, name(t, start), INK, .08, bold=True)
    s.text(619, 112, t['total'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    s.rect(12, 132, 196, 68, 'none', GREY, r=9)  # a question of its own, beside the way
    s.text(110, 161, t['aside'][0], bold=True)
    s.text(110, 183, t['aside'][1], size=14)
    s.arrow(110, 86, 110, 128, GREY, 2, '5 5')
    return s


def draw(lang, t, num):
    pictures = (machine, splitting, two_plates, directions, shadow, family, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
