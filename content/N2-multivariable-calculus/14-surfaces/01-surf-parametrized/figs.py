"""The seven pictures of N2 14.1, drawn from the numbers in sums.py."""
import sys
from math import pi, sqrt
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HOLE, PROFILES, ball, turned

sys.path.append(str(Path(__file__).resolve().parents[1]))
from round import LINEN, RoundTent, tent  # noqa: E402
from space import Space, small, steps  # noqa: E402

TEXT = {
    'en': dict(
        before='when Oliver measured', after='when he came back', east='east', north='north', up='up', flat='the cloth on the grass', heap='the cloth in the shade', stands='the tent', hole='hole',
        bluekey='u is the same', orangekey='v is the same', cut='the thread v = 2 from the side', high='height', tilt='tilt φ', turn='turn θ', top='the edge φ = 0', seam='the edges θ = 0 and 360°', seamline='the seam',
        names=['ball', 'wall', 'hat', 'tyre'], line='turned', cloth='the cloth', after2='in space', place='both are here',
        road=[('A place in the air', 'the cloth has gone'), ('Two numbers', 'u and v name a thread'), ('A rule', 'from cloth to space'),
              ('Two arrows', 'the speeds on the threads'), ('The edge', 'a point, or a seam'), ('A rope', 'two arrows, one line')],
        titles=['On the left Nell and Oliver beside the standing tent with a hole at a height of half a metre, on the right the cloth in a heap with its hole, and Oliver, who holds a patch into the air where the hole was',
                'On the left the round cloth seen from above with threads at each whole number and the hole at (2, 2), on the right the tent with the same threads and the same hole',
                'On the left the tent with the two threads through the hole and an arrow along each, on the right the thread v = 2 as a curve of the height 2.5 less half of u squared, with a slope of −2 at u = 2',
                'A rectangle of cloth with the tilt from 0 to 180 degrees and the turn from 0 to 360 degrees, and the ball that it makes: the upper edge becomes one point, the left and the right edge become one line',
                'Four lines beside a mast and the cloths that they make when they are turned round it: a ball, a wall, a pointed hat and a tyre',
                'A square of cloth with the places (1, 2) and (2, 1), and the single line in space on which both come to (3, 3, 0)',
                'Six boxes: a place in the air, two numbers, a rule, two arrows, the edge, a rope']),
    'vi': dict(
        before='lúc Oliver đo', after='lúc cậu quay lại', east='đông', north='bắc', up='lên cao', flat='tấm vải trên cỏ', heap='tấm vải dưới bóng cây', stands='chiếc lều', hole='lỗ thủng',
        bluekey='u không đổi', orangekey='v không đổi', cut='sợi v = 2 nhìn từ bên cạnh', high='độ cao', tilt='góc nghiêng φ', turn='góc quay θ', top='mép φ = 0', seam='hai mép θ = 0 và 360°', seamline='đường may',
        names=['quả bóng', 'bức tường', 'cái nón', 'chiếc lốp'], line='quay', cloth='tấm vải', after2='trong không gian', place='cả hai ở đây',
        road=[('Một chỗ giữa trời', 'vải đã đi mất'), ('Hai con số', 'u và v gọi tên sợi'), ('Một quy tắc', 'từ vải ra không gian'),
              ('Hai mũi tên', 'vận tốc dọc hai sợi'), ('Cái mép', 'một điểm, một đường may'), ('Sợi thừng', 'hai mũi tên một phương')],
        titles=['Bên trái là bà Nell và Oliver bên chiếc lều đang dựng có lỗ thủng ở độ cao nửa mét, bên phải là tấm vải nằm thành đống, lỗ thủng ở trong đó, và Oliver đang giơ miếng vá giữa không khí ở chỗ cũ của lỗ thủng',
                'Bên trái là tấm vải tròn nhìn từ trên xuống với các sợi ở mỗi số nguyên và lỗ thủng ở (2; 2), bên phải là chiếc lều với cũng những sợi ấy và lỗ thủng ấy',
                'Bên trái là chiếc lều với hai sợi chỉ đi qua lỗ thủng và một mũi tên dọc mỗi sợi, bên phải là sợi v = 2, một đường cong có độ cao 2,5 trừ nửa u bình phương, độ dốc −2 tại u = 2',
                'Hình chữ nhật bằng vải với góc nghiêng từ 0 đến 180 độ và góc quay từ 0 đến 360 độ, và quả bóng may từ nó: mép trên thành một điểm, mép trái và mép phải thành một đường',
                'Bốn đường vẽ cạnh cột và bốn tấm vải có được khi quay chúng quanh cột: quả bóng, bức tường, cái nón nhọn và chiếc lốp',
                'Một hình vuông bằng vải với hai chỗ (1; 2) và (2; 1), và đường thẳng duy nhất trong không gian, nơi cả hai cùng đến (3; 3; 0)',
                'Sáu ô: một chỗ giữa trời, hai con số, một quy tắc, hai mũi tên, cái mép, sợi thừng']),
}


