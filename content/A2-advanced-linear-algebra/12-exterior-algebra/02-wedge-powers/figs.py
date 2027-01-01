"""The seven pictures of A2 12.2, drawn from the kinds, the label and the five sheets in sums.py."""
from itertools import combinations

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import FIVE, GAUGES, U, V, add, label, read

GREEN, COPPER = '#398d76', '#d98a5b'
PORTER = ('edmund', dict(coat='#5f7565', hair='#8c8c8c'))
TEXT = {
    'en': dict(
        tag=['Box with four edges.', 'For Number Eight.', 'Please do not draw.'], lift='LIFT',
        floor='floor 12', wall=['wall 13', 'wall 23'],
        kinds='label of the sheet', gauges=['Floor in the dark', 'Draught', 'The third one'], shows='shows',
        shelf='shelf 12', none='no edge', edges=['0 edges', '1 edge', '2 edges', '3 edges', '4 edges'],
        road=[('Four edges', 'nobody sees them at once'), ('Choose two', '6 kinds of sheets'), ('Take the sums apart', 'the label 1, 3, 6'),
              ('Each gauge', 'reads the same label'), ('Five leaning sheets', 'one shelf in the plane'), ('The whole rack', '1, 4, 6, 4, 1')],
        titles=['A lift with a large tag on a string. The porter and the cat stand in front of it',
                'Four dots with the numbers 1 to 4, and six lines between them with the names 12, 13, 14, 23, 24 and 34',
                'A leaning sheet in the corner of a room with the axes 1, 2, 3. Its shadow on floor 12 has area 1, on wall 13 area 3, on wall 23 area 6',
                'A tag with 1, 3, 6 and three gauges. They show 1, 8 and 3',
                'Five sheets on tiles with the labels 5, 1, 6, −2 and 0. The last one is only a line. All stand on one shelf',
                'A rack with five columns of 1, 4, 6, 4 and 1 places. Each place has the numbers of its edges',
                'Six steps: four edges, choose two, take the sums apart, each gauge, five leaning sheets, the whole rack']),
    'vi': dict(
        tag=['Hộp bốn cạnh.', 'Gửi cho Số Tám.', 'Xin đừng vẽ.'], lift='THANG MÁY',
        floor='sàn 12', wall=['tường 13', 'tường 23'],
        kinds='nhãn của tấm', gauges=['Sàn bị che tối', 'Gió lùa', 'Chiếc thứ ba'], shows='chỉ số',
        shelf='ngăn 12', none='không cạnh', edges=['0 cạnh', '1 cạnh', '2 cạnh', '3 cạnh', '4 cạnh'],
        road=[('Bốn cạnh', 'không ai thấy cùng lúc'), ('Chọn hai', '6 loại tấm'), ('Tách các tổng', 'nhãn 1, 3, 6'),
              ('Mỗi đồng hồ đo', 'đọc cùng một nhãn'), ('Năm tấm xiên', 'một ngăn trong mặt phẳng'), ('Cả cái kệ', '1, 4, 6, 4, 1')],
        titles=['Thang máy có một tấm thẻ lớn treo bằng dây. Bác gác kho và con mèo đứng phía trước',
                'Bốn chấm mang số từ 1 đến 4, sáu đường nối mang tên 12, 13, 14, 23, 24 và 34',
                'Một tấm chếch trong góc phòng có các trục 1, 2, 3. Bóng trên sàn 12 có diện tích 1, trên tường 13 là 3, trên tường 23 là 6',
                'Tấm thẻ ghi 1, 3, 6 và ba đồng hồ đo. Chúng chỉ 1, 8 và 3',
                'Năm tấm trên nền gạch với nhãn 5, 1, 6, −2 và 0. Tấm cuối chỉ là một đoạn thẳng. Tất cả nằm chung một ngăn',
                'Cái kệ có năm cột gồm 1, 4, 6, 4 và 1 ngăn. Mỗi ngăn ghi số các cạnh của nó',
                'Sáu bước: bốn cạnh, chọn hai, tách các tổng, mỗi đồng hồ đo, năm tấm xiên, cả cái kệ']),
}


