"""The pictures of D1 13.4: the fourth bucket stays in the shop, eight islands from far to near, and ten islands."""
from math import cos, pi, sin

import kit
from sheet import INK, ORANGE, Sheet, both
from sums import BRIDGES, FAR, HABIT, LINES, PAINT, SAVED, bucket, chart, painter, ring

TEXT = {
    'en': dict(
        shop='PAINT', home='the painter lives here', last='the last one', alpha='A, C, E, F, G, K, L, M', order='F, G, K, L, M, C, E, A', way='way home', bare='bare', end='home, at the end', two='only two bridges',
        blocked='two buckets blocked', five='ring of five: 3 paints', four='all joined: 4 paints', first='painted first',
        road=[('Four buckets', 'needed only for M'), ('A bare neighbour', 'one bucket is free'), ('From far to near', 'home comes last'), ('No last island', 'when all have the same'), ('Two red ones', 'block one bucket'), ('Two exceptions', 'odd ring, all joined')],
        titles=['A paint shop. A woman stands behind a counter with four closed buckets, red, white, blue and yellow. The painter and Oliver stand in front of it',
                'Eight islands with eleven bridges, painted by the alphabet. Island M is yellow, with a white, a blue and a red neighbour',
                'The same eight islands with their distances from A, from 4 to 0. They have three paints only, and A is blue',
                'On the left an island with two painted neighbours and a bare one on the way home. On the right the island at home with two painted neighbours',
                'A ring of five islands with three paints, and four islands that are all joined, with four paints',
                'Ten islands, a ring of five outside and a star of five inside, with three paints. Islands 2 and 5 are red and have a dashed ring around them',
                'Six boxes: four buckets, a bare neighbour, from far to near, no last island, two red ones, two exceptions']),
    'vi': dict(
        shop='SƠN', home='nhà bác thợ sơn', last='đảo cuối cùng', alpha='A, C, E, F, G, K, L, M', order='F, G, K, L, M, C, E, A', way='đường về nhà', bare='để trần', end='nhà, sơn sau cùng', two='chỉ có hai cây cầu',
        blocked='hai thùng bị chặn', five='vòng năm đảo: 3 màu', four='nối hết với nhau: 4 màu', first='sơn trước nhất',
        road=[('Bốn thùng', 'chỉ vì đảo M'), ('Hàng xóm để trần', 'còn một thùng dùng được'), ('Từ xa về gần', 'nhà mình sau cùng'), ('Không ai đứng cuối', 'khi số cầu như nhau'), ('Hai đảo đỏ', 'chỉ chặn một thùng'), ('Hai ngoại lệ', 'vòng lẻ, nối hết')],
        titles=['Cửa hàng sơn. Cô bán hàng đứng sau quầy có bốn thùng còn đậy nắp, đỏ, trắng, xanh và vàng. Bác thợ sơn và Oliver đứng phía trước',
                'Tám hòn đảo có mười một cây cầu, sơn theo thứ tự chữ cái. Đảo M màu vàng, có một hàng xóm trắng, một xanh và một đỏ',
                'Vẫn tám hòn đảo, có ghi khoảng cách đến A, từ 4 về 0. Chỉ có ba màu, và A màu xanh',
                'Bên trái là một đảo có hai hàng xóm đã sơn và một hàng xóm để trần trên đường về nhà. Bên phải là đảo nhà có hai hàng xóm đã sơn',
                'Một vòng năm đảo với ba màu, và bốn đảo nối hết với nhau, với bốn màu',
                'Mười hòn đảo, bên ngoài là vòng năm, bên trong là ngôi sao năm cánh, với ba màu. Đảo 2 và đảo 5 màu đỏ, có vòng đứt nét bao quanh',
                'Sáu ô: bốn thùng, hàng xóm để trần, từ xa về gần, không ai đứng cuối, hai đảo đỏ, hai ngoại lệ']),
}

PLACES = dict(A=(120, 140), C=(220, 70), E=(220, 210), M=(340, 70), L=(340, 210), K=(460, 70), G=(460, 210), F=(560, 140))


def closed(s, x, y, k, lang, scale=1.0):
    bucket(s, x, y, k, lang, scale)
    w, h = 23 * scale, 38 * scale
    s.rect(x - w, y - h - 5 * scale, 2 * w, 8 * scale, '#c9c9c9', INK, 1.5, r=3)


