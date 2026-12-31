"""The seven pictures of D1 16.6. The places and the ways come from sums.py."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import NET, PLACES, SOUP, STEPS, WAYS

AT = {'H': (60, 200), 'A': (205, 95), 'B': (205, 290), 'C': (355, 200), 'D': (505, 95), 'E': (505, 290), 'F': (635, 200)}
SPOON = [(60, 200), (75, 60), (200, 18), (355, 18), (460, 30), (505, 95)]  # the long groove from H to D runs round A

TEXT = {
    'en': dict(harbour='harbour', after='after round', settled='settled', opened='open', other='another way', border='border', pays='pays you 2', costs='costs', soup='soup', sec='s', cables='cables', total='together',
               road=[('Soup in grooves', 'first come, shortest way'), ('The board', 'one number each'), ('Settle the nearest', 'round after round'),
                     ('The first open one', 'why it is final'), ('The ferryman', 'no negative lengths'), ('Two trees', '20 and 18')],
               titles=['A graph with the harbour H, the islands A to F and eleven ways with their minutes', 'The same chart with soup in the grooves after 5 seconds',
                       'Four small charts: after round 1, 2, 5 and 6, with the numbers of the board', 'The chart at the start of round 4 with a border between settled and open places and two ways across it',
                       'Three places H, A, B: 2 from H to A, 3 from H to B, and an arrow from B to A with minus 2', 'Two trees on the same chart, with the sums 20 and 18',
                       'Six steps: soup in grooves, the board, settle the nearest, the first open island, the ferryman, two trees']),
    'vi': dict(harbour='cảng', after='sau vòng', settled='đã chốt', opened='còn mở', other='một đường khác', border='ranh giới', pays='cho bạn 2 xu', costs='mất', soup='súp', sec='giây', cables='dây cáp', total='cộng lại',
               road=[('Súp trong rãnh', 'tới trước là ngắn nhất'), ('Tấm bảng', 'mỗi đảo một số'), ('Chốt đảo gần nhất', 'hết vòng này đến vòng khác'),
                     ('Đảo đầu tiên chưa chốt', 'vì sao là số cuối cùng'), ('Ông lái đò', 'không có độ dài âm'), ('Hai cái cây', '20 và 18')],
               titles=['Đồ thị có cảng H, các đảo từ A đến F và mười một lối nước kèm số phút', 'Vẫn hải đồ ấy với súp trong rãnh sau 5 giây',
                       'Bốn hải đồ nhỏ: sau vòng 1, 2, 5 và 6, với các số trên bảng', 'Hải đồ lúc bắt đầu vòng 4, có ranh giới giữa nơi đã chốt và nơi còn mở, và hai đường vượt qua',
                       'Ba nơi H, A, B: từ H đến A là 2, từ H đến B là 3, và một mũi tên từ B đến A ghi trừ 2', 'Hai cái cây trên cùng một hải đồ, với tổng 20 và 18',
                       'Sáu bước: súp trong rãnh, tấm bảng, chốt đảo gần nhất, đảo đầu tiên chưa chốt, ông lái đò, hai cái cây']),
}


def smooth(points, steps=14):
    """Many points on a round line through the given points."""
    out, p = [], [points[0], *points, points[-1]]
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for k in range(steps):
            u = k / steps
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u**3) for j in (0, 1)))
    return [*out, points[-1]]


def groove(e):
    return smooth(SPOON) if e == 'HD' else [AT[e[0]], AT[e[1]]]


def part(points, share):
    """The first part of a line of points, share from 0 to 1 of its length."""
    lengths = [hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(points, points[1:], strict=False)]
    left, out = share * sum(lengths), [points[0]]
    for a, b, d in zip(points, points[1:], lengths, strict=False):
        if left <= d:
            return [*out, (a[0] + (b[0] - a[0]) * left / d, a[1] + (b[1] - a[1]) * left / d)]
        out.append(b)
        left -= d
    return out


def chart(s, k=1, x0=0, y0=0, colours=None, thick=(), labels=None, minutes=True, soft=False, size=17):
    """The chart, k times as large, with its corner at (x0, y0). labels are the words beside the places."""
    move = lambda p: (x0 + k * p[0], y0 + k * p[1])
    for e in WAYS:
        s.curve([move(p) for p in groove(e)], ORANGE if e in thick else GREY, 5 * max(k, .7) if e in thick else (1.2 if soft else 2))
    if minutes:
        for e, w in WAYS.items():
            x, y = (270, 18) if e == 'HD' else ((AT[e[0]][0] + AT[e[1]][0]) / 2, (AT[e[0]][1] + AT[e[1]][1]) / 2)
            x, y = move((x, y))
            s.dot(x, y, '#fff', 12)
            s.text(x, y + 6, w, size=size)
    for v in PLACES:
        x, y = move(AT[v])
        s.dot(x, y, (colours or {}).get(v, BLUE), 15 if k == 1 else 11, v)
        if labels and v in labels:
            below = AT[v][1] > 250 or v in 'HCF'
            s.text(x, y + (27 if below else -16) if k < 1 else y + (34 if below else -22), labels[v], size=size, bold=True)


def first(t, num):
    s = Sheet(700, 335)
    chart(s, colours={'H': INK})
    s.text(60, 240, t['harbour'], size=16)
    return s


def soup(t, num):
    s = Sheet(700, 335)
    chart(s, minutes=False, colours={'H': INK})
    for e, share in (('HA', 5 / 7), ('HB', 1), ('HD', 5 / 14), ('BC', 2 / 5), ('AB', 1)):
        s.curve(part(groove(e), share), ORANGE, 9)
    for v in PLACES:
        s.dot(*AT[v], INK if v == 'H' else ORANGE if v in 'AB' else BLUE, 15, v)
    s.text(60, 240, 0, size=16, bold=True)
    s.text(205, 330, f"3 {t['sec']}", size=16, bold=True)
    s.text(205, 68, f"5 {t['sec']}", size=16, bold=True)
    return s


def four(t, num):
    s = Sheet(700, 480)
    for i, r in enumerate((1, 2, 5, 6)):
        x0, y0 = 10 + (i % 2) * 350, 36 + (i // 2) * 240
        done = {u: d for u, d, _ in STEPS[:r]}
        before = {}
        for _, _, b in STEPS[:r]:
            before |= {v: p for v, (_, p) in b.items()}
        thick = {next(e for e in WAYS if set(e) == {v, p}) for v, p in before.items()}
        labels = {v: str(d) for v, d in done.items()} | {v: str(d) for v, (d, _) in STEPS[r - 1][2].items()}
        chart(s, .49, x0, y0, {v: BLUE if v in done else GREY for v in PLACES}, thick, labels, minutes=False, size=16)
        s.text(x0 + 168, y0 - 14, f"{t['after']} {r}", size=16, bold=True)
    s.line(350, 14, 350, 466, GREY, 1)
    s.line(14, 240, 686, 240, GREY, 1)
    return s


def border(t, num):
    s = Sheet(700, 335)
    chart(s, soft=True, colours={v: BLUE if v in 'HAB' else GREY for v in PLACES}, minutes=False)
    s.curve(smooth([(292, 3), (270, 120), (285, 220), (280, 325)]), INK, 2)
    s.curve(groove('HD'), ORANGE, 4)
    s.curve(smooth([(505, 95), (440, 130), (355, 200)]), ORANGE, 4)
    s.curve([AT['H'], AT['B'], AT['C']], BLUE, 5)
    for v, d in (('H', 0), ('A', 5), ('B', 3), ('C', 8), ('D', 14)):
        x, y = AT[v]
        s.dot(x, y, BLUE if v in 'HAB' else GREY, 15, v)
        s.text(x + (0 if v != 'D' else 26), y + (-22 if v == 'A' else 36 if v != 'D' else 6), d, at='middle' if v != 'D' else 'start', size=18, bold=True)
    s.text(270, 62, t['settled'], at='end', size=15)
    s.text(292, 62, t['opened'], at='start', size=15)
    s.text(408, 140, t['other'], ORANGE, at='end', size=15)
    return s


def pence(t, num):
    s = Sheet(700, 270)
    h, a, b = (150, 135), (430, 50), (430, 220)
    s.line(*h, *a, GREY, 2.5)
    s.line(*h, *b, GREY, 2.5)
    s.arrow(430, 200, 430, 71, ORANGE, 3.5)
    s.text(280, 76, 2, size=20, bold=True)
    s.text(280, 202, 3, size=20, bold=True)
    s.text(446, 141, f"\u22122: {t['pays']}", ORANGE, at='start', size=17, bold=True)
    for v, p in (('H', h), ('A', a), ('B', b)):
        s.dot(*p, INK if v == 'H' else BLUE, 17, v)
    return s


def trees(t, num):
    s = Sheet(700, 240)
    for i, (tree, word) in enumerate(((SOUP, t['soup']), (NET, t['cables']))):
        x0 = 10 + 350 * i
        chart(s, .49, x0, 40, {'H': INK}, tree, None, minutes=False)
        s.text(x0 + 168, 26, f"{word}, {t['total']} {sum(WAYS[e] for e in tree)}", size=16, bold=True)
        for e in sorted(tree):
            (a, b), (c, d) = AT[e[0]], AT[e[1]]
            x, y = x0 + .49 * (a + c) / 2, 40 + .49 * (b + d) / 2
            s.dot(x, y, '#fff', 9.5)
            s.text(x, y + 5, WAYS[e], size=15, bold=True)
    s.line(350, 14, 350, 226, GREY, 1)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((first, soup, four, border, pence, trees, road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
