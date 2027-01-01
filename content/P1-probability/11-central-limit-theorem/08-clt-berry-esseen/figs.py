"""Pictures of the tale "How Good Is the Hill?"."""
from math import exp, pi, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import COIN, DIE, PROMISE, THIRTY, WAITING, WHEEL, below, gap, law, shape, waiting_curve, waiting_gap

TEXT = {
    'en': dict(about='about', sign=('30 IS', 'ENOUGH'), laws=['coin', 'die', 'market wheel', 'the well'], gap='largest gap', n='n', jump='jump 0.080', half='0.040', heads='heads among 100 coins', promise='promise', true='true gap', minutes='minutes for 30 people', bell='bell: 42.7',
               hill='hill', exact='exact law', left='left tail', right='right tail', long=('30 IS ENOUGH, FOR A COIN, IF A GAP OF 0.09', 'DOES NOT DISTURB YOU, AND NOT AT THE EDGE.'),
               road=[('The word "about"', 'gets a number'), ('One over the root', 'four times, one half'), ('Half a jump', 'no curve does better'), ('Berry and Esseen', 'a promise for all'), ('The bell', 'one in 59'), ('The list', 'thirty is not in it')],
               titles=['The market master with his slate, and a man with a cart of signs', 'Four falling curves of the largest gap for n up to 400', 'Steps of the stair near 50 heads and the curve that crosses the middle step',
                       'For four laws the long bar of the promise and inside it the shorter bar of the true gap', 'The law of thirty waiting times, the hill, and the two tails enlarged', 'A very long sign on the wall of the bakery with buns on it', 'The road of this tale']),
    'vi': dict(about='khoảng', sign=('30 LÀ', 'ĐỦ'), laws=['đồng xu', 'xúc xắc', 'vòng quay', 'cái giếng'], gap='độ chênh lớn nhất', n='n', jump='nhảy 0,080', half='0,040', heads='số mặt ngửa trong 100 đồng xu', promise='lời hứa', true='độ chênh thật', minutes='số phút cho 30 người', bell='chuông: 42,7',
               hill='ngọn đồi', exact='phân phối đúng', left='đuôi trái', right='đuôi phải', long=('30 LÀ ĐỦ, VỚI ĐỒNG XU, NẾU ĐỘ CHÊNH 0,09', 'KHÔNG LÀM BẠN KHÓ CHỊU, VÀ ĐỪNG DÙNG Ở NGOÀI RÌA.'),
               road=[('Chữ "khoảng"', 'được gắn con số'), ('Một chia căn n', 'gấp bốn, còn một nửa'), ('Nửa bậc', 'không thể tốt hơn'), ('Berry và Esseen', 'lời hứa cho tất cả'), ('Chiếc chuông', 'một trong 59'), ('Danh sách', 'không có ba mươi')],
               titles=['Ông quản chợ với bảng giá, và một người đẩy xe chở biển', 'Bốn đường độ chênh lớn nhất giảm dần khi n tăng đến 400', 'Các bậc cầu thang gần 50 mặt ngửa và đường cong cắt giữa bậc',
                       'Với bốn phân phối, cột dài của lời hứa và cột ngắn hơn của độ chênh thật', 'Phân phối của ba mươi lần đợi, ngọn đồi, và hai đuôi phóng to', 'Tấm biển rất dài trên tường lò bánh, bên trên xếp bánh', 'Con đường của câu chuyện này']),
}


def curve(x, mean=0.0, spread=1.0):
    return exp(-((x - mean) / spread) ** 2 / 2) / sqrt(2 * pi) / spread


def master(x, y, s=1.0, look=1):
    """The market master, with the chalk behind his ear."""
    man = kit.person(('edmund', dict(coat='#6d5a43', hair='#4a4038', h=134)), x, y, s, look)
    chalk = f'<g transform="translate({x} {y}) scale({s * look} {s})"><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#8a8a8a" stroke-width="5" stroke-linecap="round"/><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>'
    return man + chalk


def seller(x, y, look=1):
    return kit.person(('dealer', dict(coat='#4d7c5a', h=126)), x, y, 1, look)


