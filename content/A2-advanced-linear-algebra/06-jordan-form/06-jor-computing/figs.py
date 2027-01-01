"""The seven pictures of A2 6.6: two weighings, two arrows that look like one, the stair with a return, the circle, the chart and the drawers."""
import sys
from math import log10
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MOVED, circle

sys.path.append(str(Path(__file__).parents[1]))
from stairs import DARK, bend, stair

TEXT = {
    'en': dict(
        first='first time', second='second time', true='as they are', tall='all heights fifteen times larger', back=['only ', ' comes back'], steps=['step 1', 'step 2', 'step 3'],
        size='moved by', axis='steps of the stair', re='real', im='imaginary', exact='exact', measured='measured', up=['whole numbers, fractions, letters', 'Which stairs?'],
        down=['weighed, rounded', 'How far to a lower rank?'],
        road=[('Two weighings', '0 or 0.0001'), ('Two plates', 'a stair or two single steps'), ('The return', 'one round in n beats'),
              ('The n-th root', 'longer stairs, larger faults'), ('Not continuous', 'nothing in the middle'), ('Two drawers', 'exact or measured')],
        titles=['Edmund stands between two scales with the same small box on each. The left dial shows 0.0000, the right dial 0.0001',
                'Above, two arrows that almost lie on each other. Below, the same arrows with larger heights: one points up, one points down',
                'A stair with three steps. Arrows fall from step 3 to step 2, from step 2 to step 1. A long dashed arrow goes from below step 1 back to step 3',
                'The plane of complex numbers with a circle of radius 0.1 around 0 and eight points on it',
                'Bars for stairs with 2, 4, 8 and 16 steps: their numbers move by 10 to the power −8, −4, −2 and −1',
                'A counter with two drawers. The upper one is for exact plates, the lower one for measured plates',
                'Six steps: two weighings, two plates, the return, the n-th root, not continuous, two drawers']),
    'vi': dict(
        first='lần thứ nhất', second='lần thứ hai', true='vẽ đúng như thật', tall='độ cao phóng lên mười lăm lần', back=['chỉ ', ' quay về'], steps=['bậc 1', 'bậc 2', 'bậc 3'],
        size='lệch đi', axis='số bậc của cầu thang', re='thực', im='ảo', exact='chính xác', measured='đo được', up=['số nguyên, phân số, chữ', 'Có những cầu thang nào?'],
        down=['cân được, đã làm tròn', 'Bao xa thì hạng giảm?'],
        road=[('Hai lần cân', '0 hay 0,0001'), ('Hai tấm biển', 'cầu thang hay hai bậc rời'), ('Mang trả lại', 'một vòng mất n nhịp'),
              ('Căn bậc n', 'nhiều bậc, sai số lớn'), ('Không liên tục', 'chẳng có lưng chừng'), ('Hai ngăn kéo', 'chính xác hay đo được')],
        titles=['Ông Edmund đứng giữa hai chiếc cân, trên mỗi cân là cùng một chiếc hộp nhỏ. Mặt số bên trái chỉ 0,0000, bên phải chỉ 0,0001',
                'Trên là hai mũi tên gần như chồng lên nhau. Dưới là hai mũi tên ấy với độ cao lớn hơn: một chiếc chếch lên, một chiếc chếch xuống',
                'Cầu thang ba bậc. Mũi tên rơi từ bậc 3 xuống bậc 2, từ bậc 2 xuống bậc 1. Một mũi tên nét đứt dài đi từ dưới bậc 1 trở về bậc 3',
                'Mặt phẳng số phức có đường tròn bán kính 0,1 quanh số 0 và tám điểm trên đó',
                'Các cột ứng với cầu thang 2, 4, 8 và 16 bậc: trị riêng lệch 10 lũy thừa −8, −4, −2 và −1',
                'Chiếc quầy có hai ngăn kéo. Ngăn trên cho tấm biển chính xác, ngăn dưới cho tấm biển đo được',
                'Sáu bước: hai lần cân, hai tấm biển, mang trả lại, căn bậc n, không liên tục, hai ngăn kéo']),
}


def scales(lang, t, num):
    s = Sheet(700, 268)
    s.line(20, 244, 680, 244, DARK, 3)
    for x, word, value in ((150, t['first'], 0), (550, t['second'], .0001)):
        s.poly([(x - 100, 244), (x + 100, 244), (x + 84, 130), (x - 84, 130)], fill=SAND, stroke=DARK, width=2.5)
        s.rect(x - 110, 114, 220, 16, DARK, INK, 1.5, r=5)
        s.rect(x - 18, 84, 36, 30, ORANGE, INK, 2, r=3)
        s.text(x, 106, '?', size=20, bold=True)
        s.rect(x - 68, 156, 136, 52, '#fff', INK, 2.5, r=6)
        s.text(x, 192, num(value, 4), size=30, bold=True, colour=BLUE if value == 0 else ORANGE)
        s.text(x, 50, word, bold=True)
    s.add(person('edmund', 350, 242, 1.1, 1, 24))
    return s


