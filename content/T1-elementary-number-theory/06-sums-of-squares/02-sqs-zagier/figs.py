"""The eight pictures of T1 6.2: windmills, gloves, two dances and two walks."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import outline, shape, walk

GREEN = '#398d76'
TEXT = {
    'en': dict(
        middle='middle', along='y = 4 along the middle', out='z = 2 out', side='x = 3', total='9 + 4 · 8 = 41', mill='(3, 1, 1): 13 tiles', push='push', nine='9', four='4',
        pairs='four pairs', lonely='one alone', partners='partners', alone='alone', same='same outline', mirror='mirror image', one='1 + 4 · 3 = 13', two='9 + 4 · 1 = 13',
        start='start', end='end', first='first dance', second='second dance', cross='cross', square='square sails',
        road=[('Windmill', 'middle and four sails'), ('Square sails', 'two square floors'), ('Pairs', 'even or odd'),
              ('Second dance', 'one cross alone: odd'), ('First dance', 'odd: somebody is alone'), ('The walk', 'finds the two floors')],
        titles=['A windmill with a middle of three by three and four sails of four by two tiles, with the three measures',
                'A windmill with a middle of nine tiles and four single tiles, and beside it a floor of nine and a floor of four',
                'Nine gloves: four pairs and one glove that is alone',
                'Two windmills whose sails turn into each other, and one windmill with square sails that does not change',
                'The same outline twice: once with a middle of one tile and long sails, once with a middle of nine tiles and short sails, with a cat in each middle. Below, another outline twice: with a middle of nine tiles, and as a mirror image with a middle of one tile',
                'Five windmills with 17 tiles in a row, joined in turn by the first and the second dance, from the cross to the mill with square sails',
                'Four windmills with 21 tiles in a row, from one cross to another cross',
                'Six steps: windmill, square sails, pairs, second dance, first dance, the walk']),
    'vi': dict(
        middle='sàn giữa', along='y = 4 nằm dọc sàn giữa', out='z = 2 vươn ra', side='x = 3', total='9 + 4 · 8 = 41', mill='(3, 1, 1): 13 viên', push='đẩy lại', nine='9', four='4',
        pairs='bốn đôi', lonely='một chiếc lẻ', partners='nhảy với nhau', alone='đứng một mình', same='cùng đường viền', mirror='ảnh trong gương', one='1 + 4 · 3 = 13', two='9 + 4 · 1 = 13',
        start='bắt đầu', end='kết thúc', first='điệu thứ nhất', second='điệu thứ hai', cross='chữ thập', square='cánh vuông',
        road=[('Cối xay gió', 'sàn giữa và bốn cánh'), ('Cánh vuông', 'hai sàn vuông'), ('Ghép đôi', 'chẵn hay lẻ'),
              ('Điệu thứ hai', 'chỉ một chữ thập: số cối lẻ'), ('Điệu thứ nhất', 'lẻ: có chiếc đứng một mình'), ('Chuyến đi', 'tìm ra hai sàn')],
        titles=['Một chiếc cối có sàn giữa ba nhân ba và bốn cánh bốn nhân hai viên, kèm ba số đo',
                'Một chiếc cối có sàn giữa chín viên và bốn viên lẻ, bên cạnh là một sàn chín viên và một sàn bốn viên',
                'Chín chiếc găng tay: bốn đôi và một chiếc lẻ',
                'Hai chiếc cối xoay cánh thì biến thành nhau, và một chiếc cối cánh vuông không thay đổi',
                'Cùng một đường viền vẽ hai lần: một lần sàn giữa một viên và cánh dài, một lần sàn giữa chín viên và cánh ngắn, giữa mỗi sàn có một con mèo. Bên dưới, một đường viền khác vẽ hai lần: sàn giữa chín viên, và ảnh trong gương với sàn giữa một viên',
                'Năm chiếc cối có 17 viên xếp hàng, nối nhau lần lượt bằng điệu thứ nhất và điệu thứ hai, từ hình chữ thập đến chiếc cối cánh vuông',
                'Bốn chiếc cối có 21 viên xếp hàng, từ một hình chữ thập đến một hình chữ thập khác',
                'Sáu bước: cối xay gió, cánh vuông, ghép đôi, điệu thứ hai, điệu thứ nhất, chuyến đi']),
}


def mill(s, cx, cy, k, m, mirror=False, edge=2):
    """The mill m with its centre at (cx, cy) and tiles of width k. The middle is blue, two sails are orange and two are green."""
    x, y, z = m
    sign = -1 if mirror else 1
    def place(a, b): return cx + sign * a * k, cy - b * k
    def block(a, b, w, h, colour, opacity):
        for i in range(round(w)):
            for j in range(round(h)):
                p, q = place(a + i, b + j), place(a + i + 1, b + j + 1)
                s.rect(min(p[0], q[0]) + .7, min(p[1], q[1]) + .7, k - 1.4, k - 1.4, colour, colour, .8, 1, opacity)
        p, q = place(a, b), place(a + w, b + h)
        s.rect(min(p[0], q[0]), min(p[1], q[1]), w * k, h * k, 'none', INK, edge)
    c = x / 2
    block(-c, -c, x, x, BLUE, .5)
    block(-c, c, y, z, ORANGE, .3)
    block(c, c - y, z, y, GREEN, .3)
    block(c - y, -c - z, y, z, ORANGE, .3)
    block(-c - z, -c, z, y, GREEN, .3)


def turned(m, last, was):
    """Is m drawn as a mirror image, so that it has the outline of the drawing before it?"""
    return shape(m, was) != shape(last, was)


def named(t, num):
    s, k = Sheet(700, 300), 34
    cx, cy = 290, 150
    mill(s, cx, cy, k, (3, 4, 2))
    c = 1.5 * k
    s.rect(cx - 42, cy - 22, 84, 50, '#fff', r=8, opacity=.9)
    s.text(cx, cy - 2, t['middle'])
    s.text(cx, cy + 20, t['side'], bold=True)
    s.size(cx - c, cy - c - 2 * k - 12, cx - c + 4 * k, cy - c - 2 * k - 12)
    s.text(cx - c + 4 * k + 28, cy - c - 2 * k - 7, t['along'], at='start')
    s.size(cx - c + 4 * k + 14, cy - c - 2 * k, cx - c + 4 * k + 14, cy - c - 2)
    s.text(cx - c + 4 * k + 28, cy - c - k + 8, t['out'], at='start')
    s.text(480, 190, t['total'], at='start', size=18, bold=True)
    return s


def floors_from_mill(t, num):
    s, k = Sheet(700, 230), 34
    mill(s, 140, 105, k, (3, 1, 1))
    s.text(140, 218, t['mill'])
    s.arrow(262, 105, 352, 105)
    s.text(307, 90, t['push'])
    for x0, n, colours, words in ((400, 3, [BLUE], t['nine']), (560, 2, [ORANGE, GREEN], t['four'])):
        y0 = 156 - n * k
        for i in range(n):
            for j in range(n):
                c = colours[(i + j) % len(colours)]
                s.rect(x0 + i * k + .7, y0 + j * k + .7, k - 1.4, k - 1.4, c, c, .8, 1, .5 if n == 3 else .3)
        s.rect(x0, y0, n * k, n * k, 'none', INK, 2)
        s.text(x0 + n * k / 2, 184, words, size=18, bold=True)
    return s


def glove(s, x, y, flip, colour):
    s.path('M-13 26V2c0-16 6-24 13-24s13 8 13 24v24zM12 8c9-8 16-2 9 6l-9 9z', colour, INK, 1.8, .45, extra=f'transform="translate({x} {y}) scale({flip} 1)"')
    s.line(x - 13, y + 17, x + 13, y + 17, INK, 1.5)


def nine_gloves(t, num):
    s = Sheet(700, 150)
    for i in range(4):
        x = 60 + i * 124
        glove(s, x, 52, -1, BLUE)
        glove(s, x + 48, 52, 1, BLUE)
        s.path(f'M{x} 88q24 16 48 0', stroke=GREY, width=2)
    glove(s, 620, 52, 1, ORANGE)
    s.text(270, 132, t['pairs'])
    s.text(620, 132, t['lonely'])
    return s


def first_dance(t, num):
    s, k = Sheet(700, 250), 23
    for x, m in ((110, (3, 1, 2)), (330, (3, 2, 1)), (580, (1, 2, 2))):
        mill(s, x, 100, k, m)
        s.text(x, 204, '({}, {}, {})'.format(*m), bold=True)
    s.arrow(198, 100, 256, 100)
    s.arrow(256, 116, 198, 116)
    s.text(227, 238, t['partners'])
    s.text(580, 238, t['alone'])
    return s


def second_dance(t, num):
    s, k = Sheet(700, 478), 32
    assert shape((1, 2, 2), True) == shape((3, 2, 1), False) != shape((1, 2, 2), False)
    for x, y, m, mirror, words in ((150, 92, (1, 3, 1), False, t['one']), (550, 92, (3, 1, 1), False, t['two']),
                                   (150, 332, (3, 2, 1), False, '9 + 4 · 2 = 17'), (550, 332, (1, 2, 2), True, '1 + 4 · 4 = 17')):
        mill(s, x, y, k, m, mirror=mirror)
        s.text(x, y + 108, '({}, {}, {})'.format(*m), bold=True)
        s.text(x, y + 131, words)
    s.add(kit.cat(150, 102, .34), kit.cat(550, 126, .85))
    for y in (92, 332):
        s.arrow(285, y, 415, y)
        s.arrow(415, y + 17, 285, y + 17)
        s.text(350, y - 15, t['same'])
    s.text(350, 372, t['mirror'], ORANGE, bold=True)
    return s


def chain(t, p, ks, h, ends):
    way = walk(p)
    s, step, was = Sheet(700, h), 700 / len(way), False
    for i, m in enumerate(way):
        x = step * (i + .5)
        if i and i % 2 == 0:
            was = turned(m, way[i - 1], was)
            assert outline(way[i - 1]) == m
        elif i:
            was = False
        mill(s, x, h / 2 + 2, ks, m, mirror=was, edge=1.6)
        s.text(x, h - 38, '({}, {}, {})'.format(*m), bold=True)
        if i:
            word = t['first'] if i % 2 else t['second']
            low = i % 2 == 0
            y = 48 if low else 22
            s.text(step * i, y - 8 if low else y - 4, word, size=14)
            s.arrow(step * i - 26, y + 4, step * i + 26, y + 4, ORANGE if i % 2 else BLUE, 2.5)
    s.text(step / 2, h - 14, f"{t['start']}: {t['cross']}", size=15)
    s.text(684, h - 14, f"{t['end']}: {ends}", at='end', size=15)
    return s


def walk17(t, num):
    return chain(t, 17, 13, 268, t['square'])


def walk21(t, num):
    return chain(t, 21, 14, 292, t['cross'])


def map_of_steps(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (named, floors_from_mill, nine_gloves, first_dance, second_dance, walk17, walk21, map_of_steps)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
