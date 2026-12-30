"""The seven pictures of A1 12.5: two jugs, a matrix in two halves, six steps, two staircases, empty places, and dots that lean."""
import random
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BIG, HALF, RIGHT, SMALL, X, Y, half, new_places, star

CLAY, DARK = '#d9a27c', '#8f5a35'
TEXT = {
    'en': dict(
        oliver='the jug of Oliver', frederick='the jug of Frederick', left='left half', right='right half', seam='seam', mouth='mouth', handle='handle', mirror='the seam', after=['after column 1', 'after column 2', 'after column 3'], matrix='A',
        down='down', up='up', first='the busy one first', last='the busy one last', full=['numbers of A', 'filled in later'], count='places filled in later', independent='independent: z', together='together: x = Lz',
        boxes=[('The bowl', 'A = RᵀR, many halves'), ('One half is enough', 'zeros above the seam'), ('Column by column', 'take away, root, divide'), ('Root of 0 or less', 'then it is no bowl'), ('Two staircases', 'solve Ax = b'), ('L times z', 'numbers that go together')],
        titles=['Two jugs from above with the seam of the mould. On the first, half a mouth meets half a handle at both ends. On the second there is a whole mouth at one end and a whole handle at the other',
                'The matrix 4, 2, 2, 3 is the product of the lower half 2, 0, 1, root of 2 and its mirror image',
                'The matrix A and three stages of its half: after the first, the second and the third column',
                'Two staircases. Down: 8, 10, 11 give 4, 3, 2. Up: 4, 3, 2 give 1, 1, 1',
                'A matrix with eight rows in two orders. With the full row first, 21 empty places of its half are filled; with the full row last, none',
                'Two clouds of dots: the first is round, and the second is stretched and leans to the upper right',
                'The road from the bowl over one half, the columns and a root of 0 or less to the two staircases and the random numbers']),
    'vi': dict(
        oliver='bình của Oliver', frederick='bình của ông Frederick', left='nửa trái', right='nửa phải', seam='đường ghép', mouth='miệng', handle='quai', mirror='đường ghép', after=['xong cột 1', 'xong cột 2', 'xong cột 3'], matrix='A',
        down='đi xuống', up='đi lên', first='người bận nhất đứng đầu', last='người bận nhất đứng cuối', full=['số có sẵn trong A', 'bị lấp về sau'], count='số chỗ bị lấp', independent='độc lập: z', together='đi cùng nhau: x = Lz',
        boxes=[('Chiếc bát', 'A = RᵀR, nhiều nửa'), ('Chỉ cần một nửa', 'trên đường ghép là 0'), ('Từng cột một', 'trừ, khai căn, chia'), ('Dưới căn là 0 hay âm', 'không phải là bát'), ('Hai cầu thang', 'giải Ax = b'), ('L nhân z', 'các số đi cùng nhau')],
        titles=['Hai chiếc bình nhìn từ trên xuống, có đường ghép của khuôn. Ở bình thứ nhất, nửa cái miệng gặp nửa cái quai ở cả hai đầu. Bình thứ hai có miệng trọn vẹn ở một đầu và quai trọn vẹn ở đầu kia',
                'Ma trận 4, 2, 2, 3 là tích của nửa dưới 2, 0, 1, căn của 2 với ảnh trong gương của nó',
                'Ma trận A và ba giai đoạn của một nửa: sau cột thứ nhất, thứ hai và thứ ba',
                'Hai cầu thang. Đi xuống: 8, 10, 11 cho 4, 3, 2. Đi lên: 4, 3, 2 cho 1, 1, 1',
                'Một ma trận tám hàng xếp theo hai thứ tự. Hàng đầy đứng đầu thì 21 chỗ trống của một nửa bị lấp, đứng cuối thì không chỗ nào',
                'Hai đám chấm: đám thứ nhất tròn, đám thứ hai bị kéo giãn và nghiêng về góc trên bên phải',
                'Con đường từ chiếc bát qua một nửa, từng cột và số 0 hay số âm dưới dấu căn đến hai cầu thang và các số ngẫu nhiên']),
}


