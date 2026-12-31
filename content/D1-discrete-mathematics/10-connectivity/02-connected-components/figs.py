"""The eight pictures of D1 10.2. The maps are drawn from the lists in sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BRIDGES, COUNT, FIVES, NINE, STOPS, groups

TEXT = {
    'en': dict(self='to oneself', back='there and back', third='by way of a third', card='a card to himself', loaves='loaves: {}', groups='{} groups', none='no bridge', b3='AB, BC, CD', b4='DA closes the ring', b7='all seven',
               other='five stops without a bridge', full='nine bridges between five stops', shared='gets two ends', seven='the seven other islands', half='five islands, each with four bridges',
               road=[('Who reaches whom?', 'A to C, by way of B'), ('Three rules', 'to oneself, back, on'), ('Components', 'nobody is in two'), ('Ten stops, 7 bridges', '4 groups, 4 landings'), ('Too few bridges?', 'at least n − m groups'), ('Half of the others?', 'surely one piece')],
               titles=['Ten ferry stops A to J and seven bridges; J is alone, and a rowing boat lies beside it', 'Three small drawings: J with a loop, A and C joined by B in both directions, E to G by way of F',
                       'The ten stops in four coloured groups with four, three, two and one loaves', 'Four maps with no bridge, three, four and seven bridges, and the number of groups',
                       'Five stops with nine bridges between them, and five stops without a bridge', 'X and Y above and below seven islands; four lines from each, and one island gets two lines',
                       'Two groups of five islands, all joined inside each group; X is in one and Y in the other', 'Six steps from the walk to the groups and to the two rules of number']),
    'vi': dict(self='đến được với chính mình', back='sang rồi về', third='qua một người thứ ba', card='thiệp gửi cho mình', loaves='số bánh: {}', groups='{} nhóm', none='chưa có cầu', b3='AB, BC, CD', b4='DA khép thành vòng', b7='đủ bảy cây',
               other='năm bến không có cầu', full='chín cây cầu giữa năm bến', shared='nhận hai đầu cầu', seven='bảy đảo còn lại', half='năm đảo, mỗi đảo bốn cây cầu',
               road=[('Ai đến được với ai?', 'A sang C, ghé qua B'), ('Ba quy tắc', 'tự đến, quay về, đi tiếp'), ('Các thành phần', 'không ai ở hai nhóm'), ('Mười bến, bảy cầu', '4 nhóm, 4 lần cập bến'), ('Quá ít cầu?', 'ít nhất n − m nhóm'), ('Nối với một nửa?', 'chắc chắn liền một mảnh')],
               titles=['Mười bến đò từ A đến J và bảy cây cầu; J đứng một mình, bên cạnh có chiếc thuyền con', 'Ba hình nhỏ: J với một vòng quay về chính nó, A và C nối qua B theo cả hai chiều, E đến G qua F',
                       'Mười bến chia thành bốn nhóm có màu, với bốn, ba, hai và một ổ bánh', 'Bốn bản đồ có 0, ba, bốn và bảy cây cầu, kèm số nhóm',
                       'Năm bến với chín cây cầu ở giữa, và năm bến không có cầu', 'X ở trên và Y ở dưới bảy đảo; mỗi bên có bốn nét nối, và một đảo nhận hai nét',
                       'Hai nhóm năm đảo, trong mỗi nhóm mọi đảo nối với nhau; X ở nhóm này, Y ở nhóm kia', 'Sáu bước từ đường đi đến các nhóm và đến hai quy tắc về số']),
}
PLACE = dict(A=(70, 70), B=(190, 60), C=(205, 170), D=(80, 185), E=(310, 80), F=(400, 140), G=(320, 205), H=(500, 65), I=(585, 125), J=(530, 215))
PLAIN = '#b9b2a2'


def stop(s, n, x, y, hot=False, r=17):
    s.dot(x, y, INK, r + 1.5)
    s.dot(x, y, ORANGE if hot else SAND, r)
    s.text(x, y + 5.5, n, size=16 if r > 12 else 14, bold=True)


def net(s, points, lines, r=17, width=4, hot=(), colour=PLAIN):
    for a, b in lines:
        s.line(*points[a], *points[b], ORANGE if a + b in hot else colour, width)
    for n, p in points.items():
        stop(s, n, *p, r=r)


def ring(cx, cy, r, names, turn=-pi / 2):
    return {n: (round(cx + r * cos(turn + 2 * pi * i / len(names)), 1), round(cy + r * sin(turn + 2 * pi * i / len(names)), 1)) for i, n in enumerate(names)}


def draw(lang, t, num):
    s = Sheet(700, 270)
    net(s, PLACE, BRIDGES)
    s.path('M570 214 Q 612 222 654 210 Q 646 240 622 240 L 598 240 Q 578 238 570 214 Z', INK, INK, 1.5)
    s.line(600, 206, 628, 252, GREY, 4)
    for x, y, w in ((20, 24, 200), (250, 20, 170), (470, 26, 200), (20, 246, 170), (230, 250, 190), (450, 256, 90)):
        s.line(x, y, x + w, y, PALE, 9)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 210)
    s.path('M108 82 C 70 10 170 10 132 82', stroke=BLUE, width=3)
    s.arrow(139, 66, 131, 86, BLUE, 3, head=11)
    stop(s, 'J', 120, 105)
    s.text(120, 158, t['card'], size=14)
    s.text(120, 192, t['self'], bold=True)
    for x in (270, 350):
        s.line(x, 105, x + 80, 105, PLAIN, 5)
    s.arrow(280, 74, 422, 74, BLUE, 3)
    s.arrow(422, 136, 280, 136, BLUE, 3)
    for n, x in zip('ABC', (270, 350, 430), strict=False):
        stop(s, n, x, 105)
    s.text(350, 192, t['back'], bold=True)
    for x in (510, 590):
        s.line(x, 105, x + 72, 105, PLAIN, 5)
    s.arrow(516, 80, 578, 80, BLUE, 3)
    s.arrow(600, 80, 662, 80, BLUE, 3)
    for n, x in zip('EFG', (510, 588, 666), strict=False):
        stop(s, n, x, 105)
    s.text(588, 192, t['third'], bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 310)
    shapes = [(136, 122, 118, 106), (347, 142, 90, 106), (545, 94, 86, 68), (530, 215, 44, 40)]
    for (cx, cy, rx, ry), g in zip(shapes, groups(STOPS, BRIDGES), strict=False):
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{PALE}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 5"/>')
        s.text(cx, 290, t['loaves'].format(len(g))) if cx < 400 else s.text(636, 176 if ry > 50 else 222, t['loaves'].format(len(g)))
    net(s, PLACE, BRIDGES)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 430)
    for k, (m, label) in enumerate(((0, 'none'), (3, 'b3'), (4, 'b4'), (7, 'b7'))):
        ox, oy = 14 + 350 * (k % 2), 8 + 212 * (k // 2)
        s.rect(ox, oy, 322, 196, '#fff', GREY, 1, r=6)
        at = {n: (round(ox + 6 + x * .5, 1), round(oy + 34 + y * .6, 1)) for n, (x, y) in PLACE.items()}
        net(s, at, BRIDGES[:m], r=11, width=3.5, hot=('DA',) if m == 4 else ())
        s.text(ox + 14, oy + 26, t['groups'].format(COUNT[m]), at='start', bold=True)
        s.text(ox + 308, oy + 26, t[label], at='end', size=14)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 280)
    left = ring(180, 135, 95, 'ABCDE')
    net(s, left, [a + b for a, b in NINE])
    net(s, {n: (430 + 105 * (i % 3) - (0 if i < 3 else -52), 95 + 85 * (i // 3)) for i, n in enumerate('FGHIJ')}, [])
    s.text(180, 268, t['full'])
    s.text(535, 268, t['other'])
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 290)
    seats = [(60 + 80 * i, 145) for i in range(7)]
    for i in range(4):
        s.line(220, 40, *seats[i], BLUE, 4)
        s.line(380, 250, *seats[i + 3], ORANGE, 4)
    for i, (x, y) in enumerate(seats):
        s.dot(x, y, INK, 18.5 if i != 3 else 21)
        s.dot(x, y, SAND, 17)
    stop(s, 'X', 220, 40)
    stop(s, 'Y', 380, 250)
    s.text(292, 98, t['shared'], at='start', bold=True)
    s.text(660, 200, t['seven'], at='end')
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 270)
    for cx, name in ((180, 'X'), (520, 'Y')):
        at = ring(cx, 122, 92, [name, *range(4)])
        ns = list(at)
        for a, b in FIVES[:10]:
            s.line(*at[ns[a]], *at[ns[b]], BLUE if a == 0 and name == 'X' else ORANGE if a == 0 else PLAIN, 4)
        for n, p in at.items():
            stop(s, n if n == name else '', *p)
        s.text(cx, 256, t['half'], size=15)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