def slate(t, num):
    s = Sheet(700, 310)
    s.line(20, 286, 680, 286, '#cbbf9f', 5)
    s.rect(40, 34, 262, 170, '#3d4a45', '#8f6d3f', 6, r=4)
    for k in range(9):
        x, y = 88 + 83 * (k % 3), 76 + 48 * (k // 3)
        s.text(x, y, t['about'], '#ffffff', size=17)
        s.add(f'<ellipse cx="{x}" cy="{y - 5}" rx="37" ry="17" fill="none" stroke="#f0b26b" stroke-width="2"/>')
    s.line(80, 204, 66, 286, '#8f6d3f', 6)
    s.line(262, 204, 276, 286, '#8f6d3f', 6)
    s.add(master(352, 286, 1), seller(440, 286, -1))
    s.path('M490 206H650V250H490Z', fill='#c9a26b', stroke=INK, width=2.5)
    s.line(490, 216, 456, 226, INK, 4)
    for x in (524, 616):
        s.add(f'<circle cx="{x}" cy="262" r="21" fill="#fffdf7" stroke="{INK}" stroke-width="4"/>')
        s.dot(x, 262, INK, 3)
    s.rect(500, 62, 140, 92, '#fffdf4', INK, 2.5, r=4)
    s.line(570, 154, 570, 206, '#8f6d3f', 7)
    for k, words in enumerate(t['sign']):
        s.text(570, 100 + 32 * k, words, bold=True, size=25)
    return s


def falling(t, num):
    s = Sheet(700, 350)
    X, Y = (lambda n: 80 + n * 1.22), (lambda g: 290 - g * 1260)
    for g in (0, .05, .1, .15, .2):
        s.line(X(0), Y(g), X(400), Y(g), INK if g == 0 else PALE, 2 if g == 0 else 1)
        s.text(X(0) - 10, Y(g) + 5, num(g), at='end', size=15)
    ns = (4, 6, 9, 12, 16, 25, 36, 49, 64, 81, 100, 144, 196, 256, 324, 400)
    for k, (f, colour) in enumerate(((lambda n: gap(COIN, n), BLUE), (lambda n: gap(DIE, n), '#6b8f3a'), (lambda n: gap(WHEEL, n), ORANGE), (waiting_gap, INK))):
        pts = [(X(n), Y(f(n if k or n % 2 == 0 else n + 1))) for n in ns]
        dash = ' stroke-dasharray="8 5"' if k == 1 else ''
        s.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke=colour, width=2.5, extra=dash)
        for n in (4, 100, 400):
            s.dot(X(n), Y(f(n)), colour, 4)
        s.path(f'M470 {60 + 26 * k}H500', stroke=colour, width=4, extra=dash)
        s.text(510, 65 + 26 * k, t['laws'][k], at='start')
    for n in (4, 25, 100, 200, 300, 400):
        s.line(X(n), Y(0), X(n), Y(0) + 6, INK, 1.5)
        s.text(X(n), Y(0) + 23, n, size=15)
    s.text(X(424), Y(0) + 23, t['n'], italic=True)
    s.text(X(0) - 50, 22, t['gap'], at='start', size=15)
    return s


def step(t, num):
    s = Sheet(700, 370)
    X, Y = (lambda k: 60 + (k - 48) * 122), (lambda h: 304 - (h - .3) * 700)
    rows, height, last = law(COIN, 100), 0.0, None
    for g in (.3, .4, .5, .6, .7):
        s.line(X(48), Y(g), X(52.7), Y(g), PALE, 1)
        s.text(X(48) - 10, Y(g) + 5, num(g), at='end', size=15)
    for k, p in enumerate(rows):
        before, height = height, height + p
        if 48 <= k <= 52:
            s.line(X(k), Y(before), X(k), Y(height), BLUE, 2, '3 4')
            s.line(X(k), Y(height), X(k + 1) if k < 52 else X(52.7), Y(height), BLUE, 3.5)
            s.text(X(k), 334, k, size=15, bold=k == 50)
        if k == 50:
            last = before, height
    s.line(X(48), 312, X(52.7), 312, INK, 1.5)
    s.curve([(X(48 + i / 10), Y(below((i / 10 - 2) / 5))) for i in range(48)], ORANGE, 3)
    low, high = last
    s.line(X(50) - 12, Y(low), X(50) - 12, Y(high), INK, 2)
    for y in (low, high):
        s.line(X(50) - 17, Y(y), X(50) - 7, Y(y), INK, 2)
    s.text(X(50) - 24, Y(high) + 2, t['jump'], at='end', bold=True)
    s.line(X(50) + 12, Y(low), X(50) + 12, Y(.5), INK, 2)
    for y in (low, .5):
        s.line(X(50) + 7, Y(y), X(50) + 17, Y(y), INK, 2)
    s.text(X(50) + 24, Y((low + .5) / 2) + 6, t['half'], at='start', bold=True)
    s.dot(X(50), Y(.5), ORANGE, 6)
    s.text(X(50.4), 360, t['heads'], size=15)
    return s


