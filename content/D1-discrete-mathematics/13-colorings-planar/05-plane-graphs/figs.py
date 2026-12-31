"""The pictures of D1 13.5: the plan of twenty islands, the duck, the storm and the walk around the sea."""
import kit
from sheet import BLUE, INK, ORANGE, Sheet, both
from sums import BRIDGES, THIRTY, painter, plan, ring

SEA, SAND = '#d7e9f5', '#e9dfc4'
TEXT = {
    'en': dict(
        cross='two bridges cross', none='no bridge crosses', gone='gone', less1='bridges − 1, waters − 1', less2='islands − 1, bridges − 1', walk='6 steps around the sea',
        road=[('A dot for an island', 'a duck finds the waters'), ('Do not forget', 'the open sea'), ('Five plans', 'each time two'), ('The storm', 'the count stands still'), ('One island, one sea', '1 − 0 + 1 = 2'), ('k pieces', 'the count is k + 1')],
        titles=['A table with a large plan of twenty islands and thirty bridges. The painter, Oliver and Alice stand around it, and the cat sits on a corner of the paper. Beside it are cups of blue paint',
                'Four islands, all joined. On the left in a square, where two bridges cross. On the right one island in the middle of the other three, with the numbers 1 to 4 in the waters',
                'A square of islands A, C, E and F with a bridge across from A to E and a bridge from E to K. The waters have the numbers 1, 2 and 3, and 3 is the sea',
                'Four small drawings. Above, a bridge of a square falls and two waters become one. Below, an end island goes with its bridge and the only water stays',
                'Two triangles of islands far from each other. The waters have the numbers 1, 2 and 3, and 3 is the sea around both',
                'On the left the plan with numbers in the twelve waters. On the right a town with five islands and a dashed walk around it, which goes along the bridge to K twice',
                'Six boxes: a dot for an island, do not forget the sea, five plans, the storm, one island in one sea, k pieces']),
    'vi': dict(
        cross='hai cây cầu cắt nhau', none='không cây cầu nào cắt nhau', gone='mất', less1='cầu − 1, vùng nước − 1', less2='đảo − 1, cầu − 1', walk='6 bước đi quanh biển',
        road=[('Đảo là một chấm', 'vịt tìm ra vùng nước'), ('Đừng quên', 'cả biển khơi'), ('Năm bản đồ', 'lần nào cũng là hai'), ('Cơn bão', 'kết quả đứng yên'), ('Một đảo, một biển', '1 − 0 + 1 = 2'), ('k mảnh', 'kết quả là k + 1')],
        titles=['Một cái bàn trải bản đồ lớn có hai mươi hòn đảo và ba mươi cây cầu. Bác thợ sơn, Oliver và Alice đứng quanh bàn, con mèo ngồi ở một góc giấy. Bên cạnh là những chén sơn xanh',
                'Bốn đảo đôi một nối với nhau. Bên trái là hình vuông có hai cây cầu cắt nhau. Bên phải một đảo ở giữa ba đảo kia, các vùng nước có số từ 1 đến 4',
                'Hình vuông có các đảo A, C, E, F, một cây cầu bắc chéo từ A sang E và một cây cầu từ E ra K. Các vùng nước có số 1, 2 và 3, số 3 là biển',
                'Bốn hình nhỏ. Ở trên, một cây cầu của hình vuông bị sập, hai vùng nước nhập làm một. Ở dưới, một đảo cuối đường mất cùng cây cầu, vùng nước duy nhất vẫn còn',
                'Hai tam giác đảo ở xa nhau. Các vùng nước có số 1, 2 và 3, số 3 là biển quanh cả hai',
                'Bên trái là bản đồ có số trong mười hai vùng nước. Bên phải là thị trấn năm đảo và đường đứt nét đi quanh nó, đi dọc cây cầu ra K hai lần',
                'Sáu ô: đảo là một chấm, đừng quên biển, năm bản đồ, cơn bão, một đảo một biển, k mảnh']),
}


def town(s, at, lines, r=7, names=None, width=3):
    for a, b in lines:
        s.line(*at[a], *at[b], '#8a6a42', width)
    for d, (x, y) in at.items():
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="1.8"/>')
        if names:
            s.text(x, y + 5, names[d], bold=True, size=15)


def duck(s, x, y, k=1.0):
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"><path d="M-14 0Q-12 10 0 10Q14 10 16 -4L6 -2Q-2 -6 -14 0Z" fill="#fff"/>'
          f'<circle cx="-12" cy="-7" r="6.5" fill="#fff"/><path d="M-18 -8L-26 -5L-18 -3Z" fill="#e9a23b"/><circle cx="-14" cy="-8.5" r="1.1" fill="{INK}"/></g>')


def cup(s, x, y):
    s.poly([(x - 9, y - 14), (x + 9, y - 14), (x + 6, y), (x - 6, y)], '#fff', INK, 1.5)
    s.add(f'<ellipse cx="{x}" cy="{y - 14}" rx="9" ry="3.2" fill="{BLUE}" stroke="{INK}" stroke-width="1.5"/>')


def number(s, x, y, n):
    s.text(x, y + 6, str(n), BLUE, bold=True, size=18)


