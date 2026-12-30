"""The six pictures of the workshop of G1 5: the kitchen, ten strips, two ways to keep four, the last rug, the cup and the postman."""
from math import atan, cos, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BEST, CUP, LONG, STRIPS, TRAP

RED, GREEN, WOOD = '#c8372d', '#398d76', '#c9a573'
TEXT = {
    'en': dict(
        tin='BISCUITS', jam='JAM', oliver='Oliver keeps A, D, G, I', bernard='Bernard keeps A, D, F, I', point='13 is bare', none='nothing is bare', big='five times larger', bare='the point 1/10 is bare',
        zero='the rug over 0', nine='rug number 9', one='the rug over 1', top='top: the knot', foot='foot', rim='marks on the rim', red='red house', yellow='yellow house', district='districts',
        titles=['A kitchen with a long table. A string and strips of paper lie on it. Oliver looks at the tin, Bernard stands beside it, and Alice lays the strips. A jar of jam stands beside the cups on the shelf',
                'Ten strips, A to J, over a string from 0 to 24. Their edges are dashed',
                'Two strings with four strips each. Above, the point 13 is bare. Below, nothing is bare',
                'The string from 0 to 1 with three rugs, and its beginning five times larger. The rug over 0 ends at 1/10, where rug number 9 begins',
                'A circle stands on a line. Rulers go from its top to dots at 8, 16 and 24 centimetres on the right and cross the rim',
                'A postman with two letters before a red house and a yellow house. Three dashed frames surround both houses together']),
    'vi': dict(
        tin='BÁNH QUY', jam='MỨT', oliver='Oliver giữ A, D, G, I', bernard='Ông Bernard giữ A, D, F, I', point='hở điểm 13', none='không hở chỗ nào', big='phóng to 5 lần', bare='hở điểm 1/10',
        zero='tấm ở điểm 0', nine='tấm số 9', one='tấm ở điểm 1', top='đỉnh: nút thắt', foot='chân', rim='các vạch trên vành', red='nhà đỏ', yellow='nhà vàng', district='các khu',
        titles=['Gian bếp có chiếc bàn dài. Trên bàn là sợi dây và những dải giấy. Oliver nhìn hộp bánh, ông Bernard đứng cạnh, Alice đang trải giấy. Lọ mứt đứng cạnh những cái cốc trên giá',
                'Mười dải giấy từ A đến J trên sợi dây từ 0 đến 24. Mép dải kẻ nét đứt',
                'Hai sợi dây, mỗi sợi có bốn dải giấy. Ở trên hở điểm 13. Ở dưới không hở chỗ nào',
                'Sợi dây từ 0 đến 1 với ba tấm thảm, và đoạn đầu phóng to 5 lần. Tấm ở điểm 0 dừng ở 1/10, đúng chỗ tấm số 9 bắt đầu',
                'Đường tròn đứng trên đường thẳng. Các đường kẻ từ đỉnh tới những chấm 8, 16 và 24 xen-ti-mét ở bên phải cắt vành tròn',
                'Bác đưa thư cầm hai lá thư trước nhà đỏ và nhà vàng. Ba khung nét đứt đều bao cả hai nhà']),
}


def lay(s, a, b, y, colour=BLUE, h=22, opacity=.22, name=''):
    s.rect(a, y - h, b - a, h, colour, opacity=opacity)
    s.line(a, y - h, b, y - h, colour, 1.5)
    s.line(a, y, b, y, colour, 1.5)
    for x in (a, b):
        s.line(x, y - h, x, y, INK, 2, '4 4')
    if name:
        s.text((a + b) / 2, y - h / 2 + 5, name, size=15, bold=True)


