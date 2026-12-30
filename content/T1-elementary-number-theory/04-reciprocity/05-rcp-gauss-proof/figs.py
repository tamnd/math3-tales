"""The six pictures of T1 4.5: the kitchen, the bundle, two accounts, the mirror on the dial, four and five notches, the road."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import sign, turns

SHE = ('nell', dict(coat='#a9772a', hair='#c9c5bd'))
STONE, WOOD, FIRE = '#efece4', '#c99a5f', '#e2632b'
TEXT = {
    'en': dict(
        stove='stove', left='four sticks left', tied='20 bundles', bundle='one bundle: 3 equal products', alone='alone',
        cube='the chord to the power 3', short=['short account', '5 · g'], long=['account in sticks', '−g + 3X'], times='times g', end=['25 = −5 + 3Y', '3 divides 5 + 1'],
        yes='square', no='no square', mirror='mirror', star='7* = −7 stops at 4',
        four='four notches: back after 2 shifts', five='five notches: steps of 2 reach all',
        road=[('Sticks', 'a notch for each bracket'), ('Bundles', 'one stick and its shifts'), ('Single sticks', 'the sign of q for p'),
              ('Short account', 'the sign of p* for q'), ('One law', 'both signs are equal'), ('q is prime', 'or a bundle is too small')],
        titles=['A kitchen with a stove. Quennadom holds a stick in front of it, three more lie on the table, and Alice raises her hand. Twenty bundles are piled up on the right',
                'Three sticks with the notches 1 1 2, 2 1 1 and 1 2 1 in one bundle, and next to them a stick with 3 3 3',
                'From one box two arrows lead to the two accounts, and from these to the equation 25 = -5 + 3Y',
                'A dial with eleven marks and a vertical mirror line. The squares 1, 3, 4, 5 and 9 are blue. An arrow leads from 7 to 4',
                'On the left a round with four places, of which steps of two reach only two. On the right a round with five places, all of them on a star',
                'Six steps: sticks, bundles, single sticks, short account, one law, q is prime']),
    'vi': dict(
        stove='lò', left='còn thừa bốn que', tied='20 bó', bundle='một bó: 3 tích bằng nhau', alone='đứng một mình',
        cube='hợp âm lũy thừa bậc 3', short=['cách tính ngắn', '5 · g'], long=['tính bằng que củi', '−g + 3X'], times='nhân với g', end=['25 = −5 + 3Y', '5 + 1 chia hết cho 3'],
        yes='số chính phương', no='không phải', mirror='gương', star='7* = −7 dừng ở 4',
        four='bốn số: 2 lần là như cũ', five='năm số: bước dài 2 tới mọi chỗ',
        road=[('Que củi', 'mỗi ngoặc khắc một số'), ('Bó củi', 'đưa số cuối lên đầu'), ('Que dôi ra', 'dấu của q trên mặt p'),
              ('Cách tính ngắn', 'dấu của p* trên mặt q'), ('Một luật', 'hai dấu bằng nhau'), ('q nguyên tố', 'nếu không, bó thiếu que')],
        titles=['Căn bếp có cái lò. Bà Quennadom cầm một que củi trước cửa lò, ba que nữa nằm trên bàn, Alice giơ tay. Hai mươi bó củi xếp bên phải',
                'Ba que khắc 1 1 2, 2 1 1 và 1 2 1 trong một bó, bên cạnh là một que khắc 3 3 3',
                'Từ một ô có hai mũi tên dẫn tới hai cách tính, rồi từ đó tới đẳng thức 25 = -5 + 3Y',
                'Mặt đồng hồ mười một vạch với một đường gương thẳng đứng. Các số chính phương 1, 3, 4, 5 và 9 màu xanh. Một mũi tên dẫn từ 7 sang 4',
                'Bên trái là vòng tròn bốn chỗ, bước dài hai chỉ tới hai chỗ. Bên phải là vòng tròn năm chỗ, mọi chỗ đều nằm trên một hình sao',
                'Sáu bước: que củi, bó củi, que dôi ra, cách tính ngắn, một luật, q nguyên tố']),
}


def at(x, y, r, k, n):
    a = radians(360 * k / n)
    return x + r * sin(a), y - r * cos(a)


def stick(s, x, y, marks, w=150, h=26):
    s.rect(x, y, w, h, WOOD, '#7a5a3c', 1.5, h / 2)
    for k, m in enumerate(marks):
        cx = x + w * (k + .5) / len(marks)
        s.add(f'<circle cx="{cx:.1f}" cy="{y + h / 2}" r="{h / 2 - 1}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
        s.text(cx, y + h / 2 + 5.5, m, size=16, bold=True)


def kitchen(t, num):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 296, '#f4ecd9', 'none')
    s.rect(0, 296, 700, 44, '#d9c7a0', 'none')
    s.rect(34, 120, 130, 180, '#5b5f63', INK, 2, 6)
    s.rect(80, 0, 38, 120, '#5b5f63', INK, 2)
    s.rect(56, 190, 86, 70, '#2f3133', INK, 2, 4)
    for x, h in ((74, 34), (98, 50), (122, 32)):
        s.path(f'M{x - 12} 260Q{x - 14} {260 - h * .5:.0f} {x} {260 - h}Q{x + 14} {260 - h * .5:.0f} {x + 12} 260Z', FIRE)
    s.text(99, 150, t['stove'], '#fff', size=16)
    s.add(kit.person(SHE, 208, 312, .98, -1, -8))
    s.rect(164, 220, 44, 9, WOOD, '#7a5a3c', 1.2, 4)
    s.rect(262, 214, 150, 10, '#a77b4c', INK, 1.5)
    for x in (274, 394):
        s.rect(x, 224, 8, 88, '#a77b4c', INK, 1.2)
    for x, y in ((276, 204), (344, 204), (310, 194)):
        s.rect(x, y, 60, 9, WOOD, '#7a5a3c', 1.2, 4)
    s.text(337, 166, t['left'], size=15, bold=True)
    s.add(kit.person('alice', 446, 316, .92, -1, 60))
    for r in range(4):
        for c in range(5):
            x, y = 508 + 37 * c, 286 - 30 * r
            for dx, dy in ((-7, 4), (7, 4), (0, -7)):
                s.add(f'<circle cx="{x + dx}" cy="{y + dy}" r="7.5" fill="{WOOD}" stroke="#7a5a3c" stroke-width="1.3"/>')
            s.ring(x, y, 16.5, 15.5, '#8c2f39', 1.6, '')
    s.text(582, 160, t['tied'], size=15, bold=True)
    s.add(kit.cat(330, 322, .8))
    return s


def bundle(t, num):
    s = Sheet(700, 220)
    for k, m in enumerate(((1, 1, 2), (2, 1, 1), (1, 2, 1))):
        stick(s, 90, 34 + 42 * k, m, 200, 32)
    for x in (151, 217):
        s.rect(x, 22, 12, 138, 'none', '#8c2f39', 3, 6)
    for y in (50, 92):
        s.path(f'M302 {y}C330 {y} 330 {y + 42} 306 {y + 42}', stroke=INK, width=2)
        s.poly([(302, y + 42), (312, y + 37), (312, y + 47)], INK)
    s.text(190, 194, t['bundle'], size=16)
    stick(s, 440, 76, (3, 3, 3), 200, 32)
    s.path('M428 92C404 92 404 50 428 50H652C676 50 676 92 654 92', stroke=INK, width=2)
    s.poly([(652, 92), (662, 87), (662, 97)], INK)
    s.text(540, 194, t['alone'], size=16)
    assert len(turns((1, 1, 2))) == 3 and len(turns((3, 3, 3))) == 1
    return s


def accounts(t, num):
    s = Sheet(700, 330)

    def box(x, y, w, h, words, fill, colour=INK):
        s.rect(x, y, w, h, fill, colour, 2, 8)
        for k, v in enumerate(words):
            s.text(x + w / 2, y + h / 2 + 6 + (k - (len(words) - 1) / 2) * 27, v, size=16, bold=k == len(words) - 1)
    box(235, 16, 230, 46, [t['cube']], STONE)
    box(60, 112, 230, 78, t['short'], '#cfe0f2', BLUE)
    box(410, 112, 230, 78, t['long'], '#f6d3b0', ORANGE)
    s.arrow(290, 66, 200, 108, INK, 2.5)
    s.arrow(410, 66, 500, 108, INK, 2.5)
    s.text(350, 158, '=', size=30, bold=True)
    box(225, 238, 250, 78, t['end'], '#fff')
    s.arrow(200, 194, 268, 234, INK, 2.5)
    s.arrow(500, 194, 432, 234, INK, 2.5)
    s.text(350, 218, t['times'], size=15, italic=True)
    return s


def mirror(t, num):
    s = Sheet(700, 330)
    x, y, r = 240, 168, 122
    s.ring(x, y, r, r, GREY, 1.5, '')
    s.line(x, 14, x, 322, '#7d8f96', 2, '7 5')
    s.text(x + 10, y + 92, t['mirror'], '#5d6f76', at='start', size=15, italic=True)
    a, b = at(x, y, r - 22, 7, 11), at(x, y, r - 22, 4, 11)
    s.arrow(*a, b[0] - 2, b[1], INK, 3)
    for k in range(11):
        cx, cy = at(x, y, r, k, 11)
        e = sign(k, 11)
        s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="17" fill="{BLUE if e == 1 else ORANGE if e else "#fff"}" stroke="{INK}" stroke-width="1.4"/>')
        s.text(cx, cy + 6, k, '#fff' if e else INK, bold=True)
    s.text(452, 116, t['star'], at='start', size=20, bold=True)
    for yy, c, words in ((160, BLUE, t['yes']), (192, ORANGE, t['no'])):
        s.dot(462, yy - 5, c, 9)
        s.text(482, yy, words, at='start')
    return s


def notches(t, num):
    s = Sheet(700, 270)
    for x, n, marks, words in ((180, 4, (1, 2, 1, 2), t['four']), (520, 5, '-----', t['five'])):
        y, r = 114, 82
        s.ring(x, y, r, r, GREY, 1.3)
        hit, k = [0], 0
        while (k := (k + 2) % n) != 0:
            hit.append(k)
        for i, k in enumerate(hit):
            a, b = at(x, y, r, k, n), at(x, y, r, hit[(i + 1) % len(hit)], n)
            d = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
            off = 7 if n == 4 else 0
            u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
            s.arrow(a[0] + 20 * u[0] - off * u[1], a[1] + 20 * u[1] + off * u[0], b[0] - 20 * u[0] - off * u[1], b[1] - 20 * u[1] + off * u[0], BLUE, 2.5)
        for k in range(n):
            cx, cy = at(x, y, r, k, n)
            s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="18" fill="{SAND if k in hit else "#fff"}" stroke="{INK}" stroke-width="1.4"/>')
            s.text(cx, cy + 6, marks[k] if n == 4 else 1, bold=True)
        s.text(x, 254, words, size=16)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, make in enumerate((kitchen, bundle, accounts, mirror, notches, road)):
        make(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
