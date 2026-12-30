"""The seven pictures of A1 6.7, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import AWAY, FALLEN, GATES, HOUSE, LYING, POSTS, SHIFT, TOWER, TURN, WIDE, use

ROOF = '#c2410c'
LIGHT = '#c79a2b'
TEXT = {
    'en': dict(
        right='steps to the right', up='steps up', before='before', after='after the turn', lamp='lamp post',
        gates=['turn', 'stretch', 'lean', 'mirror', 'flatten'],
        rows=[['the tower', 'first stretch', 'then turn'], ['the tower', 'first turn', 'then stretch']], thick='twice as thick', long='twice as long',
        cards=['before the push', 'after the push'], card='card',
        steps=['the foot at (2, 0)', 'shift the foot to (0, 0)', 'turn', 'shift back'],
        eye='eye', glass='the glass', depth='depth', height='height', tall='2 steps high',
        road=[('Corners', 'five lists make a tower'), ('Small gates', 'four numbers each'), ('Product', 'the first on the right'), ('Pack of cards', 'a third number, 1 or 0'), ('Own foot', 'shift, turn, shift'), ('Glass', 'divide at the end')],
        titles=['A village with a lamp post at the origin, the tower at its place, and the tower after the turn, two steps up in the air at the left',
                'A small house after each of the five gates turn, stretch, lean, mirror and flatten',
                'The tower stretched and then turned is twice as thick, turned and then stretched it is twice as long',
                'A pack of three see-through cards before and after the push, with a village on card 1',
                'Four steps: the tower, its foot at the origin, the turned tower, and the tower on the ground',
                'Two lamp posts of height 2 at the depths 4 and 8, seen from the side through a pane at the depth 2, with the heights 1 and 0.5',
                'The steps of the tale: corners, small gates, product, pack of cards, own foot, glass']),
    'vi': dict(
        right='số bước sang phải', up='số bước lên cao', before='trước', after='sau khi quay', lamp='cột đèn',
        gates=['quay', 'kéo giãn', 'xô nghiêng', 'soi gương', 'ép bẹp'],
        rows=[['ngọn tháp', 'kéo giãn trước', 'quay sau'], ['ngọn tháp', 'quay trước', 'kéo giãn sau']], thick='dày gấp đôi', long='dài gấp đôi',
        cards=['trước khi xô', 'sau khi xô'], card='lá',
        steps=['chân tháp ở (2, 0)', 'dời chân về (0, 0)', 'quay', 'dời trở lại'],
        eye='mắt', glass='tấm kính', depth='độ sâu', height='chiều cao', tall='cao 2 bước',
        road=[('Các góc', 'năm cặp số thành tháp'), ('Cổng nhỏ', 'mỗi cổng bốn con số'), ('Tích', 'cổng trước ở bên phải'), ('Cỗ bài', 'thêm số thứ ba, 1 hoặc 0'), ('Quanh chân tháp', 'dời, quay, dời lại'), ('Tấm kính', 'chia ở bước cuối')],
        titles=['Ngôi làng có cột đèn ở gốc tọa độ, ngọn tháp ở chỗ cũ, và ngọn tháp sau khi quay nằm lơ lửng bên trái, cách mặt đất hai bước',
                'Một ngôi nhà nhỏ sau từng cổng: quay, kéo giãn, xô nghiêng, soi gương và ép bẹp',
                'Tháp kéo giãn rồi quay thì dày gấp đôi, quay rồi kéo giãn thì dài gấp đôi',
                'Cỗ bài ba lá trong suốt trước và sau khi xô, trên lá 1 có một ngôi làng',
                'Bốn bước: ngọn tháp, chân tháp ở gốc tọa độ, tháp đã quay, và tháp nằm trên mặt đất',
                'Hai cột đèn cao 2 ở độ sâu 4 và 8, nhìn từ bên cạnh qua tấm kính ở độ sâu 2, với chiều cao 1 và 0,5',
                'Các bước của truyện: các góc, cổng nhỏ, tích, cỗ bài, quanh chân tháp, tấm kính']),
}


def tower(s, p, corners, colour=BLUE, dash=''):
    """The five corners as a wall with a roof: foot, foot, edge, top, edge."""
    q = [p(*c) for c in corners]
    if dash:
        for a, b in zip(q, q[1:] + q[:1], strict=True):
            s.line(*a, *b, GREY, 1.5, dash='5 4')
        return
    s.poly([q[0], q[1], q[2], q[4]], fill=colour, stroke=colour, width=2, opacity=.35)
    s.poly([q[2], q[3], q[4]], fill=ROOF, stroke=ROOF, width=2, opacity=.75)


def lamp(s, p, h=1.0):
    x, y = p(0, 0)
    top = p(0, h)[1]
    s.line(x, y, x, top, INK, 3)
    s.dot(x, top - 4, LIGHT, 6)
    s.ring(x, top - 4, 6, colour=INK, width=1.3)


def village(t, num):
    s = Sheet(700, 372)
    p = s.plane(330, 318, 46, (-6, 7), (0, 6), num=num)
    s.text(690, 366, t['right'], GREY, at='end', size=15)
    s.text(342, 30, t['up'], GREY, at='start', size=15)
    for x, w, h in ((-5, 1.6, 1), (-2.8, 1.4, .8), (4.6, 1.5, 1.1)):
        s.poly([p(x, 0), p(x + w, 0), p(x + w, h), p(x, h)], fill=SAND, stroke=GREY)
        s.poly([p(x - .15, h), p(x + w + .15, h), p(x + w / 2, h + .6)], fill=ROOF, stroke=ROOF, opacity=.75)
    tower(s, p, TOWER)
    tower(s, p, FALLEN, ORANGE)
    for v in (TOWER[2], FALLEN[2]):
        s.dot(*p(*v), INK, 4.5)
    s.text(p(3, 4)[0] + 10, p(3, 4)[1] + 5, '(3, 4)', at='start', size=17, bold=True)
    s.text(p(-4, 3)[0] - 8, p(-4, 3)[1] - 14, '(−4, 3)', at='end', size=17, bold=True)
    s.arc(*p(0, 0), 46 * 5, 57, 137, GREY, 1.5)
    s.rect(p(0, 5)[0] - 22, p(0, 5)[1] - 9, 16, 18, '#ffffff')
    for y in (2, 3, 5):
        s.text(p(0, y)[0] - 10, p(0, y)[1] + 5, str(y), INK, at='end', size=14)
    s.text(p(2.5, 5)[0], p(2.5, 5)[1] - 10, t['before'], BLUE, size=16, bold=True)
    s.text(p(-2, 2.38)[0], p(-2, 2.38)[1], t['after'], INK, size=16, bold=True)
    lamp(s, p, 1.1)
    s.rect(p(0, 0)[0] + 9, p(0, 0)[1] - 44, 76, 20, '#ffffff', opacity=.9)
    s.text(p(0, 0)[0] + 12, p(0, 0)[1] - 29, t['lamp'], at='start', size=15)
    return s


def five(t, num):
    s = Sheet(700, 164)
    u = 23
    for k, (gate, name, x0) in enumerate(zip(GATES, t['gates'], (88, 168, 316, 516, 612), strict=True)):
        def p(x, y, x0=x0):
            return x0 + u * x, 104 - u * y
        lo, hi = [(-3, 2), (0, 4), (0, 4), (-2, 2), (0, 2)][k]
        s.line(*p(lo - .2, 0), *p(hi + .2, 0), GREY, 1.5)
        q = [p(*c) for c in HOUSE]
        for a, b in zip(q, q[1:] + q[:1], strict=True):
            s.line(*a, *b, GREY, 1.4, dash='4 4')
        r = [p(*use(gate, c)) for c in HOUSE]
        if name == t['gates'][4]:
            s.line(*r[0], *r[1], BLUE, 6)
        else:
            s.poly([r[0], r[1], r[2], r[4]], fill=BLUE, stroke=BLUE, width=2, opacity=.35)
            s.poly([r[2], r[3], r[4]], fill=ROOF, stroke=ROOF, width=2, opacity=.75)
        s.dot(*p(0, 0), INK, 4)
        s.text(p((lo + hi) / 2, 0)[0], 142, name, size=17, bold=True)
    return s


def order(t, num):
    s = Sheet(700, 292)
    u = 13.5
    for r, gates in enumerate(((WIDE, TURN), (TURN, WIDE))):
        shape, base = TOWER, 104 + 140 * r
        spots = (40, 230, 430) if r == 0 else (40, 270, 560)
        for k, x0 in enumerate(spots):
            if k:
                shape = [use(gates[k - 1], c) for c in shape]
            def p(x, y, x0=x0, base=base):
                return x0 + u * x, base - u * y
            xs = [x for x, _ in shape] + [0]
            s.line(*p(min(xs) - .6, 0), *p(max(xs) + .6, 0), GREY, 1.5)
            tower(s, p, shape, ORANGE if k == 2 else BLUE)
            lamp(s, p, .8)
            corner = p(*shape[2])
            s.dot(*corner, INK, 4)
            label = f'({num(shape[2][0])}, {num(shape[2][1])})'.replace('-', '−')
            if shape[2][0] > 0:
                s.text(corner[0] + 8, corner[1] + 5, label, at='start', size=15)
            else:
                s.text(corner[0], corner[1] - 9, label, size=15)
            middle = p((min(xs) + max(xs)) / 2, 0)[0]
            s.text(middle, base + 22, t['rows'][r][k], size=16, bold=k > 0)
        s.text(692, base - 28 if r == 0 else base + 22, t['thick'] if r == 0 else '', ORANGE, at='end', size=16, bold=True)
        s.text(692, base - 28, t['long'] if r else '', ORANGE, at='end', size=16, bold=True)
    s.line(20, 140, 680, 140, GREY, 1, dash='4 6')
    s.arrow(130, 80, 180, 80, INK, 2.2)
    s.arrow(330, 80, 352, 80, INK, 2.2)
    s.arrow(130, 220, 180, 220, INK, 2.2)
    s.arrow(296, 220, 402, 220, INK, 2.2)
    return s


def pack(t, num):
    s = Sheet(700, 336)
    u = 21
    for side, x0 in enumerate((90, 380)):
        dx, dy = SHIFT if side else (0, 0)

        def p(x, y, k, x0=x0, dx=dx, dy=dy):
            """The place (x, y) on card k. A card lies flat and is seen from the front and above, so its second direction is short."""
            x, y = x + k * dx, y + k * dy
            return x0 + u * x, 290 - .5 * u * y - 84 * k
        for k in range(3):
            s.poly([p(x, y, k) for x, y in ((-2, -1), (6, -1), (6, 5), (-2, 5))], fill=SAND if k == 1 else '#eef1f6', stroke=GREY, width=1.5, opacity=.8)
            if k == 1:
                def q(x, y, p=p):
                    return p(x, y, 1)
                tower(s, q, [(2, 0), (3, 0), (3, 3), (2.5, 4), (2, 3)])
            s.text(p(6, -1, k)[0] - 4, p(6, -1, k)[1] + 18, f"{t['card']} {k}", at='end', size=15, bold=k == 1)
        s.line(*p(0, 0, 0), *p(0, 0, 2), INK, 2, dash='6 5')
        for k in range(3):
            s.dot(*p(0, 0, k), LIGHT if k == 1 else INK, 6 if k == 1 else 4.5)
        s.ring(*p(0, 0, 1), 6, colour=INK, width=1.3)
        s.text((132, 485)[side], 22, t['cards'][side], size=17, bold=True)
    return s


def foot(t, num):
    s = Sheet(700, 220)
    u = 19.5
    moved = [use(AWAY, (*c, 1))[:2] for c in TOWER]
    turned = [use(TURN, c) for c in moved]
    for k, (shape, x0) in enumerate(zip((TOWER, moved, turned, LYING), (34, 228, 456, 638), strict=True)):
        def p(x, y, x0=x0):
            return x0 + u * x, 156 - u * y
        lo, hi = [(-1, 4), (-3, 2), (-5.5, 1), (-3.6, 2.8)][k]
        s.line(*p(lo, 0), *p(hi, 0), GREY, 1.6)
        lamp(s, (lambda x, y, p=p: p(x - 2, y)) if k in (1, 2) else p, 1.5)
        tower(s, p, shape, ORANGE if k == 3 else BLUE)
        s.dot(*p(*shape[0]), INK, 5)
        s.text(p((lo + hi) / 2, 0)[0], 202, t['steps'][k], size=15, bold=k > 0)
        s.text(p(*shape[0])[0], 174, '(0, 0)' if k in (1, 2) else '(2, 0)', size=14)
    return s


def glass(t, num):
    s = Sheet(700, 292)
    u, x0, base = 72, 58, 220

    def p(z, y):
        return x0 + u * z, base - u * y
    s.arrow(*p(0, 0), *p(8.7, 0), GREY, 1.6, head=9)
    s.text(692, base + 26, t['depth'], GREY, at='end', size=15)
    s.arrow(*p(0, 0), *p(0, 2.5), GREY, 1.6, head=9)
    s.text(14, 28, t['height'], GREY, at='start', size=15)
    s.rect(p(2, 0)[0] - 4, p(0, 2.4)[1], 8, u * 2.4, BLUE, opacity=.3)
    s.text(p(2, 0)[0], p(0, 2.4)[1] - 8, t['glass'], BLUE, size=16, bold=True)
    for z in (2, *POSTS):
        s.text(p(z, 0)[0], base + 22, str(z), GREY, size=15)
    for z, colour in zip(POSTS, (ORANGE, INK), strict=True):
        s.line(*p(0, 0), *p(z, 2), colour, 1.6, dash='6 5')
        s.line(*p(z, 0), *p(z, 2), INK, 5)
        s.dot(*p(z, 2), LIGHT, 8)
        s.ring(*p(z, 2), 8, colour=INK, width=1.4)
        s.text(p(z, 0)[0] + (12 if z == POSTS[0] else -12), p(z, .35)[1], t['tall'], at='start' if z == POSTS[0] else 'end', size=15)
        h = 2 * 2 / z
        s.dot(*p(2, h), colour, 6)
        s.rect(p(2, h)[0] - 44, p(2, h)[1] - 22, 32, 20, '#ffffff', opacity=.9)
        s.text(p(2, h)[0] - 28, p(2, h)[1] - 6, num(h if h % 1 else int(h)), colour, size=17, bold=True)
    s.dot(*p(0, 0), INK, 7)
    s.text(p(0, 0)[0], base + 24, t['eye'], size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [village, five, order, pack, foot, glass, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
