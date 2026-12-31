"""The seven pictures of F1 6.6, drawn from the order that sums.py works out."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BADGES, DIVISORS, before, covers, divides, pairs

GREEN, PLUM = '#4d7c5a', '#7a4a72'
LIGHT = ['#f3c79a', '#a9c8ec', '#b9d3bf', '#cdb6ca']
MAYOR = ('magnus', dict(h=136, coat='#7a3b2e', hair='#8a8078'))
TWIN = ('dealer', dict(h=128, coat='#f3ecd9', hair='#b08a5b'))
DOCTOR = ('bernard', dict(h=132, coat='#5d7f96', hair='#8a5a3a'))
SMITH = ('boris', dict(h=142, coat='#55524c'))
TEACHER = ('nell', dict(h=128, coat='#4d7c5a', hair='#4a3326'))
PLACE = {0: (350, 392), 2: (150, 286), 5: (350, 286), 7: (550, 286), 6: (150, 164), 10: (350, 164), 4: (550, 164), 12: (350, 58)}
TEXT = {
    'en': dict(
        you='After you!', no='No, after you!', watch='just watching', people={0: 'twin', 2: 'doctor', 5: 'smith', 7: 'sweep', 6: 'teacher', 10: 'gardener', 4: 'watchman', 12: 'mayor', 8: 'miller'},
        yes='The doctor comes first.', none='No order between them.', short={}, all='27 arrows', up='later is higher', bridge='over the bridge',
        three=['reflexive', 'antisymmetric', 'transitive'], partial='a partial order: some pairs stay open', draw='No loops and no shortcuts:', draw2='12 lines are enough.', circle='No way leads in a circle:', circle2='it can be made one line.',
        titles=['Three people with badges bow to one another, and a man with a basket of rolls and no badge looks on',
                'Two pairs of people with their badges: doctor and teacher can be compared, doctor and smith cannot',
                'Eight people with 19 arrows from one to another and 8 loops',
                'The same eight people with 12 lines, the twin at the bottom and the mayor at the top',
                'Nine people in a row on a bridge, and 12 arcs that all lead to the right',
                'The Hasse diagram of the divisors of 12, with 1 at the bottom and 12 at the top',
                'Three properties lead to a partial order, and from it to the diagram and to a line']),
    'vi': dict(
        you='Mời ông đi trước!', no='Dạ, mời ông!', watch='chỉ đứng xem', people={0: 'thợ bánh kia', 2: 'bác sĩ', 5: 'thợ rèn', 7: 'quét ống khói', 6: 'cô giáo', 10: 'làm vườn', 4: 'gác đêm', 12: 'thị trưởng', 8: 'chủ cối xay'},
        yes='Bác sĩ đi trước.', none='Không ai trước, không ai sau.', short={0: 'thợ bánh|kia', 7: 'quét ống|khói', 8: 'chủ|cối xay'}, all='27 mũi tên', up='đi sau thì ở cao hơn', bridge='qua cầu',
        three=['phản xạ', 'phản đối xứng', 'bắc cầu'], partial='thứ tự bộ phận: có những cặp còn bỏ ngỏ', draw='Bỏ vòng và bỏ lối tắt:', draw2='12 đoạn nối là đủ.', circle='Không có đường đi vòng tròn:', circle2='xếp được thành một hàng.',
        titles=['Ba người đeo huy hiệu cúi chào nhau, một người xách giỏ bánh không có huy hiệu đứng nhìn',
                'Hai cặp người với huy hiệu của họ: bác sĩ và cô giáo so sánh được, bác sĩ và thợ rèn thì không',
                'Tám người với 19 mũi tên từ người này sang người kia và 8 cái vòng',
                'Vẫn tám người ấy với 12 đoạn nối, người thợ bánh kia ở dưới cùng, thị trưởng ở trên cùng',
                'Chín người xếp hàng một trên cầu, và 12 vòng cung đều đi sang phải',
                'Biểu đồ Hasse của các ước của 12, số 1 ở dưới cùng, số 12 ở trên cùng',
                'Ba tính chất dẫn đến thứ tự bộ phận, từ đó dẫn đến biểu đồ và đến một hàng']),
}


def head(s, x, y, dx, dy, colour, size=10):
    n = hypot(dx, dy)
    c, d, w = dx / n, dy / n, size * .45
    s.poly([(x, y), (x - size * c - w * d, y - size * d + w * c), (x - size * c + w * d, y - size * d - w * c)], fill=colour)


def link(s, p, q, colour=INK, r=22, bend=0, width=2, size=10):
    """An arrow from the dot p to the dot q. It keeps the distance r from both, and bend makes it a curve."""
    n = hypot(q[0] - p[0], q[1] - p[1])
    cx, cy = (p[0] + q[0]) / 2 - (q[1] - p[1]) / n * bend, (p[1] + q[1]) / 2 + (q[0] - p[0]) / n * bend
    ends = []
    for x, y in (p, q):
        m = hypot(cx - x, cy - y)
        ends.append((x + (cx - x) / m * r, y + (cy - y) / m * r, (x - cx) / m, (y - cy) / m))
    (x1, y1, _, _), (x2, y2, dx, dy) = ends
    s.path(f'M{x1:.1f} {y1:.1f}Q{cx:.1f} {cy:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def loop(s, p, angle, colour=INK, r=22, reach=52, width=2, size=10):
    """A loop at the dot p. The angle says to which side it hangs, in degrees against the clock from the right."""
    a, b = radians(angle + 32), radians(angle - 32)
    (x1, y1), (x2, y2) = ((p[0] + r * cos(t), p[1] - r * sin(t)) for t in (a, b))
    (u1, v1), (u2, v2) = ((p[0] + reach * 1.25 * cos(t), p[1] - reach * 1.25 * sin(t)) for t in (a, b))
    m = hypot(x2 - u2, y2 - v2)
    dx, dy = (x2 - u2) / m, (y2 - v2) / m
    s.path(f'M{x1:.1f} {y1:.1f}C{u1:.1f} {v1:.1f} {u2:.1f} {v2:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def badge(s, x, y, what, k=1.0):
    """One badge with its middle at (x, y): a key, a lamp or a broom on a small round plate."""
    s.path(f'M{x - 15 * k:.1f} {y}a{15 * k:.1f} {15 * k:.1f} 0 1 0 {30 * k:.1f} 0a{15 * k:.1f} {15 * k:.1f} 0 1 0 {-30 * k:.1f} 0', '#fffdf7', dict(K=BLUE, L=ORANGE, B=GREEN)[what], 2.4)
    if what == 'K':
        s.ring(x, y - 5 * k, 4 * k, colour=INK, width=2 * k, dash='')
        s.line(x, y - k, x, y + 9 * k, INK, 2 * k)
        s.line(x, y + 8 * k, x + 5 * k, y + 8 * k, INK, 2 * k)
        s.line(x, y + 4 * k, x + 4 * k, y + 4 * k, INK, 2 * k)
    elif what == 'L':
        s.rect(x - 5 * k, y - 4 * k, 10 * k, 11 * k, '#ffd45e', INK, 1.5 * k)
        s.poly([(x - 7 * k, y - 4 * k), (x, y - 10 * k), (x + 7 * k, y - 4 * k)], fill=INK)
        s.line(x - 7 * k, y + 8 * k, x + 7 * k, y + 8 * k, INK, 2 * k)
    else:
        s.line(x, y - 10 * k, x, y + 2 * k, '#8a5a44', 2.4 * k)
        s.poly([(x - 2 * k, y + k), (x + 2 * k, y + k), (x + 7 * k, y + 10 * k), (x - 7 * k, y + 10 * k)], fill='#c79a2b', stroke=INK, width=1)


def plate(s, x, y, who, t, colour=SAND, stroke=INK, k=1.0):
    """The badges of one person in a frame, with the name below them."""
    b = BADGES[who]
    s.rect(x - 62 * k, y - 28 * k, 124 * k, 58 * k, colour, stroke, 1.8, r=9)
    for i, what in enumerate(b):
        badge(s, x + 33 * k * (i - (len(b) - 1) / 2), y - 8 * k, what, .92 * k)
    if not b:
        s.ring(x, y - 8 * k, 13 * k, colour='#77716a', width=1.6, dash='4 3.5')
    s.text(x, y + 24 * k, t['people'][who], size=14, bold=True)


def bubble(s, x, y, words, tip):
    w = 9 * len(words) + 18
    s.rect(x - w / 2, y - 20, w, 30, '#fff', INK, 1.5, r=12)
    s.poly([(x - 6, y + 9), (x + 8, y + 9), (x + tip, y + 24)], fill='#fff')
    s.line(x - 6, y + 10, x + tip, y + 24, INK, 1.5)
    s.line(x + 8, y + 10, x + tip, y + 24, INK, 1.5)
    s.text(x, y, words, size=15)


def rim(p, q, w=66, h=34):
    """Where the straight way from the middle p to q leaves the frame around p."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    k = min(w / abs(dx) if dx else 9, h / abs(dy) if dy else 9)
    return p[0] + k * dx, p[1] + k * dy


