"""The seven pictures of A2 13.7: two halls, two rings of lamps and the six orders of three cards, all from sums.py."""
from math import cos, log10, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CARDS, MOTHS, ORDERS, RING8, RING16, astray, busy, level, one, walk

TEXT = {
    'en': dict(
        halls=('left hall', 'right hall'), share='share on the left', nights='nights', steady='two thirds', lamps='lamps', astray='share astray', beats='beats', after='after {} beats', shuffles=('no shuffle', 'one shuffle', 'two shuffles', 'three shuffles'),
        road=[('Two halls', 'moths fly each night'), ('The share astray', '0.7 of it stays each night'), ('The gap', 'how far from 1'),
              ('Two rings', 'double ring, fourfold wait'), ('A little rest', 'a swinging chain settles'), ('A pack of cards', 'the bottom card comes up')],
        titles=['Two rooms with arrows: 0.9 stays on the left, 0.1 flies right, 0.2 flies left, 0.8 stays on the right',
                'Bars for the nights 0 to 8 that sink from 1 to two thirds. The part above two thirds is orange',
                'A ring of 8 dots of nearly equal size and a ring of 16 dots that are large at the top and tiny at the bottom',
                'Two falling lines on a scale of tenths over the beats. The line for 8 lamps reaches one hundredth at beat 26, the line for 16 lamps at beat 107',
                'Two rings of 8 lamps. After 10 beats only the even lamps have moths, after 11 beats only the odd lamps',
                'Four small bar charts for the six orders of A, B and C. The bars come nearer to one sixth',
                'Six steps: two halls, the share astray, the gap, two rings, a little rest, a pack of cards']),
    'vi': dict(
        halls=('phòng trái', 'phòng phải'), share='tỉ lệ ở phòng trái', nights='đêm', steady='hai phần ba', lamps='đèn', astray='phần lạc chỗ', beats='nhịp', after='sau {} nhịp', shuffles=('chưa xáo', 'xáo một lần', 'xáo hai lần', 'xáo ba lần'),
        road=[('Hai phòng', 'bướm bay mỗi đêm'), ('Phần lạc chỗ', 'mỗi đêm còn lại 0,7'), ('Khe phổ', 'cách số 1 bao xa'),
              ('Hai vòng đèn', 'dài gấp 2, lâu gấp 4'), ('Nghỉ một chút', 'xích luân phiên lắng lại'), ('Cỗ bài', 'lá dưới cùng lên đến nơi')],
        titles=['Hai phòng với các mũi tên: 0,9 ở lại bên trái, 0,1 bay sang phải, 0,2 bay sang trái, 0,8 ở lại bên phải',
                'Các cột cho đêm 0 đến đêm 8, thấp dần từ 1 xuống hai phần ba. Phần phía trên mức hai phần ba có màu cam',
                'Một vòng 8 chấm gần như to bằng nhau và một vòng 16 chấm, to ở trên và rất nhỏ ở dưới',
                'Hai đường đi xuống theo số nhịp, trên thang đo theo phần mười. Đường của 8 đèn tới một phần trăm ở nhịp 26, đường của 16 đèn ở nhịp 107',
                'Hai vòng 8 ngọn đèn. Sau 10 nhịp chỉ các đèn số chẵn có bướm, sau 11 nhịp chỉ các đèn số lẻ có bướm',
                'Bốn biểu đồ cột nhỏ cho sáu thứ tự của A, B và C. Các cột tiến dần đến một phần sáu',
                'Sáu bước: hai phòng, phần lạc chỗ, khe phổ, hai vòng đèn, nghỉ một chút, cỗ bài']),
}


def moth(s, x, y, k, colour):
    for way in (-1, 1):
        s.path(f'M{x} {y - 2} q{way * 4 * k} {-10 * k} {way * 12 * k} {-9 * k} q{way * k} {8 * k} {-way * 5 * k} {10 * k} q{way * 3 * k} {7 * k} {-way * 2 * k} {8 * k} q{-way * 4 * k} {-2 * k} {-way * 5 * k} {-9 * k} z', fill=colour, opacity=.75)
        s.line(x, y - 5 * k, x + way * 4 * k, y - 12 * k, INK, 1)
    s.line(x, y - 5 * k, x, y + 6 * k, INK, 2.5 * k)


