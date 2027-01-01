"""The six pictures of A2 5.6: two porters, and which lines a machine keeps on which field."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import OTHER, PUSH, SAME, SWAP, TURN, go, kept

TEXT = {
    'en': dict(
        bell='bell', before='before', after='after', x='left hat', y='right hat', equal='equal hats: times 1', other='opposite hats: times −1', push='push', beat='its beat',
        four=['swap', '(a, b) to (a, 0)', 'shear', 'quarter turn'], forms=['(x − 1)(x + 1)', 'x (x − 1)', '(x − 1)(x − 1)', 'x² + 1'], count=['two lines', 'two lines', 'one line', 'no line'],
        stays='stays', trade='change places', names=('first number', 'second number'), legend=['times 2', 'times 3', 'off its line'],
        ask='the shortest recipe over F', one='Only factors x − c?', two='Each of them once?', yes='yes', no='no', good='T is diagonalizable over F', bad='not diagonalizable over F', quarter='quarter turn, real numbers', shear='shear',
        titles=['Two porters beside a lift before and after the bell. First the hats say 5 and 1, then 1 and 5',
                'A plane. The pushes (5, 1) and (1, 5) are (3, 3) plus and minus (2, −2)',
                'Four small planes: the swap keeps two lines, the machine (a, b) to (a, 0) two, the shear one and the quarter turn none',
                'Three pairs of lamps: (1, 0) and (0, 1) change places, (1, 1) stays',
                'A grid of 25 points. Four points belong to the line of (1, 3), four to the line of (1, 2)',
                'Two questions, one below the other. Two times yes leads to diagonalizable']),
    'vi': dict(
        bell='chuông reo', before='trước', after='sau', x='mũ trái', y='mũ phải', equal='hai mũ cùng số: nhân 1', other='hai mũ đối nhau: nhân −1', push='cú đẩy', beat='sau một nhịp',
        four=['đổi chỗ', '(a, b) thành (a, 0)', 'phép trượt', 'quay 1/4 vòng'], forms=['(x − 1)(x + 1)', 'x (x − 1)', '(x − 1)(x − 1)', 'x² + 1'], count=['hai đường thẳng', 'hai đường thẳng', 'một đường thẳng', 'không có'],
        stays='ở lại', trade='đổi chỗ cho nhau', names=('số thứ nhất', 'số thứ hai'), legend=['nhân 2', 'nhân 3', 'rời đường thẳng của mình'],
        ask='công thức ngắn nhất trên F', one='Toàn nhân tử x − c?', two='Mỗi nhân tử một lần?', yes='có', no='không', good='T chéo hóa được trên F', bad='không chéo hóa được trên F', quarter='quay 1/4 vòng, trường số thực', shear='phép trượt',
        titles=['Hai người trực cạnh thang máy, trước và sau khi chuông reo. Lúc đầu mũ mang số 5 và 1, sau đó là 1 và 5',
                'Mặt phẳng có hai cú đẩy (5, 1) và (1, 5), bằng (3, 3) cộng và trừ (2, −2)',
                'Bốn mặt phẳng nhỏ: phép đổi chỗ giữ hai đường, máy (a, b) thành (a, 0) giữ hai đường, phép trượt giữ một, phép quay không giữ đường nào',
                'Ba cặp đèn: (1, 0) và (0, 1) đổi chỗ cho nhau, (1, 1) ở lại',
                'Lưới 25 điểm. Bốn điểm thuộc đường thẳng của (1, 3), bốn điểm thuộc đường thẳng của (1, 2)',
                'Hai câu hỏi, câu này dưới câu kia. Hai lần trả lời có thì chéo hóa được']),
}


def porter(s, x, look, word, colour):
    s.add(kit.person(('edmund', dict(coat='#7a3b2e')), x, 285, 1.1, look, 5))
    s.rect(x - 24, 92, 48, 52, colour, INK, 2, 5)
    s.rect(x - 32, 140, 64, 8, colour, INK, 2, 3)
    s.text(x, 127, word, '#ffffff', size=26, bold=True)


def scene(t, num):
    s = Sheet(700, 320)
    s.line(20, 285, 680, 285, GREY, 1.5)
    for x0, word, (a, b), ca, cb in ((30, t['before'], PUSH, BLUE, ORANGE), (400, t['after'], go(SWAP, PUSH), ORANGE, BLUE)):
        s.rect(x0 + 90, 110, 90, 175, PALE, INK, 2, 4)
        s.line(x0 + 135, 110, x0 + 135, 285, INK, 1.5)
        porter(s, x0 + 42, 1, num(a), ca)
        porter(s, x0 + 228, -1, num(b), cb)
        s.text(x0 + 135, 308, word, size=16)
    s.arrow(318, 200, 384, 200, INK, 3)
    s.text(351, 184, t['bell'], size=15)
    s.path('M 72 84 C 110 40, 220 40, 254 80', 'none', GREY, 2)
    s.arrow(250, 75, 257, 84, GREY, 2)
    s.path('M 258 62 C 220 16, 110 16, 72 62', 'none', GREY, 2)
    s.arrow(78, 55, 69, 66, GREY, 2)
    return s


def plane(t, num):
    s = Sheet(700, 470)
    p = s.plane(150, 320, 52, xs=(-2, 6), ys=(-2, 5), step=1, names=(t['x'], t['y']))
    s.line(*p(-2, -2), *p(5.3, 5.3), BLUE, 1.5, '7 6')
    s.line(*p(-2, 2), *p(2.3, -2.3), ORANGE, 1.5, '7 6')
    for q in (PUSH, go(SWAP, PUSH)):
        s.line(*p(*SAME), *p(*q), ORANGE, 2, '4 5')
    s.arrow(*p(0, 0), *p(*SAME), BLUE, 4)
    s.arrow(*p(0, 0), *p(*OTHER), ORANGE, 4)
    s.arrow(*p(0, 0), *p(*PUSH), INK, 3)
    s.arrow(*p(0, 0), *p(*go(SWAP, PUSH)), GREY, 3)
    s.text(p(*PUSH)[0] + 10, p(*PUSH)[1] - 10, f'{t["push"]} (5, 1)', at='start', size=15, bold=True)
    s.text(p(1, 5)[0] + 12, p(1, 5)[1] - 4, f'{t["beat"]} (1, 5)', '#666', at='start', size=15, bold=True)
    s.text(p(*SAME)[0] + 12, p(*SAME)[1] + 6, '(3, 3)', BLUE, at='start', size=15, bold=True)
    s.text(p(*OTHER)[0] + 12, p(*OTHER)[1] + 2, '(2, −2)', ORANGE, at='start', size=15, bold=True)
    s.text(490, 100, t['equal'], BLUE, at='start', size=15)
    s.text(365, 404, t['other'], ORANGE, at='start', size=15)
    return s


def four(t, num):
    s = Sheet(700, 250)
    lines = ([(1, 1), (1, -1)], [(1, 0), (0, 1)], [(1, 0)], [])
    for i in range(4):
        x, y = 90 + 173 * i, 118
        s.text(x, 26, t['four'][i], size=15, bold=True)
        s.rect(x - 66, y - 72, 132, 144, '#ffffff', PALE, 2)
        s.line(x - 60, y, x + 60, y, GREY, 1)
        s.line(x, y - 62, x, y + 62, GREY, 1)
        for k, (a, b) in enumerate(lines[i]):
            s.line(x - 54 * a, y + 54 * b, x + 54 * a, y - 54 * b, (BLUE, ORANGE)[k], 4)
        s.text(x, 214, t['forms'][i], size=15)
        s.text(x, 238, t['count'][i], '#666', size=15)
    return s


def lamps(t, num):
    s = Sheet(700, 220)

    def pair(x, a, b, word):
        s.rect(x - 62, 70, 124, 68, SAND, INK, 2, 10)
        for dx, v in ((-28, a), (28, b)):
            s.ring(x + dx, 104, 21, colour=INK, width=2, dash='')
            s.dot(x + dx, 104, ORANGE if v else '#ffffff', 19)
            s.text(x + dx, 110, num(v), '#ffffff' if v else INK, size=17, bold=True)
        s.text(x, 164, word, size=15)
    pair(100, 1, 0, '(1, 0)')
    pair(330, 0, 1, '(0, 1)')
    pair(570, 1, 1, '(1, 1)')
    s.arrow(168, 92, 262, 92, GREY, 2.5)
    s.arrow(262, 116, 168, 116, GREY, 2.5)
    s.text(215, 74, t['trade'] if len(t['trade']) < 15 else t['four'][0], size=15)
    s.path('M 545 66 C 535 20, 605 20, 595 60', 'none', BLUE, 2.5)
    s.arrow(596, 54, 594, 67, BLUE, 2.5)
    s.text(618, 40, t['stays'], BLUE, at='start', size=15)
    return s


def grid(t, num):
    s = Sheet(700, 350)
    stay = kept(TURN, 5)
    x0, y0, u = 130, 290, 58
    for a in range(5):
        s.text(x0 + u * a, y0 + 30, num(a), size=15)
        s.text(x0 - 30, y0 - u * a + 5, num(a), size=15)
        for b in range(5):
            c = stay.get((a, b))
            s.dot(x0 + u * a, y0 - u * b, {2: BLUE, 3: ORANGE, None: '#cfcabb'}[c], 13 if c else 7)
            if c:
                s.text(x0 + u * a, y0 - u * b + 5, num(c), '#ffffff', size=14, bold=True)
    s.dot(x0, y0, INK, 7)
    s.text(x0 + 2 * u, y0 + 52, t['names'][0], size=15)
    s.text(x0 - 46, 26, t['names'][1], at='start', size=15)
    for k, (colour, r) in enumerate(((BLUE, 13), (ORANGE, 13), ('#cfcabb', 7))):
        s.dot(450, 110 + 50 * k, colour, r)
        s.text(474, 115 + 50 * k, ('(1, 3): ', '(1, 2): ', '')[k] + t['legend'][k], at='start', size=16)
    return s


def ask(t, num):
    s = Sheet(700, 330)
    s.text(200, 30, t['ask'], size=16)
    s.arrow(200, 40, 200, 62, INK, 2.5)
    for y, word in ((66, t['one']), (166, t['two'])):
        s.rect(70, y, 260, 56, SAND, INK, 2, 8)
        s.text(200, y + 34, word, size=17, bold=True)
        s.arrow(334, y + 28, 424, y + 28, ORANGE, 2.5)
        s.text(379, y + 18, t['no'], ORANGE, size=15)
        s.arrow(200, y + 58, 200, y + 96, BLUE, 2.5)
        s.text(212, y + 82, t['yes'], BLUE, at='start', size=15)
    s.rect(70, 266, 260, 50, '#ffffff', BLUE, 3, 8)
    s.text(200, 297, t['good'], BLUE, size=16, bold=True)
    for y, word in ((66, t['quarter']), (166, t['shear'])):
        s.rect(428, y, 256, 56, '#ffffff', ORANGE, 2, 8)
        s.text(556, y + 24, t['bad'], size=15, bold=True)
        s.text(556, y + 45, word, '#666', size=15)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((scene, plane, four, lamps, grid, ask)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


if __name__ == '__main__':
    both(draw, TEXT)