def lift(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e9e6df')
    s.rect(0, 292, 700, 38, '#cfc8b8')
    s.rect(170, 44, 340, 250, '#4a4f55', INK, 3, 6)
    s.rect(184, 58, 312, 234, '#2f3338')
    s.rect(276, 14, 128, 28, SAND, INK, 1.5, 5)
    s.text(340, 34, t['lift'], bold=True, size=16)
    for x in (196, 210, 224, 456, 470, 484):
        s.line(x, 60, x, 290, '#70767d', 3)
    s.path('M340 60C336 80 344 92 340 112', stroke='#e3c982', width=3)
    s.poly([(250, 128), (268, 110), (412, 110), (430, 128), (430, 226), (250, 226)], '#fbf4df', INK, 2)
    s.dot(340, 122, '#2f3338', 5)
    for i, w in enumerate(t['tag']):
        s.text(340, 154 + 26 * i, w, size=16, bold=i == 2)
    s.add(kit.person(PORTER, 590, 312, 1.5, -1))
    s.add(kit.cat(90, 312, 1.3, look=1))
    return s


def graph(t, num):
    s = Sheet(700, 300)
    at = {1: (90, 60), 2: (330, 60), 3: (330, 240), 4: (90, 240)}
    colours = dict(zip(combinations((1, 2, 3, 4), 2), (BLUE,) * 6, strict=True))
    for (a, b), c in colours.items():
        s.line(*at[a], *at[b], c, 4)
    for (a, b), (x, y) in {(1, 2): (210, 60), (2, 3): (330, 150), (3, 4): (210, 240), (1, 4): (90, 150), (1, 3): (150, 105), (2, 4): (270, 105)}.items():
        s.rect(x - 17, y - 13, 34, 26, '#fff', r=5)
        s.text(x, y + 6, f'{a}{b}', bold=True)
    for k, (x, y) in at.items():
        s.dot(x, y, INK, 17, str(k))
    for i, (a, b) in enumerate(colours):
        x, y = 430 + 84 * (i % 3), 70 + 96 * (i // 3)
        s.rect(x, y, 72, 72, SAND, INK, 1.5, 6)
        s.poly([(x + 14, y + 44), (x + 38, y + 50), (x + 58, y + 26), (x + 34, y + 20)], colours[a, b], INK, 1.5, .55)
        s.text(x + 36, y + 67, f'{a}{b}', size=15, bold=True)
    return s


def room(t, num):
    s = Sheet(700, 480)
    ux, uy, uz = (-39, 21), (47, 17), (0, -47)
    x0, y0, z0 = -2.2, -1.9, -1.3

    def p(x, y, z):
        return 322 + x * ux[0] + y * uy[0], 282 + x * ux[1] + y * uy[1] + z * uz[1]
    a, b, c = 2.2, 3.9, 3.6
    s.poly([p(x0, y0, z0), p(a, y0, z0), p(a, b, z0), p(x0, b, z0)], '#efeade', GREY, 1.5)
    s.poly([p(x0, y0, z0), p(x0, b, z0), p(x0, b, c), p(x0, y0, c)], '#f6f3ec', GREY, 1.5)
    s.poly([p(x0, y0, z0), p(a, y0, z0), p(a, y0, c), p(x0, y0, c)], '#fbf9f4', GREY, 1.5)
    for n, end, (dx, dy) in ((1, (a + .6, y0, z0), (-12, 8)), (2, (x0, b + .5, z0), (12, 10)), (3, (x0, y0, c + .1), (-14, 8))):
        q = p(*end)
        s.arrow(*p(x0, y0, z0), *q, INK, 2, head=10)
        s.text(q[0] + dx, q[1] + dy, str(n), size=18, bold=True)
    corners = [(0, 0, 0), U, add(U, V), V]
    lab = label(U, V)
    shadows = ([(x, y, z0) for x, y, z in corners], BLUE, lab[0]), ([(x, y0, z) for x, y, z in corners], GREEN, lab[1]), ([(x0, y, z) for x, y, z in corners], ORANGE, lab[2])
    for pts, colour, _ in shadows:
        s.poly([p(*q) for q in pts], colour, colour, 1.5, .45)
    for q in corners:
        s.line(*p(*q), *p(q[0], q[1], z0), GREY, 1, '3 5')
    q = corners[2]
    s.line(*p(*q), *p(x0, q[1], q[2]), GREY, 1, '3 5')
    s.line(*p(*corners[3]), *p(0, y0, 3), GREY, 1, '3 5')
    s.poly([p(*q) for q in corners], COPPER, INK, 2, .85)
    s.arrow(*p(0, 0, 0), *p(*U), INK, 3.5, head=14)
    s.arrow(*p(0, 0, 0), *p(*V), INK, 3.5, head=14)
    m = p(.62, 1.05, 0)
    s.text(m[0] - 8, m[1] + 22, 'u', size=18, bold=True)
    m = p(0, .5, 1.5)
    s.text(m[0] - 14, m[1], 'v', size=18, bold=True)
    for (pts, _, value), shift in zip(shadows, ((-44, 14), (0, 6), (14, -26)), strict=True):
        q = [p(*k) for k in pts]
        x, y = sum(k[0] for k in q) / 4 + shift[0], sum(k[1] for k in q) / 4 + shift[1]
        s.text(x, y, num(value), size=24, bold=True)
    m = p(1.7, 3.2, z0)
    s.text(m[0], m[1], t['floor'], GREY, size=15)
    m = p(1.38, y0, -.7)
    s.text(m[0], m[1], t['wall'][0], GREY, size=15)
    m = p(x0, 3.1, -.7)
    s.text(m[0], m[1], t['wall'][1], GREY, size=15)
    return s


def gauges(t, num):
    s = Sheet(700, 320)
    lab = label(U, V)
    s.poly([(24, 140), (40, 122), (194, 122), (194, 206), (24, 206)], '#fbf4df', INK, 2)
    s.text(110, 146, t['kinds'], size=14)
    for i, v in enumerate(lab):
        s.cell(44 + 48 * i, 158, 40, 36, num(v), (BLUE, GREEN, ORANGE)[i], .35, bold=True)
    for k, g in enumerate(GAUGES):
        y = 56 + 104 * k
        s.arrow(204, 164, 282, y, GREY, 2)
        s.text(382, y - 28, t['gauges'][k], bold=True, size=15)
        for i, v in enumerate(g):
            s.cell(298 + 58 * i, y - 18, 50, 36, num(v), (BLUE, GREEN, ORANGE)[i], .18)
        s.arrow(476, y, 520, y, GREY, 2)
        x, r = 610, 44
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
        s.text(x, y - 14, t['shows'], GREY, size=14)
        s.text(x, y + 22, num(read(g, lab)), size=30, bold=True)
    return s


def five(t, num):
    s = Sheet(700, 240)
    x = 26
    for (u, v), unit in zip(FIVE, (30,) * 5, strict=True):
        lo, hi = min(0, u[0], v[0]), max(u[0] + v[0], 3)
        top = 6
        p = Plane(x - lo * unit, 166, unit)
        for i in range(lo, hi + 1):
            s.line(*p(i, 0), *p(i, 4 if hi < 4 else top - 2), '#e4dfd2', 1)
        for j in range(0, 5):
            s.line(*p(lo, j), *p(hi, j), '#e4dfd2', 1)
        value = label(u, v)[0]
        if value:
            s.poly([p(0, 0), p(*u), p(*add(u, v)), p(*v)], BLUE if value > 0 else ORANGE, INK, 2, .5)
            s.arrow(*p(0, 0), *p(*v), INK, 2.5, head=9)
            s.arrow(*p(0, 0), *p(*u), INK, 3.5, head=11)
        else:
            s.line(*p(0, 0), *p(1.5, 3), INK, 3)
        s.text(p((lo + hi) / 2, 0)[0], 210, num(value), size=22, bold=True)
        x += (hi - lo) * unit + 38
    s.rect(14, 172, 672, 12, '#c9a26b', INK, 1.5, 3)
    return s


def rack(t, num):
    s = Sheet(700, 390)
    for k in range(5):
        choice = [''.join(map(str, c)) for c in combinations((1, 2, 3, 4), k)]
        x = 26 + 132 * k
        s.text(x + 60, 28, t['edges'][k], bold=True, size=15)
        for i, w in enumerate(choice):
            y = 46 + 48 * i
            s.rect(x, y, 120, 42, (SAND, BLUE, GREEN, ORANGE, '#7a5ba6')[k], INK, 1.5, 4, 1 if k == 0 else .25)
            s.text(x + 60, y + 27, w or t['none'], size=18 if w else 15, bold=True)
        s.text(x + 60, 374, num(len(choice)), size=24, bold=True)
    s.line(20, 344, 680, 344, INK, 3)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=200)
    return s


def draw(lang, t, num):
    for n, (title, one) in enumerate(zip(t['titles'], (lift, graph, room, gauges, five, rack, road), strict=True), 1):
        one(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
