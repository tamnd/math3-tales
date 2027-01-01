"""The seven pictures of A2 14.2, drawn from the two slips, the plate with bad growth and the two rods."""
from math import cos, log10, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LAST, RODS_ENGINE, RODS_TRUE, SIZES, chance_growth

BRASS = '#c9a24a'
CHANCE = chance_growth(SIZES)
TEXT = {
    'en': dict(
        dial='dial', gauge='gauge', wants=['should show 1', 'should show 2'], mark='mark of the engine', next='next mark: 10 100',
        questions='questions', answers='answers', ours='our question', near='a near question', truth='true answer', given='answer of the engine',
        back='backward error', ahead='forward error', way='exact way', before='before', step='step', lines='number of rows n', times='growth',
        bad='bad plate: 2 to the power (n \u2212 1)', chance='plates from chance', x='x', y='y', region='all possible answers', engine='engine',
        road=[('Slips as they came', 'answer (0, 1)'), ('Slips exchanged', 'answer (1, 1)'), ('Largest on top', 'multipliers up to 1'),
              ('Backward error', 'how far the question'), ('Times \u03ba', '402 for the rods'), ('Forward error', '0.3 on each dial')],
        titles=['Two dials x and y and two gauges. The wire from x to the first gauge bears 0.0001, the other three wires bear 1',
                'The numbers 9997, 9998 and 9999 all go to the mark 10 000. The mark on the left is 9990',
                'On the left our question and a near question, on the right the true answer and the answer of the engine',
                'Four groups of bars with the last column: 1 1 1 1, then 1 2 2 2, then 1 2 4 4, then 1 2 4 8',
                'The growth for the bad plate rises in a straight line on an axis with steps of ten, the growth for plates from chance stays below 10',
                'A long thin region of answers with the true answer (1.7, 0.3) in the middle and the answer (2, 0) near one end',
                'Six steps: slips as they came, slips exchanged, largest on top, backward error, times kappa, forward error']),
    'vi': dict(
        dial='mặt số', gauge='đồng hồ đo', wants=['cần chỉ 1', 'cần chỉ 2'], mark='vạch của máy', next='vạch kế tiếp: 10 100',
        questions='các câu hỏi', answers='các câu trả lời', ours='câu hỏi của ta', near='câu hỏi gần đó', truth='nghiệm đúng', given='máy trả lời',
        back='sai số lùi', ahead='sai số tiến', way='đường đúng', before='lúc đầu', step='bước', lines='số hàng n', times='mức tăng',
        bad='tấm biển xấu: 2 mũ (n \u2212 1)', chance='tấm biển ngẫu nhiên', x='x', y='y', region='mọi nghiệm có thể có', engine='máy trả lời',
        road=[('Giấy như lúc đầu', 'trả lời (0; 1)'), ('Giấy đổi chỗ', 'trả lời (1; 1)'), ('Số lớn nằm trên', 'số nhân tối đa là 1'),
              ('Sai số lùi', 'câu hỏi lệch bao xa'), ('Nhân với \u03ba', '402 với hai thanh'), ('Sai số tiến', '0,3 ở mỗi mặt số')],
        titles=['Hai mặt số x và y cùng hai đồng hồ đo. Sợi dây từ x đến đồng hồ thứ nhất mang số 0,0001, ba sợi kia mang số 1',
                'Các số 9997, 9998 và 9999 đều dồn về vạch 10 000. Vạch bên trái là 9990',
                'Bên trái là câu hỏi của ta và một câu hỏi gần đó, bên phải là nghiệm đúng và câu trả lời của máy',
                'Bốn nhóm cột vẽ cột cuối: 1 1 1 1, rồi 1 2 2 2, rồi 1 2 4 4, rồi 1 2 4 8',
                'Mức tăng của tấm biển xấu đi thẳng lên trên trục chia theo bội mười, mức tăng của các tấm biển ngẫu nhiên nằm dưới 10',
                'Một vùng dài và mảnh gồm các nghiệm có thể có, nghiệm đúng (1,7; 0,3) ở chính giữa, câu trả lời (2; 0) của máy ở gần một đầu',
                'Sáu chặng: giấy như lúc đầu, giấy đổi chỗ, số lớn nằm trên, sai số lùi, nhân với kappa, sai số tiến']),
}


