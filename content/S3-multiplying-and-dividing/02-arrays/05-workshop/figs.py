"""The pictures of the workshop of S3 Chapter 2: trays from two numbers, a game behind a book, a tray of card, and four puzzles.

The numbers of each picture stand in the constants, and sums.py has the same numbers for the answers.
"""
import kit
from market import CREAM, DARK, INK, MARKET, RUST, cloth, rack_side, tray
from sheet import Sheet, both

TWELVE = ((2, 6), (3, 4))
PLAY = (10, 4)                                                         # ten eggs in rows of four: two nests stay empty
DRAWN, BUILT = (2, 5), (2, 4)                                          # the game: each row lacks one bean
CARD, STUCK = (2, 5), 7
TRAYS = {'A': (2, 4), 'B': (3, 5), 'C': (3, 4)}
BISCUITS, EATEN = (4, 5), {(2, 4), (3, 2), (3, 3)}
WET = (3, 6)
assert all(r * c == 12 for r, c in TWELVE) and 3 * PLAY[1] - PLAY[0] == 2
assert [name for name, size in TRAYS.items() if size == (3, 4)] == ['C']
assert 4 * 5 - len(EATEN) == 17 and WET[0] * WET[1] == 18 and MARKET == (4, 6)


def lines(s, x, y, rows, columns, size, dots=False, inside=True):
    """A tray drawn on paper with pencil lines; inside False: the rain has washed the lines inside away, and short ends are left at the edge."""
    a, b, w, h = x - columns * size / 2, y - rows * size / 2, columns * size, rows * size
    s.rect(a - 34, b - 34, w + 68, h + 68, CREAM, DARK, 2)
    s.rect(a, b, w, h, '#fff6d8', INK, 4.4)
    for i in range(1, columns):
        if inside:
            s.line(a + i * size, b, a + i * size, b + h, INK, 4.4)
        else:
            s.line(a + i * size, b, a + i * size, b + 13, INK, 4.4)
            s.line(a + i * size, b + h - 13, a + i * size, b + h, INK, 4.4)
    for i in range(1, rows):
        if inside:
            s.line(a, b + i * size, a + w, b + i * size, INK, 4.4)
        else:
            s.line(a, b + i * size, a + 13, b + i * size, INK, 4.4)
            s.line(a + w - 13, b + i * size, a + w, b + i * size, INK, 4.4)
    if dots:
        for r in range(rows):
            for c in range(columns):
                s.dot(a + (c + .5) * size, b + (r + .5) * size, RUST, size * .13)


def bean(x, y, turn=0, k=1.0):
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M-20 -3 C-20 -16 20 -16 20 -3 C20 12 8 13 0 8 C-8 13 -20 12 -20 -3 Z" fill="#f3e9d2" stroke="{DARK}" stroke-width="2.2"/><path d="M-5 5 q5 4 10 0" fill="none" stroke="#6f4323" stroke-width="2.6"/></g>')


TEXT = {
    'en': dict(door='Two empty trays, a long one and a shorter one', play='Ten eggs lie in a tray with rows of four', game='A drawn tray at the left, and beans in rows at the right', card='A tray of card with a red dot, and round stickers in some of its squares',
               cat='A black cat sits on a full market tray and hides some of the eggs', which='Three empty trays with the letters A, B and C', biscuits='A baking tray with biscuits in rows, and some places are empty', wet='A drawn tray whose lines inside are washed away',
               dark='A long shelf with racks of eggs at night, and a lamp that is out'),
    'vi': dict(door='Hai chiếc khay trống, một khay dài và một khay ngắn hơn', play='Mười quả trứng nằm trong khay mỗi hàng bốn ổ', game='Bên trái là khay vẽ trên giấy, bên phải là đậu xếp thành hàng', card='Khay bìa có chấm đỏ, một số ô đã dán nhãn tròn',
               cat='Mèo đen ngồi trên khay chợ đầy trứng, che mất mấy quả', which='Ba chiếc khay trống mang chữ A, B và C', biscuits='Khay nướng có bánh quy xếp thành hàng, vài chỗ trống', wet='Khay vẽ trên giấy, các vạch bên trong bị nước mưa xoá mất',
               dark='Kệ dài để các giá trứng trong đêm, ngọn đèn đã tắt'),
}


