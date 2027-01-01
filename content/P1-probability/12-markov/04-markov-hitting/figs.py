"""The pictures of tale 12.4, drawn from the numbers in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import WAIT, solved

GREEN = '#398d76'
SPOT = [(260, 150), (260, 44), (430, 150), (260, 256), (90, 150)]
TEXT = {
    'en': dict(
        places=['garden', 'tea house', 'kite loft', 'orchard', 'ferry'], here='print this morning', wait='how many nights?', night='one night', home='in the garden: done', ring='on the ring: again k', start='k', nights='nights until the garden', mean='mean 3',
        fields=['gate', 'stairs', 'pond', 'boat', 'cake'],
        road=[('A wait', 'one night after the other'), ('The first step', 'then as before'), ('An equation', 'k = 1 + 2/3 · k'), ('A chance', 'to get to the cake'), ('The first step', 'one letter for each field'), ('Many solutions', 'the smallest is true')],
        titles=['The five places. The tiger is at the kite loft, and arrows with 1/3 lead to the garden, the tea house and the orchard', 'A fork after one night: with 1/3 the garden, with 2/3 the ring, where the same wait begins again',
                'Bars for the chance to wait 1, 2, 3 and more nights, falling by a third each time, with the mean at 3', 'The board of Oliver with the chances 1/3 at the gate, 2/3 on the stairs, 0 in the water and 1 at the cake',
                'Two rows of three boxes: from a wait to its equation, and from a chance to the smallest solution', 'Children around a paw print between benches that have leaves']),
    'vi': dict(
        places=['khu vườn', 'quán trà', 'gác diều', 'vườn quả', 'bến phà'], here='dấu chân sáng nay', wait='mấy đêm?', night='một đêm', home='ở khu vườn: xong', ring='trên vòng: lại k', start='k', nights='số đêm cho tới khu vườn', mean='trung bình 3',
        fields=['cổng', 'cầu thang', 'ao', 'thuyền', 'bánh'],
        road=[('Một cuộc chờ', 'hết đêm này đến đêm khác'), ('Bước đầu tiên', 'rồi lại y như trước'), ('Một phương trình', 'k = 1 + 2/3 · k'), ('Một xác suất', 'tới được cái bánh'), ('Bước đầu tiên', 'mỗi ô một chữ'), ('Nhiều nghiệm', 'lấy nghiệm nhỏ nhất')],
        titles=['Năm nơi. Con cọp ở gác diều, các mũi tên ghi 1/3 dẫn sang khu vườn, quán trà và vườn quả', 'Sau một đêm có hai ngả: 1/3 vào khu vườn, 2/3 ở trên vòng và lại phải đợi y như trước',
                'Các thanh cho xác suất phải đợi 1, 2, 3 đêm và hơn nữa, mỗi lần giảm một phần ba, trung bình ở 3', 'Bàn cờ của Oliver với xác suất 1/3 ở cổng, 2/3 trên cầu thang, 0 ở ô nước và 1 ở chỗ cái bánh',
                'Hai hàng, mỗi hàng ba ô: từ một cuộc chờ tới phương trình, và từ một xác suất tới nghiệm nhỏ nhất', 'Bọn trẻ đứng quanh một dấu chân, giữa những chiếc ghế băng đã mọc lá']),
}


def tag(s, x, y, words, home=False, w=104, h=38):
    s.rect(x - w / 2, y - h / 2, w, h, '#fbe3cd' if home else '#dfe9f5', INK, r=17)
    s.text(x, y + 5, words, bold=home)


def question(t, num):
    s = Sheet(700, 300)
    gx, gy = SPOT[0]
    s.arrow(374, 150, 316, 150, ORANGE, 3)
    s.arrow(398, 128, 312, 62, BLUE)
    s.arrow(398, 172, 312, 238, BLUE)
    s.text(345, 140, '1/3', size=15)
    s.text(372, 88, '1/3', at='start', size=15)
    s.text(372, 222, '1/3', at='start', size=15)
    for i, (x, y) in enumerate(SPOT):
        tag(s, x, y, t['places'][i], i == 0)
    s.add(kit.paw(510, 146, 2.1))
    s.text(534, 144, t['here'], at='start', size=15)
    s.text(534, 166, t['wait'], at='start', bold=True)
    return s


def fork(t, num):
    s = Sheet(700, 236)
    s.rect(24, 92, 96, 52, SAND, INK, r=9)
    s.text(72, 124, t['start'], bold=True, italic=True, size=20)
    s.arrow(124, 118, 236, 118, INK)
    s.text(180, 106, t['night'], size=15)
    s.dot(244, 118, INK, 6)
    s.arrow(250, 114, 420, 58, ORANGE)
    s.arrow(250, 122, 420, 178, BLUE)
    s.text(328, 72, '1/3', size=16)
    s.text(328, 172, '2/3', size=16)
    s.rect(426, 30, 220, 50, '#fbe3cd', INK, r=9)
    s.text(536, 61, t['home'], bold=True)
    s.rect(426, 154, 220, 50, '#dfe9f5', INK, r=9)
    s.text(536, 185, t['ring'], bold=True)
    s.path('M536 208C500 240 120 240 76 154', stroke=GREY, width=1.8, extra='stroke-dasharray="5 6"')
    s.poly([(73, 148), (70, 161), (82, 157)], GREY)
    return s


def waits(t, num):
    s = Sheet(700, 306)
    x0, step, base = 62, 50, 236
    for n, p in enumerate(WAIT, 1):
        x, h = x0 + step * (n - 1), float(p) * 570
        s.rect(x + 7, base - h, step - 14, h, BLUE, r=2)
        s.text(x + step / 2, base - h - 8, num(float(p), 2), size=14)
        s.text(x + step / 2, base + 22, n, size=15)
    s.line(x0 - 6, base, x0 + 12 * step + 6, base, GREY, 1.5)
    x = x0 + 2.5 * step
    s.line(x, 60, x, base - 112, ORANGE, 2, '5 5')
    s.text(x, 48, t['mean'], bold=True)
    s.text(x0 + 6 * step, 290, t['nights'], size=15)
    return s


AT = [(100, 218), (100, 76), (330, 218), (560, 218), (560, 76)]


def board(t, num):
    s = Sheet(700, 290)
    (gx, gy), (sx, sy), (px, py), (bx, by), (cx, cy) = AT
    s.arrow(gx - 14, gy - 32, sx - 14, sy + 34, INK, 2.2)
    s.arrow(sx + 14, sy + 34, gx + 14, gy - 32, INK, 2.2)
    s.arrow(gx + 62, gy, px - 62, py, INK, 2.2)
    s.arrow(sx + 62, sy, cx - 62, cy, INK, 2.2)
    s.arrow(px + 62, py - 9, bx - 62, by - 9, INK, 2.2)
    s.arrow(bx - 62, by + 9, px + 62, py + 9, INK, 2.2)
    s.path(f'M{bx + 60} {by - 11}c44 -26 44 48 6 24', stroke=INK, width=2.2)
    s.poly([(bx + 61, by + 9), (bx + 74, by + 9), (bx + 69, by + 19)], INK)
    s.path(f'M{sx + 14} {sy - 30}c0 -34 36 -34 32 -6', stroke=INK, width=2.2)
    s.poly([(sx + 45, sy - 30), (sx + 40, sy - 41), (sx + 51, sy - 40)], INK)
    g, st = solved(0)
    for i, (x, y) in enumerate(AT):
        s.rect(x - 60, y - 30, 120, 60, '#fbe3cd' if i == 4 else '#cfe4ec' if i in (2, 3) else '#fff', INK, r=8)
        s.text(x, y - 8, t['fields'][i])
        s.text(x, y + 19, [f'{g.numerator}/{g.denominator}', f'{st.numerator}/{st.denominator}', '0', '0', '1'][i], bold=True, size=21)
    return s


def road(t, num):
    s = Sheet(700, 190)
    s.road(t['road'][:3], w=204)
    s.road(t['road'][3:], w=204, y=106)
    return s


def leaf(s, x, y, side, size=1.0):
    s.path(f'M{x} {y}q{side * 5 * size} {-16 * size} {side * 20 * size} {-16 * size}q{-side * 3 * size} {15 * size} {-side * 20 * size} {16 * size}z', fill=GREEN)


def bench(s, x, y, leaves):
    s.rect(x - 62, y - 26, 124, 9, '#b98a55', INK, 1.2, r=2)
    for a in (-46, 46):
        s.line(x + a, y - 17, x + a, y, '#7a4a2b', 5)
    for a, h in leaves:
        s.line(x + a, y - 26, x + a, y - 26 - h, GREEN, 2.5)
        leaf(s, x + a, y - 24 - h, 1)
        leaf(s, x + a, y - 16 - h, -1)


def child(s, x, y, coat, hair):
    s.line(x - 4, y - 16, x - 4, y - 1, '#4a4a55', 5)
    s.line(x + 4, y - 16, x + 4, y - 1, '#4a4a55', 5)
    s.path(f'M{x - 7} {y - 40}L{x + 7} {y - 40}L{x + 12} {y - 14}L{x - 12} {y - 14}z', fill=coat, stroke=coat, width=3)
    s.dot(x, y - 52, '#f0cba8', 11)
    s.path(f'M{x - 12} {y - 50}q0 -15 12 -15t12 15q-12 -8 -24 0z', fill=hair)


def garden(t, num):
    s = Sheet(700, 290)
    s.rect(0, 172, 700, 118, '#dcebd8')
    for x, k in ((60, 1.0), (640, .9)):
        s.line(x, 180, x, 110, '#7a4a2b', 8)
        s.dot(x, 84, '#a9cba4', 46 * k)
        s.dot(x - 24, 104, '#a9cba4', 28 * k)
        s.dot(x + 24, 104, '#a9cba4', 28 * k)
    coats, hairs = ('#2a6fbb', '#d9a41c', '#6b5b8c', '#b4483a', '#2f6b5e'), ('#2f2320', '#8a5a2b', '#a8492e', '#d9b25a')
    for k in range(11):
        a = -130 + 26 * k
        child(s, 350 + a, 212 - 16 * (1 - (a / 130) ** 2), coats[k % 5], hairs[k % 4])
    for x, leaves in ((88, [(-30, 10), (22, 16)]), (228, [(0, 12)]), (472, [(-20, 9), (34, 12)]), (612, [(-36, 14), (30, 8)])):
        bench(s, x, 250, leaves)
    s.ring(350, 234, 56, 21, '#8a7a55', 1.2)
    s.add(kit.paw(350, 232, 3.2))
    for k in range(8):
        a = (-1 if k < 4 else 1) * (142 - 27 * (k % 4))
        child(s, 350 + a, 284, coats[(k + 2) % 5], hairs[(k + 1) % 4])
    return s


PICTURES = (question, fork, waits, board, road, garden)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