def kitchen(t, num):
    s = Sheet(700, 330)
    s.rect(10, 10, 680, 280, SAND)
    s.line(10, 290, 690, 290, INK, 2)
    s.line(230, 76, 536, 76, WOOD, 8)
    s.rect(488, 32, 40, 40, '#b8324a', INK, 1.5, 5)
    s.rect(485, 25, 46, 10, '#f2e3c4', INK, 1.5, 3)
    s.rect(491, 44, 34, 18, '#fff', r=2)
    s.text(508, 57, t['jam'], size=12, bold=True)
    for i, c in enumerate(('#8fb3d9', '#e3a45c', '#8db28f', '#d58b94', '#8fb3d9')):
        x = 252 + 46 * i
        s.path(f'M{x} 46H{x + 24}V62Q{x + 24} 72 {x + 14} 72H{x + 10}Q{x} 72 {x} 62Z', c, INK, 1.5)
        s.path(f'M{x + 24} 51q10 0 9 8q-1 6 -9 6', 'none', INK, 1.5)
    s.add(kit.person('alice', 150, 276, 1.12, 1, 24), kit.person('oliver', 306, 276, 1.05, 1, 12), kit.person('bernard', 606, 276, 1.12, -1, 30))
    s.rect(180, 196, 380, 14, WOOD, INK, 1.5)
    for x in (196, 530):
        s.rect(x, 210, 14, 80, WOOD, INK, 1.5)
    s.line(214, 192, 470, 192, INK, 4)
    for x, w, c in ((206, 70, BLUE), (262, 88, GREEN), (338, 60, ORANGE), (386, 92, BLUE)):
        s.rect(x, 184, w, 7, c, INK, 1, opacity=.55)
    s.rect(486, 146, 66, 50, '#d58b94', INK, 2, 5)
    s.rect(482, 138, 74, 12, '#b9616d', INK, 2, 4)
    s.text(519, 178, t['tin'], size=10 if len(t['tin']) > 7 else 11, bold=True)
    s.add(kit.suitcase(16, 226, .2, .24))
    return s


def ten(t, num):
    s = Sheet(700, 350)
    def at(v):
        return 74 + 23 * v
    for i, (name, (a, b)) in enumerate(STRIPS.items()):
        lay(s, at(a), at(b), 46 + 25 * i, BLUE, 20, .25, name)
    y = 302
    for v in range(LONG + 1):
        s.line(at(v), y - (9 if v % 4 == 0 else 5), at(v), y + (9 if v % 4 == 0 else 5), INK, 1.5)
        if v % 4 == 0:
            s.text(at(v), y + 30, str(v), size=15)
    s.line(at(0), y, at(LONG), y, INK, 5)
    for v in (0, LONG):
        s.dot(at(v), y, INK, 7)
        s.line(at(v), 20, at(v), y - 10, GREY, 1, '2 5')
    return s


def four(t, num):
    s = Sheet(700, 330)
    def at(v):
        return 74 + 23 * v
    for y, names, title, note in ((130, TRAP, t['oliver'], t['point']), (290, BEST, t['bernard'], t['none'])):
        s.text(20, y - 98, title, at='start', bold=True)
        s.text(680, y - 98, note, RED if names == TRAP else GREEN, at='end', bold=True)
        for i, name in enumerate(names):
            a, b = STRIPS[name]
            lay(s, at(a), at(b), y - 14 - 30 * (i % 2), GREEN if name in 'FG' else BLUE, 24, .25, name)
        s.line(at(0), y, at(LONG), y, INK, 5)
        for v in (0, LONG):
            s.dot(at(v), y, INK, 7)
        for v in (0, 7, 13, 19, 24):
            s.text(at(v), y + 28, str(v), size=15)
            if v % 24:
                s.line(at(v), y - 6, at(v), y + 6, INK, 2)
        if names == TRAP:
            s.dot(at(13), y, RED, 8)
            s.line(at(13), y - 80, at(13), y - 10, RED, 1.5, '3 4')
    return s