def draw(lang, t, num):
    s = Sheet(700, 400)
    s.add(painter(64, 300, 1.05, 1, 16), kit.person('oliver', 612, 300, 1.02, -1, 22), kit.person('alice', 668, 304, .98, -1, -20))
    s.poly([(120, 214), (580, 214), (650, 372), (50, 372)], '#b98a55', INK, 2)
    s.poly([(50, 372), (650, 372), (650, 388), (50, 388)], '#8a6238', INK, 2)
    s.rect(140, 14, 420, 322, '#fff', '#b9a77c', 2)
    s.rect(150, 24, 400, 302, SEA)
    town(s, plan(350, 186, 1.42, .95), THIRTY, 7)
    s.add(kit.cat(528, 338, .82))
    for i in range(12):
        cup(s, 86 + 48 * i, 364)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 300)
    for x in (10, 360):
        s.rect(x, 10, 330, 240, SEA, r=8)
    at = dict(a=(95, 50), b=(255, 50), c=(255, 210), d=(95, 210))
    town(s, at, [*ring('abcd'), ('a', 'c'), ('b', 'd')], 12)
    at = dict(a=(525, 36), b=(425, 210), c=(625, 210), m=(525, 146))
    town(s, at, [*ring('abc'), ('a', 'm'), ('b', 'm'), ('c', 'm')], 12)
    for i, (x, y) in enumerate([(492, 128), (558, 128), (525, 188), (400, 60)]):
        number(s, x, y, i + 1)
    duck(s, 640, 74)
    s.text(175, 280, t['cross'], bold=True)
    s.text(525, 280, t['none'], bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 260)
    s.rect(130, 10, 440, 240, SEA, r=8)
    at = dict(A=(230, 50), C=(360, 50), E=(360, 180), F=(230, 180), K=(480, 216))
    town(s, at, BRIDGES, 14, {d: d for d in at}, 4)
    for i, (x, y) in enumerate([(318, 92), (272, 138), (480, 90)]):
        number(s, x, y, i + 1)
    duck(s, 520, 130)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 400)
    for y in (10, 206):
        for x in (10, 400):
            s.rect(x, y, 290, 150, SEA, r=8)
        s.arrow(314, y + 75, 386, y + 75, INK, 3)
    for x in (0, 390):
        at = dict(a=(90 + x, 40), b=(180 + x, 40), c=(180 + x, 130), d=(90 + x, 130))
        lines = ring('abcd')
        town(s, at, lines[:1] + lines[2:] if x else lines, 11)
        if not x:
            number(s, 135, 85, 1)
        number(s, 250 + x, 85, 1 if x else 2)
        at = dict(a=(60 + x, 280), b=(125 + x, 250), c=(190 + x, 290), d=(125 + x, 322))
        lines = [('a', 'b'), ('b', 'c'), ('b', 'd')]
        if x:
            del at['c']
            lines.remove(('b', 'c'))
        town(s, at, lines, 11)
        number(s, 255 + x, 240, 1)
    s.line(180, 40, 180, 130, ORANGE, 7)
    s.line(125, 250, 190, 290, ORANGE, 7)
    for x, y in ((180, 40), (180, 130), (125, 250)):
        s.dot(x, y, SAND, 11)
        s.ring(x, y, 11, 11, INK, 1.8, '')
    s.dot(190, 290, ORANGE, 11)
    s.text(350, 184, t['less1'], bold=True)
    s.text(350, 380, t['less2'], bold=True)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 220)
    s.rect(10, 10, 680, 200, SEA, r=8)
    town(s, dict(a=(160, 45), b=(80, 170), c=(240, 170)), ring('abc'), 12)
    town(s, dict(a=(540, 45), b=(460, 170), c=(620, 170)), ring('abc'), 12)
    for i, (x, y) in enumerate([(160, 132), (540, 132), (350, 80)]):
        number(s, x, y, i + 1)
    duck(s, 352, 150, 1.2)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 340)
    s.rect(10, 10, 336, 320, SEA, r=8)
    s.rect(360, 10, 330, 320, SEA, r=8)
    at = plan(178, 178, 1.42, 1.0)
    town(s, at, THIRTY, 5, None, 2.5)
    faces = [range(16, 21)] + [(i + 10, i + 15, i % 5 + 16, i % 5 + 11, i % 5 + 6) for i in range(1, 6)] + [(i, i % 5 + 1, i % 5 + 6, i + 10, i + 5) for i in range(1, 6)]
    for n, face in enumerate(faces):
        x, y = (sum(at[d][i] for d in face) / 5 - 178 for i in (0, 1))
        out = 1.05 if n > 5 else 1
        number(s, 178 + out * x, 178 + out * y, n + 1)
    number(s, 318, 40, 12)
    at = dict(A=(420, 70), C=(540, 70), E=(540, 190), F=(420, 190), K=(640, 250))
    town(s, at, BRIDGES, 13, {d: d for d in at}, 4)
    s.path('M400 58Q400 48 412 48H550Q564 48 564 60V178L652 228Q668 240 660 262Q650 276 630 270L536 214H412Q398 214 398 200Z', stroke=ORANGE, width=3, extra='stroke-dasharray="8 6"')
    s.arrow(470, 48, 490, 48, ORANGE, 3)
    s.text(525, 312, t['walk'], bold=True)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
