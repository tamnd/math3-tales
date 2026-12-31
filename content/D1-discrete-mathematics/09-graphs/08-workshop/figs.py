"""The six pictures of the workshop of D1 Chapter 9: the pattern with three plates, a corner of a house of grapes, the two places, heaps, the board, and its ring."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import KNIGHTS, PATTERN, PLATES, heaps

TEXT = {
    'en': dict(
        pattern='the pattern', plate='plate', high='highest', low='lowest', gone='all gone', stuck='stuck', white='white', black='black', above='one place above', below='one place below', rings=['start', 'after 16 moves', 'never'],
        titles=['On the left the pattern, a ring of six dots with a line from the top to the bottom. Beside it three plates with the pins 1 to 6 at the start',
                'Four grapes. The one in the middle holds three toothpicks, and each of the outer ones has only one so far',
                'Three dark grapes in a triangle. A green grape stands above them and one below them, each joined to all three by toothpicks of the same length',
                'Heaps of 2, 2, 1, 1 coins in two rows. Above they become 1, 1 and then nothing, below a single heap of 2 is left',
                'A board with the squares 1 to 9. White knights on 1 and 3, black ones on 7 and 9, and arrows from 1 to 6 and to 8',
                'Three rings with the squares 1, 6, 7, 2, 9, 4, 3, 8. White on 1 and 3 with black on 7 and 9, then exchanged, then white on 1 and 9 with black on 3 and 7. Square 5 stands alone inside']),
    'vi': dict(
        pattern='hình mẫu', plate='tấm', high='cao nhất', low='thấp nhất', gone='hết sạch', stuck='bị tắc', white='trắng', black='đen', above='một chỗ ở trên', below='một chỗ ở dưới', rings=['lúc đầu', 'sau 16 nước', 'không bao giờ'],
        titles=['Bên trái là hình mẫu, một vòng sáu chấm với một đường từ trên xuống dưới. Bên cạnh là ba tấm gỗ với ghim 1 đến 6 lúc bắt đầu',
                'Bốn quả nho. Quả ở giữa giữ ba que tăm, mỗi quả bên ngoài mới có một que',
                'Ba quả nho đen làm thành tam giác. Một quả xanh ở trên và một quả xanh ở dưới, mỗi quả nối với cả ba quả đen bằng những que tăm dài bằng nhau',
                'Các chồng 2, 2, 1, 1 đồng xu xếp hai lần. Bên trên còn 1, 1 rồi hết, bên dưới còn lại một chồng 2 đồng',
                'Bàn cờ với các ô 1 đến 9. Mã trắng ở 1 và 3, mã đen ở 7 và 9, có mũi tên từ 1 đến 6 và đến 8',
                'Ba chiếc vòng với các ô 1, 6, 7, 2, 9, 4, 3, 8. Trắng ở 1 và 3, đen ở 7 và 9, rồi đổi chỗ, rồi trắng ở 1 và 9, đen ở 3 và 7. Ô 5 đứng một mình bên trong']),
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
        grape(s, x, y, GRAPE)
    return s


def grape(s, x, y, fill, k=1.0):
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{24 * k:.1f}" ry="{20 * k:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>')
    s.add(f'<ellipse cx="{x - 8 * k:.1f}" cy="{y - 8 * k:.1f}" rx="{6 * k:.1f}" ry="{4 * k:.1f}" fill="#fff" opacity=".6"/>')


def places(t, num):
    """Three dark grapes on a circle of radius .62 and the two points at distance 1 from all of them, seen from a little above."""
    s = Sheet(700, 340)
    far, tilt, one = .62, pi / 10, 165

    def flat(x, y, z):
        return 350 + one * x, 170 + one * (y * sin(tilt) - z * cos(tilt))
    dark = [(far * cos(a), far * sin(a), 0) for a in (.35, .35 + 2 * pi / 3, .35 + 4 * pi / 3)]
    high = (1 - far ** 2) ** .5
    green = [(0, 0, high), (0, 0, -high)]
    assert all(abs(sum((p - q) ** 2 for p, q in zip(d, g, strict=True)) - 1) < 1e-9 for d in dark for g in green)
    for i in range(3):
        s.line(*flat(*dark[i]), *flat(*dark[i - 1]), GREY, 1.2)
    s.line(*flat(0, 0, 1.0), *flat(0, 0, -1.0), INK, 1.8, '6 6')
    s.dot(*flat(0, 0, 0), INK, 4)
    for g in green:
        for d in dark:
            s.line(*flat(*g), *flat(*d), STICK, 5)
    for d in sorted(dark, key=lambda d: d[1]):
        grape(s, *flat(*d), '#4b3a5e', .8)
    for g, words in zip(green, (t['above'], t['below']), strict=True):
        x, y = flat(*g)
        grape(s, x, y, GRAPE, .8)
        s.text(x + 34, y + 5, words, at='start', bold=True)
    return s


def jumps(t, num):
    s = Sheet(700, 250)
    way = [1, 6, 7, 2, 9, 4, 3, 8]
    assert all(way[(i + 1) % 8] in KNIGHTS[way[i]] for i in range(8))
    for x, white, black, words in ((120, (1, 3), (7, 9), t['rings'][0]), (350, (7, 9), (1, 3), t['rings'][1]), (580, (1, 9), (3, 7), t['rings'][2])):
        at = {v: (x + 84 * sin(pi * i / 4), 106 - 84 * cos(pi * i / 4)) for i, v in enumerate(way)}
        for i in range(8):
            s.line(*at[way[i]], *at[way[i - 1]], INK, 2.5)
        for v, (a, b) in (at | {5: (x, 106)}).items():
            s.dot(a, b, INK if v in black else '#fff' if v in white else '#efe3cb', 17)
            s.ring(a, b, 17, colour=INK if v in white + black else GREY, width=2.2 if v in white + black else 1.2, dash='')
            s.text(a, b + 6, str(v), '#fff' if v in black else INK if v in white else GREY, bold=v in white + black)
        s.text(x, 236, words, bold=True)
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
                s.text((left + 40 * len(here) + 6 + left + 185) / 2, low - 24, f'+{here[0]}', ORANGE, size=15, bold=True)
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
    for n, (picture, title) in enumerate(zip((plates, corner, places, coins, board, jumps), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