def promises(t, num):
    s = Sheet(700, 290)
    laws = [(1, gap(COIN, 100)), (shape(DIE)[2], gap(DIE, 100)), (shape(WHEEL)[2], gap(WHEEL, 100)), (WAITING, waiting_gap(100))]
    for k, (r, g) in enumerate(laws):
        y, promise = 58 + 52 * k, PROMISE * r / 10
        s.text(150, y + 21, t['laws'][k], at='end', bold=True)
        s.rect(164, y, promise * 3900, 32, BLUE, BLUE, 1.5, r=2, opacity=.25)
        s.rect(164, y + 6, g * 3900, 20, ORANGE, r=2)
        s.text(164 + promise * 3900 + 8, y + 22, num(promise, 3), at='start', size=15)
    s.rect(164, 20, 26, 16, BLUE, BLUE, 1.5, opacity=.25)
    s.text(198, 34, t['promise'], at='start')
    s.rect(330, 20, 26, 16, ORANGE)
    s.text(364, 34, t['true'], at='start')
    s.line(164, 50, 164, 254, INK, 2)
    for g in (0, .05, .1):
        s.text(164 + g * 3900, 276, num(g), size=15)
        s.line(164 + g * 3900, 254, 164 + g * 3900, 260, INK, 1.5)
    s.line(164, 254, 640, 254, INK, 1.5)
    return s


def bell(t, num):
    s = Sheet(700, 440)
    m, d, cut = THIRTY, sqrt(THIRTY), 2.326 * sqrt(THIRTY)
    X, Y = (lambda x: 60 + (x - 8) * 12.4), (lambda p: 220 - p * 2350)
    s.line(X(8), 220, X(54), 220, INK, 2)
    exact = [(X(8 + i / 4), Y(waiting_curve(8 + i / 4))) for i in range(185)]
    hill = [(X(8 + i / 4), Y(curve(8 + i / 4, m, d))) for i in range(185)]
    s.curve(exact, BLUE, 3)
    s.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in hill), stroke=ORANGE, width=2.5, extra='stroke-dasharray="7 5"')
    for x in (10, 20, 30, 40, 50):
        s.line(X(x), 220, X(x), 226, INK, 1.5)
        s.text(X(x), 243, x, size=15)
    s.text(X(54), 262, t['minutes'], at='end', size=15)
    s.line(X(m + cut), 220, X(m + cut), 128, INK, 2)
    s.path(f'M{X(m + cut) - 12} 128q2 -26 12 -26q10 0 12 26z', fill='#f6dc8c', stroke=INK, width=2)
    s.text(X(m + cut) + 18, 122, t['bell'], at='start', bold=True)
    s.line(60, 34, 90, 34, BLUE, 4)
    s.text(100, 39, t['exact'], BLUE, at='start', bold=True)
    s.path('M60 60H90', stroke=ORANGE, width=3, extra='stroke-dasharray="7 5"')
    s.text(100, 65, t['hill'], ORANGE, at='start', bold=True)
    for x0, a, b, words in ((60, 9, m - cut, t['left']), (400, m + cut, m + cut + 8.3, t['right'])):
        u, v = (lambda x, x0=x0, a=a, b=b: x0 + (x - a) / (b - a) * 240), (lambda p: 400 - p * 14_000)
        s.rect(x0, 282, 240, 118, '#fff', GREY, 1.5)
        xs = [a + (b - a) * i / 40 for i in range(41)]
        s.poly([(u(a), 400)] + [(u(x), v(waiting_curve(x))) for x in xs] + [(u(b), 400)], BLUE, opacity=.3)
        s.curve([(u(x), v(waiting_curve(x))) for x in xs], BLUE, 3)
        s.path('M' + 'L'.join(f'{u(x):.1f} {v(curve(x, m, d)):.1f}' for x in xs), stroke=ORANGE, width=2.5, extra='stroke-dasharray="7 5"')
        s.text(x0 + 120, 302, words, bold=True)
        s.text(u(b) if b < m else u(a), 420, num(b if b < m else a, 1), size=15)
    return s


def shelf(t, num):
    s = Sheet(700, 270)
    s.line(20, 250, 680, 250, '#cbbf9f', 5)
    s.rect(95, 96, 510, 62, '#fffdf4', INK, 2.5, r=4)
    for k, words in enumerate(t['long']):
        s.text(350, 121 + 24 * k, words, bold=True, size=16)
    for x in (130, 570):
        s.path(f'M{x} 158v22l-14 0', stroke='#8f6d3f', width=5)
    for k in range(11):
        s.add(f'<ellipse cx="{124 + 45 * k}" cy="84" rx="18" ry="12" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/><path d="M{112 + 45 * k} 80q12 -8 24 0" fill="none" stroke="#f6dc8c" stroke-width="2.5"/>')
    s.add(seller(52, 250), kit.person('alice', 648, 250, 1, -1), kit.cat(350, 250, .9))
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (slate, falling, step, promises, bell, shelf, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
