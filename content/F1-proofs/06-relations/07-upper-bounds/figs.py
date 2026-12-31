"""The eight pictures of F1 6.7, drawn from the bounds that sums.py finds."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ABOVE, BADGES, BANNERS, NEXT, SNAIL, bounds, inside, maximal

GREEN, PLUM = '#4d7c5a', '#7a4a72'
COLOURS = [ORANGE, BLUE, GREEN, PLUM]
LIGHT = ['#f3c79a', '#a9c8ec', '#b9d3bf', '#cdb6ca']
MAYOR = ('magnus', dict(h=136, coat='#7a3b2e', hair='#8a8078'))
SWEEP = ('edmund', dict(coat='#33302d', hair='#26211f'))
TEXT = {
    'en': dict(
        step='step', first='step 40: allowed, but far too high', least='the least one', ups='upper bounds', people={0: 'twin', 2: 'doctor', 5: 'smith', 7: 'sweep', 6: 'teacher', 10: 'gardener', 4: 'watchman', 12: 'mayor'},
        without='without the mayor', with_='with the mayor', max3='three maximal', max1='one greatest', edge='the edge: height 1', ground='the ground: height 0', key='key', lamp='lamp', pair='key and lamp', three='all three', next1='teacher', next2='watchman',
        hole='a hole: no fraction here', set='fractions of the set', q1='Which elements are above the whole set?', a1='the upper bounds', q2='Is one of them below all the others?', y='yes', n='no', yes='the least upper bound', one='only one, by antisymmetry', no='there is none',
        titles=['A cliff with numbered steps, four banners whose tops reach 9, 11, 12 and 15, and a wreath at step 15',
                'A number line with four dots, and an orange ray that begins at 15',
                'Two Hasse diagrams: seven people with three at the top, and eight people with the mayor alone at the top',
                'A snail on the side of a step, with marks at one half, three quarters, seven eighths and so on',
                'Two Hasse diagrams: key and lamp with the pair above them, and 4 and 6 with 12 above them',
                'The doctor and the smith below, two people with three badges above them with a question mark between, and the mayor with four badges on top',
                'A number line near 1.4 with two upper bounds to the right of a hole',
                'Two questions one after the other: which upper bounds are there, and is one of them the least']),
    'vi': dict(
        step='bậc', first='bậc 40: được phép, mà cao quá', least='bé nhất', ups='các cận trên', people={0: 'thợ bánh kia', 2: 'bác sĩ', 5: 'thợ rèn', 7: 'quét ống khói', 6: 'cô giáo', 10: 'làm vườn', 4: 'gác đêm', 12: 'thị trưởng'},
        without='vắng ông thị trưởng', with_='có ông thị trưởng', max3='ba phần tử cực đại', max1='một phần tử lớn nhất', edge='mép bậc: độ cao 1', ground='mặt đất: độ cao 0', key='chìa khóa', lamp='ngọn đèn', pair='chìa khóa và đèn', three='cả ba', next1='cô giáo', next2='gác đêm',
        hole='cái lỗ: ở đây không có phân số', set='các phân số của tập hợp', q1='Những phần tử nào ở trên cả tập hợp?', a1='các cận trên', q2='Có cái nào ở dưới mọi cái còn lại không?', y='có', n='không', yes='cận trên đúng', one='chỉ có một, nhờ phản đối xứng', no='không có cận trên đúng',
        titles=['Vách đá có các bậc đánh số, bốn lá cờ có mép trên ở 9, 11, 12 và 15, và vòng hoa ở bậc 15',
                'Trục số với bốn chấm và một tia màu cam bắt đầu từ 15',
                'Hai biểu đồ Hasse: bảy người với ba người ở trên cùng, và tám người chỉ có thị trưởng ở trên cùng',
                'Con ốc sên trên mặt bên của một bậc, có vạch ở một nửa, ba phần tư, bảy phần tám và tiếp nữa',
                'Hai biểu đồ Hasse: chìa khóa và ngọn đèn với bộ đôi ở trên, 4 và 6 với 12 ở trên',
                'Bác sĩ và thợ rèn ở dưới, hai người có ba huy hiệu ở trên, giữa hai người này là dấu hỏi, và thị trưởng có bốn huy hiệu ở trên cùng',
                'Trục số gần 1,4 với hai cận trên ở bên phải một cái lỗ',
                'Hai câu hỏi nối nhau: có những cận trên nào, và có cái nào bé nhất không']),
}


def badge(s, x, y, what, k=1.0):
    """One badge with its middle at (x, y): a key, a lamp, a broom or a bell on a small round plate."""
    s.path(f'M{x - 15 * k:.1f} {y}a{15 * k:.1f} {15 * k:.1f} 0 1 0 {30 * k:.1f} 0a{15 * k:.1f} {15 * k:.1f} 0 1 0 {-30 * k:.1f} 0', '#fffdf7', dict(K=BLUE, L=ORANGE, B=GREEN, C=PLUM)[what], 2.4)
    if what == 'K':
        s.ring(x, y - 5 * k, 4 * k, colour=INK, width=2 * k, dash='')
        s.line(x, y - k, x, y + 9 * k, INK, 2 * k)
        s.line(x, y + 8 * k, x + 5 * k, y + 8 * k, INK, 2 * k)
        s.line(x, y + 4 * k, x + 4 * k, y + 4 * k, INK, 2 * k)
    elif what == 'L':
        s.rect(x - 5 * k, y - 4 * k, 10 * k, 11 * k, '#ffd45e', INK, 1.5 * k)
        s.poly([(x - 7 * k, y - 4 * k), (x, y - 10 * k), (x + 7 * k, y - 4 * k)], fill=INK)
        s.line(x - 7 * k, y + 8 * k, x + 7 * k, y + 8 * k, INK, 2 * k)
    elif what == 'C':
        s.path(f'M{x - 8 * k:.1f} {y + 6 * k:.1f}C{x - 4 * k:.1f} {y:.1f} {x - 7 * k:.1f} {y - 10 * k:.1f} {x:.1f} {y - 10 * k:.1f}C{x + 7 * k:.1f} {y - 10 * k:.1f} {x + 4 * k:.1f} {y:.1f} {x + 8 * k:.1f} {y + 6 * k:.1f}Z',
               '#e2b93b', INK, 1.4 * k)
        s.dot(x, y + 8 * k, INK, 2.2 * k)
    else:
        s.line(x, y - 10 * k, x, y + 2 * k, '#8a5a44', 2.4 * k)
        s.poly([(x - 2 * k, y + k), (x + 2 * k, y + k), (x + 7 * k, y + 10 * k), (x - 7 * k, y + 10 * k)], fill='#c79a2b', stroke=INK, width=1)


def plate(s, x, y, b, words, colour=SAND, k=1.0):
    """The badges b in a frame, with some words below them."""
    w = 62 if len(b) < 4 else 74
    s.rect(x - w * k, y - 28 * k, 2 * w * k, 58 * k, colour, INK, 1.8, r=9)
    for i, what in enumerate(b):
        badge(s, x + 33 * k * (i - (len(b) - 1) / 2), y - 10 * k, what, .86 * k)
    if not b:
        s.ring(x, y - 9 * k, 13 * k, colour='#77716a', width=1.6, dash='4 3.5')
    s.text(x, y + 24 * k, words, size=14, bold=True)


def wreath(s, x, y, r=20):
    s.ring(x, y, r, colour=GREEN, width=9, dash='')
    for i in range(9):
        s.dot(x + r * cos(2 * pi * i / 9), y + r * sin(2 * pi * i / 9), ('#d9a41c', '#f3ecd9', '#c2596b')[i % 3], 5)


def cliff(t, num):
    s = Sheet(700, 440)

    def up(n):
        return 398 - 20 * n

    s.rect(0, 0, 700, 440, '#e6eef2')
    s.poly([(0, 40), (120, 28), (300, 34), (470, 22), (700, 36), (700, 398), (0, 398)], fill='#d9d2c7')
    s.rect(0, 398, 700, 42, '#ddd3bf')
    for n in range(18):
        s.rect(26, up(n + 1), 64 if n % 2 else 52, 20, '#c3baac', '#8f877b', 1.2)
        s.text(112, up(n + 1) + 5, n + 1, INK if n + 1 in BANNERS else '#777', size=14, bold=n + 1 in BANNERS)
    s.line(130, up(15), 640, up(15), ORANGE, 2.5, '7 6')
    for i, n in enumerate(BANNERS):
        x = 176 + 92 * i
        s.line(130, up(n), x, up(n), '#8f877b', 1.2, '2 5')
        s.poly([(x, up(n)), (x + 58, up(n)), (x + 58, up(n) + 128), (x + 29, up(n) + 108), (x, up(n) + 128)], fill=COLOURS[i], stroke=INK, width=1.4)
        s.line(x - 5, up(n), x + 63, up(n), '#6d4a35', 5)
        s.text(x + 29, up(n) + 54, n, '#fff', size=22, bold=True)
    wreath(s, 600, up(15), 22)
    s.arrow(660, 76, 660, 14, GREY, 2.5)
    s.text(640, 26, t['first'], '#444', at='end', size=15, italic=True)
    s.add(kit.person(SWEEP, 560, 424, .92, 1, 60), kit.person(MAYOR, 650, 424, .92, -1, 40))
    return s


def ray(t, num):
    s = Sheet(700, 150)
    x = {n: 40 + 30 * n for n in range(21)}
    s.line(24, 80, 690, 80, GREY, 1.6)
    s.arrow(x[15], 80, 694, 80, ORANGE, 6, head=16)
    for n in x:
        s.line(x[n], 74, x[n], 86, GREY, 1.4)
        s.text(x[n], 108, n, INK if n in BANNERS else '#777', size=14, bold=n in BANNERS)
        if n >= min(bounds(range(21), BANNERS, lambda a, b: a <= b)):
            s.dot(x[n], 80, ORANGE, 5)
    for n in BANNERS:
        s.dot(x[n], 80, INK, 7)
    s.ring(x[15], 80, 13, colour=ORANGE, width=3, dash='')
    s.text(x[15], 52, t['least'], ORANGE, size=15, bold=True)
    s.text(690, 138, t['ups'], ORANGE, at='end', size=15, bold=True)
    return s


def quarrel(t, num):
    s = Sheet(700, 400)
    s.line(350, 14, 350, 386, '#d8d2c2', 2)
    place = {0: (0, 344), 2: (-112, 254), 5: (0, 254), 7: (112, 254), 6: (-112, 156), 10: (0, 156), 4: (112, 156), 12: (0, 66)}
    for x0, words, below, who in ((175, t['without'], t['max3'], [p for p in BADGES if p != 12]), (525, t['with_'], t['max1'], list(BADGES))):
        s.text(x0 - 160, 24, words, at='start', bold=True)
        s.text(x0 + 160, 392, below, ORANGE, at='end', size=15, bold=True)
        for a in who:
            for b in who:
                if len(BADGES[b]) == len(BADGES[a]) + 1 and inside(BADGES[a], BADGES[b]):
                    s.line(x0 + place[a][0], place[a][1], x0 + place[b][0], place[b][1], INK, 2)
        most = maximal([BADGES[p] for p in who], inside)
        for p in who:
            plate(s, x0 + place[p][0], place[p][1], BADGES[p], t['people'][p], LIGHT[0] if BADGES[p] in most else SAND, .86)
    return s


def snail(s, x, y, k=1.0):
    """A snail that climbs up the wall on its right side. (x, y) is the middle of its foot."""
    s.path(f'M{x} {y + 34 * k:.1f}C{x - 13 * k:.1f} {y + 30 * k:.1f} {x - 13 * k:.1f} {y - 10 * k:.1f} {x - 12 * k:.1f} {y - 26 * k:.1f}C{x - 12 * k:.1f} {y - 38 * k:.1f} {x} {y - 38 * k:.1f} {x} {y - 28 * k:.1f}Z', '#d8b98a', INK, 1.6)
    s.line(x - 9 * k, y - 32 * k, x - 14 * k, y - 48 * k, INK, 1.8)
    s.line(x - 4 * k, y - 34 * k, x - 3 * k, y - 50 * k, INK, 1.8)
    s.dot(x - 14 * k, y - 48 * k, INK, 2.6)
    s.dot(x - 3 * k, y - 50 * k, INK, 2.6)
    s.dot(x - 22 * k, y + 4 * k, INK, 19 * k)
    s.dot(x - 22 * k, y + 4 * k, '#c98b4b', 17.4 * k)
    s.ring(x - 21 * k, y + 5 * k, 10.5 * k, colour='#7d4f24', width=2, dash='')
    s.ring(x - 20 * k, y + 6 * k, 4.5 * k, colour='#7d4f24', width=2, dash='')


def climb(t, num):
    s = Sheet(700, 420)

    def up(v):
        return 380 - 330 * float(v)

    s.rect(300, up(1), 400, 330, '#cfc7ba', INK, 2)
    s.rect(0, 380, 700, 40, '#ddd3bf', INK, 2)
    s.line(300, up(1), 700, up(1), ORANGE, 5)
    s.text(690, up(1) - 12, t['edge'], ORANGE, at='end', bold=True)
    s.text(690, 406, t['ground'], at='end', size=15)
    low = 0
    for i, v in enumerate(SNAIL):
        s.line(292, up(v), 318, up(v), INK, 2)
        s.line(222, up(low), 222, up(v), COLOURS[i % 4], 9)
        if i == 3:
            s.line(318, up(v), 366, up(v), INK, 1.2)
        if i < 4:
            a, b = v.numerator, v.denominator
            s.text(330 + (44 if i == 3 else 0), up(v) + 6, f'{a}/{b}', at='start', size=18 if i < 3 else 15, bold=True)
        low = v
    snail(s, 298, up(SNAIL[0]), 1.1)
    snail(s, 298, up(SNAIL[2]) + 8, .5)
    return s


def least_two(t, num):
    s = Sheet(700, 400)
    s.line(350, 14, 350, 386, '#d8d2c2', 2)
    at = {'K': (90, 268), 'L': (260, 268), 'KL': (175, 160), 'KLB': (175, 58)}
    for a, b in (('K', 'KL'), ('L', 'KL'), ('KL', 'KLB')):
        s.line(*at[a], *at[b], INK, 2.4)
    for b, words in (('K', t['key']), ('L', t['lamp']), ('KL', t['pair']), ('KLB', t['three'])):
        plate(s, *at[b], b, words, LIGHT[0] if b == 'KL' else ('#fffdf7' if b == 'KLB' else LIGHT[1]), 1.05)
    where = {1: (525, 366), 2: (525, 306), 4: (440, 238), 6: (610, 238), 12: (525, 160), 24: (440, 74), 36: (610, 74)}
    for a, b in ((1, 2), (2, 4), (2, 6), (4, 12), (6, 12), (12, 24), (12, 36)):
        assert b % a == 0
        s.line(*where[a], *where[b], INK, 2.4)
    for n, (x, y) in where.items():
        s.dot(x, y, INK, 24)
        s.dot(x, y, LIGHT[0] if n == 12 else (LIGHT[1] if n in (4, 6) else '#fffdf7'), 22.4)
        s.text(x, y + 7, n, size=19, bold=True)
    return s


def roofs(t, num):
    s = Sheet(700, 360)
    at = {'doctor': (210, 306), 'smith': (490, 306), 'one': (210, 178), 'two': (490, 178), 'mayor': (350, 52)}
    names = dict(doctor=t['people'][2], smith=t['people'][5], one=t['next1'], two=t['next2'], mayor=t['people'][12])
    for a in ('one', 'two'):
        assert inside(NEXT[a], NEXT['mayor'])
        s.line(*at[a], *at['mayor'], INK, 2.4)
    for a in ('doctor', 'smith'):
        for b in ('one', 'two'):
            assert inside(NEXT[a], NEXT[b])
            s.line(*at[a], *at[b], INK, 2.4)
    for who, (x, y) in at.items():
        plate(s, x, y, NEXT[who], names[who], LIGHT[1] if y > 200 else '#fffdf7', 1.2)
    s.text(350, 188, '?', ORANGE, size=34, bold=True)
    return s


def gap(t, num):
    s = Sheet(700, 200)

    def at(v):
        return 40 + (float(v) - 1.405) * 31000

    y, hole = 110, at(2 ** .5)
    s.line(10, y, hole - 7, y, BLUE, 6)
    s.arrow(hole + 7, y, 694, y, GREY, 2, head=11)
    s.ring(hole, y, 7, colour=ORANGE, width=3, dash='')
    for k in range(1405, 1426):
        x = at(k / 1000)
        s.line(x, y - 5 - 2 * (k % 5 == 0), x, y + 5 + 2 * (k % 5 == 0), GREY, 1.4)
        if k in (1405, 1410, 1420, 1425):
            s.text(x, y + 30, num(k / 1000, 3), '#666', size=14)
    for v, digits in ((ABOVE[2], 2), (ABOVE[3], 3)):
        x = at(v)
        s.dot(x, y, INK, 6)
        s.line(x, y - 9, x, y - 22, INK, 1.4)
        s.text(x, y - 28, num(float(v), digits), bold=True)
    s.arrow(hole, 176, hole, y + 14, ORANGE, 2.2)
    s.text(hole + 12, 182, t['hole'], ORANGE, at='start', size=15, bold=True)
    s.text(14, 82, t['set'], BLUE, at='start', size=15, bold=True)
    s.text(690, 46, t['ups'], at='end', size=15, bold=True)
    return s


def lies(t, num):
    s = Sheet(700, 330)
    for y, words, bold in ((14, t['q1'], False), (128, t['q2'], False)):
        s.rect(150, y, 400, 42, SAND, INK, 1.8, r=9)
        s.text(350, y + 27, words, bold=bold)
    s.arrow(350, 60, 350, 124)
    s.text(364, 98, t['a1'], at='start', bold=True)
    s.arrow(250, 174, 200, 222)
    s.arrow(450, 174, 500, 222)
    s.text(208, 200, t['y'], GREEN, at='end', bold=True)
    s.text(492, 200, t['n'], ORANGE, at='start', bold=True)
    s.rect(40, 226, 300, 78, LIGHT[2], INK, 1.8, r=9)
    s.text(190, 258, t['yes'], size=17, bold=True)
    s.text(190, 286, t['one'])
    s.rect(380, 226, 280, 78, LIGHT[0], INK, 1.8, r=9)
    s.text(520, 271, t['no'], size=17, bold=True)
    return s


PICTURES = (cliff, ray, quarrel, climb, least_two, roofs, gap, lies)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
