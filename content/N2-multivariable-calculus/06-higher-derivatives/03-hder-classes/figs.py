"""The eight pictures of N2 6.3: the four banks, the trembling path, the mixed derivative of the strange ground, the rings of the classes and the funnel."""
from math import atan2, cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import RUNS, g_mixed, slope, tremble, tremble_slope, value

TEXT = {
    'en': dict(
        level='level part', bank='bank', joint='joint', metre='1 m', step='step', edge='edge', jump='the bend jumps', nothing='no jump', who=['the hand complains', 'the ski complains', 'the soup complains', 'nobody complains'], height='height', slope='slope', bend='bend', same='the joints look alike', then='0, then ', jumps='jumps by 1/2', calm='starts at 0',
        board='a flat board fits', path='the path', slopes='its slope', e='east', n='north', all='smooth', fence='fence', section='from the side', above='from above', every='every derivative exists', none='no slope here',
        road=[('Oliver’s run', 'the soup jumps'), ('Height, slope, bend', 'hand, ski, soup'), ('Four banks', 'each stops elsewhere'), ('Class with number k', 'k derivatives, no jump'), ('Rules and a fence', 'judge the parts'), ('Ticket', 'theorems ask for it')],
        titles=['A level track and after it a bank of the height x squared over 4. A sledge with a professor, a book and a bowl of soup comes from the left',
                'Four banks after the same level part: a step, an edge, a bank whose bend jumps, and a bank without a jump',
                'Graphs of height, slope and bend for two banks. On the left the bend jumps from 0 to one half, on the right it starts at 0',
                'Rings one inside the other: C0, a flat board fits, C1, C2 and smooth, with an example in each',
                'The graph of x squared times the sine of 1 over x between two parabolas, and below it the slope, which swings between -1 and 1',
                'A disc whose colours change with the direction: 1 along the east axis, -1 along the north axis, 0 along the diagonals',
                'The funnel cut through the middle with the slopes -1 and 1, and its map with a small fence round the middle',
                'Six steps: the run, height, slope and bend, four banks, the class, rules and a fence, the ticket']),
    'vi': dict(
        level='quãng nằm ngang', bank='dốc', joint='chỗ nối', metre='1 m', step='bậc', edge='gờ', jump='độ cong nhảy', nothing='không nhảy', who=['bàn tay chê', 'ván trượt chê', 'bát canh chê', 'không ai chê'], height='độ cao', slope='độ dốc', bend='độ cong', same='hai chỗ nối trông giống nhau', then='0, rồi ', jumps='nhảy lên 1/2', calm='bắt đầu từ 0',
        board='đặt khít được ván phẳng', path='con đường', slopes='độ dốc', e='đông', n='bắc', all='hàm trơn', fence='hàng rào', section='nhìn từ bên cạnh', above='nhìn từ trên xuống', every='đạo hàm nào cũng có', none='ở đây không có độ dốc',
        road=[('Đường xe trượt', 'canh nảy khỏi bát'), ('Cao, dốc, cong', 'tay, ván trượt, canh'), ('Bốn con dốc', 'mỗi dốc dừng một nơi'), ('Lớp mang số k', 'k đạo hàm, không nhảy'), ('Quy tắc, hàng rào', 'xét từng phần'), ('Tấm vé', 'định lý đòi xem')],
        titles=['Một quãng nằm ngang rồi đến con dốc có độ cao x bình phương chia 4. Chiếc xe trượt chở giáo sư, cuốn sách và bát canh đi từ bên trái sang',
                'Bốn con dốc, dốc nào cũng nối vào một quãng nằm ngang như nhau: có bậc, có gờ, có độ cong nhảy, và không có gì nhảy',
                'Đồ thị độ cao, độ dốc và độ cong của hai con dốc. Bên trái độ cong nhảy từ 0 lên một phần hai, bên phải độ cong bắt đầu từ 0',
                'Các vòng lồng nhau: C0, đặt khít được ván phẳng, C1, C2 và hàm trơn, mỗi vòng có một ví dụ',
                'Đồ thị của x bình phương nhân sin của 1 chia x nằm giữa hai parabol, bên dưới là độ dốc dao động giữa -1 và 1',
                'Hình tròn có màu đổi theo hướng: 1 dọc trục đông, -1 dọc trục bắc, 0 dọc hai đường chéo',
                'Cái phễu cắt qua tâm với hai độ dốc -1 và 1, và bản đồ có hàng rào nhỏ quanh tâm',
                'Sáu bước: đường xe trượt, độ cao, độ dốc và độ cong, bốn con dốc, lớp, quy tắc và hàng rào, tấm vé']),
}
SNOW = '#e9eef4'


