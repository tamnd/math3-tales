"""The nine pictures of D1 11.2, drawn from the net, the order of going and the lamps in sums.py."""
from math import cos, radians, sin

from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import DEGREES, ISLES, LAMPS, NET, TWELVE, degree, reach, steps

GOLD, DARK, RED = '#f6c945', '#c4c8ce', '#c0392b'
AT = dict(A=(60, 50), B=(230, 40), C=(420, 40), D=(90, 190), E=(270, 180), F=(410, 170), G=(580, 110))
TEXT = {
    'en': dict(
        before='all six cables', after='without E to F', evening='evening {}', back='leads back: a ring', on='leads on: not the longest', end='end', way='the longest way',
        build='always a leaf', never='no leaf', second='second cable?', row='path: 2 leaves', twelve='7 leaves', star='star: 6 leaves', leaves='leaves',
        names=['propane', 'butane', 'isobutane'],
        road=[('Leaf', 'a dot with one line'), ('Take it away', 'the rest is a tree'), ('Longest way', 'two leaves at least'), ('Take it down', 'a proof for all trees'),
              ('Two colours', 'one neighbour each time'), ('Coins', 'count the leaves')],
        titles=['Left the net with seven bright islands. Right the same net without the cable from E to F: A, B, D and E are dark',
                'Six small maps. D goes first, then A, B, E, C and G, and at the end only F is left',
                'Two cases for a second cable at the end of the longest way: back to the way, which makes a ring, or on to a new island',
                'The net with lamps: F, B and D are red, A, C, E and G are white',
                'Left four nets that grow by one island each time. Right a ring of three islands',
                'Twelve coins at the ends of six cables, and the numbers 1, 2, 1, 1, 3, 3, 1 beside the islands',
                'A row of seven dots, a tree of twelve dots with seven leaves, and a star of seven dots',
                'Molecules as trees: propane with 8 hydrogen atoms, butane and isobutane with 10 each',
                'Six steps: leaf, take it away, longest way, take it down, two colours, coins']),
    'vi': dict(
        before='đủ sáu sợi cáp', after='mất sợi E đến F', evening='tối thứ {}', back='quay về: có vòng', on='đi tiếp: chưa phải dài nhất', end='cuối', way='lối đi dài nhất',
        build='tấm nào cũng có lá', never='không có lá', second='sợi thứ hai?', row='dãy: 2 lá', twelve='7 lá', star='ngôi sao: 6 lá', leaves='lá',
        names=['propane', 'butane', 'isobutane'],
        road=[('Lá', 'chấm chỉ có một nét'), ('Bỏ lá đi', 'phần còn lại vẫn là cây'), ('Lối dài nhất', 'ít nhất hai lá'), ('Gỡ dần', 'chứng minh cho mọi cây'),
              ('Hai màu', 'mỗi lần một láng giềng'), ('Đồng xu', 'đếm được số lá')],
        titles=['Trái: tấm lưới với bảy đảo sáng đèn. Phải: cũng tấm lưới ấy khi mất sợi cáp từ E đến F: A, B, D và E tối',
                'Sáu bản đồ nhỏ. D đi trước, rồi A, B, E, C và G, cuối cùng chỉ còn F',
                'Hai trường hợp của sợi cáp thứ hai ở cuối lối đi dài nhất: quay về lối đi và khép vòng, hoặc dẫn tới một đảo mới',
                'Tấm lưới có đèn: F, B và D đỏ, A, C, E và G trắng',
                'Trái: bốn tấm lưới, mỗi lần thêm một đảo. Phải: một vòng ba đảo',
                'Mười hai đồng xu ở đầu của sáu sợi cáp, và các số 1, 2, 1, 1, 3, 3, 1 bên cạnh các đảo',
                'Một dãy bảy chấm, một cây mười hai chấm có bảy lá, và một ngôi sao bảy chấm',
                'Phân tử là cây: propane có 8 nguyên tử hydrogen, butane và isobutane mỗi chất có 10',
                'Sáu bước: lá, bỏ lá đi, lối dài nhất, gỡ dần, hai màu, đồng xu']),
}


def isle(s, x, y, word='', fill=GOLD, r=16, ink=INK):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
    if word:
        s.text(x, y + 5.5, word, ink, bold=True)


