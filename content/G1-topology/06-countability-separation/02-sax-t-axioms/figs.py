"""The eight pictures of G1 6.2: Fog Street, three lists, the suburb, the hedges, the light sleepers, and the ladder."""
from itertools import pairwise
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BED, COMMON, EPS, LISTS, OUT_1, OUT_2, SLEEPER, A, W, tests

FOG_COAT = dict(coat='#7f8894', hair='#5b5f66', legs='#5b5f66')
TEXT = {
    'en': dict(
        ask='Alfred or Wilfred?', only='the only open district with somebody in it', panels=['in the old days', 'one plate', 'two plates'], yes='yes', no='no',
        others='each of the others has a district without y', rest='everybody except y: open', one='y alone: closed', houses='house', both='in both', from9='and all from 9 on',
        walk='the walk', regular='regular (with T₁)', normal='normal (with T₁)', far='The street', near='Between 0.24 and 0.26, much closer', sleepers='sleepers', trombone='trombone',
        steps=['', 'T₀', 'T₁', 'Hausdorff', 'regular', 'normal'],
        towns=[('Fog Street', 'in the old days'), ('Fog Street', 'with one plate'), ('the suburb', ''), ('the street of', 'the trombone'), ('two clocks', '(tale 6.4)'), ('Long Street', '')],
        titles=['Two men in the same coat and hat on a foggy street, inside one dashed edge, and Edmund with question marks',
                'Three panels with two, three and four open districts of Alfred and Wilfred, and the answers for T0 and T1',
                'On the left, six people around y, each in a dashed district without y. On the right, their union is everybody except y',
                'Three rows of houses with the numbers 1 to 13: the first row leaves out 2 and 5, the second 3, 7 and 8, the third shows the houses in both',
                'Two dashed circles that do not meet. The numbered steps of a walk enter the circle around x and stay in it',
                'Left: a point and a closed set in two dashed districts. Right: two closed sets in two dashed districts',
                'A number line with the trombone at 0 and sleepers at 1, 1/2, 1/3 and so on. The districts U and V meet near each sleeper left of 0.3. Below, the place at 1/4 is much larger',
                'A staircase with six levels, from Fog Street on the ground to Long Street on the top']),
    'vi': dict(
        ask='Alfred hay Wilfred?', only='khu phố mở duy nhất có người ở', panels=['ngày xưa', 'một tấm biển', 'hai tấm biển'], yes='có', no='không',
        others='mỗi người khác có một khu không chứa y', rest='mọi người trừ y: mở', one='một mình y: đóng', houses='nhà', both='cả hai', from9='và mọi nhà từ 9 trở đi',
        walk='chuyến đi', regular='chính quy (gồm cả T₁)', normal='chuẩn tắc (gồm cả T₁)', far='Con phố', near='Đoạn từ 0,24 đến 0,26, nhìn thật gần', sleepers='người thính ngủ', trombone='kèn trombone',
        steps=['', 'T₀', 'T₁', 'Hausdorff', 'chính quy', 'chuẩn tắc'],
        towns=[('phố Sương Mù', 'ngày xưa'), ('phố Sương Mù', 'có một tấm biển'), ('vùng ngoại ô', ''), ('con phố có', 'cây kèn'), ('hai chiếc', 'đồng hồ (6.4)'), ('phố Dài', '')],
        titles=['Hai người đàn ông cùng áo cùng mũ trên phố sương mù, trong một viền nét đứt, và ông Edmund đang phân vân',
                'Ba khung có hai, ba và bốn khu mở của ông Alfred và ông Wilfred, cùng câu trả lời cho T0 và T1',
                'Bên trái, sáu người quanh y, mỗi người trong một khu nét đứt không chứa y. Bên phải, hợp của chúng là mọi người trừ y',
                'Ba hàng nhà số 1 đến 13: hàng đầu bỏ nhà 2 và 5, hàng thứ hai bỏ nhà 3, 7 và 8, hàng thứ ba là các nhà thuộc cả hai',
                'Hai vòng tròn nét đứt không gặp nhau. Những bước có số của chuyến đi vào vòng quanh x rồi ở lại đó',
                'Trái: một điểm và một tập đóng trong hai khu nét đứt. Phải: hai tập đóng trong hai khu nét đứt',
                'Trục số có cây kèn ở 0 và người thính ngủ ở 1, 1/2, 1/3 và cứ thế. Khu U và khu V gặp nhau gần mỗi người ở bên trái 0,3. Phía dưới, chỗ 1/4 được phóng to',
                'Cầu thang sáu mức, từ phố Sương Mù dưới đất đến phố Dài trên đỉnh']),
}
OPEN = 'stroke-dasharray="7 6"'