def scene(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 236, '#eef1ea')
    s.rect(0, 236, 700, 64, '#ddd3bf')
    for x, c in ((20, ORANGE), (108, BLUE), (196, GREEN), (284, PLUM), (372, ORANGE), (460, BLUE)):
        s.rect(x, 150, 74, 86, '#fffaf0', '#b9b2a4', 1.4)
        s.poly([(x - 6, 150), (x + 37, 116), (x + 80, 150)], fill=c, stroke='#b9b2a4', width=1.4, opacity=.45)
    s.rect(560, 224, 104, 26, '#cfd6d8', INK, 1.4, r=5)
    s.path('M612 224V186M612 190q-22 -14 -30 30M612 190q22 -14 30 30', stroke='#7fb3cc', width=4)
    s.add(kit.person(MAYOR, 74, 282, 1.05, 1, 10), kit.person(TEACHER, 172, 282, 1.05, 1, -40), kit.person(SMITH, 290, 282, 1.05, 1, -15),
          kit.person(DOCTOR, 424, 282, 1.05, -1, -15), kit.person(TWIN, 540, 282, 1.05, -1, -50))
    s.path('M62 188Q76 210 90 188', stroke='#d9dde2', width=4)
    s.path('M494 252h46l-6 26h-34z', '#b98a55', INK, 1.4)
    for i in range(4):
        s.dot(502 + 10 * i, 250, '#e8b765', 7)
    for x, y, b in ((74, 118, 'KLB'), (172, 126, 'KL'), (290, 116, 'L'), (424, 120, 'K')):
        for i, what in enumerate(b):
            badge(s, x + 32 * (i - (len(b) - 1) / 2), y, what)
    bubble(s, 270, 74, t['no'], 18)
    bubble(s, 446, 74, t['you'], -18)
    bubble(s, 612, 124, t['watch'], -44)
    return s


