"""The eight pictures of D1 11.5, drawn from the lists of parents and the plans in sums.py."""
from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import DARK, DEPTH, FROM_A, HALF, ISLES, NET, ROPES, above, one_by_one, shapes

GOLD, DIM, PALE = '#f6c945', '#c4c8ce', '#dbe8f4'
AT = dict(A=(60, 50), B=(230, 40), C=(420, 40), D=(90, 190), E=(270, 180), F=(410, 170), G=(580, 110))
TEXT = {
    'en': dict(
        depth='depth {}', yes='yes', no='no', one="Oliver's plan", half="Alice's plan", turns='{} turns', ends='{} ends', first=('0 turns', '1 end'), second=('1 turn', '2 ends'),
        road=[('Root', 'hang the net at Fyr'), ('List of parents', 'enough for the net'), ('Plan of questions', 'yes left, no right'), ('Turns and ends', 'at most double'),
              ('Halve', 'twenty for a million'), ('Count plans', '1, 1, 2, 5, 14')],
        titles=['The net of six cables as a map, and the same net hanging from F: below F are E, C and G, below E are B and D, below B is A',
                'The net hanging from A: below A is B, then E, then D and F, and below F are C and G',
                'The cable from E to F is broken, and A, B, D and E are dark',
                'Two plans of questions for seven islands. One asks for one island after the other and needs up to 6 turns, the other halves and needs up to 3',
                'A binary tree with 1, 2, 4, 8 and 16 dots in its rows',
                'A plan with comparisons for three ropes and six ends',
                'The five binary trees with three dots, yes to the left and no to the right',
                'Six steps: root, list of parents, plan of questions, turns and ends, halve, count plans']),
    'vi': dict(
        depth='độ sâu {}', yes='có', no='không', one='Kế hoạch của Oliver', half='Kế hoạch của Alice', turns='{} lượt hỏi', ends='{} lá', first=('0 lượt hỏi', '1 lá'), second=('1 lượt hỏi', '2 lá'),
        road=[('Gốc', 'treo lưới vào Fyr'), ('Bảng ghi cha', 'đủ để vẽ lại lưới'), ('Kế hoạch hỏi', '"có" trái, "không" phải'), ('Lượt hỏi và lá', 'nhiều nhất gấp đôi'),
              ('Chia đôi', 'hai mươi câu, một triệu'), ('Đếm kế hoạch', '1, 1, 2, 5, 14')],
        titles=['Tấm lưới sáu sợi cáp trên bản đồ, và cũng tấm lưới ấy treo vào F: dưới F là E, C và G, dưới E là B và D, dưới B là A',
                'Tấm lưới treo vào A: dưới A là B, rồi đến E, rồi D và F, dưới F là C và G',
                'Sợi cáp từ E đến F bị đứt, và A, B, D, E tối',
                'Hai kế hoạch hỏi cho bảy đảo. Một kế hoạch hỏi từng đảo và cần đến 6 lượt, kế hoạch kia chia đôi và cần đến 3 lượt',
                'Một cây nhị phân có các hàng gồm 1, 2, 4, 8 và 16 chấm',
                'Một kế hoạch so ba sợi thừng với sáu lá',
                'Năm cây nhị phân có ba chấm, có sang trái, không sang phải',
                'Sáu bước: gốc, bảng ghi cha, kế hoạch hỏi, lượt hỏi và lá, chia đôi, đếm kế hoạch']),
}
HUNG_F = dict(F=0, E=-90, C=10, G=80, B=-130, D=-50, A=-130)
HUNG_A = dict(A=0, B=0, E=0, D=-80, F=80, C=30, G=130)


