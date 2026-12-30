"""The eight pictures of G1 11.4: thin sets, one turn of the game, four turns, fractions, two kinds of small, rooms with lids, posts."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import GAME, HUNT, START

LINES = (.02, .09, .13, .24, .31, .33, .45, .52, .6, .63, .74, .83, .86, .97)  # some residents of the castle
BAIRE = ('dealer', dict(coat='#4b6b62', hair='#4a3a2c'))

TEXT = {
    'en': dict(
        dot='a dot', thread='a thread', blot='a blot', free='free', none='nothing free', far='r/2', old='radius r', new='radius r/4', cloth='thread', cm='cm',
        flag='flag', nobody='and so on: no house at the end', length='length 0', whole='full length', thin='a list of thin sets', thick='not a list of thin sets',
        sets=['the fractions', 'the residents', 'those who were sent away', 'the whole road'],
        room='compact', inside='a point in all rooms', numbers=['1', '1/2', '1/3', '1/4', '1/5'],
        boxes=[('Thin', 'a free disc everywhere'), ('Meagre', 'a list of thin sets'), ('The game', 'away and smaller'),
               ('Complete', 'the walk arrives'), ('Baire space', 'somebody in each region'), ('Compact rooms', 'no ruler needed')],
        titles=['Three discs, one with a dot, one with a thread and one inside a blot. The first two have a smaller free disc in them',
                'A disc of radius r with a thread through its centre, and beside the thread a disc of radius r/4 whose centre is r/2 away',
                'Four discs with radius 40, 10, 2.5 and 0.625 centimetres, each with a thread through the centre and the next disc beside it',
                'Four strips. The flags 1/2, 1/3, 1/4 and 3/11 stand in the intervals, and the next interval lies beside the flag',
                'A table of four sets: the fractions, the residents, those who were sent away, and the whole road',
                'Three rooms of irregular shape, one in the other, each beside the next thread. A point lies in all of them',
                'A line with the posts 1, 1/2, 1/3 and so on, each in a small dashed interval, and the point 0',
                'Six steps: thin, meagre, the game, complete, Baire space, compact rooms']),
    'vi': dict(
        dot='một dấu chấm', thread='một sợi chỉ', blot='một vết mực', free='trống', none='hết chỗ trống', far='r/2', old='bán kính r', new='bán kính r/4', cloth='sợi chỉ', cm='cm',
        flag='cờ', nobody='và cứ thế: cuối đường không có nhà', length='độ dài 0', whole='trọn độ dài', thin='một danh sách tập mảnh', thick='không gộp được như thế',
        sets=['các phân số', 'cư dân lâu đài', 'những ai bị mời về', 'cả con đường'],
        room='compact', inside='điểm nằm trong mọi phòng', numbers=['1', '1/2', '1/3', '1/4', '1/5'],
        boxes=[('Mảnh', 'đâu cũng còn chỗ trống'), ('Phạm trù thứ nhất', 'danh sách tập mảnh'), ('Trò chơi', 'ra xa và nhỏ đi'),
               ('Đầy đủ', 'chuyến đi tới nơi'), ('Không gian Baire', 'vùng nào cũng có người'), ('Phòng compact', 'không cần thước')],
        titles=['Ba hình tròn: một hình có dấu chấm, một hình có sợi chỉ, một hình nằm trong vết mực. Hai hình đầu chứa một hình tròn trống',
                'Hình tròn bán kính r có sợi chỉ đi qua tâm, và bên cạnh sợi chỉ là hình tròn bán kính r/4 có tâm cách đó r/2',
                'Bốn hình tròn bán kính 40; 10; 2,5 và 0,625 xăng-ti-mét, hình nào cũng có sợi chỉ qua tâm và hình tròn tiếp theo bên cạnh',
                'Bốn băng. Các lá cờ 1/2, 1/3, 1/4 và 3/11 cắm trong các khoảng, khoảng tiếp theo nằm bên cạnh lá cờ',
                'Bảng gồm bốn tập: các phân số, cư dân lâu đài, những ai bị mời về, cả con đường',
                'Ba căn phòng hình thù bất kỳ lồng vào nhau, phòng nào cũng tránh sợi chỉ kế tiếp. Một điểm nằm trong tất cả',
                'Đường thẳng với các cột 1, 1/2, 1/3 và cứ thế, mỗi cột nằm trong một khoảng nhỏ nét đứt, và điểm 0',
                'Sáu bước: mảnh, phạm trù thứ nhất, trò chơi, đầy đủ, không gian Baire, phòng compact']),
}


def disc(s, x, y, r, colour=BLUE, opacity=.13, width=2.5):
    """A disc with its edge."""
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="{width}"/>')


def thin(t, num):
    s = Sheet(700, 270)
    for x, name in ((120, t['dot']), (350, t['thread']), (580, t['blot'])):
        s.text(x, 252, name, bold=True)
    disc(s, 120, 120, 88)
    s.dot(112, 128, INK, 6)
    disc(s, 156, 82, 28, ORANGE, .3)
    s.text(156, 87, t['free'], size=14)
    disc(s, 350, 120, 88)
    s.curve([(236, 170), (278, 146), (306, 158), (336, 130), (372, 128), (398, 92), (430, 80), (464, 54)], INK, 2.5)
    disc(s, 386, 160, 28, ORANGE, .3)
    s.text(386, 165, t['free'], size=14)
    s.path('M478 116C470 60 520 14 586 18C650 12 694 66 684 124C690 186 640 226 580 220C520 230 474 180 478 116Z', fill=INK, opacity=.32)
    disc(s, 580, 120, 58, BLUE, .1, 3)
    s.text(580, 125, t['none'], size=14, bold=True)
    return s


def turn(t, num):
    s = Sheet(700, 350)
    x, y, r = 270, 165, 146
    disc(s, x, y, r)
    s.line(x, 4, x, 344, INK, 3)
    disc(s, x + r / 2, y, r / 4, ORANGE, .3)
    s.dot(x, y, BLUE, 5)
    s.dot(x + r / 2, y, ORANGE, 5)
    s.size(x, y + 62, x + r / 2, y + 62, t['far'])
    s.line(x + r / 2, y + 8, x + r / 2, y + 60, GREY, 1.2, '4 4')
    a = 2.9
    s.line(x, y, x + r * cos(a), y - r * sin(a), BLUE, 2, '6 5')
    s.text(x - 18, y - 92, t['old'], at='end', size=15)
    s.line(x + r / 2 + 14, y - 14, 452, 78, GREY, 1.2)
    s.text(458, 78, t['new'], at='start', size=15)
    s.text(x + 10, 338, t['cloth'], at='start', size=15)
    s.add(kit.person(BAIRE, 560, 290, 1, -1))
    return s


def turns(t, num):
    s = Sheet(700, 230)
    centre, r = START
    for k, (n, across, _, new, small) in enumerate(GAME[:4]):
        x, y, size = 92 + 172 * k, 100, 72
        disc(s, x, y, size)
        if across:
            s.line(x - 84, y, x + 84, y, INK, 2.5)
        else:
            s.line(x, 14, x, 186, INK, 2.5)
        scale = size / float(r)
        u, v = x + float(new[0] - centre[0]) * scale, y - float(new[1] - centre[1]) * scale
        disc(s, u, v, float(small) * scale, ORANGE, .35)
        s.text(x - 66, y - 74, str(n), bold=True)
        s.text(x, 216, f'r = {num(float(r), 3 if r < 1 else 1 if r < 10 else 0)} {t["cm"]}', size=15)
        if k < 3:
            s.arrow(x + 76, 212, x + 104, 212, GREY, 1.8)
        centre, r = new, small
    return s


def flags(t, num):
    s, x0, wide = Sheet(700, 400), 40, 620
    for k, (q, c, r, d, small) in enumerate(HUNT):
        y = 62 + 88 * k
        X = lambda v: x0 + float((v - c + r) / (2 * r)) * wide
        s.line(x0, y, x0 + wide, y, BLUE, 3)
        for e in (x0, x0 + wide):
            s.line(e, y - 9, e, y + 9, BLUE, 3)
        s.text(x0, y + 26, num(float(c - r), 3), size=14, at='start')
        s.text(x0 + wide, y + 26, num(float(c + r), 3), size=14, at='end')
        s.rect(X(d - small), y - 9, X(d + small) - X(d - small), 18, ORANGE, ORANGE, 2, opacity=.35)
        s.line(X(q), y, X(q), y - 44, INK, 2.5)
        s.poly([(X(q), y - 44), (X(q) + 24, y - 36), (X(q), y - 27)], INK)
        s.text(X(q), y + 24, f'{q}', bold=True, size=16)
        if k < 3:
            s.poly([(X(d - small), y + 11), (X(d + small), y + 11), (x0 + wide, y + 77), (x0, y + 77)], ORANGE, opacity=.09)
    s.text(350, 384, t['nobody'], size=15)
    return s


def small(t, num):
    s = Sheet(700, 310)
    X, Y, w, h = (130, 410), (56, 182), 270, 116
    s.text(X[0] + w / 2, 36, t['thin'], bold=True, size=15)
    s.text(X[1] + w / 2, 36, t['thick'], bold=True, size=15)
    s.text(62, Y[0] + h / 2 + 5, t['length'], bold=True, size=15)
    s.text(62, Y[1] + h / 2 + 5, t['whole'], bold=True, size=15)
    for k, name in enumerate(t['sets']):
        x, y = X[k % 2], Y[k // 2]
        s.rect(x, y, w, h, ORANGE if k in (1, 2) else BLUE, INK, 1.5, r=6, opacity=.12)
        s.text(x + w / 2, y + 36, name, size=16)
        a, b, v = x + 30, x + w - 30, y + 78
        if k == 0:
            for m in range(31):
                s.dot(a + (b - a) * m / 30, v, INK, 1.8)
        elif k == 1:
            for m in LINES:
                s.line(a + (b - a) * m, v - 11, a + (b - a) * m, v + 11, INK, .9)
        else:
            s.rect(a, v - 11, b - a, 22, ORANGE if k == 2 else BLUE, opacity=.75)
            if k == 2:
                for m in LINES:
                    s.line(a + (b - a) * m, v - 12, a + (b - a) * m, v + 12, '#fff', .9)
    return s


def lids(t, num):
    s = Sheet(700, 330)

    def room(x, y, a, b, lean, colour, opacity):
        pts = []
        for k in range(48):
            u = 2 * pi * k / 48
            q = 1 + .09 * sin(3 * u + lean) + .06 * cos(2 * u - lean)
            pts.append((x + a * q * cos(u), y + b * q * sin(u)))
        s.poly(pts, colour, colour, 2.8, opacity)
        s.poly(pts, 'none', colour, 2.8)

    room(250, 165, 200, 140, .4, BLUE, .1)
    s.curve([(30, 222), (110, 190), (180, 178), (246, 132), (320, 92), (390, 40), (440, 18)], INK, 2.5)
    room(318, 212, 96, 62, 1.3, BLUE, .16)
    s.curve([(196, 316), (262, 250), (330, 216), (382, 208), (474, 236)], INK, 2.5)
    room(314, 186, 30, 17, .2, ORANGE, .5)
    s.dot(316, 187, INK, 4.5)
    s.line(322, 184, 500, 120, GREY, 1.2)
    s.text(506, 122, t['inside'], at='start', size=15)
    s.text(150, 120, t['room'], bold=True)
    return s


def posts(t, num):
    s, x0, wide = Sheet(700, 190), 50, 590
    y = 120
    s.line(x0 - 14, y, x0 + wide + 34, y, GREY, 1.5)
    for n in range(1, 31):
        x = x0 + wide / n
        half = wide / (n * (n + 1)) * (.42 if n > 1 else .1)
        if n < 7:
            s.rect(x - half, y - 20, 2 * half, 40, BLUE, opacity=.16)
            for e in (x - half, x + half):
                s.line(e, y - 20, e, y + 20, BLUE, 1.6, '4 3')
        s.line(x, y, x, y - (60 if n < 6 else 40), INK, 3 if n < 8 else 1.4)
        if n < 6:
            s.text(x, y + 46, t['numbers'][n - 1], size=15)
    s.dot(x0, y, ORANGE, 6)
    s.text(x0, y + 46, '0', bold=True)
    return s


def way(t, num):
    s = Sheet(700, 204)
    s.road(t['boxes'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((thin, turn, turns, flags, small, lids, posts, way)):
        make(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
