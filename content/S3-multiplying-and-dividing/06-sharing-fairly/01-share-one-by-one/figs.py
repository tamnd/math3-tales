"""The pictures of S3 6.1: four goslings, twenty cabbage leaves, two attempts of Oliver and the five rounds of Alice.

GIVEN is what Oliver gives with his hands, MOVED and AGAIN are the heaps after he has moved leaves. The goose hisses if the heaps differ.
"""
import kit
from landing import CREAM, DARK, INK, RUST, WOOD
from market import cloth, gosling, hall, market_goose, table
from sheet import Sheet, both

LEAVES, BROOD = 20, 4
GIVEN, MOVED, AGAIN = [7, 6, 4, 3], [4, 6, 4, 6], [4, 4, 6, 6]
ROUNDS = LEAVES // BROOD

assert sum(GIVEN) == sum(MOVED) == sum(AGAIN) == LEAVES and len(GIVEN) == len(MOVED) == len(AGAIN) == BROOD
assert ROUNDS * BROOD == LEAVES and ROUNDS == 5
unfair = lambda heaps: len(set(heaps)) > 1
assert unfair(GIVEN) and unfair(MOVED) and unfair(AGAIN)
assert GIVEN[0] - MOVED[0] == MOVED[3] - GIVEN[3] == 3 and MOVED[1] - AGAIN[1] == AGAIN[2] - MOVED[2] == 2   # three leaves go, then two

PLACES = [200, 320, 440, 560]


