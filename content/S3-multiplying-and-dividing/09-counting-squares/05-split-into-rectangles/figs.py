"""The pictures of S3 9.5: a shelf in the form of an L with 35 squares, two felts that both cover its corner, and the two ways to cut them."""
from market import DARK, FELT, cloth
from sheet import Sheet, both

EDGE, WALL, BOARD = '#3f6b43', '#a9a39a', '#dcb47c'
OLIVER, ALICE = FELT, '#cfdf9a'                        # the felt of each child keeps its colour
C = 40


def block(rows, columns):
    return {(r, c) for r in rows for c in columns}


TOP, SIDE = block(range(1, 4), range(1, 10)), block(range(1, 8), range(1, 3))
SHELF, CORNER = TOP | SIDE, TOP & SIDE
assert len(TOP) == 27 and len(SIDE) == 14 and len(SHELF) == 35 and len(CORNER) == 6
assert len(SIDE - CORNER) == 8 and len(TOP - CORNER) == 21
HOME = block(range(1, 7), range(1, 3)) | block(range(5, 7), range(1, 8))
assert len(HOME) == 22

TEXT = {
    'en': dict(a='A shelf in the form of an L in the corner of a room, seen from above, with squares in chalk', b='Two pieces of felt, a wide one and a tall one', names=('Oliver', 'Alice'),
               c='A shelf from the side. The felt has a step, and a cup on the step leans over', d="Both felts on the shelf, Alice's light one on top",
               e='Two pieces of felt, a wide one and below it a small one', f='Two pieces of felt, a tall one and beside it a shorter one', g='An empty egg box of cardboard, and green squares beside it', h='An L on squared paper'),
    'vi': dict(a='Chiếc kệ hình chữ L trong góc phòng, nhìn từ trên xuống, có kẻ ô bằng phấn', b='Hai miếng nỉ, một miếng nằm ngang và một miếng nằm dọc', names=('Oliver', 'Alice'),
               c='Chiếc kệ nhìn ngang. Mặt nỉ có một bậc, cái cốc đặt trên bậc bị nghiêng', d='Cả hai miếng nỉ nằm trên kệ, miếng màu nhạt của Alice ở trên',
               e='Hai miếng nỉ, một miếng nằm ngang và một miếng nhỏ ở dưới', f='Hai miếng nỉ, một miếng nằm dọc và một miếng ngắn hơn ở bên cạnh', g='Một hộp trứng bằng bìa để không, bên cạnh là mấy ô xanh lá', h='Hình chữ L trên giấy kẻ ô'),
}


def cells(s, x, y, which, colour, line=EDGE, size=C):
    """The squares of `which`. (x, y) is the corner at the top, on the left, of the whole shelf."""
    for r, c in sorted(which):
        s.rect(x + (c - 1) * size, y + (r - 1) * size, size, size, colour, line, 2)


def room(s, x, y):
    """The two walls behind the shelf, from above."""
    s.path(f'M{x - 26} {y + 7 * C + 24} V{y - 26} H{x + 9 * C + 40} V{y - 4} H{x - 4} V{y + 7 * C + 24} Z', fill=WALL, stroke='#7d7870', width=2)