def jugs(t, num):
    s = Sheet(700, 344)
    cy = 178

    def mouth_and_handle(cx, turn, clip):
        """A mouth above and a handle below, cut by the clip and turned round the middle of the jug."""
        s.add(f'<g clip-path="url(#jug-{clip})"><g transform="rotate({turn} {cx} {cy})">')
        s.path(f'M{cx - 26} {cy + 74}C{cx - 34} {cy + 136} {cx + 34} {cy + 136} {cx + 26} {cy + 74}', stroke=DARK, width=13)
        s.path(f'M{cx - 40} {cy - 70}Q{cx} {cy - 142} {cx + 40} {cy - 70}Z', CLAY, DARK, 3)
        s.add(f'<circle cx="{cx}" cy="{cy}" r="80" fill="{CLAY}" stroke="{DARK}" stroke-width="3"/>')
        s.path(f'M{cx - 52} {cy - 30}Q{cx} {cy - 128} {cx + 52} {cy - 30}A60 60 0 1 1 {cx - 52} {cy - 30}Z', '#6d4227', opacity=.85)
        s.add('</g></g>')

    for cx, name, key, turn in ((178, t['oliver'], 'o', 180), (522, t['frederick'], 'f', 0)):
        s.text(cx, 26, name, bold=True)
        s.add(f'<clipPath id="jug-{key}l"><rect x="{cx - 150}" y="40" width="150" height="280"/></clipPath><clipPath id="jug-{key}r"><rect x="{cx}" y="40" width="150" height="280"/></clipPath>')
        mouth_and_handle(cx, 0, key + 'l')
        mouth_and_handle(cx, turn, key + 'r')
        s.line(cx, 42, cx, 320, BLUE, 2.4, '8 6')
        s.text(cx - 90, cy + 5, t['left'], at='end', size=14)
        s.text(cx + 90, cy + 5, t['right'], at='start', size=14)
        s.text(cx - 40, cy - 92, t['mouth'], '#555', 'end', size=14)
        s.text(cx - 40, cy + 112, t['handle'], '#555', 'end', size=14)
        s.text(cx + 40, cy - 92, t['handle' if turn else 'mouth'], '#555', 'start', size=14)
        s.text(cx + 40, cy + 112, t['mouth' if turn else 'handle'], '#555', 'start', size=14)
        s.text(cx + 8, 336, t['seam'], BLUE, 'start', size=14)
    return s


def two_halves(t, num):
    s = Sheet(700, 214)
    low = half(SMALL)
    names = [['2', '0'], ['1', '√2']]
    assert low[0] == [2, 0] and abs(low[1][1] - sqrt(2)) < 1e-12
    y = 52
    s.matrix(40, y, [[num(v) for v in row] for row in SMALL], 66, 52, fill=lambda i, j: ('#8d8d8d', .18))
    s.matrix(284, y, names, 66, 52, fill=lambda i, j: (BLUE, .3) if i >= j else ('#8d8d8d', .07))
    s.matrix(514, y, [list(c) for c in zip(*names, strict=True)], 66, 52, fill=lambda i, j: (ORANGE, .3) if j >= i else ('#8d8d8d', .07))
    for x, words in ((226, '='), (468, '·')):
        s.text(x, y + 62, words, size=28, bold=True)
    for x, name in ((108, 'A'), (352, 'L'), (582, 'Lᵀ')):
        s.text(x, 30, name, bold=True, size=18)
    for x in (284, 514):
        for i in (0, 1):
            s.rect(x + 71 * i + 2, y + 57 * i + 2, 62, 48, 'none', INK, 1.6, 3)
    s.text(467, 196, t['mirror'], '#555', size=15)
    s.line(410, 182, 392, 165, GREY, 1.4)
    s.line(524, 184, 604, 165, GREY, 1.4)
    return s


def steps(t, num):
    s = Sheet(700, 226)
    order = {(0, 0): 1, (1, 0): 2, (2, 0): 3, (1, 1): 4, (2, 1): 5, (2, 2): 6}
    y, w, h = 50, 42, 40
    s.matrix(20, y, [[num(v) for v in row] for row in BIG], w, h, fill=lambda i, j: ('#8d8d8d', .18))
    s.text(88, 28, t['matrix'], bold=True, size=18)
    for k in range(3):
        x = 206 + 172 * k
        rows = [['' if j > k and i >= j else num(HALF[i][j]) for j in range(3)] for i in range(3)]
        s.matrix(x, y, rows, w, h, fill=lambda i, j, k=k: ('#8d8d8d', .06) if j > i or j > k else (ORANGE, .4) if j == k else (BLUE, .25))
        s.text(x + 68, 28, t['after'][k], bold=True, size=15)
        for (i, j), n in order.items():
            if j == k:
                s.dot(x + 47 * j + 3, y + 45 * i + 3, '#666', 9, str(n))
    return s


