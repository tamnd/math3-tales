"""The pictures of the workshop of chapter 12, drawn from the numbers in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both

from sums import FACE, ROW, STEPS, after, meets, twenty, walk

RED, PAPER = '#b3372b', '#e9d3a8'
TINT = ('#c2580a', '#e08a3c', '#f0b987')
TEXT = {
    'en': dict(
        places=['garden', 'tea house', 'kite loft', 'orchard', 'ferry'], none='no meeting', evening=['1st evening', '2nd evening', '3rd evening'],
        throws='number of throws', more='after 64 throws not at home', two=['from card 1', 'from card 6'], cards='card',
        titles=['The map with the last print at the tea house, three bowls in the garden, and a bar with 1/3, 2/9 and 4/27',
                'A row of 52 cards in four lines, with one bean on card 1 and another one on card 6',
                'Twenty strips: fourteen of them have the length 2 or 4, and one has the length 64',
                'The same row of cards. The walk from card 1 and the walk from card 6 meet on card 24 and go on together to card 50',
                'A paper tiger stands on the map at the tea house, beside it lie a coin and a die']),
    'vi': dict(
        places=['khu vườn', 'quán trà', 'gác diều', 'vườn quả', 'bến phà'], none='không gặp', evening=['tối thứ nhất', 'tối thứ hai', 'tối thứ ba'],
        throws='số lần tung', more='sau 64 lần tung vẫn chưa về nhà', two=['từ lá 1', 'từ lá 6'], cards='lá',
        titles=['Bản đồ với dấu chân cuối cùng ở quán trà, ba bát sữa ở khu vườn, và một thanh chia thành 1/3, 2/9 và 4/27',
                'Một hàng 52 lá bài xếp thành bốn dòng, một hạt đậu trên lá thứ 1 và một hạt trên lá thứ 6',
                'Hai mươi vạch: mười bốn vạch dài 2 hoặc 4, và một vạch dài 64',
                'Vẫn hàng bài ấy. Đường đi từ lá 1 và đường đi từ lá 6 gặp nhau ở lá 24 rồi cùng đi đến lá 50',
                'Con cọp giấy đứng ở quán trà trên tấm bản đồ, bên cạnh là một đồng xu và một con xúc xắc']),
}
SPOT = ((350, 146), (350, 44), (570, 146), (350, 248), (130, 146))


def bowls(t, num):
    s = Sheet(700, 384)
    for i in range(1, 5):
        s.line(*SPOT[0], *SPOT[i], '#cfc8b6', 3)
        s.line(*SPOT[i], *SPOT[i % 4 + 1], '#cfc8b6', 3)
    for i, (x, y) in enumerate(SPOT):
        s.rect(x - 84, y - 34, 168, 68, '#eef3f8' if i else '#e3eedd', INK, 1.6, r=12)
        s.text(x, y - 10, t['places'][i], bold=True)
    s.add(kit.paw(350, 62, 1.5, ORANGE))
    for n in range(3):
        s.dot(316 + 34 * n, 160, BLUE, 15)
        s.dot(316 + 34 * n, 160, '#fff', 12)
        s.text(316 + 34 * n, 166, n + 1, BLUE, bold=True)
    x = 40
    for n, p in enumerate(meets((('garden',) * 3), after('tea'))):
        w = 620 * float(p)
        s.rect(x, 312, w, 40, TINT[n], INK, 1.2)
        s.text(x + w / 2, 338, str(p), '#fff' if n < 2 else INK, bold=True)
        s.text(x + w / 2, 374, t['evening'][n], size=14)
        x += w
    s.rect(x, 312, 660 - x, 40, '#fff', INK, 1.2)
    s.text((x + 660) / 2, 338, t['none'], size=14)
    return s


def suit(s, k, x, y):
    if k == 0:
        s.path(f'M{x} {y + 6}C{x - 13} {y - 4} {x - 5} {y - 12} {x} {y - 5}C{x + 5} {y - 12} {x + 13} {y - 4} {x} {y + 6}z', fill=RED)
    elif k == 1:
        s.poly([(x, y - 8), (x + 6, y), (x, y + 8), (x - 6, y)], RED)
    elif k == 2:
        s.path(f'M{x} {y - 8}C{x + 14} {y + 2} {x + 5} {y + 9} {x + 1} {y + 3}L{x + 3} {y + 9}H{x - 3}L{x - 1} {y + 3}C{x - 5} {y + 9} {x - 14} {y + 2} {x} {y - 8}z', fill=INK)
    else:
        for a, b in ((0, -5), (-4.5, 1.5), (4.5, 1.5)):
            s.dot(x + a, y + b, INK, 4)
        s.path(f'M{x} {y}L{x + 3} {y + 9}H{x - 3}z', fill=INK)


def place(n):
    """The middle of card n, counted from 1."""
    return 52 + 49.6 * ((n - 1) % 13), 46 + 88 * ((n - 1) // 13)


def cards(s, ways=((), ())):
    for n, (v, k) in enumerate(ROW, 1):
        x, y = place(n)
        one, two = (n in w for w in ways)
        s.rect(x - 21, y - 31, 42, 62, '#f3e3c3' if one and two else '#fbe3cd' if one else '#d9e7f5' if two else '#fff', INK, 1.3, r=5)
        s.text(x, y - 8, FACE[v], RED if k < 2 else INK, size=18, bold=True)
        suit(s, k, x, y + 14)
        s.text(x, y + 45, n, GREY, size=11)


def bean(s, x, y, colour):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="6" fill="{colour}" stroke="#fff" stroke-width="1.6" transform="rotate(-20 {x} {y})"/>')


def lay(t, num):
    s = Sheet(700, 376)
    cards(s)
    for n, c in ((1, ORANGE), (6, BLUE)):
        x, y = place(n)
        bean(s, x + 13, y - 27, c)
    return s


def walks(t, num):
    s = Sheet(700, 406)
    ways = walk(STEPS, 1), walk(STEPS, 6)
    cards(s, ways)
    for w, c, d in zip(ways, (ORANGE, BLUE), (-7, 7), strict=True):
        for n in w:
            x, y = place(n)
            bean(s, x + (d if n in ways[0] and n in ways[1] else 0), y - 31, c)
    for k, (c, words) in enumerate(zip((ORANGE, BLUE), t['two'], strict=True)):
        bean(s, 230 + 160 * k, 388, c)
        s.text(248 + 160 * k, 393, words, at='start', size=15)
    return s


def tries(t, num):
    s = Sheet(700, 372)
    left, unit = 50, 9.6
    for v in (0, 16, 32, 48, 64):
        s.line(left + unit * v, 14, left + unit * v, 318, PALE if v else GREY, 1.5)
        s.text(left + unit * v, 338, v, size=14)
    for k, (n, home) in enumerate(twenty()):
        y = 20 + 14.8 * k
        s.rect(left, y, unit * n, 9, BLUE if home else RED, r=2)
        if not home:
            s.rect(left + unit * 30, y - 24, unit * 20, 19, '#fff')
            s.text(left + unit * 40, y - 9, t['more'], RED, size=14, bold=True)
    s.text(left + unit * 32, 362, t['throws'], size=15)
    return s


def tiger(s, x, y, k=1.0):
    s.add(f'<g transform="translate({x} {y}) scale({k})">')
    s.path('M-20 -8C-44 -10 -46 -40 -34 -52L-28 -50C-36 -36 -34 -20 -18 -20z', fill=PAPER, stroke=INK, width=1.4)
    s.path('M-22 0L-24 -40Q-22 -72 2 -76L20 -70L46 -62L46 -53L20 -54L20 -30L22 0L8 0L4 -20L-6 -20L-8 0z', fill=PAPER, stroke=INK, width=1.4)
    s.poly([(-20, -112), (-18, -128), (-4, -118), (10, -118), (24, -128), (26, -112), (24, -88), (12, -76), (-8, -76), (-20, -88)], PAPER, INK, 1.4)
    for a in (-30, -42, -54):
        s.line(-22, a, -6, a + 4, ORANGE, 4)
    for a in (-6, 3, 12):
        s.line(a, -116, a, -106, ORANGE, 3.4)
    for a in (28, 36):
        s.line(a, -66, a, -55, ORANGE, 3)
    s.dot(-6, -98, INK, 2.6)
    s.dot(13, -98, INK, 2.6)
    s.poly([(0, -91), (8, -91), (4, -86)], INK)
    s.curve([(-4, -83), (0, -81), (4, -85), (8, -81), (12, -83)], INK, 1.6)
    s.add('</g>')


def table(t, num):
    s = Sheet(700, 372)
    s.poly([(110, 112), (520, 112), (610, 352), (20, 352)], '#f7efdc', INK, 1.6)
    spots = ((316, 236), (316, 148), (494, 236), (316, 324), (134, 236))
    for i in range(1, 5):
        s.line(*spots[0], *spots[i], '#d6c9a8', 5)
        s.line(*spots[i], *spots[i % 4 + 1], '#d6c9a8', 5)
    for i, (x, y) in enumerate(spots):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{70 if i == 0 else 58}" ry="21" fill="{"#dcebd8" if i == 0 else "#fff"}" stroke="{INK}" stroke-width="1.4"/>')
        if i != 1:
            s.text(x, y + 5, t['places'][i], size=15)
    tiger(s, 312, 154, .98)
    s.text(384, 146, t['places'][1], size=15, at='start')
    s.add(f'<ellipse cx="640" cy="206" rx="26" ry="15" fill="#d8b75a" stroke="{INK}" stroke-width="1.5"/><ellipse cx="640" cy="203" rx="26" ry="15" fill="#edd07a" stroke="{INK}" stroke-width="1.5"/>')
    s.rect(630, 282, 42, 42, '#fff', INK, 1.6, r=7)
    for a in (-10, 0, 10):
        s.dot(651 + a, 303 + a, INK, 4)
    return s


PICTURES = (bowls, lay, tries, walks, table)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
