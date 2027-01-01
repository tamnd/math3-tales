"""Pictures of the tale "Terms That Are Not Alike"."""
from math import cos, exp, pi, radians, sin, sqrt, tan

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COWS, MEAN, SPREAD, VARIANCE, WHEEL, means, riders, steps

TEXT = {
    'en': dict(goods=['300 apples', '40 lamps', '60 fish'], board='goods: 120 kg', kg='kg', thin='thin cow', fat='fat cow', dash='one hill with mean 435', ten='ten steps: 1, 2, 3, ..., 10', four='four steps: 1, 2, 4, 8',
               gate='gate: 0, 0, 0', one='1 bun', far='4 buns', mean=('mean', 'place'), high='highest bar 0.039', flat='each bar 1/16', lantern='lantern', wall='wall', step='one step', shown='mean of the first n numbers', n='n', spots='lantern', wheel='wheel',
               road=[('One scale', 'apples, lamps, fish'), ('Small shares', 'a hill'), ('A cow', 'two hills'), ('Doubling steps', 'a flat board'), ('The carousel', 'needs no hanger'), ('The lantern', 'never a hill')],
               titles=['A cart with apples, lamps and fish on a large scale in front of a bridge', 'Two narrow hills at 415 and 455 kilograms and one wide wrong hill at 435', 'Bars that form a hill for ten steps, and sixteen equal bars for doubling steps',
                       'Five riders on a circle and their mean place inside it', 'Rays with equal angles from a lantern to a wall', 'Running means of the wheel and of the lantern up to 1000 trials', 'The road of this tale']),
    'vi': dict(goods=['300 quả táo', '40 chiếc đèn', '60 con cá'], board='hàng: 120 kg', kg='kg', thin='bò gầy', fat='bò béo', dash='một ngọn đồi, trung bình 435', ten='mười bước: 1, 2, 3, ..., 10', four='bốn bước: 1, 2, 4, 8',
               gate='cổng: 0, 0, 0', one='1 bánh', far='4 bánh', mean=('vị trí', 'trung bình'), high='cột cao nhất 0,039', flat='mỗi cột 1/16', lantern='đèn lồng', wall='tường', step='một bước', shown='trung bình của n số đầu tiên', n='n', spots='đèn lồng', wheel='vòng quay',
               road=[('Một bàn cân', 'táo, đèn, cá'), ('Mỗi phần đều nhỏ', 'có đồi'), ('Một con bò', 'hai ngọn đồi'), ('Bước dài gấp đôi', 'tấm ván phẳng'), ('Đu quay', 'không cần móc áo'), ('Đèn lồng', 'không bao giờ có đồi')],
               titles=['Chiếc xe chở táo, đèn và cá trên bàn cân lớn, trước một cây cầu', 'Hai ngọn đồi hẹp ở 415 và 455 kilôgam, và một ngọn đồi rộng sai ở 435', 'Các cột thành đồi với mười bước, và mười sáu cột bằng nhau với bước gấp đôi',
                       'Năm kỵ sĩ trên vòng tròn và vị trí trung bình ở bên trong', 'Các tia sáng cách đều góc từ đèn lồng tới tường', 'Trung bình của vòng quay và của đèn lồng đến 1000 lần thử', 'Con đường của câu chuyện này']),
}


def curve(x, mean=0.0, spread=1.0):
    return exp(-((x - mean) / spread) ** 2 / 2) / sqrt(2 * pi) / spread


def master(x, y, s=1.0, look=1):
    """The market master, with the chalk behind his ear."""
    man = kit.person(('edmund', dict(coat='#6d5a43', hair='#4a4038', h=134)), x, y, s, look)
    chalk = f'<g transform="translate({x} {y}) scale({s * look} {s})"><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#8a8a8a" stroke-width="5" stroke-linecap="round"/><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>'
    return man + chalk


