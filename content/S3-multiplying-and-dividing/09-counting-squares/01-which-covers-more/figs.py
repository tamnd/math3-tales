"""The pictures of S3 9.1: a long thin felt and a short wide one, first under cards of two sizes, then under cards of one size."""
import kit
from market import CREAM, FELT, cloth
from sheet import Sheet, both

SCARF, PILLOW = (2, 9), (4, 5)             # rows and columns of small cards
LARGE = (2, 2)                             # the pillow under large cards: 2 rows of 2, and each is as large as 5 small ones
U = 34                                     # the side of a small card
EDGE = '#3f6b43'

assert SCARF[0] * SCARF[1] == 18 and PILLOW[0] * PILLOW[1] == 20
assert LARGE[0] * LARGE[1] == 4 and 4 * 5 == PILLOW[0] * PILLOW[1]

TEXT = {
    'en': dict(a='Two felts on a table, one long and thin, one short and wide', b='Oliver with the long felt round his neck and Alice with the wide felt on her head',
               c='The long felt under small cards, the wide felt under large cards', d='A large card beside small cards', e='Both felts under cards of one size',
               f='Cards laid in three ways: with gaps, on top of each other, and edge to edge', g='Two books from above and a heap of cards', h='The cat on the wide felt and Oliver with the long felt as a scarf',
               small='small card', large='large card'),
    'vi': dict(a='Hai miếng nỉ trên bàn, một miếng dài mà hẹp, một miếng ngắn mà rộng', b='Oliver quấn miếng nỉ dài quanh cổ, Alice đội miếng nỉ rộng trên đầu',
               c='Miếng nỉ dài xếp thẻ nhỏ, miếng nỉ rộng xếp thẻ lớn', d='Một tấm thẻ lớn bên cạnh các thẻ nhỏ', e='Cả hai miếng nỉ xếp thẻ cùng một cỡ',
               f='Ba cách xếp thẻ: để hở, chồng lên nhau, và xếp khít', g='Hai quyển sách nhìn từ trên xuống và một xấp thẻ', h='Mèo ngồi trên miếng nỉ rộng, Oliver quàng miếng nỉ dài',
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
    # the long felt, round Oliver's neck and down to the floor on both sides
    for colour, more in ((EDGE, 5), (FELT, 0)):
        s.path('M182 142 V268 M238 142 V268', stroke=colour, width=24 + more, opacity=0)
    for colour, more in ((EDGE, 5), (FELT, 0)):
        s.path('M178 138 Q210 154 242 138', stroke=colour, width=19 + more, opacity=0, extra='stroke-linecap="round"')
    # the wide felt lies on Alice's head like a hat that is much too large
    s.path('M410 112 Q418 84 480 82 Q542 84 550 112 Q536 104 520 108 Q500 98 480 100 Q456 98 438 108 Q422 104 410 112 Z', fill=FELT, stroke=EDGE, width=3)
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
    for i in range(3):                                # B: each card lies a bit on the one before it
        for j in range(5):
            s.rect(270 + j * 29, 50 + i * 38 + 4 * (j % 2), 44, 40, '#fffaf0' if j % 2 else '#f1dfc0', '#5d7f99', 2.4, r=4)
    cards(s, 490, 50, 3, 4, 40, 40)                   # C: edge to edge
    for letter, x0 in zip('ABC', (130, 350, 570)):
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
    for k, (dx, turn) in enumerate(((196, -12), (226, 9), (494, 16))):   # the last cards
        s.add(f'<rect x="{dx}" y="262" width="26" height="9" fill="{CREAM}" stroke="#5d7f99" stroke-width="1.6" transform="rotate({turn} {dx + 13} 266)"/>')
    s.rect(276, 250, 190, 12, FELT, EDGE, 2.4, r=5)
    s.add(kit.cat(370, 251, 1.5, look=-1), kit.person('oliver', 560, 272, 1.5, -1, -40))
    s.path('M527 142 Q560 152 590 140', stroke=EDGE, width=21, opacity=0)
    s.path('M527 142 Q560 152 590 140', stroke=FELT, width=16, opacity=0)
    s.path('M586 142 V262', stroke=EDGE, width=21, opacity=0)
    s.path('M586 142 V262', stroke=FELT, width=16, opacity=0)
    s.save('07', lang, t['h'])

    s = Sheet(700, 270)
    cloth(s)
    s.rect(60, 40, 110, 190, '#b85c4a', '#5b2a20', 3, r=4)
    s.rect(60, 40, 14, 190, '#8e4435')
    s.rect(230, 70, 190, 130, '#4d79a8', '#243f5c', 3, r=4)
    s.rect(230, 70, 14, 130, '#38597d')
    for k in range(4):
        s.rect(500 + 5 * k, 96 - 5 * k, 62, 88, CREAM, '#5d7f99', 2, r=4)
    s.rect(594, 112, 62, 88, CREAM, '#5d7f99', 2, r=4)
    s.save('08', lang, t['g'])


both(draw, TEXT)
