"""The six pictures of D1 10.4. The thread, the side bridges and the second numbers come from the walk in sums.py."""
import kit
from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import BEFORE, BRIDGES, LOW, NUM, ONLY, SIDE, THREAD

TEXT = {
    'en': dict(stage=['on island 4', 'on island 5', 'on island 8', 'at the end'], number='number of arrival', second='second number', alone='no way round', two='two pieces', round='a way round',
               road=[('Into the Reeds', '10 islands, 13 bridges'), ('Go on, or go back', 'one walk, 26 crossings'), ('Side bridges', 'four, each on a ring'), ('The second number', 'the smallest within reach'), ('Larger than before', 'then no way round'), ('Graph bridges', '3 to 6 and 4 to 5')],
               titles=['Alice walks into the reeds with a piece of chalk; a green thread runs back to the jersey that Oliver wears', 'Four small maps: islands 1 to 4, islands 1 to 5, islands 1 to 8, and all ten islands',
                       'Left: the ring 1, 2, 3, 4. Right: islands 1 to 6 with a crossed-out dashed line from 5 to 6', 'The map of the Reeds with two numbers at each island: 1 (1), 2 (1), 3 (1), 4 (1), 5 (5), 6 (6), 7 (6), 8 (6), 9 (7), 10 (8)',
                       'Above: without the bridge from 3 to 6 the map falls apart. Below: without the bridge from 7 to 8 one goes 7, 9, 8', 'Six steps from the Reeds to the graph bridges']),
    'vi': dict(stage=['ở đảo 4', 'ở đảo 5', 'ở đảo 8', 'lúc kết thúc'], number='số thứ tự đến', second='số thứ hai', alone='không có lối vòng', two='hai mảnh', round='có lối vòng',
               road=[('Vào Bãi Sậy', '10 đảo, 13 cây cầu'), ('Đi tới hoặc quay lui', 'một chuyến, 26 lượt cầu'), ('Cầu phụ', 'bốn cây, đều khép vòng'), ('Con số thứ hai', 'lùi về đến đảo số mấy?'), ('Lớn hơn đảo trước', 'thì không có lối vòng'), ('Cạnh cầu', '3 sang 6 và 4 sang 5')],
               titles=['Alice cầm phấn đi vào đám sậy; một sợi len xanh chạy về áo len của Oliver', 'Bốn bản đồ nhỏ: đảo 1 đến 4, đảo 1 đến 5, đảo 1 đến 8, và cả mười đảo',
                       'Bên trái: vòng 1, 2, 3, 4. Bên phải: đảo 1 đến 6 với một nét đứt bị gạch chéo từ 5 sang 6', 'Bản đồ Bãi Sậy, mỗi đảo hai số: 1 (1), 2 (1), 3 (1), 4 (1), 5 (5), 6 (6), 7 (6), 8 (6), 9 (7), 10 (8)',
                       'Bên trên: thiếu cây cầu từ 3 sang 6 thì bản đồ rời ra. Bên dưới: thiếu cây cầu từ 7 sang 8 thì đi 7, 9, 8', 'Sáu bước từ Bãi Sậy đến các cạnh cầu']),
}
AT = {1: (80, 80), 2: (80, 215), 3: (215, 215), 4: (215, 80), 5: (325, 50), 6: (345, 200), 7: (450, 255), 8: (455, 130), 9: (570, 215), 10: (625, 90)}
WOOL, PLAIN = '#3f8f5a', '#b9b2a2'


def map_(s, k=1.0, dx=0, dy=0, points=range(1, 11), thread=THREAD, side=SIDE, r=17, wool=WOOL):
    p = {n: (dx + k * AT[n][0], dy + k * AT[n][1]) for n in points}
    for a, b in side:
        if a in p and b in p:
            s.line(*p[a], *p[b], GREY, 3, '7 7')
    for a, b in thread:
        if a in p and b in p:
            s.line(*p[a], *p[b], wool, 6)
    for n, (x, y) in p.items():
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="1.6"/>')
        s.text(x, y + 5.5, NUM[n], size=16 if r > 14 else 14, bold=True)
    return p


def cross(s, x, y, d=11):
    s.line(x - d, y - d, x + d, y + d, INK, 3.5)
    s.line(x - d, y + d, x + d, y - d, INK, 3.5)


def reed(s, x, y, h, lean):
    s.path(f'M{x} {y} Q{x + lean * .2:.0f} {y - h * .6:.0f} {x + lean} {y - h}', stroke='#7d9a55', width=3)
    s.line(x + lean, y - h, x + lean * 1.2, y - h - 17, '#7a4a2b', 7)


