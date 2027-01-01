"""The pictures of A2 7.5, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BUILT, DOUBLE, EIGHT, EIGHT_KNOCK, EIGHT_M, LINE, beats, blocks, companion, rank

BRASS = '#d9b36c'
LABELS = ['x − 2', 'x² − 4x + 4']
TEXT = {
    'en': dict(
        drawer='14', napkin='napkin', dials='dials', one='dial 1', two='dials 2 and 3', size=['size 1', 'size 2'], beat='1 beat', then='next beat of the right box: −4 v and 4 copies of itself', twice='2 w',
        good='good', bad='bad', room='room of v', shared='shared line of (1, 0, 0)', block=['block x', 'block m'], beats='beats after the knock', reach='dimensions', dots='dials 3, 5, 7', eight='all 8 dials',
        road=[('Only the label', 'x − 2,  x² − 4x + 4'), ('Two blocks', 'sizes 1 and 2: three dials'), ('Two knocks', '(0, 0, 1) and (0, 1, 0)'), ('Rooms share only 0', 'orders 1, x − 2, (x − 2)²'), ('Same list', 'A and R: one machine'), ('Number Eight', 'x, m: 1 + 7 dials')],
        titles=['An open drawer with a paper napkin and no plate, and on its front the label x − 2, x² − 4x + 4',
                'An arrow from x − 2 to the block 2 and an arrow from x² − 4x + 4 to the block 0, −4, 1, 4, both in one plate',
                'On the left w becomes 2 w, on the right v goes on to the next dial and comes back as −4 and 4 copies',
                'Left a plane and an arrow that leaves it, right two planes that cross in the line of (1, 0, 0), with the knock (0, 1, 1) in the second one',
                'A plate with eight rows and columns: a block of size 1, and a block of size 7 with the last column 0, 0, 0, −1, −1, −2, −1',
                'Bars for 0 to 7 beats with the heights 1, 2, 3, 4, 5, 6, 7, 7, below a line at 8',
                'The steps of the tale: only the label, two blocks, two knocks, rooms that share only 0, same list, Number Eight']),
    'vi': dict(
        drawer='14', napkin='khăn giấy', dials='mặt số', one='mặt số 1', two='mặt số 2 và 3', size=['cỡ 1', 'cỡ 2'], beat='1 nhịp', then='nhịp tiếp của ô bên phải: −4 v và 4 bản của chính ô ấy', twice='2 w',
        good='khéo', bad='vụng', room='căn phòng của v', shared='đường thẳng chung của (1, 0, 0)', block=['khối x', 'khối m'], beats='số nhịp sau cú gõ', reach='số chiều', dots='mặt số 3, 5, 7', eight='cả 8 mặt số',
        road=[('Chỉ còn tấm nhãn', 'x − 2,  x² − 4x + 4'), ('Hai khối', 'cỡ 1 và 2: ba mặt số'), ('Hai cú gõ', '(0, 0, 1) và (0, 1, 0)'), ('Phòng chỉ chung 0', 'đơn 1, x − 2, (x − 2)²'), ('Chung danh sách', 'A và R là một máy'), ('Số Tám', 'x, m: 1 + 7 mặt số')],
        titles=['Một ngăn kéo đang mở, bên trong chỉ có khăn giấy, mặt trước dán nhãn x − 2, x² − 4x + 4',
                'Mũi tên từ x − 2 tới khối 2 và mũi tên từ x² − 4x + 4 tới khối 0, −4, 1, 4, cả hai nằm trong một tấm biển',
                'Bên trái w thành 2 w, bên phải v sang mặt số sau rồi trở lại thành −4 bản và 4 bản',
                'Bên trái là một mặt phẳng và một mũi tên rời khỏi nó, bên phải là hai mặt phẳng cắt nhau theo đường thẳng của (1, 0, 0), cú gõ (0, 1, 1) nằm trong mặt thứ hai',
                'Tấm biển tám hàng tám cột: một khối cỡ 1 và một khối cỡ 7 có cột cuối 0, 0, 0, −1, −1, −2, −1',
                'Các cột ứng với 0 đến 7 nhịp cao 1, 2, 3, 4, 5, 6, 7, 7, nằm dưới vạch 8',
                'Các bước của truyện: chỉ còn tấm nhãn, hai khối, hai cú gõ, các phòng chỉ chung 0, chung danh sách, Số Tám']),
}


def drawer(t, num):
    s = Sheet(700, 300)
    for y in (14, 210):
        s.rect(110, y, 480, 72, SAND, INK, 2, r=5)
        s.ring(350, y + 36, 14, 8, INK, 2.5, None)
    s.poly([(130, 96), (570, 96), (620, 140), (80, 140)], '#6b5a45', INK, 2)
    s.poly([(290, 104), (400, 102), (416, 132), (276, 134)], '#ffffff', GREY, 2)
    s.poly([(300, 108), (392, 106), (403, 127), (290, 129)], 'none', GREY, 1.2)
    s.rect(80, 140, 540, 62, BRASS, INK, 2.5, r=5, opacity=.55)
    s.rect(210, 150, 300, 42, '#ffffff', INK, 1.5, r=4)
    s.text(360, 178, '   ,   '.join(LABELS), size=20, bold=True)
    s.text(145, 179, t['drawer'], size=22, bold=True)
    return s


def build(t, num):
    s = Sheet(700, 270)
    for y, words, colour, size in ((40, LABELS[0], BLUE, t['size'][0]), (140, LABELS[1], ORANGE, t['size'][1])):
        s.rect(40, y, 190, 56, colour, INK, 1.5, r=7, opacity=.3)
        s.text(135, y + 35, words, size=20, bold=True)
        s.text(135, y + 78, size, colour, size=16)
    s.arrow(240, 68, 408, 68, BLUE, 3)
    s.arrow(240, 168, 408, 168, ORANGE, 3)
    s.matrix(420, 40, [[num(a) for a in r] for r in BUILT], w=64, h=58, fill=lambda i, j: (BLUE, .3) if i == j == 0 else (ORANGE, .35) if i and j else ('none', 1))
    return s


def knocks(t, num):
    s = Sheet(700, 270)
    s.rect(60, 70, 96, 60, BLUE, INK, 1.5, r=9, opacity=.3)
    s.text(108, 107, 'w', size=22, bold=True)
    s.path('M150 132C176 208 40 208 66 140', stroke=BLUE, width=3)
    s.poly([(68, 131), (57, 144), (74, 147)], fill=BLUE)
    s.text(108, 216, f"{t['beat']}: {t['twice']}", BLUE, size=17, bold=True)
    s.text(108, 50, t['one'], GREY, size=16)
    s.line(230, 30, 230, 240, GREY, 1)
    a, b = beats(((0, -4), (1, 4)), (1, 0), 2)[1:]
    for x, w, words in ((290, 100, 'v'), (500, 150, f"v, {t['beat']}")):
        s.rect(x, 70, w, 60, ORANGE, INK, 1.5, r=9, opacity=.35)
        s.text(x + w / 2, 107, words, size=20, bold=True)
    s.arrow(396, 100, 492, 100, ORANGE, 3)
    s.text(444, 90, num(a[1]), ORANGE, size=17, bold=True)
    s.text(470, 50, t['two'], GREY, size=16)
    s.path('M560 132C540 200 370 200 346 142', stroke=ORANGE, width=3)
    s.poly([(342, 132), (337, 147), (353, 144)], fill=ORANGE)
    s.text(450, 206, num(b[0]), ORANGE, size=17, bold=True)
    s.path('M620 132C664 200 566 206 594 142', stroke=ORANGE, width=3)
    s.poly([(599, 132), (586, 144), (602, 148)], fill=ORANGE)
    s.text(616, 206, num(b[1]), ORANGE, size=17, bold=True)
    s.text(465, 244, t['then'], ORANGE, size=15, bold=True)
    return s


def planes(t, num):
    s = Sheet(700, 310)
    for x in (0, 350):
        s.poly([(x + 30, 215), (x + 230, 215), (x + 310, 145), (x + 110, 145)], BLUE, BLUE, 1.5, .28)
    s.arrow(150, 185, 150, 60, ORANGE, 4)
    s.text(166, 76, 'w = (0, 0, 1)', ORANGE, at='start', size=17, bold=True)
    s.arrow(150, 185, 210, 160, BLUE, 3)
    s.text(170, 204, 'v = (0, 1, 0)', BLUE, at='start', size=15, bold=True)
    s.dot(150, 185, INK, 4)
    # the second plane stands on the line from (418, 180) to (622, 180)
    s.poly([(418, 180), (622, 180), (640, 62), (436, 62)], ORANGE, ORANGE, 1.5, .35)
    s.line(418, 180, 622, 180, INK, 4)
    s.poly([(418, 180), (622, 180), (614, 236), (410, 236)], ORANGE, ORANGE, 1.5, .18)
    for x, words in ((170, t['good']), (525, t['bad'])):
        s.text(x, 36, words, size=18, bold=True)
    s.text(130, 242, t['room'], BLUE, size=16)
    s.arrow(520, 180, 532, 92, ORANGE, 4)
    s.text(546, 108, '(0, 1, 1)', INK, at='start', size=16, bold=True)
    s.dot(520, 180, INK, 4)
    s.line(440, 184, 440, 252, INK, 1.3)
    s.text(530, 270, t['shared'], size=16, bold=True)
    return s


def eight(t, num):
    s = Sheet(700, 400)
    m = blocks(companion((0, 1)), companion(EIGHT_M))
    inside = lambda i, j: (i == j == 0) or (i and j)
    s.matrix(200, 30, [[num(a) if inside(i, j) else '' for j, a in enumerate(r)] for i, r in enumerate(m)], w=46, h=38,
             fill=lambda i, j: (BLUE, .35) if i == j == 0 else ('none', 1) if not (i and j) else (ORANGE, .5) if j == 7 else (ORANGE, .16))
    s.text(186, 55, t['block'][0], BLUE, at='end', size=17, bold=True)
    s.text(186, 205, t['block'][1], ORANGE, at='end', size=17, bold=True)
    return s


def reach(t, num):
    s = Sheet(700, 320)
    run = beats(EIGHT, EIGHT_KNOCK, 7)
    top = lambda n: 262 - 27 * n
    for n in (0, 2, 4, 6, 8):
        s.line(110, top(n), 640, top(n), INK if n in (0, 8) else GREY, 1.6 if n in (0, 8) else .6, None if n != 8 else '7 5')
        s.text(100, top(n) + 5, num(n), size=16)
    for k in range(8):
        n = rank(run[:k + 1])
        s.rect(130 + 63 * k, top(n), 44, 27 * n, ORANGE if k < 7 else GREY, INK, 1.2, r=3, opacity=.45)
        s.text(152 + 63 * k, top(n) + 21, num(n), size=17, bold=True)
        s.text(152 + 63 * k, 283, num(k), size=16)
    s.text(375, 308, t['beats'], size=16)
    s.text(110, 26, f"{t['reach']} ({t['dots']})", at='start', size=16, bold=True)
    s.text(640, 38, t['eight'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


assert BUILT == blocks(companion(LINE), companion(DOUBLE))
PICTURES = [drawer, build, knocks, planes, eight, reach, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
