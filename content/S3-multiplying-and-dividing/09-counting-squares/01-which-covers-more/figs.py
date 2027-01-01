"""The pictures of S3 9.1: a long thin felt and a short wide one, first under cards of two sizes, then under cards of one size."""
import kit
from market import CREAM, FELT, cloth
from sheet import Sheet, both

SCARF, PILLOW = (2, 9), (4, 5)             # rows and columns of small cards
LARGE = (2, 2)                             # the pillow under large cards: 2 rows of 2, and each is as large as 5 small ones
U = 34                                     # the side of a small card
EDGE = '#3f6b43'
CARD = (42, 30)                            # a small card of the home picture
RED, BLUE = (7, 3), (5, 5)                 # rows and columns of such cards that cover the two books

assert SCARF[0] * SCARF[1] == 18 and PILLOW[0] * PILLOW[1] == 20
assert LARGE[0] * LARGE[1] == 4 and 4 * 5 == PILLOW[0] * PILLOW[1]
assert RED[0] * RED[1] == 21 and BLUE[0] * BLUE[1] == 25

TEXT = {
    'en': dict(a='Two felts on a table, one long and thin, one short and wide', b='Oliver with the long felt round his neck and Alice with the wide felt on her head',
               c='The long felt under small cards, the wide felt under large cards', d='A large card beside small cards', e='Both felts under cards of one size',
               f='Cards laid in three ways: with gaps, on top of each other, and edge to edge', g='Two books from above and a heap of cards', h='Alice, the cat on the wide felt, and Oliver with the long felt as a scarf',
               small='small card', large='large card'),
    'vi': dict(a='Hai miếng nỉ trên bàn, một miếng dài mà hẹp, một miếng ngắn mà rộng', b='Oliver quấn miếng nỉ dài quanh cổ, Alice đội miếng nỉ rộng trên đầu',
               c='Miếng nỉ dài xếp thẻ nhỏ, miếng nỉ rộng xếp thẻ lớn', d='Một tấm thẻ lớn bên cạnh các thẻ nhỏ', e='Cả hai miếng nỉ xếp thẻ cùng một cỡ',
               f='Ba cách xếp thẻ: để hở, chồng lên nhau, và xếp khít', g='Hai quyển sách nhìn từ trên xuống và một xấp thẻ', h='Alice, mèo ngồi trên miếng nỉ rộng, và Oliver quàng miếng nỉ dài',
               small='thẻ nhỏ', large='thẻ lớn'),
}


def felt(s, x, y, size, u=U):
    """A piece of felt from above; (x, y) is its corner, size is (rows, columns)."""
    s.rect(x, y, size[1] * u, size[0] * u, FELT, EDGE, 3, r=3)


def cards(s, x, y, rows, columns, w, h, fill=CREAM):
    """Cards from above, edge to edge. (x, y) is the corner."""
    for i in range(rows):
        for j in range(columns):
            s.rect(x + j * w, y + i * h, w, h, fill, '#5d7f99', 2, r=2)


def pair(s, y=60):
    """The corners of the two felts on the cloth. They lie in the same places in each picture."""
    return (50, y + 34), (450, y)


def scarf(s, x, y, w):
    """The long felt round a neck: w is its width, and it is 4 1/2 times as long, with 50 of it behind and around the neck."""
    end = (4.5 * w - 50) / 2
    for side in (-1, 1):
        a, b = x + side * 3, x + side * (3 + w)
        s.path(f'M{a} {y + 4} L{a} {y + end:.0f} H{b} L{b - side * 4} {y + 12} Q{x + side * 34} {y - 6} {x + side * 16} {y - 6} Z', fill=FELT, stroke=EDGE, width=3)
        s.path(f'M{x + side * (w * .55 + 3):.0f} {y + 26} V{y + end - 12:.0f}', stroke=EDGE, width=1.4, opacity=0)
    s.path(f'M{x - 26} {y - 7} Q{x} {y + 9} {x + 26} {y - 7}', stroke=EDGE, width=19, opacity=0, extra='stroke-linecap="round"')
    s.path(f'M{x - 26} {y - 7} Q{x} {y + 9} {x + 26} {y - 7}', stroke=FELT, width=14, opacity=0, extra='stroke-linecap="round"')


