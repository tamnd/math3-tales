"""The six pictures of N2 16.4, drawn from the numbers in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROUND, H

WOOD, DARK = '#d8b483', '#8a6236'
TEXT = {
    'en': dict(
        labels=['Slopes', 'Turning', 'Sources'], goes='{}', into=['waits for 0, 1 or', '2 steps'], out=['waits for', 'one step more'],
        total='together', per='for each unit of area: {}', east='{} ⋅ {}',
        forms=['f', 'P dx + Q dy + R dz', 'P dy∧dz + Q dz∧dx + R dx∧dy', 'g dx∧dy∧dz'], small=['height', 'arrows along', 'arrows across', 'amount per volume'], names=['gradient', 'curl', 'divergence'], waits='waits for {}',
        first='first the slope to the east', second='first the slope to the north', zero='together 0',
        closed='closed: dω = 0', exact='exact: ω = dη', inring='?', no='not closed', road=[('One mill', 'three labels'), ('The rule', 'd goes to the front'), ('A small round', 'for each unit of area'), ('Slope, turn, source', 'one and the same d'), ('Ground twice', 'gives 0'), ('Closed, exact', 'two words, one test')],
        titles=['A hand mill with a funnel, a crank with the letter d, a drawer and three labels: slopes, turning, sources. Alice stands beside it',
                'A square with the side 0.1 and four arrows round it with 0.1, 0.3465, minus 0.121 and minus 0.315',
                'Four boxes for the forms that wait for 0, 1, 2 and 3 steps, joined by arrows with d, and under the arrows gradient, curl and divergence',
                'From x squared y two ways lead by 2xy dx and x squared dy to minus 2x and plus 2x, together 0',
                'Nested fields: inside exact with 2xy dx + x squared dy, around it closed with a question mark, outside y squared dx + x dy',
                'Six boxes: one mill, the rule, a small round, slope and turn and source, ground twice, closed and exact']),
    'vi': dict(
        labels=['Độ dốc', 'Độ xoáy', 'Nguồn'], goes='{}', into=['chờ 0, 1', 'hoặc 2 bước'], out=['chờ thêm', 'một bước nữa'],
        total='cộng lại', per='cho mỗi đơn vị diện tích: {}', east='{} ⋅ {}',
        forms=['f', 'P dx + Q dy + R dz', 'P dy∧dz + Q dz∧dx + R dx∧dy', 'g dx∧dy∧dz'], small=['độ cao', 'mũi tên dọc theo', 'mũi tên băng qua', 'mật độ thể tích'], names=['gradient', 'rot', 'độ phân kỳ'], waits='chờ {}',
        first='độ dốc về đông trước', second='độ dốc về bắc trước', zero='cộng lại: 0',
        closed='đóng: dω = 0', exact='khớp: ω = dη', inring='?', no='không đóng', road=[('Một cái cối', 'ba mảnh nhãn'), ('Quy tắc', 'd đứng lên đầu'), ('Một vòng nhỏ', 'cho mỗi đơn vị diện tích'), ('Dốc, xoáy, nguồn', 'cùng một chữ d'), ('Xay hai lần', 'thì được 0'), ('Đóng và khớp', 'hai từ, một phép thử')],
        titles=['Chiếc cối xay tay có phễu, tay quay mang chữ d, ngăn kéo và ba mảnh nhãn: độ dốc, độ xoáy, nguồn. Alice đứng bên cạnh',
                'Hình vuông cạnh 0,1 với bốn mũi tên đi quanh, ghi 0,1, 0,3465, trừ 0,121 và trừ 0,315',
                'Bốn ô cho các dạng chờ 0, 1, 2 và 3 bước, nối bằng các mũi tên ghi chữ d, dưới mũi tên là gradient, rot và độ phân kỳ',
                'Từ x bình phương y có hai lối qua 2xy dx và x bình phương dy tới trừ 2x và cộng 2x, cộng lại bằng 0',
                'Hai vùng lồng nhau: trong cùng là khớp với 2xy dx + x bình phương dy, bao quanh là đóng với dấu hỏi, bên ngoài là y bình phương dx + x dy',
                'Sáu ô: một cái cối, quy tắc, một vòng nhỏ, dốc và xoáy và nguồn, xay hai lần, đóng và khớp']),
}


def mill(t, num):
    s = Sheet(700, 360)
    s.poly([(270, 40), (430, 40), (385, 104), (315, 104)], DARK, INK, 1.5)
    s.rect(262, 104, 176, 176, WOOD, INK, 2, r=6)
    s.rect(250, 280, 200, 48, DARK, INK, 2, r=4), s.rect(300, 290, 100, 28, WOOD, INK, 1.5, r=3), s.dot(350, 304, INK, 5)
    for i, w in enumerate(t['labels']):
        s.rect(288 + 4 * (i % 2), 122 + 50 * i, 120, 34, '#fffdf5', GREY, 1.2, r=2)
        s.text(348 + 4 * (i % 2), 145 + 50 * i, w, size=16, bold=True)
    s.line(438, 180, 484, 180, INK, 7), s.line(484, 183, 484, 112, INK, 7)
    s.rect(470, 76, 44, 36, ORANGE, INK, 1.5, r=10)
    s.text(492, 101, 'd', '#fff', bold=True, italic=True, size=22)
    s.arrow(150, 54, 262, 54, BLUE, 4, head=14)
    for i, w in enumerate(t['into']):
        s.text(136, 48 + 21 * i, w, at='end', size=15)
    s.arrow(246, 306, 156, 306, ORANGE, 4, head=14)
    for i, w in enumerate(t['out']):
        s.text(144, 300 + 21 * i, w, at='end', size=15)
    s.add(kit.person('alice', 610, 328, 1.5, -1, 25))
    return s


def small_round(t, num):
    s = Sheet(700, 330)
    a, x0, y0, g = 190, 180, 250, 6
    s.rect(x0, y0 - a, a, a, '#fbe6d2')
    for k, (p, q) in enumerate((((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0)))):
        ux, uy = q[0] - p[0], q[1] - p[1]
        s.arrow(x0 + a * p[0] + g * ux, y0 - a * p[1] - g * uy, x0 + a * q[0] - g * ux, y0 - a * q[1] + g * uy, BLUE, 5, head=15)
        x, y, at = ((x0 + a / 2, y0 + 28, 'middle'), (x0 + a + 14, y0 - a / 2 + 5, 'start'), (x0 + a / 2, y0 - a - 14, 'middle'), (x0 - 14, y0 - a / 2 + 5, 'end'))[k]
        s.text(x, y, num(float(ROUND[k]), 4).rstrip('0') if k != 1 else num(float(ROUND[k]), 4), at=at, bold=True, size=19)
    c = '(1; 1)' if num(.5) == '0,5' else '(1, 1)'
    s.dot(x0, y0, INK, 5), s.text(x0 - 10, y0 + 20, c, at='end', size=15)
    s.text(x0 + a / 2, y0 - a / 2 + 7, f"{num(float(H))} × {num(float(H))}", size=17)
    s.text(585, 140, t['total'], size=17), s.text(585, 176, num(float(sum(ROUND)), 4), bold=True, size=28)
    s.text(350, 316, t['per'].format(num(float(sum(ROUND) / H**2))), size=17)
    return s


def chain(t, num):
    s = Sheet(700, 250)
    wide = (70, 150, 232, 126)
    x = 8
    edges, words = [], []
    half = (26, 56, 58, 58) if num(.5) == '0,5' else (24, 46, 48, 64)
    for i, w in enumerate(wide):
        s.rect(x, 62, w, 52, SAND, INK, 1.4, r=5)
        s.text(x + w / 2, 94, t['forms'][i], size=15 if i != 0 else 20, bold=True)
        s.text(x + w / 2, 44, t['waits'].format(i), GREY, size=15)
        s.text(x + w / 2, 176 if i else 176, t['small'][i], size=14)
        s.line(x + w / 2, 118, x + w / 2, 158, '#c9c9c9', 1.5, dash='4 4')
        edges.append((x, x + w))
        words.append((x + w / 2 - half[i], x + w / 2 + half[i]))
        x += w + 35
    for i in range(3):
        a, b = edges[i][1], edges[i + 1][0]
        s.arrow(a + 3, 88, b - 3, 88, ORANGE, 4, head=11), s.text((a + b) / 2, 74, 'd', ORANGE, bold=True, italic=True, size=18)
        s.arrow(words[i][1] + 6, 171, words[i + 1][0] - 6, 171, BLUE, 2.5, head=10)
        s.text((words[i][1] + words[i + 1][0]) / 2, 204, t['names'][i], BLUE, bold=True, size=16)
    return s


def diamond(t, num):
    s = Sheet(700, 300)

    def box(x, y, w, words, fill=SAND, colour=INK):
        s.rect(x - w / 2, y - 24, w, 48, fill, INK, 1.4, r=5), s.text(x, y + 7, words, colour, bold=True, size=19)
    for y, a, b, name in ((72, '2xy dx', '2x dy ∧ dx = − 2x dx ∧ dy', 'first'), (212, 'x² dy', '+ 2x dx ∧ dy', 'second')):
        s.arrow(112, 142 + (-14 if y < 142 else 14), 182, y + (20 if y < 142 else -20), ORANGE, 3.5, head=12)
        s.arrow(276, y, 306, y, ORANGE, 3.5, head=12)
        box(228, y, 92, a), box(440, y, 264, b, '#fbe6d2' if y > 142 else '#dfe9f2')
        s.arrow(576, y + (18 if y < 142 else -18), 628, 142 + (-22 if y < 142 else 22), GREY, 3, head=11)
        s.text(300, 36 if y < 142 else 262, t[name], size=15)
    box(66, 142, 84, 'x²y'), box(650, 142, 60, '0')
    return s


def fields(t, num):
    s = Sheet(700, 320)
    s.rect(6, 6, 688, 308, PALE, GREY, 1.2, r=6)
    s.rect(180, 30, 490, 260, '#dfe9f2', BLUE, 2, r=90), s.rect(330, 92, 310, 150, '#fbe6d2', ORANGE, 2, r=60)
    s.text(425, 66, t['closed'], BLUE, bold=True, size=18)
    s.text(485, 146, t['exact'], ORANGE, bold=True, size=18)
    s.text(485, 190, '2xy dx + x² dy', size=18)
    s.text(256, 182, '?', bold=True, size=52)
    s.text(90, 150, t['no'], bold=True, size=17), s.text(92, 182, 'y² dx + x dy', size=17)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((mill, small_round, chain, diamond, fields, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
