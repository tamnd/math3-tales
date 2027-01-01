"""The seven pictures of D11 9.3, drawn from the nets in sums.py."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FIRST, NINE, PRISM, SEVEN, STAR, TENTH, triangles

ROPE, WOOD = '#a8763e', '#c9a574'
TEXT = {
    'en': dict(ring='the ring', net='the net', apart='its three triangles', star='5 ropes and full', seven='7 ropes and full', fits='3 + 3: six places are enough', over='3 + 4: one post counted twice',
               six='6 posts', four='4 posts', two='2 posts', away='at most {}', ten='the tenth rope', none='no triangle', pair='two triangles',
               road=[('A full net', 'but not the best one'), ('The two ends', 'six places for both'), ('Two posts away', '5 + 3 + 1 = 9'),
                     ('Three against three', 'nine ropes, no triangle'), ('The tenth rope', 'at least three triangles'), ('Nine or fewer', 'the count can be silent')],
               titles=['Left a ring with six posts and a man between three ropes. Right six numbered points with seven lines, and the triangle 1, 2, 3 is shaded',
                       'Left a star: post 1 joined to five others. Right a loop of five posts, and a sixth post joined to posts 1 and 4',
                       'Left a rope between u and v, and two more posts at each end. Right v has three more posts, and one of them is joined to u too',
                       'Six posts, then four posts, then two. At each step one rope and its two ends are marked',
                       'Left posts 1, 2, 3 above and 4, 5, 6 below with nine ropes and a tenth one between 1 and 2. Right the same net three times, with one shaded triangle each: 1, 2, 4, then 1, 2, 5, then 1, 2, 6',
                       'Two nets with nine ropes. Left three against three. Right two triangles, one in the other, joined by three ropes',
                       'Six steps: a full net, the two ends, two posts away, three against three, the tenth rope, nine or fewer']),
    'vi': dict(ring='võ đài', net='tấm lưới', apart='ba tam giác của nó', star='5 sợi dây, đã đầy', seven='7 sợi dây, đã đầy', fits='3 + 3: sáu chỗ là đủ', over='3 + 4: một cọc bị đếm hai lần',
               six='6 cọc', four='4 cọc', two='2 cọc', away='nhiều nhất {}', ten='sợi dây thứ mười', none='không có tam giác', pair='hai tam giác',
               road=[('Tấm lưới đầy', 'chưa phải tốt nhất'), ('Hai đầu dây', 'sáu chỗ cho cả hai'), ('Nhổ hai cọc', '5 + 3 + 1 = 9'),
                     ('Ba đối ba', 'chín sợi, không tam giác'), ('Sợi thứ mười', 'ít nhất ba tam giác'), ('Chín sợi trở xuống', 'phép đếm có thể bó tay')],
               titles=['Bên trái là võ đài sáu cọc, một người kẹt giữa ba sợi dây. Bên phải là sáu điểm đánh số với bảy đoạn nối, tam giác 1, 2, 3 được tô màu',
                       'Bên trái là ngôi sao: cọc 1 nối với năm cọc kia. Bên phải là vòng năm cọc, cọc thứ sáu nối với cọc 1 và cọc 4',
                       'Bên trái là sợi dây nối u và v, mỗi đầu có thêm hai cọc. Bên phải v có thêm ba cọc, và một trong số đó cũng nối với u',
                       'Sáu cọc, rồi bốn cọc, rồi hai cọc. Ở mỗi bước, một sợi dây và hai đầu của nó được đánh dấu',
                       'Bên trái là các cọc 1, 2, 3 ở trên, 4, 5, 6 ở dưới với chín sợi dây và sợi thứ mười giữa 1 và 2. Bên phải là tấm lưới ấy vẽ ba lần, mỗi lần tô màu một tam giác: 1, 2, 4, rồi 1, 2, 5, rồi 1, 2, 6',
                       'Hai tấm lưới chín sợi dây. Bên trái ba đối ba. Bên phải hai tam giác lồng nhau, nối bằng ba sợi dây',
                       'Sáu bước: tấm lưới đầy, hai đầu dây, nhổ hai cọc, ba đối ba, sợi thứ mười, chín sợi trở xuống']),
}


def net(s, at, ropes, colour=ROPE, width=3, dots=INK, r=13):
    for a, b in ropes:
        s.line(*at[a], *at[b], colour, width)
    for n, p in at.items():
        s.dot(*p, dots, r, n)


def six(x, y, r, turn=0):
    return {n: (x + r * sin(radians(60 * (n - 1) + turn)), y - r * cos(radians(60 * (n - 1) + turn))) for n in range(1, 7)}


def ring(t, num):
    s = Sheet(700, 320)
    s.poly([(20, 268), (90, 160), (290, 160), (350, 268)], SAND, GREY, 1.5)
    at = {1: (95, 178), 2: (276, 178), 3: (322, 250), 4: (176, 276), 5: (62, 262), 6: (40, 214)}
    def rope(a, b):
        for h in (26, 52):
            s.line(at[a][0], at[a][1] - h, at[b][0], at[b][1] - h, ROPE, 3)
    for a, b in ((1, 2), (1, 6), (5, 6)):
        rope(a, b)
    s.add(kit.person('magnus', 232, 246, .78, 1, 35))
    for a, b in ((2, 3), (1, 3), (3, 4), (4, 5)):
        rope(a, b)
    for n, (x, y) in at.items():
        s.rect(x - 7, y - 70, 14, 74, WOOD, INK, 1.5, 3)
        s.text(x, y - 76, n, size=16, bold=True)
    s.text(180, 32, t['ring'], size=16, bold=True)
    flat = {1: (458, 92), 2: (600, 92), 3: (660, 190), 4: (560, 268), 5: (440, 250), 6: (398, 168)}
    for tri in triangles(FIRST):
        s.poly([flat[n] for n in tri], ORANGE, None, 0, .28)
    net(s, flat, FIRST)
    s.text(530, 32, t['net'], size=16, bold=True)
    return s


def full(t, num):
    s = Sheet(700, 290)
    net(s, six(180, 162, 104), STAR)
    x, y, r = 520, 165, 104
    at = {n: (x + r * sin(radians(a)), y - r * cos(radians(a))) for n, a in ((1, 72), (2, 144), (3, 216), (4, 288), (5, 0))}
    at[6] = (x, y - 24)
    net(s, at, SEVEN)
    s.text(180, 30, t['star'], size=16, bold=True)
    s.text(520, 30, t['seven'], size=16, bold=True)
    return s


def ends(t, num):
    s = Sheet(700, 280)
    for side, x in enumerate((20, 370)):
        u, v = (x + 90, 130), (x + 220, 130)
        left = [(x + 20, 70), (x + 20, 190)]
        right = [(x + 290, 70), (x + 290, 190)]
        if side:
            both_ends = (x + 155, 218)
            s.poly([u, v, both_ends], ORANGE, None, 0, .28)
            s.line(*u, *both_ends, BLUE, 3)
            s.line(*v, *both_ends, ORANGE, 3)
            left = left[:1]
            s.dot(*both_ends, INK, 11)
        for p in left:
            s.line(*u, *p, BLUE, 3)
            s.dot(*p, GREY, 11)
        for p in right:
            s.line(*v, *p, ORANGE, 3)
            s.dot(*p, GREY, 11)
        s.line(*u, *v, INK, 4)
        s.dot(*u, BLUE, 17, 'u')
        s.dot(*v, ORANGE, 17, 'v')
        s.text(u[0] + 2, u[1] - 26, 3, BLUE, size=18, bold=True)
        s.text(v[0] - 2, v[1] - 26, 4 if side else 3, ORANGE, size=18, bold=True)
        s.text(x + 155, 30, t['over'] if side else t['fits'], size=16, bold=True)
    return s


def away(t, num):
    s = Sheet(700, 250)
    at = {1: (60, 80), 2: (130, 80), 3: (200, 80), 4: (60, 190), 5: (130, 190), 6: (200, 190)}
    for k, (gone, left, dx, name, most) in enumerate((((1, 4), (1, 2, 3, 4, 5, 6), 0, 'six', 5), ((2, 5), (2, 3, 5, 6), 190, 'four', 3), ((3, 6), (3, 6), 320, 'two', 1))):
        ropes = [r for r in NINE if r[0] in left and r[1] in left]
        for a, b in ropes:
            hit = a in gone or b in gone
            s.line(at[a][0] + dx, at[a][1], at[b][0] + dx, at[b][1], ORANGE if hit else ROPE, 3.5 if hit else 2)
        assert sum(a in gone or b in gone for a, b in ropes) == most
        for n in left:
            s.dot(at[n][0] + dx, at[n][1], ORANGE if n in gone else INK, 13, n)
        mid = sum(at[n][0] for n in left) / len(left) + dx
        s.text(mid, 36, t[name], size=16, bold=True)
        s.text(mid, 236, t['away'].format(most), ORANGE, size=16, bold=True)
        if k < 2:
            s.arrow(mid + (94 if k == 0 else 62), 135, mid + (134 if k == 0 else 110), 135, GREY, 3)
    s.text(620, 142, '5 + 3 + 1 = 9', size=18, bold=True)
    return s


def rows(x, y, dx=84, dy=120):
    return {n: (x + ((n - 1) % 3) * dx, y + (n > 3) * dy) for n in range(1, 7)}


def tenth(t, num):
    s = Sheet(700, 250)
    at = rows(36, 86)
    s.line(*at[1], *at[2], ORANGE, 6)
    net(s, at, NINE)
    s.text(120, 32, t['ten'], size=16, bold=True)
    for k, tri in enumerate(triangles(NINE + [TENTH])):
        at = rows(284 + 145 * k, 86, 52)
        s.poly([at[n] for n in tri], ORANGE, None, 0, .35)
        for a, b in NINE:
            s.line(*at[a], *at[b], '#e3d5c3', 1.5)
        for a, b in (tri[:2], tri[1:], tri[::2]):
            s.line(*at[a], *at[b], ORANGE if (a, b) == TENTH else ROPE, 4)
        for n, p in at.items():
            s.dot(*p, INK if n in tri else GREY, 12, n)
    s.text(481, 32, t['apart'], size=16, bold=True)
    return s


def silent(t, num):
    s = Sheet(700, 290)
    net(s, rows(90, 100), NINE)
    s.text(174, 32, t['none'], size=16, bold=True)
    at = {n: (525 + r * sin(radians(a)), 190 - r * cos(radians(a))) for n, r, a in
          ((1, 130, 0), (2, 130, 120), (3, 130, 240), (4, 46, 0), (5, 46, 120), (6, 46, 240))}
    for tri, o in zip(triangles(PRISM), (.14, .4), strict=False):
        s.poly([at[n] for n in tri], ORANGE, None, 0, o)
    net(s, at, PRISM)
    s.text(525, 32, t['pair'], size=16, bold=True)
    assert all(hypot(at[a][0] - at[b][0], at[a][1] - at[b][1]) > 40 for a, b in PRISM)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, f in enumerate((ring, full, ends, away, tenth, silent, road)):
        f(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
