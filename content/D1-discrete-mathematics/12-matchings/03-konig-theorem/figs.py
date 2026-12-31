"""The seven pictures of D1 12.3: the washing-up, two paper jobs, five guards, the table with rulers and three aunts."""
from kit import person
from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import BENCH, GUARDS, JOBS, KNOWS, LINES, PAPER, PEOPLE, PLAN, REAL

TEXT = {
    'en': dict(
        names=dict(postman='postman', barber='barber', teacher='teacher', innkeeper='innkeeper', tailor='tailor', weaver='weaver', baker='baker',
                   plates='plates', spoons='spoons', glasses='glasses', pots='pots', bowls='bowls', trays='trays', floor='floor',
                   praise='praise the soup', pudding='finish the pudding'),
        pair='a pair', guard='a guard', out='people outside', worst='the worst group', known='the jobs that it knows', other='the other jobs', none='no ribbon',
        road=[('Seven for seven', 'four know only two jobs'), ('Missing', 'the worst group: two'), ('Paper jobs', 'invent two, subtract two'),
              ('Guards', 'the worst group shows them'), ('Equal numbers', 'always, with two sides'), ('Three aunts', 'without sides it fails')],
        titles=['Seven people and seven jobs with fifteen ribbons. A frame is drawn round the first four people and round the plates and the spoons',
                'The same board with two more cards below, to which ribbons run from everybody. Seven thick pairs',
                'Five thick pairs, and shields on the tailor, the weaver, the baker, the plates and the spoons',
                'Four boxes: people outside, the worst group, the jobs that it knows, the other jobs. Shields stand on the first and the third',
                'A table with seven rows and seven columns of zeros and ones. Three rulers lie on rows and two on columns, and five ones are in circles',
                'Three aunts in a triangle. One line is thick, and two of the aunts have a shield',
                'Six steps: seven for seven, missing, paper jobs, guards, equal numbers, three aunts']),
    'vi': dict(
        names=dict(postman='đưa thư', barber='thợ cạo', teacher='cô giáo', innkeeper='chủ quán', tailor='thợ may', weaver='thợ dệt', baker='thợ bánh',
                   plates='đĩa', spoons='thìa', glasses='cốc', pots='nồi', bowls='bát', trays='khay', floor='sàn nhà',
                   praise='khen súp ngon', pudding='ăn nốt bánh'),
        pair='một cặp', guard='một lính gác', out='người ngoài nhóm', worst='nhóm thiếu nhiều nhất', known='những việc nhóm biết', other='những việc khác', none='không có dải nào',
        road=[('Bảy người, bảy việc', 'bốn người chỉ biết hai'), ('Số thiếu', 'nhóm thiếu nhiều nhất: hai'), ('Việc bằng giấy', 'thêm hai, rồi bớt hai'),
              ('Lính gác', 'nhóm ấy chỉ chỗ'), ('Hai số bằng nhau', 'cứ có hai bên là được'), ('Ba bà cô', 'thiếu hai bên thì hỏng')],
        titles=['Bảy người và bảy việc với mười lăm dải ruy băng. Có khung quanh bốn người đầu và quanh đĩa với thìa',
                'Vẫn tấm bảng ấy, thêm hai tấm thẻ ở dưới, ai cũng có dải tới đó. Bảy cặp nét đậm',
                'Năm cặp nét đậm, và khiên ở thợ may, thợ dệt, thợ bánh, đĩa và thìa',
                'Bốn khung: người ngoài nhóm, nhóm thiếu nhiều nhất, những việc nhóm biết, những việc khác. Khiên ở khung thứ nhất và khung thứ ba',
                'Bảng bảy hàng bảy cột gồm số 0 và số 1. Ba cây thước nằm trên hàng, hai cây trên cột, năm số 1 được khoanh tròn',
                'Ba bà cô thành tam giác. Một cạnh nét đậm, hai bà có khiên',
                'Sáu bước: bảy người bảy việc, số thiếu, việc bằng giấy, lính gác, hai số bằng nhau, ba bà cô']),
}
THIN = '#a9a9a9'
AUNTS = [('alice', dict(coat='#7a4f6d', hair='#9a9a9a')), ('alice', dict(coat='#4f6d7a', hair='#c9c2b8')), ('alice', dict(coat='#8a6a2f', hair='#777'))]


def shield(s, x, y, k=1.0):
    """A guard: an orange shield with a white cross."""
    s.path(f'M{x - 14 * k:.1f} {y - 14 * k:.1f}H{x + 14 * k:.1f}V{y + 2 * k:.1f}C{x + 14 * k:.1f} {y + 12 * k:.1f} {x + 5 * k:.1f} {y + 16 * k:.1f} {x:.1f} {y + 19 * k:.1f}'
           f'C{x - 5 * k:.1f} {y + 16 * k:.1f} {x - 14 * k:.1f} {y + 12 * k:.1f} {x - 14 * k:.1f} {y + 2 * k:.1f}z', ORANGE, '#fff', 2)
    s.line(x, y - 9 * k, x, y + 11 * k, '#fff', 2.5)
    s.line(x - 9 * k, y - 2 * k, x + 9 * k, y - 2 * k, '#fff', 2.5)