def halls(t, num):
    s = Sheet(700, 245)
    for x, name, many in ((130, t['halls'][0], 10), (430, t['halls'][1], 5)):
        s.rect(x, 90, 140, 110, SAND, GREY, r=8)
        s.text(x + 70, 226, name, size=16, bold=True)
        for i in range(many):
            moth(s, x + 21 + 24.5 * (i % 5), 124 + 46 * (i // 5) + 8 * (i % 2), .85, GREY)
    for y, x1, x2, v, up in ((118, 282, 418, .1, -12), (172, 418, 282, .2, 24)):
        s.arrow(x1, y, x2, y, ORANGE, 3)
        s.text(350, y + up, num(v), size=18, bold=True)
    for x, v in ((200, .9), (500, .8)):
        s.path(f'M{x - 30} 84 C{x - 60} 24 {x + 60} 24 {x + 32} 74', stroke=BLUE, width=3)
        s.arrow(x + 35, 69, x + 28, 85, BLUE, 3)
        s.text(x, 28, num(v), size=18, bold=True)
    return s


def nights(t, num):
    s, x0, y0, u, v = Sheet(700, 350), 80, 280, 56, 220
    for y in (0, .2, .4, .6, .8, 1):
        s.line(x0, y0 - y * v, x0 + 9 * u, y0 - y * v, PALE if y else GREY, 1)
        s.text(x0 - 12, y0 - y * v + 5, num(y), GREY, 'end', 14)
    low = 2 / 3
    for k, w in enumerate(MOTHS[:9]):
        x, a = x0 + k * u + 9, float(w[0])
        s.rect(x, y0 - low * v, u - 18, low * v, BLUE, opacity=.5)
        s.rect(x, y0 - a * v, u - 18, (a - low) * v, ORANGE)
        s.text(x + u / 2 - 9, y0 - a * v - 8, num(a, None if k < 3 else 3), size=14)
        s.text(x + u / 2 - 9, y0 + 20, num(k), GREY, size=14)
    s.line(x0, y0 - low * v, x0 + 9 * u, y0 - low * v, INK, 1.5, '6 5')
    s.text(x0 + 9 * u + 8, y0 - low * v + 5, t['steady'], at='start', size=14)
    s.text(24, 26, t['share'], at='start', size=15)
    s.text(x0 + 4.5 * u, y0 + 48, t['nights'], size=15)
    return s


def ring(s, x, y, r, v, k, numbers=None):
    n = len(v)
    s.ring(x, y, r, r, GREY, 1, '4 4')
    for j, p in enumerate(v):
        a = 2 * pi * j / n - pi / 2
        cx, cy = x + r * cos(a), y + r * sin(a)
        s.dot(cx, cy, '#fff', 5)
        s.ring(cx, cy, 5, 5, GREY, 1, '')
        if p:
            s.dot(cx, cy, ORANGE, k * sqrt(float(p)))
        if numbers:
            s.text(x + (r + 37) * cos(a), y + (r + 37) * sin(a) + 5, str(j), GREY, size=15)


def rings(t, num):
    s = Sheet(700, 350)
    for x, r, v in ((175, 84, RING8[10]), (495, 120, RING16[10])):
        ring(s, x, 160, r, v, 46)
        s.text(x, 166, f"{len(v)} {t['lamps']}", size=17, bold=True)
    s.text(350, 334, t['after'].format(10), size=16)
    return s


def race(t, num):
    s, x0, y0, u, v = Sheet(700, 376), 90, 306, 4.5, 110

    def at(k, p):
        return x0 + k * u, y0 - (log10(float(p)) + 2.3) * v

    for p in (1, .1, .01):
        s.line(x0, at(0, p)[1], x0 + 121 * u, at(0, p)[1], PALE, 1)
        s.text(x0 - 12, at(0, p)[1] + 5, num(p), GREY, 'end', 14)
    s.line(x0, at(0, .01)[1], x0 + 121 * u, at(0, .01)[1], INK, 1.5, '6 5')
    s.line(x0, y0, x0 + 121 * u, y0, GREY, 1.5)
    for k in range(0, 121, 20):
        s.text(x0 + k * u, y0 + 22, num(k), GREY, size=14)
    for path, n, colour, hit in ((RING8, 8, ORANGE, 26), (RING16, 16, BLUE, 107)):
        s.curve([at(k, astray(w, level(n))) for k, w in enumerate(path) if astray(w, level(n)) > .0055], colour, 3)
        s.line(*at(hit, .01), at(hit, .01)[0], y0, colour, 1.5, '4 4')
        s.dot(*at(hit, .01), colour, 6)
        s.text(at(hit, .01)[0] + 12, at(hit, .01)[1] - 12, num(hit), colour, 'start', 16, True)
    s.text(at(16, .1)[0], at(0, .085)[1], f"8 {t['lamps']}", ORANGE, 'start', 16, True)
    s.text(at(62, .1)[0], at(0, .085)[1], f"16 {t['lamps']}", BLUE, 'start', 16, True)
    s.text(24, 26, t['astray'], at='start', size=15)
    s.text(x0 + 60 * u, y0 + 50, t['beats'], size=15)
    return s


def swing(t, num):
    s, path = Sheet(700, 320), walk(busy, one(8), 11)
    for x, k in ((190, 10), (510, 11)):
        ring(s, x, 156, 92, path[k], 40, True)
        s.text(x, 162, t['after'].format(k), size=16, bold=True)
    return s


def cards(t, num):
    s, y0, v, w = Sheet(700, 250), 170, 130, 22
    for k in range(4):
        x0 = 44 + 166 * k
        s.line(x0, y0, x0 + 6 * w + 4, y0, GREY, 1)
        for j, p in enumerate(CARDS[k]):
            x = x0 + 4 + j * w
            s.rect(x, y0 - float(p) * v, w - 5, float(p) * v, BLUE, opacity=.85)
            for i, c in enumerate(ORDERS[j]):
                s.text(x + (w - 5) / 2, y0 + 18 + 15 * i, c, size=14)
        s.line(x0, y0 - v / 6, x0 + 6 * w + 4, y0 - v / 6, ORANGE, 2, '6 4')
        s.text(x0 + 3 * w, 240, t['shuffles'][k], size=15, bold=True)
    for p, word in ((0, '0'), (1 / 6, '1/6'), (1, '1')):
        s.text(34, y0 - p * v + 5, word, GREY, 'end', 14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (halls, nights, rings, race, swing, cards, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
