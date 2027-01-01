"""The seven pictures of the workshop of N2 13: a paper field with its hedges, twelve tiles, a saucer, two books and a lid, a wind with four dials, and a cloth over the hay."""
import sys
from math import cos, pi, sin
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from fields import GRASS, bend, step, vane, walk
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import CURLS, EAST, NORTH, RIM, TILES, fence, outer

MOWN, STRAW, LID = '#f2c98a', '#b8860b', '#e4dccb'
START = {(0, 0), (0, 1), (1, 1)}
TEXT = {
    'en': dict(
        tiles='six small rounds', edge='one large round', together='together', round='round', fence='fence',
        books=['upper book 22, lower book 0', 'upper 11 east, lower 11 west', 'both books 11 east'], still='stays where it is',
        results=[('the lid goes 11 east', 'half a turn'), ('the lid stays', 'half a turn'), ('the lid goes 11 east', 'no turn')],
        wind='the wind', name='(y, 0)', along='along the fence', across='across the fence', cloth='cloth', paper='squared paper', twice='here squares lie double',
        titles=['Six tiles in two rows. On each of the seventeen small hedges stands an arrow to the east or to the north and a number',
                'On the left the rounds 0, minus 6, 11 and 6, minus 2, minus 4. On the right only the outer fence with its ten numbers. Both give 5',
                'Twelve tiles with numbers, four columns and three rows. Three tiles are chosen, and only their outer fence is drawn',
                'A circle with the radius 5 on squared paper. Twelve crossings lie on it, and straight lines join them to a field with twelve corners',
                'Three times a jar lid between two books. Arrows show how the books slide, and how the lid moves and turns',
                'A square with arrows to the east in its northern half and to the west in its southern half, a straw cross in the middle, and the numbers minus 1 and 0',
                'A round haystack under a cloth. On it lies a sheet of squared paper with two creases, and in each crease, narrow at the top and wide at the bottom, squares lie double. Oliver stands beside it']),
    'vi': dict(
        tiles='sáu vòng nhỏ', edge='một vòng lớn', together='cộng lại', round='số của vòng', fence='hàng rào',
        books=['sách trên 22, sách dưới 0', 'trên 11 về đông, dưới 11 về tây', 'cả hai 11 về đông'], still='đứng yên',
        results=[('nắp đi 11 về đông', 'quay nửa vòng'), ('nắp đứng tại chỗ', 'quay nửa vòng'), ('nắp đi 11 về đông', 'không quay')],
        wind='gió', name='(y; 0)', along='dọc theo hàng rào', across='băng qua hàng rào', cloth='tấm vải', paper='giấy kẻ ô', twice='ở đây các ô chồng lên nhau',
        titles=['Sáu ô xếp hai hàng. Trên mỗi đoạn trong mười bảy đoạn giậu có một mũi tên về đông hoặc lên bắc và một con số',
                'Bên trái là các vòng 0, trừ 6, 11 và 6, trừ 2, trừ 4. Bên phải chỉ có hàng rào ngoài với mười con số. Cả hai đều cho 5',
                'Mười hai ô có số, bốn cột ba hàng. Ba ô được chọn, chỉ vẽ hàng rào ngoài của ba ô ấy',
                'Đường tròn bán kính 5 trên giấy kẻ ô. Mười hai giao điểm nằm trên đường tròn, nối lại bằng đoạn thẳng thành một thửa mười hai góc',
                'Ba lần cái nắp lọ nằm giữa hai quyển sách. Mũi tên cho thấy sách trượt thế nào, nắp đi và quay thế nào',
                'Hình vuông có các mũi tên về đông ở nửa phía bắc và về tây ở nửa phía nam, giữa có chữ thập rơm, bên cạnh là các số trừ 1 và 0',
                'Một đống cỏ tròn phủ vải. Trên đó có tờ giấy kẻ ô với hai nếp nhăn, trên hẹp dưới rộng, trong mỗi nếp các ô chồng lên nhau. Oliver đứng bên cạnh']),
}


def signed(v):
    return ('−' if v < 0 else '+' if v > 0 else '') + str(abs(v))


def first(t, num):
    s, a = Sheet(700, 340), 130
    p = Plane(155, 300, a)
    (x, y) = p(0, 2)
    s.rect(x, y, 3 * a, 2 * a, GRASS)
    for j, row in enumerate(EAST):
        for i, v in enumerate(row):
            step(s, p(i, j), p(i + 1, j), GREY, 2.5, at=.8, head=11)
            (x, y) = p(i + .5, j)
            s.rect(x - 17, y - 13, 34, 26, '#ffffff', GREY, 1, r=4)
            s.text(x, y + 6, num(v), bold=True, size=17)
    for j, row in enumerate(NORTH):
        for i, v in enumerate(row):
            step(s, p(i, j), p(i, j + 1), GREY, 2.5, at=.8, head=11)
            (x, y) = p(i, j + .5)
            s.rect(x - 17, y - 13, 34, 26, '#ffffff', GREY, 1, r=4)
            s.text(x, y + 6, num(v), bold=True, size=17)
    for j in range(3):
        for i in range(4):
            s.dot(*p(i, j), INK, 3)
    return s


