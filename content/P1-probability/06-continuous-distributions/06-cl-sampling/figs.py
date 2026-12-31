"""The six pictures of P1 6.6, drawn from the list and the curves in sums.py."""
from math import cos, exp, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EDGES, HALF, LATE, MEAN, back, counts, evenings, from_hill, gamma, hill, nine, visit, visits

GREEN, WALL, PURPLE, TEA = '#398d76', '#eef2ea', '#7a5ba6', '#e8c493'
HIGH = 4500
TEXT = {
    'en': dict(
        thirty='30 guests at half past seven', stay='who is still here at nine?', names=['flat', 'lamp', 'hill', 'gamma'], minutes='minutes',
        beyond='still there at nine', two=['gamma: 7 of 1000', 'hill: 1.35 of 1000'], heights='height U', made='made-up visits, in minutes',
        grids=['gamma: 198 evenings', 'hill: 37 evenings'],
        road=[('A list as bars', 'areas are shares'), ('Four curves', 'two of them stay'), ('After nine', 'five times as many'),
              ('Across and down', 'made-up guests'), ('Recipes', 'new laws from old ones'), ('A thousand evenings', 'as good as the curve')],
        titles=['The tea mistress and the inspector stand before a long list. A clock on the wall shows nine. Under it stands an empty bench',
                'The same seven bars four times, each time with another curve, and an arrow to the very low bar of 7 guests over 90 minutes: a flat one, a falling one, a symmetric hill, and a hill that leans to the left with a longer end on the right',
                'Two falling curves between 85 and 120 minutes. The orange gamma curve lies high above the blue hill, and the areas beyond 90 are coloured',
                'A curve that climbs from 0 to 1 between 0 and 100 minutes. Ten horizontal lines at equal distances reach it, and from there ten lines go down to 23, 30, 34, 38, 42, 45, 49, 54, 60 and 72',
                'Two fields of a thousand small squares. In the left one 198 squares are coloured, 22 of them dark, in the right one 37',
                'Six steps: a list as bars, four curves, after nine, across and down, recipes, a thousand evenings']),
    'vi': dict(
        thirty='30 người khách lúc bảy rưỡi', stay='chín giờ ai còn ở đây?', names=['đường phẳng', 'ngọn đèn', 'ngọn đồi', 'gamma'], minutes='phút',
        beyond='chín giờ vẫn còn ở quán', two=['gamma: 7 trong 1000', 'ngọn đồi: 1,35 trong 1000'], heights='độ cao U', made='lần ghé quán bịa ra, tính bằng phút',
        grids=['gamma: 198 tối', 'ngọn đồi: 37 tối'],
        road=[('Danh sách thành cột', 'diện tích là tỉ lệ'), ('Bốn đường cong', 'còn lại hai đường'), ('Sau chín giờ', 'nhiều gấp năm lần'),
              ('Đi ngang, đi xuống', 'những người khách bịa'), ('Các cách pha chế', 'thêm nhiều phân phối'), ('Một nghìn buổi tối', 'chỉ tốt bằng đường cong')],
        titles=['Bà chủ quán và ông thanh tra đứng trước một danh sách dài. Đồng hồ trên tường chỉ chín giờ. Phía dưới là chiếc ghế dài trống',
                'Vẫn bảy cột ấy vẽ bốn lần, mỗi lần với một đường cong khác, và một mũi tên chỉ vào cột rất thấp của 7 người quá 90 phút: đường phẳng, đường đi xuống, ngọn đồi cân đối, và đường cong ngả về trái có đuôi dài bên phải',
                'Hai đường cong đi xuống từ 85 đến 120 phút. Đường gamma màu cam nằm cao hơn hẳn ngọn đồi màu xanh, diện tích từ 90 trở đi được tô màu',
                'Một đường cong leo từ 0 lên 1 trong khoảng 0 đến 100 phút. Mười đường ngang cách đều nhau chạm vào nó, rồi từ đó mười đường đi xuống 23, 30, 34, 38, 42, 45, 49, 54, 60 và 72',
                'Hai ô lớn, mỗi ô có một nghìn hình vuông nhỏ. Bên trái có 198 hình được tô màu, trong đó 22 hình sẫm, bên phải có 37',
                'Sáu bước: danh sách thành cột, bốn đường cong, sau chín giờ, đi ngang đi xuống, các cách pha chế, một nghìn buổi tối']),
}


def path(x, y, high, g, a, b, n=180):
    return [(x(a + (b - a) * k / n), y - high * g(a + (b - a) * k / n)) for k in range(n + 1)]


def floor(s, x, y, marks, words, name=None, right=660, down=44):
    for v, w in zip(marks, words, strict=True):
        s.line(x(v), y, x(v), y + 5, GREY, 1.5)
        s.text(x(v), y + 22, w, size=14)
    if name:
        s.text(right, y + down, name, at='end', size=14)