def run(p, x):
    return float(value(p, x)) if x > 0 else 0.0


def side(t, num):
    s = Sheet(700, 290)
    x0, y0, u = 430, 220, 105
    xs = [-3.9 + k * .02 for k in range(317)]
    line = [(x0 + x * u, y0 - u * run(RUNS[2], x)) for x in xs]
    s.poly([(line[0][0], 250), *line, (line[-1][0], 250)], SNOW)
    s.curve(line, INK, 2.5)
    s.ring(x0, y0, 11, colour=ORANGE, width=2.5, dash='')
    s.text(x0, y0 + 50, t['joint'], bold=True)
    s.text(190, y0 + 50, t['level'])
    s.text(600, y0 + 50, t['bank'])
    # the sledge with the professor, who reads
    a, b = 150, y0
    s.path(f'M{a} {b - 3}H{a + 112}q16 0 16 -18', stroke='#8a6d3b', width=5)
    for k in (22, 88):
        s.line(a + k, b - 4, a + k, b - 22, '#8a6d3b', 4)
    s.line(a + 4, b - 24, a + 108, b - 24, '#8a6d3b', 6)
    s.poly([(a + 18, b - 27), (a + 24, b - 72), (a + 52, b - 72), (a + 56, b - 27)], '#7d8aa0')
    s.line(a + 40, b - 34, a + 86, b - 34, '#56617a', 13)
    s.line(a + 86, b - 34, a + 92, b - 12, '#56617a', 10)
    s.dot(a + 38, b - 89, '#f0cfae', 16)
    s.path(f'M{a + 22} {b - 92}q2 -18 18 -17q12 1 14 10', stroke='#c9c9c9', width=6)
    s.line(a + 44, b - 64, a + 72, b - 76, '#7d8aa0', 7)
    s.poly([(a + 64, b - 92), (a + 80, b - 86), (a + 80, b - 66), (a + 64, b - 72)], BLUE, INK, 1)
    s.poly([(a + 80, b - 86), (a + 96, b - 92), (a + 96, b - 72), (a + 80, b - 66)], BLUE, INK, 1)
    s.path(f'M{a + 62} {b - 54}h30q-3 16 -15 16t-15 -16z', '#fff', INK, 1.5)
    s.path(f'M{a + 64} {b - 54}h26', stroke=ORANGE, width=4)
    s.arrow(40, 70, 130, 70, GREY, 2.5)
    s.size(x0 + 2 * u, y0, x0 + 2 * u, y0 - u, t['metre'])
    s.line(x0 + 12, y0, x0 + 2 * u - 8, y0, GREY, 1.3, '5 5')
    return s


def banks(t, num):
    s = Sheet(700, 260)
    names = ['1/2', 'x/2', 'x²/4', 'x³/12']
    for k, p in enumerate(RUNS):
        x0, y0, u = 10 + 173 * k, 160, 58
        joint = x0 + 50
        line = [(joint + i * .02 * u, y0 - u * run(p, i * .02)) for i in range(1, 91)]
        whole = [(x0, y0), (joint, y0), *line]
        s.poly([(x0, 184), *whole, (whole[-1][0], 184)], SNOW)
        s.curve([(x0, y0), (joint, y0)], INK, 2.5)
        if k == 0:
            s.line(joint, y0, joint, y0 - u / 2, ORANGE, 5)
        s.curve(line if k == 0 else [(joint, y0), *line], INK, 2.5)
        s.dot(joint, y0, GREY if k == 3 else ORANGE, 5)
        s.text(x0 + 76, 40, names[k], bold=True, size=18)
        s.text(x0 + 76, 212, t[('step', 'edge', 'jump', 'nothing')[k]], bold=True, size=15)
        s.text(x0 + 76, 238, t['who'][k], size=14)
    return s