def pair(v, num):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def patch(t, num):
    s = Sheet(700, 290)
    ground = 236
    for x0, name in ((175, 'before'), (525, 'after')):
        s.text(x0, 26, t[name], bold=True)
        s.line(x0 - 155, ground, x0 + 160, ground, INK, 2)
    side = [(175 + 38 * u, ground - 38 * (4.5 - u * u / 2)) for u in steps(-3, 3, 40)]
    s.poly(side, SAND, INK, 2)
    s.line(175, ground, 175, ground - 38 * 4.5, GREY, 2, '6 5')
    x, y = 175 + 38 * sqrt(8), ground - 19
    s.dot(x - 4, y, INK, 5)
    s.text(x - 2, y - 82, t['hole'], at='start'), s.line(x + 8, y - 76, x - 3, y - 8, INK, 1.3)
    s.add(kit.person('nell', 42, ground, .47))
    s.add(kit.person('oliver', x + 18, ground, .42, -1))
    heap = [(0, 0), (6, 10), (20, 15), (30, 27), (46, 24), (58, 33), (74, 28), (86, 16), (98, 11), (104, 0)]
    s.poly([(372 + a, ground - b) for a, b in heap], SAND, INK, 2)
    s.line(402, ground - 27, 412, ground - 6, INK, 1.2), s.line(430, ground - 33, 438, ground - 9, INK, 1.2), s.line(446, ground - 28, 452, ground - 12, INK, 1.2)
    s.dot(424, ground - 12, INK, 5)
    s.line(525, ground, 525, ground - 38 * 4.5, GREY, 2, '6 5')
    x = 525 + 38 * sqrt(8)
    s.add(kit.person('oliver', x - 15, ground, .42))
    s.rect(x - 7, y - 7, 14, 14, ORANGE, INK, 1.5)
    s.line(x + 17, ground, x + 17, y, GREY, 1.3), s.line(x + 13, y, x + 21, y, GREY, 1.3), s.line(x + 13, ground, x + 21, ground, GREY, 1.3)
    s.text(x + 23, y + 14, num(.5) + ' m', GREY, at='start', size=14)
    s.text(175, 272, t['stands']), s.text(424, 272, t['heap'])
    return s


def cloth(t, num):
    s = Sheet(700, 392)
    s.text(165, 24, t['flat'], bold=True), s.text(515, 24, t['stands'], bold=True)
    q = s.plane(165, 206, 42, (-3, 3), (-3, 3), grid=False, names=(t['east'], t['north']), numbers=False)
    s.ring(165, 206, 126, colour=INK, width=2, dash='')
    for k in range(-2, 3):
        half = sqrt(9 - k * k)
        s.line(*q(k, -half), *q(k, half), BLUE, 1.8), s.line(*q(-half, k), *q(half, k), ORANGE, 1.8)
        s.text(q(k, -half)[0], q(k, -half)[1] + 18, num(k), BLUE, size=14, bold=True)
        s.text(q(-half, k)[0] - 6, q(-half, k)[1] + 5, num(k), ORANGE, at='end', size=14, bold=True)
    s.dot(*q(*HOLE), INK, 6)
    s.text(q(2, 2)[0] + 9, q(2, 2)[1] - 8, t['hole'] + ' ' + pair(HOLE, num), at='start', size=15)
    p = RoundTent(s, 515, 268, 43)
    p.skin(), p.threads(), p.outline()
    p.dot(tent(*HOLE), INK, 6)
    p.arrow((3, 0, 0), (3.9, 0, 0), GREY, 1.8, 9), p.arrow((0, 3, 0), (0, 3.9, 0), GREY, 1.8, 9)
    p.text((3.9, 0, 0), t['east'], -8, 14, size=15, at='end'), p.text((0, 3.9, 0), t['north'], 2, 20, size=15)
    s.text(165, 378, t['bluekey'], BLUE, bold=True, size=15), s.text(515, 378, t['orangekey'], ORANGE, bold=True, size=15)
    return s


