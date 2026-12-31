"""The seven pictures of D1 11.7, drawn from the tables of bridges in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ALL, APART, BIG, BRIDGES, CLEARED, CUT, FIVE, LEFT, PULLED, ROUND, det, strike, table

GOLD, DARK, WOOD = '#f6c945', '#c4c8ce', '#cfc4ae'
AT = dict(A=(60, 50), B=(230, 40), C=(420, 40), D=(90, 190), E=(270, 180), F=(410, 170), G=(580, 110))
BESIDE = dict(A=(-26, 6), B=(0, -22), C=(0, -22), D=(-26, 6), E=(0, 36), F=(0, 36), G=(27, 6))
TEXT = {
    'en': dict(
        before='before', after='after', shut='closed', tight='pulled tight', pull=['B joined to E', 'pulling', 'one island'], whole='all eight',
        road=[('Table', 'bridges as numbers'), ('All rows', 'give only zero'), ('One island out', 'and it counts'), ('Close or pull', 'the reason'),
              ('Four turns', '144 nets'), ('Zero', 'the map is in parts')],
        titles=['The map of the seven islands. Arn has 2 bridges, Bor 4, Cal 4, Dun 3, Eld 4, Fyr 3 and Gor 2',
                'The map of Arn, Bor, Dun and Eld with five bridges, and the table with four rows and columns. The row and the column of Eld are grey',
                'Five small maps with their tables and the determinants 3, 4, 8, 16 and 0',
                'Three maps: Bor is joined to Eld, then Bor is pulled close to Eld, then both are one island with two bridges from Dun side by side',
                'Three maps: all five bridges with 8 nets, the bridge from Bor to Eld closed with 3 nets, and Bor pulled to Eld with 5 nets',
                'Two tables with six rows. In the second one there are zeros below the diagonal in the first four columns',
                'Six steps: table, all rows, one island out, close or pull, four turns, zero']),
    'vi': dict(
        before='trước', after='sau', shut='bỏ cầu', tight='kéo sát', pull=['B nối với E', 'đang kéo', 'thành một đảo'], whole='cả tám tấm',
        road=[('Lập bảng', 'cầu thành con số'), ('Để nguyên', 'chỉ được số 0'), ('Bỏ một đảo', 'là đếm được'), ('Bỏ hoặc kéo', 'lý do ở đây'),
              ('Quay bốn lượt', '144 tấm lưới'), ('Số 0', 'bản đồ nhiều mảng')],
        titles=['Bản đồ bảy đảo. Arn có 2 cầu, Bor 4, Cal 4, Dun 3, Eld 4, Fyr 3 và Gor 2',
                'Bản đồ Arn, Bor, Dun và Eld với năm chiếc cầu, cùng bảng bốn hàng bốn cột. Hàng và cột của Eld màu xám',
                'Năm bản đồ nhỏ với bảng của chúng và các định thức 3, 4, 8, 16 và 0',
                'Ba bản đồ: Bor nối với Eld, rồi Bor được kéo lại gần Eld, rồi hai đảo thành một và có hai chiếc cầu nằm cạnh nhau từ Dun đến',
                'Ba bản đồ: đủ năm cầu có 8 tấm lưới, bỏ cầu từ Bor đến Eld có 3 tấm, kéo Bor sát vào Eld có 5 tấm',
                'Hai bảng sáu hàng. Ở bảng thứ hai, trong bốn cột đầu, dưới đường chéo toàn số 0',
                'Sáu bước: lập bảng, để nguyên, bỏ một đảo, bỏ hoặc kéo, quay bốn lượt, số 0']),
}


def isle(s, x, y, word='', fill=GOLD, r=16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
    if word:
        s.text(x, y + 5.5, word, bold=True)


def draw_map(s, p, bridges, hot=(), r=14, wide=8, out=''):
    for b in bridges:
        s.line(*p[b[0]], *p[b[1]], ORANGE if b in hot else WOOD, wide)
    for v in p:
        isle(s, *p[v], v, DARK if v in out else GOLD, r)


def square(x, y, w, h):
    return dict(A=(x, y), B=(x + w, y), D=(x, y + h), E=(x + w, y + h))


def words(rows):
    """The numbers as short words: 13/5 and a true minus sign."""
    return [[str(x).replace('-', '\N{MINUS SIGN}') for x in r] for r in rows]


def big(t, num):
    s = Sheet(700, 240)
    p = {v: (a + 24, b + 8) for v, (a, b) in AT.items()}
    draw_map(s, p, BRIDGES, r=16, wide=9)
    full = table('ABCDEFG', BRIDGES)
    for i, v in enumerate('ABCDEFG'):
        dx, dy = BESIDE[v]
        s.text(p[v][0] + dx, p[v][1] + dy, str(full[i][i]), BLUE, size=20, bold=True)
    return s


def struck(t, num):
    s = Sheet(700, 268)
    draw_map(s, square(70, 70, 170, 130), FIVE, r=17, wide=9, out='E')
    rows, x, y, w, h = words(table('ABDE', FIVE)), 400, 48, 52, 40
    s.matrix(x, y, rows, w, h, lambda i, j: (DARK, .75) if 3 in (i, j) else (BLUE, .16) if i == j else (SAND, 1))
    for i, v in enumerate('ABDE'):
        s.text(x + i * (w + 5) + w / 2, y - 14, v, GREY if v == 'E' else INK, bold=True)
        s.text(x - 24, y + i * (h + 5) + h / 2 + 6, v, GREY if v == 'E' else INK, bold=True)
    s.line(x - 2, y + 3.5 * h + 15, x + 4 * w + 17, y + 3.5 * h + 15, ORANGE, 2.5)
    s.line(x + 3.5 * w + 15, y - 2, x + 3.5 * w + 15, y + 4 * h + 17, ORANGE, 2.5)
    return s


def five(t, num):
    s = Sheet(700, 322)
    maps = [('ABD', ['AB', 'AD', 'BD']), ('ABDE', ROUND), ('ABDE', FIVE), ('ABDE', ALL), ('ABDE', APART)]
    for i, (isles, bridges) in enumerate(maps):
        x = 8 + 138.5 * i
        s.rect(x, 8, 130, 306, SAND, r=9)
        p = square(x + 30, 36, 70, 74)
        draw_map(s, {v: p[v] for v in isles}, bridges, r=13, out=isles[-1])
        rows = strike(isles, bridges, isles[-1])[1]
        n = len(rows)
        s.matrix(x + 67.5 - n * 18, 142 + (3 - n) * 17, words(rows), 31, 29, lambda a, b: (BLUE, .16) if a == b else ('#fff', 1))
        s.text(x + 65, 294, str(det(rows)), size=26, bold=True)
    return s


def joined(s, x, y=0):
    """Bor and Eld as one island, with two bridges from Dun side by side."""
    p, new = square(x + 46, y + 76, 116, 84), (x + 162, y + 118)
    s.line(*p['A'], *new, WOOD, 8)
    s.line(*p['A'], *p['D'], WOOD, 8)
    s.path(f'M{x + 46} {y + 160}Q{x + 88} {y + 118} {x + 162} {y + 118}', stroke=WOOD, width=8)
    s.path(f'M{x + 46} {y + 160}Q{x + 122} {y + 172} {x + 162} {y + 118}', stroke=WOOD, width=8)
    isle(s, *p['A'], 'A', r=14)
    isle(s, *p['D'], 'D', r=14)
    isle(s, *new, 'BE', DARK, 20)


def pulling(t, num):
    s = Sheet(700, 200)
    for i, title in enumerate(t['pull']):
        x = 8 + 238 * i
        s.rect(x, 8, 208, 184, SAND, r=9)
        s.text(x + 104, 36, title, bold=True)
        p = square(x + 46, 76, 116, 84)
        if i == 1:
            p |= dict(B=(x + 162, 98), E=(x + 162, 144))
        if i < 2:
            draw_map(s, p, FIVE, hot=['BE'], out='E')
            s.arrow(x + 213, 100, x + 233, 100, GREY, 2)
        else:
            joined(s, x)
    return s


def split(t, num):
    s = Sheet(700, 372)
    boxes = [(t['whole'], FIVE), (t['shut'], CUT), (t['tight'], None)]
    for i, (title, bridges) in enumerate(boxes):
        x = 8 + 238 * i
        s.rect(x, 8, 208, 356, SAND, r=9)
        s.text(x + 104, 36, title, bold=True)
        p = square(x + 46, 76, 116, 84)
        if bridges:
            draw_map(s, p, bridges, hot=['BE'], out='E')
            rows = strike('ABDE', bridges, 'E')[1]
        else:
            joined(s, x)
            rows = strike('ADE', PULLED, 'E')[1]
        n = len(rows)
        wide = n * 45 - 5
        s.matrix(x + 104 - wide / 2, 198 + (3 - n) * 18, words(rows), 40, 32,
                 lambda a, b, new=bridges == CUT: (ORANGE, .45) if new and a == b == 1 else ('#fff', 1))
        s.text(x + 104, 348, str(det(rows)), size=26, bold=True)
    s.text(231, 200, '=', size=26, bold=True)
    s.text(469, 200, '+', size=26, bold=True)
    return s


def wheels(t, num):
    s = Sheet(700, 306)
    for k, (title, rows) in enumerate(((t['before'], BIG), (t['after'], CLEARED))):
        x, w, h = 40 + 348 * k, 45, 34
        s.text(x + 147, 24, title, bold=True)

        def fill(i, j, after=k):
            if i == j:
                return ORANGE if after and i < 4 else BLUE, .3
            return ('#fff', 1) if after and j < min(i, 4) else (SAND, 1)
        s.matrix(x, 62, words(rows), w, h, fill)
        for i, v in enumerate(LEFT):
            s.text(x + i * (w + 5) + w / 2, 50, v, bold=True)
            s.text(x - 21, 62 + i * (h + 5) + h / 2 + 6, v, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip([big, struck, five, pulling, split, wheels, road], t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
