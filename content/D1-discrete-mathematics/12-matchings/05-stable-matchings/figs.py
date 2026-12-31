"""The seven pictures of D1 12.5: the clerk's plan, all six programmes, the corridor in three rounds, the ranks, both stable plans, the aunts, the road."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CLERK, FIRST, PLAYERS, ROUNDS, SECOND, SINGERS, blocks, plans

TEXT = {
    'en': dict(
        names=dict(rosa='Rosa', clara='Clara', bruno='Bruno', harp='harp', flute='flute', drum='drum'), round='round', stable='stable', runs='runs away',
        singers='the singers', players='the players', wish='wish', before='before', sing='The singers knock', play='The players knock',
        aunts=dict(eldest='eldest aunt', second='second aunt', youngest='youngest aunt'), cousin='the cousin',
        road=[('A harp too few', 'somebody ran away'), ('Pairs that block', 'it takes two'), ('No or perhaps', 'three doors'),
              ('Down and up', 'nobody runs away'), ('Who knocks?', 'who asks does better'), ('The aunts', 'it takes two sides')],
        titles=['Three singers on the left and three players on the right with their lists. Three thick lines are the plan, a dashed line joins Clara and the harp',
                'Six small plans. Four of them have dashed lines, and two are marked as stable',
                'Three rounds. In each one solid lines show who holds whom, and dashed lines show who was refused',
                'Two panels. The wishes of the singers go down from round to round, and those of the players go up',
                'Two stable programmes side by side, with a number at each person',
                'The three aunts in a ring of arrows, and the cousin apart from them',
                'Six steps: a harp too few, pairs that block, no or perhaps, down and up, who knocks, the aunts']),
    'vi': dict(
        names=dict(rosa='Rosa', clara='Clara', bruno='Bruno', harp='đàn hạc', flute='sáo', drum='trống'), round='lượt', stable='ổn định', runs='bỏ đi',
        singers='các ca sĩ', players='những người đệm', wish='hạng', before='lúc đầu', sing='Ca sĩ gõ cửa', play='Người đệm gõ cửa',
        aunts=dict(eldest='bà cô cả', second='bà cô hai', youngest='bà cô út'), cousin='ông anh họ',
        road=[('Thiếu một cây đàn', 'có người bỏ đi'), ('Cặp phá vỡ', 'phải có hai người'), ('Không hoặc có lẽ', 'ba cánh cửa'),
              ('Xuống và lên', 'không ai bỏ đi'), ('Ai gõ cửa?', 'người hỏi được lợi'), ('Ba bà cô', 'phải có hai bên')],
        titles=['Ba ca sĩ bên trái, ba người đệm bên phải, kèm danh sách. Ba nét đậm là kế hoạch, nét đứt nối Clara với đàn hạc',
                'Sáu kế hoạch nhỏ. Bốn cái có nét đứt, hai cái được ghi là ổn định',
                'Ba lượt. Ở mỗi lượt nét liền cho biết ai đang giữ ai, nét đứt cho biết ai bị từ chối',
                'Hai khung. Thứ hạng của ca sĩ đi xuống sau từng lượt, của người đệm thì đi lên',
                'Hai chương trình ổn định cạnh nhau, bên mỗi người có một con số',
                'Ba bà cô trong một vòng mũi tên, và ông anh họ đứng riêng',
                'Sáu bước: thiếu một cây đàn, cặp phá vỡ, không hoặc có lẽ, xuống và lên, ai gõ cửa, ba bà cô']),
}
LEFT, RIGHT = list(SINGERS), list(PLAYERS)
AUNTS = [dict(coat='#7a4f6d', hair='#9a9a9a'), dict(coat='#4f6d7a', hair='#c9c2b8'), dict(coat='#8a6a2f', hair='#777')]


def pair(s, plan, broken, x1, x2, top, step, width=6):
    """A plan as thick lines between two columns of dots, with the pairs in broken as dashed lines."""
    y = {p: top + step * i for i, p in enumerate(LEFT)} | {q: top + step * i for i, q in enumerate(RIGHT)}
    for p, q in plan.items():
        s.line(x1, y[p], x2, y[q], BLUE, width)
    for p, q in broken:
        s.line(x1, y[p], x2, y[q], ORANGE, 3.5, dash='8 6')
    for p in LEFT:
        s.dot(x1, y[p], INK, 7)
    for q in RIGHT:
        s.dot(x2, y[q], INK, 7)
    return y


def clerk(t, num):
    s = Sheet(700, 270)
    y = pair(s, CLERK, blocks(SINGERS, PLAYERS, CLERK), 260, 440, 60, 80)
    for who, wishes, x, at in [(p, SINGERS[p], 240, 'end') for p in LEFT] + [(q, PLAYERS[q], 460, 'start') for q in RIGHT]:
        s.text(x, y[who], t['names'][who], at=at, size=17, bold=True)
        s.text(x, y[who] + 21, ', '.join(t['names'][w] for w in wishes), GREY, at=at, size=15)
    return s


def six(t, num):
    s = Sheet(700, 420)
    for i, plan in enumerate(plans(SINGERS, PLAYERS)):
        x, top, bad = 20 + 228 * (i % 3), 20 + 200 * (i // 3), blocks(SINGERS, PLAYERS, plan)
        s.rect(x, top, 204, 184, SAND if not bad else '#fff', INK if not bad else '#c9c9c9', 2 if not bad else 1.2, r=8)
        y = pair(s, plan, bad, x + 66, x + 124, top + 32, 46, 5)
        for p in LEFT:
            s.text(x + 54, y[p] + 5, t['names'][p], at='end', size=14)
        for q in RIGHT:
            s.text(x + 136, y[q] + 5, t['names'][q], at='start', size=14)
        s.text(x + 102, top + 169, t['stable'] if not bad else t['runs'], INK if not bad else ORANGE, size=15, bold=True)
    return s


def corridor(t, num):
    s = Sheet(700, 260)
    for i, (asks, holds, _) in enumerate(ROUNDS):
        x = 20 + 228 * i
        s.text(x + 102, 26, f'{t["round"]} {i + 1}', size=16, bold=True)
        y = {p: 78 + 66 * k for k, p in enumerate(LEFT)} | {q: 78 + 66 * k for k, q in enumerate(RIGHT)}
        kept = {p: q for q, p in holds.items()}
        gone = [(p, q) for p, q in (ROUNDS[i - 1][0] if i else []) + asks if p not in kept or kept[p] != q]
        gone = [(p, q) for p, q in gone if (p, q) in asks or (i and ROUNDS[i - 1][1].get(q) == p)]
        for p, q in kept.items():
            s.line(x + 60, y[p], x + 128, y[q], BLUE, 5)
        for p, q in gone:
            s.line(x + 60, y[p], x + 128, y[q], ORANGE, 3, dash='7 6')
        for p in LEFT:
            s.add(f'<circle cx="{x + 60}" cy="{y[p]}" r="7" fill="{INK if p in kept else "#fff"}" stroke="{INK}" stroke-width="2"/>')
            s.text(x + 48, y[p] + 5, t['names'][p], at='end', size=14)
        for q in RIGHT:
            s.rect(x + 122, y[q] - 17, 14, 34, SAND, INK, 1.6)
            s.text(x + 144, y[q] + 5, t['names'][q], at='start', size=14)
    return s


def ranks(t, num):
    s, x, y = Sheet(700, 270), [0, 86, 172], [84, 144, 204]
    held = [r[1] for r in ROUNDS]
    asked, down = dict.fromkeys(LEFT, 0), {p: [] for p in LEFT}
    for asks, _, _ in ROUNDS:
        for p, q in asks:
            asked[p] = SINGERS[p].index(q)
        for p in LEFT:
            down[p].append(asked[p])
    up = {q: [PLAYERS[q].index(h[q]) if q in h else None for h in held] for q in RIGHT}
    for left, word, lines in ((82, 'singers', down), (414, 'players', up)):
        s.text(left + 86, 28, t[word], size=16, bold=True)
        for i in range(3):
            s.line(left - 14, y[i], left + 186, y[i], '#d5d5d5', 1.2)
            s.text(left - 24, y[i] + 5, f'{t["wish"]} {i + 1}', GREY, at='end', size=14)
            s.text(left + x[i], 250, f'{t["round"]} {i + 1}', GREY, size=14)
        for k, (who, r) in enumerate(lines.items()):
            shift, colour = 12 * (k - 1), (BLUE, ORANGE, INK)[k]
            at = [(left + x[i], y[v] + shift) for i, v in enumerate(r) if v is not None]
            for a, b in zip(at, at[1:], strict=False):
                s.line(*a, *b, colour, 3.5)
            for a in at:
                s.dot(*a, colour, 6)
            same = [w for w, v in lines.items() if v[-1] == r[-1]]
            s.text(left + 196, y[r[-1]] + 5 + 12 * (k - 1) + (0 if len(same) == 1 else 4 * (2 * same.index(who) - 1)), t['names'][who], colour, at='start', size=15, bold=True)
    return s


def two(t, num):
    s = Sheet(700, 260)
    for left, plan, word in ((0, FIRST, 'sing'), (350, SECOND, 'play')):
        s.text(left + 175, 30, t[word], size=17, bold=True)
        y = pair(s, plan, [], left + 130, left + 220, 80, 68)
        for p, q in plan.items():
            for who, rank, x, at in ((p, SINGERS[p].index(q), left + 114, 'end'), (q, PLAYERS[q].index(p), left + 236, 'start')):
                s.text(x, y[who] - 2, t['names'][who], at=at, size=16)
                s.text(x, y[who] + 21, str(rank + 1), (BLUE, INK, ORANGE)[rank], at=at, size=19, bold=True)
    s.line(350, 50, 350, 240, '#c9c9c9', 1.2)
    return s


def aunts(t, num):
    s = Sheet(700, 270)
    for i, (who, coat) in enumerate(zip(t['aunts'].values(), AUNTS, strict=True)):
        x = 90 + 150 * i
        s.add(person(('alice', coat), x, 210, 1.0, 1 if i < 2 else -1))
        s.text(x, 240, who, size=15, bold=True)
    s.arrow(118, 150, 212, 150, INK, 2.6)
    s.arrow(268, 150, 362, 150, INK, 2.6)
    s.path('M382 104C340 34 140 34 102 92', stroke=INK, width=2.6)
    s.arrow(107, 84, 98, 100, INK, 2.6)
    s.line(478, 40, 478, 250, '#c9c9c9', 1.4, dash='6 6')
    s.add(person(('abel', dict(coat='#59636b', hair='#8a8177')), 580, 210, 1.0, -1))
    s.text(580, 240, t['cousin'], size=15, bold=True)
    for x, y, size in ((606, 92, 15), (626, 72, 19), (650, 46, 24)):
        s.text(x, y, 'z', GREY, size=size, italic=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((clerk, six, corridor, ranks, two, aunts, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
