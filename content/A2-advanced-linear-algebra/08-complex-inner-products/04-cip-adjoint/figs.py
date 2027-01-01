"""The pictures of A2 8.4: the machine on both sides, the gauge made of w and T, the reversed order, image and kernel, and Number Eight's stair."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EIGHT, REAL, T, V, W, act, dot, real, star, turned

TEXT = {
    'en': dict(
        right='the machine on the right', left='the partner on the left', shows='the ruler shows', t1='Two ways to the same number', bring='you bring v', one='w, the ruler and T', two='T*w and the ruler', t2='Two gauges that always show the same number',
        ruler='ruler', first='first S changes sides', then='then T changes sides', t3='The order of two machines is reversed when they change sides', image='all that comes out of T', kernel='what T* sends to 0', t4='The image of a real machine and the kernel of its partner',
        now='before', beat='one beat later', eight='Number Eight', partner='its partner', dial='dial', t5='The stair of Number Eight and the stair of its partner',
        road=[('A place for soup', 'the machine must move'), ('Three tries', 'turned and mirrored'), ('A gauge again', 'why there is a partner'), ('Two in a row', 'the order is reversed'), ('What never comes out', 'the kernel of T*'), ('Number Eight', 'the stair runs back')], t6='The steps of the tale'),
    'vi': dict(
        right='máy ở bên phải', left='máy bạn ở bên trái', shows='cây thước chỉ', t1='Hai con đường đến cùng một số', bring='mang v tới', one='w, cây thước và T', two='T*w và cây thước', t2='Hai chiếc đồng hồ đo luôn chỉ cùng một số',
        ruler='cây thước', first='S đổi bên trước', then='rồi đến lượt T đổi bên', t3='Thứ tự của hai cỗ máy bị đảo ngược khi đổi bên', image='mọi thứ đi ra từ T', kernel='những gì T* đưa về 0', t4='Ảnh của một cỗ máy thực và hạt nhân của máy bạn',
        now='lúc đầu', beat='sau một nhịp', eight='Số Tám', partner='máy bạn', dial='mặt', t5='Cầu thang của Số Tám và cầu thang của máy bạn',
        road=[('Chỗ ngồi ăn súp', 'máy phải dời đi'), ('Ba cách thử', 'lật rồi soi gương'), ('Lại là đồng hồ đo', 'vì sao có máy bạn'), ('Hai máy nối nhau', 'thứ tự đảo ngược'), ('Không bao giờ đi ra', 'hạt nhân của T*'), ('Số Tám', 'cầu thang chạy ngược')], t6='Các bước của câu chuyện'),
}


def dial(s, x, y, r, z, unit, colour=ORANGE):
    """A round dial with one hand. The hand is the complex number z, and unit is the length of 1 on the sheet."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.line(x - r, y, x + r, y, PALE, 1.5)
    s.line(x, y - r, x, y + r, PALE, 1.5)
    s.arrow(x, y, x + float(z.re) * unit, y - float(z.im) * unit, colour, 4, head=12)
    s.dot(x, y, INK, 3.5)


def box(s, x, y, hands, r=40, unit=28, colour=ORANGE):
    """The flat box with its dials. (x, y) is the left upper corner. It returns the width."""
    wide = len(hands) * (2 * r + 14) + 14
    s.rect(x, y, wide, 2 * r + 28, SAND, INK, 2, r=8)
    for k, z in enumerate(hands):
        dial(s, x + 14 + r + k * (2 * r + 14), y + 14 + r, r, z, unit, colour)
    return wide


def says(z):
    """2 - 6i as words with a real minus sign."""
    re, im = z.re, z.im
    part = {1: 'i', -1: '−i'}.get(im, f'{im}i'.replace('-', '−'))
    if not im:
        return str(re).replace('-', '−')
    if not re:
        return part
    return f'{re} {"+" if im > 0 else "−"} {part.lstrip("−")}'.replace('-', '−')




