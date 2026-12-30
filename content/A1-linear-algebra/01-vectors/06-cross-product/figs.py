"""The seven pictures of A1 1.6: the table, the hand and the screw, the third arrow, the mat, the box, the door, the way."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import DOOR, U, V, W, cross, dot

WALL, WOOD, SKIN, GREEN, STEEL = '#efe3cc', '#9a7b4f', '#f0c8a0', '#3b7d4f', '#8b949b'
TEXT = {
    'en': dict(
        c=',', d='.', against=['against the clock', 'thumb up'], out=['against the clock', 'the screw comes out'], into=['with the clock', 'the screw goes in'], mat='area 6', base='base 2', height='height 3', high='height 2', none='area 0',
        volume='volume 6 · 2 = 12', torque='torque', hinge='hinge', knob='handle', door=['at the handle', 'close to the hinge', 'close to the hinge', 'towards the hinge'], up='up', down='down', top='table top',
        road=[('A screw', 'a turn has a side'), ('A third arrow', 'at right angles'), ('Its length', 'the area of the mat'), ('A box', 'the triple product'), ('A door', 'torque')],
        titles=['Oliver kneels on the table with a screwdriver, the professor lies under it and holds the leg, and the cat sits in the window', 'A right hand with the thumb up, a screw that turns against the clock and comes out, a screw that turns with the clock and goes in',
                'On the table top lie u = (2, 0, 0) and v = (1, 3, 0); u x v = (0, 0, 6) stands up and v x u = (0, 0, -6) points down', 'A parallelogram with base 2, height 3 and area 6, and beside it two parallel arrows with area 0',
                'A crooked box on a mat of area 6 with height 2 and volume 12', 'Four doors from above: 10 newtons at the handle, 10 and 80 newtons close to the hinge, 10 newtons towards the hinge, with the torques 8, 1, 8 and 0', 'Five steps: a screw, a third arrow, its length, a box, a door']),
    'vi': dict(
        c=';', d=',', against=['ngược chiều kim đồng hồ', 'ngón cái chỉ lên'], out=['ngược chiều kim đồng hồ', 'đinh vít trồi lên'], into=['theo chiều kim đồng hồ', 'đinh vít đi xuống'], mat='diện tích 6', base='đáy 2', height='cao 3', high='cao 2', none='diện tích 0',
        volume='thể tích 6 · 2 = 12', torque='mômen lực', hinge='bản lề', knob='tay nắm', door=['ở tay nắm', 'sát bản lề', 'sát bản lề', 'hướng về bản lề'], up='lên', down='xuống', top='mặt bàn',
        road=[('Đinh vít', 'xoay chiều nào, đi phía ấy'), ('Mũi tên thứ ba', 'vuông góc với cả hai'), ('Độ dài', 'diện tích tấm thảm'), ('Chiếc hộp', 'tích hỗn tạp'), ('Cánh cửa', 'mômen lực')],
        titles=['Oliver quỳ trên bàn cầm tuốc nơ vít, giáo sư nằm dưới gầm giữ chân bàn, còn con mèo ngồi ở cửa sổ', 'Bàn tay phải với ngón cái chỉ lên, đinh vít xoay ngược chiều kim đồng hồ thì trồi lên, xoay theo chiều kim đồng hồ thì ăn xuống',
                'Trên mặt bàn có u = (2; 0; 0) và v = (1; 3; 0); u x v = (0; 0; 6) đứng thẳng lên và v x u = (0; 0; -6) chỉ xuống', 'Hình bình hành có đáy 2, chiều cao 3, diện tích 6, bên cạnh là hai mũi tên cùng phương có diện tích 0',
                'Chiếc hộp xiên trên tấm thảm diện tích 6, cao 2, thể tích 12', 'Bốn cánh cửa nhìn từ trên xuống: đẩy 10 niutơn ở tay nắm, 10 rồi 80 niutơn sát bản lề, 10 niutơn về phía bản lề, với mômen lực 8, 1, 8 và 0', 'Năm bước: đinh vít, mũi tên thứ ba, độ dài, chiếc hộp, cánh cửa']),
}


def pair(t, v):
    return '(' + (t['c'] + ' ').join(str(x).replace('-', '−') for x in v) + ')'


def turn(s, x, y, rx, ry, colour, against=True):
    """A flat circle seen from the side, with an arrow head; against the clock when one looks from above."""
    a, b = (215, -20) if against else (-35, 200)
    n = 40
    pts = [(x + rx * cos(radians(a + (b - a) * k / n)), y + ry * sin(radians(a + (b - a) * k / n))) for k in range(n + 1)]
    s.curve(pts[:-3], colour, 4)
    (x1, y1), (x2, y2) = pts[-5], pts[-1]
    k = hypot(x2 - x1, y2 - y1)
    c, d = (x2 - x1) / k, (y2 - y1) / k
    s.poly([(x2 + 6 * c, y2 + 6 * d), (x2 - 9 * c - 8 * d, y2 - 9 * d + 8 * c), (x2 - 9 * c + 8 * d, y2 - 9 * d - 8 * c)], colour)


def screw(s, x, y, deep):
    """A wood screw; (x, y) is the middle of the wood surface, deep is the length of the screw in the wood."""
    top = y + deep - 118
    s.rect(x - 7, top + 16, 14, 84, STEEL, INK, 1.2)
    s.poly([(x - 7, top + 100), (x + 7, top + 100), (x, top + 118)], STEEL, INK, 1.2)
    for k in range(7):
        s.line(x - 10, top + 34 + 12 * k, x + 10, top + 26 + 12 * k, INK, 2)
    s.poly([(x - 21, top), (x + 21, top), (x + 8, top + 16), (x - 8, top + 16)], STEEL, INK, 1.5)
    s.rect(x - 4, top - 1, 8, 5, INK)


def table(t, num):
    s = Sheet(700, 410)
    s.rect(0, 0, 700, 410, WALL)
    s.rect(0, 336, 700, 74, '#c9a26b')
    s.rect(545, 70, 120, 130, '#dfeef7', INK, 3)
    s.line(605, 70, 605, 200, INK, 2)
    s.rect(533, 200, 144, 10, '#b18d5c', INK, 2)
    for x, lean in ((160, 0), (400, 9)):
        s.add(f'<g transform="rotate({lean} {x} 212)"><path d="M{x - 9} 212L{x - 7} 356H{x + 7}L{x + 9} 212Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/></g>')
    s.rect(112, 196, 350, 18, '#b18d5c', INK, 2, 3)
    s.add(f'<g transform="translate(296 372) rotate(90)">{kit.person("abel", 0, 0, .86, -1, 12)}</g>')
    # the screw is nearly out of the table top
    s.rect(397, 168, 7, 28, STEEL, INK, 1.2)
    s.poly([(397, 196), (404, 196), (404, 224), (400, 234), (397, 224)], STEEL, INK, 1.2)
    s.poly([(391, 160), (410, 160), (404, 168), (397, 168)], STEEL, INK, 1.2)
    s.line(400, 159, 400, 132, STEEL, 5)
    s.rect(394, 104, 13, 30, '#c0392b', INK, 1.2, 4)
    s.add('<clipPath id="knee"><rect x="250" y="20" width="200" height="172"/></clipPath>', f'<g clip-path="url(#knee)">{kit.person("oliver", 362, 214, .95, 1, -2)}</g>')
    s.line(368, 188, 326, 189, '#4a4a55', 9)
    turn(s, 400, 88, 26, 8, ORANGE)
    s.path('M150 196V178Q150 170 158 168V162H172V168Q180 170 180 178V196Z', '#3a6a57', INK, 1.5)
    s.path('M196 196V178Q196 170 204 168V162H218V168Q226 170 226 178V196Z', '#3a6a57', INK, 1.5)
    s.path('M240 196Q230 168 256 164Q284 168 274 196Z', '#4f7fb0', INK, 1.5)
    s.path('M274 184Q290 184 290 170', stroke='#4f7fb0', width=5)
    s.add(kit.person('alice', 62, 366, .95, 1, -20))
    s.add(kit.cat(612, 200, 1, INK, 1))
    return s


def hand(t, num):
    s = Sheet(700, 352)
    x, y = 120, 190
    # the sleeve, the wrist and the hand: a right hand that shows its fingers
    s.rect(x + 66, y - 24, 46, 62, '#2f6f8f', INK, 2, 5)
    s.rect(x + 20, y - 18, 60, 50, SKIN, INK, 2, 10)
    s.path(f'M{x + 2} {y - 26}L{x + 6} {y - 88}Q{x + 16} {y - 102} {x + 26} {y - 88}L{x + 32} {y - 20}Z', SKIN, INK, 2)
    for k in range(4):
        s.rect(x - 40, y - 34 + 18 * k, 78 - 5 * k, 19, SKIN, INK, 2, 9)
    turn(s, x + 8, y + 72, 74, 18, ORANGE)
    s.arrow(x - 60, y - 20, x - 60, y - 96, BLUE, 5, head=16)
    for cx, deep, against in ((350, 42, True), (586, 82, False)):
        s.rect(cx - 74, 196, 148, 98, '#d9b67c', INK, 2, 4)
        screw(s, cx, 196, deep)
        s.rect(cx - 6, 197, 12, deep - 14, '#b98f50', opacity=.55)
        turn(s, cx, 196 + deep - 118 - 22, 46, 12, ORANGE, against)
        if against:
            s.arrow(cx + 92, 190, cx + 92, 110, BLUE, 5, head=16)
        else:
            s.arrow(cx + 92, 110, cx + 92, 190, BLUE, 5, head=16)
    for cx, words in ((130, t['against']), (350, t['out']), (586, t['into'])):
        s.text(cx, 318, words[0], ORANGE, bold=True, size=15)
        s.text(cx, 340, words[1], BLUE, bold=True, size=15)
    return s


def third(t, num):
    s = Sheet(700, 480)

    def at(x, y, z):
        return 290 + 62 * x + 36 * y, 246 - 31 * z - 28 * y
    down, up = cross(V, U), cross(U, V)
    s.arrow(*at(0, 0, 0), *at(*down), GREY, 5, '9 6', head=17)
    s.poly([at(-2, -1.7, 0), at(3.4, -1.7, 0), at(3.4, 4.3, 0), at(-2, 4.3, 0)], '#e7d3ab', INK, 1.5, .93)
    s.text(at(-1.6, -1.3, 0)[0], at(-1.6, -1.3, 0)[1], t['top'], at='start', size=15)
    s.poly([at(0, 0, 0), at(*U), at(3, 3, 0), at(*V)], '#ffffff', ORANGE, 1.5, .75)
    s.text(at(1.5, 1.5, 0)[0], at(1.5, 1.5, 0)[1] + 6, t['mat'], bold=True, size=15)
    s.arrow(*at(0, 0, 0), *at(*U), BLUE, 5, head=17)
    s.arrow(*at(0, 0, 0), *at(*V), ORANGE, 5, head=17)
    s.arrow(*at(0, 0, 0), *at(*up), GREEN, 6, head=19)
    s.dot(*at(0, 0, 0), INK, 6)
    s.text(at(*U)[0] - 4, at(*U)[1] + 24, 'u = ' + pair(t, U), BLUE, at='middle', bold=True, size=17)
    s.text(at(*V)[0] + 6, at(*V)[1] - 12, 'v = ' + pair(t, V), ORANGE, at='start', bold=True, size=17)
    s.text(at(*up)[0] + 16, at(*up)[1] + 14, 'u × v = ' + pair(t, up), GREEN, at='start', bold=True, size=18)
    s.text(at(*down)[0] + 16, at(*down)[1] - 4, 'v × u = ' + pair(t, down), '#555555', at='start', bold=True, size=18)
    return s


def mat(t, num):
    s = Sheet(700, 290)
    k, x, y = 66, 90, 236

    def at(a, b):
        return x + k * a, y - k * b
    s.poly([at(0, 0), at(2, 0), at(3, 3), at(1, 3)], '#f6d9bd', opacity=.8)
    s.line(*at(2, 0), *at(3, 3), GREY, 1.5)
    s.line(*at(1, 3), *at(3, 3), GREY, 1.5)
    s.line(*at(1, 3), *at(1, 0), INK, 2, '6 5')
    s.poly([(x + k - 12, y), (x + k - 12, y - 12), (x + k, y - 12)], stroke=INK, width=1.5, closed=False)
    s.arrow(*at(0, 0), *at(2, 0), BLUE, 5, head=16)
    s.arrow(*at(0, 0), *at(1, 3), ORANGE, 5, head=16)
    s.arc(x, y, 32, 0, 71.6, INK, 1.5)
    s.text(x + 13, y - 9, 'θ', size=16)
    s.text(at(1, 0)[0], y + 28, t['base'], BLUE, bold=True)
    s.text(at(1, 1.6)[0] + 8, at(1, 1.6)[1], t['height'], at='start', bold=True)
    s.text(at(2.1, 2.5)[0], at(2.1, 2.5)[1], t['mat'], bold=True)
    s.text(at(.3, 1.7)[0] - 14, at(.3, 1.7)[1], 'v', ORANGE, bold=True, size=18)
    s.text(at(2, 0)[0] + 16, y + 6, 'u', BLUE, bold=True, size=18)
    s.arrow(420, 160, 552, 160, BLUE, 5, head=16)
    s.arrow(420, 148, 640, 148, ORANGE, 5, head=16)
    s.text(655, 154, 'v', ORANGE, bold=True, size=18)
    s.text(566, 178, 'u', BLUE, bold=True, size=18)
    s.dot(416, 154, INK, 6)
    s.text(530, 214, t['none'], bold=True)
    return s


def box(t, num):
    s = Sheet(700, 340)

    def at(x, y, z):
        return 190 + 84 * x + 40 * y, 300 - 78 * z - 32 * y

    def plus(*vs):
        return tuple(sum(c) for c in zip(*vs, strict=True))
    O = (0, 0, 0)
    s.poly([at(*O), at(*U), at(*plus(U, V)), at(*V)], '#f6d9bd')
    for a, b in ((V, plus(V, W)), (V, plus(U, V)), (O, V)):
        s.line(*at(*a), *at(*b), GREY, 1.5, '5 5')
    s.poly([at(*W), at(*plus(U, W)), at(*plus(U, V, W)), at(*plus(V, W))], '#dcebf6', INK, 1.8, .85)
    s.line(*at(*U), *at(*plus(U, W)), INK, 1.8)
    s.line(*at(*U), *at(*plus(U, V)), INK, 1.8)
    s.line(*at(*plus(U, V)), *at(*plus(U, V, W)), INK, 1.8)
    foot = (W[0], W[1], 0)
    s.line(*at(*W), *at(*foot), INK, 2.2, '6 5')
    s.dot(*at(*foot), INK, 4)
    s.text(at(1, 1, 1.3)[0] + 10, at(1, 1, 1.3)[1], t['high'], at='start', bold=True)
    s.arrow(*at(*O), *at(*U), BLUE, 5, head=16)
    s.arrow(*at(*O), *at(*V), ORANGE, 5, head=16)
    s.arrow(*at(*O), *at(*W), GREEN, 5, head=16)
    s.dot(*at(*O), INK, 6)
    s.text(at(1, 0, 0)[0], at(1, 0, 0)[1] + 24, 'u', BLUE, bold=True, size=18)
    s.text(at(.75, 2.2, 0)[0] + 20, at(.75, 2.2, 0)[1] + 18, 'v', ORANGE, bold=True, size=18)
    s.text(at(.5, .5, 1)[0] - 18, at(.5, .5, 1)[1], 'w', GREEN, bold=True, size=18)
    s.text(438, 276, t['mat'], ORANGE, at='start', bold=True)
    assert dot(cross(U, V), W) == 12
    s.text(24, 60, t['volume'], at='start', bold=True, size=17)
    return s


def door(t, num):
    s = Sheet(700, 310)
    for i, word in enumerate(t['door']):
        r, f, turns = DOOR[i]
        x, y, k, n = 26 + 174 * i, 206, 135, 1.7
        s.rect(x - 14, y - 70, 14, 90, '#bcae90', INK, 1.2)
        s.rect(x, y - 5, .8 * k, 10, '#d9b67c', INK, 1.2)
        s.poly([(x + .8 * k - 14, y + 5), (x + .8 * k - 14, y + 12), (x + .8 * k - 28, y + 12)], stroke=INK, width=3, closed=False)
        end = x + r * k
        if turns:
            s.rect(x, y - f * n - 5, r * k, f * n, '#f6d9bd', opacity=.9)
            s.arrow(end, y - 5, end, y - 5 - f * n, ORANGE, 4, head=15 if f > 20 else 10)
            s.text(end + 10 if i else end - 4, y - 16 if i else y - 32, f'F = {f} N', ORANGE, at='start' if i else 'end', bold=True)
        else:
            s.arrow(end + 4 + f * n, y, end + 4, y, ORANGE, 4, head=10)
            s.text(end + 6, y - 16, f'F = {f} N', ORANGE, at='end', bold=True)
        s.arrow(x, y + 22, end, y + 22, BLUE, 4, head=9 if r < .2 else 14)
        s.text(max(x + r * k / 2, x + 12), y + 46, 'r', BLUE, bold=True, size=18)
        s.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>')
        s.text(x + 58, 26, word, bold=True, size=15)
        s.text(x + 58, 290, f"{t['torque']}: {round(r * f * turns)}", bold=True)
    s.text(12, 126, t['hinge'], at='start', size=14)
    s.text(26 + .8 * 135 - 10, 252, t['knob'], size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (table, hand, third, mat, box, door, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
