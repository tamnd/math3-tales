"""The pictures of T1 2.5: the list on the wall, two trays, the handkerchiefs, a cloud of 101 stones, leaps on a board, the secret called across the yard."""
import runpy
from math import cos, pi, sin
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BEAT, BIG, CUBES, LEAPS, SMALL, STONES

LENNADOM = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))['LENNADOM']

TEXT = {
    'en': dict(beat='beat', stone='stone', dancer='dancer', bybeat='for the dancer: by beats', bystone='for the cook: by stones', large='large tray', small='small tray', turn='1 lies at 7',
               read='8 lies at 4', result='7 · 8 is 4', at3='at beat 3', empty='the grey stones stay empty', slip='the slip', leap='ten beats back', start='stone 3',
               keeps='keeps', calls='calls', hears='hears 23, 5, 8, 19', both='secret of both: 2', dial='dial 23, dancer 5', let6='19 dances 6 beats', let15='8 dances 15 beats', back='beats',
               t1='The list of dancer 2. The upper strip has the beats 0 to 11 with their stones, the lower strip the stones 1 to 12 with their beats',
               t2='Two round trays on one pin with the stones in the order of the dance. The 1 of the small one lies at the 7 of the large one',
               t3='Twelve dancers at the top, the twelve stones at the bottom. At beat 3 the dancers are on the stones 1, 5, 8 and 12, three on each',
               t4='A cloud of one hundred points: the beat of each stone from 1 to 100 for dancer 2 on 101 stones', t5='A board with the beats 0 to 99. The leaps go from 69 down the column to 9',
               t6='Alice and Oliver call stones 8 and 19 across the yard, and Lennadom listens. The beats 6 and 15 stay secret', t7='The road of the tale in six boxes',
               road_=[('The list', 'from the stone to the beat'), ('Add the beats', 'multiply the stones'), ('Throw away 12', 'not 13'), ('Handkerchief', 'd owners or none'),
                      ('Leaps of ten', '20 looks, not 100'), ('A secret', 'quick there, slow back')]),
    'vi': dict(beat='nhịp', stone='phiến', dancer='vũ công', bybeat='cho vũ công: xếp theo nhịp', bystone='cho bà bếp: xếp theo phiến đá', large='khay to', small='khay nhỏ', turn='1 nằm cạnh 7',
               read='8 nằm cạnh 4', result='7 · 8 là 4', at3='ở nhịp 3', empty='phiến màu xám không có ai', slip='mẩu giấy', leap='lùi mười nhịp', start='phiến 3',
               keeps='giữ kín', calls='gọi to', hears='nghe 23, 5, 8, 19', both='bí mật chung: 2', dial='mặt số 23, vũ công số 5', let6='số 19 nhảy 6 nhịp', let15='số 8 nhảy 15 nhịp', back='nhịp',
               t1='Bảng nhịp của vũ công số 2. Dải trên là các nhịp từ 0 đến 11 với phiến đá, dải dưới là các phiến từ 1 đến 12 với nhịp',
               t2='Hai chiếc khay tròn trên một chiếc ghim, ghi các phiến đá theo thứ tự điệu nhảy. Số 1 của khay nhỏ nằm cạnh số 7 của khay to',
               t3='Phía trên là mười hai vũ công, phía dưới là mười hai phiến đá. Ở nhịp 3 họ đứng trên các phiến 1, 5, 8 và 12, mỗi phiến ba người',
               t4='Một trăm chấm: nhịp của mỗi phiến từ 1 đến 100 với vũ công số 2 trên sân 101 phiến', t5='Bàn cờ các nhịp từ 0 đến 99. Những cú nhảy đi từ 69 xuống theo cột cho đến 9',
               t6='Alice và Oliver gọi to phiến 8 và phiến 19 qua sân, bà Lennadom đứng nghe. Nhịp 6 và nhịp 15 được giữ kín', t7='Con đường của câu chuyện trong sáu ô',
               road_=[('Bảng nhịp', 'từ phiến đá ra nhịp'), ('Cộng nhịp', 'là nhân phiến đá'), ('Bỏ mười hai', 'không phải mười ba'), ('Khăn tay', 'd người hoặc không ai'),
                      ('Lùi mười nhịp', '20 lần xem, không phải 100'), ('Bí mật', 'đi nhanh, về chậm')]),
}
SHADES = {1: '#7a5ea8', 5: ORANGE, 8: BLUE, 12: '#3d8b57'}