def stacked(t, num):
    s = Sheet(700, 470)
    for c, p in ((0, RUNS[2]), (1, RUNS[3])):
        x0, u, orders = 250 + 290 * c, 62, [p, slope(p), slope(slope(p))]
        s.text(x0, 30, ('x²/4', 'x³/12')[c], bold=True, size=18)
        for r, q in enumerate(orders):
            y0 = (150, 285, 420)[r]
            s.line(x0 - 125, y0, x0 + 125, y0, GREY, 1.2)
            s.line(x0, y0 + 8, x0, y0 - 80, GREY, 1.2, '4 4')
            jump = r == 2 and c == 0
            colour = ORANGE if r == 2 else BLUE
            s.line(x0 - 125, y0, x0, y0, colour, 3.5)
            s.curve([(x0 + k * .02 * u, y0 - u * run(q, max(k * .02, 1e-9))) for k in range(96)], colour, 3.5)
            if jump:
                s.add(f'<circle cx="{x0}" cy="{y0}" r="5" fill="{ORANGE}"/>', f'<circle cx="{x0}" cy="{y0 - u / 2}" r="5" fill="#fff" stroke="{ORANGE}" stroke-width="2.5"/>')
            if r == 2:
                s.text(x0 - 10, y0 - 42, t['jumps' if jump else 'calm'], at='end', size=14, bold=True)
            if c == 0:
                s.text(108, y0 - 20, t[('height', 'slope', 'bend')[r]], at='end', bold=True)
    s.text(395, 62, t['same'], size=14)
    s.text(250, 450, t['joint'], size=14)
    s.text(540, 450, t['joint'], size=14)
    return s


def rings(t, num):
    s = Sheet(700, 400)
    steps = [('C⁰', t['then'] + 'x/2'), (t['board'], 'x² sin(1/x)'), ('C¹', t['then'] + 'x²/4'), ('C²', t['then'] + 'x³/12'), ('C∞', 'eˣ cos y')]
    for k, (name, example) in enumerate(steps):
        x, y, w, h = 14 + 24 * k, 12 + 58 * k, 672 - 48 * k, 376 - 68 * k
        s.rect(x, y, w, h, BLUE, INK, 1.5, r=26, opacity=.07 if k else .04)
        s.text(x + 26, y + 36, name if k < 4 else f"C∞, {t['all']}", at='start', bold=True, size=18)
        s.text(x + w - 26, y + 36, example, at='end', size=18)
    return s


def path(t, num):
    s = Sheet(700, 480)
    x0, u = 350, 1200
    xs = [k * .00005 for k in range(-5000, 5001)]
    y0, v = 130, 1700
    for sign in (1, -1):
        s.add('<g stroke-dasharray="6 5">')
        s.curve([(x0 + x * u, y0 - sign * v * x * x) for x in xs[::100]], GREY, 1.4)
        s.add('</g>')
    s.line(x0 - 310, y0, x0 + 318, y0, GREY, 1.2)
    s.curve([(x0 + x * u, y0 - v * tremble(x)) for x in xs[::10]], BLUE, 2.2)
    s.text(x0, 32, t['path'], bold=True)
    s.text(x0 + .25 * u + 12, y0 - v * .0625 + 14, 'x²', at='start', size=15)
    s.text(x0 + .25 * u + 12, y0 + v * .0625 + 2, '−x²', at='start', size=15)
    y1, w = 365, 72
    for j in (-1, 0, 1):
        s.line(x0 - 310, y1 - j * w, x0 + 310, y1 - j * w, '#d5d5d5' if j else GREY, 1.2)
        s.text(x0 - 320, y1 - j * w + 5, num(j), at='end', size=14)
    # close to 0 the line would be one blot, so it is a band there
    near = .012
    for sign in (1, -1):
        pts = [(x0 + sign * x * u, y1 - w * tremble_slope(x)) for x in (1 / (4 + k * (1 / near - 4) / 1000) for k in range(1001))]
        s.curve([(round(a, 1), round(b, 1)) for a, b in pts], ORANGE, 1.6)
    s.rect(x0 - near * u, y1 - w, 2 * near * u, 2 * w, ORANGE)
    s.dot(x0, y1, INK, 5)
    s.text(x0, 268, t['slopes'], bold=True)
    for x in (-.2, -.1, .1, .2):
        s.line(x0 + x * u, y1 + 86, x0 + x * u, y1 + 94, GREY, 1.5)
        s.text(x0 + x * u, y1 + 110, num(x, 1), GREY, size=14)
    s.text(x0, y1 + 110, '0', GREY, size=14)
    return s


