"""The eight pictures of D11 12.4, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LINES, SIZES, START, groups, mend, single

WOOD, STONE, GLOW = '#d9c3a0', '#9aa3a8', '#fbe3c8'
TEXT = {
    'en': dict(
        heap='heap', oliver='Oliver', champion='the champion', takes='takes {}', turn='Oliver’s turn', single='single', out='the four goes', into='a two comes in', two='allowed: 1 or 2', three='needed: 3',
        road=[('Two equal heaps', 'copy'), ('The heap too many', '3, 4, 4 becomes 4, 4'), ('Gloves', 'groups of 4, 2 and 1'), ('Each move breaks', 'one heap changes'), ('One move mends', 'the largest single size'), ('Three lines of 0 and 1', 'the sum without carrying')],
        titles=['Three heaps of 3, 4 and 5 pebbles on a round table',
                'From 3, 4, 5 Oliver leaves 3, 4, 4, and the champion clears the heap of three and leaves 4, 4',
                'The heap of 3 lies in a group of two and a group of one, and lines lead to the heap of 2 and to the heap of 1',
                'Seven heaps from 1 to 7, each laid in groups of four, two and one',
                'The heaps 3, 4 and 5 in groups: the fours are a pair, the ones are a pair, the two is single',
                'On the left the heaps 1, 2 and 5 with a single four and a single two, on the right the heaps 1, 2 and 3 with pairs only',
                'The heaps 1, 1 and 3: two ones are a pair, and in the heap of 3 the two and the one are single',
                'The steps of the tale: two equal heaps, the heap too many, gloves, each move breaks, one move mends, three lines of 0 and 1']),
    'vi': dict(
        heap='đống', oliver='Oliver', champion='nhà vô địch', takes='bốc {} viên', turn='đến lượt Oliver', single='lẻ đôi', out='nhóm bốn đi ra', into='nhóm hai đi vào', two='được phép: 1 hoặc 2', three='cần bốc: 3',
        road=[('Hai đống bằng nhau', 'bắt chước'), ('Thừa một đống', '3, 4, 4 thành 4, 4'), ('Găng tay', 'nhóm 4, nhóm 2, nhóm 1'), ('Nước nào cũng hỏng', 'một đống thay đổi'), ('Một nước sửa lại', 'cỡ lẻ đôi lớn nhất'), ('Ba dòng số 0 và 1', 'tổng Nim')],
        titles=['Ba đống sỏi 3, 4 và 5 viên trên một chiếc bàn tròn',
                'Từ 3, 4, 5 Oliver để lại 3, 4, 4, rồi nhà vô địch dọn đống ba viên và để lại 4, 4',
                'Đống 3 viên chia thành nhóm hai và nhóm một, có đường nối tới đống 2 viên và đống 1 viên',
                'Bảy đống từ 1 tới 7 viên, mỗi đống chia thành nhóm bốn, hai và một',
                'Ba đống 3, 4 và 5 viên chia nhóm: hai nhóm bốn thành đôi, hai nhóm một thành đôi, nhóm hai lẻ đôi',
                'Bên trái là các đống 1, 2 và 5 viên với nhóm bốn và nhóm hai lẻ đôi, bên phải là các đống 1, 2 và 3 viên chỉ gồm những đôi',
                'Ba đống 1, 1 và 3 viên: hai nhóm một thành đôi, trong đống 3 viên nhóm hai và nhóm một lẻ đôi',
                'Các bước của truyện: hai đống bằng nhau, thừa một đống, găng tay, nước nào cũng hỏng, một nước sửa lại, ba dòng số 0 và 1']),
}


def stone(s, x, y, r=9, fill=STONE):
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r * .78:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.3"/>')


def heap(s, x, y, n, r=9, fill=STONE):
    """n pebbles in rows, the widest row below. (x, y) is the middle of the bottom row."""
    left, row = n, 0
    wide = next(k for k in range(1, 9) if k * (k + 1) // 2 >= n)
    while left:
        k = min(wide - row, left)
        for i in range(k):
            stone(s, x + (i - (k - 1) / 2) * 2.1 * r, y - row * 1.5 * r, r, fill)
        left -= k
        row += 1


def group(s, x, y, g, mark=False, ghost=False):
    """One group of g pebbles in a frame around (x, y)."""
    w, h = {4: (58, 46), 2: (58, 28), 1: (32, 28)}[g]
    s.rect(x - w / 2, y - h / 2, w, h, '#ffffff' if ghost else GLOW if mark else SAND, ORANGE if mark else INK, 2.6 if mark else 1.4, r=10)
    for i in range(g):
        col, row = i % 2, i // 2
        px = x + (col - .5) * 24 if g > 1 else x
        py = y + (row - .5) * 19 if g == 4 else y
        stone(s, px, py, 9, '#ffffff' if ghost else STONE)


PLACE = {4: 74, 2: 156, 1: 222}


def rows(s, x, y, p, singles=(), pitch=66):
    """The heaps p as rows with the groups in columns. A line joins two partners; singles holds (row, size)."""
    for g in SIZES:
        at = [i for i, h in enumerate(p) if g in groups(h) and (i, g) not in singles]
        assert len(at) % 2 == 0
        for a, b in zip(at[::2], at[1::2], strict=True):
            s.line(x + PLACE[g], y + a * pitch, x + PLACE[g], y + b * pitch, BLUE, 4)
    for i, h in enumerate(p):
        s.text(x + 12, y + i * pitch + 8, h, size=24, bold=True)
        for g in groups(h):
            group(s, x + PLACE[g], y + i * pitch, g, (i, g) in singles)


def table(t, num):
    s = Sheet(700, 212)
    s.add(f'<path d="M80 100v12c0 120 540 120 540 0v-12" fill="#b99b70" stroke="{INK}" stroke-width="2"/><ellipse cx="350" cy="100" rx="270" ry="88" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>')
    for x, n in zip((190, 350, 510), START, strict=True):
        heap(s, x, 108, n, 14)
        s.text(x, 148, n, size=24, bold=True)
    return s


def olivers_game(t, num):
    s = Sheet(700, 190)
    for x, p in ((110, (3, 4, 5)), (360, (3, 4, 4)), (600, (0, 4, 4))):
        for i, n in enumerate(p):
            u = x + (i - 1) * 62
            if n:
                heap(s, u, 74, n, 8)
                s.text(u, 106, n, size=20, bold=True)
            else:
                s.line(u - 18, 80, u + 18, 80, GREY, 2, dash='5 5')
    for x1, who, k, colour in ((112, t['oliver'], 1, BLUE), (362, t['champion'], 3, ORANGE)):
        s.arrow(x1 + 30, 142, x1 + 210, 142, colour, 2.6)
        s.text(x1 + 120, 132, who, size=15, bold=True)
        s.text(x1 + 120, 164, t['takes'].format(k), size=15)
    s.text(630, 168, t['turn'], size=15, bold=True)
    return s


def one_two_three(t, num):
    s = Sheet(700, 210)
    rows(s, 220, 38, (1, 2, 3))
    return s


def seven(t, num):
    s = Sheet(700, 214)
    s.line(20, 172, 680, 172, GREY, 1.5)
    for n in range(1, 8):
        x = 62 + 96 * (n - 1)
        s.text(x, 200, n, size=22, bold=True)
        for g in groups(n):
            group(s, x, {4: 44, 2: 98, 1: 142}[g], g)
    return s


def start(t, num):
    s = Sheet(700, 210)
    assert single(START) == [2]
    rows(s, 220, 38, START, [(0, 2)])
    s.text(376, 84, t['single'], ORANGE, size=16, bold=True)
    return s


def mending(t, num):
    s = Sheet(700, 262)
    p = (1, 2, 5)
    q = mend(p)
    assert q == (1, 2, 3) and single(p) == [4, 2]
    rows(s, 20, 42, p, [(2, 4), (1, 2)])
    rows(s, 436, 42, q)
    s.arrow(290, 108, 420, 108, INK, 3)
    s.text(94, 226, t['out'], ORANGE, size=16, bold=True)
    s.text(592, 226, t['into'], BLUE, size=16, bold=True)
    group(s, 436 + PLACE[4], 42 + 2 * 66, 4, ghost=True)
    return s


def limit(t, num):
    s = Sheet(700, 210)
    rows(s, 100, 38, (1, 1, 3), [(2, 2), (2, 1)])
    s.text(410, 161, t['three'], ORANGE, at='start', size=17, bold=True)
    s.text(410, 185, t['two'], at='start', size=17)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [table, olivers_game, one_two_three, seven, start, mending, limit, road]
assert LINES == (1, 4, 5)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
