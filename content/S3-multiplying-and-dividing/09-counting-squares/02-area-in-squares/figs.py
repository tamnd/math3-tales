"""The pictures of S3 9.2: fourteen squares of felt are a hen, then a boat, then a snake, and then a real hen comes in."""
import kit
from market import CREAM, FELT, INK, cloth, hen
from sheet import Sheet, both

EDGE, CHALK, BOARD = '#3f6b43', '#ffffff', '#b98f63'          # the line of a square, the chalk, the wood of the long table


def cells(*rows):
    return {(i, j) for i, row in enumerate(rows, 1) for j, sign in enumerate(row, 1) if sign == '#'}


HEN = cells('....#.', '##..##', '#####.', '.####.')
BOAT = cells('...##...', '########', '..####..')
SNAKE = cells('#' * 14)
DOG = cells('....##.', '#...###', '######.', '#....#.')
WHALE = cells('..##...', '.####.#', '#######')
GIRAFFE = cells('##....', '.#....', '.#....', '.#####', '.#...#', '.#...#')
BACK = {(4, 2), (4, 3), (4, 4), (4, 5), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5)}     # these squares are in the hen again
STILL = {(1, 4), (1, 5), (2, 6), (2, 7), (2, 8)}                                  # these are still in the boat
assert [len(c) for c in (HEN, BOAT, SNAKE, DOG, WHALE, GIRAFFE)] == [14, 14, 14, 14, 14, 13]
assert BACK < HEN and STILL < BOAT and len(BACK) == 9 and len(STILL) == 5 and len(BACK) + len(STILL) == 14

TEXT = {
    'en': dict(a='A hen of felt squares with an eye and legs of chalk', b='A boat of felt squares on waves of chalk', c='The chalk line round the hen, empty, and the boat of felt squares beside it',
               d='Some squares lie in the chalk line of the hen again, and some are still in the boat', e='The snake of felt squares', f='A brown hen with a green square in her beak',
               g='Three animals of squares: a dog, a whale and a giraffe'),
    'vi': dict(a='Cô gà ghép bằng ô nỉ, mắt và chân vẽ bằng phấn', b='Con thuyền ghép bằng ô nỉ trên sóng vẽ bằng phấn', c='Nét phấn quanh cô gà, bên trong trống không, và con thuyền ghép bằng ô nỉ ở bên cạnh',
               d='Mấy ô đã nằm trong nét phấn của cô gà, mấy ô còn ở con thuyền', e='Con rắn ghép bằng ô nỉ', f='Một cô gà nâu ngậm một ô nỉ xanh lá trong mỏ',
               g='Ba con vật ghép bằng ô vuông: chó, cá voi và hươu cao cổ'),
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


def draw(lang, t, num):
    s = Sheet(700, 330)
    cloth(s, BOARD)
    u = 50
    put(s, 200, 42, HEN, u)
    s.dot(200 + 4.5 * u, 42 + .45 * u, CHALK, 7)
    s.dot(200 + 4.5 * u + 2, 42 + .45 * u, INK, 3.4)
    s.path('M300 246 V296 m-12 0 h28 M400 246 V296 m-12 0 h28', stroke=CHALK, width=5, opacity=0, extra='stroke-linecap="round"')
    s.save('01', lang, t['a'])

    s = Sheet(700, 290)
    cloth(s, BOARD)
    put(s, 150, 54, BOAT, u)
    waves(s, 70, 630, 232)
    waves(s, 98, 602, 256)
    s.save('02', lang, t['b'])

    u = 38
    s = Sheet(700, 250)
    cloth(s, BOARD)
    chalk(s, 46, 46, HEN, u)
    put(s, 340, 64, BOAT, u)
    s.save('03', lang, t['c'])

    s = Sheet(700, 250)
    cloth(s, BOARD)
    put(s, 46, 46, BACK, u)
    chalk(s, 46, 46, HEN, u)
    put(s, 340, 64, STILL, u)
    s.save('04', lang, t['d'])

    s = Sheet(700, 170)
    cloth(s, BOARD)
    u = 45
    put(s, 35, 62, SNAKE, u)
    s.dot(35 + .45 * u, 62 + .4 * u, CHALK, 6.5)
    s.dot(35 + .45 * u - 2, 62 + .4 * u, INK, 3)
    s.path('M31 86 h-14 m0 0 l-7 -6 m7 6 l-7 6', stroke='#c0392b', width=3, opacity=0)
    s.save('05', lang, t['e'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f6efe2')
    s.rect(0, 250, 700, 50, '#b9bcbb')
    s.rect(70, 20, 130, 232, '#cfe6ee', '#704f2b', 7)                    # the open door
    s.path('M200 20 L262 34 V268 L200 252 Z', fill='#a9794c', stroke='#704f2b', width=4)
    s.add(hen(390, 276, 2, -1))
    s.add(f'<rect x="247" y="146" width="44" height="44" rx="2" fill="{FELT}" stroke="{EDGE}" stroke-width="2.6" transform="rotate(8 269 168)"/>')
    s.add(kit.person('alice', 600, 282, 1.5, -1, 20))
    s.save('06', lang, t['f'])

    s = Sheet(700, 300)
    cloth(s)
    u = 30
    for letter, x, form in (('A', 34, DOG), ('B', 256, WHALE), ('C', 486, GIRAFFE)):
        rows = max(i for i, _ in form)
        put(s, x, 226 - rows * u, form, u, CREAM, '#5d7f99')
        s.text(x + max(j for _, j in form) * u / 2, 266, letter, size=26, bold=True)
    s.save('07', lang, t['g'])


both(draw, TEXT)
