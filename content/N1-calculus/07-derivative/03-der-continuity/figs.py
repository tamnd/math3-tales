"""The pictures of N1 7.3: the wheel that starts at ten, the cat, the crack, the needle, the two rooms."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import cat, needle, rim

TEXT = {
    'en': dict(titles=['The distance of the red mark, with a corner at ten', 'The height of the cat, with a leap at ten', 'The crack in the plate, with lines from the middle', 'A line between two laths and between two curves', 'Two rooms, one inside the other', 'The steps of the tale'],
               way='distance of the mark (m)', time='time (s)', left='slope 0', right='slope 2', corner='corner', height='height (m)', bench='on the bench', top='on the cupboard', middle='middle', slopes='slope',
               boards='between two laths', curves='between two curves', hinge='nail', cont='no jump at the point', diff='with a derivative', out='with a jump', cork='the cork at 10', damp='weevil between curves', wheel='the wheel at 10', crack='the crack at 0', shake='weevil between laths', cats='the cat', letters='the postage', road=[
                   ('Two answers', '0 before and 2 after'), ('A leap', 'the averages have no limit'), ('The theorem', 'quotient times h'), ('Not backwards', 'corner, upright, trembling'),
                   ('Damping', 'held between two curves'), ('The place itself', 'back to the quotient')]),
    'vi': dict(titles=['Quãng đường của vạch đỏ, điểm gãy tại 10', 'Độ cao của con mèo, nhảy tại 10', 'Vết nứt trên đĩa và các đường kẻ từ tâm', 'Vệt chân giữa hai thanh gỗ và giữa hai đường cong', 'Hai căn phòng, phòng này nằm trong phòng kia', 'Các bước của câu chuyện'],
               way='quãng đường của vạch đỏ (m)', time='thời gian (s)', left='độ dốc 0', right='độ dốc 2', corner='điểm gãy', height='độ cao (m)', bench='trên ghế dài', top='trên nóc tủ', middle='tâm đĩa', slopes='độ dốc',
               boards='giữa hai thanh gỗ', curves='giữa hai đường cong', hinge='đinh', cont='không nhảy tại điểm ấy', diff='có đạo hàm', out='có bước nhảy', cork='nút bấc tại 10', damp='mọt giữa hai đường cong', wheel='bánh xe tại 10', crack='vết nứt tại 0', shake='mọt giữa hai thanh gỗ', cats='con mèo', letters='tiền tem', road=[
                   ('Hai câu trả lời', 'trước là 0, sau là 2'), ('Bước nhảy', 'không có giới hạn'), ('Định lý', 'tỉ sai phân nhân h'), ('Không đọc ngược', 'gãy, dựng đứng, rung'),
                   ('Rung tắt dần', 'kẹp giữa hai đường cong'), ('Đúng điểm ấy', 'quay về tỉ sai phân')]),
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
    for sec in (10, 10.1, 11):
        s.line(x(sec), 240, x(sec), 246, GREY, 1.5)
        s.text(x(sec) + (10 if sec == 10.1 else -6 if sec == 10 else 0), 262, num(sec), GREY, size=14)
    low, high = p(0, float(cat(10)))[1], p(0, float(cat(11)))[1]
    s.line(80, low, 320, low, BLUE, 4)
    s.line(320, high, 620, high, BLUE, 4)
    for sec in (11, 10.1):
        s.line(320, low, x(sec), high, INK, 1.8, '7 5')
        s.dot(x(sec), high, INK, 5)
    s.dot(320, low, ORANGE, 7)
    s.ring(320, high, 6, colour=BLUE, width=2.5, dash='')
    s.add(kit.cat(262, low, 1.1), kit.cat(530, high, 1.1, look=-1))
    s.text(96, low - 12, t['bench'], at='start')
    s.text(356, high - 13, t['top'], at='start')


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
    for i, (h, q) in enumerate((('1', '1'), ('1/8', '4'), ('1/1000', '100'), ('1/1000000', '10000'))):
        y = 92 + 44 * i
        s.cell(400, y, 120, 36, h, SAND, 1)
        s.arrow(526, y + 18, 546, y + 18, GREY, 2, head=8)
        s.cell(552, y, 90, 36, q, BLUE, .15, bold=True)


def between(s, lang, t, num):
    """The laths have their true slopes 1 and -1: one unit is u in both directions."""
    u, y0 = 145, 165
    for k, power in enumerate((1, 2)):
        x0 = 175 + 350 * k
        at = lambda x, v: (x0 + u * x, y0 - u * v)
        s.line(x0 - u, y0, x0 + u, y0, GREY, 1, '4 4')
        for x, words in ((1, '1'), (.5, '1/2'), (.25, '1/4')):
            s.line(*at(x, 0), x0 + u * x, 318, GREY, 1, '3 4')
            s.text(x0 + u * x, 334, words, GREY, size=14)
        for side in (1, -1):
            s.curve([at(x / 100, side * abs(x / 100) ** power * (1 if x > 0 or power == 2 else -1)) for x in range(-100, 101)], '#7a5a3c', 6)
        track = [2.0 ** -i for i in range(9)] if power == 1 else [x / 400 for x in range(400, 0, -1)]
        for side in (1, -1):
            s.curve([at(side * x, side * float(needle(x, power))) for x in track] + [(x0, y0)], BLUE, 2.5)
            for i in range(4):
                x = 2.0 ** -i
                s.dot(*at(side * x, side * float(needle(x, power))), INK, 4.5)
        s.dot(x0, y0, ORANGE, 7)
        s.text(x0, y0 - (46 if power == 1 else 24), t['hinge'], size=15)
        s.text(x0, 364, t[('boards', 'curves')[k]], bold=True)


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
    for i, (picture, h) in enumerate(((wheel, 295), (leap, 295), (crack, 330), (between, 380), (rooms, 280), (road, 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
