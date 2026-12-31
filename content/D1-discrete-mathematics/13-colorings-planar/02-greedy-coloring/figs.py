"""The pictures of D1 13.2: Oliver with a paper hat, and eight islands painted in two orders."""
from math import cos, pi, sin

import kit
from sheet import GREY, INK, Sheet, both
from sums import ALICE, BRIDGES, ISLANDS, LARGE, OLIVER, STAR, bucket, chart, painter, spot

TEXT = {
    'en': dict(
        north='north', south='south', after=['after 2', 'after 4', 'after 6', 'after 8'], turn='its turn now', first='first free', blocked='blocked',
        four='4 buckets', two='2 buckets', order=['1, 2, 3, 4, 5, 6, 7, 8', '1, 3, 5, 7, 2, 4, 6, 8'], seven='seven bridges, two paints', large='first', small='later',
        road=[('Greedy rule', 'the first free bucket'), ('Never stuck', 'at most Δ blocked'), ('χ ≤ Δ + 1', 'in each order'), ('Four or two', 'the order decides'), ('A best order', 'exists for each map'), ('Large ones first', 'often a good order')],
        titles=['Oliver with a paper hat and a brush stands on an island with a house. The painter stands beside five closed buckets, and a goat looks on',
                'Four islands with odd numbers above and four with even numbers below. Each has bridges to three islands of the other row and a dashed ferry line to the fourth',
                'The same map four times. After two islands there is red, after four also white, after six also blue, after eight also yellow',
                'An island with three bridges to a red, a white and a blue neighbour. Beside it five buckets: red, white and blue are crossed out, yellow is marked as the first free one',
                'The eight islands twice. On the left four paints, on the right the upper row is red and the lower row is white',
                'A white island in the middle with seven bridges to seven red islands',
                'Two large red islands, marked as first, each joined to six small white islands, marked as later',
                'Six boxes: the greedy rule, nobody gets stuck, the limit delta plus one, the order decides, a best order exists, large islands first']),
    'vi': dict(
        north='bắc', south='nam', after=['sau 2 đảo', 'sau 4 đảo', 'sau 6 đảo', 'sau 8 đảo'], turn='đến lượt đảo này', first='thùng đầu tiên còn dùng được', blocked='bị chặn',
        four='4 thùng', two='2 thùng', order=['1, 2, 3, 4, 5, 6, 7, 8', '1, 3, 5, 7, 2, 4, 6, 8'], seven='bảy cây cầu, hai màu', large='sơn trước', small='sơn sau',
        road=[('Quy tắc tham lam', 'thùng đầu còn dùng được'), ('Không bị kẹt', 'chặn nhiều nhất Δ thùng'), ('χ ≤ Δ + 1', 'với mọi thứ tự'), ('Bốn hay hai', 'do thứ tự quyết định'), ('Thứ tự tốt nhất', 'bản đồ nào cũng có'), ('Đảo lớn trước', 'thường là thứ tự tốt')],
        titles=['Oliver đội mũ giấy, cầm chổi, đứng trên một hòn đảo có ngôi nhà. Bác thợ sơn đứng cạnh năm thùng sơn đậy nắp, một con dê đứng nhìn',
                'Bốn đảo số lẻ ở hàng trên, bốn đảo số chẵn ở hàng dưới. Mỗi đảo có cầu sang ba đảo của hàng kia và một đường đò đứt nét sang đảo thứ tư',
                'Bản đồ ấy vẽ bốn lần. Sau hai đảo có màu đỏ, sau bốn đảo thêm trắng, sau sáu đảo thêm xanh, sau tám đảo thêm vàng',
                'Một đảo có ba cây cầu sang ba hàng xóm màu đỏ, trắng, xanh. Bên cạnh là năm thùng sơn: đỏ, trắng, xanh bị gạch, vàng là thùng đầu tiên còn dùng được',
                'Tám hòn đảo vẽ hai lần. Bên trái có bốn màu, bên phải hàng trên đỏ, hàng dưới trắng',
                'Một đảo trắng ở giữa có bảy cây cầu sang bảy đảo đỏ',
                'Hai đảo lớn màu đỏ được sơn trước, mỗi đảo nối với sáu đảo nhỏ màu trắng được sơn sau',
                'Sáu ô: quy tắc tham lam, không bị kẹt, chặn trên đenta cộng một, thứ tự quyết định, có thứ tự tốt nhất, đảo lớn trước']),
}