def directions(t, num):
    s = Sheet(700, 400)
    cx, cy, r, n = 300, 205, 155, 120
    for k in range(n):
        a, b = 2 * pi * k / n, 2 * pi * (k + 1) / n
        v = g_mixed(cos((a + b) / 2), sin((a + b) / 2))
        s.poly([(cx, cy), (cx + r * cos(a), cy - r * sin(a)), (cx + r * cos(b), cy - r * sin(b))], ORANGE if v > 0 else BLUE, opacity=min(.75, .6 * abs(v)))
    for c in (.35, .7):
        s.ring(cx, cy, c * r, colour='#ffffff', width=1.5)
    for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1), (2, 1)):
        a = atan2(y, x)
        s.line(cx, cy, cx + r * cos(a), cy - r * sin(a), INK, 1.3)
        words = num(g_mixed(x, y))
        dx, dy = (r + 18) * cos(a), (r + 18) * sin(a)
        s.text(cx + dx, cy - dy + 6, words, at='start' if x > 0 and y >= 0 or x > 0 else ('end' if x < 0 else 'middle'), bold=True, size=18)
    s.dot(cx, cy, INK, 5)
    s.arrow(590, 340, 590, 290, INK, 2, head=9)
    s.arrow(590, 340, 640, 340, INK, 2, head=9)
    s.text(590, 282, t['n'], size=14)
    s.text(615, 362, t['e'], size=14)
    return s


def funnel(t, num):
    s = Sheet(700, 360)
    x0, y0, u = 180, 230, 130
    s.text(x0, 30, t['section'], size=15)
    s.line(x0 - 150, y0, x0 + 150, y0, GREY, 1.2)
    s.curve([(x0 - u, y0 - u), (x0, y0), (x0 + u, y0 - u)], BLUE, 4)
    s.dot(x0, y0, ORANGE, 7)
    s.text(x0 - 84, y0 - 62, num(-1), at='end', bold=True, size=18)
    s.text(x0 + 84, y0 - 62, num(1), at='start', bold=True, size=18)
    s.text(x0, y0 + 30, t['none'], size=15)
    for x in (-32, 32):
        s.line(x0 + x, y0 + 4, x0 + x, y0 - 62, '#8a6d3b', 5)
    cx, cy = 510, 185
    s.text(cx, 30, t['above'], size=15)
    s.dot(cx, cy, SAND, 130)
    for k in (.3, .55, .8):
        s.ring(cx, cy, 130 * k * 1.1, colour=BLUE, width=1.3, dash='')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="32" fill="#fff" stroke="#8a6d3b" stroke-width="5" stroke-dasharray="7 4"/>')
    s.dot(cx, cy, ORANGE, 7)
    s.text(cx, cy + 152, t['every'], size=15)
    s.line(cx + 36, cy - 14, cx + 130, cy - 90, GREY, 1.3)
    s.text(cx + 134, cy - 96, t['fence'], size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((side, banks, stacked, rings, path, directions, funnel, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