def two(t, num):
    s = Sheet(700, 190)
    s.line(350, 14, 350, 176, '#d8d2c2', 2)
    for x0, a, b, words, colour in ((175, 2, 6, t['yes'], GREEN), (525, 2, 5, t['none'], ORANGE)):
        for x, who in ((x0 - 88, a), (x0 + 88, b)):
            plate(s, x, 78, who, t, '#fffdf7', k=1.15)
        if before(a, b):
            s.arrow(x0 - 14, 74, x0 + 14, 74, INK, 3)
        else:
            s.text(x0, 82, '?', ORANGE, size=26, bold=True)
        s.text(x0, 152, words, colour, size=17, bold=True)
    return s


def tangle(t, num):
    s = Sheet(700, 450)
    for a, b in pairs(list(BADGES), before):
        if a == b:
            x, y = PLACE[a]
            loop(s, (x + 60, y + 2), 0, ORANGE, 6, 44, 2, 9)
    for a, b in pairs(list(BADGES), before):
        if a != b:
            p, q = PLACE[a], PLACE[b]
            bend = 0
            if p[0] == q[0]:
                bend = {(0, 5): 0, (10, 12): 0, (0, 10): 88, (5, 12): -88, (0, 12): 170, (2, 6): 0, (7, 4): 0}.get((a, b), 0)
            colour = GREY if (a, b) not in covers(list(BADGES), before) else INK
            if bend:
                link(s, p, q, colour, 38, bend, 1.8, 11)
            else:
                s.arrow(*rim(p, q), *rim(q, p), colour, 1.8, head=11)
    for who, (x, y) in PLACE.items():
        plate(s, x, y, who, t)
    s.text(686, 30, t['all'], at='end', size=17, bold=True)
    return s