def rows(x, y, dx, dy):
    """The places of the eight islands: odd numbers above, even numbers below."""
    return {k: (x + dx * ((k - 1) // 2), y + (0 if k % 2 else dy)) for k in ISLANDS}


def goat(x, y, s=1.0):
    white, line = '#fbf8ee', f'stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"'
    legs = ''.join(f'<path d="M{a} -18V0" {line} fill="none"/>' for a in (-16, -9, 9, 16))
    return (f'<g transform="translate({x} {y}) scale({s})">{legs}<ellipse cx="0" cy="-26" rx="23" ry="12" fill="{white}" {line}/>'
            f'<path d="M-21 -31L-28 -37" {line} fill="none"/><path d="M16 -34L24 -50L38 -44L36 -38L28 -36L22 -26Z" fill="{white}" {line}/>'
            f'<path d="M25 -50Q22 -62 12 -62M29 -49Q28 -60 20 -64" {line} fill="none"/><path d="M34 -38Q35 -31 31 -28" {line} fill="none"/><circle cx="29" cy="-44" r="1.8" fill="{INK}"/></g>')


def closed(s, x, y, k, lang, scale=1.0):
    bucket(s, x, y, k, lang, scale)
    w, h = 23 * scale, 38 * scale
    s.rect(x - w, y - h - 5 * scale, 2 * w, 8 * scale, '#c9c9c9', INK, 1.5, r=3)


def cross(s, x, y, r):
    for d in (1, -1):
        s.line(x - r, y - d * r, x + r, y + d * r, '#fff', 8)
        s.line(x - r, y - d * r, x + r, y + d * r, INK, 3.5)


def scene(lang, t):
    s = Sheet(700, 300)
    s.rect(0, 236, 700, 64, '#cfe3f2')
    s.path('M250 262Q300 226 440 228Q610 226 668 262Z', '#e9dfc4', INK, 2)
    s.rect(470, 128, 104, 104, '#fffdf5', INK, 2)
    s.poly([(458, 130), (522, 84), (586, 130)], '#b98a55', INK, 2)
    s.rect(508, 178, 28, 54, '#b98a55', INK, 2)
    s.rect(482, 148, 20, 20, '#cfe3f2', INK, 1.5)
    s.rect(544, 148, 20, 20, '#cfe3f2', INK, 1.5)
    s.path('M14 252Q24 286 60 286H224Q246 284 254 252Z', '#a9774a', INK, 2)
    for k in range(1, 6):
        closed(s, 42 + 42 * (k - 1), 254, k, lang, .8)
    s.add(painter(304, 246, 1.0, 1, 10))
    s.add(kit.person('oliver', 402, 238, 1.0, 1, 30))
    s.add(f'<path d="M382 131 L402 104 L422 131 Z" fill="#fbf8ee" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><path d="M377 131H427" stroke="{INK}" stroke-width="2.6"/>')
    s.line(436, 156, 450, 132, '#8a6a42', 4)
    s.poly([(445, 130), (455, 136), (464, 116), (452, 109)], '#e6d9b8', INK, 1.5)
    s.add(goat(620, 246, .9))
    for x, y in ((40, 280), (300, 284), (470, 280), (640, 284)):
        s.path(f'M{x} {y}q10 -7 20 0t20 0', stroke='#6f9fc4', width=2)
    s.save('01', lang, t['titles'][0])


def numbered(s, at, lang, paint=None, r=17, size=16):
    """The map with the number of each island outside of its dot."""
    chart(s, at, BRIDGES, lang, paint, r, None if paint else {k: str(k) for k in at})
    if paint:
        for k, (x, y) in at.items():
            s.text(x, y - r - 7 if k % 2 else y + r + 19, k, size=size, bold=True)


def draw(lang, t, num):
    scene(lang, t)

    s = Sheet(700, 270)
    at = rows(140, 60, 140, 150)
    for k in (1, 3, 5, 7):
        s.line(*at[k], *at[k + 1], GREY, 2, '3 8')
    numbered(s, at, lang)
    s.text(60, 66, t['north'])
    s.text(60, 216, t['south'])
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 480)
    for i, n in enumerate((2, 4, 6, 8)):
        x, y = 50 + 360 * (i % 2), 48 + 236 * (i // 2)
        at = rows(x, y, 80, 112)
        for a, b in sorted(BRIDGES, key=lambda e: max(e) <= n):
            s.line(*at[a], *at[b], INK if max(a, b) <= n else '#c4c4c4', 2.4 if max(a, b) <= n else 1.6)
        for k in ISLANDS:
            spot(s, *at[k], OLIVER[k] if k <= n else 0, lang)
            s.text(at[k][0], at[k][1] + (-24 if k % 2 else 36), k, bold=k <= n)
        s.text(x + 120, y + 176, t['after'][i], bold=True)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 230)
    middle = (150, 130)
    ends = [(60, 60), (150, 34), (240, 60)]
    for e in ends:
        s.line(*middle, *e, INK, 2.6)
    for k, e in enumerate(ends, 1):
        spot(s, *e, k, lang, 19)
    spot(s, *middle, 0, lang, 22, '?')
    s.text(150, 184, t['turn'], bold=True)
    for k in range(1, 6):
        x = 350 + 70 * (k - 1)
        bucket(s, x, 142, k, lang, 1.25)
        if k < 4:
            cross(s, x, 62, 15)
    s.path('M332 156V164H508V156', stroke=INK, width=1.8)
    s.text(420, 186, t['blocked'], bold=True)
    s.arrow(560, 176, 560, 150, INK, 2.2)
    s.text(560, 200 if lang == 'en' else 214, t['first'], bold=True)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 290)
    for x, paint, words, order in ((50, OLIVER, t['four'], t['order'][0]), (410, ALICE, t['two'], t['order'][1])):
        at = rows(x, 64, 80, 120)
        numbered(s, at, lang, paint)
        s.text(x + 120, 248, order, size=15)
        s.text(x + 120, 274, words, bold=True)
    s.line(350, 24, 350, 270, GREY, 1.5, '6 5')
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 270)
    at = {0: (350, 122)} | {k: (350 + 200 * sin(2 * pi * k / 7), 122 - 92 * cos(2 * pi * k / 7)) for k in range(1, 8)}
    chart(s, at, STAR, lang, {0: 2} | {k: 1 for k in range(1, 8)})
    s.text(350, 258, t['seven'], bold=True)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 270)
    at = {'A': (270, 62), 'B': (490, 62)} | {k: (130 + 100 * (k - 1), 210) for k in range(1, 7)}
    chart(s, at, LARGE, lang, {'A': 1, 'B': 1} | {k: 2 for k in range(1, 7)})
    for k in 'AB':
        spot(s, *at[k], 1, lang, 30)
    s.text(52, 68, t['large'], bold=True)
    s.text(52, 216, t['small'], bold=True)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
