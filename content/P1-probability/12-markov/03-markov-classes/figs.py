"""The pictures of tale 12.3, drawn from the rules in sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DOORS, SEEN

RING = ('tea', 'kite', 'orchard', 'ferry')
TEXT = {
    'en': dict(
        places=['tea house', 'kite loft', 'orchard', 'ferry'], garden='garden', days=['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], last='last week', this='this week', seen='seen', today='today',
        ways=['2 steps', '3 steps'], fields=['gate', 'stairs', 'pond', 'boat', 'cake'], kinds=['not closed', 'closed', 'closed, absorbing'],
        board=dict(gs='heads', gp='tails', sg='1, 2', ss='3, 4', sc='5, 6', bb='heads', bp='tails'),
        road=[('Is there a path of arrows?', 'start here'), ('It never comes', 'from the pond to the cake'), ('What is the period?', 'what divides all ways back'), ('Only on some days', 'the tin tiger'), ('Later, on any day', 'our tiger, from 2 nights on')],
        answers=['no', 'yes', '2', 'only 1'],
        titles=['A clock with four doors around the dial and a tin tiger in front of the door of the tea house', 'A grid of eleven days and four doors. The possible doors change like the fields of a chess board, and today the orchard is possible',
                'Left: from the tea house to the kite loft and back. Right: from the tea house to the kite loft, to the garden and back', 'A game board with the fields gate, stairs, pond, boat and cake, and arrows with the throws',
                'The same board in three frames: gate and stairs, pond and boat, cake', 'A tree with two questions. No path: it never comes. A path and period 2: only on some days. A path and period 1: later on any day']),
    'vi': dict(
        places=['quán trà', 'gác diều', 'vườn quả', 'bến phà'], garden='khu vườn', days=['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'], last='tuần trước', this='tuần này', seen='đã thấy', today='hôm nay',
        ways=['2 bước', '3 bước'], fields=['cổng', 'cầu thang', 'ao', 'thuyền', 'bánh'], kinds=['không đóng', 'đóng', 'đóng, hấp thụ'],
        board=dict(gs='ngửa', gp='sấp', sg='1, 2', ss='3, 4', sc='5, 6', bb='ngửa', bp='sấp'),
        road=[('Có đường mũi tên tới không?', 'bắt đầu từ đây'), ('Không bao giờ đến', 'từ ao tới cái bánh'), ('Chu kỳ là bao nhiêu?', 'ước chung lớn nhất của các đường về'), ('Chỉ đến vào một số ngày', 'con cọp thiếc'), ('Về sau, vào mọi ngày', 'con cọp, từ 2 đêm trở lên')],
        answers=['không', 'có', '2', '1'],
        titles=['Chiếc đồng hồ có bốn cửa quanh mặt số và một con cọp thiếc đứng trước cửa quán trà', 'Một lưới mười một ngày và bốn cửa. Các cửa có thể xen kẽ như ô bàn cờ, và hôm nay có thể là vườn quả',
                'Bên trái: từ quán trà sang gác diều rồi về. Bên phải: từ quán trà sang gác diều, qua khu vườn rồi về', 'Bàn cờ có các ô cổng, cầu thang, ao, thuyền, bánh, và các mũi tên ghi kết quả tung',
                'Vẫn bàn cờ ấy trong ba khung: cổng với cầu thang, ao với thuyền, cái bánh', 'Một cây với hai câu hỏi. Không có đường: không bao giờ đến. Có đường, chu kỳ 2: chỉ một số ngày. Có đường, chu kỳ 1: về sau ngày nào cũng được']),
}


def tiger(s, x, y, k=1.0, look=1):
    """The tiger of tin: a side view with stripes and wheels."""
    s.add(f'<g transform="translate({x} {y}) scale({k * look} {k})">')
    s.path('M-24 -16q-14 -4 -12 -18', stroke=ORANGE, width=5)
    s.rect(-26, -26, 48, 18, ORANGE, INK, 1.2, r=8)
    s.dot(26, -28, ORANGE, 11)
    s.poly([(18, -36), (20, -45), (26, -38)], ORANGE)
    s.poly([(27, -38), (33, -44), (34, -35)], ORANGE)
    for a in (-16, -7, 2, 11):
        s.line(a, -25, a - 3, -14, INK, 2.4)
    s.dot(29, -30, INK, 1.7)
    s.dot(36, -26, INK, 1.8)
    for a in (-16, 13):
        s.dot(a, -4, INK, 5)
        s.dot(a, -4, '#fff', 2)
    s.add('</g>')


def clock(t, num):
    s = Sheet(700, 390)
    s.rect(130, 8, 440, 374, SAND, INK, r=10)
    for y in range(40, 380, 34):
        s.line(132, y, 568, y, PALE, 1)
    cx, cy = 350, 196
    s.dot(cx, cy, '#fff', 72)
    s.ring(cx, cy, 72, colour=INK, width=3, dash='')
    for h in range(12):
        a = h * pi / 6
        s.line(cx + 60 * sin(a), cy - 60 * cos(a), cx + 67 * sin(a), cy - 67 * cos(a), INK, 3 if h % 3 == 0 else 1.5)
    s.line(cx, cy, cx + 40 * sin(8 * pi / 6), cy - 40 * cos(8 * pi / 6), INK, 5)
    s.line(cx, cy, cx, cy - 56, INK, 3)
    s.dot(cx, cy, INK, 5)
    spots = [(350, 62), (512, 196), (350, 332), (188, 196)]
    for x, y in spots:
        s.path(f'M{x - 27} {y + 30}V{y - 14}q27 -30 54 0V{y + 30}z', fill='#7a4a2b', stroke=INK, width=1.5)
        s.dot(x + 18, y + 8, '#c79a2b', 3)
    for i, (x, y, at) in enumerate([(430, 40, 'start'), (512, 158, 'middle'), (430, 360, 'start'), (188, 158, 'middle')]):
        s.text(x if i % 2 else x - 40, y, t['places'][i], at=at, bold=True)
    tiger(s, 340, 96, 1.0)
    return s


def grid(t, num):
    s = Sheet(700, 292)
    x0, w, h = 104, 53, 46
    for i, name in enumerate(t['places']):
        s.text(x0 - 10, 64 + h * i + 29, name, at='end', size=15)
    for n, (_, doors) in enumerate(DOORS):
        x = x0 + w * n
        s.text(x + w / 2, 50, t['days'][n % 7], bold=n == 10, size=15)
        for i, p in enumerate(RING):
            s.rect(x + 2, 64 + h * i, w - 4, h - 4, ORANGE if p in doors else SAND, opacity=.38 if p in doors else 1, r=4)
    s.text(x0 + 3.5 * w, 24, t['last'], bold=True)
    s.text(x0 + 9 * w, 24, t['this'], bold=True)
    s.line(x0 + 7 * w, 12, x0 + 7 * w, 250, INK, 1.5)
    at = [(x0 + w * (n + .5), 64 + h * RING.index(p) + h / 2 - 2) for n, p in enumerate(SEEN)]
    s.curve(at, INK, 2.5)
    for x, y in at:
        s.dot(x, y, INK, 5)
    s.text(x0 + 2.5 * w, 272, t['seen'], size=15)
    s.text(x0 + 11 * w, 272, t['today'], at='end', size=15, bold=True)
    s.rect(x0 + 10 * w, 62, w, 4 * h, 'none', INK, 2.2, r=5)
    return s


def tag(s, x, y, words, home=False, w=104):
    s.rect(x - w / 2, y - 19, w, 38, '#fbe3cd' if home else '#dfe9f5', INK, r=17)
    s.text(x, y + 5, words, bold=home)


def triangle(t, num):
    s = Sheet(700, 262)
    s.text(170, 28, t['ways'][0], bold=True)
    s.text(520, 28, t['ways'][1], bold=True)
    s.path('M88 100C130 62 210 62 246 96', stroke=BLUE, width=2.5)
    s.poly([(252, 102), (238, 98), (246, 89)], BLUE)
    s.path('M252 142C210 180 130 180 94 146', stroke=BLUE, width=2.5)
    s.poly([(88, 140), (102, 144), (94, 153)], BLUE)
    tag(s, 70, 121, t['places'][0])
    tag(s, 270, 121, t['places'][1])
    s.line(345, 14, 345, 246, PALE, 2)
    s.arrow(478, 76, 562, 76, BLUE)
    s.arrow(604, 100, 548, 190, BLUE)
    s.arrow(492, 190, 436, 100, ORANGE)
    tag(s, 422, 76, t['places'][0])
    tag(s, 618, 76, t['places'][1])
    tag(s, 520, 214, t['garden'], True)
    return s


AT = [(92, 210), (92, 74), (330, 210), (560, 210), (560, 74)]


def loop(s, x, y, colour, side):
    """A small arrow that leads back to its own field, at the left or right end."""
    s.path(f'M{x} {y - 11}c{side * 44} -26 {side * 44} 48 {side * 6} 24', stroke=colour, width=2.3)
    s.poly([(x, y + 9), (x + side * 13, y + 9), (x + side * 8, y + 19)], colour)


def fields(s, t, labels=True, colours=('#e6e6e6',) * 5):
    b = t['board']
    (gx, gy), (sx, sy), (px, py), (bx, by), (cx, cy) = AT
    s.arrow(gx - 14, gy - 24, sx - 14, sy + 24, INK, 2.2)
    s.arrow(sx + 14, sy + 24, gx + 14, gy - 24, INK, 2.2)
    s.arrow(gx + 58, gy, px - 58, py, INK, 2.2)
    s.arrow(sx + 58, sy, cx - 58, cy, INK, 2.2)
    s.arrow(px + 58, py - 9, bx - 58, by - 9, INK, 2.2)
    s.arrow(bx - 58, by + 9, px + 58, py + 9, INK, 2.2)
    loop(s, bx + 56, by, INK, 1)
    s.path(f'M{sx + 14} {sy - 22}c0 -38 36 -38 32 -8', stroke=INK, width=2.3)
    s.poly([(sx + 44, sy - 22), (sx + 40, sy - 33), (sx + 51, sy - 32)], INK)
    if labels:
        s.text(gx - 24, 147, b['gs'], at='end', size=15)
        s.text(gx + 26, 147, b['sg'], at='start', size=15)
        s.text((gx + px) / 2, gy - 10, b['gp'], size=15)
        s.text((sx + cx) / 2, sy - 10, b['sc'], size=15)
        s.text(sx + 60, sy - 34, b['ss'], at='start', size=15)
        s.text((px + bx) / 2, by + 30, b['bp'], size=15)
        s.text(bx + 76, by + 40, b['bb'], size=15)
    for i, (x, y) in enumerate(AT):
        s.rect(x - 56, y - 22, 112, 44, colours[i], INK, r=8)
        s.text(x, y + 6, t['fields'][i], bold=True)


def board(t, num):
    s = Sheet(700, 270)
    s.add('<g transform="translate(8 6)">')
    fields(s, t, colours=('#fff', SAND, '#cfe4ec', '#cfe4ec', '#fbe3cd'))
    s.add('</g>')
    x = 568
    s.poly([(x - 20, 38), (x + 20, 38), (x + 15, 54), (x - 15, 54)], '#fbe3cd', INK, 1.5)
    s.line(x, 38, x, 26, INK, 2)
    s.dot(x, 23, ORANGE, 4)
    return s


def classes(t, num):
    s = Sheet(700, 330)
    s.add('<g transform="translate(8 40)">')
    for x, y, w, h, colour in ((18, 8, 178, 250, GREY), (262, 172, 402, 86, BLUE), (490, 26, 148, 96, ORANGE)):
        s.rect(x, y, w, h, colour, colour, 2.5, r=14, opacity=.13)
    fields(s, t, False, ('#fff',) * 5)
    s.text(107, 278, t['kinds'][0], bold=True)
    s.text(450, 278, t['kinds'][1], bold=True)
    s.text(564, 16, t['kinds'][2], bold=True)
    s.add('</g>')
    return s


def road(t, num):
    """A tree: two questions and three answers."""
    s = Sheet(700, 322)
    boxes = [(290, 44, 262), (122, 160, 210), (460, 160, 262), (330, 276, 226), (577, 276, 226)]
    for (a, b), words in zip(((0, 1), (0, 2), (2, 3), (2, 4)), t['answers'], strict=True):
        (x1, y1, _), (x2, y2, _) = boxes[a], boxes[b]
        x0 = (x1 + x2) / 2
        s.arrow(x0, y1 + 34, x2, y2 - 36, INK, 2)
        left = x2 < x1
        s.text((x0 + x2) / 2 + (-22 if left else 22), (y1 + y2) / 2 + 1, words, at='end' if left else 'start', bold=True)
    for i, ((x, y, w), (title, line)) in enumerate(zip(boxes, t['road'], strict=True)):
        s.rect(x - w / 2, y - 34, w, 68, SAND if i in (0, 2) else '#dfe9f5', INK, r=9)
        s.text(x, y - 5, title, bold=True)
        s.text(x, y + 17, line, size=14)
    return s


PICTURES = (clock, grid, triangle, board, classes, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