def bench(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, WALL)
    s.rect(0, 272, 700, 28, SAND)
    s.rect(196, 30, 116, 214, '#fffdf6', INK, 2, 3)
    for k in range(12):
        s.line(210, 50 + 16 * k, 210 + 40 + 11 * (k * 5 % 4), 50 + 16 * k, GREY, 2)
        s.line(276, 50 + 16 * k, 296, 50 + 16 * k, INK, 2)
    s.dot(500, 92, '#ffffff', 44)
    s.ring(500, 92, 44, None, INK, 3, None)
    for k in range(12):
        a = pi * k / 6
        s.line(500 + 36 * sin(a), 92 - 36 * cos(a), 500 + 41 * sin(a), 92 - 41 * cos(a), INK, 2)
    s.line(500, 92, 474, 92, INK, 5)
    s.line(500, 92, 500, 58, INK, 3)
    s.rect(390, 210, 236, 12, '#8a6a4a', INK, 1.5, 2)
    for x in (402, 604):
        s.rect(x, 222, 10, 50, '#8a6a4a', INK, 1.5, 1)
    s.text(500, 32, t['thirty'], size=16, bold=True)
    s.text(500, 164, t['stay'], size=16, bold=True)
    s.add(kit.person(('clara', dict(coat='#4f6d7a', hair='#5c4a42')), 60, 272, 1.1, 1), kit.person(('dealer', dict(coat='#4b5563', hair='#8d8a86')), 136, 272, 1.15, 1))
    return s


def four(t, num):
    s = Sheet(700, 400)
    share = counts(visits())
    curves = (lambda v: 1 / (2 * HALF) if abs(v - MEAN) < HALF else 0, lambda v: exp(-v / MEAN) / MEAN, hill, gamma)
    for k, (g, name, colour) in enumerate(zip(curves, t['names'], (PURPLE, GREEN, BLUE, ORANGE), strict=True)):
        left, y = 44 + 340 * (k % 2), 168 + 190 * (k // 2)
        x = lambda v, left=left: left + v * 2.5
        for a, c in zip(EDGES, share, strict=True):
            w = 15 if a < 90 else 30
            s.rect(x(a) + .5, y - HIGH * c / 1000 / w, 2.5 * w - 1, HIGH * c / 1000 / w, TEA)
        s.text(x(105), y - 30, share[-1], size=15, bold=True)
        s.arrow(x(105), y - 24, x(105), y - 5, INK, 1.5)
        s.curve(path(x, y, HIGH, g, 0, 116, 464), colour, 3)
        s.line(x(0), y, x(120), y, GREY, 2)
        s.text(x(118), y - 104, name, colour, 'end', 17, True)
        for v in (0, 15, 30, 45, 60, 75, 90):
            s.text(x(v), y + 17, v, size=14)
        s.text(x(120), y + 17, t['minutes'], at='end', size=14)
    return s


def late(t, num):
    s = Sheet(700, 350)
    x, y, high = lambda v: 60 + (v - 85) * 17, 292, 40 * HIGH
    for g, fill in ((gamma, '#f3b98a'), (hill, '#a9cbe8')):
        s.poly([(x(LATE), y)] + path(x, y, high, g, LATE, 120) + [(x(120), y)], fill)
    for g, colour in ((gamma, ORANGE), (hill, BLUE)):
        s.curve(path(x, y, high, g, 85, 120), colour, 3.5)
    s.line(x(85), y, x(120), y, GREY, 2)
    s.line(x(LATE), y, x(LATE), 40, INK, 2, '6 5')
    s.arrow(x(LATE) + 8, 52, x(LATE) + 50, 52, INK, 2)
    s.text(x(LATE) + 60, 57, t['beyond'], at='start', size=16, bold=True)
    s.text(x(97), 178, t['two'][0], ORANGE, 'start', 16, True)
    s.text(x(105), 246, t['two'][1], BLUE, 'start', 16, True)
    s.arrow(x(104.6), 246, x(93), 274, BLUE, 2)
    floor(s, x, y, range(85, 121, 5), range(85, 121, 5), t['minutes'], x(120))
    return s


def across(t, num):
    s = Sheet(700, 370)
    x, y, high = lambda v: 70 + v * 5.8, 310, 260
    for k in range(10):
        u = (k + .5) / 10
        v = back(nine, u)
        s.line(x(0), y - high * u, x(v), y - high * u, '#8fb5dc', 1.8)
        s.line(x(v), y - high * u, x(v), y, '#eaa673', 1.8)
        s.dot(x(v), y - high * u, INK, 3.5)
        s.dot(x(v), y, ORANGE, 5)
        s.text(x(v), y + 22, round(v), size=14)
    s.curve(path(x, y, high, nine, 0, 100), INK, 3.5)
    s.line(x(0), y, x(103), y, GREY, 2)
    s.line(x(0), y, x(0), 40, GREY, 2)
    for v in (0, .5, 1):
        s.text(x(0) - 10, y - high * v + 5, num(v, 1) if v == .5 else int(v), at='end', size=14)
    s.text(x(0) - 40, 28, t['heights'], BLUE, 'start', 15, True)
    s.text(x(0), y + 22, 0, size=14)
    s.text(x(100), y + 22, 100, size=14)
    s.text(x(103), y + 48, t['made'], ORANGE, 'end', 15, True)
    return s


def grids(t, num):
    s = Sheet(700, 270)
    for left, make, name, colour in ((30, visit, t['grids'][0], ORANGE), (370, from_hill, t['grids'][1], BLUE)):
        s.text(left, 34, name, colour, 'start', 16, True)
        for k, c in enumerate(evenings(make)):
            s.rect(left + 7.5 * (k % 40), 52 + 7.5 * (k // 40), 6.3, 6.3, '#7a2e00' if c > 1 else colour if c else PALE)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=208)
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((bench, four, late, across, grids, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
