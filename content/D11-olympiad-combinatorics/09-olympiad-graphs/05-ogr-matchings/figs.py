"""The seven pictures of D11 9.5: the cards, the two sides and the timetable, drawn from sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CASES, HAND, LESSONS, hours, lay, net, unseen

ROPE, GREEN, FELT = '#a8763e', '#2c8a63', '#cfe0d2'
TEXT = {
    'en': dict(hands='hands', pairs='ordered pairs', ten='10 hands', six='60 ropes', least='at least 10 pairs', each='6 ropes each', most='at most 6 each', rest='remainder', place='place',
               open='open cards', row='the six cards that Alice does not see', larger='larger card left: the later place',
               who=dict(M='Magnus', B='baker', G='gardener', T='tailor'), teach='trainers and pupils', hour='hour',
               road=[('Two orders', 'for six cards'), ('Hands and pairs', '56 on each side'), ('Six ropes each', 'so a plan exists'),
                     ('A rule', 'with remainders by 3'), ('Place 2 or place 5', 'the order says which'), ('Nine cards', '84 hands, 72 pairs')],
               titles=['Magnus sits behind a table with a scarf over his face. One card lies face down, next to it lie a 5 and a 2. Alice points at the hidden card',
                       'The cards 2, 5 and 7, and a net: six hands on the left, six ordered pairs on the right, eleven ropes',
                       'A group of ten hands sends 60 ropes to a group of ordered pairs, each of which takes at most six',
                       'Three rows of eight cards with two open cards taken out, and next to them the rows of six with the hidden card marked',
                       'The open cards 5 and 2, and the row 1, 3, 4, 6, 7, 8 with the places 2 and 5 marked. The arrow points at the 7',
                       'Left four trainers and four pupils with twelve ropes in three patterns. Right the same ropes hour by hour, four in each hour',
                       'Six steps: two orders, hands and pairs, six ropes each, a rule, place 2 or 5, nine cards']),
    'vi': dict(hands='bộ ba', pairs='cặp có thứ tự', ten='10 bộ ba', six='60 sợi dây', least='ít nhất 10 cặp', each='mỗi bộ 6 sợi', most='mỗi cặp nhiều nhất 6', rest='dư', place='chỗ',
               open='hai lá ngửa', row='sáu lá Alice không thấy', larger='lá lớn bên trái: chỗ đứng sau',
               who=dict(M='Magnus', B='bác làm bánh', G='bác làm vườn', T='bác thợ may'), teach='người dạy và người học', hour='giờ',
               road=[('Hai thứ tự', 'cho sáu lá bài'), ('Bộ ba và cặp', 'mỗi bên 56'), ('Mỗi cọc sáu sợi', 'nên có kế hoạch'),
                     ('Một quy tắc', 'dùng số dư khi chia 3'), ('Chỗ 2 hay chỗ 5', 'thứ tự cho biết'), ('Chín lá bài', '84 bộ ba, 72 cặp')],
               titles=['Magnus ngồi sau bàn, khăn che kín mặt. Một lá bài úp, bên cạnh là lá 5 và lá 2. Alice chỉ vào lá úp',
                       'Các lá 2, 5, 7 và một tấm lưới: sáu bộ ba bên trái, sáu cặp có thứ tự bên phải, mười một sợi dây',
                       'Một nhóm mười bộ ba có 60 sợi dây đi sang một nhóm cặp có thứ tự, mỗi cặp nhận nhiều nhất sáu sợi',
                       'Ba hàng tám lá bài đã lấy đi hai lá ngửa, bên cạnh là hàng sáu lá có đánh dấu lá úp',
                       'Hai lá ngửa 5 và 2, hàng 1, 3, 4, 6, 7, 8 với chỗ 2 và chỗ 5 được đánh dấu. Mũi tên chỉ vào lá 7',
                       'Bên trái là bốn người dạy và bốn người học với mười hai sợi dây vẽ theo ba kiểu. Bên phải là các sợi dây ấy theo từng giờ, mỗi giờ bốn sợi',
                       'Sáu bước: hai thứ tự, bộ ba và cặp, mỗi cọc sáu sợi, một quy tắc, chỗ 2 hay chỗ 5, chín lá bài']),
}


def card(s, x, y, n=None, w=44, h=62, edge=INK, width=1.5, fill='#fff'):
    """A card with its number and hearts, or its back. (x, y) is the middle."""
    s.rect(x - w / 2, y - h / 2, w, h, fill if n is not None else '#7d94b5', edge, width, 5)
    if n is None:
        s.rect(x - w / 2 + 5, y - h / 2 + 5, w - 10, h - 10, 'none', '#fff', 1.5, 3)
        return
    s.text(x, y + 7 if h > 50 else y + 6, n, '#b02a30', size=22 if h > 50 else 17, bold=True)


def table(t, num):
    s = Sheet(700, 290)
    s.add(kit.person('magnus', 190, 262, 1.1, 1, 15))
    s.path('M172 103Q191 112 217 102L216 126Q192 142 170 126Z', '#4d7ba8', INK, 1.5)
    s.path('M172 122L164 170L178 172L184 130Z', '#4d7ba8', INK, 1.5)
    s.rect(150, 196, 350, 18, FELT, INK, 1.5, 4)
    s.rect(162, 214, 326, 58, '#e4eee6', INK, 1.5)
    for x, n in ((290, None), (372, 5), (426, 2)):
        card(s, x, 163, n)
    s.text(290, 122, '?', ORANGE, size=22, bold=True)
    s.add(kit.person('alice', 570, 272, 1.15, -1, 20))
    s.add(kit.cat(630, 272, .75))
    s.line(60, 273, 680, 273, GREY, 1.5)
    return s


def sides(t, num):
    s = Sheet(700, 340)
    for i, n in enumerate(HAND):
        card(s, 60 + 50 * i, 190, n)
    ropes = net(8)
    pairs = ropes[HAND]
    left = [h for h in ropes if (5, 2) in ropes[h]]
    a = {h: (330, 78 + 46 * i) for i, h in enumerate(left)}
    b = {p: (590, 78 + 46 * i) for i, p in enumerate(pairs)}
    for h in left:
        for p in pairs:
            if p in ropes[h]:
                s.line(a[h][0] + 42, a[h][1], b[p][0] - 30, b[p][1], BLUE if h == HAND else ROPE, 3 if h == HAND else 2, '' if h == HAND else '7 5')
    for h, (x, y) in a.items():
        s.rect(x - 42, y - 16, 84, 32, '#dbe7f5' if h == HAND else SAND, BLUE if h == HAND else INK, 1.5, 16)
        s.text(x, y + 6, '  '.join(map(str, h)), size=16, bold=h == HAND)
    for p, (x, y) in b.items():
        s.rect(x - 30, y - 16, 28, 32, '#fff', INK, 1.5, 4)
        s.rect(x + 2, y - 16, 28, 32, '#fff', INK, 1.5, 4)
        s.text(x - 16, y + 6, p[0], '#b02a30', size=17, bold=True)
        s.text(x + 16, y + 6, p[1], '#b02a30', size=17, bold=True)
    s.text(330, 40, t['hands'], size=16, bold=True)
    s.text(590, 40, t['pairs'], size=16, bold=True)
    return s


def group(t, num):
    s = Sheet(700, 290)
    s.rect(60, 56, 120, 190, '#dbe7f5', BLUE, 2, 20)
    s.rect(520, 56, 120, 190, SAND, ORANGE, 2, 20)
    spots = [(95 + 50 * (i % 2), 82 + 35 * (i // 2)) for i in range(10)]
    other = [(555 + 50 * (i % 2), 76 + 30 * (i // 2)) for i in range(12)]
    for i, p in enumerate(spots):
        for k in range(6):
            q = other[(2 * i + 5 * k) % 12]
            s.line(*p, *q, '#cbb491', 1.2)
    for p in spots:
        s.dot(*p, BLUE, 9)
    for p in other:
        s.dot(*p, ORANGE, 9)
    s.rect(290, 132, 120, 34, '#fff', INK, 1.5, 6)
    s.text(350, 155, t['six'], size=16, bold=True)
    s.text(120, 36, t['ten'], BLUE, size=16, bold=True)
    s.text(580, 36, t['least'], ORANGE, size=16, bold=True)
    s.text(120, 272, t['each'], BLUE, size=15)
    s.text(580, 272, t['most'], ORANGE, size=15)
    return s


def forward(t, num):
    s = Sheet(700, 350)
    for i, h in enumerate(CASES):
        y = 76 + 106 * i
        hidden, pair = lay(h)
        s.text(20, y - 38, f"{' + '.join(map(str, h))} = {sum(h)},  {t['rest']} {sum(h) % 3}", at='start', size=16, bold=True)
        for n in range(1, 9):
            x = 36 + 42 * (n - 1)
            if n in pair:
                s.rect(x - 16, y - 24, 32, 48, 'none', GREY, 1.5, 4)
                s.text(x, y + 6, n, '#b9b9b9', size=17)
            else:
                card(s, x, y, n, 32, 48, BLUE if n == hidden else INK, 3.5 if n == hidden else 1.5, '#dbe7f5' if n == hidden else '#fff')
        s.arrow(364, y, 404, y, GREY, 3)
        for p, n in enumerate(unseen(*pair)):
            x = 440 + 46 * p
            card(s, x, y, n, 32, 48, BLUE if n == hidden else INK, 3.5 if n == hidden else 1.5, '#dbe7f5' if n == hidden else '#fff')
            s.text(x, y + 42, p + 1, BLUE if n == hidden else GREY, size=15, bold=n == hidden)
    s.text(555, 38, f"{t['place']} 1, 2, 3, 4, 5, 6", GREY, size=15)
    return s


def think(t, num):
    s = Sheet(700, 290)
    hidden, pair = lay(HAND)
    for x, n in zip((70, 126), pair, strict=True):
        card(s, x, 140, n)
    s.text(98, 88, t['open'], size=16, bold=True)
    s.text(98, 206, f'{pair[0]} + {pair[1]} = {sum(pair)}', size=17, bold=True)
    s.text(455, 48, t['row'], size=16, bold=True)
    for p, n in enumerate(unseen(*pair), 1):
        x, ok = 265 + 76 * (p - 1), (p + sum(pair)) % 3 == 0
        card(s, x, 140, n, edge=ORANGE if ok else INK, width=4 if ok else 1.5)
        s.text(x, 92, f"{t['place']} {p}", ORANGE if ok else GREY, size=15, bold=ok)
        if ok:
            s.text(x, 198, f'{p} + {sum(pair)} = {p + sum(pair)}', ORANGE, size=15, bold=True)
        if n == hidden:
            s.arrow(x, 246, x, 208, BLUE, 4)
            s.text(x, 272, t['larger'], BLUE, size=16, bold=True)
    return s


STYLES = ((BLUE, ''), (ORANGE, '9 5'), (GREEN, '2 5'))


def lessons(t, num):
    s = Sheet(700, 290)
    plan = hours()
    assert sum(len(m) for m in plan) == sum(len(v) for v in LESSONS.values())

    def side(x, gap, rounds, names=False):
        for k in rounds:
            for a, b in plan[k].items():
                s.line(x, 84 + 50 * 'MBGT'.index(a), x + gap, 84 + 50 * (int(b) - 1), STYLES[k][0], 4, STYLES[k][1])
        for i, a in enumerate('MBGT'):
            s.dot(x, 84 + 50 * i, INK, 11)
            s.dot(x + gap, 84 + 50 * i, INK, 13, i + 1)
            if names:
                s.text(x - 20, 89 + 50 * i, t['who'][a], at='end', size=15)
            else:
                s.text(x - 16, 89 + 50 * i, t['who'][a][0].upper() if t['hour'] == 'hour' else 'MBVT'[i], GREY, 'end', 14)
    side(135, 110, (0, 1, 2), True)
    for k in range(3):
        side(318 + 140 * k, 78, (k,))
        s.text(357 + 140 * k, 40, f"{t['hour']} {k + 1}", STYLES[k][0], size=16, bold=True)
    s.text(150, 40, t['teach'], size=16, bold=True)
    s.line(276, 30, 276, 262, PALE, 2)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, f in enumerate((table, sides, group, forward, think, lessons, road)):
        f(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