def isle(s, x, y, word='', fill=GOLD, r=16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
    if word:
        s.text(x, y + 5.5, word, bold=True)


def cables(s, p, dark='', cut=''):
    for a, b in NET:
        if a + b == cut:
            (xa, ya), (xb, yb) = p[a], p[b]
            for u, v in ((0, .4), (.6, 1)):
                s.line(xa + u * (xb - xa), ya + u * (yb - ya), xa + v * (xb - xa), ya + v * (yb - ya), ORANGE, 5)
        else:
            s.line(*p[a], *p[b], INK, 3)
    for v in ISLES:
        isle(s, *p[v], v, DIM if v in dark else GOLD)


def flat(s, dark='', cut=''):
    cables(s, {v: (4 + .5 * a, 60 + .95 * b) for v, (a, b) in AT.items()}, dark, cut)


def hang(s, x, y, across, deep, t, left, right, dark='', cut='', step=62):
    """The net below its root, with a thin line and a word for each depth."""
    for d in range(max(deep.values()) + 1):
        s.line(left, y + d * step, right, y + d * step, DIM, 1, '3 5')
        s.text(right + 8, y + d * step + 5, t['depth'].format(d), GREY, at='start', size=15)
    cables(s, {v: (x + across[v], y + deep[v] * step) for v in ISLES}, dark, cut)


def lifted(t, num):
    s = Sheet(700, 262)
    flat(s)
    s.arrow(318, 135, 358, 135, GREY, 2)
    hang(s, 510, 36, HUNG_F, DEPTH, t, 372, 616)
    return s


def other(t, num):
    s = Sheet(700, 312)
    hang(s, 330, 32, HUNG_A, {v: len(above(FROM_A, v)) for v in ISLES}, t, 220, 490)
    return s


def broken(t, num):
    s = Sheet(700, 262)
    flat(s, DARK, 'EF')
    s.arrow(318, 135, 358, 135, GREY, 2)
    hang(s, 510, 36, HUNG_F, DEPTH, t, 372, 616, DARK, 'EF')
    return s


def width(plan):
    return 1 if isinstance(plan, str) else width(plan[1]) + width(plan[2])


def grow(s, plan, x, y, dx, dy, ask, end, words=None):
    """A plan with its first question on top. The ends stand side by side at the distance dx. Gives back the place of its root."""
    if isinstance(plan, str):
        end(s, x + dx / 2, y, plan)
        return x + dx / 2
    s.body.append('')  # the lines go under the boxes, so their place is kept here
    here = len(s.body) - 1
    w = width(plan[1]) * dx
    a = grow(s, plan[1], x, y + dy, dx, dy, ask, end)
    b = grow(s, plan[2], x + w, y + dy, dx, dy, ask, end)
    m = (a + b) / 2 if width(plan[2]) < 4 or width(plan[1]) > 1 else a + dx * .8
    s.body[here] = ''.join(f'<line x1="{m:.1f}" y1="{y:.1f}" x2="{c:.1f}" y2="{y + dy:.1f}" stroke="{INK}" stroke-width="2"/>' for c in (a, b))
    ask(s, m, y, plan[0])
    if words:
        s.text((m + a) / 2 - 10, y + dy / 2 + 2, words[0], ORANGE, at='end', size=15, bold=True)
        s.text((m + b) / 2 + 10, y + dy / 2 + 2, words[1], ORANGE, at='start', size=15, bold=True)
    return m


def box(sign, w):
    def ask(s, x, y, q):
        s.rect(x - w / 2, y - 15, w, 30, PALE, INK, 1.5, r=8)
        s.text(x, y + 5.5, sign.format(*q), bold=True)
    return ask


def end_isle(s, x, y, v):
    isle(s, x, y, v)


def plans(t, num):
    s = Sheet(700, 372)
    s.text(150, 24, t['one'], bold=True)
    s.text(520, 24, t['half'], bold=True)
    grow(s, one_by_one(ISLES), 20, 56, 38, 48, box('{0}?', 38), end_isle, (t['yes'], t['no']))
    grow(s, HALF, 372, 56, 44, 76, box('< {0}', 48), end_isle, (t['yes'], t['no']))
    return s


def doubling(t, num):
    s = Sheet(700, 290)
    x = lambda d, i: 20 + 460 * (i + .5) / 2**d  # noqa: E731
    for d in range(4):
        for i in range(2**d):
            for j in (2 * i, 2 * i + 1):
                s.line(x(d, i), 32 + 56 * d, x(d + 1, j), 88 + 56 * d, INK, 1.8)
    for d in range(5):
        for i in range(2**d):
            isle(s, x(d, i), 32 + 56 * d, r=9)
        a, b = [t['first'], t['second']][d] if d < 2 else (t['turns'].format(d), t['ends'].format(2**d))
        s.text(492, 37 + 56 * d, a, at='start')
        s.text(588, 37 + 56 * d, b, at='start', bold=True)
    return s


def ropes(t, num):
    s = Sheet(700, 290)

    def end(s, x, y, order):
        s.rect(x - 34, y - 15, 68, 30, GOLD, INK, 1.5, r=15)
        s.text(x, y + 5.5, ' '.join(order), bold=True)
    grow(s, ROPES, 20, 34, 110, 72, box('{0} < {1}?', 78), end, (t['yes'], t['no']))
    return s


def five(t, num):
    s = Sheet(700, 204)

    def lay(shape, deep=0, start=0):
        """Places from left to right: first the left part, then the root, then the right part."""
        if shape is None:
            return [], [], start
        a, la, mid = lay(shape[0], deep + 1, start)
        b, lb, stop = lay(shape[1], deep + 1, mid + 1)
        me = (mid, deep)
        return [me, *a, *b], la + lb + [(me, c[0]) for c in (a, b) if c], stop
    for i, shape in enumerate(shapes(3)):
        x0 = 6 + 139 * i
        s.rect(x0, 8, 132, 188, SAND, r=9)
        s.text(x0 + 14, 186, t['yes'], ORANGE, at='start', size=15, bold=True)
        s.text(x0 + 118, 186, t['no'], ORANGE, at='end', size=15, bold=True)
        dots, lines, _ = lay(shape)
        place = lambda p, x0=x0: (x0 + 30 + 36 * p[0], 36 + 54 * p[1])  # noqa: E731
        for a, b in lines:
            s.line(*place(a), *place(b), INK, 2.5)
        for d in dots:
            isle(s, *place(d), r=12, fill=PALE)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip([lifted, other, broken, plans, doubling, ropes, five, road], t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
