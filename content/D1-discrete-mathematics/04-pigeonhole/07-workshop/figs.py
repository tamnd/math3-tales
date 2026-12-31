"""The five pictures of the workshop D1 4.7: the ferry game before it begins, the lamp at the bedroom window, patience after five cards, patience at the end, and a sheet of stamps."""
from math import cos, radians, sin

from sheet import GREY, INK, ORANGE, Sheet, both
from sums import QUEUE, deal

WOOD, STRAW, FEATHER, LIGHT, NIGHT = '#ead9b5', '#d9b65a', '#8fa3b5', '#f6d873', '#dfe9ee'
STAMPS = ('RLR', 'LLR', 'RRR', 'LRL', 'RLR', 'LLL', 'RRL')
TEXT = {
    'en': dict(
        row='the row', free='the free cards', window='bedroom window', step='step: 51 degrees', pile='pile {}', next='the fifth card',
        titles=['Ten empty places in a row, below them the ten free cards 1 to 10, and a pigeon beside them',
                'A lamp in the middle of a circle, with the bedroom window at the top and the rays of the flashes 1 to 9 for a step of 51 degrees',
                'Three piles. The first has 4 and 2, the second has 7, the third has 9. The fifth card, a 5, goes to the second pile',
                'Four piles, from the bottom to the top: 4, 2, 1, then 7, 5, 3, then 9, 8, 6, then 10',
                'Three rows and seven columns of stamps with pigeons that look to the left or to the right. Four that look to the right are framed, in the first and third row and in the first and fifth column']),
    'vi': dict(
        row='hàng bài', free='các quân còn lại', window='cửa sổ phòng ngủ', step='mỗi bước 51 độ', pile='chồng {}', next='quân thứ năm',
        titles=['Mười chỗ trống xếp thành hàng, bên dưới là mười quân bài từ 1 đến 10, bên cạnh có một con bồ câu',
                'Ngọn đèn ở giữa vòng tròn, cửa sổ phòng ngủ ở phía trên, và các tia của lần lóe 1 đến 9 với mỗi bước 51 độ',
                'Ba chồng bài. Chồng thứ nhất có 4 và 2, chồng thứ hai có 7, chồng thứ ba có 9. Quân thứ năm là quân 5, đi về chồng thứ hai',
                'Bốn chồng bài, kể từ dưới lên: 4, 2, 1, rồi 7, 5, 3, rồi 9, 8, 6, rồi 10',
                'Ba hàng và bảy cột tem có hình bồ câu nhìn sang trái hoặc sang phải. Bốn con nhìn sang phải được đóng khung, ở hàng một và hàng ba, cột một và cột năm']),
}


def pigeon(s, x, y, k=1.0, colour=FEATHER, look=1):
    """A pigeon that stands at (x, y)."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look:.3f} {k:.3f})"><path d="M-3 -6V0M4 -6V0" stroke="{ORANGE}" stroke-width="2"/>'
          f'<path d="M-15 -14 L-31 -9 L-28 -18 Z" fill="{colour}" stroke="{INK}"/><ellipse cx="0" cy="-15" rx="17" ry="11" fill="{colour}" stroke="{INK}"/>'
          f'<path d="M-13 -16 Q0 -26 7 -13 Q-3 -7 -13 -16Z" fill="#fff" fill-opacity=".45" stroke="{INK}" stroke-width=".8"/>'
          f'<path d="M21 -31 l9 3 l-9 3 Z" fill="{STRAW}" stroke="{INK}" stroke-width=".8"/><circle cx="15" cy="-28" r="8" fill="{colour}" stroke="{INK}"/><circle cx="17" cy="-29.5" r="1.5" fill="{INK}"/></g>')


def playing(s, x, y, n, w=46, h=64, hot=False):
    """A playing card with its middle at the top edge (x, y)."""
    s.rect(x - w / 2, y, w, h, '#fff', ORANGE if hot else INK, 2.6 if hot else 1.4, r=6)
    s.text(x, y + 24, n, INK, size=20, bold=True)


def table(t, num):
    s = Sheet(700, 262)
    s.rect(14, 14, 672, 236, WOOD, INK, 1.2, r=10)
    s.text(32, 42, t['row'], at='start', bold=True)
    s.text(32, 158, t['free'], at='start', bold=True)
    for k in range(10):
        x = 58 + k * 54
        s.rect(x - 23, 56, 46, 64, 'none', GREY, 1.6, r=6)
        playing(s, x, 172, k + 1)
    pigeon(s, 628, 236, 1.5, look=-1)
    return s


def at(x, y, r, degrees):
    """The point at the distance r, degrees from the top, with the clock."""
    return x + r * sin(radians(degrees)), y - r * cos(radians(degrees))


def lamp(t, num):
    s = Sheet(700, 392)
    x, y, r = 350, 228, 132
    s.dot(x, y, NIGHT, r)
    s.ring(x, y, r, colour=INK, width=1.4, dash='')
    for k in range(60):
        s.line(*at(x, y, r, 6 * k), *at(x, y, r - (10 if k % 5 == 0 else 5), 6 * k), GREY, 1)
    for k in range(1, 10):
        s.line(x, y, *at(x, y, r - 12, 51 * k), '#c99a1e', 3)
    for words, angle in (('1, 8', 52), ('2, 9', 101), ('3', 153), ('4', 204), ('5', 255), ('6', 306), ('7', 357)):
        px, py = at(x, y, r + (24 if ',' in words else 17), angle)
        s.text(px, py + 6, words, size=17, bold=True)
    s.dot(x, y, LIGHT, 14)
    s.ring(x, y, 14, colour=INK, width=1.4, dash='')
    s.rect(x - 17, 31, 34, 34, LIGHT, INK, 1.6, r=2)
    s.line(x, 31, x, 65, INK, 1.4)
    s.line(x - 17, 48, x + 17, 48, INK, 1.4)
    s.text(x, 24, t['window'], bold=True)
    s.text(560, 350, t['step'], at='middle', bold=True)
    return s


def piles(s, x, y, rows, t, hot=None):
    for p, row in enumerate(rows):
        cx = x + p * 104
        s.text(cx, y - 14, t['pile'].format(p + 1), bold=True)
        for j, n in enumerate(row):
            playing(s, cx, y + 32 * j, n, 62, 86, n == hot)


def five(t, num):
    s = Sheet(700, 200)
    piles(s, 90, 48, deal(QUEUE[:4]), t)
    playing(s, 560, 62, QUEUE[4], 62, 86, True)
    s.text(560, 48, t['next'], bold=True)
    s.path('M522 128C470 192 270 196 210 142', stroke=ORANGE, width=3)
    s.arrow(222, 152, 206, 138, ORANGE, 3)
    return s


def end(t, num):
    s = Sheet(700, 212)
    piles(s, 194, 42, deal(QUEUE), t)
    return s


def sheet(t, num):
    s = Sheet(700, 292)
    u, x0, y0 = 88, 42, 14
    for c, kind in enumerate(STAMPS):
        for r, look in enumerate(kind):
            x, y = x0 + c * u, y0 + r * u
            hot = c in (0, 4) and r in (0, 2)
            s.rect(x + 3, y + 3, u - 6, u - 6, '#fdf3da' if hot else '#fff', ORANGE if hot else GREY, 4 if hot else 1.4, r=3)
            pigeon(s, x + u / 2 + (1 if look == 'R' else -1), y + 64, 1.1, FEATHER if look == 'R' else '#cdb79c', 1 if look == 'R' else -1)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((table, lamp, five, end, sheet), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
