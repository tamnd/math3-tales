"""The seven pictures of A1 3.6: the cuts, the sum in two parts, cuts that match, the influences, the way back, the tiles."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BY_ROWS, BY_TILES, LOWER, TILE, UPPER, A, B, D, M, X, Y, plus, product

GREEN = '#4d7c5a'
TINT = {'A': (BLUE, .3), 'B': (ORANGE, .32), '0': (PALE, .7), 'D': (GREEN, .32)}
TEXT = {
    'en': dict(
        goods=['honey', 'cheese', 'tea', 'sugar'], small='small', large='large', upper='upper village', lower='lower village',
        no='does not fit', yes='fits', machine='machine', paper='paper', parcels='parcels', store=['honey, cheese', 'tea, sugar'], none='dashed: no influence',
        back=['tea, sugar', 'honey, cheese'], take='take away', rest='the rest', rows='by rows', tiles='by tiles', trips='trips', first='first matrix', second='second matrix',
        need='needed for one step',
        road=[('Cut', 'blocks'), ('Add in parts', 'Ax + By'), ('Cuts that match', 'then like numbers'), ('Zero block', 'no influence'),
              ('Way back', 'begin at the bottom'), ('Tiles', 'fewer trips')],
        titles=['The table with four rows and four columns, cut into the blocks A, B, 0 and D',
                'The row 2, 1, 1, 0 and the order 3, 1, 2, 4, cut in the middle: 7 plus 2 is 9',
                'On the left the machine is cut 2 and 2 and the paper 1 and 3. On the right both are cut 2 and 2',
                'Arrows A, B and D lead from the parcels to the goods. Only a dashed line with a 0 leads from the upper village to tea and sugar',
                'From tea 6 and sugar 10 come 2 and 4. They used 2 and 8, so 7 and 4 are left, and from these come 3 and 1',
                'By rows, one row needs the whole second matrix, 32 trips. By tiles, one tile needs one tile, 8 trips',
                'Six steps: cut, add in parts, cuts that match, zero block, way back, tiles']),
    'vi': dict(
        goods=['mật ong', 'phô mai', 'trà', 'đường'], small='nhỏ', large='lớn', upper='Làng Trên', lower='Làng Dưới',
        no='không khớp', yes='khớp', machine='cỗ máy', paper='tờ đơn', parcels='gói của', store=['mật ong, phô mai', 'trà, đường'], none='nét đứt: không ảnh hưởng',
        back=['trà, đường', 'mật ong, phô mai'], take='bớt đi', rest='còn lại', rows='theo hàng', tiles='theo ô gạch', trips='chuyến', first='ma trận thứ nhất', second='ma trận thứ hai',
        need='cần cho một bước',
        road=[('Cắt', 'thành khối'), ('Cộng từng phần', 'Ax + By'), ('Nhát cắt khớp', 'nhân khối như nhân số'), ('Khối 0', 'không ảnh hưởng'),
              ('Đường về', 'bắt đầu từ dưới'), ('Ô gạch', 'bớt số chuyến')],
        titles=['Bảng bốn hàng bốn cột được cắt thành các khối A, B, 0 và D',
                'Hàng 2, 1, 1, 0 và đơn hàng 3, 1, 2, 4 được cắt ở giữa: 7 cộng 2 bằng 9',
                'Bên trái máy cắt 2 và 2 còn giấy cắt 1 và 3. Bên phải cả hai đều cắt 2 và 2',
                'Các mũi tên A, B và D đi từ các gói đến món hàng. Từ Làng Trên đến trà và đường chỉ có nét đứt với số 0',
                'Từ 6 trà và 10 đường suy ra 2 và 4. Chúng dùng hết 2 và 8, còn lại 7 và 4, từ đó suy ra 3 và 1',
                'Theo hàng thì mỗi hàng cần cả ma trận thứ hai, 32 chuyến. Theo ô gạch thì mỗi ô cần một ô, 8 chuyến',
                'Sáu bước: cắt, cộng từng phần, nhát cắt khớp, khối 0, đường về, ô gạch']),
}


def words(m, num):
    return [[num(v) for v in row] for row in m]


def which(i, j):
    return TINT['AB'[j > 1] if i < 2 else '0D'[j > 1]]


def cuts(t, num):
    s = Sheet(700, 330)
    x, y, gap = 240, 84, 18
    for j, word in enumerate((t['small'], t['large']) * 2):
        s.text(x + 34 + j * 72 + (gap if j > 1 else 0), y - 12, word, size=15)
    s.text(x + 70, y - 42, t['upper'], BLUE, bold=True)
    s.text(x + 232, y - 42, t['lower'], INK, bold=True)
    for i, row in enumerate(M):
        yy = y + i * 50 + (gap if i > 1 else 0)
        s.text(x - 18, yy + 30, t['goods'][i], at='end')
        for j, v in enumerate(row):
            s.cell(x + j * 72 + (gap if j > 1 else 0), yy, 68, 46, num(v), *which(i, j))
    s.line(x + 142 + gap / 2, y - 4, x + 142 + gap / 2, y + 222, INK, 2, dash='8 5')
    s.line(x - 4, y + 98 + gap / 2, x + 310, y + 98 + gap / 2, INK, 2, dash='8 5')
    for word, xx, yy, c in (('A', 0, 0, BLUE), ('B', 1, 0, ORANGE), ('0', 0, 1, '#666'), ('D', 1, 1, GREEN)):
        xx, yy = x + 70 + xx * (144 + gap), y + 48 + yy * (100 + gap)
        s.dot(xx, yy, c, 17)
        s.dot(xx, yy, '#fff', 15)
        s.text(xx, yy + 7, word, c, size=20, bold=True)
    return s


def parts(t, num):
    s = Sheet(700, 230)
    x, order = 60, [v[0] for v in X + Y]
    for j in range(4):
        xx = x + j * 74 + (40 if j > 1 else 0)
        s.cell(xx, 30, 62, 44, num(M[0][j]), *which(0, j))
        s.text(xx + 31, 96, '×', size=18)
        s.cell(xx, 108, 62, 44, num(order[j]), SAND, 1)
    s.line(x + 161, 16, x + 161, 166, INK, 2, dash='8 5')
    for k, (word, c, v) in enumerate((('Ax', BLUE, product(A, X)[0][0]), ('By', ORANGE, product(B, Y)[0][0]))):
        xx = x + 68 + k * 188
        s.line(xx - 66, 166, xx + 66, 166, c, 3)
        s.text(xx, 200, f'{word}: {num(v)}', c, size=20, bold=True)
    s.text(x + 162, 200, '+', size=20, bold=True)
    s.arrow(432, 104, 500, 104, INK, 2.5)
    s.text(560, 100, t['goods'][0], bold=True)
    s.text(560, 134, num(UPPER[0][0]), size=30, bold=True)
    return s


def match(t, num):
    s = Sheet(700, 290)
    for x, cut, word, colour in ((40, 1, t['no'], ORANGE), (390, 2, t['yes'], GREEN)):
        for i in range(4):
            for j in range(4):
                s.cell(x + j * 40 + (12 if j > 1 else 0), 60 + i * 40, 36, 36, '', *which(i, j))
        for i in range(4):
            s.cell(x + 210, 60 + i * 40 + (12 if i >= cut else 0), 36, 36, num((X + Y)[i][0]), SAND, 1)
        s.line(x + 84, 48, x + 84, 232, INK, 2, dash='8 5')
        yy = 60 + cut * 40 + 4
        s.line(x + 200, yy, x + 256, yy, INK, 2, dash='8 5')
        s.text(x + 86, 34, t['machine'], bold=True)
        s.text(x + 228, 34, t['paper'], bold=True)
        s.text(x + 128, 268, f'{num(2)} + {num(2)},  {num(cut)} + {num(4 - cut)}: {word}', colour, size=17, bold=True)
    s.line(350, 24, 350, 270, PALE, 2)
    return s


def influence(t, num):
    s = Sheet(700, 266)
    for y, left, right, c in ((30, t['upper'], t['store'][0], BLUE), (160, t['lower'], t['store'][1], GREEN)):
        s.rect(24, y, 190, 62, c, c, 1.5, r=8, opacity=.18)
        s.text(119, y + 26, t['parcels'], size=15)
        s.text(119, y + 48, left, bold=True)
        s.rect(486, y, 190, 62, SAND, INK, 1.5, r=8)
        s.text(581, y + 38, right, bold=True)
    s.arrow(222, 61, 476, 61, BLUE, 4)
    s.arrow(222, 191, 476, 191, GREEN, 4)
    s.arrow(222, 168, 476, 86, ORANGE, 4)
    s.text(330, 50, 'A', BLUE, size=20, bold=True)
    s.text(330, 216, 'D', GREEN, size=20, bold=True)
    s.line(222, 86, 476, 168, '#888', 2, dash='7 6')
    s.text(262, 142, 'B', ORANGE, size=20, bold=True)
    s.text(456, 150, '0', '#666', size=20, bold=True)
    s.text(349, 252, t['none'], '#666', size=15)
    return s


def way_back(t, num):
    s = Sheet(700, 270)

    def slip(x, y, v, word, c):
        s.rect(x, y, 158, 62, c, c, 1.5, r=6, opacity=.18)
        s.text(x + 79, y + 25, word, size=15, bold=True)
        s.text(x + 79, y + 50, ', '.join(num(a[0]) for a in v), size=19)

    used = product(B, Y)
    slip(20, 190, LOWER, t['back'][0], GREEN)
    slip(271, 190, Y, t['lower'], GREEN)
    slip(20, 30, UPPER, t['back'][1], BLUE)
    slip(271, 30, plus(UPPER, used, -1), t['rest'], BLUE)
    slip(522, 30, X, t['upper'], BLUE)
    s.arrow(186, 221, 263, 221, GREEN, 3)
    s.text(224, 209, 'D⁻¹', GREEN, bold=True)
    s.arrow(350, 184, 350, 98, ORANGE, 3)
    s.text(362, 136, f'{t["take"]} By = ({", ".join(num(a[0]) for a in used)})', ORANGE, at='start', bold=True)
    s.arrow(186, 61, 263, 61, BLUE, 3)
    s.arrow(437, 61, 514, 61, BLUE, 3)
    s.text(475, 49, 'A⁻¹', BLUE, bold=True)
    for n, (x, y) in enumerate(((225, 246), (330, 146), (475, 88)), 1):
        s.text(x, y, f'{num(n)}.', '#666', size=15, bold=True)
    return s


def tiles(t, num):
    s, c = Sheet(700, 270), 18
    for x0, word, trips, by_tiles in ((24, t['rows'], BY_ROWS, False), (374, t['tiles'], BY_TILES, True)):
        for k, name in enumerate((t['first'], t['second'])):
            x = x0 + k * 160
            for i in range(8):
                for j in range(8):
                    on = (i < TILE and j < TILE) if by_tiles else (i == 0 or k == 1)
                    s.rect(x + j * c, 60 + i * c, c - 2, c - 2, (BLUE, ORANGE)[k] if on else PALE, r=2, opacity=.55 if on else .8)
            if by_tiles or k:
                s.line(x + 4 * c - 1, 56, x + 4 * c - 1, 60 + 8 * c + 2, INK, 1.5)
                s.line(x - 4, 60 + 4 * c - 1, x + 8 * c + 2, 60 + 4 * c - 1, INK, 1.5)
            s.text(x + 4 * c, 48, name, size=14)
        s.text(x0 + 152, 22, word, bold=True, size=17)
        s.text(x0 + 304, 234, f'{t["second"]}: {num(trips)} {t["trips"]}', ORANGE, at='end', bold=True, size=17)
    s.line(350, 14, 350, 240, PALE, 2)
    s.rect(24, 246, 16, 16, BLUE, r=2, opacity=.55)
    s.rect(44, 246, 16, 16, ORANGE, r=2, opacity=.55)
    s.text(68, 260, t['need'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert D and GREY
    pictures = [cuts, parts, match, influence, way_back, tiles, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
