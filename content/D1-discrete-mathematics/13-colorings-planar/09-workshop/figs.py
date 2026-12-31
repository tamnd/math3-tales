"""The pictures of the workshop of D1 Chapter 13: the two maps of the bet, a line that comes home, the solids of peas and six plates."""
from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, INK, ORANGE, Sheet, both
from sums import FILL, SIX, TREE, chart, doodle, paintable, painter, patches, solid, spot

RED, PEA = FILL[1], '#a9c66c'
TEXT = {
    'en': dict(
        warm='To warm up: open 3', bet='The bet: open 4', first='nothing swapped', second='inside the small ring', third='inside the large ring', stop='start',
        solids=['3 at a pea', '4 at a pea', '5 at a pea', '3 at a pea', '3 at a pea'], sides=['triangles', 'triangles', 'triangles', 'squares', 'five-sided'], met='met before', new='never met',
        titles=['Two maps with bare islands. On the left a ring of six, A, C, E, F, G, K. On the right eight islands with seven bridges, A-G, C-M, E-G, E-K, E-L, F-K, G-M',
                'One long line that crosses itself eight times and comes back to its start. It lies like four large loops around a small field in the middle',
                'A line with one crossing, three times. First all patches are white. Then the inside of the small ring is red. At the end the inside of the large ring has been swapped, so the small patch is white again and the one around it red',
                'The same line. The ten patches carry R for red and W for white, and on both sides of each stretch of line the letters are different',
                'Five solids of peas and sticks: three from triangles, with 4, 6 and 12 peas, one from squares with 8 peas, one from five-sided faces with 20 peas',
                'Two solids laid flat, a triangle outside and the other peas in it. The six peas on the left have three paints, the twelve peas on the right have four. The letters are the paints',
                'A round table with six empty plates. A thick red line joins two of them, two dashed blue lines join others, and most pairs have no line yet. Professor Abel stands beside it and Euclid sits on the floor']),
    'vi': dict(
        warm='Khởi động: phải mở 3', bet='Vụ đánh cược: phải mở 4', first='chưa đổi gì', second='phía trong vòng nhỏ', third='phía trong vòng lớn', stop='xuất phát',
        solids=['3 que một hạt', '4 que một hạt', '5 que một hạt', '3 que một hạt', '3 que một hạt'], sides=['tam giác', 'tam giác', 'tam giác', 'hình vuông', 'ngũ giác'], met='đã gặp', new='chưa gặp',
        titles=['Hai bản đồ, đảo nào cũng còn để trống. Bên trái là vòng sáu đảo A, C, E, F, G, K. Bên phải là tám đảo với bảy cây cầu A-G, C-M, E-G, E-K, E-L, F-K, G-M',
                'Một đường dài tự cắt mình tám lần rồi về đúng chỗ xuất phát. Nó trông như bốn vòng lớn quấn quanh một mảnh nhỏ ở giữa',
                'Một đường có một chỗ cắt, vẽ ba lần. Lúc đầu mọi mảnh đều trắng. Rồi phía trong vòng nhỏ thành đỏ. Cuối cùng phía trong vòng lớn được đổi màu, nên mảnh nhỏ lại trắng còn mảnh bao quanh nó thành đỏ',
                'Vẫn đường ấy. Mười mảnh mang chữ Đ là đỏ hoặc T là trắng, và ở hai bên mỗi đoạn đường hai chữ luôn khác nhau',
                'Năm khối làm bằng hạt đậu và que: ba khối từ tam giác, có 4, 6 và 12 hạt, một khối từ hình vuông có 8 hạt, một khối từ ngũ giác có 20 hạt',
                'Hai khối trải phẳng, một tam giác ở ngoài và các hạt còn lại nằm trong. Sáu hạt bên trái có ba màu, mười hai hạt bên phải có bốn màu. Chữ cái là tên màu',
                'Bàn tròn có sáu cái đĩa trống. Một đường đỏ đậm nối hai đĩa, hai đường xanh đứt nét nối những đĩa khác, còn phần lớn các cặp chưa có đường nào. Giáo sư Abel đứng bên cạnh, Euclid ngồi dưới sàn']),
}


def track(points):
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in points) + 'Z'


def named(s, one, x, y, k, lang):
    """A map with bare islands, and the names beside them."""
    at = {d: (x + k * a, y + k * b) for d, (a, b) in one['places'].items()}
    chart(s, at, one['lines'], lang, r=15, names={d: d for d in at}, width=4)


def turned(at, a, b):
    """The corners seen from the side: a turn around the upright line, and a nod."""
    out = []
    for x, y, z in at:
        x, z = x * cos(a) + z * sin(a), z * cos(a) - x * sin(a)
        out.append((x, y * cos(b) - z * sin(b), y * sin(b) + z * cos(b)))
    return out


