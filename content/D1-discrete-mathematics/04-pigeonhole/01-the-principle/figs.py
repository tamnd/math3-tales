"""The seven pictures of D1 4.1: the wall with nine holes, five attempts, nine ones, a cap, four arrangements, five pairs, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ATTEMPTS, NAMES, ODD, PAIRS, SIX

WOOD, STRAW, FEATHER = '#ead9b5', '#d9b65a', '#8fa3b5'
GURRISK = ('edmund', dict(h=108, coat='#8a6a4a', hair='#b9b4aa'))
TEXT = {
    'en': dict(
        rule=('In each hole', 'at most', 'one pigeon.'), attempt='Attempt {}', wall='in the wall: at most 9', birds='pigeons: 10', cap='not in a hole',
        ways=['one pair', 'three pairs', 'three in one', 'all in one'], full='full pair', six='six numbers', five='five numbers',
        road=[('Count the things', 'ten pigeons'), ('Count the holes', 'nine holes'), ('Check two things', 'more things, all in holes'),
              ('Some hole is shared', 'at least two in it'), ('Which one?', 'it does not say'), ('Other holes', 'months, pairs, hairs')],
        titles=['Gurrisk stands beside a wooden wall with nine holes, numbered 1 to 9. Ten pigeons with their names sit on a rail, and a letter says: in each hole at most one pigeon',
                'Five small walls with the numbers of pigeons in their holes. In each attempt at least one hole has two or more',
                'Nine holes with at most one pigeon each make at most nine. The tenth pigeon has no hole of its own',
                'Each of the nine holes has one pigeon. Oliver stands beside the wall and the tenth pigeon, Juno, sits on his cap',
                'Four walls with ten pigeons: one hole with two, three holes with two, one hole with three, and all ten in one hole',
                'The numbers 1 to 10 in five pairs. With 1, 3, 4, 6, 8 and 10 the pair 3 and 4 is full. With 1, 3, 5, 7 and 9 no pair is full',
                'Six boxes: count the things, count the holes, check two things, some hole is shared, it does not say which one, other holes']),
    'vi': dict(
        rule=('Mỗi ô chuồng', 'không được', 'quá một con.'), attempt='Lần {}', wall='trong tường: nhiều nhất 9', birds='bồ câu: 10', cap='không ở trong ô',
        ways=['một ô có hai', 'ba ô có hai', 'một ô có ba', 'mười con một ô'], full='cặp đủ đôi', six='sáu số', five='năm số',
        road=[('Đếm số vật', 'mười con bồ câu'), ('Đếm số ô', 'chín ô chuồng'), ('Kiểm tra hai điều', 'nhiều hơn, đều trong ô'),
              ('Có ô phải ở chung', 'ít nhất hai vật'), ('Là ô nào?', 'nguyên lý không nói'), ('Những ô khác', 'tháng, cặp số, sợi tóc')],
        titles=['Ông Gurrisk đứng cạnh bức tường gỗ có chín ô chuồng, đánh số từ 1 đến 9. Mười chú bồ câu có tên đậu trên lan can, và lá thư viết: mỗi ô chuồng không được quá một con',
                'Năm bức tường nhỏ ghi số bồ câu trong từng ô. Lần nào cũng có ít nhất một ô chứa hai con trở lên',
                'Chín ô, mỗi ô nhiều nhất một con, thì có nhiều nhất chín con. Con thứ mười không có ô riêng',
                'Mỗi ô trong chín ô có một con bồ câu. Oliver đứng cạnh tường và con thứ mười, Juno, đậu trên mũ cậu',
                'Bốn bức tường với mười con bồ câu: một ô có hai con, ba ô có hai con, một ô có ba con, và cả mười con trong một ô',
                'Các số từ 1 đến 10 xếp thành năm cặp. Với 1, 3, 4, 6, 8 và 10 thì cặp 3 và 4 đủ đôi. Với 1, 3, 5, 7 và 9 thì không cặp nào đủ đôi',
                'Sáu khung: đếm số vật, đếm số ô, kiểm tra hai điều, có ô phải ở chung, nguyên lý không nói ô nào, những ô khác']),
}


def pigeon(s, x, y, k=1.0, colour=FEATHER, look=1):
    """A pigeon that stands at (x, y)."""
    s.add(f'<g transform="translate({x} {y}) scale({k * look} {k})"><path d="M-3 -6V0M4 -6V0" stroke="{ORANGE}" stroke-width="2"/>'
          f'<path d="M-15 -14 L-31 -9 L-28 -18 Z" fill="{colour}" stroke="{INK}"/><ellipse cx="0" cy="-15" rx="17" ry="11" fill="{colour}" stroke="{INK}"/>'
          f'<path d="M-13 -16 Q0 -26 7 -13 Q-3 -7 -13 -16Z" fill="#fff" fill-opacity=".45" stroke="{INK}" stroke-width=".8"/>'
          f'<path d="M21 -31 l9 3 l-9 3 Z" fill="{STRAW}" stroke="{INK}" stroke-width=".8"/><circle cx="15" cy="-28" r="8" fill="{colour}" stroke="{INK}"/><circle cx="17" cy="-29.5" r="1.5" fill="{INK}"/></g>')


def wall(s, x, y, u, inside):
    """The wall with its corner at (x, y) and holes of the width u. inside(k, cx, cy) draws what is in hole k."""
    s.rect(x, y, 3 * u + 16, 3 * u + 16, WOOD, INK, 1.6, r=6)
    for k in range(9):
        cx, cy = x + 8 + u * (k % 3 + .5), y + 8 + u * (k // 3 + .5)
        inside(k, cx, cy)


def counts(s, x, y, u, row):
    def one(k, cx, cy):
        n = row[k]
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{u * .4:.1f}" fill="{ORANGE if n > 1 else "#fff"}" fill-opacity="{1 if n > 1 else .9}" stroke="{INK}" stroke-width="1.3"/>')
        s.text(cx, cy + 6, n, '#fff' if n > 1 else INK if n else GREY, bold=n > 1)
    wall(s, x, y, u, one)


def rail(t, num):
    s = Sheet(700, 380)

    def one(k, cx, cy):
        s.dot(cx, cy, '#5a4632', 24)
        s.text(cx - 28, cy - 20, k + 1, size=14)
    wall(s, 250, 16, 68, one)
    s.add(kit.person(GURRISK, 180, 234, 1.25, 1))
    s.rect(500, 40, 170, 104, '#fff', INK, 1.4, r=4)
    for i, words in enumerate(t['rule']):
        s.text(585, 72 + i * 25, words, size=17, italic=True)
    s.line(20, 332, 680, 332, '#a07b4a', 6)
    for i, name in enumerate(NAMES):
        x = 52 + i * 66
        pigeon(s, x, 330, 1.02, look=1 if i < 5 else -1)
        s.text(x, 360, name, size=15)
    return s


def five(t, num):
    s = Sheet(700, 180)
    for i, row in enumerate(ATTEMPTS):
        x = 14 + i * 137
        s.text(x + 61, 26, t['attempt'].format(i + 1), bold=True)
        counts(s, x, 40, 35.5, row)
    return s


def ones(t, num):
    s = Sheet(700, 230)
    for k in range(9):
        x = 20 + k * 58
        s.rect(x, 50, 52, 60, WOOD, INK, 1.4, r=5)
        pigeon(s, x + 24, 98, .8)
        s.text(x + 26, 38, 1, bold=True)
        if k < 8:
            s.text(x + 55, 38, '+')
    s.rect(566, 50, 114, 60, 'none', ORANGE, 2, r=5)
    pigeon(s, 623, 98, .9, '#e9a15f')
    s.text(623, 38, '?', ORANGE, bold=True, size=20)
    s.size(20, 132, 536, 132, t['wall'])
    s.size(20, 176, 680, 176, t['birds'])
    return s


def cap(t, num):
    s = Sheet(700, 300)

    def one(k, cx, cy):
        s.dot(cx, cy, '#f7efe0', 31)
        s.ring(cx, cy, 31, colour=INK, dash='')
        pigeon(s, cx - 2, cy + 17, .95)
        s.text(cx - 34, cy - 24, k + 1, size=14)
    wall(s, 110, 20, 82, one)
    x, y, k = 500, 288, 1.55
    s.add(kit.person('oliver', x, y, k, -1, 20))
    s.add(f'<g transform="translate({x} {y}) scale({k})"><path d="M-17 -111 C-18 -128 16 -128 17 -111 Z" fill="#7a3b2e" stroke="{INK}"/><path d="M-26 -110 H14" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></g>')
    pigeon(s, x, y - 122 * k + 2, 1.05, '#e9a15f', -1)
    s.text(x + 44, y - 122 * k - 14, 'Juno', at='start', bold=True)
    s.text(x + 44, y - 122 * k + 6, t['cap'], at='start', size=15)
    return s


def four(t, num):
    s = Sheet(700, 200)
    rows = ([1, 1, 1, 1, 1, 2, 1, 1, 1], [2, 0, 1, 2, 1, 1, 0, 2, 1], [1, 1, 0, 1, 3, 1, 1, 1, 1], [0, 0, 0, 0, 10, 0, 0, 0, 0])
    for i, row in enumerate(rows):
        assert sum(row) == 10
        x = 22 + i * 170
        counts(s, x, 14, 43, row)
        s.text(x + 73, 184, t['ways'][i])
    return s


def pairs(t, num):
    s = Sheet(700, 250)
    for row, (chosen, name) in enumerate(((SIX, t['six']), (ODD, t['five']))):
        y = 34 + row * 116
        s.text(14, y + 41, name, at='start', bold=True)
        for i, pair in enumerate(PAIRS):
            x, full = 138 + i * 112, set(pair) <= set(chosen)
            s.rect(x, y, 102, 70, WOOD, ORANGE if full else INK, 3.5 if full else 1.4, r=8)
            for j, n in enumerate(pair):
                cx, on = x + 27 + j * 48, n in chosen
                dash = '' if on else ' stroke-dasharray="4 4"'
                s.add(f'<circle cx="{cx}" cy="{y + 35}" r="19" fill="{BLUE if on else "#fff"}" stroke="{BLUE if on else GREY}" stroke-width="1.6"{dash}/>')
                s.text(cx, y + 41, n, '#fff' if on else GREY, bold=on)
            if full:
                s.text(x + 51, y - 9, t['full'], size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((rail, five, ones, cap, four, pairs, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
