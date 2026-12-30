"""The pictures of T1 2.1: the way of a dancer, the road with a tail, the step clock and the three rings."""
import runpy
from math import cos, radians, sin
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import LOST, RINGS, STEPS, way

HERE = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))
Dial, LENNADOM = HERE['Dial'], HERE['LENNADOM']

TEXT = {
    'en': dict(beat='beat', home='home, soup!', begin='start', steps='steps', dancer='dancer', never='nobody', road='the road', ring='the ring', neck='the neck',
               near='from near', back='one step back:', which='which of the two?', lost='and round again', unit='can be undone', other='cannot be undone',
               stones='the stones', stones2='full rounds of 13 go', clock='the step clock', clock2='full rounds of 4 go', hour='beat',
               thousand='beat 1000 = 250 · 4 + 0: home', a='ring of 1', b='ring of 2', c='ring of 4', eq='12 = 3 · 4',
               t1='The dial of the school with the way of dancer 5: from 1 to 5, to 12, to 8 and back to 1',
               t2='A row of squares for each of the twelve dancers, one square for each step until home',
               t3='A road that leads into a ring, and the place where they meet from near, with two arrows into one stone',
               t4='The dial with twelve stones. Dancer 2 goes 1, 2, 4, 8 and then between 4 and 8',
               t5='The dial of thirteen stones with the ring of dancer 5, and beside it his step clock with four hours',
               t6='The twelve stones in three rings of four: 1, 5, 12, 8; then 2, 10, 11, 3; then 4, 7, 9, 6', t7='The road of the tale in six boxes',
               road_=[('A way of steps', 'times 5, less thirteens'), ('The order', 'first time back on 1'), ('No tail', 'a step can be undone'),
                      ('The step clock', 'beats counted by d'), ('Equal rings', '12 = 3 · 4'), ('A rule', 'the order divides φ(n)')]),
    'vi': dict(beat='nhịp', home='về nhà, có súp!', begin='xuất phát', steps='bước', dancer='vũ công số', never='không ai', road='con đường', ring='cái vòng', neck='chỗ cổ',
               near='nhìn gần', back='lùi một bước:', which='về phiến nào đây?', lost='lại quay vòng', unit='gỡ lại được', other='không gỡ lại được',
               stones='sân đá', stones2='bỏ các vòng 13', clock='đồng hồ đếm bước', clock2='bỏ các vòng 4', hour='nhịp',
               thousand='nhịp 1000 = 250 · 4 + 0: ở nhà', a='vòng của phiến 1', b='vòng của phiến 2', c='vòng của phiến 4', eq='12 = 3 · 4',
               t1='Mặt số của trường với đường đi của vũ công số 5: từ 1 sang 5, sang 12, sang 8 rồi về 1',
               t2='Mười hai vũ công, mỗi người một hàng ô vuông, mỗi ô là một bước trên đường về nhà',
               t3='Một con đường dẫn vào một cái vòng, và chỗ chúng gặp nhau khi nhìn gần, có hai mũi tên vào một phiến đá',
               t4='Mặt số mười hai phiến đá. Vũ công số 2 đi 1, 2, 4, 8 rồi quẩn quanh giữa 4 và 8',
               t5='Mặt số mười ba phiến đá với vòng của vũ công số 5, bên cạnh là đồng hồ đếm bước có bốn giờ',
               t6='Mười hai phiến đá chia thành ba vòng bốn phiến: 1, 5, 12, 8; rồi 2, 10, 11, 3; rồi 4, 7, 9, 6', t7='Con đường của câu chuyện trong sáu ô',
               road_=[('Đường đi', 'nhân 5, bỏ các vòng 13'), ('Cấp', 'lần đầu về lại phiến 1'), ('Không có cổ', 'bước nào cũng gỡ lại được'),
                      ('Đồng hồ đếm bước', 'nhịp đếm theo vòng d'), ('Các vòng bằng nhau', '12 = 3 · 4'), ('Quy tắc', 'cấp là ước của φ(n)')]),
}


def first(t, num):
    s = Sheet(700, 390)
    d = Dial(s, 190, 205, 145, 13)
    d.stones({1: ORANGE, 5: BLUE, 12: BLUE, 8: BLUE})
    d.way([1, 5, 12, 8, 1], BLUE)
    for i, (sum_, stone) in enumerate((('1 · 5 = 5', 5), ('5 · 5 = 25 = 13 + 12', 12), ('12 · 5 = 60 = 52 + 8', 8), ('8 · 5 = 40 = 39 + 1', 1))):
        y = 70 + 48 * i
        s.text(385, y, f'{t["beat"]} {i + 1}', at='start', size=15)
        s.text(455, y, sum_, at='start', size=16, bold=True)
        s.add(f'<circle cx="650" cy="{y - 5}" r="15" fill="{ORANGE if stone == 1 else BLUE}"/>')
        s.text(650, y + 1, stone, '#fff', bold=True)
    s.text(650, 252, t['home'], at='end', bold=True)
    s.add(person(LENNADOM, 425, 375, .62), person('oliver', 520, 375, .62, look=-1), person('alice', 565, 375, .62, look=-1))
    return s


def second(t, num):
    s = Sheet(700, 400)
    for i, a in enumerate(sorted(STEPS, key=lambda a: (STEPS[a], a))):
        y = 24 + 27 * i
        s.text(150, y + 16, f'{t["dancer"]} {a}', at='end', size=15)
        for k in range(STEPS[a]):
            s.rect(165 + 40 * k, y, 34, 21, ORANGE if k + 1 == STEPS[a] else BLUE, r=4, opacity=1 if k + 1 == STEPS[a] else .28)
    for k in range(1, 13):
        used = k in STEPS.values()
        s.text(182 + 40 * (k - 1), 370, k, INK if used else GREY, bold=used)
        if not used:
            s.line(174 + 40 * (k - 1), 378, 190 + 40 * (k - 1), 354, GREY, 2)
    s.text(150, 370, t['beat'], at='end', size=15)
    return s


