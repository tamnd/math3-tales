"""The nine pictures of D11 12.6, drawn from the numbers of sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LAST, ODD, PERIOD, SHOTS, WINS, K, splits

DARK, PIN, BAND = '#39485a', '#fbf6ea', '#c8553d'
TEXT = {
    'en': dict(
        above='the room from above', row='eleven skittles', oliver='Oliver knocks down', champion='the champion knocks down', left='There remain:', hit='The ball hits:', number='its number', length='length of the row',
        start='the strip begins at', shot='the shot', long='the longer row', most='at least 83', rest='at least 71', twelve='12', short='the other row', same='the same number', minus='without the twelve',
        road=[('Through the middle', 'five and five, then copy'), ('One and four', 'nothing to copy'), ('Two rows, two games', 'a number for each row'), ('The table', 'from 0 up to eleven'), ('Equal numbers', 'shots like 3 and 6'), ('The roll of paper', 'twelve, from 71 on')],
        titles=['On the left the round room from above with the way of the ball, on the right eleven skittles in a row and the champion with the ball',
                'A row of eleven skittles without the sixth, 5 and 5 remain; a row of ten without the two in the middle, 4 and 4 remain',
                'Five columns: Oliver leaves 4, or 1 and 3, or 1, 1 and 2, or 1 and 2, or 1, 1 and 1; after the answer 1 and 1 remain each time',
                'Four shots at a row of four with the numbers 3, 3, 2 and 0',
                'The numbers 0, 1, 2, 3, 1, 4, 3, 2, 1, 4, 2, 6 for the rows from 0 to 11',
                'Four shots at a row of eleven: 5 and 5, 3 and 6, 2 and 7, 1 and 8 remain, the two numbers are equal each time',
                'The numbers of the rows from 0 to 95 in lines of twelve, fourteen of them are dark, the last one at 70',
                'A long row after a shot: the longer part has at least 83 skittles, without twelve of them at least 71, and it keeps its number',
                'The steps of the tale: through the middle, one and four, two rows are two games, the table, equal numbers, the roll of paper']),
    'vi': dict(
        above='căn phòng nhìn từ trên xuống', row='mười một con ky', oliver='Oliver đánh đổ', champion='nhà vô địch đánh đổ', left='Còn lại:', hit='Bóng trúng:', number='số của hàng', length='độ dài của hàng',
        start='dải bắt đầu từ', shot='chỗ bóng trúng', long='hàng dài hơn', most='ít nhất 83', rest='ít nhất 71', twelve='12', short='hàng kia', same='số vẫn như cũ', minus='bớt mười hai con',
        road=[('Lăn vào giữa', 'năm và năm, rồi bắt chước'), ('Một và bốn', 'không có gì để bắt chước'), ('Hai hàng, hai trò', 'mỗi hàng một số'), ('Bảng số', 'từ 0 tới mười một'), ('Hai số bằng nhau', 'để lại 3 và 6 cũng thắng'), ('Cuộn giấy', 'mười hai, từ 71 trở đi')],
        titles=['Bên trái là căn phòng tròn nhìn từ trên xuống với đường đi của quả bóng, bên phải là mười một con ky đứng thành hàng và nhà vô địch cầm bóng',
                'Hàng mười một con đổ con thứ sáu, còn 5 và 5; hàng mười con đổ hai con ở giữa, còn 4 và 4',
                'Năm cột: Oliver để lại 4, hoặc 1 và 3, hoặc 1, 1 và 2, hoặc 1 và 2, hoặc 1, 1 và 1; sau nước đáp lần nào cũng còn 1 và 1',
                'Bốn cách lăn vào hàng bốn con, với các số 3, 3, 2 và 0',
                'Các số 0, 1, 2, 3, 1, 4, 3, 2, 1, 4, 2, 6 của các hàng từ 0 tới 11 con',
                'Bốn cách lăn vào hàng mười một con: còn 5 và 5, 3 và 6, 2 và 7, 1 và 8, lần nào hai số cũng bằng nhau',
                'Số của các hàng từ 0 tới 95, mỗi dòng mười hai số, mười bốn ô sẫm, ô cuối cùng ở 70',
                'Một hàng dài sau một lượt lăn: phần dài hơn có ít nhất 83 con, bớt mười hai con thì còn ít nhất 71 và số không đổi',
                'Các bước của truyện: lăn vào giữa, một và bốn, hai hàng là hai trò, bảng số, hai số bằng nhau, cuộn giấy']),
}


def champion(x, y, s=1.0, look=1, arm=-50):
    """The champion: a white suit, a dark bow tie and short hair."""
    a = arm * pi / 180
    hx, hy = 7 + 40 * cos(a), -96 - 40 * sin(a)
    suit, edge = '#fdfcf8', '#77736a'
    return (f'<g transform="translate({x} {y}) scale({s * look} {s})" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M-13 -104C-6 -108 6 -108 13 -104L17 -40L14 -3H4L1 -38L-3 -3H-13L-16 -40Z" fill="{suit}" stroke="{edge}" stroke-width="1.8"/>'
            f'<path d="M4 -106L8 -70L8 -42" fill="none" stroke="{edge}" stroke-width="1.2"/><path d="M7 -98L{hx:.1f} {hy:.1f}" stroke="{edge}" stroke-width="11"/>'
            f'<path d="M7 -98L{hx:.1f} {hy:.1f}" stroke="{suit}" stroke-width="7.5"/>'
            f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="4.8" fill="#d9a27a"/><path d="M-12 -2H-2M5 -2H16" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="1" cy="-121" r="15" fill="#d9a27a"/><path d="M-14 -118C-19 -140 12 -146 16 -126C8 -131 -4 -131 -9 -126C-9 -121 -11 -118 -14 -118Z" fill="#4a4038"/>'
            f'<path d="M1 -106l8 -4v8zM17 -106l-8 -4v8z" fill="{INK}"/><circle cx="6" cy="-122" r="1.7" fill="{INK}"/><circle cx="13" cy="-122" r="1.7" fill="{INK}"/>'
            f'<path d="M5 -114q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4"/></g>')


def pin(s, x, y, h=44, down=None):
    """A skittle that stands on the height y. With a colour in down it has fallen, and only its outline is left."""
    k = h / 44
    look = f'fill="none" stroke="{down}" stroke-width="{1.8 / k:.2f}" stroke-dasharray="3 3"' if down else f'fill="{PIN}" stroke="{INK}" stroke-width="{1.5 / k:.2f}"'
    band = '' if down else f'<path d="M-3.4 -29.5H3.4" stroke="{BAND}" stroke-width="3.4"/>'
    s.add(f'<g transform="translate({x:.1f} {y}) scale({k:.3f})"><path d="M-5 0C-10 -12 -7 -20 -3.6 -28C-3 -31 -5.6 -34 -5.6 -38C-5.6 -46 5.6 -46 5.6 -38C5.6 -34 3 -31 3.6 -28C7 -20 10 -12 5 0Z" {look}/>{band}</g>')


def ball(s, x, y, r=10, colour=BAND):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{colour}" stroke="{INK}" stroke-width="1.5"/>')


def box(s, x, y, g, w=38, h=36, size=18):
    """The number g of a row; 0 is bad and dark."""
    s.rect(x - w / 2, y - h / 2, w, h, SAND if g else DARK, INK, r=5)
    s.text(x, y + 6, g, INK if g else '#ffffff', size=size, bold=True)


def room(t, num):
    s = Sheet(700, 330)
    cx, cy, r = 168, 152, 126
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f3e9d5" stroke="#8a6b43" stroke-width="7"/>')
    # through the row, up to the wall, once round and back
    way = []
    for i in range(106):
        q, a = r - 13 - 16 * i / 106, 2 * pi * i / 72 - pi / 2
        way.append((cx + q * cos(a), cy + q * sin(a)))
    s.path(f'M{cx} {cy + 62}L' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in way), 'none', ORANGE, 2.6, extra='stroke-dasharray="7 5"')
    s.arrow(way[-1][0], way[-1][1], cx + 2, cy + 74, ORANGE, 2.6)
    for i in range(11):
        s.add(f'<circle cx="{cx + 15 * (i - 5)}" cy="{cy}" r="6" fill="{PIN}" stroke="{INK}" stroke-width="1.5"/>')
    ball(s, cx, cy + 62, 9)
    s.text(cx, 312, t['above'], size=16, bold=True)
    s.path('M330 246H690', 'none', '#8a6b43', 3)
    for i in range(11):
        pin(s, 352 + 21 * i, 244, 56)
    s.add(champion(640, 246, 1.25, -1, -20))
    ball(s, 640 - 1.25 * (7 + 40 * cos(pi / 9)) - 6, 246 - 1.25 * (96 - 40 * sin(pi / 9)) + 11, 11)
    s.text(457, 274, t['row'], size=16, bold=True)
    return s


def middle(t, num):
    s = Sheet(700, 240)
    for y, n in ((66, 11), (176, 10)):
        k = 1 if n % 2 else 2
        a, b = (n - k) // 2, (n - k) // 2
        assert (a, b) in splits(n)
        x0 = 350 - 42 * (n - 1) / 2
        for i in range(n):
            pin(s, x0 + 42 * i, y, 50, ORANGE if a <= i < a + k else None)
        s.line(x0 - 24, y + 1, x0 + 42 * n - 18, y + 1, '#8a6b43', 2.5)
        s.text(x0 + 42 * (a - 1) / 2, y + 30, a, size=19, bold=True)
        s.text(x0 + 42 * (n - 1 - (b - 1) / 2), y + 30, b, size=19, bold=True)
        ball(s, 350, y + 22, 9)
    return s


def one_and_four(t, num):
    s = Sheet(700, 300)
    place = {0: -46, 2: -10, 3: 10, 4: 30, 5: 50}
    for i, (first, then) in enumerate(SHOTS):
        x = 74 + 138 * i
        for y, gone in ((92, {k: BLUE for k in first}), (216, {k: ORANGE for k in then})):
            s.line(x - 58, y + 1, x + 62, y + 1, '#8a6b43', 2)
            for p, d in place.items():
                if y > 100 and p in first:
                    continue
                pin(s, x + d, y, 46, gone.get(p))
        s.arrow(x + 2, 116, x + 2, 146, INK, 2)
        s.text(x + 2, 246, '1, 1', size=18, bold=True)
        if i:
            s.line(x - 69, 30, x - 69, 250, '#d8d2c6', 1.5)
    for x, colour, name in ((60, BLUE, t['oliver']), (330, ORANGE, t['champion'])):
        pin(s, x, 292, 28, colour)
        s.text(x + 18, 286, name, at='start', size=16, bold=True)
    return s


def row_of_four(t, num):
    s = Sheet(700, 232)
    shots = [((0,), (3,)), ((1,), (1, 2)), ((0, 1), (2,)), ((1, 2), (1, 1))]
    for i, (gone, rest) in enumerate(shots):
        x = 96 + 170 * i
        for p in range(4):
            pin(s, x + 27 * (p - 1.5), 84, 54, ORANGE if p in gone else None)
        ball(s, x + 27 * (sum(gone) / len(gone) - 1.5), 106, 8)
        s.line(x - 58, 85, x + 58, 85, '#8a6b43', 2)
        g = K[rest[0]] ^ (K[rest[1]] if len(rest) > 1 else 0)
        words = str(g) if len(rest) == 1 else f'{K[rest[0]]} ⊕ {K[rest[1]]} = {g}'
        w = 46 if len(rest) == 1 else 112
        s.arrow(x, 122, x, 146, INK, 2)
        s.rect(x - w / 2, 152, w, 40, SAND if g else DARK, INK, r=5)
        s.text(x, 179, words, INK if g else '#ffffff', size=19, bold=True)
        if i:
            s.line(x - 85, 30, x - 85, 200, '#d8d2c6', 1.5)
    return s


def strip(t, num):
    s = Sheet(700, 150)
    s.text(26, 22, t['length'], GREY, at='start', size=15, bold=True)
    for n in range(12):
        x = 54 + 54 * n
        s.text(x, 54, n, GREY, size=18, bold=True)
        box(s, x, 90, K[n], 50, 46, 21)
    s.text(26, 138, t['number'], at='start', size=15, bold=True)
    return s


def four_wins(t, num):
    s = Sheet(700, 344)
    for j, (a, b) in enumerate(WINS):
        y = 62 + 82 * j
        k = 11 - a - b
        x0 = 140
        for i in range(11):
            pin(s, x0 + 42 * i, y, 48, ORANGE if a <= i < a + k else None)
        s.line(x0 - 20, y + 1, x0 + 440, y + 1, '#8a6b43', 2)
        s.text(x0 + 42 * (a - 1) / 2, y + 22, a, GREY, size=17, bold=True)
        s.text(x0 + 42 * (10 - (b - 1) / 2), y + 22, b, GREY, size=17, bold=True)
        box(s, 74, y - 22, K[a])
        box(s, 626, y - 22, K[b])
    return s


def roll(t, num):
    s = Sheet(700, 336)
    u, h, x0, y0 = 46, 32, 112, 56
    s.text(20, 24, t['start'], GREY, at='start', size=15, bold=True)
    for r in range(PERIOD):
        s.text(x0 + u * (r + .5), y0 - 9, f'+{r}', GREY, size=16, bold=True)
    for i in range(8):
        s.text(x0 - 34, y0 + h * i + 22, PERIOD * i, GREY, size=17, bold=True)
        for r in range(PERIOD):
            n = PERIOD * i + r
            odd = n in ODD
            assert odd == (K[n] != LAST[r])
            s.rect(x0 + u * r, y0 + h * i, u, h, DARK if odd else '#ffffff', INK, 1)
            s.text(x0 + u * (r + .5), y0 + h * i + 22, K[n], '#ffffff' if odd else INK, size=17, bold=odd)
    return s


def longer(t, num):
    s = Sheet(700, 280)
    for y, cut in ((70, 0), (190, 72)):
        s.rect(40, y, 190, 42, PALE, INK, r=4)
        s.text(135, y + 27, t['short'], size=16, bold=True)
        s.rect(268, y, 392 - cut, 42, SAND, INK, r=4)
        s.text(268 + 72 + (320 - cut) / 2, y + 27, t['rest'] if cut else t['long'], size=16, bold=True)
    s.rect(268, 70, 72, 42, '#f2c9a8', INK, r=4)
    s.text(304, 97, t['twelve'], size=17, bold=True)
    s.path('M268 60V50H660V60', 'none', INK, 1.6)
    s.text(464, 40, t['most'], size=16, bold=True)
    ball(s, 249, 91, 9)
    s.text(249, 36, t['shot'], ORANGE, size=15, bold=True)
    s.line(249, 44, 249, 76, ORANGE, 1.8)
    s.arrow(135, 122, 135, 180, INK, 2)
    s.arrow(424, 122, 424, 180, INK, 2)
    s.text(436, 156, t['minus'], at='start', size=16)
    ball(s, 249, 211, 9)
    s.text(135, 258, t['same'], size=16, bold=True)
    s.text(428, 258, t['same'], size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [room, middle, one_and_four, row_of_four, strip, four_wins, roll, longer, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
