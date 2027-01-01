"""The pictures of D11 6.5: the fifteen teams, teams that stand in front of a queue, and the sheets of 24 queues."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MIXED, PAIRS, QUEUES, TEAMS, front, sheet

TEXT = {
    'en': dict(
        letters='AOPC', size=['1 person', '2 people', '3 people', '4 people'], front='front', team='team', takes=['4 queues', '6 queues', '6 queues'], store='24 queues', unused='empty', couple='nobody',
        road=[('Paid twice', 'a team in a team'), ('Six pairs', 'a guess, not a reason'), ('In front', 'two teams are nested'),
              ('Price', '4 or 6 of 24 queues'), ('24 ÷ 4 = 6', 'the most teams'), ('Shared member', 'eight couples')],
        titles=['Fifteen teams in four levels: A, O, P, C, then six pairs, four teams of three and AOPC. Lines join each team to the teams with one person more',
                'A queue with O at the front, then A, C, P. Brackets show the teams O, AO, AOC and AOPC, each inside the next',
                'The four queues that begin with A and O, the six queues that begin with A, and the six queues that end with C',
                'A sheet with six pairs and 24 queues, whose letters stand above the columns. Four strokes in each row, one in each column, and the total is 24',
                'A sheet with the teams A, OP, OC, PC and 24 queues. Sums across 6, 4, 4, 4, six empty columns, and the total is 18',
                'Eight couples of a team and its rest, from A and OPC to AOPC and nobody',
                'Six steps: paid twice, six pairs, in front, price, 24 divided by 4 is 6, shared member']),
    'vi': dict(
        letters='AOGT', size=['1 người', '2 người', '3 người', '4 người'], front='đầu hàng', team='đội', takes=['4 hàng người', '6 hàng người', '6 hàng người'], store='24 hàng người', unused='trống', couple='không ai',
        road=[('Trả tiền hai lần', 'đội nằm trong đội'), ('Sáu cặp', 'đoán, chưa có lý do'), ('Đứng đầu hàng', 'hai đội lồng vào nhau'),
              ('Giá của một đội', '4 hoặc 6 hàng người'), ('24 : 4 = 6', 'số đội nhiều nhất'), ('Có người chung', 'tám đôi')],
        titles=['Mười lăm đội xếp thành bốn tầng: A, O, G, T, rồi sáu cặp, bốn đội ba người và AOGT. Mỗi đội được nối với các đội thêm một người',
                'Một hàng người có O đứng đầu, rồi đến A, T, G. Các ngoặc chỉ ra các đội O, AO, AOT và AOGT, đội này nằm trong đội kia',
                'Bốn hàng người bắt đầu bằng A và O, sáu hàng người bắt đầu bằng A, và sáu hàng người kết thúc bằng T',
                'Bảng sáu cặp và 24 hàng người, chữ cái của mỗi hàng người ghi trên cột. Mỗi hàng của bảng có bốn nét, mỗi cột có một nét, tất cả là 24',
                'Bảng các đội A, OG, OT, GT và 24 hàng người. Tổng ngang 6, 4, 4, 4, có sáu cột trống, tất cả là 18',
                'Tám đôi, mỗi đôi gồm một đội và những người còn lại, từ A và OGT đến AOGT và không ai',
                'Sáu bước: trả tiền hai lần, sáu cặp, đứng đầu hàng, giá, 24 chia 4 bằng 6, có người chung']),
}


def strokes(s, x, y, w, h, marks, rows, cols, across=True, down=True, strong=()):
    """A sheet of strokes whose first cell has its corner at (x, y), with the sums of the rows on the right and of the columns below."""
    n, m = len(marks), len(marks[0])
    for i, row in enumerate(marks):
        s.text(x - 12, y + i * h + h / 2 + 5, rows[i], at='end', size=15)
        for j, mark in enumerate(row):
            s.rect(x + j * w, y + i * h, w, h, ORANGE if (i, j) in strong else '#fff', PALE, 1.5, opacity=.25 if (i, j) in strong else 1)
            if mark:
                cx, cy = x + j * w + w / 2, y + i * h + h / 2
                s.line(cx - 3, cy + h * .3, cx + 3, cy - h * .3, INK, 3.5)
        if across:
            s.cell(x + m * w + 12, y + i * h + 3, 34, h - 6, sum(row), BLUE, .18, bold=True)
    for j in range(m):
        s.text(x + j * w + w / 2, y - 10, cols[j], size=15 if w > 30 else 14)
        if down:
            wide = min(30, w - 2)
            s.cell(x + j * w + w / 2 - wide / 2, y + n * h + 10, wide, 28, sum(r[j] for r in marks), ORANGE, .2, bold=True)
    s.rect(x, y, m * w, n * h, 'none', GREY, 1.5)
    if across and down:
        s.cell(x + m * w + 12, y + n * h + 10, 34, 28, sum(map(sum, marks)), INK, .12, bold=True)


def name(t, team):
    return ''.join(t['letters'][i] for i in sorted(team))


def levels(t):
    s, at = Sheet(700, 380), {}
    for k in range(1, 5):
        row = [team for team in TEAMS if len(team) == k]
        for i, team in enumerate(row):
            at[team] = (396 + (i - (len(row) - 1) / 2) * (90 if k == 2 else 120), 336 - (k - 1) * 98)
        s.text(24, 341 - (k - 1) * 98, t['size'][k - 1], GREY, at='start', size=15)
    for a in TEAMS:
        for b in TEAMS:
            if a < b and len(b) == len(a) + 1:
                s.line(*at[a], *at[b], GREY, 1.3)
    for team, (x, y) in at.items():
        wide = 22 + 13 * len(team)
        pair = len(team) == 2
        s.rect(x - wide / 2, y - 16, wide, 32, '#dbe7f4' if pair else SAND, BLUE if pair else INK, 2, r=8)
        s.text(x, y + 6, name(t, team), bold=True)
    return s


def person(s, t, x, y, who, inside, r=13):
    """One person of a queue. A member of the team is filled, the others are empty circles."""
    if inside:
        s.dot(x, y, BLUE, r, t['letters'][who])
    else:
        s.ring(x, y, r, colour=GREY, dash='')
        s.text(x, y + 5.5, t['letters'][who])


def nested(t):
    s, queue = Sheet(700, 250), (1, 0, 3, 2)
    for i, who in enumerate(queue):
        person(s, t, 250 + i * 90, 46, who, True, 20)
    s.text(204, 51, t['front'], at='end', size=15)
    s.arrow(212, 46, 224, 46, INK)
    for k in range(1, 5):
        y = 62 + k * 40
        s.line(228, y, 272 + (k - 1) * 90, y, ORANGE, 4)
        s.line(228, y, 228, y - 9, ORANGE, 4)
        s.line(272 + (k - 1) * 90, y, 272 + (k - 1) * 90, y - 9, ORANGE, 4)
        s.text(204, y + 5, name(t, queue[:k]), at='end', bold=True)
    return s


def prices(t):
    s = Sheet(700, 306)
    for k, team in enumerate((frozenset((0, 1)), frozenset((0,)), frozenset((0, 1, 2)))):
        x = 52 + k * 232
        mine = [q for q in QUEUES if front(team, q)]
        s.text(x + 60, 30, f"{t['team']} {name(t, team)}", bold=True)
        for i, queue in enumerate(mine):
            for j, who in enumerate(queue):
                person(s, t, x + 12 + j * 33, 62 + i * 35, who, who in team)
        s.text(x + 60, 292, t['takes'][k], size=15)
    return s


def book(t, teams):
    """The sheet of a book. Above each column stand the letters of its queue, with the front at the top."""
    s, x, y, w, h = Sheet(700, 124 + 32 * len(teams)), 76, 72, 23, 32
    marks = sheet(teams)
    empty = [(i, j) for j in range(24) if not sum(r[j] for r in marks) for i in range(len(teams))]
    strokes(s, x, y, w, h, marks, [name(t, team) for team in teams], [''] * 24, strong=empty)
    for j, queue in enumerate(QUEUES):
        for i, who in enumerate(queue):
            s.text(x + j * w + w / 2, 16 + 16 * i, t['letters'][who], size=14)
    s.text(x - 12, 16, t['front'], GREY, at='end', size=14)
    return s


def couples(t):
    s, everybody = Sheet(700, 250), frozenset(range(4))
    for i, team in enumerate(sorted((team for team in TEAMS if 0 in team), key=lambda c: (len(c), sorted(c)))):
        row, col = divmod(i, 4)
        x, y = 14 + col * 171, 24 + row * 112
        rest = everybody - team
        s.rect(x, y, 158, 86, 'none', GREY, 1.5, r=10)
        s.rect(x + 8, y + 24, 66, 38, '#245f9f', r=8)
        s.text(x + 41, y + 49, name(t, team), '#fff', bold=True)
        s.rect(x + 82, y + 24, 68, 38, SAND, INK, 1.5, r=8)
        s.text(x + 116, y + 49, name(t, rest) or t['couple'], bold=bool(rest), size=16 if rest else 14)
    return s


def road(t):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((levels, nested, prices, lambda t: book(t, PAIRS), lambda t: book(t, MIXED), couples, road)):
        picture(t).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
