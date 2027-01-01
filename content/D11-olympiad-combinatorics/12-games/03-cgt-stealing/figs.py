"""The seven pictures of D11 12.3, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import AFTER, ANSWER, BAD, BAR, OPEN, bite, pieces

CHOC, LIGHT, BITTER = '#8a5a3c', '#c99b74', '#3f4a2c'
TEXT = {
    'en': dict(
        row='row {}', column='column {}', bitter='bitter', square='3 rows, 3 columns', wide='3 rows, 4 columns', equal='two arms of 2', unequal='arms of 3 and 2', next='the next bite',
        small='the small bite', strong='the strong bite', once='the strong bite at once', same='the same rest', take='take 1', gone='no such move: take 2', one='first move', two='answer',
        road=[('Equal arms', 'only on square bars'), ('The smallest bite', 'it wins, or it loses'), ('A borrowed answer', 'the first person can win'), ('Which bite?', 'the proof is silent'), ('All 34 shapes', 'row 2, column 3'), ('The sign', 'one move inside all others')],
        titles=['A bar with three rows and four columns, the bitter piece at the lower left, and the two pieces that the choice of row 2, column 4 eats',
                'After the bite at row 2, column 2 the square bar has two arms of two pieces, and the bar with four columns has arms of three and two',
                'Two ways from the whole bar to the same rest: the corner first and then a larger bite, or the larger bite at once',
                'The seven bad shapes of the bar, from the bitter piece alone to the rows 4, 2 and 2',
                'The rest of the bar with rows of 4, 2 and 2, and on each good piece the row and the column of the answer',
                'Two pebbles: one may take one and then one, but the arrow that takes both at once is crossed out',
                'The steps of the tale: equal arms, the smallest bite, a borrowed answer, which bite, all 34 shapes, the sign']),
    'vi': dict(
        row='dòng {}', column='cột {}', bitter='đắng', square='3 dòng, 3 cột', wide='3 dòng, 4 cột', equal='hai cánh tay 2 miếng', unequal='cánh tay 3 và 2 miếng', next='miếng cắn tiếp theo',
        small='miếng cắn nhỏ', strong='miếng cắn mạnh', once='cắn miếng mạnh ngay từ đầu', same='còn lại như nhau', take='lấy 1', gone='luật không cho lấy 2', one='nước đầu', two='đáp lại',
        road=[('Hai tay bằng nhau', 'chỉ có ở thanh vuông'), ('Miếng nhỏ nhất', 'hoặc thắng, hoặc thua'), ('Nước đi mượn', 'người đi trước có thể thắng'), ('Miếng nào?', 'chứng minh không nói'), ('Cả 34 hình', 'dòng 2, cột 3'), ('Dấu hiệu', 'nước nằm trong mọi nước')],
        titles=['Thanh kẹo ba dòng bốn cột, miếng đắng ở góc dưới bên trái, và hai miếng bị ăn khi chọn dòng 2, cột 4',
                'Sau miếng cắn ở dòng 2, cột 2, thanh vuông còn hai cánh tay hai miếng, thanh bốn cột còn cánh tay ba miếng và hai miếng',
                'Hai lối từ thanh kẹo nguyên tới cùng một phần còn lại: cắn góc trước rồi cắn miếng lớn, hoặc cắn ngay miếng lớn',
                'Bảy thế thua của thanh kẹo, từ hình chỉ còn miếng đắng tới hình có các dòng 4, 2 và 2',
                'Phần còn lại với các dòng 4, 2 và 2, trên mỗi miếng ngon ghi dòng và cột của câu đáp lại',
                'Hai viên sỏi: được lấy một rồi lại một, còn mũi tên lấy cả hai cùng lúc bị gạch chéo',
                'Các bước của truyện: hai tay bằng nhau, miếng nhỏ nhất, nước đi mượn, miếng nào, cả 34 hình, dấu hiệu']),
}


def bar(s, x, y, rest, u=44, was=None, words=None, marked=(), bitter=None):
    """The bar with its lower left corner at (x, y). was draws the pieces that are gone as empty squares."""
    for r, n in enumerate(was or rest):
        for c in range(n):
            px, py = x + c * u, y - (r + 1) * u
            if c >= rest[r]:
                s.rect(px + 1.5, py + 1.5, u - 3, u - 3, '#ffffff', '#c9c4ba', 1.2, r=4)
                continue
            p = (r + 1, c + 1)
            fill = BITTER if p == (1, 1) else ORANGE if p in marked else CHOC
            s.rect(px + 1.5, py + 1.5, u - 3, u - 3, fill, INK, 1.4, r=4)
            if p != (1, 1) and p not in marked:
                s.line(px + 6, py + 6, px + u - 7, py + 6, LIGHT, 2)
            if p == (1, 1) and bitter:
                s.text(px + u / 2, py + u / 2 + 5, bitter, '#ffffff', size=14, bold=True)
            if words and p in words:
                s.text(px + u / 2, py + u / 2 + 7, words[p], '#ffffff', size=18, bold=True)


def rules(t, num):
    s = Sheet(700, 262)
    u, x, y = 62, 226, 210
    bar(s, x, y, BAR, u, marked=[(2, 4), (3, 4)], bitter=t['bitter'])
    for r in range(3):
        s.text(x - 14, y - r * u - u / 2 + 5, t['row'].format(r + 1), at='end', size=15)
    for c in range(4):
        s.text(x + c * u + u / 2, y + 24, t['column'].format(c + 1), size=14)
    s.arrow(x + 4 * u + 86, y - 1.5 * u, x + 4 * u + 8, y - 1.5 * u, ORANGE, 3)
    s.text(x + 4 * u + 94, y - 1.5 * u + 6, '2, 4', at='start', size=18, bold=True)
    return s


def arms(t, num):
    s = Sheet(700, 226)
    u = 48
    bar(s, 46, 166, bite((3, 3, 3), 2, 2), u, was=(3, 3, 3))
    s.text(118, 192, t['square'], size=15)
    s.text(118, 214, t['equal'], size=16, bold=True)
    bar(s, 296, 166, bite(BAR, 2, 2), u, was=BAR, marked=[(1, 4)])
    s.text(392, 192, t['wide'], size=15)
    s.text(392, 214, t['unequal'], size=16, bold=True)
    s.arrow(540, 142, 496, 142, ORANGE, 2.8)
    s.text(546, 147, t['next'], at='start', size=15, bold=True)
    return s


def two_ways(t, num):
    s = Sheet(700, 372)
    u = 32
    strong = (2, 2)
    first, rest = bite(BAR, 3, 4), bite(BAR, *strong)
    assert bite(first, *strong) == rest
    bar(s, 20, 228, BAR, u)
    bar(s, 286, 128, first, u, was=BAR)
    bar(s, 552, 228, rest, u, was=BAR)
    s.arrow(160, 150, 274, 92, BLUE, 2.6)
    s.text(196, 88, t['small'], size=15, bold=True)
    s.text(196, 108, '3, 4', size=15)
    s.arrow(426, 92, 540, 150, ORANGE, 2.6)
    s.text(510, 88, t['strong'], size=15, bold=True)
    s.text(510, 108, '2, 2', size=15)
    s.path('M84 240C110 340 560 340 612 246', 'none', ORANGE, 2.6)
    s.poly([(615, 236), (605, 248), (619, 250)], fill=ORANGE)
    s.text(350, 338, t['once'], size=15, bold=True)
    s.text(350, 358, '2, 2', size=15)
    s.text(616, 118, t['same'], BLUE, size=15, bold=True)
    return s


def shapes(t, num):
    s = Sheet(700, 128)
    u, x = 24, 16
    gap = (668 - u * sum(b[0] for b in BAD)) / 6
    for b in BAD:
        bar(s, x, 88, b, u)
        s.text(x + b[0] * u / 2, 112, ', '.join(str(n) for n in b if n), size=15, bold=True)
        x += b[0] * u + gap
    return s


def answers(t, num):
    s = Sheet(700, 252)
    u, x, y = 66, 218, 206
    words = {p: f'{a[0][0]}, {a[0][1]}' for p, a in ANSWER.items()}
    bar(s, x, y, AFTER, u, was=BAR, words=words, bitter=t['bitter'])
    for r in range(3):
        s.text(x - 14, y - r * u - u / 2 + 5, t['row'].format(r + 1), at='end', size=15)
    for c in range(4):
        s.text(x + c * u + u / 2, y + 24, t['column'].format(c + 1), size=14)
    assert len(words) == len(pieces(AFTER)) - 1 and OPEN == (2, 3)
    return s


def two_pebbles(t, num):
    s = Sheet(700, 216)

    def stones(x, n):
        s.rect(x - 46, 66, 92, 56, '#ffffff', GREY, r=8)
        for i in range(n):
            s.add(f'<ellipse cx="{x + (i - (n - 1) / 2) * 32:.1f}" cy="94" rx="13" ry="10" fill="#9aa3a8" stroke="{INK}" stroke-width="1.4"/>')
    for x, n in ((90, 2), (350, 1), (610, 0)):
        stones(x, n)
    s.arrow(146, 94, 294, 94, BLUE, 2.6)
    s.arrow(406, 94, 554, 94, ORANGE, 2.6)
    for x, who in ((220, t['one']), (480, t['two'])):
        s.text(x, 60, who, size=15)
        s.text(x, 80, t['take'], size=15, bold=True)
    s.path('M90 130C130 200 570 200 606 136', 'none', GREY, 2.2, extra='stroke-dasharray="7 6"')
    s.poly([(609, 126), (599, 138), (613, 140)], fill=GREY)
    for d in (-1, 1):
        s.line(338, 181 - 11 * d, 362, 181 + 11 * d, ORANGE, 4)
    s.text(350, 158, t['gone'], size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [rules, arms, two_ways, shapes, answers, two_pebbles, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