def cow(s, x, y, fat):
    """A cow with its feet at (x, y)."""
    b = 26 if fat else 17
    for dx in (-30, -20, 20, 30):
        s.line(x + dx, y - 26, x + dx, y, INK, 5)
    s.path(f'M{x - 40} {y - 46}q-14 8 -12 28', stroke=INK, width=3)
    s.add(f'<ellipse cx="{x}" cy="{y - 40}" rx="42" ry="{b}" fill="#fff" stroke="{INK}" stroke-width="2"/><ellipse cx="{x - 14}" cy="{y - 46}" rx="13" ry="{b * .45}" fill="{INK}"/><ellipse cx="{x + 16}" cy="{y - 36}" rx="10" ry="{b * .4}" fill="{INK}"/>')
    s.line(x + 46, y - 74, x + 42, y - 84, INK, 3)
    s.line(x + 60, y - 74, x + 64, y - 84, INK, 3)
    s.add(f'<ellipse cx="{x + 53}" cy="{y - 64}" rx="12" ry="14" fill="#fff" stroke="{INK}" stroke-width="2"/><ellipse cx="{x + 56}" cy="{y - 54}" rx="10" ry="7" fill="#f0cba8" stroke="{INK}" stroke-width="1.5"/>')
    s.dot(x + 50, y - 67, INK, 2)


