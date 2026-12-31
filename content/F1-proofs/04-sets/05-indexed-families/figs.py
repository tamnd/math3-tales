"""The eight pictures of F1 4.5: the shelf with boxes (0, 1/n), three evenings, a bead, a nail and a cloth."""
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit import person  # noqa: E402
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both  # noqa: E402
from sums import EVENINGS, GUESTS, inside  # noqa: E402
from things import CARD, EDGE, RED, block, piece, signs  # noqa: E402

TEXT = {
    'en': dict(
        wall='the wall', metre='1 metre', half='½', box='box', guests=['baker', 'postman', 'tuner', 'aunt', 'gardener', 'sweep'], days=['Sunday', 'Monday', 'Tuesday'], card='a card: 6', cake='a cake: 0',
        cm='1 cm', out='out', each='Each box has a bead', one='One bead in each box?', nail='the nail', only='in all boxes: only 0', step='step', union='all steps: (0, 1]', bar='(0, 1/{})', nbar='[0, 1/{}]', cbar='(1/{}, 1]',
        road=[('"There is", "for all"', 'Chapter 2'), ('A box for each index', '1, 2, 3, ... or a day'), ('Union', 'in at least one'), ('Intersection', 'in each one'), ('No last box', '⋂ (0, 1/n) = ∅'), ('With the wall', '⋂ [0, 1/n] = {0}'), ('The cloth', '⋃ (1/n, 1] = (0, 1]')],
        titles=['Boxes one inside the other, all beginning at a wall. Alice looks at the shelf with a magnifying glass',
                'A table of three evenings and six guests with dots. No guest has a dot on each evening',
                'Seven bars from the wall, of length one, a half, a third and so on. A dashed line at 0.3 meets the first three',
                'The ends of boxes 98 to 101 near one centimetre, and a bead at one centimetre',
                'On the left five boxes with five beads, on the right five boxes and one bead that misses the short ones',
                'Five bars that take in the wall. A nail at 0 lies in all of them',
                'Five bars that end at one and come nearer and nearer to the wall, and their union',
                'Two words at the bottom, then family, union and intersection, and three results on top']),
    'vi': dict(
        wall='bức tường', metre='1 mét', half='½', box='hộp', guests=['thợ bánh', 'đưa thư', 'lên dây đàn', 'bà dì', 'làm vườn', 'thông ống khói'], days=['Chủ nhật', 'Thứ Hai', 'Thứ Ba'], card='được thiệp: 6', cake='được bánh: 0',
        cm='1 cm', out='nằm ngoài', each='Mỗi hộp có một hạt', one='Một hạt trong mọi hộp?', nail='chiếc đinh', only='trong mọi hộp: chỉ có 0', step='bước', union='gộp mọi bước: (0; 1]', bar='(0; 1/{})', nbar='[0; 1/{}]', cbar='(1/{}; 1]',
        road=[('"Tồn tại", "với mọi"', 'Chương 2'), ('Mỗi chỉ số một hộp', '1, 2, 3, ... hay một ngày'), ('Hợp', 'thuộc ít nhất một'), ('Giao', 'thuộc mọi'), ('Không có hộp cuối', '⋂ (0; 1/n) = ∅'), ('Tính cả bức tường', '⋂ [0; 1/n] = {0}'), ('Tấm vải', '⋃ (1/n; 1] = (0; 1]')],
        titles=['Những chiếc hộp lồng nhau, chiếc nào cũng bắt đầu từ bức tường. Alice cầm kính lúp nhìn cái kệ',
                'Bảng ba buổi tối và sáu người khách, đánh dấu bằng chấm. Không người khách nào có chấm ở cả ba buổi',
                'Bảy thanh bắt đầu từ bức tường, dài một, một nửa, một phần ba và cứ thế. Đường nét đứt ở 0,3 gặp ba thanh đầu',
                'Đầu mút của các hộp 98 đến 101 quanh chỗ một xăng-ti-mét, và hạt cườm ở đúng một xăng-ti-mét',
                'Bên trái năm hộp với năm hạt cườm, bên phải năm hộp và một hạt cườm nằm ngoài các hộp ngắn',
                'Năm thanh tính cả bức tường. Chiếc đinh ở 0 nằm trong tất cả',
                'Năm thanh kết thúc ở một, mỗi lúc một gần bức tường hơn, và hợp của chúng',
                'Hai chữ ở dưới cùng, rồi họ tập hợp, hợp và giao, trên cùng là ba kết quả']),
}