def face(s, x, y, r, turn, colour):
    """A round face with a hand. turn is in degrees against the clock from the right."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
    for k in range(9):
        a = (210 - 30 * k) * pi / 180
        s.line(x + (r - 7) * cos(a), y - (r - 7) * sin(a), x + (r - 2) * cos(a), y - (r - 2) * sin(a), GREY, 1.5)
    s.arrow(x, y, x + (r - 11) * cos(turn * pi / 180), y - (r - 11) * sin(turn * pi / 180), colour, 3, head=9)
    s.dot(x, y, INK, 3.5)


def draw(lang, t, num):
    title = iter(t['titles'])
    # 1 the machine
    s = Sheet(700, 310)
    ys = (80, 220)
    for i, gy in enumerate(ys):
        for j, dy in enumerate(ys):
            weak = i == 0 and j == 0
            s.line(172, dy, 488, gy, GREY if weak else INK, 1.5 if weak else 3, '5 5' if weak else '')
            u = .2 if i == j else .3
            x, y = 172 + 316 * u, dy + (gy - dy) * u
            s.rect(x - (34 if weak else 15), y - 14, 68 if weak else 30, 28, '#fff', GREY, 1, 5)
            s.text(x, y + 6, num(.0001, 4) if weak else '1')
    for j, name in enumerate('xy'):
        face(s, 130, ys[j], 42, 60, BLUE)
        s.text(130, ys[j] + 64, f"{t['dial']} {name}", bold=True)
        face(s, 530, ys[j], 42, (150, 90)[j], ORANGE)
        s.text(584, ys[j] - 2, f"{t['gauge']} {j + 1}", at='start', bold=True, size=15)
        s.text(584, ys[j] + 20, t['wants'][j], at='start', size=14)
    s.save('01', lang, next(title))

    # 2 the marks near 10 000
    s = Sheet(700, 240)

    def at(v):
        return 100 + (v - 9990) * 38
    s.line(60, 160, 640, 160, INK, 2)
    for v, words in ((9990, '9990'), (10000, '10 000')):
        s.line(at(v), 142, at(v), 178, INK, 3)
        s.text(at(v), 202, words, bold=True)
        s.text(at(v), 226, t['mark'], size=14)
    s.arrow(590, 196, 640, 196, INK, 2)
    s.text(690, 226, t['next'], at='end', size=14)
    for k, v in enumerate((9997, 9998, 9999)):
        s.dot(at(v), 160, ORANGE, 6)
        s.line(at(v), 150, at(v), 56 + 30 * (2 - k), GREY, 1, '3 4')
        s.text(at(v) - 8, 60 + 30 * (2 - k), f'10 000 \u2212 {10000 - v} = {v}', at='end')
        s.path(f'M{at(v)} 146Q{(at(v) + at(10000)) / 2} {122 - 14 * (2 - k)} {at(10000) - 4} 134', stroke=ORANGE, width=2)
    s.poly([(at(10000), 141), (at(10000) - 10, 133), (at(10000) - 1, 129)], fill=ORANGE)
    s.save('02', lang, next(title))

    # 3 questions and answers
    s = Sheet(700, 340)
    for x, head in ((155, 'questions'), (545, 'answers')):
        s.add(f'<ellipse cx="{x}" cy="185" rx="150" ry="125" fill="{SAND}" stroke="{INK}" stroke-width="1.5"/>')
        s.text(x, 36, t[head], bold=True, size=18)
    x0, x1, y0, y1 = (200, 125), (200, 235), (480, 125), (480, 235)
    s.arrow(212, 125, 466, 125, INK, 2.5)
    s.arrow(212, 235, 466, 235, INK, 2.5)
    s.text(340, 114, t['way'], size=15)
    s.text(340, 257, t['way'], size=15)
    s.arrow(200, 137, 200, 221, ORANGE, 3)
    s.arrow(480, 137, 480, 221, ORANGE, 3)
    s.text(190, 185, t['back'], at='end', bold=True, size=15)
    s.text(490, 185, t['ahead'], at='start', bold=True, size=15)
    for (x, y), colour in ((x0, BLUE), (y0, BLUE), (x1, ORANGE), (y1, ORANGE)):
        s.dot(x, y, colour, 8)
    s.text(188, 108, t['ours'], at='end')
    s.text(188, 268, t['near'], at='end')
    s.text(494, 108, t['truth'], at='start')
    s.text(494, 268, t['given'], at='start')
    s.save('03', lang, next(title))

    # 4 the last column
    s = Sheet(700, 300)
    s.line(30, 240, 670, 240, INK, 1.5)
    for g, column in enumerate(LAST):
        for i, v in enumerate(column):
            x, high = 45 + g * 162 + i * 32, int(v) * 23
            s.rect(x, 240 - high, 26, high, ORANGE if v == max(column) and g else BLUE, r=2, opacity=.75)
            s.text(x + 13, 232 - high, int(v), size=15, bold=True)
        s.text(45 + g * 162 + 61, 266, t['before'] if g == 0 else f"{t['step']} {g}")
    s.save('04', lang, next(title))

    # 5 growth
    s = Sheet(700, 370)
    p = s.plane(90, 320, 17, (0, 30), (0, 9), unit_y=29, grid=False, numbers=False, names=('', t['times']))
    for k in range(10):
        s.line(*p(0, k), *p(30, k), PALE, 1)
        s.text(80, p(0, k)[1] + 5, f'{10 ** k:,}'.replace(',', '\u2009') if k < 4 else {4: '10\u2074', 5: '10\u2075', 6: '10\u2076', 7: '10\u2077', 8: '10\u2078', 9: '10\u2079'}[k], GREY, 'end', 14)
    for n in range(5, 31, 5):
        s.text(p(n, 0)[0], 340, n, GREY, size=14)
    s.text(p(15, 0)[0], 362, t['lines'], size=15)
    for n, c in zip(SIZES, CHANCE, strict=True):
        s.dot(*p(n, (n - 1) * log10(2)), ORANGE, 5.5)
        s.ring(*p(n, log10(c)), 5.5, colour=BLUE, width=2.5, dash='')
    s.text(p(17, 0)[0], p(0, 6.6)[1], t['bad'], at='end', bold=True)
    s.text(p(19, 0)[0], p(0, 1.2)[1], t['chance'], at='start', bold=True)
    s.save('05', lang, next(title))

    # 6 the thin region: all answers for readings wrong by up to 0.003 in length
    s = Sheet(700, 400)
    p = s.plane(90, 290, 200, (0, 2), (0, 1), grid=False, numbers=False)
    s.line(*p(0, 0), *p(0, -.35), GREY, 1.5)
    for v in (.5, 1, 1.5, 2):
        s.line(*p(v, 0), p(v, 0)[0], p(v, 0)[1] + 6, GREY, 1.5)
        s.text(p(v, 0)[0], p(v, 0)[1] + 24, num(v), GREY, size=14)
    for v in (.5, 1):
        s.text(80, p(0, v)[1] + 5, num(v), GREY, 'end', 14)
    s.text(p(2, 0)[0] + 28, 295, 'x', italic=True)
    s.text(90, p(0, 1)[1] - 26, 'y', italic=True)
    points = []
    for k in range(120):
        a = 2 * pi * k / 120
        e, f = .003 * cos(a), .003 * sin(a)
        dy = (f - e) / .01
        points.append(p(float(RODS_TRUE[0]) + e - dy, float(RODS_TRUE[1]) + dy))
    s.poly(points, ORANGE, ORANGE, 3, .35)
    s.dot(*p(*map(float, RODS_TRUE)), BLUE, 7)
    s.dot(*p(RODS_ENGINE['x'], RODS_ENGINE['y']), INK, 7)
    c = ';' if lang == 'vi' else ','
    s.text(p(1.7, .3)[0] + 14, p(1.7, .3)[1] - 8, f"{t['truth']} ({num(1.7)}{c} {num(.3)})", at='start', bold=True)
    s.text(p(2, 0)[0] - 4, p(2, 0)[1] + 56, f"{t['engine']} (2{c} 0)", at='end', bold=True)
    s.line(p(2, 0)[0] - 20, p(2, 0)[1] + 36, p(2, 0)[0] - 4, p(2, 0)[1] + 8, INK, 1)
    s.text(p(1.12, .88)[0] - 12, p(1.12, .88)[1] + 34, t['region'], at='end')
    s.save('06', lang, next(title))

    s = Sheet(700, 218)
    s.road(t['road'])
    s.save('07', lang, next(title))


both(draw, TEXT)
