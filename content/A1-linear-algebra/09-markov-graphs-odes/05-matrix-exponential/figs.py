"""The seven pictures of A1 9.5, drawn from the clock, the tea and the harbour in sums.py."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOTH, FIRST_A, FIRST_B, ONE, dot, tea, terms, walk

GREEN, BRASS, WALL = '#398d76', '#e3c982', '#eef2ea'
TEXT = {
    'en': dict(
        plate=['The tip goes at right', 'angles to the hand.', 'In one hour: as far', 'as the hand is long.'], speed='speed of the tip', cross='Oliver’s cross',
        moon='moon', tide='high tide', day='day',
        steps=['1 step', '2 steps', '4 steps', '12 steps'], start='start', end='after 1.2 hours', true='true path of the tip', dayno='4',
        zero=['the true matrix', 'the key eˣ on each number'],
        first='first vessel', second='second vessel', degrees='degrees', at0='start', at5='minute 5',
        harbour=['before', 'first B, then A', 'first A, then B', 'both together'],
        road=[('The plate', 'x′ = Ax'), ('One short step', 'I + hA'), ('Many steps', 'powers of one matrix'),
              ('The limit', 'e to the tA, a series'), ('Any start', 'one multiplication'), ('Any time', 'forwards and back')],
        titles=['A clock with one hand that points to three. An arrow goes up from the tip. A chalk cross lies outside the clock on the wallpaper',
                'Four quarter circles. A path of 1 step goes far out of the circle, paths of 2, 4 and 12 steps stay nearer to it',
                'Six arrows end to end. They go right, up, left, down, right and up, and become shorter, and end on a circle',
                'Two clock faces at time 0. On the left the hand is at three. On the right it points up to the right and is longer',
                'Two bars for the vessels at the start, 80 and 20, and two bars at minute five, each made of an orange and a blue piece',
                'A harbour in a square, and three slanted copies of it. The lighthouse is at (1, 1), (3, 2), (2, 3) and (2.72, 2.72)',
                'Six steps: plate, short step, many steps, limit, any start, any time']),
    'vi': dict(
        plate=['Đầu kim đi vuông góc', 'với kim. Trong một giờ:', 'một quãng bằng', 'chiều dài của kim.'], speed='tốc độ đầu kim', cross='dấu của Oliver',
        moon='trăng', tide='nước lên', day='ngày trong tuần',
        steps=['1 bước', '2 bước', '4 bước', '12 bước'], start='xuất phát', end='sau 1,2 giờ', true='đường đi đúng của đầu kim', dayno='thứ 4',
        zero=['ma trận đúng', 'bấm phím eˣ cho từng số'],
        first='bình thứ nhất', second='bình thứ hai', degrees='độ', at0='lúc đầu', at5='lúc 5 phút',
        harbour=['lúc đầu', 'B trước, A sau', 'A trước, B sau', 'cả hai cùng lúc'],
        road=[('Tấm biển', 'x′ = Ax'), ('Một bước ngắn', 'I + hA'), ('Nhiều bước', 'lũy thừa một ma trận'),
              ('Giới hạn', 'e mũ tA, một chuỗi'), ('Mọi điểm xuất phát', 'chỉ nhân một lần'), ('Mọi thời điểm', 'cả tới lẫn lui')],
        titles=['Đồng hồ một kim chỉ số ba. Từ đầu kim có mũi tên đi lên. Dấu phấn nằm ngoài đồng hồ, trên giấy dán tường',
                'Bốn phần tư đường tròn. Đường đi 1 bước ra xa đường tròn, đường đi 2, 4 và 12 bước ở gần hơn',
                'Sáu mũi tên nối đuôi nhau, sang phải, lên, sang trái, xuống, sang phải, lên, ngắn dần, và dừng trên đường tròn',
                'Hai mặt đồng hồ ở thời điểm 0. Bên trái kim chỉ số ba. Bên phải kim chếch lên và dài hơn',
                'Hai cột cho hai bình lúc đầu, 80 và 20, và hai cột lúc 5 phút, mỗi cột có một phần cam và một phần xanh',
                'Bến cảng trong một ô vuông và ba bản bị kéo nghiêng. Hải đăng ở (1; 1), (3; 2), (2; 3) và (2,72; 2,72)',
                'Sáu bước: tấm biển, bước ngắn, nhiều bước, giới hạn, mọi điểm xuất phát, mọi thời điểm']),
}


def dial(s, x, y, r):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r * 1.14:.1f}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    for k in range(12):
        a = radians(30 * k)
        s.line(x + r * 1.04 * cos(a), y - r * 1.04 * sin(a), x + r * 1.12 * cos(a), y - r * 1.12 * sin(a), INK, 3 if k % 3 == 0 else 1.5)


def cross(s, x, y, colour=INK, r=8):
    s.line(x - r, y - r, x + r, y + r, colour, 3.5)
    s.line(x - r, y + r, x + r, y - r, colour, 3.5)


def clock(t, num):
    s, x, y, r = Sheet(700, 364), 215, 210, 110
    s.rect(0, 0, 700, 364, WALL)
    for i in range(12):
        for j in range(6):
            s.dot(30 + i * 60 + 30 * (j % 2), 30 + j * 60, '#cfdccb', 3.5)
    s.add(f'<circle cx="{x}" cy="{y}" r="{r * 1.27:.1f}" fill="#c08a57" stroke="{INK}" stroke-width="2"/>')
    dial(s, x, y, r)
    for k, (dx, word) in enumerate(((-52, 'moon'), (0, 'day'), (52, 'tide'))):
        s.rect(x + dx - 24, y + 28, 48, 24, SAND, GREY, 1, 5)
        s.text(x + dx, y + (72 if k != 1 else 88), t[word], size=14)
    s.add(f'<circle cx="{x - 52}" cy="{y + 40}" r="8" fill="#f2d98a" stroke="{INK}" stroke-width="1"/>')
    s.text(x, y + 46, t['dayno'], size=15 if t['dayno'] == '4' else 14, bold=True)
    s.path(f'M{x + 34} {y + 42}q9 -9 18 0t18 0', stroke=BLUE, width=2.5)
    s.arrow(x, y, x + r, y, INK, 5, head=18)
    s.dot(x, y, INK, 7)
    s.arrow(x + r, y, x + r, y - r * .72, BLUE, 4, head=16)
    s.rect(x + r + 38, y - 74, 122, 26, '#fff', r=5, opacity=.9)
    s.text(x + r + 99, y - 56, t['speed'], BLUE, size=15)
    cross(s, x + r, y - 1.2 * r)
    s.rect(x + r + 14, y - 1.2 * r - 13, 116, 26, '#fff', r=5, opacity=.9)
    s.text(x + r + 72, y - 1.2 * r + 5, t['cross'], size=15)
    s.rect(486, 206, 192, 118, BRASS, INK, 2, 8)
    for i, words in enumerate(t['plate']):
        s.text(582, 236 + 23 * i, words, size=15)
    return s


def steps(t, num):
    s, r = Sheet(700, 270), 115
    for k, n in enumerate((1, 2, 4, 12)):
        x, y = 24 + k * 172, 225
        s.arc(x, y, r, 0, 90, GREY, 2)
        s.line(x, y, x + r + 8, y, PALE, 2)
        s.line(x, y, x, y - r - 8, PALE, 2)
        p = [(x + a * r, y - b * r) for a, b in walk(n)]
        s.curve(p, ORANGE, 3)
        for q in p[1:]:
            s.dot(*q, ORANGE, 4 if n < 12 else 3)
        s.dot(*p[0], INK, 5)
        cross(s, x + cos(1.2) * r, y - sin(1.2) * r, BLUE, 6)
        s.text(x + 60, 38, t['steps'][k], size=16, bold=True)
    s.text(24 + r, 252, t['start'], size=14)
    cross(s, 212, 247, BLUE, 6)
    s.text(228, 252, t['end'], at='start', size=14)
    s.line(388, 247, 418, 247, GREY, 2)
    s.text(428, 252, t['true'], at='start', size=14)
    return s


def pieces(t, num):
    s = Sheet(700, 390)
    fifths = s.plane(200, 345, 48, (0, 6), (0, 6), num=lambda v: num(v / 5, 1) if v else 0)

    def p(a, b):
        return fifths(5 * a, 5 * b)
    s.arc(*p(0, 0), 240, 0, 90, GREY, 2)
    q, c = (0, 0), (INK, BLUE, ORANGE, GREEN, INK, BLUE)
    for k, v in enumerate(terms()[:6]):
        z = (q[0] + v[0], q[1] + v[1])
        s.arrow(*p(*q), *p(*z), c[k], 4, head=14 if k < 4 else 8)
        q = z
    s.text(p(.5, 0)[0], p(0, 0)[1] - 12, '1', size=16, bold=True)
    s.text(p(1, .6)[0] + 12, p(1, .6)[1], num(1.2, 1), BLUE, 'start', 16, True)
    s.text(p(.64, 1.2)[0], p(.64, 1.2)[1] - 12, num(.72, 2), ORANGE, size=16, bold=True)
    s.text(p(.28, 1.05)[0] - 10, p(.28, 1.05)[1] + 5, num(.288, 3), GREEN, 'end', 16, True)
    s.text(p(.36, .912)[0], p(.36, .912)[1] + 19, num(.086, 3), at='middle', size=14, bold=True)
    e = p(cos(1.2), sin(1.2))
    s.text(e[0] + 14, e[1] - 38, f"{t['end']}:", at='start', size=15)
    s.text(e[0] + 14, e[1] - 17, num(cos(1.2), 3) + ('; ' if num(.5) == '0,5' else ', ') + num(sin(1.2), 3), at='start', size=15, bold=True)
    return s


def jump(t, num):
    s, r = Sheet(700, 290), 95
    for k, tip in enumerate((dot(ONE, (1, 0)), dot(((1, 1), (1, 1)), (1, 0)))):
        x, y = 185 + 330 * k, 165
        dial(s, x, y, r)
        s.arrow(x, y, x + tip[0] * r, y - tip[1] * r, INK if k == 0 else ORANGE, 5, head=18)
        s.dot(x, y, INK, 7)
        s.text(x, 32, t['zero'][k], size=16, bold=True)
        s.text(x + tip[0] * r + 22, y - tip[1] * r + (6 if k == 0 else -4), num(1) + ('; ' if num(.5) == '0,5' else ', ') + num(tip[1]), at='start', size=15)
    return s


def mixture(t, num):
    s, base, high = Sheet(700, 330), 275, 2.6
    m, start = tea(5), (80, 20)
    colours = (ORANGE, BLUE)
    for v in (0, 20, 40, 60, 80):
        s.line(70, base - v * high, 670, base - v * high, GREY if v == 0 else PALE, 1.5)
        s.text(60, base - v * high + 5, v, at='end', size=14)
    s.text(34, 34, t['degrees'], at='start', size=15)
    for k in (0, 1):
        x = 110 + k * 120
        s.rect(x, base - start[k] * high, 80, start[k] * high, colours[k], r=3, opacity=.75)
        s.text(x + 40, base - start[k] * high - 8, start[k], size=16, bold=True)
        s.text(x + 40, base + 22, t['first' if k == 0 else 'second'], size=14)
        x, y = 410 + k * 130, base
        for j in (0, 1):
            part = m[k][j] * start[j]
            s.rect(x, y - part * high, 100, part * high, colours[j], r=3, opacity=.75)
            s.text(x + 50, y - part * high / 2 + 5, f'{num(m[k][j], 3)} × {start[j]}', '#fff' if part > 6 else INK, size=15, bold=True)
            y -= part * high
        s.text(x + 50, y - 8, num(sum(m[k][j] * start[j] for j in (0, 1)), 1), size=16, bold=True)
        s.text(x + 50, base + 22, t['first' if k == 0 else 'second'], size=14)
    s.text(210, base + 46, t['at0'], size=16, bold=True)
    s.text(525, base + 46, t['at5'], size=16, bold=True)
    s.line(348, 40, 348, base + 40, GREY, 1.5, '4 5')
    return s


def harbour(t, num):
    s, u = Sheet(700, 250), 46
    sea = [(0, 0), (1, 0), (1, .35), (0, .35)]
    boat = [(.12, .35), (.52, .35), (.44, .22), (.2, .22)]
    sail = [(.32, .37), (.32, .82), (.54, .42)]
    tower = [(.8, .35), (.86, .9), (1, 1), (1, .35)]
    for k, m in enumerate((ONE, FIRST_B, FIRST_A, BOTH)):
        x, y = 26 + k * 172, 205

        def p(z, m=m, x=x, y=y):
            a, b = dot(m, z)
            return x + a * u, y - b * u
        for v in range(4):
            s.line(x, y - v * u, x + 3 * u, y - v * u, PALE, 1.5)
            s.line(x + v * u, y, x + v * u, y - 3 * u, PALE, 1.5)
        s.poly([p(z) for z in ((0, 0), (1, 0), (1, 1), (0, 1))], '#fff', INK, 2)
        s.poly([p(z) for z in sea], BLUE, opacity=.45)
        s.poly([p(z) for z in boat], INK)
        s.poly([p(z) for z in sail], ORANGE)
        s.poly([p(z) for z in tower], '#b5524a')
        z = dot(m, (1, 1))
        s.dot(*p((1, 1)), INK, 5)
        d = 0 if k < 3 else 2
        s.text(p((1, 1))[0] - (0 if k == 0 else 8), p((1, 1))[1] - 10, num(z[0], d) + ('; ' if num(.5) == '0,5' else ', ') + num(z[1], d), at='middle', size=14, bold=True)
        s.text(x + 1.5 * u, 32, t['harbour'][k], size=15, bold=True)
        for v in (0, 1, 2, 3):
            s.text(x + v * u, y + 20, v, size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((clock, steps, pieces, jump, mixture, harbour, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