def flat(name):
    """The solid laid flat: one side is pulled wide open, seen from a point a little above it."""
    at, sticks = solid(name)
    near = {i: {p + q - i for p, q in sticks if i in (p, q)} for i in range(len(at))}
    i, j = sticks[0]
    k = min(near[i] & near[j])
    up = [sum(at[c][n] for c in (i, j, k)) / 3 for n in range(3)]
    high = hypot(*up)
    up = [u / high for u in up]
    one = [at[i][n] - high * up[n] for n in range(3)]
    size = hypot(*one)
    one = [c / size for c in one]
    two = [up[1] * one[2] - up[2] * one[1], up[2] * one[0] - up[0] * one[2], up[0] * one[1] - up[1] * one[0]]
    out = []
    for p in at:
        h, x, y = (sum(a * b for a, b in zip(p, axis, strict=True)) for axis in (up, one, two))
        shrink = 1 / (high * (1.18 if len(at) > 6 else 1.7) - h)
        out.append((x * shrink, y * shrink))
    far = max(hypot(*p) for p in out)
    # the inner peas are pulled outward a little, so that their letters have room
    pull = [(1 if len(at) < 7 or hypot(*p) > .99 * far else .84 * (hypot(*p) / far) ** -.32) / far for p in out]
    return [(-y * k, -x * k) for (x, y), k in zip(out, pull, strict=True)], sticks


def draw(lang, t, num):
    s = Sheet(700, 300)
    named(s, SIX, -52, 30, .64, lang)
    named(s, TREE, 335, 34, .58, lang)
    s.add(painter(318, 282, .95, 1, -20))
    s.text(153, 245, t['warm'], bold=True)
    s.text(530, 245, t['bet'], bold=True)
    s.save('01', lang, t['titles'][0])

    line = doodle()
    s = Sheet(700, 315)
    s.path(track(line), stroke=INK, width=3)
    s.dot(*line[0], ORANGE, 7)
    s.text(line[0][0] + 14, line[0][1] + 6, t['stop'], at='start')
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 250)
    for i, words in enumerate((t['first'], t['second'], t['third'])):
        x, y = 50 + 236 * i, 105
        # a line with one crossing: the small ring is the part where the distance is negative
        turn = [(a, 24 + 100 * cos(a)) for a in (2 * pi * n / 240 for n in range(240))]
        dots = [(x + r * cos(a), y + 1.15 * r * sin(a)) for a, r in turn]
        small = [p for p, (_, r) in zip(dots, turn, strict=True) if r < 0]
        fill = ['none', 'none', '#eba79f'][i]
        s.path(track(dots), fill, INK, 3, extra='fill-rule="evenodd"')
        if i == 1:
            s.path(track([(x, y), *small]), '#eba79f', INK, 3)
        spot(s, x + 40, y, 1 if i == 1 else 2, lang, 14)
        spot(s, x + 100, y, 1 if i == 2 else 2, lang, 14)
        s.text(x + 62, 226, words)
        if i:
            s.arrow(x - 74, y, x - 30, y, INK, 3)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 315)
    s.path(track(line), '#eba79f', INK, 3, extra='fill-rule="evenodd"')
    for x, y, _, odd in patches(line):
        x, y = (x, y) if x < 690 else (650, 40)
        spot(s, x, y, 1 if odd else 2, lang, 14)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 210)
    for i, (name, k, a, b) in enumerate((('tetrahedron', 36, .35, .3), ('octahedron', 58, .4, .35), ('icosahedron', 31, .3, .25), ('cube', 33, .45, .4), ('dodecahedron', 34, .3, .3))):
        at, sticks = solid(name)
        if name == 'tetrahedron':
            at = [(-.9 * 1.4, -.8, -.7), (.9 * 1.4, -.8, -.7), (0, -.8, 1.4), (0, 1.3, 0)]
        see = turned(at, a, b)
        x, y = 74 + 138 * i, 82
        for p, q in sorted(sticks, key=lambda e: see[e[0]][2] + see[e[1]][2]):
            back = see[p][2] + see[q][2] < -.2
            s.line(x + k * see[p][0], y - k * see[p][1], x + k * see[q][0], y - k * see[q][1], '#cdb68c' if back else '#8a6a34', 2 if back else 3.5)
        for p in sorted(range(len(at)), key=lambda c: see[c][2]):
            s.add(f'<circle cx="{x + k * see[p][0]:.1f}" cy="{y - k * see[p][1]:.1f}" r="{5 if len(at) > 12 else 6.5}" fill="{PEA}" stroke="{INK}" stroke-width="1.3"/>')
        s.text(x, 172, t['sides'][i], bold=True)
        s.text(x, 194, t['solids'][i], size=15)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 330)
    for name, x, k in (('octahedron', 175, 3), ('icosahedron', 525, 4)):
        at, sticks = flat(name)
        places = {i: (x + 180 * a, 214 + 180 * b) for i, (a, b) in enumerate(at)}
        chart(s, places, sticks, lang, paintable(range(len(at)), sticks, k), 14)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 310)
    s.add('<ellipse cx="320" cy="150" rx="250" ry="122" fill="#e9dfc4" stroke="#2b2b2b" stroke-width="2.5"/>')
    seat = [(320 + 185 * sin(pi * i / 3), 150 - 82 * cos(pi * i / 3)) for i in range(6)]
    s.line(*seat[0], *seat[2], RED, 5)
    s.line(*seat[2], *seat[3], BLUE, 4, '10 7')
    s.line(*seat[0], *seat[5], BLUE, 4, '10 7')
    for x, y in seat:
        s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="33" ry="19" fill="#fff" stroke="{INK}" stroke-width="2"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="20" ry="11" fill="none" stroke="#b9b9b9" stroke-width="1.5"/>')
    s.line(22, 270, 62, 270, RED, 5)
    s.text(72, 275, t['met'], at='start', size=15)
    s.line(22, 293, 62, 293, BLUE, 4, '10 7')
    s.text(72, 298, t['new'], at='start', size=15)
    s.add(kit.person('abel', 630, 286, 1.1, -1, -20), kit.cat(540, 296, .8, look=-1))
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