def draw(lang, t, num):
    s = Sheet(700, 250)
    cloth(s, '#ead9bd')
    a, b = pair(s)
    felt(s, *a, SCARF)
    felt(s, *b, PILLOW)
    s.save('01', lang, t['a'])

    s = Sheet(700, 300)
    s.rect(0, 262, 700, 38, '#e9dfcc')
    s.add(kit.person('oliver', 210, 272, 1.7, 1, 40), kit.person('alice', 480, 272, 1.7, -1, 70))
    scarf(s, 210, 134, 52)
    # the wide felt lies on Alice's head like a hat that is much too large: 5 x 4 cards, and the long one has 9 x 2 of the same size
    s.path('M424 150 Q414 120 436 98 Q456 80 486 81 Q522 80 538 102 Q552 126 542 166 Q532 158 524 164 Q515 128 506 110 Q478 96 452 112 Q440 128 438 148 Q431 144 424 150 Z', fill=FELT, stroke=EDGE, width=3)
    s.save('02', lang, t['b'])

    s = Sheet(700, 250)
    cloth(s, '#ead9bd')
    felt(s, *a, SCARF)
    felt(s, *b, PILLOW)
    cards(s, *a, *SCARF, U, U)
    cards(s, *b, *LARGE, U * 5 / 2, U * 2, '#f6d9a8')
    s.save('03', lang, t['c'])

    s = Sheet(700, 220)
    cloth(s, '#ead9bd')
    s.rect(170, 70, 150, 120, '#f6d9a8', '#5d7f99', 2.6, r=3)
    s.rect(450, 100, 60, 60, CREAM, '#5d7f99', 2.6, r=3)
    s.text(245, 50, t['large'], size=22, bold=True)
    s.text(480, 50, t['small'], size=22, bold=True)
    s.save('04', lang, t['d'])

    s = Sheet(700, 250)
    cloth(s, '#ead9bd')
    for x0 in (50, 270, 490):
        s.rect(x0, 50, 160, 120, FELT, EDGE, 3, r=3)
    for i in range(2):                                # A: gaps
        for j in range(3):
            s.rect(50 + 6 + j * 54, 50 + 10 + i * 60, 40, 40, CREAM, '#5d7f99', 2, r=2)
    cards(s, 270, 50, 3, 1, 40, 40)                   # B: each card lies 10 over the one before it
    for i in range(3):
        for j in range(1, 5):
            x, y = 270 + j * 30, 50 + i * 40
            s.rect(x, y, 40, 40, CREAM, '#5d7f99', 2, r=2)
            s.rect(x, y, 10, 40, '#d9a066', '#5d7f99', 1.4)
    cards(s, 490, 50, 3, 4, 40, 40)                   # C: edge to edge
    for letter, x0 in zip('ABC', (130, 350, 570), strict=True):
        s.text(x0, 214, letter, size=26, bold=True)
    s.save('05', lang, t['f'])

    s = Sheet(700, 250)
    cloth(s, '#ead9bd')
    for place, size in ((a, SCARF), (b, PILLOW)):
        felt(s, *place, size)
        cards(s, *place, *size, U, U)
    s.save('06', lang, t['e'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f6efe2')
    s.rect(0, 246, 700, 54, '#b9bcbb')                                    # the cold stones
    s.path('M0 274 H700 M90 246 V274 M230 246 V274 M380 246 V274 M520 246 V274 M640 246 V274 M30 274 V300 M160 274 V300 M310 274 V300 M450 274 V300 M590 274 V300', stroke='#8d9291', width=2)
    for dx, turn in ((236, -12), (262, 9), (446, 16)):   # the last cards
        s.add(f'<rect x="{dx}" y="264" width="23" height="8" fill="{CREAM}" stroke="#5d7f99" stroke-width="1.6" transform="rotate({turn} {dx + 12} 268)"/>')
    s.rect(300, 250, 115, 11, FELT, EDGE, 2.4, r=5)
    s.add(kit.cat(354, 251, 1.5, look=-1), kit.person('alice', 140, 272, 1.5, 1, -30), kit.person('oliver', 570, 272, 1.5, -1, -40))
    scarf(s, 570, 150, 46)
    s.save('07', lang, t['h'])

    s = Sheet(700, 270)
    cloth(s)
    for x, y, (rows, columns), fill, line, back in ((40, 30, RED, '#b85c4a', '#5b2a20', '#8e4435'), (212, 60, BLUE, '#4d79a8', '#243f5c', '#38597d')):
        s.rect(x, y, columns * CARD[0], rows * CARD[1], fill, line, 3, r=3)
        s.rect(x, y, 12, rows * CARD[1], back)
    for k in range(5):
        s.rect(490 + 5 * k, 142 - 5 * k, *CARD, CREAM, '#5d7f99', 2, r=1)
    s.rect(590, 122, *CARD, CREAM, '#5d7f99', 2, r=1)
    s.save('08', lang, t['g'])


both(draw, TEXT)