def hasse(t, num):
    s = Sheet(700, 450)
    path = [(0, 2), (2, 6), (6, 12)]
    for a, b in covers(list(BADGES), before):
        s.line(*PLACE[a], *PLACE[b], ORANGE if (a, b) in path else INK, 5 if (a, b) in path else 2.2)
    for who, (x, y) in PLACE.items():
        plate(s, x, y, who, t)
    s.arrow(44, 330, 44, 130, GREY, 2.5)
    s.text(14, 30, t['up'], at='start', size=15, italic=True)
    return s


LINE = (0, 7, 2, 10, 5, 8, 4, 6, 12)


def bridge(t, num):
    s = Sheet(700, 330)
    x = {who: 46 + 76 * i for i, who in enumerate(LINE)}
    y = 178
    s.path('M0 330L0 250Q350 226 700 250L700 268Q350 244 0 268Z', '#a67c52', INK, 1.4)
    for i in range(12):
        s.line(30 + 58 * i, 266 - 22 * sin(radians(180 * (30 + 58 * i) / 700)), 30 + 58 * i, 300, '#a67c52', 3)
    s.line(0, 306, 700, 306, '#77716a', 3)
    s.line(0, 318, 700, 318, '#77716a', 3)
    for a, b in covers([w for w in LINE if w != 8], before):
        assert x[a] < x[b]
        d = x[b] - x[a]
        link(s, (x[a], y - 18), (x[b], y - 18), INK, 16, -d * .42 - 14, 1.8, 10)
    for who in LINE:
        b = BADGES.get(who, 'L')
        s.rect(x[who] - 17, y - 27, 34, 34, '#fffdf7', INK, 1.5, r=17)
        for i, what in enumerate(b):
            dx, dy = {1: [(0, 0)], 2: [(-8, 0), (8, 0)], 3: [(-8, 5), (8, 5), (0, -8)]}[len(b)][i]
            badge(s, x[who] + dx, y - 10 + dy, what, .82 if len(b) == 1 else .5)
        for i, words in enumerate(t['short'].get(who, t['people'][who]).split('|')):
            s.text(x[who], y + 27 + 17 * i, words, size=14, bold=True)
    return s


def twelve(t, num):
    s = Sheet(700, 330)
    at = {1: (395, 290), 2: (305, 210), 3: (485, 210), 4: (215, 128), 6: (395, 128), 12: (305, 46)}
    for a, b in covers(DIVISORS, divides):
        on = (a, b) in ((3, 6), (6, 12))
        s.line(*at[a], *at[b], ORANGE if on else INK, 5 if on else 2.4)
    s.line(at[4][0] + 26, 128, at[6][0] - 26, 128, '#b9b2a4', 2, '3 7')
    s.text(305, 120, '?', ORANGE, size=20, bold=True)
    for n, (x, y) in at.items():
        s.dot(x, y, '#fffdf7', 22)
        s.ring(x, y, 22, colour=INK, width=2, dash='')
        s.text(x, y + 7, n, size=20, bold=True)
    return s


def lies(t, num):
    s = Sheet(700, 300)
    for x, words, c in zip((130, 350, 570), t['three'], (LIGHT[0], LIGHT[3], LIGHT[1]), strict=True):
        s.rect(x - 95, 14, 190, 44, c, INK, 1.6, r=9)
        s.text(x, 42, words, bold=True)
        s.arrow(x, 62, 350 + (x - 350) * .55, 102)
    s.rect(140, 106, 420, 46, SAND, INK, 2.2, r=9)
    s.text(350, 135, t['partial'], bold=True)
    s.arrow(250, 156, 186, 206)
    s.arrow(450, 156, 514, 206)
    for x, a, b in ((180, t['draw'], t['draw2']), (520, t['circle'], t['circle2'])):
        s.rect(x - 155, 210, 310, 70, LIGHT[2], INK, 1.6, r=9)
        s.text(x, 239, a)
        s.text(x, 264, b, bold=True)
    return s


PICTURES = (scene, two, tangle, hasse, bridge, twelve, lies)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