def arrows(t, num):
    s = Sheet(700, 380)
    p = RoundTent(s, 190, 272, 47)
    p.skin(), p.threads((2,), 3), p.outline()
    hole = tent(*HOLE)
    p.dot(hole, INK, 6)
    for way, name, dx in (((.5, 0, -1), 'u', -8), ((0, .5, -1), 'v', 9)):
        tip = tuple(a + b for a, b in zip(hole, way, strict=True))
        p.arrow(hole, tip, INK, 3.5, 13)
        x, y = p(*tip)
        small(s, x + dx, y + 20, 'r', name)
    q = s.plane(525, 250, 42, (-3, 3), (-2, 3), names=('u', t['high']), numbers=False)
    for i in (-2, -1, 1, 2):
        s.text(q(i, 0)[0], 270, num(i), GREY, size=14), s.text(515, q(0, i)[1] + 5, num(i), GREY, at='end', size=14)
    s.text(525, 24, t['cut'], bold=True)
    s.curve([q(u, 2.5 - u * u / 2) for u in steps(-2.9, 2.9, 50)], ORANGE, 3)
    s.arrow(*q(2, .5), *q(3, -1.5), INK, 3.5, head=13)
    s.line(*q(2, .5), *q(3, .5), GREY, 1.5, '5 5'), s.line(*q(3, .5), *q(3, -1.5), GREY, 1.5, '5 5')
    s.text(q(2.5, .5)[0] + 3, q(2.5, .5)[1] - 7, '1', size=15), s.text(q(3, -.9)[0] + 8, q(3, -.9)[1] + 5, num(-2), at='start', size=15)
    s.dot(*q(2, .5), INK, 6)
    return s


def round_ball(t, num):
    s = Sheet(700, 360)
    s.text(170, 24, t['cloth'], bold=True), s.text(530, 24, t['after2'], bold=True)
    x0, y0, w, h = 60, 70, 240, 200
    s.rect(x0, y0, w, h, SAND)
    for i in range(1, 8):
        s.line(x0 + w * i / 8, y0, x0 + w * i / 8, y0 + h, BLUE, 1.4)
    for i in range(1, 6):
        s.line(x0, y0 + h * i / 6, x0 + w, y0 + h * i / 6, GREY, 1.2)
    for x in (x0, x0 + w):
        s.line(x, y0, x, y0 + h, INK, 5)
    for y in (y0, y0 + h):
        s.line(x0, y, x0 + w, y, ORANGE, 6)
    s.text(x0 + w / 2, y0 - 14, t['top'], size=15)
    for share, words in ((0, '0°'), (.5, '90°'), (1, '180°')):
        s.text(x0 - 9, y0 + h * share + 5, words, at='end', size=14)
    for share, words in ((0, '0°'), (.5, '180°'), (1, '360°')):
        s.text(x0 + w * share, y0 + h + 22, words, size=14)
    s.text(x0 + w / 2, y0 + h + 44, t['turn'], size=15), s.text(x0 + w / 2, y0 + h + 72, t['seam'], size=15)
    s.add(f'<text x="18" y="{y0 + h / 2}" font-size="15" fill="{INK}" text-anchor="middle" transform="rotate(-90 18 {y0 + h / 2})">{t["tilt"]}</text>')
    s.arrow(330, 170, 388, 170, INK, 3)
    p = Space(s, 530, 190, 60, 52, 22)
    p.cloth(ball, steps(0, pi, 12), steps(0, 2 * pi, 24), LINEN, edge='none', width=0)

    def line(rule, a, b, colour, width):
        part = []
        points = [rule(x) for x in steps(a, b, 90)]
        for q in points + [None]:
            seen = q and sum(a * b for a, b in zip(q, p.eye, strict=True)) > 0
            if seen:
                part.append(q)
            elif part:
                p.curve(part, colour, width)
                part = []
    for i in range(1, 8):
        line(lambda x, i=i: ball(x, 2 * pi * i / 8), 0, pi, BLUE, 1.4)
    for i in range(1, 6):
        line(lambda x, i=i: ball(pi * i / 6, x), 0, 2 * pi, GREY, 1.2)
    line(lambda x: ball(x, 0), 0, pi, INK, 5)
    s.ring(530, 190, 120, colour=INK, width=2, dash='')
    p.dot((0, 0, 2), ORANGE, 9)
    x, y = p(0, 0, 2)
    s.text(x + 14, y - 16, t['top'], at='start', size=15)
    s.text(530, 342, t['seamline'], size=15), s.line(530, 326, p(*ball(2.35, 0))[0] + 3, p(*ball(2.35, 0))[1] + 6, INK, 1.3)
    return s