def wall(s, x, y, h):
    s.rect(x - 18, y, 18, h, '#b9a58a', EDGE, 1.5)
    for i in range(int(h // 16)):
        s.line(x - 18, y + 16 * (i + 1), x, y + 16 * (i + 1), EDGE, 1)


def bead(s, x, y, r=7, colour=RED):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}" stroke="{INK}" stroke-width="1.5"/><circle cx="{x - r / 3:.1f}" cy="{y - r / 3:.1f}" r="{r / 3.5:.1f}" fill="#fff"/>')


def draw(lang, t, num):
    s = Sheet(700, 360)
    x0, w = 44, 600
    wall(s, x0, 20, 336)
    s.rect(x0, 222, 640, 14, '#b98a4e', EDGE, 1.5)
    for n in range(1, 9):
        high = 170 - 17 * (n - 1)
        s.rect(x0, 222 - high, w / n, high, CARD, EDGE, 2, opacity=.5)
    for n in range(1, 5):
        s.text(x0 + w / n - 12, 222 - 170 + 17 * (n - 1) + 24, str(n), size=16, bold=True, at='end')
    s.text(x0 + w / 2, 262, t['half'], size=16)
    s.text(x0 + w, 262, t['metre'], size=15)
    s.line(20, 354, 684, 354, GREY, 1.5)
    s.add(person('alice', 112, 354, 1.05, -1, arm=150))
    s.line(75, 262, 63, 244, INK, 5)
    s.add(f'<circle cx="54" cy="230" r="15" fill="#eef6fb" fill-opacity=".8" stroke="{INK}" stroke-width="4"/>')
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 260)
    for j, name in enumerate(t['guests']):
        s.text(190 + 89 * j, 36, name, size=13 if lang == 'vi' else 15, bold=True)
        s.line(145 + 89 * j, 50, 145 + 89 * j, 196, PALE, 1.5)
    for i, (day, who) in enumerate(zip(t['days'], EVENINGS.values(), strict=True)):
        y = 74 + 48 * i
        s.line(20, y - 24, 690, y - 24, GREY, 1.5)
        s.text(136, y + 6, day, at='end', bold=True)
        for j, guest in enumerate(GUESTS):
            if guest in who:
                s.dot(190 + 89 * j, y, BLUE, 11)
    s.line(20, 194, 690, 194, GREY, 1.5)
    s.text(270, 230, t['card'], BLUE, bold=True, size=18)
    s.text(560, 230, t['cake'], ORANGE, bold=True, size=18)
    s.save('02', lang, t['titles'][1])

    def scale(x0, w):
        return lambda v: x0 + w * float(v)

    s = Sheet(700, 370)
    place = scale(140, 500)
    wall(s, 140, 14, 300)
    s.line(place(F(3, 10)), 18, place(F(3, 10)), 314, ORANGE, 2, '6 5')
    for n in range(1, 8):
        y = 40 + 40 * (n - 1)
        hit = inside(F(3, 10), n)
        s.text(110, y + 6, t['bar'].format(n), at='end', bold=True)
        piece(s, place, y, 0, F(1, n), False, False, BLUE if hit else GREY)
        if hit:
            bead(s, place(F(3, 10)), y, 8)
    bead(s, place(F(3, 10)), 160, 8, '#fff')
    s.arrow(130, 326, 672, 326, GREY, 1.5, head=8)
    for v, words in ((0, '0'), (F(3, 10), num(.3)), (F(1, 2), num(.5)), (1, '1 m')):
        s.line(place(v), 321, place(v), 331, GREY, 1.5)
        s.text(place(v), 350, words, size=15)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 250)
    def near(v):  # centimetres from 0.96 to 1.03
        return 130 + (float(v) - .97) * 9000
    wall(s, 130, 14, 186)
    s.line(near(1), 16, near(1), 204, ORANGE, 2, '6 5')
    for i, n in enumerate((98, 99, 100, 101)):
        y = 40 + 44 * i
        s.text(96, y + 6, f'{t["box"]} {n}', at='end', bold=True)
        s.line(130, y, near(F(100, n)), y, BLUE if n < 100 else GREY, 8)
        s.poly([(186, y + 10), (194, y - 10), (206, y - 10), (198, y + 10)], '#fff', '#fff', 1)
        s.line(186, y + 10, 194, y - 10, INK, 2)
        s.line(198, y + 10, 206, y - 10, INK, 2)
        s.add(f'<circle cx="{near(F(100, n)):.1f}" cy="{y}" r="8" fill="#fff" stroke="{BLUE if n < 100 else GREY}" stroke-width="3"/>')
        if n < 100:
            bead(s, near(1), y, 8)
        else:
            s.text(near(1) + 24, y + 6, t['out'], ORANGE, at='start', bold=True)
    s.text(near(1), 234, t['cm'], bold=True)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 270)
    s.line(350, 16, 350, 254, GREY, 1, '4 5')
    for side in range(2):
        place = scale(48 + 350 * side, 270)
        wall(s, place(0), 50, 200)
        s.text(place(0) + 125, 32, t['one' if side else 'each'], bold=True, size=18)
        for n in range(1, 6):
            y = 58 + 38 * (n - 1)
            s.rect(place(0), y, 270 / n, 28, CARD, EDGE, 2, opacity=.6)
            if side == 0:
                bead(s, place(F(1, 2 * n)), y + 14, 7)
        if side:
            for n in range(1, 6):
                bead(s, place(F(3, 10)), 72 + 38 * (n - 1), 7, RED if inside(F(3, 10), n) else '#fff')
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 300)
    place = scale(140, 500)
    wall(s, 140, 14, 256)
    for n in range(1, 6):
        y = 40 + 40 * (n - 1)
        s.text(110, y + 6, t['nbar'].format(n), at='end', bold=True)
        piece(s, place, y, 0, F(1, n), True, True)
        s.dot(140, y, ORANGE, 7)
    s.arrow(140, 246, 672, 246, GREY, 1.5, head=8)
    s.path('M120 246 L128 242 H142 V238 H147 V254 H142 V250 H128 Z', '#e8b030', INK, 1.4)
    for v, words in ((0, '0'), (F(1, 2), num(.5)), (1, '1 m')):
        s.line(place(v), 247 if v == 0 else 241, place(v), 251, GREY, 1.5)
        s.text(place(v) + (10 if v == 0 else 0), 274, words, size=15)
    s.text(112, 251, t['nail'], ORANGE, at='end', size=15, bold=True)
    s.text(460, 200, t['only'], ORANGE, bold=True, size=18)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 330)
    wall(s, 140, 14, 266)
    for n in range(2, 7):
        y = 38 + 38 * (n - 2)
        s.text(110, y + 6, t['cbar'].format(n), at='end', bold=True)
        piece(s, place, y, F(1, n), 1, False, True)
    piece(s, place, 252, 0, 1, False, True, ORANGE, 9)
    s.text(place(.5), 238, t['union'], ORANGE, bold=True)
    s.arrow(130, 288, 672, 288, GREY, 1.5, head=8)
    for v, words in ((0, '0'), (F(1, 2), num(.5)), (1, '1 m')):
        s.line(place(v), 283, place(v), 293, GREY, 1.5)
        s.text(place(v), 312, words, size=15)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 290)
    q = t['road']
    block(s, 80, 218, 230, *q[0], fill='#dbe8f5')
    block(s, 390, 218, 230, *q[1], fill='#dbe8f5')
    block(s, 80, 118, 230, *q[2])
    block(s, 390, 118, 230, *q[3])
    for a in (195, 505):
        for b in (195, 505):
            s.arrow(a + (b - a) * .1, 214, b - (b - a) * .1, 182, INK, 2)
    for i, x in enumerate((6, 238, 470)):
        block(s, x, 18, 224, *q[(6, 4, 5)[i]], fill='#fdf6e3' if i else SAND)
    s.arrow(180, 114, 130, 82, INK, 2)
    s.arrow(470, 114, 380, 82, INK, 2)
    s.arrow(530, 114, 570, 82, INK, 2)
    signs(s)
    s.save('08', lang, t['titles'][7])


if __name__ == '__main__':
    both(draw, TEXT)
