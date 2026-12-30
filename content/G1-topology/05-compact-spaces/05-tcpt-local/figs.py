"""The seven pictures of G1 5.5: the ribbon, the hole, the knot, the lamp, four worlds, three knots and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DIGITS, bead

GREEN = '#3f8f5b'
TEXT = {
    'en': dict(
        east='east', west='west', room='room', case='goes into the suitcase', hole='a hole', zoom='50 times larger', bites='bites at fractions', knot='the knot', rug='one rug over the knot', bare='left bare: from -10 to 10',
        lamp='lamp', place='its place on the line', bead='bead', plus='and one point',
        worlds=['string without its ends', 'string with one end', 'the plane', 'street of houses'], become=['circle', 'string with both ends', 'surface of a ball', '1, 1/2, 1/3, ... and 0'],
        three=[('The line', 'kept apart'), ('The fractions', 'the rugs always meet'), ('String with both ends', 'alone')],
        road=[('Hand luggage', 'room and a suitcase'), ('The fractions', 'a hole in each pocket'), ('The knot', 'one more point'),
              ('Its rugs', 'leave a compact piece'), ('The lamp', 'a line is a ring'), ('A good knot', 'keeps its distance')],
        titles=['A wall with two windows. A ribbon hangs out of both. The piece from 2 to 4 is marked, with the resident at 3',
                'A row of fractions with a hole at the square root of 2. Bites at 1.4, 1.41, 1.414 and 1.4142 come near to the hole',
                'The line with its two sides led up to a knot. A dashed rug covers the knot and both sides beyond 10 and -10',
                'A ring across a line with a lamp at the top. Rays from the lamp through beads at the places 0, 1, 2, 3 and -2',
                'Four worlds above and what they become with one more point below',
                'Three knots: on a ring with two rugs that do not meet, over the fractions with a rug that leaves only single places bare and meets the other rug, and alone beside a string']),
    'vi': dict(
        east='đông', west='tây', room='chỗ trống', case='vào được vali', hole='lỗ thủng', zoom='phóng to 50 lần', bites='miếng cắn ở các phân số', knot='nút thắt', rug='một tấm thảm phủ nút thắt', bare='để hở: từ -10 đến 10',
        lamp='đèn', place='chỗ của hạt trên đường thẳng', bead='hạt cườm', plus='thêm một điểm',
        worlds=['dây mất hai đầu', 'dây còn một đầu', 'mặt phẳng', 'dãy nhà'], become=['đường tròn', 'dây đủ hai đầu', 'mặt quả cầu', '1, 1/2, 1/3, ... và 0'],
        three=[('Đường thẳng', 'giữ được khoảng cách'), ('Các phân số', 'thảm luôn chồng nhau'), ('Dây đủ hai đầu', 'ở một mình')],
        road=[('Hành lý xách tay', 'chỗ trống và vali'), ('Các phân số', 'túi nào cũng thủng'), ('Nút thắt', 'thêm một điểm'),
              ('Thảm của nút thắt', 'để hở phần compact'), ('Ngọn đèn', 'đường thẳng là vòng'), ('Nút thắt tốt', 'giữ khoảng cách')],
        titles=['Bức tường có hai cửa sổ. Dải ruy băng thò ra ngoài cả hai. Đoạn từ 2 đến 4 được đánh dấu, cư dân ở số 3',
                'Dãy phân số có lỗ thủng ở căn bậc hai của 2. Các miếng cắn ở 1,4; 1,41; 1,414 và 1,4142 tới gần lỗ',
                'Đường thẳng có hai phía dẫn lên một nút thắt. Tấm thảm nét đứt phủ nút thắt và cả hai phía ngoài 10 và -10',
                'Chiếc vòng cắt ngang đường thẳng, trên đỉnh có đèn. Các tia từ đèn qua hạt cườm tới những chỗ 0, 1, 2, 3 và -2',
                'Bốn thế giới ở trên và những gì chúng trở thành khi thêm một điểm ở dưới',
                'Ba nút thắt: trên vòng với hai tấm thảm không chồng nhau, giữa các phân số với một tấm chỉ để hở vài chỗ lẻ và chồng lên tấm kia, và một mình cạnh sợi dây']),
}


def end(s, x, y, there, colour=INK):
    """The end of a string: a full dot if it belongs to the string, an empty one if not."""
    s.dot(x, y, colour, 7)
    if not there:
        s.dot(x, y, '#fff', 4.5)


def knot(s, x, y, r=9):
    s.dot(x, y, ORANGE, r)
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.8"/>')


def window(t, num):
    s = Sheet(700, 330)
    s.rect(90, 14, 520, 270, SAND, GREY, 1.5)
    for x, name in ((90, t['west']), (520, t['east'])):
        s.rect(x, 70, 90, 120, '#dcebf5', INK, 2.5)
        s.line(x + 45, 70, x + 45, 190, INK, 1.5)
        s.text(x + 45, 58, name, size=15)
    y = 168
    s.path(f'M8 {y + 62}C40 {y + 60} 60 {y + 8} 104 {y}H596C640 {y + 8} 660 {y + 60} 692 {y + 62}', 'none', '#c9566b', 13)
    def at(v):
        return 350 + 74 * (v - 3)
    for v in range(1, 6):
        s.line(at(v), y - 7, at(v), y + 7, INK, 2)
        s.text(at(v), y + 30, str(v), bold=v == 3)
    s.rect(at(2), y - 6, at(4) - at(2), 12, ORANGE, INK, 2)
    s.line(at(2), y - 14, at(2), y + 14, INK, 4)
    s.line(at(4), y - 14, at(4), y + 14, INK, 4)
    s.add(kit.person(('dealer', dict(coat='#3f8f5b')), 350, y - 7, .62, 1, 60))
    for side in (-1, 1):
        s.arrow(350 + 18 * side, y - 32, 350 + 66 * side, y - 32, GREY, 2)
        s.text(350 + 22 * side, y - 42, t['room'], at='start' if side > 0 else 'end', size=15)
    s.path(f'M{at(2)} {y + 40}V{y + 50}H{at(4)}V{y + 40}', 'none', INK, 2)
    s.text(350, y + 74, t['case'], bold=True)
    s.line(20, 284, 680, 284, INK, 2)
    return s


def hole(t, num):
    s = Sheet(700, 300)
    root = 2 ** .5
    for y, left, scale, bites, digits in ((86, 1.4, 28000, DIGITS[:2], 2), (218, 1.414, 1400000, DIGITS[2:], 4)):
        x0 = 90 if digits == 2 else 190
        def at(v, x0=x0, left=left, scale=scale):
            return x0 + scale * (float(v) - left)
        hx = at(root)
        for k in range(-20, 70):
            if 24 < x0 + 10 * k < 676 and abs(x0 + 10 * k - hx) > 9:
                s.dot(x0 + 10 * k, y, GREY, 2.6)
        s.add(f'<circle cx="{hx:.1f}" cy="{y}" r="8" fill="#fff" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>')
        s.text(hx + 12, y - 40, '√2: ' + t['hole'], bold=True, at='start')
        s.arrow(hx + 8, y - 36, hx + 2, y - 12, GREY, 2)
        for k, v in enumerate(bites):
            s.add(f'<circle cx="{at(v):.1f}" cy="{y}" r="6" fill="{ORANGE}" stroke="{INK}" stroke-width="1.6"/>')
            s.text(at(v) + 8, y + 27, num(float(v), digits - (k == 0)), size=15, at='end')
        a, b = (at(v) for v in bites)
        s.path(f'M{a} {y - 14}Q{(a + b) / 2} {y - 56} {b - 4} {y - 14}', 'none', ORANGE, 2)
    s.line(490 - 4, 98, 40, 194, PALE, 2)
    s.line(490 + 4, 98, 660, 194, PALE, 2)
    s.text(660, 250, t['zoom'], at='end', size=14)
    s.text(350, 284, t['bites'], bold=True)
    return s


def tie(t, num):
    s = Sheet(700, 312)
    y, u = 220, 22
    side = 'M{a} 220H{b}C{c} 220 {d} 60 350 60'
    for k in (1, -1):
        s.path(side.format(a=350 + 10 * u * k, b=350 + 13 * u * k, c=350 + 15.8 * u * k, d=350 + 12 * u * k), 'none', BLUE, 34, 1, 'stroke-opacity=".2"')
        s.path(side.format(a=350 + 10 * u * k, b=350 + 13 * u * k, c=350 + 15.8 * u * k, d=350 + 12 * u * k), 'none', GREY, 2.5, 1, 'stroke-dasharray="3 6"')
        s.line(350 + 10 * u * k, y - 19, 350 + 10 * u * k, y + 19, INK, 2.2, '5 4')
        s.line(350, y, 350 + 13 * u * k, y, INK, 5)
        for v in (11, 12, 13):
            s.add(f'<circle cx="{350 + v * u * k}" cy="{y}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    knot(s, 350, 60, 11)
    for v in (-10, -5, 0, 5, 10):
        s.line(350 + v * u, y - 7, 350 + v * u, y + 7, INK, 2)
        s.text(350 + v * u, y + 42, str(v).replace('-', '−'), size=15)
    s.text(350, 30, t['knot'] + ' ∞', bold=True)
    s.text(350, 112, t['rug'], bold=True, colour=BLUE)
    s.text(350, 296, t['bare'].replace('-', '−'), size=15)
    s.path(f'M{350 - 10 * u} {y + 50}V{y + 58}H{350 + 10 * u}V{y + 50}', 'none', INK, 1.5)
    return s


def lamp(t, num):
    s = Sheet(700, 300)
    cx, cy, u = 330, 158, 104
    s.line(16, cy, 684, cy, INK, 3)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{u}" fill="none" stroke="{BLUE}" stroke-width="5"/>')
    for v in (0, 1, 2, 3, -2):
        x, y = (float(q) for q in bead(v))
        far = (cx + u * v, cy) if abs(v) >= 1 else (cx, cy + u)
        s.line(cx, cy - u, *far, ORANGE, 1.6)
        s.dot(cx + u * x, cy - u * y, BLUE, 7.5)
        if v != 1:
            s.line(cx + u * v, cy - 7, cx + u * v, cy + 7, INK, 3)
        s.text(cx + u * v + (12 if v in (0, 1) else 0), cy + 26, str(v).replace('-', '−'), bold=True, at='start' if v in (0, 1) else 'middle')
    knot(s, cx, cy - u, 11)
    s.text(cx - 18, cy - u - 12, t['lamp'] + ' = ∞', bold=True, at='end')
    s.text(cx + 122, cy - 88, t['bead'], at='start', size=15)
    s.arrow(cx + 118, cy - 92, cx + 94, cy - 68, GREY, 1.8)
    s.text(676, cy + 60, t['place'], at='end', size=15)
    s.arrow(cx + 2 * u, cy + 46, cx + 2 * u, cy + 32, GREY, 1.8)
    s.arrow(640, cy, 690, cy, INK, 3)
    s.arrow(60, cy, 10, cy, INK, 3)
    return s


def worlds(t, num):
    s = Sheet(700, 330)
    top, low = 66, 214
    for i, (old, new) in enumerate(zip(t['worlds'], t['become'], strict=True)):
        cx = 88 + 175 * i
        s.text(cx, 132, old, size=15)
        s.text(cx, 310, new, bold=True, size=15)
        s.arrow(cx, 142, cx, 164, ORANGE, 2.5)
        if i < 2:
            s.line(cx - 56, top, cx + 56, top, BLUE, 5)
            end(s, cx - 56, top, i == 1)
            end(s, cx + 56, top, False)
        elif i == 2:
            s.poly([(cx - 74, top + 32), (cx + 40, top + 32), (cx + 74, top - 32), (cx - 40, top - 32)], BLUE, None, opacity=.22)
            for k in (-1, 0, 1):
                s.arrow(cx + 34 * k, top - 22 * k + 0, cx + 34 * k + (50 if k > 0 else -50 if k < 0 else 0), top - 22 * k, BLUE, 1.6) if k else None
            s.dot(cx, top, INK, 3)
        if i == 0:
            s.add(f'<circle cx="{cx}" cy="{low + 16}" r="46" fill="none" stroke="{BLUE}" stroke-width="5"/>')
            knot(s, cx, low - 30)
        elif i == 1:
            s.line(cx - 56, low + 16, cx + 56, low + 16, BLUE, 5)
            end(s, cx - 56, low + 16, True)
            knot(s, cx + 56, low + 16)
        elif i == 2:
            s.add(f'<circle cx="{cx}" cy="{low + 16}" r="46" fill="{BLUE}" fill-opacity=".22" stroke="{BLUE}" stroke-width="2.5"/>')
            s.add(f'<ellipse cx="{cx}" cy="{low + 16}" rx="46" ry="13" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
            knot(s, cx, low - 30)
        else:
            for k in range(1, 5):
                x = cx - 82 + 34 * k
                s.poly([(x - 9, top + 12), (x - 9, top - 4), (x, top - 14), (x + 9, top - 4), (x + 9, top + 12)], SAND, INK, 1.6)
                s.text(x, top + 32, str(k), size=14)
            s.text(cx + 76, top + 8, '...', size=18)
            for k in range(1, 40):
                s.dot(cx - 66 + 132 / k, low + 16, BLUE, 6 if k < 4 else 4 if k < 8 else 2.5)
            knot(s, cx - 66, low + 16)
            for k, name in ((1, '1'), (2, '1/2'), (3, '1/3')):
                s.text(cx - 66 + 132 / k, low + 42, name, size=14)
            s.text(cx - 66, low + 42, '0', size=14)
    return s


def three(t, num):
    s = Sheet(700, 276)
    for i, (head, below) in enumerate(t['three']):
        cx = 120 + 230 * i
        s.text(cx, 28, head, bold=True)
        s.text(cx, 262, below, size=15)
    cx, cy, r = 120, 148, 64
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLUE}" stroke-width="4"/>')
    for mid, wide, colour in ((-pi / 2, .7, ORANGE), (.9, .45, GREEN)):
        ps = [(cx + r * cos(mid + wide * k / 20), cy + r * sin(mid + wide * k / 20)) for k in range(-20, 21)]
        outer = [(cx + (r + 13) * (x - cx) / r, cy + (r + 13) * (y - cy) / r) for x, y in ps]
        inner = [(cx + (r - 13) * (x - cx) / r, cy + (r - 13) * (y - cy) / r) for x, y in ps]
        s.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in outer + inner[::-1]) + 'Z', colour, INK, 1.8, .28, 'stroke-dasharray="5 4"')
    knot(s, cx, cy - r)
    s.dot(cx + r * cos(.9), cy + r * sin(.9), GREEN, 7)
    cx = 350
    for k in range(-10, 11):
        s.dot(cx + 9.5 * k, 190, GREY, 2.8)
    s.dot(cx - 28.5, 190, GREEN, 5.5)
    knot(s, cx, 82)
    s.path(f'M{cx - 72} 160H{cx + 14}V220H{cx - 72}Z', GREEN, INK, 1.8, .28, 'stroke-dasharray="5 4"')
    holes = ''.join(f'M{cx + 9.5 * k - 8} 190a8 8 0 1 0 16 0a8 8 0 1 0 -16 0Z' for k in (-3, 3, 7))
    s.path(f'M{cx - 18} 66H{cx + 18}C{cx + 26} 130 {cx + 104} 140 {cx + 104} 206H{cx - 104}C{cx - 104} 140 {cx - 26} 130 {cx - 18} 66Z{holes}', ORANGE, INK, 1.8, .28, 'fill-rule="evenodd" stroke-dasharray="5 4"')
    cx = 580
    s.line(cx - 70, 190, cx + 70, 190, BLUE, 5)
    for x in (cx - 70, cx + 70):
        end(s, x, 190, True)
    knot(s, cx, 96)
    s.ring(cx, 96, 26, colour=INK, width=1.8, dash='5 4')
    s.add(f'<circle cx="{cx}" cy="96" r="26" fill="{ORANGE}" fill-opacity=".28"/>')
    s.line(236, 44, 236, 240, PALE, 1.5)
    s.line(466, 44, 466, 240, PALE, 1.5)
    return s


def way(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    titles = [*t['titles'], ' '.join(a for a, _ in t['road'])]
    for i, (picture, title) in enumerate(zip((window, hole, tie, lamp, worlds, three, way), titles, strict=True), 1):
        picture(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