def key(s, t, y):
    s.line(200, y, 240, y, BLUE, 6)
    s.text(252, y + 6, t['pair'], at='start', size=15)
    shield(s, 392, y - 3, .8)
    s.text(414, y + 6, t['guard'], at='start', size=15)


def board(s, t, jobs, pairs=(), marks=(), dy=44, y0=34):
    left, right = {p: y0 + i * dy for i, p in enumerate(PEOPLE)}, {j: y0 + i * dy for i, j in enumerate(jobs)}
    lines = LINES + [(p, j) for p in PEOPLE for j in jobs if j in PAPER]
    for p, j in lines:
        if (p, j) not in pairs and j in PAPER:  # everybody knows a paper job: only the two ends are drawn
            up = right[j] - left[p]
            s.line(240, left[p], 266, left[p] + .13 * up, '#a8874f', 1.4, dash='4 3')
            s.line(410, right[j] - .15 * up, 440, right[j], '#a8874f', 1.4, dash='4 3')
        elif (p, j) not in pairs:
            s.line(240, left[p], 440, right[j], THIN, 1.8)
    for p, j in pairs:
        s.line(240, left[p], 440, right[j], ORANGE if j in PAPER else BLUE, 6)
    ends = {e for pair in pairs for e in pair}
    for x, side, at in ((240, left, 'end'), (440, right, 'start')):
        for name, y in side.items():
            if name in marks:
                shield(s, x, y)
            else:
                fill = (ORANGE if name in PAPER else BLUE) if name in ends else '#fff'
                s.add(f'<circle cx="{x}" cy="{y}" r="8" fill="{fill}" stroke="{INK if fill == "#fff" else fill}" stroke-width="2"/>')
            s.text(x + (-24 if at == 'end' else 24), y + 6, t['names'][name], at=at, size=16, bold=name in PAPER)


def seven(t, num):
    s = Sheet(700, 330)
    s.rect(112, 14, 146, 172, SAND, INK, 1.5, r=10)
    s.rect(422, 14, 110, 84, SAND, INK, 1.5, r=10)
    board(s, t, JOBS)
    return s


def paper(t, num):
    s = Sheet(700, 420)
    board(s, t, JOBS + PAPER, PLAN)
    return s


def five(t, num):
    s = Sheet(700, 370)
    s.rect(112, 14, 146, 172, SAND, INK, 1.5, r=10)
    board(s, t, JOBS, REAL, GUARDS)
    key(s, t, 346)
    return s


def boxes(t, num):
    s = Sheet(700, 260)
    s.line(280, 66, 420, 66, THIN, 5)
    s.line(280, 76, 420, 180, THIN, 5)
    s.line(280, 180, 420, 76, THIN, 5)
    for x, y, word, mark in ((60, 34, 'out', True), (60, 156, 'worst', False), (420, 34, 'known', True), (420, 156, 'other', False)):
        s.rect(x, y, 220, 64, SAND if word in ('worst', 'known') else '#fff', INK, r=10)
        s.text(x + (124 if mark else 110), y + 38, t[word], bold=word == 'worst', size=16)
        if mark:
            shield(s, x + 24, y + 30, .9)
    s.line(280, 206, 420, 206, ORANGE, 2.5, dash='6 6')
    s.text(350, 234, t['none'], ORANGE, size=15, bold=True)
    return s


def table(t, num):
    s, x0, y0, w, h = Sheet(700, 350), 190, 38, 64, 42
    for k, j in enumerate(JOBS):
        s.text(x0 + w * k + w / 2, 24, t['names'][j], size=14)
    for i, p in enumerate(PEOPLE):
        s.text(x0 - 26, y0 + h * i + h / 2 + 6, t['names'][p], at='end', size=16)
        if p in GUARDS:
            s.rect(x0 - 12, y0 + h * i + 5, 7 * w + 24, h - 10, ORANGE, None, r=4, opacity=.28)
    for k, j in enumerate(JOBS):
        if j in GUARDS:
            s.rect(x0 + w * k + 13, y0 - 6, w - 26, 7 * h + 12, ORANGE, None, r=4, opacity=.28)
    for i, p in enumerate(PEOPLE):
        for k, j in enumerate(JOBS):
            x, y, one = x0 + w * k + w / 2, y0 + h * i + h / 2, j in KNOWS[p]
            if (p, j) in REAL:
                s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="{BLUE}" stroke-width="3"/>')
            s.text(x, y + 6, '1' if one else '0', INK if one else '#8a8a8a', bold=one)
    return s


def aunts(t, num):
    s, at = Sheet(700, 270), [(210, 40), (350, 150), (490, 40)]
    for a, b in ((0, 1), (1, 2)):
        s.line(*at[a], *at[b], THIN, 2)
    s.line(*at[0], *at[2], BLUE, 6)
    for (x, y), who, look in zip(at, AUNTS, (1, 1, -1), strict=True):
        s.add(person(who, x + (-46 if x < 300 else 46), y + 108, 1.05, look, None))
    shield(s, *at[0])
    shield(s, *at[1])
    s.dot(*at[2], BLUE, 9)
    s.line(560, 200, 596, 200, BLUE, 6)
    s.text(608, 206, t['pair'], at='start', size=14)
    shield(s, 578, 232, .8)
    s.text(600, 240, t['guard'], at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((seven, paper, five, boxes, table, aunts, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert len(BENCH) == 4
both(draw, TEXT)
