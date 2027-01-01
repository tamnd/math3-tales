"""The seven pictures of the workshop of N2 Chapter 15. The land, the skins and the bowl come from sums.py."""
from math import cos, hypot, pi, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LAND, SKINS, curl, out

WATER = '#dbe9f4'
TEXT = {
    'en': dict(
        things=('bowl and cap', 'strip, scissors, glue', 'torch and card'), half='half a twist',
        lamp='lamp', card='card, 5 cm', wall='wall', shade='shadow, ?', cm='cm', north='north', south='south', west='west', east='east', given='0 flows out in all',
        plus='curl plus', minus='curl minus', middle='middle', rim='wall', curl='curl',
        laws=('a path', 'a flat field', 'a net', 'a box'), edges=('two ends', 'a fence', 'a hoop', 'a skin'),
        titles=['A kitchen table. On it a wide bowl with water, a floating bottle cap and a spoon, then a strip of paper with scissors and glue, then a torch and a card. Euclid sits beside the table',
                'The bowl from above with a round arrow against the clock. The cap floats at three places, and its arrow has a question mark',
                'A strip of five squares, each with a walk against the clock, and a dashed line along the middle. Below the right end is turned over by half a twist before it is glued',
                'A lamp on the left, a card of 5 cm at 20 cm from it, and a wall at 40 cm and at 60 cm. Two rays go past the edges of the card, and the height of the shadow has a question mark',
                'Sixteen squares, columns A to D and rows 1 to 4. A skin goes round the two west columns, and out of it flows 0 in all',
                'Left the bowl with a blue middle and an orange ring. Right the curve of the curl, from 2 in the middle down through 0 at 0.71 to minus 2 at the wall',
                'Four pictures side by side: a path up a hill with two ends, a flat field with a fence, a net on a hoop, a box with a skin']),
    'vi': dict(
        things=('bát và nắp chai', 'dải giấy, kéo, hồ dán', 'đèn pin và thẻ'), half='xoắn nửa vòng',
        lamp='đèn', card='thẻ, 5 cm', wall='tường', shade='bóng, ?', cm='cm', north='bắc', south='nam', west='tây', east='đông', given='tổng chảy ra là 0',
        plus='rot dương', minus='rot âm', middle='tâm', rim='thành bát', curl='rot',
        laws=('con đường', 'thửa ruộng', 'tấm lưới', 'cái hộp'), edges=('hai đầu', 'hàng rào', 'cái vành', 'lớp vỏ'),
        titles=['Một cái bàn bếp. Trên bàn có bát nước rộng với nắp chai nổi và cái thìa, rồi dải giấy với kéo và hồ dán, rồi đèn pin và tấm thẻ. Euclid ngồi cạnh bàn',
                'Cái bát nhìn từ trên xuống, với mũi tên vòng ngược chiều kim đồng hồ. Cái nắp nổi ở ba chỗ, mũi tên của nó có dấu hỏi',
                'Một dải năm ô vuông, mỗi ô có lối đi ngược chiều kim đồng hồ, và một đường đứt nét dọc chính giữa. Phía dưới, đầu bên phải được lật nửa vòng trước khi dán',
                'Đèn ở bên trái, tấm thẻ 5 cm cách đèn 20 cm, tường cách đèn 40 cm và 60 cm. Hai tia sáng đi sát mép thẻ, chiều cao của bóng có dấu hỏi',
                'Mười sáu ô, cột A tới D và hàng 1 tới 4. Một lớp vỏ bao quanh hai cột phía tây, và tổng lượng chảy ra là 0',
                'Bên trái là cái bát với phần giữa màu xanh và vành màu cam. Bên phải là đường cong của rot, từ 2 ở tâm xuống qua 0 ở 0,71 tới âm 2 ở thành bát',
                'Bốn hình cạnh nhau: con đường lên đồi có hai đầu, thửa ruộng phẳng có hàng rào, tấm lưới trên vành, cái hộp có lớp vỏ']),
}
CIRCLE = [2 * pi * k / 72 for k in range(73)]


