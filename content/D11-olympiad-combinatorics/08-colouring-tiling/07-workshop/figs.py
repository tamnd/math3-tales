"""The pictures of the workshop of D11 8. Floors, boards, jumps and hooks are the data of sums.py."""
from sheet import BLUE, INK, ORANGE, Sheet, both
from sums import ASIDE, MORE, PAIR, ROOM, STRIPS, black, boards, floor, hooks, jump

WOOD, DARK, IRON, COIN, NEXT, HOOKS = '#e6c48f', '#b4bcc6', '#59606b', '#f0b429', '#a8642a', ('#e6c48f', '#f3e3c3')
TEXT = {
    'en': dict(row='row', column='column', helper='helper', strip='strip', free='free', steps=['before', 'jump 1', 'jump 2', 'jump 3'],
               sizes=['five hooks and a coin', 'eight hooks and a coin'], room='floor C', strips='five strips, in this order', more='eight strips, in this order', places=['corner', 'edge', 'middle'],
               titles=['Three chessboards of six by six squares: two posts on white squares, two posts side by side, and four posts round a small room in a corner',
                       'A chessboard of six by six squares with two iron posts on wheels in opposite corners',
                       'Four pictures of a strip of three coins with a helper beside its end. After three jumps only the helper is left',
                       'A floor of four by four squares and a floor of five by five squares with a coin in the corner, and a cardboard hook between them',
                       'On the left the floor with four posts is covered. On the right sixteen coins are divided in five strips, and below twenty-five coins in eight strips. One coin is left each time',
                       'Three floors of five by five squares, each with eight hooks and a coin',
                       'A wooden knight in the middle of five by five squares, with a string to each of eight squares']),
    'vi': dict(row='hàng', column='cột', helper='đồng phụ', strip='dải', free='trống', steps=['lúc đầu', 'cú nhảy 1', 'cú nhảy 2', 'cú nhảy 3'],
               sizes=['năm miếng và một đồng xu', 'tám miếng và một đồng xu'], room='sàn C', strips='năm dải, theo thứ tự này', more='tám dải, theo thứ tự này', places=['góc', 'mép', 'chính giữa'],
               titles=['Ba bàn cờ sáu hàng sáu cột: hai trụ sắt ở ô trắng, hai trụ sắt cạnh nhau, và bốn trụ sắt quanh một căn phòng nhỏ trong góc',
                       'Bàn cờ sáu hàng sáu cột với hai trụ sắt có bánh xe ở hai góc đối nhau',
                       'Bốn hình vẽ một dải ba đồng xu có đồng phụ bên một đầu. Sau ba cú nhảy chỉ còn đồng phụ',
                       'Mặt sàn bốn hàng bốn cột và mặt sàn năm hàng năm cột có đồng xu ở góc, ở giữa là một miếng hình móc bằng bìa',
                       'Bên trái là mặt sàn có bốn trụ sắt đã lát kín. Bên phải là mười sáu đồng xu chia thành năm dải, bên dưới là hai mươi lăm đồng chia thành tám dải. Lần nào cũng còn lại một đồng',
                       'Ba mặt sàn năm hàng năm cột, mỗi sàn có tám miếng hình móc và một đồng xu',
                       'Con mã gỗ ở giữa năm hàng năm cột, có dây nối đến từng ô trong tám ô']),
}


def at(x, y, u, q):
    return x + (q[1] - 1) * u, y + (q[0] - 1) * u


def mid(x, y, u, q):
    return x + (q[1] - .5) * u, y + (q[0] - .5) * u


def ground(s, x, y, u, cells, painted=True):
    for q in cells:
        s.rect(*at(x, y, u, q), u, u, DARK if painted and black(q) else '#fff', INK, 1)


def post(s, x, y, u, q):
    """An iron post from above, with its four wheels."""
    px, py = mid(x, y, u, q)
    for a, b in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        s.dot(px + a * .24 * u, py + b * .24 * u, INK, .1 * u)
    s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{.28 * u:.1f}" fill="{IRON}" stroke="{INK}" stroke-width="2"/>')
    s.add(f'<circle cx="{px - .07 * u:.1f}" cy="{py - .07 * u:.1f}" r="{.08 * u:.1f}" fill="#d5dae1"/>')


