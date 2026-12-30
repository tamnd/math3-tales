"""The pictures of N1 7.3: the wheel that starts at ten, the cat, the crack, the needle, the two rooms."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import cat, needle, rim

TEXT = {
    'en': dict(titles=['The way of the red mark, with a corner at ten', 'The height of the cat, with a leap at ten', 'The crack in the plate, with lines from the middle', 'The needle between two boards and between two curves', 'Two rooms, one inside the other', 'The steps of the tale'],
               way='way of the mark (m)', time='time (s)', left='slope 0', right='slope 2', corner='corner', height='height (m)', bench='on the bench', top='on the cupboard', middle='middle', slopes='slope',
               boards='between two boards', curves='between two curves', hinge='hinge', cont='no jump at the point', diff='with a derivative', out='with a jump', cork='the cork at 10', damp='needle between curves', wheel='the wheel at 10', crack='the crack at 0', shake='needle between boards', cats='the cat', letters='the postage', road=[
                   ('Two answers', '0 before and 2 after'), ('A leap', 'the averages run away'), ('The theorem', 'quotient times h'), ('Not backwards', 'corner, upright, trembling'),
                   ('Damping', 'held between two curves'), ('The place itself', 'back to the quotient')]),
    'vi': dict(titles=['Quãng đường của vạch đỏ, gãy ở giây thứ mười', 'Độ cao của con mèo, nhảy ở giây thứ mười', 'Vết nứt trên đĩa và các đường kẻ từ tâm', 'Cây kim giữa hai tấm ván và giữa hai đường cong', 'Hai căn phòng, phòng này nằm trong phòng kia', 'Các bước của câu chuyện'],
               way='quãng đường của vạch đỏ (m)', time='thời gian (s)', left='độ dốc 0', right='độ dốc 2', corner='chỗ gãy', height='độ cao (m)', bench='trên ghế dài', top='trên nóc tủ', middle='tâm đĩa', slopes='độ dốc',
               boards='giữa hai tấm ván', curves='giữa hai đường cong', hinge='bản lề', cont='không nhảy tại điểm ấy', diff='có đạo hàm', out='có bước nhảy', cork='nút bấc ở 10', damp='kim giữa hai đường cong', wheel='bánh xe ở 10', crack='vết nứt ở 0', shake='kim giữa hai tấm ván', cats='con mèo', letters='tiền tem', road=[
                   ('Hai câu trả lời', 'trước là 0, sau là 2'), ('Bước nhảy', 'số trung bình chạy mất'), ('Định lý', 'tỉ sai phân nhân h'), ('Không đọc ngược', 'gãy, dựng đứng, rung'),
                   ('Rung tắt dần', 'kẹp giữa hai đường cong'), ('Đúng chỗ ấy', 'quay về tỉ sai phân')]),
}


def wheel(s, lang, t, num):
    p = s.plane(80, 240, 32, (0, 13), (0, 6), step=2, unit_y=32)
    s.text(94, 26, t['way'], at='start')
    s.text(290, 284, t['time'])
    s.line(*p(0, 0), *p(10, rim(10)), BLUE, 4)
    s.line(*p(10, 0), *p(13, rim(13)), BLUE, 4)
    s.dot(*p(10, 0), ORANGE, 7)
    s.text(p(5, 0)[0], 230, t['left'], bold=True)
    s.text(p(11.6, 3.2)[0] - 14, p(0, 3.6)[1], t['right'], at='end', bold=True)
    s.text(p(10, 0)[0] - 4, p(0, .8)[1], t['corner'], at='end')
    s.ring(606, 150, 66, colour=INK, width=8, dash='')
    for k in range(8):
        s.add(f'<g transform="rotate({45 * k} 606 150)"><path d="M606 150V84" stroke="{INK}" stroke-width="4"/><path d="M606 84V68" stroke="#7a5a3c" stroke-width="9"/></g>')
    s.dot(606 + 47, 150 - 47, '#c2410c', 8)
    s.arrow(584, 240, 628, 240, ORANGE, 3)


def leap(s, lang, t, num):
    p = lambda _, v: (80, 240 - 66 * v)
    s.arrow(80, 240, 80, 24, GREY, 1.5, head=8)
    for v in range(4):
        s.text(70, p(0, v)[1] + 5, v, GREY, at='end', size=14)
        s.line(80, p(0, v)[1], 620, p(0, v)[1], PALE, 1)
    x = lambda sec: 80 + 24 * sec if sec < 0 else 320 + 260 * (sec - 10)
    s.arrow(80, 240, 640, 240, GREY, 1.5, head=8)
    s.text(94, 30, t['height'], at='start')
    s.text(560, 284, t['time'])
    for sec in (10, 10.25, 10.5, 11):
        s.line(x(sec), 240, x(sec), 246, GREY, 1.5)
        s.text(x(sec), 262, num(sec), GREY, size=14)
    low, high = p(0, float(cat(10)))[1], p(0, float(cat(11)))[1]
    s.line(80, low, 320, low, BLUE, 4)
    s.line(320, high, 620, high, BLUE, 4)
    for sec in (11, 10.5, 10.25):
        s.line(320, low, x(sec), high, INK, 1.8, '7 5')
        s.dot(x(sec), high, INK, 5)
    s.dot(320, low, ORANGE, 7)
    s.ring(320, high, 6, colour=BLUE, width=2.5, dash='')
    s.add(kit.cat(262, low, 1.1), kit.cat(478, high, 1.1, look=-1))
    s.text(96, low - 12, t['bench'], at='start')
    s.text(334, high - 13, t['top'], at='start')


def crack(s, lang, t, num):
    cx, cy, r = 220, 165, 150
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{r - 26}" fill="none" stroke="{PALE}" stroke-width="3"/>')
    k = 126
    root = lambda x: abs(x) ** (1 / 3) * (1 if x >= 0 else -1)
    # the unit of the plate: 1 to the right is k, 1 upwards is k * .72
    s.line(cx, cy - r + 6, cx, cy + r - 6, ORANGE, 3)
    for h, w in ((1, 1.8), (.125, 1.8), (.02, 1.8)):
        s.line(cx, cy, cx + k * h, cy - k * .72 * root(h), INK, w, '6 5')
    s.curve([(cx + k * v / 1000, cy - k * .72 * root(v / 1000)) for v in range(-1080, 1081, 4)], BLUE, 4)
    for h in (1, .125, .02):
        s.dot(cx + k * h, cy - k * .72 * root(h), INK, 5)
    s.dot(cx, cy, ORANGE, 7)
    s.text(cx + 14, cy + 24, t['middle'], at='start')
    s.text(460, 74, 'h', bold=True)
    s.text(597, 74, t['slopes'], bold=True)
    for i, (h, q) in enumerate((('1', '1'), ('1/8', '4'), ('1/1000', '100'), ('1/1000000', '10 000'))):
        y = 92 + 44 * i
        s.cell(400, y, 120, 36, h, SAND, 1)
        s.arrow(526, y + 18, 546, y + 18, GREY, 2, head=8)
        s.cell(552, y, 90, 36, q, BLUE, .15, bold=True)


def between(s, lang, t, num):
    for k, power in enumerate((1, 2)):
        x0, y0, u, v = 40 + 345 * k, 150, 280, 105
        pts = [i / 200 for i in range(201)]
        for side in (1, -1):
            s.curve([(x0 + u * x, y0 - v * side * x ** power) for x in pts], '#7a5a3c', 5)
        s.line(x0, y0, x0 + u, y0, GREY, 1, '4 4')
        knots = [2.0 ** -i for i in range(9)]
        s.curve([(x0 + u * x, y0 - v * float(needle(x, power))) for x in knots] + [(x0, y0)], BLUE, 2.5) if power == 1 else s.curve([(x0 + u * x / 400, y0 - v * float(needle(x / 400, 2))) for x in range(400, -1, -1)], BLUE, 2.5)
        for i in range(4):
            x = 2.0 ** -i
            s.dot(x0 + u * x, y0 - v * float(needle(x, power)), INK, 4.5)
        s.dot(x0, y0, ORANGE, 7)
        s.text(x0 - 6, y0 + 34, t['hinge'], at='start', size=15)
        s.text(x0 + 140, 296, t[('boards', 'curves')[k]], bold=True)


def rooms(s, lang, t, num):
    s.rect(210, 14, 478, 252, SAND, INK, 2, 14)
    s.rect(450, 52, 224, 200, BLUE, INK, 2, 12, .14)
    s.text(330, 42, t['cont'], bold=True)
    s.text(562, 80, t['diff'], bold=True)
    s.text(104, 42, t['out'], bold=True)
    for y, words in ((130, t['cork']), (180, t['damp'])):
        s.text(562, y, words)
    for y, words in ((110, t['wheel']), (160, t['crack']), (210, t['shake'])):
        s.text(330, y, words)
    s.add(kit.cat(104, 128, 1.2))
    s.text(104, 156, t['cats'])
    s.text(104, 206, t['letters'])


def road(s, lang, t, num):
    s.road(t['road'])


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((wheel, 295), (leap, 295), (crack, 330), (between, 310), (rooms, 280), (road, 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
