"""Pictures of the tale "The Order for the Great Fair"."""
from math import comb, exp, pi, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import GUESTS, clerks, order

TEXT = {
    'en': dict(cups='Cups', buns='Honey buns', number='Number:', wrong='cut at 60', right='cut at 59.5', asks='guests who want tea', true='true mean', ours='our mean', arm='0.29', one='true mean 1', clerk='clerk', guests='guests: 150', us='our mean: 1500', both='together: 1507.5',
               asked='guests asked', oliver='24 247', order='order', queue='queue: 400 answers', gate='gate: 100 answers', mean='buns for one guest', baker='BUNS',
               road=[('Half a cup', 'cut at 59.5'), ('A hundred guests', 'mean 2.4'), ('Standard error', '0.15'), ('Fifty nets', '95% for the method'), ('A long side', 'our mean is wrong'), ('26 480 buns', 'ask at the gate')],
               titles=['The market master between two order forms, with Alice and Oliver', 'Boxes from 56 to 68 cups with the hill, cut at 60 and at 59.5', 'A hill around the true mean and an interval of the same half length around our mean',
                       'Fifty intervals around the true mean 1, three of them miss it', 'A flat right-angled triangle with the sides 1500, 150 and 1507.5', 'The order falls from 26 480 towards 24 247 when more guests are asked', 'Two intervals on one axis: around 2.4 and around 4.1', 'The road of this tale']),
    'vi': dict(cups='Cốc', buns='Bánh mật ong', number='Số lượng:', wrong='cắt ở 60', right='cắt ở 59,5', asks='số khách muốn uống trà', true='trung bình thật', ours='trung bình của ta', arm='0,29', one='trung bình thật 1', clerk='thư ký', guests='khách: 150', us='trung bình của ta: 1500', both='gộp lại: 1507,5',
               asked='số khách được hỏi', oliver='24 247', order='đơn hàng', queue='chỗ xếp hàng: 400 câu trả lời', gate='cổng chợ: 100 câu trả lời', mean='số bánh của một khách', baker='BÁNH',
               road=[('Nửa chiếc cốc', 'cắt ở 59,5'), ('Một trăm khách', 'trung bình 2,4'), ('Sai số chuẩn', '0,15'), ('Năm mươi tấm lưới', '95% là của phương pháp'), ('Một cạnh dài', 'trung bình của ta sai'), ('26 480 chiếc bánh', 'đừng hỏi chỗ xếp hàng')],
               titles=['Ông quản chợ giữa hai tờ đơn, cùng Alice và Oliver', 'Các cột từ 56 đến 68 cốc với ngọn đồi, cắt ở 60 và ở 59,5', 'Ngọn đồi quanh trung bình thật và khoảng có cùng nửa độ dài quanh trung bình của ta',
                       'Năm mươi khoảng quanh trung bình thật 1, ba khoảng trượt', 'Tam giác vuông dẹt với các cạnh 1500, 150 và 1507,5', 'Đơn hàng giảm từ 26 480 về phía 24 247 khi hỏi nhiều khách hơn', 'Hai khoảng trên một trục: quanh 2,4 và quanh 4,1', 'Con đường của câu chuyện này']),
}


def curve(x, mean=0.0, spread=1.0):
    return exp(-((x - mean) / spread) ** 2 / 2) / sqrt(2 * pi) / spread


def master(x, y, s=1.0, look=1):
    """The market master, with the chalk behind his ear."""
    man = kit.person(('edmund', dict(coat='#6d5a43', hair='#4a4038', h=134)), x, y, s, look)
    chalk = f'<g transform="translate({x} {y}) scale({s * look} {s})"><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#8a8a8a" stroke-width="5" stroke-linecap="round"/><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>'
    return man + chalk


def forms(t, num):
    s = Sheet(700, 290)
    s.rect(126, 20, 478, 222, '#efe6d2', '#cbbf9f', 2)
    s.line(30, 262, 670, 262, '#cbbf9f', 5)
    for x, words in ((150, t['cups']), (430, t['buns'])):
        s.rect(x, 40, 150, 170, '#fffdf4', INK, 2, r=3)
        s.text(x + 75, 76, words, bold=True, size=18)
        for k in range(3):
            s.line(x + 18, 94 + 16 * k, x + 132 - 20 * k, 94 + 16 * k, PALE, 3)
        s.text(x + 16, 176, t['number'], at='start', size=15)
        s.rect(x + 100, 160, 30, 22, '#fff', ORANGE, 2.5)
        s.dot(x + 75, 48, ORANGE, 5)
    s.add(master(365, 262, 1), kit.person('alice', 84, 262, 1), kit.person('oliver', 634, 262, 1, -1))
    return s


