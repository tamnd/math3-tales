"""The seven pictures of F1 5.1: a rail of coats, the answers of a list, its arrows and its graph."""
import sys
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COATS, FIRST, HOOKS, LAST, answers

sys.path.append(str(Path(__file__).resolve().parents[1]))
from cloak import BROWN, FOG, FUR, GREEN, LOXENN, RED, arrows, coat, rail  # noqa: E402

COLOURS = dict(zip(COATS, [RED, FOG, FUR, GREEN, BROWN], strict=True))
TEXT = {
    'en': dict(names=['red', 'grey', 'fur', 'raincoat', 'brown'], shared='two on hook 1', wide='two hooks at once', chair='on no hook',
               ask='Where does it hang?', hook='hook', none='no answer', good='one answer', two='two answers', coats='coats', hooks='hooks',
               domain='domain', codomain='codomain', once='meets it once', twice='meets it twice', side=['n', '1'], strip='n strip',
               road=[('Three doubts', 'fur, raincoat, shared'), ('Ask each coat', 'count the answers'), ('Exactly one', 'at least and at most'),
                     ('Two boxes', 'questions and answers'), ('Graph', 'one dot in a column'), ('Equal functions', 'the same answers')],
               titles=['A rail with six hooks: two coats on hook 1, a fur over hooks 3 and 4, a brown coat on hook 6, and a raincoat on a chair. Loxenn, Alice and Oliver stand below',
                       'Five coats with the answers of the first list: one, one, two, none, one',
                       'An arrow diagram: red and grey to 1, fur to 3, raincoat to 5, brown to 6. No arrow comes to 2 and 4',
                       'A grid with five columns for the coats and six rows for the hooks, and one dot in each column',
                       'Left a curve that opens upwards with three vertical lines, right a circle with a vertical line that meets it twice',
                       'A square with side n plus 1 cut into a square with side n, two strips and a square with side 1',
                       'Six steps: three doubts, ask each coat, exactly one, two boxes, graph, equal functions']),
    'vi': dict(names=['đỏ', 'xám', 'lông', 'áo mưa', 'nâu'], shared='hai áo ở móc 1', wide='chiếm hai móc', chair='không ở móc nào',
               ask='Áo treo ở đâu?', hook='móc', none='không có', good='một câu trả lời', two='hai câu trả lời', coats='áo', hooks='móc',
               domain='tập xác định', codomain='tập đích', once='gặp một lần', twice='gặp hai lần', side=['n', '1'], strip='dải n',
               road=[('Ba điều nghi ngờ', 'áo lông, áo mưa, móc chung'), ('Hỏi từng chiếc áo', 'đếm số câu trả lời'), ('Đúng một', 'ít nhất và nhiều nhất'),
                     ('Hai chiếc hộp', 'câu hỏi và câu trả lời'), ('Đồ thị', 'mỗi cột một chấm'), ('Hai hàm bằng nhau', 'cùng các câu trả lời')],
               titles=['Thanh treo có sáu móc: hai chiếc áo ở móc 1, áo lông vắt lên móc 3 và 4, áo nâu ở móc 6, áo mưa trên ghế. Ông Loxenn, Alice và Oliver đứng phía dưới',
                       'Năm chiếc áo với câu trả lời của danh sách đầu tiên: một, một, hai, không có, một',
                       'Sơ đồ mũi tên: đỏ và xám tới 1, lông tới 3, áo mưa tới 5, nâu tới 6. Không có mũi tên tới 2 và 4',
                       'Lưới có năm cột cho các chiếc áo và sáu hàng cho các móc, mỗi cột có một chấm',
                       'Bên trái là đường cong mở lên trên với ba đường thẳng đứng, bên phải là đường tròn với một đường thẳng đứng gặp nó hai lần',
                       'Hình vuông cạnh n cộng 1 được cắt thành hình vuông cạnh n, hai dải và hình vuông cạnh 1',
                       'Sáu bước: ba điều nghi ngờ, hỏi từng chiếc áo, đúng một, hai chiếc hộp, đồ thị, hai hàm bằng nhau']),
}


def scene(t):
    s = Sheet(700, 400)
    xs = [60 + 92 * i for i in range(6)]
    rail(s, 20, 565, 60, xs, HOOKS)
    coat(s, xs[0] + 13, 84, FOG)
    coat(s, xs[0] - 7, 80, RED)
    s.path(f'M{xs[2] + 3} 79l14 9h54l14 -9', 'none', INK, 3)
    coat(s, (xs[2] + xs[3]) / 2 + 2, 86, FUR, k=1.15, width=1.5)
    coat(s, xs[5] + 2, 80, BROWN)
    s.text(xs[0] + 8, 192, t['shared'], size=15)
    s.text((xs[2] + xs[3]) / 2, 212, t['wide'], size=15)
    # the chair with the raincoat
    s.path('M592 160v150M592 236h70v74M662 236v74', 'none', GREY, 6)
    s.path('M600 226c10 -22 46 -20 58 -2l8 40c-14 -10 -20 6 -30 -4c-12 8 -26 -6 -38 4z', GREEN, INK, 1.6)
    s.text(630, 336, t['chair'], size=15)
    s.add(kit.person(LOXENN, 90, 385, 1.15), kit.person('alice', 330, 385, 1.15, -1, 62), kit.person('oliver', 232, 385, 1.15, 1, 62), kit.cat(470, 385, .85))
    s.line(20, 385, 680, 385, PALE, 3)
    return s