def leaf(x, y, k=1.0, turn=0):
    """A cabbage leaf, 34 x 40 times k, with its middle at (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke-linejoin="round" stroke-linecap="round"><path d="M0 19 C-6 14 -11 15 -13 9 C-19 7 -16 0 -18 -4 C-17 -12 -11 -12 -8 -17 C-3 -21 3 -21 8 -17 C12 -13 17 -11 17 -4 '
            'C17 1 19 6 13 9 C11 15 6 14 0 19 Z" fill="#8fbf5f" stroke="#3d6b2e" stroke-width="2.2"/><path d="M0 22 V-12 M0 9 L-10 1 M0 9 L10 1 M0 -1 L-8 -9 M0 -1 L8 -9" fill="none" stroke="#e6f2c8" stroke-width="2.4"/></g>')


def child(i, x, y, k=1.0, look=-1):
    """One of the four goslings: with a curl, with spots, plain, and the smallest one."""
    k = k * (.8 if i == 3 else 1)
    mark = [f'<path d="M13 -51 q-9 -6 -4 -13 q7 -1 5 6" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>',
            '<path d="M-13 -21 h.1 M-4 -24 h.1 M-5 -15 h.1 M4 -17 h.1" stroke="#6f4323" stroke-width="5.4" stroke-linecap="round"/>', '', ''][i]
    return gosling(x, y, k, look) + f'<g transform="translate({x} {y}) scale({k * look} {k})">{mark}</g>'


def column(s, x, y, n, step=42, k=.95):
    """n leaves below each other on the floor, none on another."""
    for j in range(n):
        s.add(leaf(x, y + step * j, k, (-7, 6, -4, 8, -6, 5, -8)[j]))


def armful(x, y, k, look, rows):
    """The leaves that Alice still has, in rows on a board, so that a child can count them. rows: how many leaves in each row, from below."""
    wide = 18 * (rows[0] if rows else 4) + 10
    g = f'<path d="M{x + k * look * 3} {y - 45 * k} h{look * k * wide}" fill="none" stroke="{DARK}" stroke-width="{9 * k}" stroke-linecap="round"/><path d="M{x + k * look * 3} {y - 45 * k} h{look * k * wide}" fill="none" stroke="{WOOD}" stroke-width="{5.5 * k}" stroke-linecap="round"/>'
    for j, n in reversed(list(enumerate(rows))):
        g += ''.join(leaf(x + k * look * (16 + 18 * (i + (rows[0] - n) / 2)), y - k * (58 + 18 * j), .48 * k, (-8, 6)[(i + j) % 2]) for i in range(n))
    return g


def floor(s, ground):
    hall(s, ground, posts=(24,), behind=False)


TEXT = {
    'en': dict(wait='Four goslings stand before a table with a heap of cabbage leaves, and the goose stands beside them', given='Before the goslings lie seven, six, four and three leaves, and the goose hisses at Oliver',
               moved='Before the goslings lie four, six, four and six leaves, and the goose hisses', middle='Alice walks along the row. Two goslings have one leaf and two have none, and eighteen leaves still lie on Alice\'s board. The goose has her neck out',
               three='Three rows of leaves lie before the four goslings, the goose is quiet, and eight leaves still lie on Alice\'s board', all='Five rows of four leaves lie before the goslings, in straight rows', stalk='The goslings eat, and the goose has a cabbage stalk in her beak',
               home='Four plates stand on a cloth with two beans on each, and a bowl with the other beans'),
    'vi': dict(wait='Bốn chú ngỗng con đứng trước chiếc bàn có đống lá bắp cải, cô ngỗng đứng bên cạnh', given='Trước bốn chú ngỗng con có bảy lá, sáu lá, bốn lá và ba lá, cô ngỗng vươn cổ kêu Oliver',
               moved='Trước bốn chú ngỗng con có bốn lá, sáu lá, bốn lá và sáu lá, cô ngỗng vẫn kêu', middle='Alice đi dọc hàng ngỗng. Hai chú đã có một lá, hai chú chưa có lá nào. Trên tấm ván của Alice còn mười tám lá. Cô ngỗng vươn cổ',
               three='Ba hàng lá nằm trước bốn chú ngỗng con, cô ngỗng im lặng, trên tấm ván của Alice còn tám lá', all='Năm hàng lá, mỗi hàng bốn lá, nằm thẳng trước bốn chú ngỗng con', stalk='Bốn chú ngỗng con đang ăn, cô ngỗng ngậm chiếc cuống bắp cải',
               home='Trên khăn có bốn chiếc đĩa, mỗi đĩa hai hạt đậu, và một cái bát đựng chỗ đậu còn lại'),
}


def bean(x, y, k=1.0, turn=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M-13 2 C-14 -9 -4 -11 1 -7 C6 -11 15 -7 13 3 C11 11 -11 12 -13 2 Z" fill="#8a3b2c" stroke="#4d1d14" stroke-width="2"/>'
            '<path d="M-7 -3 q4 -3 7 -1" fill="none" stroke="#d99a86" stroke-width="2.4" stroke-linecap="round"/></g>')


def draw(lang, t, num):
    # 1: the heap on the table. It is a heap, and nobody has to count it
    s = Sheet(700, 360)
    floor(s, 250)
    s.add(kit.person('alice', 560, 262, 1, -1), kit.person('oliver', 640, 262, 1, -1))
    table(s, 360, 268, 250, 76)
    heap = [(-84, 0), (-50, -4), (-16, 1), (18, -3), (52, 0), (84, -2), (-67, -24), (-34, -27), (0, -24), (34, -27), (66, -24), (-82, -42), (-50, -50), (-18, -50), (16, -49), (48, -50), (-34, -73), (0, -74), (32, -72), (0, -95)]
    assert len(heap) == LEAVES
    for i, (a, b) in enumerate(heap):
        s.add(leaf(360 + a, 178 + b, .9, (i * 67) % 100 - 50))
    s.add(market_goose(110, 318, 1.2, 1), *[child(i, x, 340, 1.1, 1) for i, x in enumerate((215, 300, 385, 470))])
    s.save('01', lang, t['wait'])

    # 2 and 3: Oliver's handfuls, and the heaps after the first move
    for name, heaps, words in (('02', GIVEN, t['given']), ('03', MOVED, t['moved'])):
        s = Sheet(700, 530)
        floor(s, 170)
        s.add(kit.person('oliver', 645, 196, 1, -1, -20))
        for i, x in enumerate(PLACES):
            s.add(child(i, x, 196, 1))
            column(s, x - 8, 224, heaps[i], 45, .92)
        s.add(market_goose(78, 200, 1.05, 1, hiss=True))
        if name == '03':   # the way of the three leaves that he took from the first heap
            s.path(f'M{PLACES[0] + 20} 430 Q380 560 {PLACES[3] - 40} 440', stroke=CREAM, width=9, opacity=0)
            s.path(f'M{PLACES[0] + 20} 430 Q380 560 {PLACES[3] - 40} 440', stroke=RUST, width=4, opacity=0, extra='stroke-dasharray="1 9" stroke-linecap="round"')
            s.poly([(PLACES[3] - 28, 432), (PLACES[3] - 32, 454), (PLACES[3] - 50, 438)], fill=RUST, stroke=CREAM)
        s.save(name, lang, words)

    # 4: in the middle of the first round
    s = Sheet(700, 400)
    floor(s, 170)
    for i, x in enumerate(PLACES):
        s.add(child(i, x, 200, 1.05))
    s.add(leaf(PLACES[0] - 8, 240), leaf(PLACES[1] - 8, 240))
    rows = (6, 5, 4, 3)
    assert sum(rows) + 2 == LEAVES   # two goslings have a leaf
    s.add(kit.person('alice', 372, 386, 1.25, 1, -62), armful(372, 386, 1.25, 1, rows))
    s.add(market_goose(76, 206, 1.1, 1, hiss=True))
    s.save('04', lang, t['middle'])

    # 5 and 6: after three rounds, and after all five
    for name, rounds, words in (('05', 3, t['three']), ('06', ROUNDS, t['all'])):
        s = Sheet(700, 480 if rounds == 5 else 400)
        floor(s, 170)
        for i, x in enumerate(PLACES):
            s.add(child(i, x, 196, 1))
        rest = (4, 3, 1) if rounds < ROUNDS else ()
        assert sum(rest) + rounds * BROOD == LEAVES
        for j in range(rounds):
            y = 238 + 48 * j
            s.rect(150, y - 21, 460, 42, '#f3e3c0' if j % 2 else CREAM, opacity=.75, r=18)
            for i, x in enumerate(PLACES):
                s.add(leaf(x - 8, y, .95, (-7, 6, -4, 8, -6)[(i + j) % 5]))
        s.add(market_goose(78, 200, 1.05, 1), kit.person('alice', 645, 196, 1, -1, -62), armful(645, 196, 1, -1, rest))
        assert rounds * BROOD == (12 if name == '05' else LEAVES)
        s.save(name, lang, words)

    # 7: breakfast
    s = Sheet(700, 300)
    floor(s, 190)
    s.add(*[child(i, x, 252 + 12 * (i % 2), 1.1, 1) for i, x in enumerate((45, 155, 265, 370))])
    for i, x in enumerate((45, 155, 265, 370)):   # a leaf in each beak
        k = 1.1 * (.8 if i == 3 else 1)
        s.add(leaf(x + 46 * k, 252 + 12 * (i % 2) - 38 * k, .6, 70))
    x, y, k = 530, 262, 1.5
    s.add(f'<g transform="translate({x + 50 * k} {y - 90 * k}) rotate(8)"><path d="M-10 -12 L44 -8 Q56 0 44 9 L-10 12 Z" fill="#e9efc4" stroke="#6f8a3c" stroke-width="2.6"/><path d="M8 -10 l6 -15 M24 -9 l9 -13 M12 11 l7 13 M28 9 l9 12" stroke="#9fbf63" stroke-width="6" stroke-linecap="round"/></g>')
    s.add(market_goose(x, y, k, 1))
    s.save('07', lang, t['stalk'])

    # 8: at home, after two rounds
    s = Sheet(700, 300)
    cloth(s)
    spots = [(-22, -12, 20), (20, 12, -30), (-16, 22, 70), (22, -18, 10), (0, 0, 0)]
    for x, y in ((110, 82), (270, 82), (110, 220), (270, 220)):
        s.add(f'<circle cx="{x}" cy="{y}" r="58" fill="#fff" stroke="{DARK}" stroke-width="2.6"/><circle cx="{x}" cy="{y}" r="41" fill="none" stroke="#c9d3d6" stroke-width="2"/>')
        s.add(*[bean(x + a, y + b, 1, c) for a, b, c in spots[:2]])
    s.add(f'<circle cx="530" cy="150" r="112" fill="{WOOD}" stroke="{DARK}" stroke-width="3"/><circle cx="530" cy="150" r="95" fill="#8c623a" stroke="{DARK}" stroke-width="2"/>')
    rest = [(-54, -34), (-18, -40), (20, -36), (56, -30), (-60, 2), (-22, -4), (18, 0), (56, 6), (-44, 38), (-8, 34), (28, 38), (4, 68)]
    assert len(rest) + 2 * BROOD == LEAVES
    s.add(*[bean(530 + a, 150 + b, 1, (i * 47) % 90 - 45) for i, (a, b) in enumerate(rest)])
    s.save('08', lang, t['home'])


both(draw, TEXT)
