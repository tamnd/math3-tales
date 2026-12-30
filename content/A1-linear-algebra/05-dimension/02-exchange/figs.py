"""The seven pictures of A1 5.2, drawn from the keys in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BAD, E1, E2, E3, FOURTH, W1, W2, W3, recipe

GREEN = '#398d76'
BRASS = '#a8811f'
TEXT = {
    'en': dict(
        rule='One comes in, one goes out', e=('east', 'north', 'up'), pin='brass pin', new='new key w', east2='2 turns east', north1='1 turn north',
        out='not reached', flat='reached: the lid only', days=['at the start', 'first swap', 'second swap', 'third swap'], leaves='{} leaves', enters='{} comes in',
        old='weight on an old key', young='weights on new keys', no='no old key can pay', yes='the east key pays', wait='has no part',
        ind='new keys', span='old keys', out_goes='leaves', fourth='a fourth key', made='made of w₁, w₂, w₃',
        road=[('A new key comes', 'to a board that spans'), ('Write its recipe', 'from the keys on the board'), ('An old key has weight not 0', 'it may leave'),
              ('All old weights are 0', 'made of new keys: send it away'), ('The board still spans', 'after n swaps no old key is left')],
        titles=['A board with three hooks. The keys have the numbers (1, 0, 0), (0, 1, 0) and (0, 0, 1)',
                'A lid with a path of two steps east and one step north. One arrow, the new key, goes to the same place',
                'A box with three arrows that lie flat on the lid. A point above the lid is not reached',
                'Four boards with three hooks. From board to board one old key leaves and one orange new key comes in',
                'Bars of weights. The key (0, 1, 2) has weight 0 on the east key. The key (0, 1, 1) has weight minus 1 on it',
                'Three new keys stand above the three old keys that they drive out. A fourth key stands apart, because no old key is left',
                'A map: a new key comes, its recipe is written, and an old key with a weight that is not 0 may leave']),
    'vi': dict(
        rule='Một chiếc vào, một chiếc ra', e=('sang đông', 'lên bắc', 'lên cao'), pin='chốt đồng', new='chìa mới w', east2='2 vòng sang đông', north1='1 vòng lên bắc',
        out='không đến được', flat='đến được: chỉ mặt nắp', days=['lúc đầu', 'đổi lần một', 'đổi lần hai', 'đổi lần ba'], leaves='{} đi ra', enters='{} đi vào',
        old='hệ số ở chìa cũ', young='hệ số ở chìa mới', no='không chìa cũ nào đổi được', yes='đưa chìa đông ra đổi được', wait='không góp gì',
        ind='chìa mới', span='chìa cũ', out_goes='đi ra', fourth='chiếc thứ tư', made='ghép từ w₁, w₂, w₃',
        road=[('Chìa mới đến', 'bảng đang là hệ sinh'), ('Viết công thức của nó', 'ghép từ chìa trên bảng'), ('Chìa cũ có hệ số khác 0', 'cho đi được'),
              ('Chìa cũ đều có hệ số 0', 'ghép từ chìa mới: không nhận'), ('Bảng vẫn là hệ sinh', 'sau n lần thì hết chìa cũ')],
        titles=['Tấm bảng có ba cái móc. Ba chiếc chìa mang các số (1, 0, 0), (0, 1, 0) và (0, 0, 1)',
                'Mặt nắp hộp với đường đi hai bước sang đông và một bước lên bắc. Một mũi tên, chìa mới, đi đến cùng chỗ',
                'Chiếc hộp có ba mũi tên nằm bẹp trên mặt nắp. Một điểm phía trên nắp không đến được',
                'Bốn tấm bảng ba móc. Từ bảng này sang bảng kia, một chìa cũ đi ra và một chìa mới màu cam đi vào',
                'Các thanh hệ số. Chìa (0, 1, 2) có hệ số 0 ở chìa đông. Chìa (0, 1, 1) có hệ số trừ 1 ở đó',
                'Ba chìa mới đứng trên ba chìa cũ mà chúng thay chỗ. Chiếc thứ tư đứng riêng, vì không còn chìa cũ nào',
                'Sơ đồ: chìa mới đến, viết công thức, chìa cũ nào có hệ số khác 0 thì cho đi được']),
}


def key(s, x, y, colour, size=1.0):
    """A key that hangs from the hook at (x, y)."""
    s.line(x, y - 16 * size, x, y - 6 * size, INK, 3)
    s.ring(x, y + 8 * size, 13 * size, colour=colour, width=6 * size, dash='')
    s.line(x, y + 21 * size, x, y + 66 * size, colour, 7 * size)
    s.line(x, y + 62 * size, x + 17 * size, y + 62 * size, colour, 7 * size)
    s.line(x, y + 48 * size, x + 12 * size, y + 48 * size, colour, 6 * size)


def triple(v, num):
    return '(' + ', '.join(num(c) for c in v) + ')'


def board(t, num):
    s = Sheet(700, 270)
    s.rect(60, 14, 580, 236, SAND, INK, r=10)
    s.text(350, 48, t['rule'], bold=True, size=18)
    for i, (v, size) in enumerate(((E1, 1.2), (E2, 1.2), (E3, .8))):
        x = 125 + 190 * i
        key(s, x, 94, BLUE, size)
        s.text(x + 36, 128, f'e{"₁₂₃"[i]}', at='start', bold=True, size=18)
        s.text(x + 36, 153, triple(v, num), at='start', size=15)
        s.text(x + 24, 220, t['e'][i], size=15)
    return s


def slab(s, x, y, a, b, c, d):
    """The lid of a box seen from the front and above. The function that it returns gives the paper point of (east, north, up)."""
    def p(e, n, u=0):
        return x + e * a + n * b, y - n * c - u * d
    return p


def lid3(s, p, e, n):
    s.poly([p(0, 0), p(e, 0), p(e, n), p(0, n)], '#fff', INK)
    for i in range(1, e):
        s.line(*p(i, 0), *p(i, n), PALE, 1)
    for j in range(1, n):
        s.line(*p(0, j), *p(e, j), PALE, 1)
    (x0, y0), (x1, _) = p(0, 0), p(e, 0)
    s.rect(x0, y0, x1 - x0, 24, SAND, INK, r=0)


def go(s, a, b, colour):
    s.arrow(*a, *b, colour, 4, head=14)


def made_of(t, num):
    s = Sheet(700, 262)
    p = slab(s, 100, 208, 128, 56, 78, 0)
    lid3(s, p, 3, 2)
    go(s, p(0, 0), p(1, 0), BLUE)
    go(s, p(1, 0), p(2, 0), BLUE)
    go(s, p(2, 0), p(2, 1), GREEN)
    go(s, p(0, 0), p(2, 1), ORANGE)
    s.dot(*p(0, 0), BRASS, 8)
    s.text(p(1, 0)[0], 252, t['east2'], size=15)
    s.text(p(2, .45)[0] + 14, p(2, .45)[1] + 2, t['north1'], at='start', size=15)
    s.text(p(1, .85)[0] - 26, p(1, .85)[1], t['new'], bold=True)
    s.text(88, 200, t['pin'], at='end', size=14)
    return s


def flat(t, num):
    s = Sheet(700, 292)
    p = slab(s, 90, 236, 128, 56, 60, 82)
    lid3(s, p, 3, 2)
    go(s, p(0, 0), p(1, 0), BLUE)
    go(s, p(0, 0), p(0, 1), GREEN)
    go(s, p(0, 0), p(2, 1), ORANGE)
    s.dot(*p(0, 0), BRASS, 8)
    s.text(p(.6, 0)[0], p(.6, 0)[1] + 18, 'e₁', bold=True)
    s.text(p(0, .6)[0] - 14, p(0, .6)[1] - 2, 'e₂', bold=True)
    s.text(p(1.4, .85)[0], p(1.4, .85)[1], 'w', bold=True)
    a, b = p(2, 1), p(2, 1, 1.35)
    s.line(*a, *b, GREY, 2, dash='5 5')
    s.ring(b[0], b[1], 9, colour=INK, width=2, dash='')
    s.text(b[0] + 18, b[1] + 5, f"(2, 1, 1): {t['out']}", at='start', bold=True)
    s.text(p(1.5, 0)[0], 283, t['flat'], size=15)
    return s


def swaps(t, num):
    s = Sheet(700, 244)
    rows = [('e₁', 'e₂', 'e₃'), ('e₁', 'w₁', 'e₃'), ('e₁', 'w₁', 'w₂'), ('w₃', 'w₁', 'w₂')]
    for k, row in enumerate(rows):
        x = 14 + 176 * k
        s.rect(x, 42, 144, 134, SAND, INK, r=8)
        s.text(x + 72, 28, t['days'][k], bold=True, size=15)
        for i, name in enumerate(row):
            key(s, x + 24 + 46 * i, 66, ORANGE if name[0] == 'w' else BLUE, .8)
            s.text(x + 26 + 46 * i, 162, name, bold=True, size=16)
        if k:
            s.arrow(x - 28, 108, x - 5, 108, INK, 2)
            i = next(i for i in range(3) if row[i] != rows[k - 1][i])
            s.text(x + 72, 204, t['leaves'].format(rows[k - 1][i]), size=15)
            s.text(x + 72, 228, t['enters'].format(row[i]), size=15)
    return s


def bars(t, num):
    s = Sheet(700, 304)
    s.text(330, 26, t['old'], size=15)
    s.text(530, 26, t['young'], size=15)
    for k, (v, word) in enumerate(((BAD, t['no']), (W3, t['yes']))):
        top = 46 + k * 128
        s.rect(20, top, 660, 112, SAND, '', r=8)
        s.text(36, top + 48, triple(v, num), at='start', bold=True, size=18)
        s.text(36, top + 78, word, at='start', size=15)
        zero = top + 66
        for i, (c, name, x) in enumerate(zip(recipe(v, (E1, W1, W2)), ('e₁', 'w₁', 'w₂'), (330, 474, 598), strict=True)):
            s.line(x - 34, zero, x + 34, zero, INK, 1.5)
            h, c = 20 * abs(float(c)), float(c)
            if c:
                s.rect(x - 16, zero - h if c > 0 else zero, 32, h, BLUE if i == 0 else ORANGE, '', r=0, opacity=.8)
            s.text(x + 24, zero - 8 if c >= 0 else zero + 18, num(c), at='start', bold=True, size=16)
            s.text(x - 41, zero + 6, name, at='end', bold=True, size=16)
    return s


def chase(t, num):
    s = Sheet(700, 262)
    s.text(20, 76, t['ind'], at='start', bold=True)
    s.text(20, 206, t['span'], at='start', bold=True)
    for i, (new, old) in enumerate((('w₁', 'e₂'), ('w₂', 'e₃'), ('w₃', 'e₁'))):
        x = 150 + 116 * i
        key(s, x, 38, ORANGE, .9)
        s.text(x + 22, 62, new, at='start', bold=True)
        s.arrow(x, 106, x, 150, INK, 2)
        key(s, x, 172, '#9db9dc', .9)
        s.text(x + 22, 196, old, at='start', bold=True)
        s.text(x + 22, 218, t['out_goes'], at='start', size=14)
    s.rect(490, 14, 196, 234, 'none', GREY, 1.5, r=8)
    s.text(588, 42, t['fourth'], bold=True)
    key(s, 588, 76, GREY, .9)
    s.text(588, 176, triple(FOURTH, num), size=17)
    s.text(588, 212, t['made'], size=15)
    return s


def road(t, num):
    s, r = Sheet(700, 296), t['road']

    def box(x, y, w, k):
        s.rect(x, y, w, 68, SAND, INK, r=9)
        s.text(x + w / 2, y + 29, r[k][0], bold=True, size=15)
        s.text(x + w / 2, y + 51, r[k][1], size=14)
    box(12, 112, 196, 0)
    box(240, 112, 206, 1)
    box(466, 20, 224, 2)
    box(466, 206, 224, 3)
    box(196, 14, 236, 4)
    s.arrow(210, 146, 236, 146, INK, 2)
    s.arrow(448, 132, 490, 92, INK, 2)
    s.arrow(448, 160, 490, 202, INK, 2)
    s.arrow(464, 50, 436, 50, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((board, made_of, flat, swaps, bars, chase, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
