"""The pictures of D11 8.1. Floors, boards and gaps are the data of sums.py."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FLOOR, OTHER, POSTS, SIX, SQUARES, TRIES, WALK, along, black, left_open

WOOD, DARK, SEA, IRON = '#e6c48f', '#98a2ae', '#d8ebf5', '#4a4a55'
TEXT = {
    'en': dict(row='row', column='column', along='along a row', across='along a column', boards='17 boards', left='one board is left over',
               steps=['first try', 'after 2 pushes', 'after 4 pushes'], one='"one": row + column even', two='"two": row + column odd', gap='gap', post='post',
               walk='the closed walk', laid='17 boards along it', partner='the only partner of both', count='3 black, 3 white',
               road=[('The task', '17 boards, 34 squares'), ('Five plans', '16 boards, 2 gaps'), ('Look at the gaps', 'never side by side'),
                     ('Two colours', 'a board: 1 black, 1 white'), ('Count', '16 and 18: impossible'), ('The limit', '3 and 3: says nothing')],
               titles=['A bare floor of six by six squares over the sea with iron posts in two opposite corners. The dance teacher stands on one leg',
                       'Sixteen boards on the floor. Two squares near the lower right corner are open',
                       'Three plans. The two gaps move away from each other, two squares at each push',
                       'A plan with eight marked squares. No two marks share a side',
                       'The same plan as a chessboard. The eight marks lie on white squares and the two posts on black ones',
                       'A closed walk through a chessboard, and seventeen boards along it between two posts',
                       'Six squares, three black and three white. Two of them point to the same neighbour',
                       'Six boxes: the task, five plans, the gaps, two colours, the count, the limit']),
    'vi': dict(row='hàng', column='cột', along='dọc theo hàng', across='dọc theo cột', boards='17 tấm ván', left='còn thừa một tấm',
               steps=['lần thử đầu', 'sau 2 lần đẩy', 'sau 4 lần đẩy'], one='ô "một": hàng + cột chẵn', two='ô "hai": hàng + cột lẻ', gap='ô hở', post='trụ sắt',
               walk='đường đi khép kín', laid='17 tấm ván dọc theo đường', partner='ô bên cạnh duy nhất của cả hai', count='3 đen, 3 trắng',
               road=[('Việc cần làm', '17 tấm ván, 34 ô'), ('Năm bản vẽ', '16 tấm, 2 ô hở'), ('Nhìn các ô hở', 'không bao giờ chung cạnh'),
                     ('Hai màu', 'mỗi tấm: 1 đen, 1 trắng'), ('Đếm', '16 và 18: không thể'), ('Giới hạn', '3 và 3: chẳng nói gì')],
               titles=['Mặt sàn trống sáu hàng sáu cột trên mặt biển, hai góc đối nhau có trụ sắt. Thầy dạy nhảy đứng một chân',
                       'Mười sáu tấm ván trên sàn. Hai ô gần góc dưới bên phải còn hở',
                       'Ba bản vẽ. Hai ô hở rời xa nhau, mỗi lần đẩy đi hai ô',
                       'Bản vẽ có tám ô được đánh dấu. Không có hai dấu nào chung cạnh',
                       'Bản vẽ ấy thành bàn cờ. Tám dấu nằm trên ô trắng, hai cây trụ sắt đứng trên ô đen',
                       'Đường đi khép kín qua bàn cờ, và mười bảy tấm ván dọc theo nó giữa hai cây trụ sắt',
                       'Sáu ô, ba đen ba trắng. Hai ô cùng chỉ vào một ô bên cạnh',
                       'Sáu khung: việc cần làm, năm bản vẽ, các ô hở, hai màu, phép đếm, giới hạn']),
}


def at(x, y, u, s):
    """The left upper corner of a square (row, column)."""
    return x + (s[1] - 1) * u, y + (s[0] - 1) * u


def floor(s, x, y, u, cells, painted=False, ground='#fff'):
    for q in cells:
        s.rect(*at(x, y, u, q), u, u, DARK if painted and black(q) else ground, INK, 1)


def wave(s, x, y, u):
    for k in (.36, .64):
        s.path(f'M{x + .18 * u:.1f} {y + k * u:.1f}q{.11 * u:.1f} {-.16 * u:.1f} {.21 * u:.1f} 0t{.21 * u:.1f} 0t{.21 * u:.1f} 0', stroke=BLUE, width=2)


def board(s, x, y, u, b, fill=WOOD, opacity=1, inset=3):
    (x1, y1), (x2, y2) = at(x, y, u, b[0]), at(x, y, u, b[1])
    s.rect(min(x1, x2) + inset, min(y1, y2) + inset, abs(x1 - x2) + u - 2 * inset, abs(y1 - y2) + u - 2 * inset, fill, INK, 1.5, r=3, opacity=opacity)


def post(s, x, y, u, q):
    px, py = at(x, y, u, q)
    s.dot(px + u / 2, py + u / 2, IRON, .33 * u)
    s.dot(px + u / 2, py + u / 2, '#c9c9d2', .13 * u)


def tried(s, x, y, u, boards):
    floor(s, x, y, u, SQUARES)
    for q in POSTS:
        post(s, x, y, u, q)
    for b in boards:
        board(s, x, y, u, b)
    for q in left_open(boards):
        px, py = at(x, y, u, q)
        s.rect(px + 1, py + 1, u - 2, u - 2, SEA)
        wave(s, px, py, u)
        s.rect(px, py, u, u, stroke=ORANGE, width=3)


def numbers(s, t, x, y, u):
    for k in range(1, 7):
        s.text(x + (k - .5) * u, y - 8, k, size=14)
        s.text(x - 10, y + (k - .5) * u + 5, k, at='end', size=14)
    s.text(x + 3 * u, y - 28, t['column'], size=15)
    s.text(x - 28, y + 3 * u + 5, t['row'], at='end', size=15)


def spots():
    return sorted({q for b in TRIES.values() for q in left_open(b)})


def mark(s, x, y, u, q):
    px, py = at(x, y, u, q)
    a, b = .28 * u, .72 * u
    s.line(px + a, py + a, px + b, py + b, ORANGE, 4)
    s.line(px + a, py + b, px + b, py + a, ORANGE, 4)


def teacher(x, y, k=1.0):
    """The dance teacher on one leg: a thin man in a dark tail coat, both arms out. (x, y) is the sole of his right shoe."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M0 -58V-4" stroke="#33333d" stroke-width="8"/><path d="M-4 -2H13" stroke="#17171c" stroke-width="7"/>'
            '<path d="M-3 -58L-27 -42L-36 -18" fill="none" stroke="#33333d" stroke-width="8"/><path d="M-40 -14L-27 -11" stroke="#17171c" stroke-width="7"/>'
            '<path d="M-7 -100L-44 -112M8 -100L46 -92" stroke="#4d4d5c" stroke-width="8"/><circle cx="-48" cy="-113" r="5" fill="#f2c9a5"/><circle cx="50" cy="-91" r="5" fill="#f2c9a5"/>'
            '<path d="M-11 -104H11L14 -56L22 -34L2 -52L-16 -34L-13 -56Z" fill="#4d4d5c"/><path d="M-5 -104H5L0 -82Z" fill="#fff"/><path d="M-5 -103L0 -99L5 -103V-96L0 -99L-5 -96Z" fill="#b3261e"/>'
            '<circle cy="-120" r="14" fill="#f2c9a5"/><path d="M-14 -122C-15 -138 13 -140 14 -123C7 -130 -6 -130 -14 -122Z" fill="#3a2d25"/>'
            f'<circle cx="-5" cy="-118" r="1.6" fill="{INK}"/><circle cx="4" cy="-118" r="1.6" fill="{INK}"/><path d="M-5 -111H4" stroke="{INK}" stroke-width="1.6"/></g>')