class Space:
    """A view from above and from the south: east goes right, north goes back, up goes up."""

    def __init__(self, x0, y0, unit, az=28, el=24):
        self.o, self.u, self.a, self.e = (x0, y0), unit, radians(az), radians(el)

    def __call__(self, x, y, z=0):
        x, y, z = float(x), float(y), float(z)
        right, back = x * cos(self.a) + y * sin(self.a), y * cos(self.a) - x * sin(self.a)
        return self.o[0] + self.u * right, self.o[1] - self.u * (z * cos(self.e) + back * sin(self.e))


def way(s, points, colour=ORANGE, width=3.5, head=13, heads=(1,)):
    """A curve with arrow heads at the given parts of its length."""
    s.curve(points if 1 not in heads else points[:-1], colour, width)
    for part in heads:
        k = max(2, round(part * (len(points) - 1)))
        j = k - 1
        while j and hypot(points[k][0] - points[j][0], points[k][1] - points[j][1]) < 1.4 * head:
            j -= 1
        (a, b), (c, d) = points[j], points[k]
        size = hypot(c - a, d - b)
        u, v = (c - a) / size * head, (d - b) / size * head
        s.poly([(c, d), (c - u - .45 * v, d - v + .45 * u), (c - u + .45 * v, d - v - .45 * u)], colour)


def cap(s, x, y, r, turn, colour=INK):
    """A bottle cap from above with its arrow."""
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
    a = radians(turn)
    s.arrow(x - .7 * r * cos(a), y + .7 * r * sin(a), x + .78 * r * cos(a), y - .78 * r * sin(a), colour, 3, head=9)


def walk(s, x, y, half):
    """A small square walk against the clock with its middle at (x, y)."""
    c = [(x - half, y + half), (x + half, y + half), (x + half, y - half), (x - half, y - half)]
    for (a, b), (d, e) in zip(c, c[1:] + c[:1], strict=True):
        s.arrow(a, b, d - .1 * (d - a), e - .1 * (e - b), ORANGE, 2.8, head=9)


def table(t, num):
    s = Sheet(700, 340)
    s.poly([(44, 158), (544, 158), (584, 246), (8, 246)], SAND, INK, 2), s.rect(8, 246, 576, 12, SAND, INK, 2)
    s.line(36, 258, 36, 332, INK, 4), s.line(556, 258, 556, 332, INK, 4)
    s.path('M50 134 Q60 222 122 222 Q184 222 194 134 Z', WATER, INK, 2.5)
    s.add(f'<ellipse cx="122" cy="134" rx="72" ry="13" fill="{WATER}" stroke="{INK}" stroke-width="2.5"/>')
    s.rect(92, 128, 30, 9, ORANGE, INK, 1.5, 2), s.line(150, 136, 190, 68, GREY, 5)
    s.add(f'<ellipse cx="196" cy="57" rx="8" ry="14" transform="rotate(30 196 57)" fill="{PALE}" stroke="{GREY}" stroke-width="2"/>')
    s.poly([(214, 236), (230, 206), (394, 206), (386, 236)], '#ffffff', INK, 1.8)
    for k in range(1, 5):
        s.line(214 + 34.4 * k, 236, 230 + 32.8 * k, 206, GREY, 1.2)
    s.line(262, 190, 330, 172, INK, 3.5), s.line(262, 174, 330, 192, INK, 3.5), s.ring(252, 193, 11, 6, INK, 3, ''), s.ring(252, 171, 11, 6, INK, 3, '')
    s.rect(352, 142, 24, 50, PALE, INK, 1.8, 3), s.poly([(357, 142), (371, 142), (364, 124)], ORANGE, INK, 1.5)
    s.rect(414, 200, 58, 22, GREY, INK, 2, 4), s.poly([(472, 200), (492, 193), (492, 229), (472, 222)], PALE, INK, 2)
    s.poly([(508, 226), (546, 226), (534, 192), (500, 192)], '#ffffff', INK, 2)
    for x, name in zip((122, 300, 466), t['things'], strict=True):
        s.text(x, 284, name, size=15)
    s.add(kit.cat(640, 332, 1.3, INK, -1))
    return s


