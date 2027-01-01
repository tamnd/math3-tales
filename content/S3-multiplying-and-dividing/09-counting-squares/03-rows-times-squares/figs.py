"""The pictures of S3 9.3: a felt with 5 rows of 8 squares, and the cat lies on the middle of it."""
from market import CREAM, RUST, cloth, frame, squares
from sheet import Sheet, both

ROWS, COLUMNS = 5, 8
ALL = {(i, j) for i in range(1, ROWS + 1) for j in range(1, COLUMNS + 1)}
UNDER = {(i, j) for i in range(2, 5) for j in range(2, 8)}              # the squares under the cat
assert len(ALL) == 40 and len(UNDER) == 18 and len(ALL - UNDER) == 22
U, BOARD = 58, '#cda678'
PAPER_ROWS, PAPER_COLUMNS = 6, 9

TEXT = {
    'en': dict(a='The cat lies on the middle of a felt with squares', b='The third row: one square, then the cat, then one square', c='The first square of each row is marked',
               d='The number grows from row to row: 8, 16, 24, 32, and a question mark', e='The felt without the cat', f='A rectangle on squared paper with an eraser on the middle of it'),
    'vi': dict(a='Mèo nằm giữa tấm nỉ kẻ ô', b='Hàng thứ ba: một ô, rồi đến mèo, rồi một ô', c='Ô đầu tiên của mỗi hàng được đánh dấu',
               d='Số ô tăng dần theo từng hàng: 8, 16, 24, 32, rồi dấu hỏi', e='Tấm nỉ khi mèo đã đi', f='Hình chữ nhật trên giấy kẻ ô, ở giữa có một cục tẩy đè lên'),
}


def sleeper(s, x, y):
    """The cat from above, asleep at full length, head to the left. It hides 6 squares by 3 of the side U."""
    fur = '#26241f'
    s.add(f'<g transform="translate({x} {y})" stroke-linecap="round" stroke-linejoin="round">')
    s.path('M112 -18 C168 -30 176 -74 128 -72 C90 -70 62 -72 34 -70', stroke=fur, width=19, opacity=0)          # the tail lies along the back
    for d in ('M-70 24 C-96 44 -120 58 -150 66', 'M-44 40 C-60 58 -78 68 -100 72', 'M70 34 C96 50 120 60 148 68', 'M46 44 C54 60 66 68 92 73'):
        s.path(d, stroke=fur, width=25, opacity=0)
    s.path('M-96 -30 C-70 -62 -10 -64 40 -62 C100 -60 142 -40 140 -4 C140 34 104 56 50 58 C0 60 -70 62 -92 30 Z', fill=fur)
    s.path('M-154 -46 L-160 -84 L-128 -66 Z M-98 -62 L-76 -86 L-72 -46 Z', fill=fur, stroke=fur, width=6)
    s.path('M-152 -52 L-154 -74 L-136 -62 Z M-94 -60 L-82 -74 L-79 -54 Z', fill='#8c6b66')
    s.add(f'<ellipse cx="-115" cy="-26" rx="45" ry="41" fill="{fur}"/>')
    s.path('M-144 -24 q9 9 18 0 M-106 -24 q9 9 18 0', stroke=CREAM, width=3, opacity=0)
    s.path('M-121 -10 h12 l-6 7 Z', fill='#c98f86')
    s.path('M-115 -3 q-7 9 -14 3 M-115 -3 q7 9 14 3 M-136 -8 l-26 -5 M-136 -2 l-26 4 M-94 -8 l22 -5 M-94 -2 l22 4', stroke=CREAM, width=1.8, opacity=0)
    s.add('</g>')


def draw(lang, t, num):
    def felt(h=350, x=350, y=175):
        s = Sheet(700, h)
        cloth(s, BOARD)
        return s, squares(s, x, y, ROWS, COLUMNS, U)

    s, at = felt()
    sleeper(s, 350, 175)
    s.save('01', lang, t['a'])

    s, at = felt()
    for j in range(1, COLUMNS + 1):
        x, y = at(3, j)
        s.rect(x - U / 2, y - U / 2, U, U, '#f3cf73', '#3f6b43', 2)
    frame(s, at, (3, 1), (3, 8), 1, RUST, U / 2, 3)
    sleeper(s, 350, 175)
    s.save('02', lang, t['b'])

    s, at = felt()
    sleeper(s, 350, 175)
    for i in range(1, ROWS + 1):
        x, y = at(i, 1)
        s.dot(x, y, CREAM, 13)
        s.dot(x, y, RUST, 9)
    s.save('03', lang, t['c'])

    s, at = felt(x=290)
    sleeper(s, 290, 175)
    for i in range(1, ROWS + 1):
        x, y = at(i, 8)
        s.line(x + U / 2 + 8, y, x + U / 2 + 26, y, '#fff', 4)
        if i == ROWS:
            s.dot(x + U / 2 + 62, y, '#fff', 25)
        s.text(x + U / 2 + 62, y + 12, str(8 * i) if i < ROWS else '?', '#fff' if i < ROWS else RUST, size=34, bold=True)
    s.save('04', lang, t['d'])

    s, at = felt()
    s.save('05', lang, t['e'])

    s = Sheet(700, 330)
    cloth(s)
    u = 30
    s.rect(140, 16, 420, 298, '#fffdf7', '#b9b2a2', 2)
    for k in range(1, 14):
        s.line(140 + k * u, 16, 140 + k * u, 314, '#cfe0ea', 1.4)
    for k in range(1, 10):
        s.line(140, 16 + k * u - 1, 560, 16 + k * u - 1, '#cfe0ea', 1.4)
    x0, y0 = 140 + 2 * u, 16 + 2 * u - 1
    squares(s, x0 + PAPER_COLUMNS * u / 2, y0 + PAPER_ROWS * u / 2, PAPER_ROWS, PAPER_COLUMNS, u, '#dcebf5')
    s.rect(x0 + 1.8 * u, y0 + 1.5 * u, 5.4 * u, 2.9 * u, CREAM, '#8b8576', 3, r=8)          # the eraser in its paper sleeve
    s.rect(x0 + 3.1 * u, y0 + 1.5 * u, 4.1 * u, 2.9 * u, '#4d79a8', '#243f5c', 3, r=3)
    s.rect(x0 + 3.1 * u + 2, y0 + 2.5 * u, 4.1 * u - 4, .8 * u, '#fff')
    s.save('06', lang, t['f'])


both(draw, TEXT)
