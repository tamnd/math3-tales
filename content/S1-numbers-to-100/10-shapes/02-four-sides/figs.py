"""The pictures of S1 10.2: a queue of cloth before the box for rectangles, and the corner of a page that tests each corner.

Each piece of cloth is a list of corners. The asserts ask the two questions of the tale: four sides? four square corners?
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import INK, guest
from loft import BLUE, GREEN, RED, SHOW, WHITE, YELLOW, checks, cloth, corner_angles, oliver, page, room, sand, side_lengths, turned
from sheet import Sheet, both


def block(m, n):
    return [(-m / 2, -n / 2), (m / 2, -n / 2), (m / 2, n / 2), (-m / 2, n / 2)]


def may_come_in(points):
    """The two questions of the doorman."""
    return len(points) == 4 and corner_angles(points) == [90] * 4


QUEUE = dict(red=[(-1.9, 1.5), (1.9, 1.5), (-.2, -1.7)], blue=block(5, 3), yellow=[(-2.9, 1.4), (1.3, 1.4), (2.9, -1.4), (-1.3, -1.4)], green=block(3, 3), white=turned(block(3, 3), 45))
COLOUR = dict(red=RED, blue=BLUE, yellow=YELLOW, green=GREEN, white=WHITE)
assert [may_come_in(p) for p in QUEUE.values()] == [False, True, False, True, True]
assert len(QUEUE['red']) == 3 and len(QUEUE['yellow']) == 4 and 90 not in corner_angles(QUEUE['yellow'])
assert side_lengths(QUEUE['blue']) == [5, 3, 5, 3] and side_lengths(QUEUE['green']) == side_lengths(QUEUE['white']) == [3, 3, 3, 3]

SCRAPS = {                                                                          # for the questions: the corners, the place, the turn
    'A': (block(160, 24), 110, 82, -24, YELLOW), 'B': ([(-46, -40), (18, -40), (62, 40), (-46, 40)], 270, 84, 0, BLUE), 'C': (block(74, 74), 428, 84, 31, RED),
    'D': ([(0, -58), (40, 0), (0, 58), (-40, 0)], 590, 84, 0, GREEN), 'E': (block(58, 116), 190, 254, 0, WHITE), 'G': ([(-46, 50), (62, 50), (-46, -52)], 522, 250, 0, RED),
}
assert [n for n, (p, *_) in SCRAPS.items() if may_come_in([(round(a, 6), round(b, 6)) for a, b in p])] == ['A', 'C', 'E']

TEXT = {
    'en': dict(label=('rectangles', 'only'), queue='A red, a blue, a yellow, a green and a white piece of cloth lie in a queue in the sand before a wooden box. On its label are four lines and four square corners. Oliver stands beside the box with one arm out',
               fits='The corner of a page lies exactly in one corner of the blue cloth, which is five squares long and three squares wide', leans='The corner of a page is tried in two corners of the leaning yellow cloth. In one it sticks out, in the other some yellow is left over beside it',
               stop='Oliver holds his hand up before the small green cloth, and Alice points at the label of the box', yes='The corner of a page lies exactly in a corner of the green cloth, which is three squares long and three squares wide',
               corner='The white cloth stands on one corner, and the corner of a page lies exactly in its top corner', home='A book, a plate, a napkin that lies askew, a long bookmark, a leaf and a hanger lie beside a towel, with the torn corner of a page',
               scraps='Seven shapes with the letters A to G: a long thin one, one with a slanting side, one that lies askew, a diamond that leans, a tall one, one with a round corner, and one with three sides'),
    'vi': dict(label=('chỉ hình', 'chữ nhật'), queue='Mảnh vải đỏ, xanh dương, vàng, xanh lá và trắng xếp hàng trên cát trước một cái thùng gỗ. Nhãn thùng vẽ bốn vạch và bốn góc vuông. Oliver đứng cạnh thùng, dang một tay',
               fits='Góc trang giấy đặt khít vào một góc của mảnh vải xanh dương dài năm ô, rộng ba ô', leans='Góc trang giấy đặt vào hai góc của mảnh vải vàng bị xiêu. Một góc thì giấy thò ra, góc kia thì bên cạnh giấy còn thừa một khoảng vàng',
               stop='Oliver giơ tay chặn mảnh vải nhỏ màu xanh lá, Alice chỉ vào tấm nhãn trên thùng', yes='Góc trang giấy đặt khít vào một góc của mảnh vải xanh lá, dài ba ô, rộng cũng ba ô',
               corner='Mảnh vải trắng đứng trên một góc, góc trang giấy đặt khít vào góc trên cùng', home='Quyển sách, cái đĩa, chiếc khăn ăn đặt xiêu, cái đánh dấu sách, chiếc lá và cái mắc áo nằm cạnh chiếc khăn tắm, bên cạnh có một mảnh giấy xé',
               scraps='Bảy hình mang chữ A đến G: hình dài và hẹp, hình có một cạnh xiên, hình đặt xiêu, hình có bốn cạnh nghiêng, hình cao, hình có một góc tròn, hình có ba cạnh'),
}


def at(name, x, y, k):
    return [(x + k * a, y + k * b) for a, b in QUEUE[name]]


def patch(s, name, pts):
    """One piece of the queue. The cloths with square corners have squares that one can count."""
    if may_come_in(QUEUE[name]):
        m, n = (round(a) for a in side_lengths(QUEUE[name])[:2])
        checks(s, pts, m, n, COLOUR[name])
    else:
        cloth(s, pts, COLOUR[name])


def box(s, x, y, words, k=1.0):
    """The box for rectangles: open at the top, with a label. (x, y) is the middle of its base."""
    w, h = 176 * k, 122 * k
    s.add(f'<ellipse cx="{x + 10}" cy="{y}" rx="{w * .6:.0f}" ry="{11 * k:.0f}" fill="#8a6f3c" fill-opacity=".3"/>')
    s.poly([(x - w / 2, y - h), (x - w / 2 + 24 * k, y - h - 26 * k), (x + w / 2 - 24 * k, y - h - 26 * k), (x + w / 2, y - h)], '#6e4e2c', INK, 2.2)
    s.rect(x - w / 2, y - h, w, h, '#b98f5e', INK, 2.4, 3)
    for i in (1, 2, 3):
        s.line(x - w / 2, y - h + i * h / 4, x + w / 2, y - h + i * h / 4, '#8a6238', 1.6)
    s.rect(x - w / 2 + 22 * k, y - h + 11 * k, w - 44 * k, h - 24 * k, '#fffdf6', INK, 1.8, 3)
    top = y - h + 20 * k
    for i in range(4):                                                              # the two questions as signs: four sides and four square corners
        s.line(x + (-58 + 10 * i) * k, top, x + (-58 + 10 * i) * k, top + 20 * k, SHOW, 3)
        a = x + (-8 + 18 * i) * k
        s.poly([(a, top + 2 * k), (a, top + 16 * k), (a + 14 * k, top + 16 * k)], stroke=SHOW, width=3, closed=False)
    for i, line in enumerate(words):
        s.text(x, y - h + (65 + 22 * i) * k, line, INK, size=round(19 * k), bold=True)


def draw(lang, t, num):
    # 1: the queue
    s = Sheet(700, 400)
    room(s, 172, (486, 20))
    s.add(guest('alma', 380, 206, .96, -1, -20), oliver(254, 236, .96, 1, 4))
    box(s, 120, 236, t['label'])
    k, x = 23, 24
    for name, points in QUEUE.items():
        wide = [a * k for a, _ in points]
        x -= min(wide)
        pts = at(name, x, 322, k)
        s.poly([(a + 5, b + 6) for a, b in pts], '#cdb37a')
        patch(s, name, pts)
        x += max(wide) + (19 if name != 'white' else 0)
    assert x < 690
    s.save('01', lang, t['queue'])

    # 2: the page fits
    s = Sheet(700, 330)
    sand(s, 0, lines=False)
    s.rect(192, 62, 340, 204, '#cdb37a')
    patch(s, 'blue', at('blue', 350, 152, 68))
    page(s, 180, 50, 0, 1.25)
    s.save('02', lang, t['fits'])

    # 3: the page does not fit
    s = Sheet(700, 330)
    sand(s, 0, lines=False)
    pts = at('yellow', 350, 166, 78)
    s.poly([(a + 8, b + 9) for a, b in pts], '#cdb37a')
    cloth(s, pts, YELLOW)
    page(s, *pts[0], -90, 1.25)
    page(s, *pts[1], 180, 1.25)
    s.save('03', lang, t['leans'])

    # 4: stop
    s = Sheet(700, 400)
    room(s, 190, (500, 26))
    box(s, 206, 336, t['label'], 1.25)
    s.add(oliver(384, 350, 1.16, 1, 22), kit.person('alice', 46, 368, 1.16, 1, 28))
    pts = at('green', 536, 306, 32)
    s.poly([(a + 6, b + 7) for a, b in pts], '#cdb37a')
    patch(s, 'green', pts)
    s.add(kit.cat(648, 372, .9, '#26241f', -1))
    s.save('04', lang, t['stop'])

    # 5: the green cloth answers yes
    s = Sheet(700, 330)
    sand(s, 0, lines=False)
    s.rect(256, 64, 216, 216, '#cdb37a')
    patch(s, 'green', at('green', 352, 160, 72))
    page(s, 244, 52, 0, 1.25)
    s.save('05', lang, t['yes'])

    # 6: on its corner
    s = Sheet(700, 370)
    sand(s, 0, lines=False)
    pts = at('white', 350, 184, 72)
    s.poly([(a + 8, b + 9) for a, b in pts], '#cdb37a')
    patch(s, 'white', pts)
    top = min(pts, key=lambda p: p[1])
    page(s, *top, 45, 1.25)
    s.save('06', lang, t['corner'])

    # 7: a towel at home
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#fbf3e2')
    s.rect(380, 40, 284, 320, '#9cc7bd', INK, 2.4)
    for y in (62, 72, 328, 338):
        s.line(382, y, 662, y, '#fff', 4)
    page(s, 486, 166, 0, 1.3)
    s.add('<g transform="translate(36 30)"><rect x="5" y="6" width="96" height="124" fill="#e2d6bd"/><rect width="96" height="124" rx="0" fill="#8f5f86" stroke="#3b3a36" stroke-width="2.4"/><path d="M12 0 V124" stroke="#3b3a36" stroke-width="1.6"/><rect x="28" y="24" width="52" height="26" fill="#f3e6c4"/></g>')
    s.add('<g transform="translate(256 90)"><circle cx="4" cy="6" r="62" fill="#e2d6bd"/><circle r="62" fill="#fff" stroke="#3b3a36" stroke-width="2.4"/><circle r="42" fill="none" stroke="#9db7c4" stroke-width="3"/></g>')
    cloth(s, turned(block(92, 92), 38, 102, 246), RED)
    cloth(s, turned(block(138, 24), -9, 262, 196), BLUE, seam=False)
    s.path('M196 296 Q232 238 312 244 Q296 312 222 312 Z', fill=GREEN, stroke=INK, width=2.4)
    s.path('M186 324 Q244 292 312 244', stroke=INK, width=2)
    s.path('M70 372 L150 336 L230 372 Z M150 336 V328 q0 -7 8 -8 q9 -2 7 -10 q-4 -8 -13 -3', stroke='#8a6238', width=6)
    s.save('07', lang, t['home'])

    # 8: seven shapes
    s = Sheet(700, 340)
    sand(s, 0, lines=False)
    for points, x, y, turn, colour in SCRAPS.values():
        cloth(s, turned(points, turn, x, y), colour, seam=False)
    s.path('M318 206 H390 Q420 206 420 236 V296 H318 Z', fill=YELLOW, stroke=INK, width=2.5)
    for name, place in dict(A=(110, 90), B=(256, 92), C=(428, 92), D=(590, 92), E=(190, 262), F=(369, 262), G=(510, 278)).items():
        s.text(*place, name, INK, size=22, bold=True)
    s.save('08', lang, t['scraps'])


both(draw, TEXT)
