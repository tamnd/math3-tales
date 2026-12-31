"""The four pictures of the workshop of D1 Chapter 12: the three drawings of the play, three heaps of cards, spoons and cups, the sheet of the painters."""
from math import cos, pi, sin

from kit import cat
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CUPS, HALL, KITCHEN, RING, SPOONS, ask, lines

TEXT = {
    'en': dict(
        drawing='drawing', heap='heap', taken='the card that one takes', knock=['The spoons knock', 'The cups knock'], sums=['the spoons', 'the cups'],
        jobs=['paint the hall', 'sweep the hall', 'varnish the floor', 'paint the stairs', 'carry the books', 'paint the reading room'],
        titles=['Three drawings: two with five letters and five numbers, and a ring of five letters',
                'Three heaps of four cards. The middle heap has two sevens. In each heap one card has a thick frame',
                'Two plans of spoons and cups side by side, with a number at each, and the sums below',
                'Six jobs as dots. Lines join the jobs that must not happen at the same time']),
    'vi': dict(
        drawing='hình', heap='chồng', taken='lá bài được rút', knock=['Thìa gõ cửa', 'Cốc gõ cửa'], sums=['thìa', 'cốc'],
        jobs=['sơn đại sảnh', 'quét đại sảnh', 'đánh véc-ni sàn', 'sơn cầu thang', 'khuân sách', 'sơn phòng đọc'],
        titles=['Ba hình vẽ: hai hình có năm chữ cái và năm con số, một hình là vòng năm chữ cái',
                'Ba chồng bốn lá bài. Chồng ở giữa có hai con bảy. Ở mỗi chồng có một lá viền đậm',
                'Hai cách ghép thìa với cốc cạnh nhau, bên mỗi cái có một con số, tổng ghi ở dưới',
                'Sáu việc là sáu chấm. Đường nối những việc không được làm cùng lúc']),
}


def disc(s, x, y, word, r=15):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.text(x, y + 6, word, size=16, bold=True)


def three(t, num):
    s = Sheet(700, 310)
    for i, lists in enumerate((HALL, KITCHEN)):
        x = 60 + 230 * i
        at = {p: (x, 66 + 52 * k) for k, p in enumerate(lists)} | {j: (x + 120, 66 + 52 * k) for k, j in enumerate(range(1, 6))}
        for a, b in lines(lists):
            s.line(*at[a], *at[b], INK, 2)
        for v, (px, py) in at.items():
            disc(s, px, py, str(v))
    at = {p: (592 + 82 * cos(-pi / 2 + 2 * pi * k / 5), 176 + 82 * sin(-pi / 2 + 2 * pi * k / 5)) for k, p in enumerate('ABCDE')}
    for a, b in RING:
        s.line(*at[a], *at[b], INK, 2)
    for v, (px, py) in at.items():
        disc(s, px, py, v)
    for i, x in enumerate((120, 350, 592)):
        s.text(x, 28, f'{t["drawing"]} {i + 1}', size=16, bold=True)
    return s


def heaps(t, num):
    s = Sheet(700, 210)
    for i, (cards, take) in enumerate(((['A', '9', 'Q', '4'], 'Q'), (['7', 'K', '7', '3'], 'K'), (['10', '2', '7', 'J'], '7'))):
        x = 24 + 226 * i
        s.text(x + 100, 26, f'{t["heap"]} {i + 1}', size=16, bold=True)
        for k, c in enumerate(cards):
            s.rect(x + 51 * k, 48, 46, 72, '#fff', BLUE if c == take else INK, 5 if c == take else 1.5, r=6)
            s.text(x + 51 * k + 23, 92, c, BLUE if c == take else INK, size=22, bold=c == take)
    s.rect(24, 158, 24, 34, '#fff', BLUE, 4, r=4)
    s.text(60, 181, t['taken'], at='start', size=15)
    s.add(cat(650, 200, .8, look=-1))
    return s


def sums_both(t, num):
    s = Sheet(700, 330)
    first = ask(SPOONS, CUPS)[0]
    second = {p: c for c, p in ask(CUPS, SPOONS)[0].items()}
    for left, plan, word in ((0, first, t['knock'][0]), (350, second, t['knock'][1])):
        y = {p: 76 + 48 * k for k, p in enumerate(SPOONS)} | {c: 76 + 48 * k for k, c in enumerate(CUPS)}
        s.text(left + 175, 32, word, size=17, bold=True)
        total = [0, 0]
        for p, c in plan.items():
            s.line(left + 120, y[p], left + 230, y[c], BLUE, 5)
        for p, c in plan.items():
            disc(s, left + 120, y[p], p)
            disc(s, left + 230, y[c], str(c))
            for side, x, r in ((0, left + 84, SPOONS[p].index(c) + 1), (1, left + 266, CUPS[c].index(p) + 1)):
                total[side] += r
                s.text(x, y[p if side == 0 else c] + 6, str(r), ORANGE, size=18, bold=True)
        for side, x in ((0, left + 100), (1, left + 250)):
            s.text(x, 278, str(total[side]), ORANGE, size=26, bold=True)
            s.text(x, 304, t['sums'][side], size=15)
        s.line(left + 60, 250, left + 290, 250, GREY, 1.4)
    s.line(350, 50, 350, 310, '#c9c9c9', 1.2)
    return s


def painters(t, num):
    s = Sheet(700, 280)
    at = [(110, 60), (320, 60), (215, 200), (520, 60), (420, 200), (590, 200)]
    for a, b in ((0, 1), (0, 2), (1, 2), (3, 4), (4, 5), (1, 4)):
        s.line(*at[a], *at[b], INK, 2.4)
    for (x, y), word in zip(at, t['jobs'], strict=True):
        s.add(f'<circle cx="{x}" cy="{y}" r="12" fill="{SAND}" stroke="{INK}" stroke-width="2.4"/>')
        s.text(x, y - 24 if y < 100 else y + 34, word, size=15, bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((three, heaps, sums_both, painters), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