def arrows(lang, t, num):
    s, x0, u = Sheet(700, 292), 60, 440
    for y, k, word in ((62, 1, t['true']), (196, 15, t['tall'])):
        s.text(x0, y - 32 if k == 1 else y - 76, word, at='start', bold=True)
        s.line(x0, y, x0 + u + 30, y, GREY, 1, dash='4 4')
        for v, colour in ((.01, ORANGE), (-.01, BLUE)):
            s.arrow(x0, y, x0 + u, y - v * k * u, colour, 3, head=12)
            if k > 1:
                s.text(x0 + u + 14, y - v * k * u + 6, '(1' + ('; ' if lang == 'vi' else ', ') + num(v, 2) + ')', colour, at='start', size=17, bold=True)
    return s


def returned(lang, t, num):
    s, x, y, w, h = Sheet(700, 292), 190, 246, 100, 44
    s.line(60, y, 640, y, DARK, 3)
    stair(s, x, y, 3, w, h, ['', '', ''], r=14)
    for j in range(3):
        s.text(x + (j + .5) * w, y - (j + 1) * h + 26, t['steps'][j], size=15)
    for j in (1, 2):
        a, b = x + (j + .5) * w, y - (j + 1) * h - 15
        bend(s, a - 8, b - 16, a - 66, b - 24, a - w + 6, b + h - 18, INK, 2.5)
    bend(s, x + 34, y - h - 30, x - 46, y - h - 34, x - 40, y - 4, INK, 2.5)
    s.path(f'M{x - 40} {y + 8}Q{x + 180} {y + 62} {x + 330} {y + 18}Q{x + 470} {y - 60} {x + 410} {y - 150}Q{x + 370} {y - 210} {x + 290} {y - 186}',
           stroke=ORANGE, width=3, extra='stroke-dasharray="8 6"')
    s.poly([(x + 272, y - 172), (x + 292, y - 196), (x + 296, y - 176)], fill=ORANGE)
    s.text(x + 330, 24, t['back'][0] + num(.0001, 4) + t['back'][1], ORANGE, size=17, bold=True)
    return s


def ring(lang, t, num):
    s, x0, y0, r = Sheet(700, 330), 350, 166, 118
    s.arrow(150, y0, 556, y0, GREY, 1.5, head=8)
    s.arrow(x0, 320, x0, 12, GREY, 1.5, head=8)
    s.text(564, y0 + 5, t['re'], GREY, at='start', size=15)
    s.text(x0 + 12, 22, t['im'], GREY, at='start', size=15)
    s.ring(x0, y0, r, colour=BLUE, width=1.5)
    for a, b in circle(8, r):
        s.line(x0, y0, x0 + a, y0 - b, PALE, 2)
    for a, b in circle(8, r):
        s.dot(x0 + a, y0 - b, ORANGE, 8)
    s.dot(x0, y0, BLUE, 6)
    s.text(x0 - 12, y0 + 22, '0', BLUE, size=17, bold=True)
    s.text(x0 + r + 12, y0 + 24, num(.1, 1), at='start', size=17, bold=True)
    s.text(x0 - r - 12, y0 + 24, num(-.1, 1), at='end', size=17, bold=True)
    return s


def chart(lang, t, num):
    s, x0, y0, v = Sheet(700, 320), 130, 262, 13.5
    for p in range(-16, 1, 2):
        y = y0 - (p + 16) * v
        s.line(x0, y, 640, y, '#e6e6e6', 1)
        if p % 4 == 0:
            s.text(x0 - 30, y + 6, '10', GREY, at='end', size=15) if p else s.text(x0 - 12, y + 6, '1', GREY, at='end', size=15)
            if p:
                s.text(x0 - 29, y - 1, f'−{-p}', GREY, at='start', size=14)
    s.line(x0, y0, 640, y0, INK, 2)
    for i, (n, p) in enumerate(MOVED.items()):
        x = x0 + 50 + 122 * i
        top = y0 - (log10(10 ** p) + 16) * v
        s.rect(x, top, 60, y0 - top, ORANGE if n == 16 else BLUE, INK, 1.5, opacity=.7)
        s.text(x + 30, y0 + 22, str(n), bold=True)
        if p > -4:
            s.text(x + 30, top - 8, num(10 ** p, -p), bold=True)
        else:
            s.text(x + 25, top - 8, '10', bold=True)
            s.text(x + 36, top - 15, f'−{-p}', at='start', size=14, bold=True)
    s.text(x0 - 12, 24, t['size'], GREY, size=15)
    s.text(385, y0 + 48, t['axis'], size=15)
    return s


def drawers(lang, t, num):
    s = Sheet(700, 268)
    s.rect(60, 14, 580, 20, DARK, INK, 1.5, r=4)
    s.rect(80, 34, 540, 220, SAND, DARK, 2.5)
    for y, head, lines, colour in ((48, t['exact'], t['up'], BLUE), (150, t['measured'], t['down'], ORANGE)):
        s.rect(100, y, 500, 90, '#fff', colour, 3, r=8)
        s.dot(350, y + 78, DARK, 7)
        s.text(200, y + 50, head, colour, size=22, bold=True)
        s.text(440, y + 34, lines[0], size=15)
        s.text(440, y + 60, lines[1], size=17, bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((scales, arrows, returned, ring, chart, drawers)):
        make(lang, t, num).save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 212)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