def coin(s, px, py, r, fill=COIN):
    s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{fill}" stroke="{INK}" stroke-width="2"/><circle cx="{px:.1f}" cy="{py:.1f}" r="{.68 * r:.1f}" fill="none" '
          f'stroke="{INK}" stroke-width="1"/>')


def board(s, x, y, u, b):
    (r, c), (p, q) = b
    px, py = at(x, y, u, (r, c))
    s.rect(px + 3, py + 3, (q - c + 1) * u - 6, (p - r + 1) * u - 6, WOOD, INK, 2, r=3)


def piece(s, x, y, u, cells, fill, inset=3):
    """One piece of cardboard: first with a thick line, then without it, so that only the outline stays."""
    blocks = [(q, q) for q in cells] + [(p, q) for p in cells for q in cells if (q[0] - p[0], q[1] - p[1]) in ((0, 1), (1, 0))]
    for stroke in (INK, None):
        for (r, c), (p, q) in blocks:
            px, py = at(x, y, u, (r, c))
            s.rect(px + inset, py + inset, (q - c + 1) * u - 2 * inset, (p - r + 1) * u - 2 * inset, fill, stroke, 3)


def numbers(s, t, x, y, u, n):
    for k in range(1, n + 1):
        s.text(x + (k - .5) * u, y - 7, k, size=14)
        s.text(x - 9, y + (k - .5) * u + 5, k, at='end', size=14)
    s.text(x + n * u / 2, y - 25, t['column'], size=15)
    s.text(x - 26, y + n * u / 2 + 5, t['row'], at='end', size=15)


def horse(s, x, y, k=1.0):
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M-15 24L15 24L13 16C16 4 14 -12 2 -20L-1 -27L-6 -20C-13 -16 -18 -7 -21 0L-15 6L-6 1C-6 7 -12 10 -12 16Z" '
          f'fill="#a8642a" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><circle cx="-6" cy="-10" r="2" fill="{INK}"/></g>')


def strips(s, x, y, u, plan, last):
    """The strips with the numbers of their order, a ring round each helper, and a line from the helper to its strip."""
    for k, (strip, _) in enumerate(plan, 1):
        ends = sorted(strip)
        (px, py), (qx, qy) = at(x, y, u, ends[0]), at(x, y, u, ends[2])
        s.rect(px + 4, py + 4, qx - px + u - 8, qy - py + u - 8, '#f5f1e8', INK, 2, r=12)
        for q in strip:
            cx, cy = mid(x, y, u, q)
            coin(s, cx, cy, 17)
            s.text(cx, cy + 6, k, size=17, bold=True)
    coin(s, *mid(x, y, u, last), 17, '#fff')
    for helper in sorted({h for _, h in plan}):
        px, py = mid(x, y, u, helper)
        s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="22" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    for strip, helper in plan:
        (px, py), (qx, qy) = mid(x, y, u, helper), mid(x, y, u, strip[0])
        s.line(px + .42 * (qx - px), py + .42 * (qy - py), px + .68 * (qx - px), py + .68 * (qy - py), BLUE, 6)