def questions(t):
    s = Sheet(700, 268)
    s.text(350, 26, t['ask'], bold=True)
    for i, (name, n) in enumerate(zip(COATS, answers(FIRST), strict=True)):
        x = 74 + 138 * i
        bad = n != 1
        s.rect(x - 60, 42, 120, 212, '#fdf0e4' if bad else SAND, ORANGE if bad else PALE, 2.4 if bad else 1.5, 10)
        coat(s, x, 56, COLOURS[name])
        s.text(x, 164, t['names'][i], bold=True)
        hooks = sorted(b for a, b in FIRST if a == name)
        s.text(x, 194, f"{t['hook']} " + ', '.join(map(str, hooks)) if hooks else '?')
        s.text(x, 234, {0: t['none'], 1: t['good'], 2: t['two']}[n], size=14, bold=bad)
    return s


def diagram(t):
    s = Sheet(700, 326)
    pairs = [(i, HOOKS.index(b)) for i, a in enumerate(COATS) for c, b in LAST if c == a]
    arrows(s, t['names'], HOOKS, pairs, 170, 530, 56, 38, (t['coats'], t['hooks']), right_y=44)
    s.text(170, 294, t['domain'], size=15)
    s.text(530, 312, t['codomain'], size=15)
    return s


def grid(t):
    s = Sheet(700, 330)
    x0, y0, u, v = 190, 280, 84, 40
    for i in range(5):
        s.rect(x0 + u * i + 14, y0 - 6 * v - 6, u - 28, 6 * v + 6, SAND, r=8)
        s.text(x0 + u * (i + .5), y0 + 24, t['names'][i])
    for h in HOOKS:
        s.line(x0, y0 - v * (h - .5), x0 + 5 * u, y0 - v * (h - .5), PALE, 1.5)
        s.text(x0 - 16, y0 - v * (h - .5) + 6, h)
    s.arrow(x0, y0, x0 + 5 * u + 24, y0, GREY, 1.6, head=9)
    s.arrow(x0, y0, x0, y0 - 6 * v - 26, GREY, 1.6, head=9)
    s.text(x0 - 60, y0 - 6 * v - 8, t['hooks'], bold=True)
    s.text(x0 + 5 * u + 34, y0 + 6, t['coats'], bold=True, at='start')
    for i, name in enumerate(COATS):
        h = next(b for a, b in LAST if a == name)
        s.dot(x0 + u * (i + .5), y0 - v * (h - .5), BLUE, 9)
    return s


def lines(t, num):
    s = Sheet(700, 340)
    p = s.plane(170, 270, 34, (-3, 3), (0, 6), names=('x', ''), num=num)
    s.curve([p(x / 40, (x / 40) ** 2) for x in range(-98, 99)])
    for x in (-2, 1, 2):
        s.line(*p(x, 0), *p(x, 6.2), ORANGE, 2, '7 5')
        s.dot(*p(x, x * x), ORANGE, 6)
    s.text(170, 326, t['once'], bold=True)
    q = s.plane(510, 170, 24, (-5, 5), (-5, 5), names=('x', ''), numbers=False)
    for v in (-5, 5):
        s.text(q(v, 0)[0] + (12 if v > 0 else -12), 190, num(v), GREY, size=14)
    s.ring(510, 170, 120, colour=BLUE, width=2.5, dash='')
    s.line(*q(3, -5.4), *q(3, 5.4), ORANGE, 2, '7 5')
    for y in (4, -4):
        s.dot(*q(3, y), ORANGE, 6)
        s.text(q(3, y)[0] + 12, q(3, y)[1] + (-6 if y > 0 else 18), num(y), at='start', bold=True)
    s.text(q(3, 0)[0] + 10, 190, '3', at='start')
    s.text(510, 326, t['twice'], bold=True)
    return s


def square(t):
    s = Sheet(700, 300)
    x, y, a, b = 240, 36, 170, 50
    s.rect(x, y, a, a, SAND, INK, 2)
    s.rect(x + a, y, b, a, '#cfe0f2', INK, 2)
    s.rect(x, y + a, a, b, '#cfe0f2', INK, 2)
    s.rect(x + a, y + a, b, b, '#fbe3cc', INK, 2)
    s.text(x + a / 2, y + a / 2 + 6, 'n · n', size=20)
    s.text(x + a + b / 2, y + a / 2 + 6, 'n')
    s.text(x + a / 2, y + a + b / 2 + 6, 'n')
    s.text(x + a + b / 2, y + a + b / 2 + 6, '1')
    s.size(x - 20, y, x - 20, y + a)
    s.text(x - 40, y + a / 2 + 6, 'n')
    s.size(x - 20, y + a, x - 20, y + a + b)
    s.text(x - 40, y + a + b / 2 + 6, '1')
    s.size(x + a + b + 20, y, x + a + b + 20, y + a + b, 'n + 1')
    s.text(x + (a + b) / 2, y + a + b + 34, '(n + 1)² = n² + n + n + 1', size=18)
    return s


def draw(lang, t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    for i, (sheet, title) in enumerate(zip((scene(t), questions(t), diagram(t), grid(t), lines(t, num), square(t), s), t['titles'], strict=True), 1):
        sheet.save(f'{i:02d}', lang, title)


both(draw, TEXT)