def draw(lang, t, num):
    # 1: the machine on both sides
    s = Sheet(700, 324)
    for k, words in enumerate((t['right'], t['left'])):
        y = 40 + k * 162
        s.text(262, y - 16, words, bold=True)
        plate = [[says(z) for z in row] for row in (T if k == 0 else star(T))]
        colour = ORANGE if k == 0 else BLUE
        x = 16
        s.path(f'M{x + 8} {y + 4}L{x} {y + 44}L{x + 8} {y + 84}', stroke=INK, width=2.5)
        x += 16
        if k:
            s.matrix(x + 6, y + 12, plate, 38, 32, lambda i, j: (BLUE, .22))
            x += 102
        s.text(x + 81, y + 110, f'w = ({says(W[0])}, {says(W[1])})')
        x += box(s, x, y, W, 30, 22, GREY)
        s.text(x + 10, y + 52, ',', size=26, bold=True)
        x += 22
        if not k:
            s.matrix(x + 6, y + 12, plate, 38, 32, lambda i, j: (ORANGE, .28))
            x += 102
        s.text(x + 81, y + 110, 'v = (1, 1)')
        x += box(s, x, y, V, 30, 22, GREY)
        s.path(f'M{x + 8} {y + 4}L{x + 16} {y + 44}L{x + 8} {y + 84}', stroke=INK, width=2.5)
        s.text(x + 40, y + 50, '=', size=22)
        z = dot(W, act(T, V)) if k == 0 else dot(act(star(T), W), V)
        dial(s, 606, y + 44, 42, z, 12, colour)
        s.text(606, y - 16, t['shows'], bold=True)
        s.text(606, y + 110, says(z), bold=True)
    s.save('01', lang, t['t1'])

    # 2: the gauge made of w, the ruler and T
    s = Sheet(700, 250)
    s.rect(14, 40, 340, 126, '#fff', INK, 3, r=16)
    s.text(184, 26, t['one'], bold=True)
    box(s, 26, 59, W, 30, 22, GREY)
    s.text(196, 111, ',', size=26, bold=True)
    s.matrix(211, 71, [[says(z) for z in row] for row in T], 38, 32, lambda i, j: (ORANGE, .28))
    s.text(384, 110, '=', size=26, bold=True)
    s.rect(414, 40, 272, 126, '#fff', INK, 3, r=16)
    s.text(550, 26, t['two'], bold=True)
    box(s, 426, 59, act(star(T), W), 30, 9, BLUE)
    s.text(600, 111, ',', size=26, bold=True)
    s.text(107, 190, 'w = (i, 1)')
    s.text(507, 190, 'T*w = (i, 3)')
    for x in (328, 642):
        s.add(f'<rect x="{x - 20}" y="78" width="40" height="50" rx="6" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="5 5"/>')
        s.text(x, 110, 'v', size=20, italic=True)
        s.line(484, 212, x, 212, INK, 2)
        s.arrow(x, 212, x, 134, INK, 2)
    s.dot(484, 212, INK, 5)
    s.text(484, 238, t['bring'])
    s.save('02', lang, t['t2'])

    # 3: the reversed order
    s = Sheet(700, 250)
    s.rect(343, 30, 14, 204, SAND, INK, 2, r=4)
    s.text(350, 20, t['ruler'], bold=True)
    for k, (left, right, words) in enumerate(((['w'], ['S', 'T', 'v'], ''), (['w', 'S*'], ['T', 'v'], t['first']), (['w', 'S*', 'T*'], ['v'], t['then']))):
        y = 40 + k * 70
        for side, tiles in ((-1, left), (1, right)):
            for j, words2 in enumerate(tiles):
                x = 350 + side * (44 + j * 56) - 24
                if side < 0:
                    x = 350 - 20 - 48 - j * 56
                else:
                    x = 350 + 20 + j * 56
                machine = words2[0] in 'ST'
                fill, strength = ((BLUE if '*' in words2 else ORANGE), .3) if machine else ('#fff', 1)
                s.rect(x, y, 48, 44, fill, INK, 2, r=4 if machine else 22, opacity=1 if not machine else strength)
                if machine:
                    s.rect(x, y, 48, 44, 'none', INK, 2, r=4)
                s.text(x + 24, y + 28, words2, bold=machine, italic=not machine, size=18)
        if words:
            s.text(688, y + 28, words, at='end')
    s.save('03', lang, t['t3'])

    # 4: image and kernel with real numbers
    s = Sheet(700, 340)
    p = s.plane(236, 196, 44, (-4, 7), (-3, 4), numbers=False)
    for c in (-4, -2, 2, 4, 6):
        s.text(p(c, 0)[0] + (0 if c > 0 else -4), p(c, 0)[1] + (19 if c > 0 else -8), num(c), GREY, size=14)
    for c in (-2, 2):
        s.text(p(0, c)[0] + (-10 if c < 0 else 10), p(0, c)[1] + 5, num(c), GREY, size=14, at='end' if c < 0 else 'start')
    s.line(*p(-4, -2), *p(7, 3.5), BLUE, 5)
    s.line(*p(-2, 4), *p(1.5, -3), ORANGE, 5)
    for v in ((1, 0), (0, 1), (1, 1), (-1, 0)):
        out = real(REAL, v)
        assert out[0] == 2 * out[1] and real(turned(REAL), (1, -2)) == [0, 0]
        s.arrow(*p(*v), p(*out)[0], p(*out)[1], GREY, 1.8, dash='4 4', head=9)
        s.dot(*p(*v), INK, 5)
        s.dot(*p(*out), BLUE, 6)
    s.path(f'M{p(.36, .18)[0]} {p(.36, .18)[1]}L{p(.18, .54)[0]} {p(.18, .54)[1]}L{p(-.18, .36)[0]} {p(-.18, .36)[1]}', stroke=INK, width=2)
    s.text(p(7, 0)[0] - 2, p(0, 3.55)[1] - 18, t['image'], at='end', bold=True)
    s.rect(p(1.5, 0)[0] + 8, p(0, -2.6)[1] - 16, 176, 22, '#fff', opacity=.9)
    s.text(p(1.5, 0)[0] + 12, p(0, -2.6)[1], t['kernel'], at='start', bold=True)
    s.save('04', lang, t['t4'])

    # 5: the stairs
    s = Sheet(700, 262)
    letters = {1: 'a', 2: 'b', 3: 'c', 4: 'd', 0: '0'}
    for half, (name, plate, colour) in enumerate(((t['eight'], EIGHT, ORANGE), (t['partner'], turned(EIGHT), BLUE))):
        x0 = 100 + half * 312
        s.text(x0 + 120, 24, name, bold=True, size=17)
        after = real(plate, [1, 2, 3, 4, 0, 0, 0, 0])[:4]
        for row, (values, y) in enumerate((([1, 2, 3, 4], 62), (after, 176))):
            for j, value in enumerate(values):
                x = x0 + 30 + j * 60
                s.add(f'<circle cx="{x}" cy="{y + 24}" r="24" fill="#fff" stroke="{INK}" stroke-width="2"/>')
                s.text(x, y + 30, letters[value], size=18, bold=value > 0, italic=value > 0)
                if row == 0:
                    s.text(x, y - 8, f"{t['dial']} {j + 1}", GREY, size=14)
        for j, value in enumerate(after):
            if value:
                a, b = x0 + 30 + (value - 1) * 60, x0 + 30 + j * 60
                s.arrow(a + (b - a) * .1, 114, b - (b - a) * .1, 172, colour, 3)
    for y, words in ((62, t['now']), (176, t['beat'])):
        parts = words.split()
        lines = [words] if len(words) < 10 else [' '.join(parts[:2]), ' '.join(parts[2:])]
        for k, line in enumerate(lines):
            s.text(8, y + 30 + k * 18 - (len(lines) - 1) * 9, line, at='start', size=15)
    s.save('05', lang, t['t5'])

    # 6: the road
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['t6'])


both(draw, TEXT)