def draw(lang, t, num):
    titles = iter(t['titles'])
    # 1: three floors
    s, u = Sheet(700, 250), 34
    for k, posts in enumerate((ASIDE, PAIR, ROOM)):
        x = 18 + 230 * k
        ground(s, x, 34, u, floor(6, 6))
        for q in posts:
            post(s, x, 34, u, q)
        s.text(x + 3 * u, 24, 'ABC'[k], size=18, bold=True)
    s.save('01', lang, next(titles))

    # 2: the still picture of the play
    s, u = Sheet(700, 352), 48
    x, y = 206, 46
    numbers(s, t, x, y, u, 6)
    ground(s, x, y, u, floor(6, 6))
    for q in ((1, 1), (6, 6)):
        post(s, x, y, u, q)
    s.save('02', lang, next(titles))

    # 3: the trick
    s, u = Sheet(700, 226), 46
    strip, helper, away = [(3, 2), (2, 2), (1, 2)], (3, 3), (3, 1)
    coins = frozenset([*strip, helper])
    jumps = [(helper, strip[0]), (strip[2], strip[1]), (away, strip[0])]
    for k in range(4):
        x, y = 22 + 174 * k, 42
        ground(s, x, y, u, floor(3, 3), False)
        s.text(x + 1.5 * u, 28, t['steps'][k], size=16, bold=True)
        for q in coins:
            coin(s, *mid(x, y, u, q), 15, NEXT if k < 3 and q == jumps[k][0] else COIN)
        if k < 3:
            a, b = jumps[k]
            px, py = mid(x, y, u, b)
            s.line(px - 9, py - 9, px + 9, py + 9, ORANGE, 4)
            s.line(px - 9, py + 9, px + 9, py - 9, ORANGE, 4)
            coins = jump(coins, a, b)
            s.text(x + 3 * u + 18, y + 1.5 * u + 7, '→', size=22)
        if k in (0, 3):
            s.text(x + 2.5 * u, y + 3 * u + 22, t['helper'], size=15)
        if k == 0:
            s.text(x + .5 * u, y + 3 * u + 22, t['free'], size=15)
    s.save('03', lang, next(titles))

    # 4: two floors for hooks
    s, u = Sheet(700, 290), 44
    for x, n, words in ((50, 4, t['sizes'][0]), (430, 5, t['sizes'][1])):
        y = 42
        ground(s, x, y, u, floor(n, n), False)
        coin(s, *mid(x, y, u, (1, 1)), 15)
        s.text(x + n * u / 2, 28, words, size=16, bold=True)
    piece(s, 284, 86, u, [(1, 1), (2, 1), (2, 2)], WOOD)
    s.save('04', lang, next(titles))

    # 5: floor C, the five strips and the eight strips
    s, u = Sheet(700, 640), 40
    x, y = 40, 46
    s.text(x + 3 * u, 30, t['room'], size=16, bold=True)
    ground(s, x, y, u, floor(6, 6))
    for b in boards(ROOM):
        board(s, x, y, u, tuple(sorted(b)))
    for q in ROOM:
        post(s, x, y, u, q)
    s.text(512, 30, t['strips'], size=16, bold=True)
    strips(s, 400, 54, 56, STRIPS, (4, 1))
    s.text(350, 326, t['more'], size=16, bold=True)
    strips(s, 210, 346, 56, MORE, (3, 3))
    s.save('05', lang, next(titles))

    # 6: hooks on five by five
    s, u = Sheet(700, 252), 40
    for k, q in enumerate(((1, 1), (1, 3), (3, 3))):
        x, y = 20 + 230 * k, 40
        ground(s, x, y, u, floor(5, 5), False)
        for j, p in enumerate(hooks(5, q)):
            piece(s, x, y, u, p, HOOKS[j % 2])
        coin(s, *mid(x, y, u, q), 14)
        s.text(x + 2.5 * u, 28, t['places'][k], size=16, bold=True)
    s.save('06', lang, next(titles))

    # 7: the strings
    s, u = Sheet(700, 290), 52
    x, y = 220, 16
    ground(s, x, y, u, floor(5, 5))
    a, b = mid(x, y, u, (3, 3))
    for dy, dx in ((-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)):
        c, d = mid(x, y, u, (3 + dy, 3 + dx))
        s.path(f'M{a:.1f} {b:.1f}Q{(a + c) / 2 + 7 * dy:.1f} {(b + d) / 2 - 7 * dx:.1f} {c:.1f} {d:.1f}', stroke=ORANGE, width=3)
        s.dot(c, d, ORANGE, 5)
    horse(s, a, b, .8)
    s.save('07', lang, next(titles))


both(draw, TEXT)