def bowl(t, num):
    s = Sheet(700, 360)
    x0, y0 = 350, 180
    s.ring(x0, y0, 168, None, INK, 4, ''), s.add(f'<circle cx="{x0}" cy="{y0}" r="158" fill="{WATER}"/>')
    for r in (22, 79, 134):
        s.ring(x0, y0, r, None, BLUE, 1.5)
    way(s, [(x0 + 106 * cos(a), y0 - 106 * sin(a)) for a in (radians(100 + 1.6 * k) for k in range(100))], BLUE, 4, 15)
    s.dot(x0, y0, INK, 3)
    for r, at in ((22, 200), (79, 20), (134, -38)):
        x, y = x0 + r * cos(radians(at)), y0 - r * sin(radians(at))
        cap(s, x, y, 17, 90)
        s.text(x + (27 if r > 30 else -27), y + 7, '?', ORANGE, size=22, bold=True)
    return s


def strip(t, num):
    s = Sheet(700, 276)
    u, x0 = 108, 80
    for k in range(5):
        s.rect(x0 + k * u, 20, u, u, '#ffffff', INK, 1.8)
        walk(s, x0 + (k + .5) * u, 20 + u / 2, 38)
    s.line(x0 - 24, 20 + u / 2, x0 + 5 * u + 24, 20 + u / 2, GREY, 2, '8 6')
    s.size(x0, 148, x0 + 5 * u, 148, '30 cm')
    # the strip before it is glued: its right end is turned over
    a, b, top, low = 80, 620, 204, 256
    w = [(a + (b - a) * k / 100, cos(pi * max(0, min(1, (k - 55) / 25)))) for k in range(101)]
    m = (top + low) / 2
    edge = [(x, m - (low - top) / 2 * c) for x, c in w]
    other = [(x, m + (low - top) / 2 * c) for x, c in w]
    k = next(i for i, (_, c) in enumerate(w) if c <= 0)
    s.poly(edge[:k + 1] + other[:k + 1][::-1], '#ffffff', None), s.poly(edge[k:] + other[k:][::-1], PALE, None)
    s.curve(edge, BLUE, 3.5), s.curve(other, INK, 2.5)
    s.line(a, top, a, low, INK, 2), s.line(b, top, b, low, INK, 2)
    s.text(450, 190, t['half'], size=15)
    return s


def shadow(t, num):
    s = Sheet(700, 330)
    x0, y0, u = 62, 150, 9.2
    far = x0 + 60 * u
    s.poly([(x0, y0), (far, y0 - 7.5 * u), (far, y0 + 7.5 * u)], '#eceae4', None)
    s.poly([(x0, y0), (x0 + 20 * u, y0 - 2.5 * u), (x0 + 20 * u, y0 + 2.5 * u)], '#fbeecb', None)
    for d in (-1, 1):
        s.line(x0, y0, far, y0 + d * 7.5 * u, ORANGE, 2.2)
        s.line(x0, y0, x0 + 11 * u, y0 + d * 5 * u, ORANGE, 1.2, '5 5')
    s.dot(x0, y0, ORANGE, 9), s.text(x0, y0 + 34, t['lamp'])
    s.line(x0 + 20 * u, y0 - 2.5 * u, x0 + 20 * u, y0 + 2.5 * u, INK, 6), s.text(x0 + 20 * u, y0 - 60, t['card'])
    s.line(x0 + 40 * u, 46, x0 + 40 * u, 256, GREY, 2.5, '7 5'), s.line(far, 46, far, 256, INK, 5)
    s.text(x0 + 40 * u, 34, t['wall'] + ' 1'), s.text(far, 34, t['wall'] + ' 2')
    s.text(x0 + 40 * u - 10, y0 + 6, t['shade'], at='end', size=15), s.text(far - 10, y0 + 6, t['shade'], at='end', size=15)
    for d, y in ((20, 270), (40, 292), (60, 314)):
        s.line(x0, y, x0 + d * u, y, INK, 1.5), s.line(x0, y - 6, x0, y + 6, INK, 1.5), s.line(x0 + d * u, y - 6, x0 + d * u, y + 6, INK, 1.5)
        s.text(x0 + d * u + 10, y + 5, f'{d} {t["cm"]}', at='start', size=15)
    return s


