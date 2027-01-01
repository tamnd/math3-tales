"""The pictures of S3 9.2: fourteen squares of felt are a hen, then a boat, then a snake, and then a real hen comes in."""
import kit
from market import CREAM, FELT, INK, cloth, hen
from sheet import Sheet, both

EDGE, CHALK, BOARD = '#3f6b43', '#ffffff', '#b98f63'          # the line of a square, the chalk, the wood of the long table


def cells(*rows):
    return {(i, j) for i, row in enumerate(rows, 1) for j, sign in enumerate(row, 1) if sign == '#'}


HEN = cells('....#.', '##..##', '#####.', '.####.')
BOAT = cells('....#.....', '...###....', '##########')
SNAKE = cells('#' * 14)
REST = SNAKE - {(1, 14)}                                                         # the brown hen has taken the last square of the tail
DOG = cells('....##.', '#...###', '######.', '#....#.')
WHALE = cells('..##...', '.####.#', '#######')
GIRAFFE = cells('##....', '.#....', '.#....', '.#####', '.#...#', '.#...#')
BACK = {(4, 2), (4, 3), (4, 4), (4, 5), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5)}     # these squares are in the hen again
STILL = {(3, 6), (3, 7), (3, 8), (3, 9), (3, 10)}                                 # these are still in the boat
assert [len(c) for c in (HEN, BOAT, SNAKE, REST, DOG, WHALE, GIRAFFE)] == [14, 14, 14, 13, 14, 14, 13]
assert BACK < HEN and STILL < BOAT and len(BACK) == 9 and len(STILL) == 5 and len(BACK) + len(STILL) == 14

TEXT = {
    'en': dict(a='A hen of felt squares in a chalk line, with an eye and legs of chalk', b='The empty chalk line of the hen with its legs, and a boat of felt squares on waves of chalk',
               d='Some squares lie in the chalk line of the hen again, and some are still in the boat', e='The snake of felt squares',
               f='A brown hen with a green square in her beak, and the snake on the table', g='Three animals of squares: a dog, a whale and a giraffe'),
    'vi': dict(a='Cô gà ghép bằng ô nỉ nằm trong nét phấn, mắt và chân vẽ bằng phấn', b='Nét phấn và hai chân của cô gà, bên trong trống không, và con thuyền ghép bằng ô nỉ trên sóng vẽ bằng phấn',
               d='Mấy ô đã nằm trong nét phấn của cô gà, mấy ô còn ở con thuyền', e='Con rắn ghép bằng ô nỉ',
               f='Một cô gà nâu ngậm một ô nỉ xanh lá trong mỏ, và con rắn trên bàn', g='Ba con vật ghép bằng ô vuông: chó, cá voi và hươu cao cổ'),
}


def put(s, x, y, form, u, fill=FELT, line=EDGE):
    """Squares of felt. (x, y) is the corner of the place (1, 1)."""
    for i, j in sorted(form):
        s.rect(x + (j - 1) * u, y + (i - 1) * u, u, u, fill, line, 2.2, r=2)


def chalk(s, x, y, form, u):
    """The chalk line round a form: each side of a square that has no neighbour."""
    for i, j in sorted(form):
        a, b = x + (j - 1) * u, y + (i - 1) * u
        for (di, dj), (p, q) in {(-1, 0): ((a, b), (a + u, b)), (1, 0): ((a, b + u), (a + u, b + u)), (0, -1): ((a, b), (a, b + u)), (0, 1): ((a + u, b), (a + u, b + u))}.items():
            if (i + di, j + dj) not in form:
                s.line(*p, *q, CHALK, 5)


def waves(s, x1, x2, y):
    s.path(f'M{x1} {y} ' + 'q14 -16 28 0 t28 0 ' * ((x2 - x1) // 56), stroke=CHALK, width=4.5, opacity=0, extra='stroke-linecap="round"')


def eye(s, x, y, place, u, look=1):
    """The chalk eye. It is on one square of felt, and it goes where this square goes."""
    a, b = x + (place[1] - .5) * u, y + (place[0] - .55) * u
    s.dot(a, b, CHALK, u * .15)
    s.dot(a + look * u * .04, b, INK, u * .07)


def legs(s, x, y, u):
    for j in (2, 4):
        a, b = x + j * u, y + 4 * u + 4
        s.path(f'M{a} {b} V{b + u * .9:.0f} m{-u * .24:.0f} 0 h{u * .56:.0f}', stroke=CHALK, width=5, opacity=0, extra='stroke-linecap="round"')


def draw(lang, t, num):
    s = Sheet(700, 330)
    cloth(s, BOARD)
    u = 50
    put(s, 200, 42, HEN, u)
    chalk(s, 200, 42, HEN, u)
    eye(s, 200, 42, (1, 5), u)
    legs(s, 200, 42, u)
    s.save('01', lang, t['a'])

    u = 36
    for name, there, form in (('02', set(), BOAT), ('03', BACK, STILL)):
        s = Sheet(700, 260)
        cloth(s, BOARD)
        put(s, 40, 40, there, u)
        chalk(s, 40, 40, HEN, u)
        legs(s, 40, 40, u)
        put(s, 300, 60, form, u)
        eye(s, 300, 60, (3, 10), u)
        waves(s, 300, 664, 194)
        s.save(name, lang, t['b' if name == '02' else 'd'])

    s = Sheet(700, 170)
    cloth(s, BOARD)
    u = 45
    put(s, 35, 62, SNAKE, u)
    eye(s, 35, 62, (1, 1), u, -1)
    s.path('M31 86 h-14 m0 0 l-7 -6 m7 6 l-7 6', stroke='#c0392b', width=3, opacity=0)
    s.save('04', lang, t['e'])

    s = Sheet(700, 370)
    s.rect(0, 0, 700, 250, '#f6efe2')
    s.rect(0, 200, 700, 50, '#b9bcbb')
    s.rect(70, 14, 110, 188, '#cfe6ee', '#704f2b', 7)                    # the open door
    s.path('M180 14 L234 26 V216 L180 202 Z', fill='#a9794c', stroke='#704f2b', width=4)
    s.add(hen(340, 226, 1.5, -1))
    s.add(f'<rect x="239" y="128" width="31" height="31" rx="2" fill="{FELT}" stroke="{EDGE}" stroke-width="2.4" transform="rotate(8 254 143)"/>')
    s.add(kit.person('alice', 580, 232, 1.5, -1, 20))
    s.rect(0, 250, 700, 120, BOARD, '#704f2b', 3)                         # the table from above
    put(s, 35, 290, REST, u)
    eye(s, 35, 290, (1, 1), u, -1)
    s.path('M31 314 h-14 m0 0 l-7 -6 m7 6 l-7 6', stroke='#c0392b', width=3, opacity=0)
    s.save('05', lang, t['f'])

    s = Sheet(700, 300)
    cloth(s)
    u = 30
    for letter, x, form in (('A', 34, DOG), ('B', 256, WHALE), ('C', 486, GIRAFFE)):
        rows = max(i for i, _ in form)
        put(s, x, 226 - rows * u, form, u, CREAM, '#5d7f99')
        s.text(x + max(j for _, j in form) * u / 2, 266, letter, size=26, bold=True)
    s.save('06', lang, t['g'])


both(draw, TEXT)