def second(t, num):
    s, a = Sheet(700, 310), 88
    for x0, title in ((40, 'tiles'), (392, 'edge')):
        p = Plane(x0, 238, a)
        (x, y) = p(0, 2)
        s.rect(x, y, 3 * a, 2 * a, GRASS)
        s.text(p(1.5, 0)[0], 26, t[title], bold=True)
        s.text(p(1.5, 0)[0], 290, f"{t['together']}: {outer()}", bold=True)
        if title == 'tiles':
            for j, row in enumerate(TILES):
                for i, v in enumerate(row):
                    walk(s, [p(i + u, j + w) for u, w in ((.1, .1), (.9, .1), (.9, .9), (.1, .9))], BLUE, 2, head=9)
                    (x, y) = p(i + .5, j + .5)
                    s.text(x, y + 7, num(v), bold=True, size=19)
        else:
            walk(s, [p(*c) for c in ((0, 0), (3, 0), (3, 2), (0, 2))], BLUE, 3.5, at=.76)
            for i in range(3):
                (x, y) = p(i + .5, 0)
                s.text(x, y + 22, signed(EAST[0][i]), size=17)
                (x, y) = p(i + .5, 2)
                s.text(x, y - 9, signed(-EAST[2][i]), size=17)
            for j in range(2):
                (x, y) = p(3, j + .5)
                s.text(x + 9, y + 6, signed(NORTH[j][3]), size=17, at='start')
                (x, y) = p(0, j + .5)
                s.text(x - 9, y + 6, signed(-NORTH[j][0]), size=17, at='end')
            for q in ((1, 0), (2, 0), (1, 2), (2, 2), (0, 1), (3, 1)):
                s.dot(*p(*q), BLUE, 4)
    return s


def third(t, num):
    s, a = Sheet(700, 330), 94
    p = Plane(60, 310, a)
    for j, row in enumerate(CURLS):
        for i, v in enumerate(row):
            (x, y) = p(i, j + 1)
            s.rect(x, y, a, a, MOWN if (i, j) in START else GRASS, GREY, 1.2)
            s.text(x + a / 2, y + a / 2 + 8, num(v), bold=True, size=22)
    for i, j in sorted(START):
        for (u, v), (w, z), other in (((i, j), (i + 1, j), (i, j - 1)), ((i + 1, j), (i + 1, j + 1), (i + 1, j)), ((i + 1, j + 1), (i, j + 1), (i, j + 1)), ((i, j + 1), (i, j), (i - 1, j))):
            if other not in START:
                step(s, p(u, v), p(w, z), BLUE, 4)
    s.text(560, 110, t['round'])
    s.text(560, 146, num(sum(CURLS[j][i] for i, j in START)), bold=True, size=28)
    s.text(560, 206, t['fence'])
    s.text(560, 242, str(fence(START)), bold=True, size=28)
    return s


def fourth(t, num):
    s = Sheet(700, 400)
    p = Plane(350, 200, 33)
    for k in range(-5, 6):
        s.line(*p(k, -5.4), *p(k, 5.4), '#d5d5cc', 1)
        s.line(*p(-5.4, k), *p(5.4, k), '#d5d5cc', 1)
    s.poly([p(*c) for c in RIM], fill=GRASS, opacity=.75)
    for x in range(-5, 6):
        for y in range(-5, 6):
            if x * x + y * y < 25:
                inner = all((b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]) > 0 for a, b in zip(RIM, RIM[1:] + RIM[:1], strict=True))
                if inner:
                    s.dot(*p(x, y), GREY, 2.5)
    s.ring(*p(0, 0), 165, colour=ORANGE, width=2.5, dash='')
    walk(s, [p(*c) for c in RIM], BLUE, 3, head=10)
    for c in RIM:
        s.dot(*p(*c), INK, 4.5)
    for c, (dx, dy, at) in {(5, 0): (10, 6, 'start'), (4, 3): (10, 0, 'start'), (3, 4): (9, -8, 'start'), (0, 5): (0, -12, 'middle')}.items():
        (x, y) = p(*c)
        s.text(x + dx, y + dy, f"({c[0]}{',' if t is TEXT['en'] else ';'} {c[1]})", size=15, at=at)
    return s