def blob(s, x, y, rx, ry, colour=BLUE, opacity=.12, solid=False):
    """A region: a dashed edge when it is open, a thick solid edge when it is closed."""
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="{3 if solid else 2}" {"" if solid else OPEN}/>')


def twins(s, x, y, k=1.0, gap=56):
    for dx in (0, gap):
        s.add(kit.person(('dealer', FOG_COAT), x + dx, y, k))


def fog(t, num):
    s = Sheet(700, 290)
    blob(s, 230, 140, 200, 122)
    twins(s, 186, 222, 1.1, 88)
    for k, (x, y, w) in enumerate(((96, 122, 220), (176, 150, 210), (112, 180, 250), (190, 206, 190), (150, 96, 170))):
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="13" rx="6.5" fill="#fff" fill-opacity="{.62 if k % 2 else .5}"/>')
    s.text(230, 58, '?     ?', bold=True, size=24)
    s.add(kit.person('edmund', 560, 236, 1.15, look=-1, arm=12))
    s.add('<circle cx="497" cy="142" r="17" fill="#dfeaf5" stroke="#c79a2b" stroke-width="5"/>')
    s.line(510, 152, 520, 162, '#c79a2b', 5)
    s.text(560, 66, t['ask'], bold=True)
    s.text(230, 284, t['only'], size=15)
    return s


def three_lists(t, num):
    s = Sheet(700, 330)
    for p, opens in enumerate(LISTS.values()):
        x0 = 20 + 228 * p
        s.rect(x0, 12, 204, 306, 'none', GREY, 1.2, r=8)
        s.text(x0 + 102, 38, t['panels'][p], bold=True)
        for k, u in enumerate(opens):
            y = 74 + 45 * k
            s.path(f'M{x0 + 80} {y - 18}h104v36h-104z', BLUE, BLUE, 1.5, .08, OPEN)
            for j, who in enumerate((A, W)):
                x = x0 + 108 + 48 * j
                if who in u:
                    s.dot(x, y, ORANGE, 13, who)
                else:
                    s.add(f'<circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="{GREY}" stroke-width="1.5"/>')
            s.text(x0 + 68, y + 5, '{' + ', '.join(sorted(u)) + '}' if u else '∅', at='end', size=15)
        t0, t1 = tests(opens)[:2]
        s.text(x0 + 102, 274, f"T₀: {t['yes'] if t0 else t['no']}", bold=t0)
        s.text(x0 + 102, 300, f"T₁: {t['yes'] if t1 else t['no']}", bold=t1)
    return s


def leave_one_out(t, num):
    s = Sheet(700, 300)
    spots = [(-92, -58, 62, 38), (6, -88, 62, 32), (100, -52, 60, 40), (98, 44, 62, 38), (0, 84, 64, 32), (-98, 38, 60, 40)]
    for dx, dy, rx, ry in spots:
        blob(s, 178 + dx, 134 + dy, rx, ry, opacity=.08)
    for dx, dy, *_ in spots:
        s.dot(178 + dx, 134 + dy, BLUE, 7)
    s.dot(178, 134, ORANGE, 12, 'y')
    s.text(178, 288, t['others'], size=14)
    s.arrow(352, 134, 400, 134, INK, 2.5)
    s.path('M420 24H680V244H420z', BLUE, BLUE, 2, .14, OPEN)
    for dx, dy, *_ in spots:
        s.dot(550 + dx, 134 + dy, BLUE, 7)
    s.add(f'<circle cx="550" cy="134" r="22" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>')
    s.text(550, 140, 'y', bold=True)
    s.text(550, 180, t['one'], size=14)
    s.text(550, 268, t['rest'], size=14)
    return s


def suburb(t, num):
    s = Sheet(700, 232)
    for i in range(1, 14):
        s.text(82 + 44 * (i - 1), 30, i, size=15)
    s.text(58, 30, t['houses'], at='end', size=14)
    rows = [('U', lambda i: i not in OUT_1, BLUE), ('V', lambda i: i not in OUT_2, ORANGE), (t['both'], lambda i: i not in OUT_1 | OUT_2, INK)]
    for r, (name, inside, colour) in enumerate(rows):
        y = 78 + 60 * r
        s.text(58, y - 6, name, at='end', bold=True, size=16)
        for i in range(1, 14):
            x = 82 + 44 * (i - 1)
            if inside(i):
                s.rect(x - 11, y - 16, 22, 16, colour)
                s.poly([(x - 16, y - 15), (x, y - 30), (x + 16, y - 15)], colour)
            else:
                s.line(x - 9, y - 18, x + 9, y - 2, GREY, 2)
                s.line(x - 9, y - 2, x + 9, y - 18, GREY, 2)
        for k in range(3):
            s.dot(646 + 13 * k, y - 8, colour, 3)
    s.text(680, 224, t['from9'], at='end', size=14)
    return s