def first(t, num):
    s = Sheet(700, 300)
    s.rect(8, 8, 684, 284, SAND, INK, 2, 6)
    for y, title, tops, values, rows in ((66, 'bybeat', range(12), STONES, ('beat', 'stone')), (200, 'bystone', range(1, 13), [BEAT[a] for a in range(1, 13)], ('stone', 'beat'))):
        s.text(92, y - 18, t[title], at='start', bold=True)
        for row, key in enumerate(rows):
            s.text(84, y + 26 + 36 * row, t[key], at='end', size=15)
        for i, (a, b) in enumerate(zip(tops, values, strict=True)):
            x = 92 + 48.5 * i
            hit = {a, b} == {8, 9} and (a == 8) == (title == 'bybeat')
            for row, (v, key) in enumerate(((a, rows[0]), (b, rows[1]))):
                fill, opacity = (ORANGE, .4) if hit else (BLUE, .2) if key == 'stone' else ('#fff', 1)
                s.cell(x, y + 36 * row, 46, 34, v, fill, opacity, bold=key == 'stone')
    return s


def second(t, num):
    s = Sheet(700, 380)
    x, y = 210, 190
    s.add(f'<circle cx="{x}" cy="{y}" r="176" fill="{SAND}" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="118" fill="#fff" stroke="{INK}" stroke-width="2"/>')

    def at(k, r):
        a = 2 * pi * k / 12
        return x + r * sin(a), y - r * cos(a)
    for k in range(12):
        big, small = STONES[k], STONES[(k - BEAT[7]) % 12]
        colour = BLUE if big == 7 else ORANGE if big == 4 else None
        for r, v in ((147, big), (92, small)):
            px, py = at(k, r)
            if colour:
                s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="19" fill="{colour}"/>')
            s.text(px, py + 7, v, '#fff' if colour else INK, size=20, bold=True)
        (x1, y1), (x2, y2) = at(k + .5, 118), at(k + .5, 176)
        s.line(x1, y1, x2, y2, GREY, 1)
        (x1, y1), (x2, y2) = at(k + .5, 66), at(k + .5, 118)
        s.line(x1, y1, x2, y2, GREY, 1)
    s.add(f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>')
    s.text(x, y + 32, t['small'], size=14)
    s.text(352, 354, t['large'], at='start', size=14)
    s.add(f'<circle cx="440" cy="120" r="12" fill="{BLUE}"/><circle cx="440" cy="170" r="12" fill="{ORANGE}"/>')
    s.text(462, 126, t['turn'], at='start', size=19)
    s.text(462, 176, t['read'], at='start', size=19)
    s.text(462, 226, t['result'], at='start', size=22, bold=True)
    return s


def third(t, num):
    s = Sheet(700, 310)
    s.text(12, 25, t['dancer'], at='start', bold=True, size=15)
    s.text(12, 296, f'{t["stone"]}, {t["at3"]}', at='start', bold=True, size=15)
    s.text(690, 296, t['empty'], at='end', size=14)
    for x, stone in CUBES.items():
        a, b, c = 45 + 55.5 * (x - 1), 45 + 55.5 * (stone - 1), SHADES[stone]
        s.arrow(a, 78, b + (a - b) * .07, 222, c, 2.5)
        s.add(f'<circle cx="{a}" cy="58" r="19" fill="{c}"/>')
        s.text(a, 65, x, '#fff', size=18, bold=True)
    for stone in range(1, 13):
        b, full = 45 + 55.5 * (stone - 1), stone in SHADES
        s.add(f'<circle cx="{b}" cy="246" r="20" fill="{SHADES[stone] if full else PALE}"/>')
        s.text(b, 253, stone, '#fff' if full else INK, size=18, bold=True)
    return s


def fourth(t, num):
    s = Sheet(700, 370)
    left, base, dx, dy = 60, 320, 6.1, 2.95
    for k in range(0, 101, 20):
        s.line(left, base - dy * k, left + 610, base - dy * k, PALE, 1)
        s.text(left - 10, base - dy * k + 5, k, at='end', size=14)
        s.text(left + dx * k, base + 20, k, size=14)
    s.arrow(left, base, left + 625, base, INK, 1.6)
    s.arrow(left, base, left, 12, INK, 1.6)
    s.text(690, base + 42, t['stone'], at='end', bold=True, size=15)
    s.text(left + 10, 20, t['beat'], at='start', bold=True, size=15)
    for a in range(1, 101):
        s.dot(left + dx * a, base - dy * BIG[a], BLUE, 3.4)
    for a in (2, 3, 4):
        s.dot(left + dx * a, base - dy * BIG[a], ORANGE, 6)
    points = [(left + dx * a, base - dy * BIG[a]) for a in range(1, 101)]
    for a, reach in ((3, 60), (2, 45), (4, 95)):         # a label in the free place that is nearest to its point
        x, y, words = left + dx * a, base - dy * BIG[a], f'{t["stone"]} {a}: {t["beat"]} {BIG[a]}'
        wide, spots = 8.3 * len(words), [(x + i, y - j) for i in range(14, reach + 200, 4) for j in range(4 if a == 3 else 14, 90, 4)]
        free = [(p, q) for p, q in spots if not any(p - 7 < u < p + wide + 5 and q - 18 < v < q + 9 for u, v in points)]
        p, q = min(free, key=lambda c: (c[0] - x) ** 2 + 2 * (c[1] - y) ** 2)
        s.line(x + 5, y - 3, p - 4, q - 5, ORANGE, 1.4)
        s.text(p, q, words, '#a8520a', at='start', size=14, bold=True)
        points += [(p + i, q - 5) for i in range(0, int(wide), 8)]
    return s


def fifth(t, num):
    s = Sheet(700, 372)
    s.text(60, 20, t['back'], at='start', size=15, bold=True)
    slip, column = dict(enumerate(SMALL)), {69 - 10 * i: stone for i, stone in enumerate(LEAPS)}
    for beat in range(100):
        x, y = 60 + 46 * (beat % 10), 300 - 30 * (beat // 10)
        on, col = beat < 10, beat in column
        s.rect(x, y, 44, 28, BLUE if on else ORANGE if col else '#fff', BLUE if on else ORANGE if col else PALE, 1.2, 3, .25 if on or col else 1)
        s.text(x + 22, y + 20, beat, INK if on or col else GREY, size=14, bold=on or col)
    for i in range(6):
        y = 300 - 30 * (6 - i)
        s.path(f'M{522} {y + 14}Q{542} {y + 29} {526} {y + 42}', stroke=ORANGE, width=2.5)
        s.text(546, y + 20, f'{t["stone"]} {LEAPS[i]}', at='start', size=15)
    s.text(546, 320, f'{t["stone"]} {LEAPS[6]}', '#a8520a', at='start', size=16, bold=True)
    s.text(60, 354, f'{t["slip"]}: {t["stone"]}  ' + ', '.join(map(str, slip.values())), BLUE, at='start', size=15, bold=True)
    s.text(546, 110, t['leap'], '#a8520a', at='start', size=15, bold=True)
    return s


def sixth(t, num):
    s = Sheet(700, 330)
    s.rect(225, 12, 250, 306, SAND, GREY, 1.5, 12)
    s.text(350, 40, t['dial'], bold=True, size=16)
    s.add(person('alice', 60, 215, 1), person('oliver', 640, 215, 1, look=-1))
    s.add(person(LENNADOM, 350, 285, .9))
    s.text(350, 308, t['hears'], size=15)
    for x, secret, call, y, a, b in ((150, 6, 8, 78, 205, 495), (550, 15, 19, 122, 495, 205)):
        s.rect(x - 38, 30, 76, 54, BLUE, BLUE, 2, 8, .18)
        s.text(x, 50, t['keeps'], size=14)
        s.text(x, 75, secret, size=20, bold=True)
        s.arrow(a, y, b, y, ORANGE, 3)
        s.cell(350 - 48, y - 15, 96, 30, f'{t["calls"]} {call}', '#fff', 1, '#a8520a', True)
    for x, key in ((110, 'let6'), (590, 'let15')):
        s.text(x, 250, t[key], size=15)
        s.rect(x - 88, 266, 176, 38, BLUE, BLUE, 2, 8, .18)
        s.text(x, 291, t['both'], size=16, bold=True)
    return s


def seventh(t, num):
    s = Sheet(700, 214)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((first, second, third, fourth, fifth, sixth, seventh), 1):
        picture(t, num).save(f'{i:02d}', lang, t[f't{i}'])


if __name__ == '__main__':
    both(draw, TEXT)