def scene(lang, t):
    s = Sheet(700, 300)
    s.rect(0, 252, 700, 48, '#d9c7a5')
    s.rect(352, 24, 300, 112, '#f5f1e8', INK, 2)
    for y in (76, 128):
        s.line(352, y, 652, y, INK, 3)
    for i, k in enumerate((1, 4, 2, 5, 3, 1)):
        closed(s, 384 + 47 * i, 75, k, lang, .72)
        closed(s, 384 + 47 * i, 127, (2, 3, 5, 1, 4, 2)[i], lang, .72)
    s.add(kit.person(('nell', dict(coat='#8a4a5f', hair='#3a2b26')), 616, 262, 1.06, -1, 40))
    s.rect(318, 200, 262, 78, '#b98a55', INK, 2)
    s.rect(306, 190, 286, 14, '#d6ac74', INK, 2)
    for i, k in enumerate((1, 2, 3, 4)):
        closed(s, 346 + 62 * i, 190, k, lang, .9)
    s.add(painter(238, 280, 1.12, 1, 38), kit.person('oliver', 136, 282, 1.0, 1, 34), kit.person('alice', 76, 284, 1.0, 1, 0))
    s.rect(24, 30, 116, 44, '#fbf8ee', INK, 2, r=6)
    s.text(82, 59, t['shop'], bold=True, size=18)
    s.save('01', lang, t['titles'][0])


def quarter(s, lang, paint, words, thick=''):
    chart(s, PLACES, BRIDGES, lang, paint, 20)
    for d in thick:
        s.ring(*PLACES[d], 27, 27, ORANGE, 4)
    for d, (x, y) in PLACES.items():
        dx, dy = {'A': (-46, 6), 'F': (46, 6)}.get(d, (0, -30 if y < 140 else 42))
        s.text(x + dx, y + dy, words[d], bold=True)


def wheel(x, y, r, n, start=0):
    return {start + i: (x + r * sin(2 * pi * i / n), y - r * cos(2 * pi * i / n)) for i in range(n)}


def draw(lang, t, num):
    scene(lang, t)

    s = Sheet(700, 290)
    quarter(s, lang, HABIT, {d: d for d in PLACES}, 'M')
    s.text(340, 18, t['last'], size=15)
    s.text(340, 280, t['alpha'], size=15)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 290)
    quarter(s, lang, SAVED, {d: f'{d}: {FAR[d]}' for d in PLACES})
    s.text(16, 186, t['home'], size=14, at='start')
    s.text(340, 280, t['order'], size=15)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 260)
    at = dict(v=(170, 120), a=(80, 60), b=(80, 180), c=(260, 120))
    chart(s, at, [('v', 'a'), ('v', 'b')], lang, None, 20)
    s.arrow(192, 120, 236, 120, INK, 3)
    chart(s, at, [], lang, dict(a=1, b=2), 20, dict(v='?'))
    s.text(260, 90, t['bare'], bold=True)
    s.text(266, 164, t['way'], size=15)
    s.text(170, 242, t['blocked'], size=15)
    s.line(350, 20, 350, 240, '#b5b5b5', 2, '6 6')
    at = dict(v=(560, 120), a=(460, 60), b=(460, 180))
    chart(s, at, [('v', 'a'), ('v', 'b')], lang, dict(a=1, b=2), 20, dict(v='?'))
    s.poly([(536, 94), (560, 72), (584, 94)], '#b98a55', INK, 2)
    s.text(560, 56, t['end'], bold=True)
    s.text(590, 168, t['two'], size=15)
    s.text(530, 242, t['blocked'], size=15)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 290)
    at = wheel(180, 128, 92, 5)
    chart(s, at, ring(range(5)), lang, {0: 1, 1: 2, 2: 1, 3: 2, 4: 3}, 20)
    s.text(180, 268, t['five'], bold=True)
    at = dict(a=(430, 40), b=(610, 40), c=(610, 210), d=(430, 210))
    chart(s, at, [*ring('abcd'), ('a', 'c'), ('b', 'd')], lang, dict(a=1, b=2, c=3, d=4), 20)
    s.text(520, 268, t['four'], bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 406)
    at = wheel(350, 211, 158, 5, 1) | wheel(350, 211, 82, 5, 6)
    chart(s, at, LINES, lang, PAINT, 19)
    for d in (2, 5):
        s.ring(*at[d], 26, 26, ORANGE, 4)
    for d, (x, y) in at.items():
        far = 1.24 if d < 6 else 1.0
        if d < 6:
            s.text(350 + (x - 350) * far, 211 + (y - 211) * far + 6, str(d), bold=True)
        else:
            dx, dy = {6: (28, 0), 7: (6, -26), 8: (30, 12), 9: (-30, 12), 10: (-8, -26)}[d]
            s.text(x + dx, y + dy + 5, str(d), bold=True)
    s.text(at[2][0] + 52, at[2][1] + 6, t['first'], at='start', size=15)
    s.text(at[5][0] - 52, at[5][1] + 6, t['first'], at='end', size=15)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