def third(t, num):
    s = Sheet(700, 300)
    cx, cy, r = 285, 140, 75

    def stone(x, y, name='', colour='#fff', size=15):
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size}" fill="{colour}" stroke="{GREY if colour == "#fff" else colour}" stroke-width="1.8"/>')
        if name:
            s.text(x, y + 6, name, '#fff' if colour != '#fff' else INK, bold=True)
    road = [(35, 225), (85, 185), (143, 152)]
    ring = [(cx + r * cos(radians(180 + 60 * k)), cy + r * sin(radians(180 + 60 * k))) for k in range(6)]
    chain = road + ring + [ring[0]]
    for i, ((x1, y1), (x2, y2)) in enumerate(zip(chain, chain[1:], strict=False)):
        long = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        u, v = (x2 - x1) / long, (y2 - y1) / long
        s.arrow(x1 + 18 * u, y1 + 18 * v, x2 - 18 * u, y2 - 18 * v, ORANGE if i in (2, 8) else INK, 3 if i in (2, 8) else 2)
    for i, (x, y) in enumerate(road + ring):
        stone(x, y, '1' if i == 0 else '', ORANGE if i == 3 else '#fff')
    s.text(80, 262, t['road'], size=16)
    s.text(cx, cy + 6, t['ring'], size=16)
    s.text(200, 105, t['neck'], at='end', bold=True)
    s.line(395, 20, 395, 280, PALE, 2)
    s.text(550, 40, t['near'], bold=True)
    stone(560, 150, '', ORANGE, 24)
    for x, y in ((445, 90), (445, 210)):
        stone(x, y, '?', size=24)
        long = ((560 - x) ** 2 + (150 - y) ** 2) ** .5
        u, v = (560 - x) / long, (150 - y) / long
        s.arrow(x + 28 * u, y + 28 * v, 560 - 28 * u, 150 - 28 * v, ORANGE, 4, head=14)
    s.text(550, 245, t['back'])
    s.text(550, 267, t['which'])
    return s


def fourth(t, num):
    s = Sheet(700, 340)
    d = Dial(s, 190, 178, 130, 12)
    d.stones({1: BLUE, 5: BLUE, 7: BLUE, 11: BLUE}, sleeper=False)
    d.way([1, 2, 4], INK)
    x1, y1 = d.at(4)
    x2, y2 = d.at(8)
    s.arrow(x1 - 19, y1 + 8, x2 + 19, y2 + 8, ORANGE, 3)
    s.arrow(x2 + 19, y2 - 6, x1 - 19, y1 - 6, ORANGE, 3)
    s.text((x1 + x2) / 2, y1 - 16, t['lost'], size=15)
    for i, (a, b) in enumerate(zip(LOST, LOST[1:] + [4], strict=True)):
        extra = '' if a * 2 < 12 else f' = 12 + {b}'
        s.text(430, 90 + 36 * i, f'{a} · 2 = {a * 2}{extra}', at='start', bold=True)
    for i, (key, colour) in enumerate((('unit', BLUE), ('other', '#fff'))):
        s.add(f'<circle cx="440" cy="{258 + 34 * i}" r="11" fill="{colour}" stroke="{GREY if i else BLUE}" stroke-width="1.8"/>')
        s.text(462, 264 + 34 * i, t[key], at='start')
    return s


def fifth(t, num):
    s = Sheet(700, 370)
    ring = way(5, 13)
    d = Dial(s, 175, 200, 125, 13, 14)
    d.stones({1: ORANGE, 5: BLUE, 12: BLUE, 8: BLUE}, face=15)
    d.way(ring + [1], BLUE)
    s.text(175, 26, t['stones'], bold=True)
    s.text(175, 362, t['stones2'], size=15)
    c = Dial(s, 510, 190, 90, 4, 24)
    c.stones({0: ORANGE, 1: BLUE, 2: BLUE, 3: BLUE}, names=ring, sleeper=False, face=18)
    for k in range(4):
        c.step(k, k + 1, INK, 2)
        x, y = c.at(k, 48)
        s.text(x, y + 5, k, size=17)
    s.text(510, 192, t['hour'], size=14)
    s.text(510, 26, t['clock'], bold=True)
    s.text(510, 325, t['clock2'], size=15)
    s.text(510, 355, t['thousand'], bold=True, size=15)
    s.arrow(330, 190, 385, 190, GREY, 3)
    return s


def sixth(t, num):
    s = Sheet(700, 370)
    d = Dial(s, 195, 195, 145, 13)
    paint = {}
    for ring, colour in zip(RINGS, (BLUE, ORANGE, INK), strict=True):
        paint |= dict.fromkeys(ring, colour)
    d.stones(paint)
    for ring, colour, dash in zip(RINGS, (BLUE, ORANGE, INK), ('', '7 5', '2 6'), strict=True):
        d.way(ring + ring[:1], colour, 2.5, dash)
    for i, (ring, colour, key) in enumerate(zip(RINGS, (BLUE, ORANGE, INK), 'abc', strict=True)):
        y = 80 + 90 * i
        s.text(400, y - 26, t[key], at='start', size=15)
        for k, stone in enumerate(ring):
            s.cell(400 + 68 * k, y - 14, 60, 38, stone, colour, .2, bold=True)
    s.text(536, 335, t['eq'], bold=True, size=20)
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