def draw(lang, t, num):
    s = Sheet(700, 230)
    for i in range(24):
        reed(s, 300 + 17 * i, 196, 132 + 13 * (i * 7 % 5), (i * 5 % 7) - 3)
    s.rect(0, 196, 700, 34, '#dcecef')
    s.rect(20, 188, 150, 12, SAND, INK, 1.4, 5)
    s.rect(170, 191, 330, 7, '#a98a63', INK, 1)
    s.rect(500, 188, 190, 12, SAND, INK, 1.4, 5)
    s.add(kit.person(('oliver', dict(coat=WOOL)), 92, 188, 1.15, 1, -50))
    s.path('M75 125 l5 -4 l5 4 l6 -4 l6 4 l6 -4 l6 3 V143 H75 Z', '#fff', INK, 1.2)
    s.path('M109 123 C 200 190, 330 180, 430 128', stroke=WOOL, width=3.5)
    s.add(kit.person('alice', 420, 191, 1.15, 1, 25))
    s.rect(466, 92, 7, 15, '#fff', INK, 1.2, 2)
    for i in range(5):
        reed(s, 530 + 34 * i, 204, 120 + 11 * (i * 3 % 4), 4 - i)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 372)
    for i, n in enumerate((4, 5, 8, 10)):
        dx, dy = -4 + 352 * (i % 2), 26 + 184 * (i // 2)
        if n == 4:
            map_(s, .52, dx, dy, range(1, 5), THREAD, [(4, 1)], 12)
        elif n == 5:
            map_(s, .52, dx, dy, range(1, 6), THREAD, [(4, 1)], 12)
        elif n == 8:
            map_(s, .52, dx, dy, range(1, 9), THREAD, SIDE, 12)
        else:
            map_(s, .52, dx, dy, r=12)
        s.text(dx + 26, dy + 3, t['stage'][i], at='start', bold=True, size=15)
    s.line(350, 14, 350, 358, PLAIN, 1.2)
    s.line(14, 188, 686, 188, PLAIN, 1.2)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 270)
    map_(s, 1, -10, -10, range(1, 5))
    s.line(270, 20, 270, 250, PLAIN, 1.2)
    p = {n: (260 + AT[n][0], AT[n][1] - 10) for n in range(1, 7)}
    s.line(*p[5], *p[6], ORANGE, 4, '8 8')
    map_(s, 1, 260, -10, range(1, 7))
    cross(s, (p[5][0] + p[6][0]) / 2, (p[5][1] + p[6][1]) / 2)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 346)
    p = {n: (AT[n][0], AT[n][1] + 22) for n in AT}
    for a, b in ONLY:
        s.line(*p[a], *p[b], ORANGE, 15)
    for a, b in SIDE:
        s.line(*p[a], *p[b], GREY, 3, '7 7')
    for a, b in THREAD:
        s.line(*p[a], *p[b], WOOL, 6)
    for n, (x, y) in p.items():
        s.rect(x - 31, y - 16, 62, 32, SAND, INK, 1.6, 8)
        s.text(x, y + 6, f'{NUM[n]} ({LOW[n]})', bold=True)
    s.rect(196, 307, 62, 28, SAND, INK, 1.4, 8)
    s.text(227, 327, '6 (6)', bold=True)
    s.text(186, 327, t['number'], at='end', size=15)
    s.text(268, 327, t['second'], at='start', size=15)
    s.line(440, 321, 500, 321, ORANGE, 15)
    s.line(440, 321, 500, 321, WOOL, 6)
    s.text(512, 327, t['alone'], at='start', size=15)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 420)
    for i, (e, word) in enumerate((((3, 6), t['two']), ((7, 8), t['round']))):
        dy = -8 + 210 * i
        k = .72
        side = [f for f in SIDE if f != e]
        thread = [f for f in THREAD if f != e]
        q = {n: (120 + k * AT[n][0], dy + k * AT[n][1]) for n in AT}
        if i:
            for a, b in ((7, 9), (9, 8)):
                s.line(*q[a], *q[b], ORANGE, 13)
        s.line(*q[e[0]], *q[e[1]], PLAIN, 2.5, '3 6')
        map_(s, k, 120, dy, range(1, 11), thread, side, 14, WOOL)
        mx, my = (q[e[0]][0] + q[e[1]][0]) / 2, (q[e[0]][1] + q[e[1]][1]) / 2
        cross(s, mx, my, 9)
        s.text(20, dy + 112, word, at='start', bold=True)
    s.line(14, 206, 686, 206, PLAIN, 1.2)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


assert len(BRIDGES) == 13 and all((BEFORE[b], b) in THREAD for b in range(2, 11))
both(draw, TEXT)