def last(t, num):
    s = Sheet(700, 340)
    x0, w = 60, 580
    s.poly([(x0, 124), (x0 + w / 5, 124), (x0 + w, 262), (x0, 262)], BLUE, opacity=.08)
    for y, k in ((110, 1), (276, 5)):
        def at(v, k=k):
            return x0 + w * v * k
        a, right = at(.1), min(at(1), x0 + w)
        lay(s, a, right + (0 if k == 1 else 24), y - 12, BLUE, 26, .25, t['nine'])
        if k == 5:
            s.rect(right, y - 40, 30, 32, '#fff')
        lay(s, x0 - 26, a, y - 12, ORANGE, 26, .4)
        if k == 1:
            lay(s, at(.9), right + 26, y - 42, ORANGE, 22, .4)
        s.line(x0, y, right, y, INK, 5)
        s.dot(x0, y, INK, 7)
        if k == 1:
            s.dot(right, y, INK, 7)
        s.dot(a, y, RED, 8)
        for v, name in ((0, '0'), (.1, '1/10'), (.2, '2/10'), (1, '1')):
            if at(v) <= x0 + w and not (k == 1 and v == .2):
                s.text(at(v), y + 26 if k == 5 else y + 25, name, RED if v == .1 else INK, size=15, bold=v == .1)
    s.text(x0 - 26, 58, t['zero'], at='start', size=15)
    s.text(x0 + w + 26, 36, t['one'], at='end', size=15)
    s.text(x0 + w * .25, 276 - 20, t['zero'], size=15, bold=True)
    s.text(x0 + w * .5, 326, t['bare'], RED, bold=True)
    s.text(x0 + w, 196, t['big'], GREY, at='end', size=15)
    return s


def cup(t, num):
    s = Sheet(700, 290)
    u, cx, y = 22, 112, 240
    r = CUP * u
    s.add(f'<circle cx="{cx}" cy="{y - r:.1f}" r="{r}" fill="{BLUE}" fill-opacity=".08" stroke="{BLUE}" stroke-width="5"/>')
    s.arrow(cx, y, 694, y, INK, 3)
    s.arrow(cx, y, 6, y, INK, 3)
    top = y - 2 * r
    for x in (8, 16, 24):
        far = 2 * atan(x / (2 * CUP))
        s.line(cx, top, cx + u * x, y, ORANGE, 1.8)
        s.dot(cx + r * sin(far), y - r + r * cos(far), BLUE, 7)
        s.dot(cx + u * x, y, INK, 5.5)
        s.text(cx + u * x, y + 28, f'{x} cm', size=15)
    s.dot(cx, y, INK, 6)
    s.text(cx, y + 28, t['foot'] + ' 0', size=15)
    s.dot(cx, top, ORANGE, 11)
    s.add(f'<circle cx="{cx}" cy="{top:.1f}" r="11" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    s.text(cx - 8, top - 22, t['top'], bold=True)
    s.text(cx + 210, top - 6, t['rim'], BLUE, at='start', bold=True)
    s.arrow(cx + 204, top - 8, cx + 82, top + 30, BLUE, 1.8)
    return s


def house(s, x, y, colour, door):
    s.rect(x - 55, y - 92, 110, 92, colour, INK, 2)
    s.poly([(x - 68, y - 90), (x, y - 142), (x + 68, y - 90)], '#7a4a2b', INK)
    s.rect(x - 14, y - 48, 28, 48, door, INK, 2)
    s.dot(x + 8, y - 24, INK, 2.5)
    for k in (-1, 1):
        s.rect(x + 34 * k - 11, y - 74, 22, 22, '#fff', INK, 1.5)


def postman(t, num):
    s = Sheet(700, 360)
    s.line(10, 280, 690, 280, INK, 2)
    house(s, 380, 280, '#c96a5e', '#8c3a31')
    house(s, 540, 280, '#ecc94b', '#a87f14')
    s.text(380, 308, t['red'], bold=True)
    s.text(540, 308, t['yellow'], bold=True)
    for d in (0, 14, 28):
        s.add(f'<rect x="{296 - d}" y="{118 - d}" width="{328 + 2 * d}" height="{202 + 2 * d}" rx="34" fill="none" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="7 6"/>')
    s.text(460, 76, t['district'], BLUE, size=15, bold=True)
    s.add(kit.person(('officer', dict(coat='#2f5f9e')), 130, 280, 1.2, 1, -18))
    for x, y, c in ((176, 158, '#c96a5e'), (196, 192, '#ecc94b')):
        s.rect(x, y, 44, 28, '#fff', INK, 1.8, 2)
        s.path(f'M{x} {y}l22 15l22 -15', 'none', INK, 1.5)
        s.dot(x + 36, y + 21, c, 4)
    return s


def draw(lang, t, num):
    for i, (picture, title) in enumerate(zip((kitchen, ten, four, last, cup, postman), t['titles'], strict=True), 1):
        picture(t, num).save(f'{i:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
