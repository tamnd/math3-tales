"""The seven pictures of N2 16.7, drawn from the numbers in sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import LAND, QUARTERS

WOOD, DARK = '#d8b483', '#8a6236'
TEXT = {
    'en': dict(
        hut='hut, height 0', land='star-shaped land',
        out='way out: h(P)', home='way home: − h(Q)', small='small step', nought='inside 0',
        stairs='the stairs', plan='the plan', post='post', west='fence', one='(1, 0)',
        string='string', globe='globe', slips='slips off', stays='stays: 4π',
        closed='closed: dω = 0', exact='exact: ω = dη', ring='dθ', hole='not in star-shaped land', no='not closed',
        road=[('A slip', 'the mill says 0'), ('Straight out', 'bite by bite'), ('Thin triangle', 'the height is right'), ('Spiral stairs', '2π, and no height'), ('Globe and ball', '4π, a hole in space'), ('The holes', 'another volume')],
        titles=['A land with six spikes and bays; from the hut in the middle straight ways lead to many places, and none leaves the land',
                'A thin triangle from O to P, by a small orange step to Q and back to O, with h(P) on the way out, minus h(Q) on the way home and 0 inside',
                'Left a spiral staircase round a post with the heights 0, 1.57, 3.14, 4.71 and 6.28, right its plan, where 0 and 6.28 stand at the same place',
                'Rays round a post with the angles from minus pi to pi and a fence from the post to the west',
                'Left a ball with a string round it that slips off over the top, right the ball inside a larger globe',
                'Nested fields: inside exact, round it closed, and in the ring between them d theta, which does not exist in star-shaped land',
                'Six boxes: a slip, straight out, thin triangle, spiral stairs, globe and ball, the holes']),
    'vi': dict(
        hut='nhà gỗ, độ cao 0', land='vùng đất hình sao',
        out='đường ra: h(P)', home='đường về: − h(Q)', small='bước nhỏ', nought='phía trong 0',
        stairs='cầu thang', plan='bản vẽ', post='cột', west='hàng rào', one='(1; 0)',
        string='sợi dây', globe='mặt cầu', slips='tuột ra được', stays='ở nguyên: 4π',
        closed='đóng: dω = 0', exact='khớp: ω = dη', ring='dθ', hole='không có trên đất hình sao', no='không đóng',
        road=[('Một mẩu giấy', 'cối xay cho 0'), ('Đi thẳng ra', 'cộng từng miếng'), ('Tam giác mảnh', 'độ cao ấy đúng'), ('Cầu thang xoắn', '2π, không có độ cao'), ('Mặt cầu, quả bóng', '4π, lỗ trong không gian'), ('Những cái lỗ', 'một tập khác')],
        titles=['Một vùng đất có sáu mũi nhọn và các vịnh; từ nhà gỗ ở giữa có đường thẳng đến nhiều chỗ, không đường nào rời khỏi vùng đất',
                'Tam giác mảnh từ O đến P, qua một bước nhỏ màu cam sang Q rồi về O, ghi h(P) trên đường ra, trừ h(Q) trên đường về và 0 ở phía trong',
                'Bên trái là cầu thang xoắn quanh cột với các độ cao 0; 1,57; 3,14; 4,71 và 6,28, bên phải là bản vẽ của nó, nơi 0 và 6,28 ở cùng một chỗ',
                'Các tia quanh cây cột với các góc từ trừ pi đến pi và một hàng rào từ cột về phía tây',
                'Bên trái là quả bóng với sợi dây quanh nó đang tuột qua đỉnh, bên phải là quả bóng nằm trong một mặt cầu lớn hơn',
                'Hai vùng lồng nhau: trong cùng là khớp, bao quanh là đóng, và trong vành ở giữa là d theta, không có trên vùng đất hình sao',
                'Sáu ô: một mẩu giấy, đi thẳng ra, tam giác mảnh, cầu thang xoắn, mặt cầu và quả bóng, những cái lỗ']),
}


def land(t, num):
    s = Sheet(700, 370)
    u, x0, y0 = 78, 340, 192

    def at(x, y):
        return x0 + u * x, y0 - u * y
    s.poly([at(*p) for p in LAND], '#dfe9d8', '#5d8a4e', 2.5)
    for k, (x, y) in enumerate(LAND):
        m = ((x + LAND[k - 1][0]) / 2, (y + LAND[k - 1][1]) / 2)
        for a, b, far in ((x, y, .93), (*m, .9)):
            s.arrow(x0, y0, *at(a * far, b * far), ORANGE, 2, head=8)
    s.rect(x0 - 11, y0 - 8, 22, 16, WOOD, INK, 1.5), s.poly([(x0 - 15, y0 - 8), (x0, y0 - 21), (x0 + 15, y0 - 8)], DARK, INK, 1.5)
    s.add(f'<rect x="{x0 - 62}" y="{y0 + 14}" width="124" height="22" rx="4" fill="#fff" opacity=".9"/>'), s.text(x0, y0 + 31, t['hut'], bold=True, size=15)
    s.text(590, 340, t['land'], bold=True)
    return s


def triangle(t, num):
    s = Sheet(700, 310)
    o, p, q = (90, 250), (560, 130), (520, 52)
    s.poly([o, p, q], PALE)

    def part(a, b, colour, width):
        ux, uy = (b[0] - a[0]) * .012, (b[1] - a[1]) * .012
        s.arrow(a[0] + ux, a[1] + uy, b[0] - ux, b[1] - uy, colour, width, head=14)
    part(o, p, BLUE, 4), part(q, o, BLUE, 4), part(p, q, ORANGE, 6)
    for (x, y), w, dx, dy in ((o, 'O', -18, 8), (p, 'P', 18, 12), (q, 'Q', 6, -14)):
        s.dot(x, y, INK, 5), s.text(x + dx, y + dy, w, bold=True, italic=True, size=20)
    s.text(370, 222, t['out'], BLUE, bold=True, size=17, at='start'), s.text(286, 110, t['home'], BLUE, bold=True, size=17, at='end')
    s.text(556, 88, t['small'], ORANGE, bold=True, size=17, at='start'), s.text(420, 146, t['nought'], size=17)
    return s


def stairs(t, num):
    s = Sheet(700, 400)
    s.text(190, 28, t['stairs'], bold=True, size=18), s.text(520, 28, t['plan'], bold=True, size=18)
    # seen exactly from the side, so that equal climbs look equal
    cx, base, n, rise, rx, turned = 190, 346, 20, 270, 112, -.5

    def at(w, r=1.0):
        return cx + rx * r * cos(w + turned), base - rise * w / 2 / pi
    steps = [(2 * pi * k / n, 2 * pi * (k + 1) / n) for k in range(n + 1)]

    def tread(a, b):
        xs = [at(w, r)[0] for w in (a, b) for r in (.1, 1)]
        s.rect(min(xs), at(a)[1], max(xs) - min(xs), 8, WOOD if sin((a + b) / 2 + turned) < 0 else '#b08a5a', INK, 1)
    back = [p for p in steps if sin(sum(p) / 2 + turned) > 0]
    for a, b in back:
        tread(a, b)
    s.rect(cx - 15, 46, 30, base - 46 + 12, DARK, INK, 1.5, r=3)
    for a, b in (p for p in steps if p not in back):
        tread(a, b)
    for k, w in enumerate(QUARTERS):
        x, y = at(w)
        side = -1 if k in (2, 3) else 1
        s.line(x, y, cx + side * 132, y, ORANGE, 1.5, dash='3 3'), s.dot(x, y, ORANGE, 5)
        s.text(cx + side * 138, y + 6, num(w, 2) if k else '0', ORANGE, at='start' if side > 0 else 'end', bold=True, size=17)
    px, py, r = 520, 200, 105
    s.add(f'<circle cx="{px}" cy="{py}" r="{r}" fill="#f0e2cb" stroke="{INK}" stroke-width="1.5"/>')
    for a, _ in steps:
        s.line(px + 17 * cos(a), py - 17 * sin(a), px + r * cos(a), py - r * sin(a), INK, 1)
    s.add(f'<circle cx="{px}" cy="{py}" r="17" fill="{DARK}" stroke="{INK}" stroke-width="1.5"/>')
    for k, w in enumerate(QUARTERS[:4]):
        x, y = px + r * cos(w), py - r * sin(w)
        dx, dy, where = ((14, -6, 'start'), (0, -14, 'middle'), (-12, 6, 'end'), (0, 26, 'middle'))[k]
        s.dot(x, y, ORANGE, 6 if k else 8), s.text(x + dx, y + dy, num(w, 2) if k else '0', ORANGE, at=where, bold=True, size=17)
    s.text(px + r + 14, py + 18, num(QUARTERS[4], 2), ORANGE, at='start', bold=True, size=17)
    return s


def fence(t, num):
    s = Sheet(700, 360)
    x, y, r = 350, 180, 135
    for k in range(-7, 8):
        w = pi * k / 8
        s.line(x + 14 * cos(w), y - 14 * sin(w), x + r * cos(w), y - r * sin(w), BLUE if k % 4 == 0 else '#9db4c4', 2.5 if k % 4 == 0 else 1.5)
    for k, name, dx, dy, where in ((0, '0', 12, 6, 'start'), (4, 'π/2', 0, -10, 'middle'), (-4, '− π/2', 0, 24, 'middle')):
        w = pi * k / 8
        s.text(x + r * cos(w) + dx, y - r * sin(w) + dy, name, bold=True, size=19, at=where)
    s.line(x - 12, y, x - 250, y, DARK, 4)
    for k in range(12):
        s.line(x - 30 - 19 * k, y - 12, x - 30 - 19 * k, y + 12, DARK, 5)
    s.text(x - 160, y - 26, 'π', ORANGE, bold=True, size=22), s.text(x - 160, y + 42, '− π', ORANGE, bold=True, size=22)
    s.text(x - 262, y + 6, t['west'], DARK, at='end', bold=True, size=15)
    s.dot(x, y, INK, 10), s.rect(x + 14, y + 17, 42, 20, '#fff', '#fff', 1), s.text(x + 35, y + 32, t['post'], size=15, bold=True)
    s.dot(x + 85, y, ORANGE, 6), s.text(x + 85, y - 12, t['one'], ORANGE, bold=True, size=15)
    return s


def ball(t, num):
    s = Sheet(700, 350)
    for x in (180, 510):
        s.add(f'<circle cx="{x}" cy="190" r="58" fill="{PALE}" stroke="{GREY}" stroke-width="2" stroke-dasharray="6 5"/>')

    def loop(y, rx, colour, width):
        s.path(f'M {180 - rx:.1f} {y} A {rx} {rx * .28:.1f} 0 0 0 {180 + rx:.1f} {y}', stroke=colour, width=width)
        s.add(f'<path d="M {180 - rx:.1f} {y} A {rx} {rx * .28:.1f} 0 0 1 {180 + rx:.1f} {y}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-dasharray="5 5"/>')
    loop(190, 62, BLUE, 4), loop(146, 48, '#8fb0d6', 3), loop(104, 32, '#8fb0d6', 3), loop(70, 12, '#8fb0d6', 3)
    s.arrow(272, 190, 272, 76, GREY, 2.5), s.text(284, 132, t['slips'], at='start', size=15)
    s.text(180, 334, t['string'], BLUE, bold=True, size=17)
    s.add(f'<circle cx="510" cy="170" r="108" fill="{ORANGE}" opacity=".12"/><circle cx="510" cy="170" r="108" fill="none" stroke="{ORANGE}" stroke-width="3"/>')
    s.path('M 402 170 A 108 30 0 0 0 618 170', stroke=ORANGE, width=1.5)
    for k in range(8):
        w = pi * (k + .5) / 4
        s.arrow(510 + 112 * cos(w), 170 - 112 * sin(w), 510 + 138 * cos(w), 170 - 138 * sin(w), ORANGE, 2.5, head=9)
    s.text(510, 334, t['globe'] + ', ' + t['stays'], ORANGE, bold=True, size=17)
    return s


def fields(t, num):
    s = Sheet(700, 320)
    s.rect(6, 6, 688, 308, PALE, GREY, 1.2, r=6)
    s.rect(150, 30, 520, 260, '#dfe9f2', BLUE, 2, r=90), s.rect(370, 92, 270, 150, '#fbe6d2', ORANGE, 2, r=60)
    s.text(425, 66, t['closed'], BLUE, bold=True, size=18)
    s.text(505, 148, t['exact'], ORANGE, bold=True, size=18), s.text(505, 190, 'y² dx + 2xy dy', size=17)
    s.text(262, 168, t['ring'], bold=True, size=32), s.text(262, 200, t['hole'], size=16)
    s.text(78, 166, t['no'], bold=True, size=16)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((land, triangle, stairs, fence, ball, fields, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
