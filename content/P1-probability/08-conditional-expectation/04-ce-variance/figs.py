"""The seven pictures of P1 8.4: the rake and the saw, one distance in two steps, the five steps of the loam, the squares of the soils, two orchards, the old trees, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import ALL, SOILS, TREES, G, raked, squares

GREEN, BARK = '#5b8a3c', '#7a4a2b'
GROUND = {'sand': '#ecd9a0', 'clay': '#d9a587', 'loam': '#b79b7c'}
MAN = ('edmund', dict(coat='#55753a', hair='#8d8a86'))
TEXT = {
    'en': dict(soil=dict(sand='sand', clay='clay', loam='loam'), rake='The rake: mix the soils', saw='The saw: treat the trees', all='mean of all: 4', own='mean of the loam: 7', tree='this tree: 9',
               one='to the soil: 3', two='to the tree: 2', whole='altogether: 5', inside='inside', between='between', mixed='mixed', from4='steps from the mean of the loam', zero='sum of the steps: 0', squares='sum of the squares',
               now='now: 5.5', raked='all soils alike: 1', sawn='all trees of a soil alike: 4.5', young='18 young trees', old='2 old trees', v='variance {}',
               road=[('Uneven trees', 'variance 5.5'), ('Two steps', 'to the soil, to the tree'), ('Squares', 'the cross products go'), ('Between', '4.5'), ('Inside', '1 on average'), ('What a word brings', 'less spread on average')],
               titles=['The gardener between a rake and a saw. Behind the rake three soils flow into one, behind the saw two trees get the same height',
                       'A number line. From 4 it is 3 steps to the mean of the loam at 7, and 2 more to the tree with 9 baskets',
                       'The five trees of the loam lie 2 below, 1 below, on, 1 above and 2 above the mean 7. The steps add up to 0',
                       'Three bars for the sums of the squares. Sand has 40 between and 6 inside, clay 5 and 4, loam 45 and 10',
                       'Dots for the trees of three orchards: as it is now, with all soils alike, and with all trees of a soil alike. The variances are 5.5, 1 and 4.5',
                       'Eighteen young trees with 5 baskets each and two old trees with 0 and 10. The variance of the young ones is 0, that of the old ones 25',
                       'The road of the tale in six steps, from uneven trees to what a word brings on average']),
    'vi': dict(soil=dict(sand='đất cát', clay='đất sét', loam='đất thịt'), rake='Cái cào: trộn các loại đất', saw='Cái cưa: sửa từng cây', all='trung bình chung: 4', own='trung bình đất thịt: 7', tree='cây này: 9',
               one='đến loại đất: 3', two='đến cây: 2', whole='cả quãng: 5', inside='trong từng nhóm', between='giữa các nhóm', mixed='đã trộn', from4='các bước tính từ trung bình đất thịt', zero='tổng các bước: 0', squares='tổng các bình phương',
               now='bây giờ: 5,5', raked='các loại đất như nhau: 1', sawn='các cây cùng đất như nhau: 4,5', young='18 cây non', old='2 cây già', v='phương sai {}',
               road=[('Cây không đều', 'phương sai 5,5'), ('Đi hai bước', 'đến đất, rồi đến cây'), ('Bình phương', 'các tích chéo mất đi'), ('Giữa các nhóm', '4,5'), ('Trong từng nhóm', 'trung bình là 1'), ('Lời mách đáng giá', 'trung bình 4,5')],
               titles=['Bác làm vườn đứng giữa cái cào và cái cưa. Phía cái cào, ba loại đất trộn làm một. Phía cái cưa, hai cây được sửa cho bằng nhau',
                       'Một trục số. Từ 4 đến trung bình đất thịt ở 7 là 3 bước, thêm 2 bước nữa đến cây có 9 giỏ',
                       'Năm cây đất thịt thấp hơn trung bình 7 là 2, thấp hơn 1, bằng đúng, cao hơn 1 và cao hơn 2. Các bước cộng lại bằng 0',
                       'Ba cột cho tổng các bình phương. Đất cát có 40 giữa các nhóm và 6 trong nhóm, đất sét 5 và 4, đất thịt 45 và 10',
                       'Các chấm là cây trong ba khu vườn: như bây giờ, khi các loại đất như nhau, và khi các cây cùng đất như nhau. Phương sai là 5,5, 1 và 4,5',
                       'Mười tám cây non mỗi cây 5 giỏ và hai cây già có 0 và 10 giỏ. Phương sai của cây non là 0, của cây già là 25',
                       'Sáu bước của câu chuyện, từ những cây không đều đến giá trị trung bình của một lời mách']),
}


def tree(s, x, y, k, n=None):
    s.rect(x - 3 * k, y - 16 * k, 6 * k, 18 * k, BARK)
    s.add(f'<circle cx="{x}" cy="{y - 32 * k:.1f}" r="{20 * k:.1f}" fill="{GREEN}" stroke="{INK}" stroke-width="1.3"/>')
    if n is not None:
        s.text(x, y - 32 * k + 6, n, '#fff', size=17, bold=True)


def tools(t, num):
    s = Sheet(700, 270)
    s.text(150, 32, t['rake'], bold=True)
    s.text(548, 32, t['saw'], bold=True)
    for i, soil in enumerate(SOILS):
        s.rect(24 + 60 * i, 196, 60, 44, GROUND[soil], INK, 1.2)
        s.text(54 + 60 * i, 232, t['soil'][soil], size=14)
    s.poly([(204, 196), (264, 196), (264, 240), (204, 240)], '#c4a878', INK, 1.2)
    s.text(234, 232, t['mixed'], size=14)
    s.line(98, 190, 170, 80, BARK, 6)                               # the rake
    s.line(76, 178, 120, 206, INK, 6)
    for k in range(5):
        s.line(78 + 10 * k, 180 + 6.4 * k, 74 + 10 * k, 190 + 6.4 * k, INK, 3)
    s.arrow(150, 178, 232, 178, GREY, 2.5)
    s.add(kit.person(MAN, 350, 246, 1.05, 1, -20), kit.cat(414, 246, .6))
    s.add('<ellipse cx="350" cy="116" rx="34" ry="7" fill="#d9b65a" stroke="#3b3a36"/><path d="M332 114q2 -20 18 -20t18 20z" fill="#d9b65a" stroke="#3b3a36"/>')
    tree(s, 490, 240, 1.0)
    tree(s, 560, 240, 2.1)
    s.line(512, 182, 612, 150, INK, 2, '6 5')
    s.poly([(610, 142), (678, 112), (684, 126), (616, 158)], '#c9ccd0', INK, 1.4)       # the saw
    s.rect(676, 104, 18, 28, BARK, INK, 1.2, r=4)
    s.line(20, 246, 684, 246, GREY, 1.6)
    return s


def steps(t, num):
    s = Sheet(700, 250)
    x0, u, y = 30, 70, 150

    def X(v):
        return x0 + v * u
    s.line(X(0), y, X(9.4), y, INK, 2)
    for v in range(10):
        s.line(X(v), y - 5, X(v), y + 5, INK, 1.5)
        s.text(X(v), y + 25, v, size=15)
    for v in TREES['loam']:
        s.dot(X(v), y, '#b79b7c', 8)
    s.dot(X(9), y, GREEN, 9)
    s.arrow(X(4), 104, X(7), 104, BLUE, 4)
    s.arrow(X(7), 104, X(9), 104, ORANGE, 4)
    s.text(X(5.5), 92, t['one'], BLUE, bold=True)
    s.text(X(8), 92, t['two'], ORANGE, bold=True)
    s.size(X(4), 48, X(9), 48, '')
    s.text(X(6.5), 36, t['whole'], bold=True)
    for v, words, at, xx in ((4, t['all'], 'middle', X(4)), (7, t['own'], 'middle', X(6.75)), (9, t['tree'], 'end', 694)):
        s.line(X(v), y + 32, X(v), y + 52, GREY, 1.5)
        s.text(xx, y + 70, words, size=15, at=at)
    return s


def five(t, num):
    s = Sheet(700, 280)
    y, u = 150, 38
    s.text(350, 28, t['from4'], bold=True)
    s.line(60, y, 640, y, INK, 2)
    s.text(52, y + 5, 7, at='end', bold=True)
    for k, v in enumerate(TREES['loam']):
        x, d = 120 + 115 * k, v - 7
        if d:
            s.arrow(x, y, x, y - d * u, ORANGE if d > 0 else BLUE, 7, head=16)
        s.dot(x, y - d * u - (10 if d > 0 else -10 if d < 0 else 0), GREEN, 8)
        s.text(x + 18, y - d * u / 2 + (22 if d == 0 else 6), num(d, sign=True), at='start', bold=True)
        s.text(x - 16, y - d * u - (5 if d > 0 else -16 if d < 0 else 10), v, at='end', size=15)
    s.text(350, 268, t['zero'], bold=True)
    return s


def bars(t, num):
    s = Sheet(700, 270)
    s.text(24, 28, t['squares'], at='start', bold=True)
    for x, words, colour in ((330, t['between'], BLUE), (480, t['inside'], ORANGE)):
        s.rect(x, 14, 22, 18, colour, INK, 1, opacity=.75)
        s.text(x + 30, 28, words, at='start', size=15)
    for k, soil in enumerate(SOILS):
        total, b, i = squares(soil)
        y, x0, u = 58 + 68 * k, 120, 9.3
        s.text(106, y + 30, t['soil'][soil], at='end', bold=True)
        s.rect(x0, y, b * u, 46, BLUE, INK, 1.4, opacity=.75)
        s.rect(x0 + b * u, y, i * u, 46, ORANGE, INK, 1.4, opacity=.75)
        s.text(x0 + b * u / 2, y + 30, b, '#fff', size=18, bold=True)
        s.text(x0 + b * u + i * u / 2, y + 30, i, INK, size=18, bold=True)
        s.text(x0 + total * u + 12, y + 30, total, at='start', bold=True)
    return s


def futures(t, num):
    s = Sheet(700, 400)
    x0, u = 60, 62
    sets = ((t['now'], TREES), (t['raked'], raked()), (t['sawn'], {k: [G[k]] * len(TREES[k]) for k in SOILS}))
    for r, (words, trees) in enumerate(sets):
        y = 110 + 126 * r
        s.text(684, y - 78, words, at='end', bold=True)
        s.line(x0 + u * .5, y, x0 + u * 9.6, y, INK, 2)
        seen = {}
        for soil in SOILS:
            for v in trees[soil]:
                v = float(v)
                k = seen[v] = seen.get(v, 0) + 1
                c, h = (k - 1) % 3, (k - 1) // 3
                s.add(f'<circle cx="{x0 + v * u + (c - 1) * 15:.1f}" cy="{y - 10 - 15 * h}" r="7" fill="{GROUND[soil]}" stroke="{INK}" stroke-width="1.2"/>')
        for v in range(1, 10):
            s.text(x0 + v * u, y + 18, v, size=14)
        s.poly([(x0 + 4 * u, y + 22), (x0 + 4 * u - 8, y + 34), (x0 + 4 * u + 8, y + 34)], INK)
    assert len(ALL) == 20
    return s


def olds(t, num):
    s = Sheet(700, 270)
    s.rect(16, 44, 440, 170, PALE, r=8)
    s.rect(476, 44, 208, 170, PALE, r=8)
    s.text(236, 30, t['young'], bold=True)
    s.text(580, 30, t['old'], bold=True)
    for i in range(18):
        tree(s, 44 + 48 * (i % 9), 118 + 76 * (i // 9), .95, 5)
    tree(s, 530, 190, 1.6, 0)
    tree(s, 626, 190, 1.6, 10)
    s.text(236, 246, t['v'].format(0), BLUE, bold=True)
    s.text(580, 246, t['v'].format(25), ORANGE, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((tools, steps, five, bars, futures, olds, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