def net(s, cables, isles=ISLES, x=0, y=0, k=1.0, r=16, hot=(), tall=1.0, fill=None):
    """The islands and the cables. The cables in hot are thick. fill has the colour of each island that is not yellow."""
    p = {v: (x + k * a, y + k * tall * b) for v, (a, b) in AT.items()}
    for a, b in cables:
        s.line(*p[a], *p[b], ORANGE if a + b in hot else INK, 6 if a + b in hot else 3)
    for v in isles:
        isle(s, *p[v], v, (fill or {}).get(v, GOLD), r)
    return p


def mistake(t, num):
    s = Sheet(700, 190)
    left = [c for c in NET if c != 'EF']
    for x, cables, words in ((5, NET, t['before']), (355, left, t['after'])):
        net(s, cables, x=x, y=46, k=.56, r=14, hot=['EF'], fill={v: DARK for v in ISLES if v not in reach(cables)})
        s.text(x + 180, 26, words, bold=True)
    return s


def evenings(t, num):
    s = Sheet(700, 366)
    cables, isles = list(NET), ISLES
    for i, (v, _, cable) in enumerate(steps()):
        x, y = 8 + 232 * (i % 3), 8 + 180 * (i // 3)
        s.rect(x, y, 220, 170, SAND, r=9)
        s.text(x + 110, y + 24, t['evening'].format(i + 1), bold=True)
        net(s, cables, isles, x + 6, y + 30, .325, 12, [cable], 1.85, {v: ORANGE})
        cables, isles = [c for c in cables if v not in c], isles.replace(v, '')
    return s


def longest(t, num):
    s = Sheet(700, 210)
    for x, words in ((0, t['back']), (350, t['on'])):
        spots = [(x + 40 + 58 * i, 130 - 12 * (i % 2)) for i in range(5)]
        for a, b in zip(spots, spots[1:], strict=False):
            s.line(*a, *b, INK, 4)
        ex, ey = spots[-1]
        if x:
            s.line(ex, ey, ex + 48, ey - 52, ORANGE, 4, '7 7')
            isle(s, ex + 48, ey - 52, '', '#fff', 11)
        else:
            s.path(f'M{ex} {ey}C{ex - 5} {ey - 95} {spots[1][0] + 5} {ey - 95} {spots[1][0]} {spots[1][1]}', stroke=ORANGE, width=4, extra='stroke-dasharray="7 7"')
        for a in spots:
            isle(s, *a, r=11)
        s.text(x + 156, 168, t['way'])
        s.text(ex + 18, ey + 6, t['end'], at='start')
        s.text(x + 170, 28, words, bold=True)
    return s


def lamps(t, num):
    s = Sheet(700, 240)
    p = {v: (30 + a, b) for v, (a, b) in AT.items()}
    for a, b in NET:
        s.line(*p[a], *p[b], INK, 3)
    for v in ISLES:
        isle(s, *p[v], v, RED if LAMPS[v] == 'red' else '#fff', 18, '#fff' if LAMPS[v] == 'red' else INK)
    return s


def build(t, num):
    s = Sheet(700, 200)
    dots = [(0, 60), (50, 60), (25, 105), (75, 105), (60, 18)]
    links = [(0, 1), (1, 2), (1, 3), (1, 4)]
    for i, n in enumerate((2, 3, 4, 5)):
        x = 26 + 122 * i
        for a, b in links[:n - 1]:
            s.line(x + dots[a][0], 24 + dots[a][1], x + dots[b][0], 24 + dots[b][1], ORANGE if b == n - 1 and n > 2 else INK, 4 if b == n - 1 and n > 2 else 3)
        for k in range(n):
            isle(s, x + dots[k][0], 24 + dots[k][1], fill=ORANGE if k == n - 1 and n > 2 else GOLD, r=11)
        if i < 3:
            s.arrow(x + 84, 84, x + 108, 84, GREY, 2)
    s.line(530, 20, 530, 180, GREY, 1.5, '5 6')
    ring = [(570, 125), (660, 125), (615, 50)]
    for a in range(3):
        s.line(*ring[a], *ring[a - 1], INK, 3)
    for a in ring:
        isle(s, *a, r=11)
    s.text(250, 176, t['build'], bold=True)
    s.text(615, 176, t['never'], bold=True)
    return s


def coins(t, num):
    s = Sheet(700, 250)
    p = {v: (30 + a, 10 + b) for v, (a, b) in AT.items()}
    for a, b in NET:
        s.line(*p[a], *p[b], INK, 3)
    for a, b in NET:
        for v, w in (a + b, b + a):
            (x, y), (u, z) = p[v], p[w]
            d = ((u - x) ** 2 + (z - y) ** 2) ** .5
            cx, cy = x + 32 * (u - x) / d, y + 32 * (z - y) / d
            s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" fill="#c98f5a" stroke="{INK}" stroke-width="1.5"/>')
    side = dict(A=(-32, 6), B=(0, -24), C=(0, -24), D=(-32, 6), E=(0, 36), F=(0, 36), G=(32, 6))
    for v in ISLES:
        isle(s, *p[v], v)
        s.text(p[v][0] + side[v][0], p[v][1] + side[v][1], DEGREES[v], size=20, bold=True)
    return s


def shapes(t, num):
    s = Sheet(700, 300)
    for i in range(6):
        s.line(24 + 30 * i, 130, 54 + 30 * i, 130, INK, 3)
    for i in range(7):
        isle(s, 24 + 30 * i, 130, r=9, fill=GOLD if i in (0, 6) else '#fff')
    p = [(370, 90), (300, 50), (330, 25), (370, 150), (300, 170), (420, 175), (420, 215), (365, 225), (400, 262), (470, 230), (445, 262), (505, 262)]
    p[1], p[2] = (310, 65), (400, 35)
    p[5], p[6] = (370, 190), (420, 205)
    p[7], p[8], p[10] = (372, 258), (412, 262), (455, 262)
    for a, b in TWELVE:
        s.line(*p[a], *p[b], INK, 3)
    for v in range(12):
        n = degree(TWELVE, v)
        isle(s, *p[v], r=9, fill=GOLD if n == 1 else '#fff')
        if n > 2:
            dx, dy = {0: (20, 10), 3: (22, 2), 6: (6, -18), 9: (22, -2)}[v]
            s.text(p[v][0] + dx, p[v][1] + dy, f'+{n - 2}', ORANGE, bold=True)
    c = (605, 130)
    for i in range(6):
        a = radians(60 * i + 30)
        s.line(*c, c[0] + 68 * cos(a), c[1] - 68 * sin(a), INK, 3)
        isle(s, c[0] + 68 * cos(a), c[1] - 68 * sin(a), r=9)
    isle(s, *c, r=9, fill='#fff')
    s.text(c[0] + 26, c[1] + 6, '+4', ORANGE, bold=True)
    for x, w in ((114, t['row']), (400, t['twelve']), (605, t['star'])):
        s.text(x, 292, w, bold=True)
    return s


def molecule(s, carbons, bonds, atoms):
    """Atoms of carbon with arms to the right, left, up and down. Each free arm gets an atom of hydrogen."""
    for a, b in bonds:
        s.line(*carbons[a], *carbons[b], INK, 3)
    count = 0
    for i, (x, y) in enumerate(carbons):
        held = [((carbons[k][0] > x) - (carbons[k][0] < x), (carbons[k][1] > y) - (carbons[k][1] < y)) for b in bonds if i in b for k in b if k != i]
        for arm in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            dx, dy = arm
            if arm not in held:
                s.line(x, y, x + 33 * dx, y + 33 * dy, INK, 3)
                s.add(f'<circle cx="{x + 33 * dx}" cy="{y + 33 * dy}" r="10" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
                s.text(x + 33 * dx, y + 33 * dy + 5, 'H', size=14)
                count += 1
    for x, y in carbons:
        s.dot(x, y, INK, 13, 'C')
    assert count == atoms


def gases(t, num):
    s = Sheet(700, 240)
    molecule(s, [(66 + 52 * i, 110) for i in range(3)], [(0, 1), (1, 2)], 8)
    molecule(s, [(278 + 52 * i, 110) for i in range(4)], [(0, 1), (1, 2), (2, 3)], 10)
    molecule(s, [(535, 70), (595, 70), (655, 70), (595, 142)], [(0, 1), (1, 2), (1, 3)], 10)
    for x, name, h in ((118, 0, 8), (356, 1, 10), (595, 2, 10)):
        s.text(x, 208, t['names'][name], bold=True)
        s.text(x, 229, f'{h} H')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip([mistake, evenings, longest, lamps, build, coins, shapes, gases, road], t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