def four(t, num):
    s = Sheet(700, 350)
    unit = {'ball': 30, 'wall': 30, 'hat': 30, 'tyre': 17}
    ends = {'ball': (0, pi, 10), 'wall': (0, 2, 4), 'hat': (0, 2, 4), 'tyre': (0, 2 * pi, 14)}
    for i, (key, profile) in enumerate(PROFILES.items()):
        x0, k = 88 + 175 * i, unit[key]
        s.text(x0, 24, t['names'][i], bold=True)
        y0 = 118 if key in ('ball', 'tyre') else 148
        a, b, n = ends[key]
        s.line(x0, 48, x0, 178, GREY, 2, '6 5')
        s.curve([(x0 + k * profile(u)[0], y0 - k * profile(u)[1]) for u in steps(a, b, 40)], ORANGE, 4)
        s.arrow(x0, 188, x0, 214, INK, 2.5)
        y1 = 284 if key in ('ball', 'tyre') else 306
        p = Space(s, x0, y1, k if key != 'tyre' else 18, 20, 24)
        p.cloth(lambda u, v, f=profile: turned(*f(u), v), steps(a, b, n), steps(0, 2 * pi, 24), BLUE, edge=INK, width=.35)
    return s


def rope(t, num):
    s = Sheet(700, 270)
    q = s.plane(70, 225, 55, (0, 3), (0, 3), names=('u', 'v'), num=num)
    for k in range(4):
        s.line(*q(k, 0), *q(k, 3), BLUE, 2), s.line(*q(0, k), *q(3, k), ORANGE, 2)
    for place, dx, dy, at in (((1, 2), 9, -9, 'start'), ((2, 1), 9, -9, 'start')):
        s.dot(*q(*place), INK, 6)
        s.text(q(*place)[0] + dx, q(*place)[1] + dy, pair(place, num), at=at, size=14)
    s.arrow(285, 130, 345, 130, INK, 3)
    p = Space(s, 420, 200, 30, 20, 24)
    p.axes((6.5, 7.5, 3), (t['east'], t['north'], t['up']))
    p.line((0, 0, 0), (6, 6, 0), BLUE, 7), p.line((0, 0, 0), (6, 6, 0), ORANGE, 2.5)
    p.dot((3, 3, 0), INK, 7)
    x, y = p(3, 3, 0)
    s.text(x + 70, y - 104, t['place'] + ' ' + pair((3, 3, 0), num), size=15), s.line(x + 62, y - 96, x + 5, y - 9, INK, 1.3)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((patch, cloth, arrows, round_ball, four, rope, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