def cup(x, y, turn=0, k=1.0):
    """A wooden egg cup. (x, y) is the middle of its foot, and turn is in degrees to the right."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><path d="M-30 0 Q-28 -12 -8 -16 V-36 H8 V-16 Q28 -12 30 0 Z" fill="#e8bd80"/>'
            f'<path d="M-36 -88 Q-36 -36 0 -36 Q36 -36 36 -88 Z" fill="#e8bd80"/><path d="M-34 -70 H34" stroke="#b85c4a" stroke-width="7"/><ellipse cx="0" cy="-88" rx="36" ry="8" fill="#a9794c"/></g>')


def draw(lang, t, num):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#efe6d6')
    room(s, 170, 46)
    cells(s, 170, 46, SHELF, BOARD, '#fff')
    s.path(f'M170 46 h{9 * C} v{3 * C} h-{7 * C} v{4 * C} h-{2 * C} Z', stroke=DARK, width=4)
    s.save('01', lang, t['a'])

    s = Sheet(700, 360)
    cloth(s, '#ead9bd')
    cells(s, 50, 110, TOP, OLIVER)
    cells(s, 530, 54, SIDE, ALICE)
    for name, x, y in zip(t['names'], (230, 570), (270, 50 - 12), strict=True):
        s.text(x, y, name, size=22, bold=True)
    s.save('02', lang, t['b'])

    # from the side: one layer of felt is 26 high, and the step is after 2 of the 9 squares
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#f6efe2')
    s.rect(30, 222, 640, 30, '#c98f55', DARK, 3)
    s.rect(30, 196, 640, 26, OLIVER, EDGE, 3, r=3)
    step = 30 + 640 * 2 / 9
    s.rect(30, 170, step - 30, 26, ALICE, EDGE, 3, r=3)
    s.add(cup(84, 169), cup(390, 195), cup(500, 195), cup(610, 195), cup(round(step) + 27, 182, 25.7))
    for d in (0, 16):
        s.path(f'M{step + 96 + d:.0f} {92 - d / 2} q14 {20} 10 {42 + d / 2}', stroke='#8a8378', width=3)
    s.save('03', lang, t['c'])

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#efe6d6')
    room(s, 170, 46)
    cells(s, 170, 46, TOP, OLIVER)
    cells(s, 175, 51, SIDE, ALICE)                     # a little aside, so that the felt below it shows at the edge
    s.save('04', lang, t['d'])

    s = Sheet(700, 370)
    cloth(s, '#ead9bd')
    cells(s, 170, 34, TOP, OLIVER)
    cells(s, 170, 54, SIDE - CORNER, ALICE)
    s.save('05', lang, t['e'])

    s = Sheet(700, 360)
    cloth(s, '#ead9bd')
    cells(s, 160, 40, SIDE, ALICE)
    cells(s, 180, 40, TOP - CORNER, OLIVER)
    s.save('06', lang, t['f'])

    s = Sheet(700, 350)
    cloth(s, '#ead9bd')
    s.rect(50, 30, 340, 96, '#b79b74', '#6f5a3c', 3, r=14)                 # the open lid, and below it the box with its nests
    s.rect(72, 46, 296, 64, '#a68a63', '#6f5a3c', 1.6, r=10)
    s.rect(44, 126, 352, 198, '#c9ad84', '#6f5a3c', 3, r=14)
    for r in (0, 1):
        for c in (0, 1, 2):
            x, y = 104 + c * 116, 176 + r * 98
            s.add(f'<circle cx="{x}" cy="{y}" r="43" fill="#8f744f" stroke="#6f5a3c" stroke-width="2.4"/><circle cx="{x}" cy="{y + 4}" r="31" fill="#a68a63"/>')
    for k, (x, y, turn) in enumerate(((470, 84, -9), (560, 70, 6), (622, 134, 14), (478, 190, 4), (570, 212, -12), (500, 276, 9))):
        s.add(f'<rect x="{x - 23}" y="{y - 23}" width="46" height="46" rx="3" fill="{ALICE}" stroke="{EDGE}" stroke-width="3" transform="rotate({turn} {x} {y})"/>')
        assert k < len(CORNER)
    s.save('07', lang, t['g'])

    s = Sheet(700, 330)
    cloth(s)
    c = 30
    s.rect(140, 30, 14 * c, 9 * c, '#fffdf6', '#b9b3a6', 2)
    for k in range(1, 14):
        s.line(140 + k * c, 30, 140 + k * c, 30 + 9 * c, '#cfe0ea', 1.6)
    for k in range(1, 9):
        s.line(140, 30 + k * c, 140 + 14 * c, 30 + k * c, '#cfe0ea', 1.6)
    cells(s, 140 + 3 * c, 30 + c, HOME, '#dbe8f3', '#5d7f99', c)
    s.save('08', lang, t['h'])


both(draw, TEXT)