def cart(t, num):
    s = Sheet(700, 320)
    s.rect(20, 268, 380, 14, '#a9a39a', INK, 2, r=3)
    s.line(60, 282, 60, 300, INK, 5)
    s.line(360, 282, 360, 300, INK, 5)
    s.line(20, 300, 680, 300, INK, 2)
    s.path('M470 300Q570 246 670 300', stroke='#8f6d3f', width=9)
    for x, y in ((510, 281), (540, 274), (570, 272), (600, 274), (630, 281)):
        s.line(x, y, x, y - 28, '#8f6d3f', 4)
    s.rect(500, 176, 150, 36, '#fffdf4', INK, 2, r=4)
    s.text(575, 199, t['board'], bold=True)
    s.line(575, 212, 575, 270, INK, 3)
    s.path('M70 160L90 230H330L350 160Z', fill='#c9a26b', stroke=INK, width=2.5)
    s.line(350, 172, 408, 226, INK, 5)
    for x in (140, 280):
        s.add(f'<circle cx="{x}" cy="240" r="28" fill="#fffdf7" stroke="{INK}" stroke-width="5"/>')
        for k in range(4):
            a = pi * k / 4 + .3
            s.line(x + 25 * cos(a), 240 + 25 * sin(a), x - 25 * cos(a), 240 - 25 * sin(a), INK, 2)
    for row, count in ((0, 6), (1, 5), (2, 3)):
        for k in range(count):
            s.add(f'<circle cx="{88 + 14 * k + 7 * row + (7 if row == 2 else 0)}" cy="{152 - 12 * row}" r="7.5" fill="{ORANGE}" stroke="{INK}" stroke-width="1.2"/>')
    for k in range(3):
        x = 192 + 26 * k
        s.path(f'M{x - 7} 122q7 -16 14 0', stroke=INK, width=2)
        s.rect(x - 9, 122, 18, 32, '#f6dc8c', INK, 2, r=4)
        s.line(x, 130, x, 146, ORANGE, 3)
    for k in range(4):
        x, y = 284 + 16 * (k % 2) + 6 * (k // 2), 152 - 13 * (k // 2) - 5 * (k % 2)
        s.add(f'<g transform="rotate(-12 {x} {y})"><ellipse cx="{x}" cy="{y}" rx="18" ry="6.5" fill="{BLUE}" stroke="{INK}" stroke-width="1.2"/><path d="M{x + 17} {y}l11 -7v14z" fill="{BLUE}" stroke="{INK}" stroke-width="1.2"/><circle cx="{x - 11}" cy="{y - 1}" r="1.6" fill="#fff"/></g>')
    for (x, y), words in zip(((116, 100), (218, 78), (318, 104)), t['goods'], strict=True):
        s.text(x, y, words, size=15)
    s.add(master(434, 300, 1, -1))
    return s


def cows(t, num):
    s = Sheet(700, 350)
    X, Y = (lambda x: 350 + (x - 435) * 5.4), (lambda p: 290 - p * 1500)
    s.line(X(375), 290, X(495), 290, INK, 2)
    for x in range(375, 496, 20):
        s.line(X(x), 290, X(x), 296, INK, 1.5)
        s.text(X(x), 314, x, size=15)
    s.text(X(495), 338, t['kg'], at='end', size=15)
    for one in COWS:
        m = MEAN + one
        pts = [(X(m + i / 4), Y(curve(m + i / 4, m, SPREAD) / 2)) for i in range(-44, 45)]
        s.poly([(pts[0][0], 290)] + pts + [(pts[-1][0], 290)], BLUE, opacity=.25)
        s.curve(pts, BLUE, 2.5)
    wide = sqrt(400 + VARIANCE)
    s.path('M' + 'L'.join(f'{X(x):.1f} {Y(curve(x, 435, wide)):.1f}' for x in range(375, 496, 2)), stroke=ORANGE, width=2.5, extra='stroke-dasharray="7 5"')
    s.text(588, 256, t['dash'], ORANGE, bold=True, size=15)
    for one, words in zip(COWS, (t['thin'], t['fat']), strict=True):
        cow(s, X(MEAN + one) - 4, 164, one == max(COWS))
        s.text(X(MEAN + one), 60, words)
    return s


def boards(t, num):
    s = Sheet(700, 290)
    for x0, sizes, unit, up, words, top, marks in ((185, range(1, 11), 2.9, 5000, t['ten'], t['high'], (-40, -20, 0, 20, 40)), (525, (1, 2, 4, 8), 9.4, 1500, t['four'], t['flat'], (-15, -5, 5, 15))):
        law = steps(sizes)
        s.line(x0 - 158, 230, x0 + 158, 230, INK, 2)
        for a, p in law.items():
            w = 2 * unit * .8
            s.rect(x0 + a * unit - w / 2, 230 - p * up, w, p * up, BLUE, opacity=.75)
        for a in marks:
            s.text(x0 + a * unit, 252, num(a), size=15)
        s.text(x0, 278, words, bold=True)
        s.text(x0 - 158, 40 if top == t['high'] else 124, top, at='start', size=15)
    s.curve([(185 + a * 2.9, 230 - 2 * curve(a, 0, sqrt(385)) * 5000) for a in range(-54, 55)], ORANGE, 2.5)
    return s


def carousel(t, num):
    s = Sheet(700, 370)
    x0, y0, r = 340, 190, 130
    s.add(f'<circle cx="{x0}" cy="{y0}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="2.5"/>')
    s.line(x0 - r - 24, y0, x0 + r + 24, y0, GREY, 1.2)
    s.line(x0, y0 - r - 20, x0, y0 + r + 20, GREY, 1.2)
    for x in (1, 4):
        a = -pi / 4 * x
        s.line(x0, y0, x0 + r * cos(a), y0 + r * sin(a), PALE if x == 4 else GREY, 2)
    s.path(f'M{x0 + 44} {y0}A44 44 0 0 0 {x0 + 44 * cos(pi / 4):.1f} {y0 - 44 * sin(pi / 4):.1f}', stroke=ORANGE, width=2.5)
    s.text(x0 + 22, y0 - 46, '45°', ORANGE, bold=True, size=15)
    for dy in (-14, 0, 14):
        s.dot(x0 + r, y0 + dy, BLUE, 7)
    s.dot(x0 + r * cos(pi / 4), y0 - r * sin(pi / 4), BLUE, 7)
    s.dot(x0 - r, y0, BLUE, 7)
    s.text(x0 + r + 16, y0 + 30, t['gate'], at='start', bold=True)
    s.text(x0 + r * .71 + 14, y0 - r * .71 - 6, t['one'], at='start', bold=True)
    s.text(x0 - r - 16, y0 - 10, t['far'], at='end', bold=True)
    u, v = riders(pi / 4)
    s.dot(x0 + r * u, y0 - r * v, ORANGE, 8)
    s.line(x0 + r * u, y0 - r * v + 9, x0 + 48, y0 + 26, ORANGE, 1.5)
    for k, words in enumerate(t['mean']):
        s.text(x0 + 10, y0 + 42 + 19 * k, words, ORANGE, at='start', bold=True, size=15)
    s.text(x0 + 10, y0 + 81, f'({num(u, 2)}; {num(v, 2)})' if num(.5) == '0,5' else f'({num(u, 2)}, {num(v, 2)})', ORANGE, at='start', bold=True, size=15)
    assert WHEEL.count(0) == 3
    s.add(kit.person('oliver', 90, 352, 1), kit.person('alice', 620, 352, 1, -1))
    return s


def lantern(t, num):
    s = Sheet(700, 270)
    x0, y0, d = 350, 210, 130
    s.rect(20, y0 - d - 14, 660, 14, '#cbbf9f', INK, 1.5)
    ends = [d * tan(radians(a)) for a in range(-60, 61, 15)]
    for k, (a, b) in enumerate(zip(ends, ends[1:], strict=False)):
        s.poly([(x0, y0), (x0 + a, y0 - d), (x0 + b, y0 - d)], (ORANGE, BLUE)[k % 2], opacity=.22)
    for a in range(-67, 68, 1):
        if abs(a) % 15 == 0 and abs(a) <= 60:
            s.line(x0, y0, x0 + d * tan(radians(a)), y0 - d, GREY, 1.5)
    for side in (-1, 1):
        s.arrow(x0, y0, x0 + side * 312, y0 - d * 312 / (d * tan(radians(75))), GREY, 1.5, '6 5', 9)
    for a in (-2, -1, 0, 1, 2):
        s.line(x0 + a * d, y0 - d - 14, x0 + a * d, y0 - d - 22, INK, 2)
        s.text(x0 + a * d, y0 - d - 29, num(a), size=15)
    s.text(680, y0 - d - 28, t['wall'], at='end', bold=True)
    s.path(f'M{x0 - 8} {y0 - 14}q8 -16 16 0', stroke=INK, width=2.5)
    s.rect(x0 - 12, y0 - 14, 24, 32, '#f6dc8c', INK, 2.5, r=4)
    s.dot(x0, y0, ORANGE, 5)
    s.text(x0, y0 + 42, t['lantern'], bold=True)
    s.add(kit.cat(110, 252, .9))
    return s


def running(t, num):
    s = Sheet(700, 370)
    X, Y = (lambda n: 60 + n * .54), (lambda v: 290 - v * 22)
    for v in (0, 2, 4, 6, 8, 10):
        s.line(60, Y(v), 600, Y(v), INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(48, Y(v) + 5, v, at='end', size=15)
    for n in (0, 200, 400, 600, 800, 1000):
        s.line(X(n), Y(0), X(n), Y(0) + 6, INK, 1.5)
        s.text(X(n), Y(0) + 48, n, size=15)
    s.line(60, Y(1), 600, Y(1), GREY, 1.5, '6 5')
    spots, wheel = means()
    s.curve([(X(k), Y(v)) for k, v in enumerate(spots, 1)], ORANGE, 2)
    s.curve([(X(k), Y(v)) for k, v in enumerate(wheel, 1)], BLUE, 2.5)
    s.text(608, Y(spots[-1]) + 5, t['spots'], ORANGE, at='start', bold=True)
    s.text(608, Y(wheel[-1]) + 5, t['wheel'], BLUE, at='start', bold=True)
    s.text(636, Y(0) + 48, t['n'], italic=True)
    s.text(48, 34, t['shown'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (cart, cows, boards, carousel, lantern, running, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