def land(t, num):
    s = Sheet(700, 360)
    u, x0, y0 = 66, 218, 40
    for i, c in enumerate('ABCD'):
        s.text(x0 + (i + .5) * u, y0 + 4 * u + 24, c, bold=True)
        s.text(x0 - 16, y0 + (3.5 - i) * u + 6, str(i + 1), bold=True)
        for j in range(4):
            s.rect(x0 + i * u, y0 + j * u, u, u, '#ffffff', GREY, 1.5), s.text(x0 + (i + .5) * u, y0 + (j + .5) * u + 8, '?', GREY, size=22)
    assert out(LAND, *SKINS[1]) == 0 and SKINS[1] == ('A1', 'B4')
    s.rect(x0 + 3, y0 + 3, 2 * u - 6, 4 * u - 6, ORANGE, ORANGE, 5, 10, .12), s.rect(x0 + 3, y0 + 3, 2 * u - 6, 4 * u - 6, 'none', ORANGE, 5, 10)
    s.text(x0 + 2 * u, 24, t['north'], size=15), s.text(x0 + 2 * u, 350, t['south'], size=15)
    s.text(x0 - 40, y0 + 2 * u + 6, t['west'], at='end', size=15), s.text(x0 + 4 * u + 16, y0 + 2 * u + 6, t['east'], at='start', size=15)
    s.text(x0 - 40, y0 + .6 * u, t['given'], ORANGE, 'end', 15, True)
    return s


def rim(t, num):
    s = Sheet(700, 330)
    x0, y0, r = 160, 150, 120
    for k in range(24, 0, -1):
        c = curl((k - .5) / 24)
        s.add(f'<circle cx="{x0}" cy="{y0}" r="{r * k / 24:.1f}" fill="#ffffff"/>', f'<circle cx="{x0}" cy="{y0}" r="{r * k / 24:.1f}" fill="{BLUE if c > 0 else ORANGE}" fill-opacity="{.12 + .3 * abs(c):.2f}"/>')
    s.ring(x0, y0, r, None, INK, 3, '')
    s.rect(70, 290, 16, 16, BLUE, INK, 1, opacity=.6), s.text(92, 304, t['plus'], at='start', size=15)
    s.rect(182, 290, 16, 16, ORANGE, INK, 1, opacity=.6), s.text(204, 304, t['minus'], at='start', size=15)
    p0, w, u = (370, 150), 280, 54
    def p(a, v):
        return p0[0] + w * a, p0[1] - u * v
    zero = .5**.5
    s.poly([p(0, 0)] + [p(zero * k / 40, curl(zero * k / 40)) for k in range(41)], BLUE, None, opacity=.25)
    s.poly([p(zero, 0)] + [p(zero + (1 - zero) * k / 40, curl(zero + (1 - zero) * k / 40)) for k in range(41)] + [p(1, 0)], ORANGE, None, opacity=.35)
    s.line(*p(0, 0), *p(1.06, 0), INK, 2), s.line(*p(0, -2.2), *p(0, 2.3), INK, 2)
    s.curve([p(k / 80, curl(k / 80)) for k in range(81)], INK, 3.5)
    for v in (-2, -1, 1, 2):
        s.line(p0[0] - 5, p(0, v)[1], p0[0] + 5, p(0, v)[1], INK, 2), s.text(p0[0] - 12, p(0, v)[1] + 6, num(v, 0), at='end', size=15)
    s.text(p0[0] - 12, p0[1] + 6, '0', at='end', size=15), s.text(p0[0] + 12, p(0, 2.3)[1] + 4, t['curl'], at='start', bold=True)
    x, y = p(zero, 0)
    s.dot(x, y, INK, 5), s.text(x + 8, y - 12, num(zero, 2), at='start', size=15)
    s.line(*p(1, -2.2), *p(1, .1), GREY, 1.5, '5 5')
    s.text(p0[0], 304, t['middle'], size=15), s.text(p(1, 0)[0], 304, t['rim'], size=15)
    return s