def staircases(t, num):
    s = Sheet(700, 326)
    w, h = 62, 62
    for x0, going, m, given, found in ((26, 'down', HALF, RIGHT, Y), (386, 'up', [list(c) for c in zip(*HALF, strict=True)], Y, X)):
        s.text(x0 + 93, 30, t[going], bold=True, size=18)
        names = 'y' if going == 'down' else 'x'
        for i, row in enumerate(m):
            for j, v in enumerate(row):
                if v:
                    x, y = x0 + w * j, 50 + h * i
                    new = i == j
                    s.rect(x, y, w - 3, h - 3, ORANGE if new else BLUE, r=3, opacity=.38 if new else .16)
                    s.text(x + w / 2 - 1, y + 36, f"{num(v)}{names}{'₁₂₃'[j]}" if v != 1 else f"{names}{'₁₂₃'[j]}", size=17)
            s.text(x0 + 200, 50 + h * i + 36, f'= {num(given[i])}', at='start', size=17)
            s.text(x0 + 252, 50 + h * i + 36, f"{names}{'₁₂₃'[i]} = {num(found[i])}", ORANGE, 'start', size=16, bold=True)
        x1, x2 = x0 + 10, x0 + 176
        if going == 'down':
            s.arrow(x1, 262, x2, 300, INK, 2.2)
        else:
            s.arrow(x2, 300, x1, 262, INK, 2.2)
    s.line(350, 20, 350, 306, PALE, 1.5)
    return s


def empty_places(t, num):
    s = Sheet(700, 420)
    c = 17
    for x0, first, name in ((60, True, t['first']), (300, False, t['last'])):
        a = star(first)
        low, new = half(a), new_places(a)
        s.text(x0 + 4 * c, 26, name, bold=True, size=14)
        for y0, m, lower, word in ((42, a, False, 'A'), (222, low, True, 'L')):
            s.rect(x0 - 3, y0 - 3, 8 * c + 5, 8 * c + 5, 'none', INK, 1.5, 2)
            s.text(x0 - 26, y0 + 4 * c + 6, word, bold=True, size=18)
            for i in range(8):
                for j in range(8):
                    x, y = x0 + c * j, y0 + c * i
                    if abs(m[i][j]) > 1e-12:
                        s.rect(x, y, c - 1.5, c - 1.5, ORANGE if lower and (i, j) in new else BLUE, r=2, opacity=.9 if lower and (i, j) in new else .65)
                    else:
                        s.rect(x, y, c - 1.5, c - 1.5, '#f0f0f0', r=2)
        s.text(x0 + 4 * c, 392, len(new), ORANGE if new else INK, bold=True, size=20)
    for y, colour, words in ((160, BLUE, t['full'][0]), (194, ORANGE, t['full'][1])):
        s.rect(506, y, 18, 18, colour, r=2, opacity=.75)
        s.text(534, y + 14, words, at='start', size=15)
    s.text(506, 392, t['count'], at='start', size=15)
    return s


def clouds(t, num):
    s = Sheet(700, 356)
    dice = random.Random(12)
    z = [(dice.gauss(0, 1), dice.gauss(0, 1)) for _ in range(200)]
    low = half(SMALL)
    for cx, names, points, word in ((178, ('z₁', 'z₂'), z, t['independent']), (522, ('x₁', 'x₂'), [(low[0][0] * a, low[1][0] * a + low[1][1] * b) for a, b in z], t['together'])):
        cy, k = 196, 26
        s.text(cx, 24, word, bold=True)
        s.arrow(cx - 146, cy, cx + 150, cy, GREY, 1.4, head=9)
        s.arrow(cx, cy + 146, cx, cy - 146, GREY, 1.4, head=9)
        s.text(cx + 146, cy + 24, names[0], '#555', size=16)
        s.text(cx - 18, cy - 136, names[1], '#555', size=16)
        for a, b in points:
            if abs(a * k) < 146 and abs(b * k) < 146:
                s.dot(cx + k * a, cy - k * b, BLUE, 3.2)
    return s


def road(t, num):
    s = Sheet(700, 216)
    s.road(t['boxes'])
    return s


def draw(lang, t, num):
    pictures = (jugs, two_halves, steps, staircases, empty_places, clouds, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
