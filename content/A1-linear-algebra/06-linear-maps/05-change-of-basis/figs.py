"""The six pictures of A1 6.5, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import B1, B2, BACK, HAMMOCK, LEAN, MIRROR, ONE, U1, U2, WALL, P, use

BRASS = '#b58b45'
TEXT = {
    'en': dict(
        wall='counted from the wall', ham='counted from the hammock', wallword='wall', hamword='hammock', three='3 right', one='1 forward', along='2 along', across='1 across',
        rowtop='wall numbers', rowbot='hammock numbers', left='the arrow that goes in', right='the arrow that comes out',
        steps=['the steps of the wall', 'the steps of the hammock'], key='dashed: before the gate (drawn a little to the side), full: after the gate', keep='comes out as it was',
        mirror='mirror y = 2x', stay='stays', flip='after', flop='before', twins=['before the gate', 'after the gate I', 'after the gate N'], data='trace 2, rank 2',
        road=[('One arrow', 'it does not move'), ('Two bases', 'two pairs of numbers'), ('P', 'new numbers to old'), ('P⁻¹AP', 'the other plan'), ('A good basis', 'a short plan'), ('Similar', 'same trace, same rank')],
        titles=['The same arrow twice: three steps right and one forward, or two steps along the hammock and one across it',
                'A square of four pairs of numbers: (2, 1) goes up by P to (3, 1), across by A to (7, 5), down by P inverse to (6, 1), and directly by B',
                'The wall steps (1, 0) and (0, 1) go to (2, 1) and (1, 2); the hammock step (1, 1) goes to (3, 3), and (1, −1) stays',
                'A mirror along y = 2x, with the arrow (1, 2) on it and the arrow (−2, 1) that goes to (2, −1)',
                'A square before the gates, unchanged after the gate I, and leaning after the gate N',
                'The steps of the tale: one arrow, two bases, P, the other plan, a good basis, similar matrices']),
    'vi': dict(
        wall='đếm từ bên tường', ham='đếm từ trên võng', wallword='tường', hamword='võng', three='3 sang phải', one='1 lên trước', along='2 dọc', across='1 ngang',
        rowtop='đếm từ bên tường', rowbot='đếm từ trên võng', left='mũi tên đi vào', right='mũi tên đi ra',
        steps=['bước của người bên tường', 'bước của người trên võng'], key='nét đứt: trước cổng (vẽ lệch ra một chút), nét liền: sau cổng', keep='đi ra y như cũ',
        mirror='gương y = 2x', stay='giữ nguyên', flip='sau', flop='trước', twins=['trước cổng', 'sau cổng I', 'sau cổng N'], data='vết 2, hạng 2',
        road=[('Một mũi tên', 'không hề nhúc nhích'), ('Hai cơ sở', 'hai cặp số'), ('P', 'số mới ra số cũ'), ('P⁻¹AP', 'bản vẽ kia'), ('Cơ sở tốt', 'bản vẽ gọn'), ('Đồng dạng', 'cùng vết, cùng hạng')],
        titles=['Cùng một mũi tên vẽ hai lần: ba bước sang phải và một bước lên trước, hoặc hai bước dọc võng và một bước ngang võng',
                'Hình vuông gồm bốn cặp số: (2, 1) đi lên nhờ P thành (3, 1), sang ngang nhờ A thành (7, 5), đi xuống nhờ P nghịch đảo thành (6, 1), hoặc đi thẳng nhờ B',
                'Hai bước (1, 0) và (0, 1) của người bên tường đi tới (2, 1) và (1, 2); bước dọc võng (1, 1) đi tới (3, 3), còn (1, −1) đứng yên',
                'Gương đặt theo đường y = 2x, mũi tên (1, 2) nằm trên gương, mũi tên (−2, 1) đi tới (2, −1)',
                'Một hình vuông trước cổng, giữ nguyên sau cổng I, bị xô nghiêng sau cổng N',
                'Các bước của truyện: một mũi tên, hai cơ sở, P, bản vẽ kia, cơ sở tốt, ma trận đồng dạng']),
}


def pt(v):
    return f'({", ".join(str(x) for x in v)})'.replace('-', '−')


def views(t, num):
    s = Sheet(700, 350)
    u = 50
    p = s.plane(90, 260, u, (0, 4), (-1, 3), numbers=False, num=num)

    def q(x, y):
        return 440 + u * x, 260 - u * y

    s.text(p(2, 0)[0], 28, t['wall'], size=16, bold=True)
    s.text(q(1.5, 0)[0], 28, t['ham'], size=16, bold=True)
    # the wall behind the first draughtsman, and the hammock across the room
    s.rect(p(0, 0)[0] - 44, p(0, 3)[1], 16, 4 * u, SAND, GREY)
    s.text(p(0, 0)[0] - 36, p(0, 3)[1] - 10, t['wallword'], GREY, size=14)
    a, b, c = q(-1.35, 1.25), q(-.35, 2.95), q(.5, 3.1)
    s.path(f'M{a[0]} {a[1]}Q{b[0]-26} {b[1]+20} {c[0]} {c[1]}Q{b[0]+14} {b[1]+66} {a[0]} {a[1]}Z', SAND, GREY, 1.5)
    s.text(q(.6, 0)[0], q(0, 3.0)[1], t['hamword'], GREY, at='start', size=14)
    for start, end in (((1, -1), (3, 1)), ((0, 0), (1, -1)), ((1, 1), (2, 0))):
        s.line(*q(*start), *q(*end), GREY, 1.2, dash='3 4')
    for k in range(3):
        s.arrow(*p(k, 0), *p(k + 1, 0), BLUE, 3.5)
    s.arrow(*p(3, 0), *p(3, 1), ORANGE, 3.5)
    s.arrow(*p(0, 0), *p(3, 1), INK, 4, head=13)
    for k in range(2):
        s.arrow(*q(k, k), *q(k + 1, k + 1), BLUE, 3.5)
    s.arrow(*q(2, 2), *q(3, 1), ORANGE, 3.5)
    s.arrow(*q(0, 0), *q(3, 1), INK, 4, head=13)
    s.text(p(1.5, 0)[0], p(0, 0)[1] + 24, t['three'], BLUE, size=16, bold=True)
    s.text(p(3, 0)[0] + 10, p(0, .4)[1], t['one'], ORANGE, at='start', size=16, bold=True)
    s.text(q(1.25, 0)[0] + 4, q(0, 1.72)[1], t['along'], BLUE, at='end', size=16, bold=True)
    s.text(q(2.5, 0)[0] + 12, q(0, 1.62)[1], t['across'], ORANGE, at='start', size=16, bold=True)
    s.text(350, 340, f"{pt(use(P, (2, 1)))} = 2 · {pt(B1)} + 1 · {pt(B2)}", size=16)
    return s


def square(t, num):
    s = Sheet(700, 300)
    c = (2, 1)
    x = use(P, c)
    ax = use(WALL, x)
    bc = use(HAMMOCK, c)
    assert tuple(int(v) for v in use(BACK, ax)) == bc
    for cx, words in ((230, t['left']), (560, t['right'])):
        s.text(cx, 28, words, size=15, bold=True)
    for cy, words, colour in ((84, t['rowtop'], BLUE), (232, t['rowbot'], ORANGE)):
        s.text(14, cy + 5, words, colour, at='start', size=15, bold=True)
    for cx, cy, v, colour in ((230, 84, x, BLUE), (560, 84, ax, BLUE), (230, 232, c, ORANGE), (560, 232, bc, ORANGE)):
        s.rect(cx - 56, cy - 27, 112, 54, colour, INK, r=8, opacity=.2)
        s.text(cx, cy + 7, pt(v), size=20, bold=True)
    s.arrow(230, 200, 230, 116, INK, 2.6)
    s.text(216, 164, 'P', at='end', size=18, bold=True)
    s.arrow(290, 84, 499, 84, INK, 2.6)
    s.text(394, 72, 'A', size=18, bold=True)
    s.arrow(560, 116, 560, 200, INK, 2.6)
    s.text(576, 164, 'P⁻¹', at='start', size=18, bold=True)
    s.arrow(290, 232, 499, 232, BRASS, 2.6)
    s.text(394, 220, 'B', BRASS, size=18, bold=True)
    s.text(394, 256, 'B = P⁻¹AP', BRASS, size=16)
    return s


def steps(t, num):
    s = Sheet(700, 330)
    u = 48
    for k, (x, pair, colours) in enumerate(((70, ((1, 0), (0, 1)), (BLUE, ORANGE)), (430, (B1, B2), (BLUE, ORANGE)))):
        p = s.plane(x, 230, u, (0, 4), (-1, 3), numbers=False, num=num)
        s.text(p(2, 0)[0], 28, t['steps'][k], size=16, bold=True)
        for v, c in zip(pair, colours, strict=True):
            w = use(WALL, v)
            s.arrow(*p(0, 0), *p(*w), c, 4.5 if w != v else 3, head=13)
            if w != v:
                a, b = p(0, 0), p(*v)
                d = 9 if k else 0  # beside the full arrow, not under it
                s.arrow(a[0] + d, a[1] + d, b[0] + d, b[1] + d, c, 2.6, dash='6 4')
            else:
                a, b = p(0, 0), p(*v)
                s.arrow(a[0] - 9, a[1] + 9, b[0] - 9, b[1] + 9, c, 2.6, dash='6 4')
        if not k:
            s.text(p(1, 0)[0], p(0, 0)[1] + 22, pt((1, 0)), BLUE, size=14)
            s.text(p(0, 1)[0] - 8, p(0, 1)[1] + 4, pt((0, 1)), ORANGE, at='end', size=14)
            s.text(p(2, 1)[0] + 8, p(2, 1)[1] + 2, pt((2, 1)), BLUE, at='start', size=15, bold=True)
            s.text(p(1, 2)[0] + 6, p(1, 2)[1] - 8, pt((1, 2)), ORANGE, at='start', size=15, bold=True)
        else:
            s.text(p(1, 1)[0] + 18, p(1, 1)[1] + 18, pt(B1), BLUE, at='start', size=14)
            s.text(p(3, 3)[0] + 10, p(3, 3)[1] + 6, f'3 · {pt(B1)}', BLUE, at='start', size=15, bold=True)
            s.text(p(1, -1)[0] + 10, p(1, -1)[1] + 8, f"{pt(B2)} {t['keep']}", ORANGE, at='start', size=15, bold=True)
    s.text(350, 318, t['key'], GREY, size=14)
    return s


def mirror(t, num):
    s = Sheet(700, 330)
    p = s.plane(350, 200, 52, (-4, 4), (-2, 3), numbers=False, num=num)
    s.line(*p(-1.1, -2.2), *p(1.6, 3.2), GREY, 7)
    s.text(p(1.6, 0)[0] + 14, p(0, 3.05)[1], t['mirror'], GREY, at='start', size=16, bold=True)
    s.arrow(*p(0, 0), *p(*U2), ORANGE, 3, dash='7 5', head=13)
    s.arrow(*p(0, 0), *p(*(int(x) for x in use(MIRROR, U2))), ORANGE, 4.5, head=13)
    s.arrow(*p(0, 0), *p(*U1), BLUE, 4.5, head=13)
    s.text(p(1, 2)[0] + 14, p(1, 2)[1] + 8, f"{pt(U1)} {t['stay']}", BLUE, at='start', size=16, bold=True)
    s.text(p(-2, 1)[0] - 10, p(-2, 1)[1] - 8, f"{pt(U2)} {t['flop']}", ORANGE, at='end', size=16)
    s.text(p(2, -1)[0] + 12, p(2, -1)[1] + 8, f"{pt((2, -1))} {t['flip']}", ORANGE, at='start', size=16, bold=True)
    return s


def twins(t, num):
    s = Sheet(700, 240)
    for k, (x, m) in enumerate(((60, None), (300, ONE), (520, LEAN))):
        p = s.plane(x, 180, 66, (0, 2), (0, 1), numbers=False, num=num)
        s.text(p(.8, 0)[0], 40, t['twins'][k], size=15, bold=True)
        corners = [(0, 0), (1, 0), (1, 1), (0, 1)]
        s.poly([p(*(use(m, v) if m else v)) for v in corners], fill=(SAND, BLUE, ORANGE)[k], stroke=INK, width=2, opacity=1 if k == 0 else .35)
        top = use(m, (0, 1)) if m else (0, 1)
        s.dot(*p(*top), INK, 5)
        s.text(p(*top)[0] + (0 if k == 2 else 22), p(*top)[1] - 12, pt(top), size=14, bold=True)
        if k:
            s.text(p(.8, 0)[0], 212, t['data'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [views, square, steps, mirror, twins, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
