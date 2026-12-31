"""The four pictures of the workshop of D1 Chapter 9: the pattern with three plates, a corner of a house of grapes, heaps, and the board."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import KNIGHTS, PATTERN, PLATES, heaps

TEXT = {
    'en': dict(
        pattern='the pattern', plate='plate', high='highest', low='lowest', gone='all gone', stuck='stuck', white='white', black='black',
        titles=['On the left the pattern, a ring of six dots with a line from the top to the bottom. Beside it three plates with the pins 1 to 6 at the start',
                'Four grapes. The one in the middle holds three toothpicks, and each of the outer ones has only one so far',
                'Heaps of 2, 2, 1, 1 coins in two rows. Above they become 1, 1 and then nothing, below a single heap of 2 is left',
                'A board with the squares 1 to 9. White knights on 1 and 3, black ones on 7 and 9, and arrows from 1 to 6 and to 8']),
    'vi': dict(
        pattern='hình mẫu', plate='tấm', high='cao nhất', low='thấp nhất', gone='hết sạch', stuck='bị tắc', white='trắng', black='đen',
        titles=['Bên trái là hình mẫu, một vòng sáu chấm với một đường từ trên xuống dưới. Bên cạnh là ba tấm gỗ với ghim 1 đến 6 lúc bắt đầu',
                'Bốn quả nho. Quả ở giữa giữ ba que tăm, mỗi quả bên ngoài mới có một que',
                'Các chồng 2, 2, 1, 1 đồng xu xếp hai lần. Bên trên còn 1, 1 rồi hết, bên dưới còn lại một chồng 2 đồng',
                'Bàn cờ với các ô 1 đến 9. Mã trắng ở 1 và 3, mã đen ở 7 và 9, có mũi tên từ 1 đến 6 và đến 8']),
}
WOOD, STRAW, GRAPE, STICK, SILVER = '#a87b4f', '#f4ead8', '#8fae5d', '#c9a26b', '#c3c9d0'


def ring(x, y, r):
    return [(x + r * sin(pi * i / 3), y - r * cos(pi * i / 3)) for i in range(6)]


def plates(t, num):
    s = Sheet(700, 230)
    at = ring(88, 96, 62)
    for a, b in PATTERN:
        s.line(*at[a], *at[b], '#e2c9a0', 11)
    for x, y in at:
        s.dot(x, y, WOOD, 7)
    s.text(88, 212, t['pattern'], bold=True)
    for k, (name, threads) in enumerate(PLATES.items()):
        x = 266 + 173 * k
        s.rect(x - 80, 10, 160, 172, STRAW, WOOD, 2, r=6)
        at = dict(zip('123456', ring(x, 96, 62), strict=True))
        for a, b in threads:
            s.line(*at[a], *at[b], INK, 3)
        for v, (a, b) in at.items():
            s.dot(a, b, BLUE, 14, v)
        s.text(x, 212, f"{t['plate']} {name}", bold=True)
    return s


def corner(t, num):
    s = Sheet(700, 210)
    mid, ends = (350, 120), [(230, 165), (470, 165), (350, 35)]
    for x, y in ends:
        s.line(*mid, x, y, STICK, 6)
    for x, y in [*ends, mid]:
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="20" fill="{GRAPE}" stroke="{INK}" stroke-width="1.6"/>')
        s.add(f'<ellipse cx="{x - 8}" cy="{y - 8}" rx="6" ry="4" fill="#fff" opacity=".6"/>')
    return s


def coins(t, num):
    s = Sheet(700, 270)
    for r, largest in enumerate((True, False)):
        rows, done = heaps([2, 2, 1, 1], largest)
        low = 100 + 128 * r
        s.text(66, low - 20, t['high' if largest else 'low'], bold=True)
        for k, row in enumerate(rows):
            left = 150 + 195 * k
            here = [c for c in row if c]
            for i, c in enumerate(here):
                for h in range(c):
                    s.rect(left + 40 * i, low - 16 - 17 * h, 34, 15, SILVER, INK, 1.4, r=4)
                s.text(left + 40 * i + 17, low + 20, str(c))
            if k + 1 < len(rows):
                s.arrow(left + 40 * len(here) + 6, low - 14, left + 185, low - 14, INK, 2, head=9)
        end = 150 + 195 * (len(rows) - 1) + (10 if done else 60)
        s.text(end, low - 9, t['gone' if done else 'stuck'], ORANGE, at='start', bold=True)
    s.line(20, 134, 680, 134, GREY, 1)
    return s


def board(t, num):
    s = Sheet(700, 270)
    w, x0, y0 = 78, 233, 18

    def mid(v):
        return x0 + w * ((v - 1) % 3) + w / 2, y0 + w * ((v - 1) // 3) + w / 2
    for v in range(1, 10):
        x, y = mid(v)
        s.rect(x - w / 2, y - w / 2, w, w, '#efe3cb' if v % 2 else '#d9c6a4', INK, 1.2, r=0)
        s.text(x + (w / 2 - 12) * (1 if v in (6, 8) else -1), y - w / 2 + 19, str(v), GREY, size=15)
    for v in KNIGHTS[1]:
        (a, b), (c, d) = mid(1), mid(v)
        long = ((c - a) ** 2 + (d - b) ** 2) ** .5
        ux, uy = (c - a) / long, (d - b) / long
        s.arrow(a + 22 * ux, b + 22 * uy, c - 8 * ux, d - 8 * uy, ORANGE, 4, head=12)
    for v, dark in ((1, 0), (3, 0), (7, 1), (9, 1)):
        x, y = mid(v)
        s.dot(x, y, INK if dark else '#fff', 19)
        s.ring(x, y, 19, colour=INK, width=2, dash='')
    s.text(200, mid(2)[1] + 6, t['white'], at='end', bold=True)
    s.text(200, mid(8)[1] + 6, t['black'], at='end', bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((plates, corner, coins, board), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