def draw(lang, t, num):
    titles = iter(t['titles'])
    # 1: the bare floor
    s, u = Sheet(700, 372), 50
    floor(s, 60, 52, u, SQUARES, ground=SEA)
    for q in POSTS:
        post(s, 60, 52, u, q)
    board(s, 60, 52, u, ((3, 2), (3, 3)))
    board(s, 60, 52, u, ((2, 5), (3, 5)))
    s.text(60 + 2 * u, 34, t['along'], size=15)
    s.line(60 + 2 * u, 40, 60 + 2 * u, 52 + 2 * u, GREY, 1.5)
    s.text(372, 52 + 2 * u + 5, t['across'], at='start', size=15)
    s.line(366, 52 + 2 * u, 60 + 5 * u - 3, 52 + 2 * u, GREY, 1.5)
    for k in range(17):
        s.rect(520 + 9 * k, 44 + (k % 3) * 3, 8, 88, WOOD, INK, 1)
    s.line(512, 138, 684, 138, INK, 2)
    s.text(598, 160, t['boards'], size=15)
    s.line(376, 352, 690, 352, GREY, 2)
    s.add(teacher(446, 352, 1.0), person('oliver', 560, 352, 1.0, -1), person('alice', 634, 352, 1.0, -1))
    s.save('01', lang, next(titles))

    # 2: the first try
    s = Sheet(700, 360)
    numbers(s, t, 120, 46, 50)
    tried(s, 120, 46, 50, TRIES['first'])
    s.rect(520, 60, 50, 100, WOOD, INK, 1.5, r=3)
    s.text(545, 188, t['left'], size=16)
    px, py = at(120, 46, 50, (5, 6))
    s.text(470, py + 30, t['gap'], at='start', size=16)
    s.arrow(464, py + 25, px + 56, py + 25, ORANGE)
    s.save('02', lang, next(titles))

    # 3: three states
    s, u = Sheet(700, 268), 34
    for k, name in enumerate(('first', 'second', 'third')):
        x = 12 + 236 * k
        tried(s, x, 20, u, TRIES[name])
        s.text(x + 3 * u, 254, t['steps'][k], size=16, bold=True)
    s.save('03', lang, next(titles))

    # 4 and 5: the marks, bare and painted
    for name, painted in (('04', False), ('05', True)):
        s = Sheet(700, 362)
        x, y, u = (200, 48, 50) if not painted else (90, 48, 50)
        numbers(s, t, x, y, u)
        floor(s, x, y, u, SQUARES, painted)
        for q in POSTS:
            post(s, x, y, u, q)
        for q in spots():
            mark(s, x, y, u, q)
        if painted:
            for k, (fill, words) in enumerate(((DARK, t['one']), ('#fff', t['two']))):
                s.rect(426, 82 + 60 * k, 34, 34, fill, INK, 1)
                s.text(470, 105 + 60 * k, words, at='start', size=16)
            s.rect(426, 202, 34, 34, '#fff', INK, 1)
            mark(s, 426, 202, 34, (1, 1))
            s.text(470, 225, t['gap'], at='start', size=16)
            post(s, 426, 262, 34, (1, 1))
            s.text(470, 285, t['post'], at='start', size=16)
        s.save(name, lang, next(titles))

    # 6: the closed walk
    s, u = Sheet(700, 346), 48
    for k, x in enumerate((26, 386)):
        floor(s, x, 16, u, SQUARES, True)
        if k:
            for b in along(WALK, OTHER)[0]:
                board(s, x, 16, u, b, opacity=.82, inset=5)
        else:
            s.poly([(px + u / 2, py + u / 2) for px, py in (at(x, 16, u, q) for q in WALK)], stroke=BLUE, width=4)
        for q in OTHER:
            post(s, x, 16, u, q)
        s.text(x + 3 * u, 332, t['laid'] if k else t['walk'], size=16, bold=True)
    s.save('06', lang, next(titles))

    # 7: the floor of six squares
    s, u = Sheet(700, 270), 62
    for k, x in enumerate((30, 390)):
        floor(s, x, 16, u, SIX, True)
        if k:
            px, py = at(x, 16, u, (2, 2))
            s.rect(px, py, u, u, stroke=ORANGE, width=4)
            s.arrow(px + u / 2, 16 + .4 * u, px + u / 2, py + .42 * u, ORANGE, 3.5)
            s.arrow(x + .4 * u, py + u / 2, px + .42 * u, py + u / 2, ORANGE, 3.5)
        s.text(x + 2 * u, 244, t['partner'] if k else t['count'], size=16, bold=True)
    s.save('07', lang, next(titles))

    # 8: the road
    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    s.save('08', lang, next(titles))


assert len(FLOOR) == 34 and len(spots()) == 8
both(draw, TEXT)