def draw(lang, t, num):
    # 1: two trays for twelve eggs
    s = Sheet(700, 270)
    cloth(s)
    tray(s, 210, 135, *TWELVE[0], k=1.25, eggs=0)
    tray(s, 545, 135, *TWELVE[1], k=1.25, eggs=0)
    s.save('01', lang, t['door'])

    # 2: the play on paper
    s = Sheet(700, 310)
    cloth(s)
    tray(s, 350, 155, 3, PLAY[1], k=1.5, eggs=PLAY[0])
    s.save('02', lang, t['play'])

    # 3: the book is gone: the drawn tray, and the beans of the one who builds
    s = Sheet(700, 290)
    cloth(s, '#e9d7e6')
    lines(s, 185, 145, *DRAWN, 50, dots=True)
    for r in range(1, BUILT[0] + 1):
        for c in range(1, BUILT[1] + 1):
            s.add(bean(430 + 62 * (c - 1), 145 + 64 * (r - 1.5), (r * 37 + c * 53) % 60 - 30, 1.05))
    s.save('03', lang, t['game'])

    # 4: a tray of card
    s = Sheet(700, 310)
    cloth(s)
    rows, columns = CARD
    size, a, b = 92, 350 - 92 * 2.5, 155 - 92
    for r in range(rows):
        for c in range(columns):
            s.rect(a + c * size, b + r * size, size, size, '#f1e0c0', DARK, 2)
            if r * columns + c < STUCK:
                s.add(f'<circle cx="{a + (c + .5) * size}" cy="{b + (r + .5) * size}" r="33" fill="#8fbd86" stroke="#3f6b43" stroke-width="2.4"/>')
    s.rect(a, b, size * columns, size * rows, 'none', DARK, 4)
    s.dot(a + 12, b + 12, '#d92d20', 8)
    s.save('04', lang, t['card'])

    # 5: which tray?
    s = Sheet(700, 270)
    cloth(s)
    for (name, size), x in zip(TRAYS.items(), (115, 350, 585), strict=True):
        tray(s, x, 112, *size, k=.92, eggs=0)
        s.text(x, 240, name, size=34, bold=True)
    s.save('05', lang, t['which'])

    # 6: biscuits
    s = Sheet(700, 400)
    cloth(s, '#e9d7e6')
    s.rect(120, 30, 460, 340, '#6f7f86', INK, 3, r=16)
    s.rect(134, 44, 432, 312, '#8fa3ad', '#dfe7ea', 2, r=10)
    for r in range(1, BISCUITS[0] + 1):
        for c in range(1, BISCUITS[1] + 1):
            x, y = 350 + (c - 3) * 82, 200 + (r - 2.5) * 74
            if (r, c) in EATEN:
                for dx, dy in ((-12, 6), (4, -8), (14, 9)):
                    s.dot(x + dx, y + dy, '#d8a35c', 2.6)
            else:
                s.add(f'<g transform="translate({x} {y}) rotate({(r * 31 + c * 47) % 90})"><circle r="29" fill="#d8a35c" stroke="#8a5a1c" stroke-width="2.6"/><path d="M-11 -9 h.1 M8 -12 h.1 M-2 3 h.1 M13 6 h.1 M-12 12 h.1 M5 16 h.1" stroke="#5e3a19" stroke-width="6.5" stroke-linecap="round"/></g>')
    s.save('06', lang, t['biscuits'])

    # 7: the cat on the tray
    s = Sheet(700, 400)
    cloth(s)
    tray(s, 350, 200, *MARKET, k=1.6)
    s.add(kit.cat(425, 345, 3.6, '#26241f', -1))
    s.save('07', lang, t['cat'])

    # 8: the wet drawing
    s = Sheet(700, 330)
    cloth(s)
    lines(s, 350, 165, *WET, 72, inside=False)
    s.save('08', lang, t['wet'])

    # 9: the next door
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#2b3242')
    for y in (170, 290):
        s.rect(0, y, 700, 16, '#6e5433', '#1b1f2a', 2)
        for x in (150, 470):
            s.add(f'<g opacity=".55">{rack_side(x, y, .95)}</g>')
    s.add(f'<g transform="translate(655 290)" stroke="#1b1f2a" stroke-width="2.4" stroke-linejoin="round"><path d="M-20 0 H20 L15 -14 H-15 Z" fill="#8d7434"/><path d="M-15 -14 C-24 -40 -12 -58 -9 -66 H9 C12 -58 24 -40 15 -14 Z" fill="#5d6b80"/><path d="M-11 -66 H11 L7 -76 H-7 Z" fill="#8d7434"/></g>')
    s.save('09', lang, t['dark'])


both(draw, TEXT)