def laws(t, num):
    s = Sheet(700, 226)
    s.add('<g transform="translate(0 -62)">')
    path = [(28 + 1.24 * k, 190 - 78 * (1 - cos(pi * k / 100)) / 2 - 16 * sin(pi * k / 50)) for k in range(101)]
    s.poly(path + [(152, 206), (28, 206)], '#e4ecd6', None)
    s.curve(path, BLUE, 5), s.dot(*path[0], ORANGE, 8), s.dot(*path[-1], ORANGE, 8)
    q = Space(206, 192, 92, az=18, el=34)
    s.poly([q(0, 0), q(1, 0), q(1, 1), q(0, 1)], BLUE, None, opacity=.25)
    s.line(*q(0, .33), *q(0, 0), ORANGE, 4.5)
    way(s, [q(*v) for v in [(k / 10, 0) for k in range(10)] + [(1, k / 10) for k in range(10)] + [(1 - k / 10, 1) for k in range(10)] + [(0, 1 - k / 10) for k in range(8)]], ORANGE, 4.5, 14)
    h = Space(436, 172, 62, az=0, el=26)
    s.poly([h(cos(a), sin(a)) for a in CIRCLE[36:]] + [h(cos(a), 0, 1.35 * sin(a)) for a in CIRCLE[:37]], BLUE, None, opacity=.25)
    for c in (30, 60, 90, 120, 150):
        s.curve([h(cos(radians(c)) * cos(radians(b)), -sin(radians(b)) * .9, 1.35 * sin(radians(c)) * cos(radians(b))) for b in range(0, 91, 5)], BLUE, 1.4)
    for b in (.35, .7, 1, 1.2):
        w = (1 - (b / 1.35)**2)**.5
        s.curve([h(w * cos(a), w * sin(a), b) for a in CIRCLE[36:]], BLUE, 1.4)
    s.curve([h(cos(a), 0, 1.35 * sin(a)) for a in CIRCLE[:37]], BLUE, 2)
    way(s, [h(cos(a), sin(a)) for a in CIRCLE[40:] + [v + 2 * pi for v in CIRCLE[1:41]]], ORANGE, 4.5, 14)
    b = Space(562, 190, 78, az=28, el=24)
    for wall in ([(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]):
        s.poly([b(*v) for v in wall], ORANGE, None, opacity=.35), s.poly([b(*v) for v in wall], 'none', ORANGE, 4.5)
    for v, d in (((.5, 0, .5), (0, -.55, 0)), ((1, .5, .5), (.42, 0, 0)), ((.5, .5, 1), (0, 0, .42))):
        s.arrow(*b(*v), *b(*[i + j for i, j in zip(v, d, strict=True)]), INK, 3, head=10)
    for x, name, edge in zip((90, 262, 436, 612), t['laws'], t['edges'], strict=True):
        s.text(x, 248, name, BLUE, bold=True), s.text(x, 272, edge, ORANGE, bold=True)
    s.add('</g>')
    return s


def draw(lang, t, num):
    for i, make in enumerate((table, bowl, strip, shadow, land, rim, laws)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