def one_arrival(t, num):
    s = Sheet(700, 270)
    blob(s, 236, 142, 148, 108)
    blob(s, 540, 142, 128, 100, ORANGE)
    s.text(118, 48, 'U', bold=True, size=20)
    s.text(652, 48, 'V', bold=True, size=20)
    walk = [(60, 236), (34, 120), (344, 26), (476, 176), (318, 196), (170, 190), (196, 100), (268, 108), (262, 158)]
    for a, b in pairwise(walk):
        d = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
        cx, cy = (b[0] - a[0]) / d * 15, (b[1] - a[1]) / d * 15
        s.arrow(a[0] + cx, a[1] + cy, b[0] - cx, b[1] - cy, GREY, 1.6, head=8)
    for k, (x, y) in enumerate(walk, 1):
        s.dot(x, y, INK, 12, k)
    s.dot(228, 138, BLUE, 6)
    s.text(212, 146, 'x', bold=True, size=18)
    s.dot(560, 132, ORANGE, 6)
    s.text(578, 138, 'y', bold=True, size=18)
    return s


def two_tests(t, num):
    s = Sheet(700, 290)
    for x0, name in ((0, 'regular'), (352, 'normal')):
        s.rect(x0 + 6, 8, 336, 236, 'none', GREY, 1.2, r=8)
        s.text(x0 + 174, 272, t[name], bold=True)
    blob(s, 78, 126, 54, 74)
    s.dot(78, 136, BLUE, 7)
    s.text(78, 118, 'x', bold=True, size=18)
    blob(s, 236, 126, 92, 100, ORANGE)
    blob(s, 236, 126, 60, 62, ORANGE, .3, True)
    s.text(236, 133, 'F', bold=True, size=20)
    blob(s, 436, 126, 70, 100)
    blob(s, 436, 126, 42, 64, BLUE, .3, True)
    s.text(436, 133, 'F', bold=True, size=20)
    blob(s, 604, 126, 76, 86, ORANGE)
    blob(s, 604, 126, 46, 50, ORANGE, .3, True)
    s.text(604, 133, 'G', bold=True, size=20)
    for x, name in ((36, 'U'), (152, 'V'), (382, 'U'), (536, 'V')):
        s.text(x, 36, name, bold=True, size=18)
    return s


def trombone(s, x, y, k=1.0):
    """The bell and the slide, with the mouthpiece at the right."""
    s.path(f'M{x - 38 * k} {y - 11 * k}q8 11 0 {22 * k}q14 {-9 * k} 34 {-9 * k}h{36 * k}v{-4 * k}h{-36 * k}q-20 0 -34 {-9 * k}z', '#c79a2b', INK, 1.2)
    s.path(f'M{x + 30 * k} {y}v{12 * k}h{-52 * k}q-8 {5 * k} 0 {9 * k}h{60 * k}', stroke='#c79a2b', width=3.5 * k)