def fifth(t, num):
    s = Sheet(700, 306)
    for k, ((up, down), (goes, turns)) in enumerate(zip(((1, 0), (.5, -.5), (.5, .5)), t['results'], strict=True)):
        x0 = 20 + 225 * k
        x = x0 + 105
        s.text(x, 26, t['books'][k], bold=True, size=13.5)
        for y, way in ((46, up), (168, down)):
            s.rect(x0, y, 210, 56, SAND, INK, 1.6, r=3)
            if way:
                s.arrow(x - 64 * way, y + 28, x + 64 * way, y + 28, ORANGE, 4, head=12)
            else:
                s.text(x, y + 34, t['still'], size=15)
        s.ring(x, 135, 32.5, colour=INK, width=2, dash='')
        s.add(f'<circle cx="{x}" cy="135" r="31" fill="{LID}"/>')
        s.dot(x, 109, INK, 3.5)
        if turns != t['results'][2][1]:
            pts = [(x + 17 * cos(a), 135 - 17 * sin(a)) for a in (pi / 2 + .3 - 4.9 * i / 30 for i in range(31))]
            bend(s, pts, BLUE, 2.8, (.96,), head=10)
        if k != 1:
            s.arrow(x + 38, 135, x + 84, 135, BLUE, 3, head=11)
        s.text(x, 256, goes, size=15)
        s.text(x, 280, turns, size=15, bold=True)
    return s


def sixth(t, num):
    s = Sheet(700, 330)
    p = Plane(185, 155, 115)
    s.rect(70, 40, 230, 230, GRASS)
    for i in range(-2, 3):
        for j in range(-2, 3):
            if i or j:
                x, y = .42 * i, .42 * j
                u = .1 * j
                vane(s, p, lambda a, b, u=u: (u, 0), x - u / 2, y, 1, ORANGE, 2.2)
    (x, y) = p(0, 0)
    for a in (.3, .3 + pi / 2):
        s.line(x - 20 * cos(a), y - 20 * sin(a), x + 20 * cos(a), y + 20 * sin(a), STRAW, 4.5)
    pts = [(x + 30 * cos(a), y - 30 * sin(a)) for a in (pi / 2 - .1 - 4.9 * k / 30 for k in range(31))]
    bend(s, pts, BLUE, 2.8, (.96,), head=10)
    s.text(500, 66, t['wind'])
    s.text(500, 98, t['name'], bold=True, size=23)
    s.text(500, 142, t['along'])
    s.text(500, 174, num(-1), bold=True, size=24)
    s.text(500, 218, t['across'])
    s.text(500, 250, '0', bold=True, size=24)
    for k, (name, v) in enumerate(zip('abcd', (0, 1, 0, 0), strict=True)):
        s.text(185 + 110 * k, 312, f'{name} = {v}')
    return s


def seventh(t, num):
    s = Sheet(700, 320)
    s.rect(0, 262, 700, 58, GRASS)
    dome = [(330 + 190 * cos(pi * k / 40), 262 - 190 * sin(pi * k / 40)) for k in range(41)]
    s.poly(dome, fill='#cdd9e6', stroke=INK, width=2)
    for w in (110, 40, -40, -110):
        s.curve([(330 + w * cos(pi * k / 40), 262 - 190 * sin(pi * k / 40)) for k in range(21)], '#8ba3bd', 1.8)
    for h in (.3, .6, .85):
        r = 190 * (1 - h * h) ** .5
        s.curve([(330 - r + 2 * r * k / 30, 262 - 190 * h + 9 * sin(pi * k / 30)) for k in range(31)], '#8ba3bd', 1.8)

    # The paper: three strips of 3 by 8 squares. At the top they fit, further down the heap is too narrow, so the outer strips slide under the middle one.
    def strip(side, u, v):
        """The place of a point of the paper. side is -1, 0 or 1, u and v count squares from the middle of the top edge."""
        q, c = .14 * side, 1.5 * side
        x, y = 15.5 * (c + (u - c) * cos(q) - v * sin(q)), 15.5 * ((u - c) * sin(q) + v * cos(q))
        return 372 + x * cos(.14) + y * sin(.14), 104 - x * sin(.14) + y * cos(.14)
    for side in (-1, 1, 0):
        left = 3 * side - 1.5
        s.poly([strip(side, left + a, b) for a, b in ((0, 0), (3, 0), (3, 8), (0, 8))], fill='#ffffff', stroke=INK, width=1.6)
        for k in range(1, 3):
            s.line(*strip(side, left + k, 0), *strip(side, left + k, 8), BLUE, 1)
        for k in range(1, 8):
            s.line(*strip(side, left, k), *strip(side, left + 3, k), BLUE, 1)
    for side in (-1, 1):
        under = [strip(side, 1.5 * side, v) for v in range(9)]
        s.poly([strip(0, 1.5 * side, 0), under[8], strip(0, 1.5 * side, 8)], fill=ORANGE, opacity=.45)
        for k in range(1, 9):
            s.line(*under[k - 1], *under[k], INK, 1.1, dash='4 3')
    s.add(kit.person('oliver', 560, 292, 1.15, -1))
    s.text(132, 130, t['cloth'], at='end')
    s.line(138, 126, 196, 152, GREY, 1.3)
    s.text(500, 62, t['paper'], at='start', size=15)
    s.line(494, 60, 440, 98, GREY, 1.3)
    s.text(500, 100, t['twice'], at='start', size=15)
    s.line(494, 98, 417, 196, GREY, 1.3)
    return s


PICTURES = (first, second, third, fourth, fifth, sixth, seventh)


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