def cup(t, num):
    s = Sheet(700, 350)
    X, Y = (lambda x: 60 + (x - 55.5) * 47), (lambda p: 286 - p * 5600)
    s.line(X(55.5), 286, X(68.5), 286, INK, 2)
    for k in range(56, 69):
        p = comb(100, k) / 2 ** 100
        s.rect(X(k - .5), Y(p), 47, 286 - Y(p), ORANGE if k >= 60 else BLUE, '#fff', 1.5, opacity=.75 if k >= 60 else .3)
        s.text(X(k), 306, k, size=15)
    s.curve([(X(55.5 + i / 8), Y(curve(55.5 + i / 8, 50, 5))) for i in range(105)], INK, 2.5)
    s.line(X(59.5), 286, X(59.5), 96, INK, 2.5)
    s.text(X(59.5) - 8, 86, t['right'], at='start', bold=True)
    s.line(X(60), 286, X(60), 150, GREY, 2, '6 5')
    s.text(X(60) + 10, 146, t['wrong'], GREY, at='start', bold=True)
    s.text(X(62), 334, t['asks'], size=15)
    return s


def arms(t, num):
    s = Sheet(700, 370)
    X = lambda b: 330 + b * 330
    s.line(60, 190, 640, 190, INK, 2)
    pts = [(X(i / 100), 190 - curve(i / 100, 0, .15) * 52) for i in range(-60, 61)]
    s.poly([(X(-.29), 190)] + [q for q, i in zip(pts, range(-60, 61), strict=True) if abs(i) <= 29] + [(X(.29), 190)], BLUE, opacity=.25)
    s.curve(pts, BLUE, 2.5)
    s.line(X(0), 34, X(0), 310, BLUE, 2, '7 5')
    s.text(X(0) + 10, 28, t['true'], BLUE, at='start', bold=True)
    for side in (-1, 1):
        s.arrow(X(.145 * side), 212, X(.29 * side), 212, INK, 1.8, head=8)
        s.arrow(X(.145 * side), 212, X(0), 212, INK, 1.8, head=8)
        s.text(X(.145 * side), 234, t['arm'], size=15)
    m = .17
    s.line(X(m - .29), 296, X(m + .29), 296, ORANGE, 7)
    for b in (m - .29, m + .29):
        s.line(X(b), 284, X(b), 308, ORANGE, 4)
    s.dot(X(m), 296, ORANGE, 8)
    s.text(X(m) + 10, 278, t['ours'], ORANGE, at='start', bold=True)
    for b in (-.145, .145):
        s.text(X(m + b), 326, t['arm'], ORANGE, size=15)
    return s


def fence(t, num):
    s = Sheet(700, 390)
    X, Y = (lambda k: 54 + k * 12.3), (lambda v: 340 - v * 168)
    s.line(X(0), Y(1), X(51), Y(1), INK, 2)
    s.line(X(36), 23, X(38.5), 23, INK, 2.5)
    s.text(X(39), 28, t['one'], at='start', bold=True)
    for v in (0, .5, 1, 1.5):
        s.line(X(0) - 5, Y(v), X(0), Y(v), INK, 1.5)
        s.text(X(0) - 10, Y(v) + 5, num(v), at='end', size=15)
    s.line(X(0), Y(0), X(0), Y(1.75), INK, 1.5)
    for k, (a, b) in enumerate(clerks(), 1):
        miss = not a <= 1 <= b
        colour = ORANGE if miss else BLUE
        s.line(X(k), Y(a), X(k), Y(b), colour, 5 if miss else 3)
        s.dot(X(k), Y((a + b) / 2), colour, 4)
        if miss:
            s.text(X(k), Y(a) + 20, k, ORANGE, bold=True)
    for k in (1, 10, 20, 30, 40, 50):
        s.text(X(k), Y(0) + 20, k, size=15)
    s.text(X(25.5), Y(0) + 42, t['clerk'], size=15)
    return s