def sleepers(t, num):
    s = Sheet(700, 430)
    x0, unit = 212, 444

    def at(v):
        return x0 + unit * float(v)
    s.text(16, 26, t['far'], at='start', bold=True)
    line, high = 178, 28
    names = [n for n in range(1, 13)]
    gap = {n: min(.012, .3 / (n * (n + 1))) for n in names}
    s.rect(at(-EPS), 52, at(EPS) - at(-EPS), high, BLUE, opacity=.18)
    s.path(f'M{at(-EPS)} 52H{at(EPS)}V{52 + high}H{at(-EPS)}z', stroke=BLUE, width=1.6, extra='stroke-dasharray="5 5"')
    for n in names:
        if 1 / n < EPS:
            s.line(at(1 / n), 52, at(1 / n), 52 + high, '#fff', 2.2)
        w = max(gap[n] * unit, .8)
        s.rect(at(1 / n) - w, 100, 2 * w, high, ORANGE, opacity=.45)
        if n < 5:
            s.path(f'M{at(1 / n) - w:.1f} 100h{2 * w:.1f}v{high}h{-2 * w:.1f}z', stroke=ORANGE, width=1.4, extra='stroke-dasharray="3 3"')
    s.text(at(-EPS) - 12, 72, 'U', at='end', bold=True, size=18)
    s.text(at(1) + 14, 120, 'V', at='start', bold=True, size=18)
    s.arrow(30, line, 690, line, GREY, 1.5, head=8)
    s.line(at(COMMON), 44, at(COMMON), 134, INK, 1.8, '2 4')
    for n in names:
        s.dot(at(1 / n), line, ORANGE, 6 if n < 6 else 3)
    for x in (.018, .036, .054):
        s.dot(at(x), 114, ORANGE, 1.6)
        s.dot(at(x), line, ORANGE, 1.6)
    s.dot(at(0), line, BLUE, 7)
    trombone(s, 160, 146, .8)
    s.text(16, 152, t['trombone'], at='start', size=14)
    s.text(at(0) - 2, line + 26, 0, bold=True)
    for n in (1, 2, 3, 4):
        s.text(at(1 / n), line + 26, f'1/{n}' if n > 1 else 1, size=15)
    s.text(at(.75), line - 14, t['sleepers'], size=14)

    def near(v):
        return 90 + 21500 * (float(v) - .236)
    s.line(16, 226, 684, 226, '#e6e6e6', 1.5)
    s.text(16, 256, t['near'], at='start', bold=True)
    a, b = near(BED[0]), near(BED[1])
    s.rect(50, 276, 600, 30, BLUE, opacity=.18)
    s.line(50, 276, 650, 276, BLUE, 1.6, '5 5')
    s.line(50, 306, 650, 306, BLUE, 1.6, '5 5')
    s.rect(near(SLEEPER) - 4, 274, 8, 34, '#fff')
    s.text(36, 297, 'U', at='end', bold=True, size=18)
    s.rect(a, 324, b - a, 30, ORANGE, opacity=.3)
    s.path(f'M{a} 324H{b}V354H{a}z', stroke=ORANGE, width=1.6, extra='stroke-dasharray="5 5"')
    s.text(a - 12, 345, 'V', at='end', bold=True, size=18)
    line = 384
    s.arrow(30, line, 684, line, GREY, 1.5, head=8)
    s.line(near(COMMON), 268, near(COMMON), line, INK, 1.8, '2 4')
    for v in (BED[0], SLEEPER, COMMON, BED[1]):
        s.line(near(v), line - 6, near(v), line + 6, INK, 2)
        s.text(near(v), line + 28, '1/4' if v == SLEEPER else num(float(v), 3 if v == COMMON else 2), size=15, bold=v in (COMMON, SLEEPER))
    s.dot(near(SLEEPER), line, ORANGE, 7)
    return s


def clock(s, x, y, r, hour, minute):

    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    for turn, long in ((hour / 12, .5), (minute / 60, .78)):
        s.line(x, y, x + r * long * sin(2 * pi * turn), y - r * long * cos(2 * pi * turn), INK, 2)


def ladder(t, num):
    s = Sheet(700, 420)
    base, w = 404, 112
    for k in range(6):
        x, h = 14 + w * k, 8 + 50 * k
        top = base - h
        s.rect(x, top, w, h, SAND, INK, 1.5)
        if k:
            s.text(x + w / 2, top + 30, t['steps'][k], bold=True)
        two = bool(t['towns'][k][1])
        s.text(x + w / 2, top - (30 if two else 12), t['towns'][k][0], size=14)
        s.text(x + w / 2, top - 12, t['towns'][k][1], size=14)
        c, y = x + w / 2, top - (56 if two else 38)
        if k == 0:
            twins(s, c - 15, y + 4, .5, 30)
        elif k == 1:
            twins(s, c - 15, y + 4, .5, 30)
            s.rect(c - 48, y - 40, 20, 14, '#c79a2b', INK, 1)
            s.text(c - 38, y - 28, 'A', size=14, bold=True)
        elif k == 2:
            for j in range(3):
                a = c - 32 + 32 * j
                s.rect(a - 9, y - 14, 18, 14, ORANGE)
                s.poly([(a - 13, y - 13), (a, y - 25), (a + 13, y - 13)], INK)
        elif k == 3:
            trombone(s, c, y - 18, .8)
        elif k == 4:
            clock(s, c - 20, y - 14, 16, 4, 0)
            clock(s, c + 20, y - 14, 16, 8, 0)
        else:
            s.arrow(c - 46, y - 8, c + 48, y - 8, INK, 2, head=8)
            for j in range(4):
                s.dot(c - 33 + 21 * j, y - 8, ORANGE, 4.5)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((fog, three_lists, leave_one_out, suburb, one_arrival, two_tests, sleepers, ladder), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
