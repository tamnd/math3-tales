"""The six pictures of the workshop of F1 4: the empty hall, four rings, the cube, the walk, the four lists, the road of the chapter."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit import cat, person  # noqa: E402
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both  # noqa: E402
from sums import FOUR, OVAL, ROUND, WALK, crossings, inside, places  # noqa: E402
from things import GREEN, RED, block, card, carton, quonna, signs, thing  # noqa: E402

HATS = {1: 'top', 2: 'straw', 3: 'night'}
COLOUR = {1: '#4a4a55', 2: '#d9a41c', 3: '#6fa8dc'}
TEXT = {
    'en': dict(
        contract='contract', round='round: 14 places', long='long: 16 places', names=['top hat', 'straw hat', 'nightcap'], back='and back to the beginning', new='New',
        road=[('4.1 A box', 'is it in or not?'), ('4.2 A part', 'A ⊆ B, A = B'), ('4.3 and 4.4 Together', '∪, ∩, ∖ and their laws'), ('4.5 Many boxes', 'at least one, each one'), ('4.6 All parts, all pairs', '𝒫(A), A × B'), ('4.7 The rule', 'only from a box that is there')],
        titles=['An empty hall: Quonna on her contract, Alice and Oliver, three hats on a step, string, two cups and the cat',
                'On the left four round rings with numbers, on the right four long rings',
                'A cube. At its corners are the eight parts of {1, 2, 3}',
                'Eight boxes one after the other. From each to the next one hat changes',
                'A table with four rows and four columns, and below it the new row with dots at A and D',
                'Six blocks, from 4.1 at the bottom up to 4.6, with 4.7 at the side']),
    'vi': dict(
        contract='hợp đồng', round='vòng tròn: 14 chỗ', long='vòng dài: 16 chỗ', names=['mũ chóp cao', 'mũ rơm', 'mũ ngủ'], back='rồi trở về chỗ bắt đầu', new='Mới',
        road=[('4.1 Một hộp', 'có trong hộp hay không?'), ('4.2 Tập con', 'A ⊆ B, A = B'), ('4.3 và 4.4 Gộp và so hai hộp', '∪, ∩, ∖ và các luật'), ('4.5 Nhiều hộp', 'ít nhất một, mọi'), ('4.6 Mọi tập con, mọi cặp', '𝒫(A), A × B'), ('4.7 Quy tắc', 'chỉ lấy từ hộp đã có')],
        titles=['Sảnh trống: bà Quonna trên cuộn hợp đồng, Alice và Oliver, ba chiếc mũ trên bậc thang, dây, hai chiếc tách và con mèo',
                'Bên trái là bốn vòng tròn có đánh số, bên phải là bốn vòng dài',
                'Một hình lập phương. Ở các đỉnh là tám tập con của {1, 2, 3}',
                'Tám chiếc hộp nối tiếp nhau. Từ hộp này sang hộp sau chỉ một chiếc mũ thay đổi',
                'Cái bảng bốn hàng bốn cột, bên dưới là hàng mới có chấm ở A và D',
                'Sáu khối, từ 4.1 ở dưới cùng lên đến 4.6, còn 4.7 ở bên cạnh']),
}


def name(b):
    return '{' + ', '.join(map(str, b)) + '}' if b else '∅'


def draw(lang, t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 246, '#f3ead9')
    s.rect(0, 246, 700, 54, '#d8c3a0')
    for x in (30, 520):
        s.rect(x, 34, 90, 110, '#dcebf3', '#8a6a3b', 4)
        s.line(x + 45, 34, x + 45, 144, '#8a6a3b', 3)
    for i in range(3):
        s.rect((656, 612, 416)[i], (178, 212, 246)[i], 300, 34 * (3 - i), '#c9a878', '#8a6a3b', 2)
    for i, a in enumerate(HATS.values()):
        thing(s, a, 450 + 62 * i, 249, 1.05)
    s.rect(110, 226, 120, 34, '#fffdf5', INK, 2, r=16)
    s.text(170, 254, t['contract'], size=15)
    s.add(quonna(170, 236, 1.05), person('alice', 276, 276, 1.1), person('oliver', 344, 276, 1.1, look=-1), cat(56, 284, .8))
    thing(s, 'string', 226, 290, .8)
    thing(s, 'cup', 388, 292, .75)
    thing(s, 'cup', 310, 294, .75)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 340)
    colours = (BLUE, RED, GREEN, ORANGE)
    for rings, x0, y0, k, words in ((ROUND, 170, 158, 1, t['round']), (OVAL, 520, 158, 1.08, t['long'])):
        for (x, y, rx, ry, turn), colour in zip(rings, colours, strict=True):
            s.ring(x0 + k * x, y0 + k * y, k * rx, k * ry, colour, 4, '', turn)
        for other in rings[:3] if rings is ROUND else rings[2:3]:
            for x, y in crossings(rings[3], other):
                s.dot(x0 + k * x, y0 + k * y, INK, 6.5)
                s.dot(x0 + k * x, y0 + k * y, '#fff', 4.5)
        # one bean in the middle of the largest free disc of each place
        for key in places(rings, 6):
            x, y = spot(rings, key)
            s.dot(x0 + k * x, y0 + k * y, '#7a4a2b', 5)
        s.text(x0, 330, words, bold=True, size=18)
    for i, (x, y) in enumerate(((52, 48), (288, 48), (298, 292), (42, 292))):
        s.text(x, y, str(i + 1), colours[i], bold=True, size=20)
    for i, (x, y) in enumerate(((356, 82), (684, 82), (444, 46), (596, 46))):
        s.text(x, y, str(i + 1), colours[i], bold=True, size=20)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 380)

    def corner(b):
        return 170 + 240 * (1 in b) + 125 * (2 in b), 330 - 190 * (3 in b) - 85 * (2 in b)
    for b in WALK:
        for i in HATS:
            if i not in b:
                s.line(*corner(b), *corner({*b, i}), COLOUR[i], 4)
    for b in WALK:
        x, y = corner(b)
        s.rect(x - 42, y - 20, 84, 40, '#fbe3c4' if not b else '#fff', INK, 2, r=7)
        s.text(x, y + 7, name(b), bold=True, size=19)
    for i in HATS:
        s.line(20, 20 + 28 * i, 50, 20 + 28 * i, COLOUR[i], 5)
        s.text(58, 25 + 28 * i, f'{i}: {t["names"][i - 1]}', at='start', size=15)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 300)
    where = [(12 + 176 * i, 44) for i in range(4)] + [(12 + 176 * (3 - i), 186) for i in range(4)]
    for i, (b, (x, y)) in enumerate(zip(WALK, where, strict=True)):
        carton(s, x + 6, y, 136, 58, flaps=False)
        for j, a in enumerate(b):
            card(s, HATS[a], x + 74 + (j - (len(b) - 1) / 2) * 44, y + 52, .8)
        s.text(x + 74, y + 78, name(b), size=16, bold=True)
        if i < 7:
            x2, y2 = where[i + 1]
            if y2 != y:
                s.arrow(x + 74, y + 86, x + 74, y2 - 6, RED, 2.5)
            elif x2 > x:
                s.arrow(x + 146, y + 30, x2 + 2, y + 30, RED, 2.5)
            else:
                s.arrow(x + 2, y + 30, x2 + 146, y + 30, RED, 2.5)
    s.arrow(86, 180, 86, 134, RED, 2.5, dash='6 5')
    s.text(98, 164, t['back'], RED, at='start', size=15)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 320)
    x0, y0, w, h = 190, 36, 90, 46
    for i, (a, row) in enumerate(FOUR.items()):
        s.text(x0 + w * (i + .5), 26, a, bold=True, size=18)
        s.text(x0 - 16, y0 + h * (i + .5) + 6, a, at='end', bold=True, size=18)
        for j, b in enumerate(FOUR):
            s.rect(x0 + w * j, y0 + h * i, w, h, '#fbe3c4' if i == j else '#fff', GREY, 1.4)
            if b in row:
                s.dot(x0 + w * (j + .5), y0 + h * (i + .5), ORANGE if i == j else BLUE, 9)
    s.text(x0 - 16, 286, t['new'], RED, at='end', bold=True, size=18)
    for j, b in enumerate(FOUR):
        s.rect(x0 + w * j, 258, w, h, '#fbe3c4', RED, 2.2)
        if b not in FOUR[b]:
            s.dot(x0 + w * (j + .5), 281, RED, 9)
    s.arrow(x0 + 2 * w, 226, x0 + 2 * w, 252, RED, 2.5)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 390)
    q = t['road']
    block(s, 30, 318, 300, *q[0], fill='#dbe8f5')
    block(s, 30, 218, 300, *q[1])
    block(s, 30, 118, 300, *q[2])
    block(s, 30, 18, 300, *q[3], fill='#fdf6e3')
    block(s, 390, 118, 290, *q[4], fill='#fdf6e3')
    block(s, 390, 268, 290, *q[5], fill='#dbe8f5')
    for x1, y1, x2, y2 in ((180, 314, 180, 282), (180, 214, 180, 182), (180, 114, 180, 82), (334, 236, 430, 182), (334, 340, 386, 312)):
        s.arrow(x1, y1, x2, y2, INK, 2)
    signs(s)
    s.save('06', lang, t['titles'][5])


def spot(rings, key):
    """A point of the place that is far from its border. The place outside has its bean at a free corner."""
    if not any(key):
        return -150, 150
    pts = [(x, y) for x in range(-190, 191, 4) for y in range(-190, 191, 4) if tuple(inside(r, x, y) for r in rings) == key]
    free = set(pts)

    def room(p):
        d = 4
        while all((p[0] + a, p[1] + b) in free for a in range(-d, d + 1, 4) for b in range(-d, d + 1, 4)):
            d += 4
        return d
    return max(pts, key=room)


if __name__ == '__main__':
    both(draw, TEXT)