def triangle(t, num):
    s = Sheet(700, 210)
    x, y, k = 60, 140, .375
    s.poly([(x, y), (x + 1500 * k, y), (x + 1500 * k, y - 150 * k)], BLUE, INK, 2, .2)
    s.line(x, y, x + 1500 * k, y, ORANGE, 5)
    s.line(x + 1500 * k, y, x + 1500 * k, y - 150 * k, BLUE, 5)
    s.path(f'M{x + 1500 * k - 13} {y - 3}v-10h10', stroke=INK, width=1.5)
    s.text(x + 750 * k, y + 28, t['us'], ORANGE, bold=True)
    s.text(x + 1500 * k + 6, y - 150 * k - 16, t['guests'], BLUE, at='end', bold=True)
    s.text(x + 620 * k, y - 62 * k - 22, t['both'], bold=True)
    return s


def asked(t, num):
    s = Sheet(700, 350)
    X, Y = (lambda n: 100 + n * .21), (lambda b: 290 - (b - 24_000) * .092)
    names = {b: f'{b // 1000} {b % 1000:03d}' for b in (24_000, 25_000, 26_000)}
    for b, words in names.items():
        s.line(X(0), Y(b), X(2600), Y(b), INK if b == 24_000 else PALE, 2 if b == 24_000 else 1)
        s.text(X(0) - 10, Y(b) + 5, words, at='end', size=15)
    s.line(X(0), Y(24_247), X(2600), Y(24_247), GREY, 2, '7 5')
    s.text(X(2600), Y(24_247) + 17, t['oliver'], GREY, at='end', bold=True, size=15)
    s.curve([(X(n), Y(order(n))) for n in range(90, 2601, 10)], BLUE, 2.5)
    for n in (100, 400, 900, 2500):
        s.dot(X(n), Y(order(n)), ORANGE, 6)
        s.line(X(n), Y(24_000), X(n), Y(24_000) + 6, INK, 1.5)
        s.text(X(n), Y(24_000) + 23, n, size=15)
        b = -(-round(order(n)) // 10) * 10
        s.text(X(n) + 10, Y(order(n)) - 10, f'{b // 1000} {b % 1000:03d}', at='start', bold=True, size=15)
    s.text(X(1500), Y(24_000) + 48, t['asked'], size=15)
    s.text(X(0) - 60, 28, t['order'], at='start', size=15)
    assert GUESTS == 10_000
    return s


def queue(t, num):
    s = Sheet(700, 330)
    X = lambda b: 70 + (b - 2) * 224
    s.line(X(2), 270, X(4.6), 270, INK, 2)
    for b in (2, 2.5, 3, 3.5, 4, 4.5):
        s.line(X(b), 270, X(b), 276, INK, 1.5)
        s.text(X(b), 294, num(b), size=15)
    s.text(X(3.3), 318, t['mean'], size=15)
    for m, arm, y, colour, words in ((2.4, .29, 244, BLUE, t['gate']), (4.1, .12, 244, ORANGE, t['queue'])):
        s.line(X(m - arm), y, X(m + arm), y, colour, 7)
        for b in (m - arm, m + arm):
            s.line(X(b), y - 11, X(b), y + 11, colour, 4)
        s.dot(X(m), y, INK, 6)
        s.text(X(m), y - 24, words, colour, bold=True)
    s.line(40, 186, 660, 186, '#cbbf9f', 5)
    s.rect(590, 92, 76, 92, '#c9a26b', INK, 2, r=3)
    s.rect(582, 70, 92, 26, '#fffdf4', INK, 2, r=3)
    s.text(628, 89, t['baker'], bold=True, size=15)
    s.rect(606, 116, 44, 30, '#fffdf4', INK, 1.5)
    for k in range(3):
        s.add(f'<ellipse cx="{616 + 12 * k}" cy="140" rx="6" ry="5" fill="{ORANGE}" stroke="{INK}"/>')
    coats = ('#2f6b5e', '#7a4a72', '#55753a', '#7a3b2e', '#26365e')
    s.add(*(kit.person(('edmund', dict(coat=c, h=112 + 9 * (k % 3))), 332 + 48 * k, 184, .8) for k, c in enumerate(coats)))
    s.path('M120 184V84Q165 44 210 84V184', stroke='#8f6d3f', width=9)
    s.add(kit.person('alice', 146, 184, .8), kit.person('oliver', 190, 184, .8, -1))
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (forms, cup, arms, fence, triangle, asked, queue, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
