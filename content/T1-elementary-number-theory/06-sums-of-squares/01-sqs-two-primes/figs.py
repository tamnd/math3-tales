"""The eight pictures of T1 6.1: floors, trays, a dial, guests and chairs."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ONES, chairs, floors, prime

LILAC, GREEN = '#9670b5', '#398d76'
FOUR = [BLUE, ORANGE, GREEN, LILAC]
RENNAGRUN = ('edmund', dict(coat='#8a5a3c', hair='#b9b4a8'))
TEXT = {
    'en': dict(
        good='13 = 9 + 4', bad='11 = 9 + 1 + 1', dancers='dancers', band='band', over='left over', even='side 6: nine full trays', odd='side 7: 4 × 12 + 1',
        square='a square', stops=['even side: 0', 'odd side: 1'], two='two squares', never='never', prime='prime', yes='two floors', no='no two floors',
        ycard='second number y', xcard='first number x', chair='In each cell: the chair', zero='0', most='at most 18', multiple='multiples of 13', line='X² + Y²',
        tri=['5 = 9 − 4', '12 = 2 · 3 · 2', '13 = 9 + 4'],
        road=[('Load', 'two square floors?'), ('Tray of four', 'a square leaves 0 or 1'), ('Remainder 3', 'never'),
              ('Remainder 1', 'no promise: 21'), ('Prime', 'guests share a chair'), ('Subtract', 'the sum is p')],
        titles=['Nine and four tiles as two floors, and nine tiles, one tile and one tile that is left over',
                'A floor of six by six in blocks of four tiles, and a floor of seven by seven with one middle tile and four rectangles of three by four',
                'Two dials with four marks. One square stops at 0 or 1, two squares stop at 0, 1 or 2',
                'Fifteen numbers from 5 to 61 that leave 1. The numbers 21, 33 and 57 have a cross below them, and none of them is a prime',
                'A table of four by four cells with the chair of each guest. The cells of the guests (0, 0) and (3, 2) both show chair 0',
                'A number line from 0 to 28. The part from 1 to 18 is coloured, and 13 is the only multiple of 13 in it',
                'A right triangle with the sides 5, 12 and 13 made from a rope with knots, and Rennagrun beside it',
                'Six steps: load, tray of four, remainder 3, remainder 1, prime, subtract']),
    'vi': dict(
        good='13 = 9 + 4', bad='11 = 9 + 1 + 1', dancers='người nhảy', band='ban nhạc', over='còn thừa', even='cạnh 6: chín khay đầy', odd='cạnh 7: 4 × 12 + 1',
        square='một bình phương', stops=['cạnh chẵn: 0', 'cạnh lẻ: 1'], two='hai bình phương', never='không bao giờ', prime='số nguyên tố', yes='lát được hai sàn', no='không lát được',
        ycard='số thứ hai y', xcard='số thứ nhất x', chair='Trong mỗi ô: số ghế', zero='0', most='nhiều nhất 18', multiple='bội của 13', line='X² + Y²',
        tri=['5 = 9 − 4', '12 = 2 · 3 · 2', '13 = 9 + 4'],
        road=[('Xe gạch', 'có lát được hai sàn?'), ('Khay bốn viên', 'dư 0 hoặc dư 1'), ('Số dư 3', 'không bao giờ'),
              ('Số dư 1', 'chưa chắc: 21'), ('Số nguyên tố', 'hai khách chung ghế'), ('Lấy hiệu', 'tổng đúng bằng p')],
        titles=['Chín viên và bốn viên gạch thành hai sàn; chín viên, một viên và một viên còn thừa',
                'Sàn sáu nhân sáu chia thành các ô bốn viên, và sàn bảy nhân bảy gồm một viên giữa và bốn hình chữ nhật ba nhân bốn',
                'Hai mặt đồng hồ bốn vạch. Một bình phương dừng ở 0 hoặc 1, hai bình phương dừng ở 0, 1 hoặc 2',
                'Mười lăm số từ 5 đến 61 có số dư 1. Các số 21, 33 và 57 có dấu chéo ở dưới, và cả ba đều không phải số nguyên tố',
                'Bảng bốn nhân bốn ô ghi số ghế của từng khách. Ô của khách (0, 0) và (3, 2) đều ghi ghế 0',
                'Trục số từ 0 đến 28. Đoạn từ 1 đến 18 được tô màu, và trong đó 13 là bội duy nhất của 13',
                'Tam giác vuông có các cạnh 5, 12 và 13 làm bằng sợi dây thắt nút, bên cạnh là bác Rennagrun',
                'Sáu bước: xe gạch, khay bốn viên, số dư 3, số dư 1, số nguyên tố, lấy hiệu']),
}


def tiles(s, x, y, w, h, k, colour, opacity=.35):
    """A floor of w by h square tiles, each k wide."""
    for i in range(w):
        for j in range(h):
            s.rect(x + i * k, y + j * k, k - 2, k - 2, colour, colour, 1, 2, opacity)


def two_loads(t, num):
    s, k = Sheet(700, 210), 32
    for x0, small, words in ((30, 2, t['good']), (370, 1, t['bad'])):
        tiles(s, x0, 50, 3, 3, k, BLUE)
        tiles(s, x0 + 130, 50 + (3 - small) * k, small, small, k, ORANGE)
        s.text(x0 + 100, 28, words, size=18, bold=True)
        s.text(x0 + 48, 172, t['dancers'])
        s.text(x0 + 130 + small * k / 2, 172, t['band'])
    s.rect(610, 114, k - 2, k - 2, 'none', INK, 2, 2)
    s.line(616, 120, 634, 138, INK, 2)
    s.line(634, 120, 616, 138, INK, 2)
    s.text(625, 172, t['over'])
    return s


def trays(t, num):
    s, k = Sheet(700, 300), 32
    for i in range(3):
        for j in range(3):
            tiles(s, 40 + i * 2 * k, 40 + j * 2 * k, 2, 2, k, BLUE, .22)
            s.rect(40 + i * 2 * k, 40 + j * 2 * k, 2 * k - 2, 2 * k - 2, 'none', INK, 2, 4)
    x, y = 400, 24
    for (a, b, w, h), c in zip(((0, 0, 4, 3), (4, 0, 3, 4), (3, 4, 4, 3), (0, 3, 3, 4)), FOUR, strict=True):
        tiles(s, x + a * k, y + b * k, w, h, k, c, .3)
        s.rect(x + a * k, y + b * k, w * k - 2, h * k - 2, 'none', INK, 2, 4)
    s.rect(x + 3 * k, y + 3 * k, k - 2, k - 2, '#e8c24a', INK, 2, 2)
    s.text(40 + 3 * k, 284, t['even'], bold=True)
    s.text(x + 3.5 * k, 284, t['odd'], bold=True)
    return s


def dial(s, x, y, r, on):
    s.ring(x, y, r, colour=INK, width=2, dash='')
    for i, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
        px, py = x + dx * r, y + dy * r
        if i in on:
            s.dot(px, py, BLUE, 16)
            s.text(px, py + 6, i, '#fff', bold=True)
        else:
            s.add(f'<circle cx="{px}" cy="{py}" r="16" fill="#fff" stroke="{GREY}" stroke-width="2" stroke-dasharray="4 4"/>')
            s.text(px, py + 6, i)


def dials(t, num):
    s = Sheet(700, 250)
    for x, words, on in ((100, t['square'], (0, 1)), (500, t['two'], (0, 1, 2))):
        dial(s, x, 140, 70, on)
        s.text(x, 34, words, size=17, bold=True)
    s.text(194, 128, t['stops'][0], at='start')
    s.text(194, 156, t['stops'][1], at='start')
    s.text(432, 184, t['never'], ORANGE, at='end', bold=True)
    s.text(600, 128, '0 + 0 = 0', at='start')
    s.text(600, 154, '0 + 1 = 1', at='start')
    s.text(600, 180, '1 + 1 = 2', at='start')
    return s


def cross(s, x, y):
    for d in (-6, 6):
        s.line(x - 6, y - d, x + 6, y + d, ORANGE, 3)


def ones(t, num):
    s, w, h = Sheet(700, 250), 78, 44
    for i, n in enumerate(ONES):
        x, y, good = 38 + i % 8 * w, 16 + i // 8 * 82, bool(floors(n))
        s.rect(x, y, w - 12, h, BLUE if good else SAND, INK if prime(n) else None, 3, 6, .3 if good else 1)
        s.text(x + (w - 12) / 2, y + 29, n, size=18, bold=prime(n))
        if not good:
            cross(s, x + (w - 12) / 2, y + 56)
    for x, words, kind in ((40, t['prime'], 0), (250, t['yes'], 1), (480, t['no'], 2)):
        s.rect(x, 190, 40, 28, *((('#fff'), INK, 3) if kind == 0 else (BLUE, None, 1) if kind == 1 else (SAND, None, 1)), r=5, opacity=.3 if kind == 1 else 1)
        if kind == 2:
            cross(s, x + 20, 204)
        s.text(x + 50, 210, words, at='start')
    return s


def seating(t, num):
    s, seat, w, h = Sheet(700, 300), chairs(13, 5), 74, 44
    x0, y0 = 250, 56
    shades = {0: ORANGE, 2: GREEN, 10: LILAC, 12: '#e8c24a'}  # the four chairs with two guests
    s.text(x0 + 2 * w, 22, t['xcard'], bold=True)
    s.text(x0 - 40, y0 + 2 * h + 5, t['ycard'], at='end', bold=True)
    for a in range(4):
        s.text(x0 + a * w + w / 2, y0 - 10, a)
        s.text(x0 - 16, y0 + a * h + 28, a)
        for b in range(4):
            c = seat[a, b]
            s.rect(x0 + a * w, y0 + b * h, w - 5, h - 5, shades.get(c, BLUE), None, r=5, opacity=.55 if c in shades else .1)
            s.text(x0 + a * w + (w - 5) / 2, y0 + b * h + 26, c, size=18, bold=c in shades)
    s.text(x0 + 2 * w, 256, t['chair'])
    s.text(x0 + 2 * w, 282, '(5 · 3 − 2 = 13)')
    return s


def small_enough(t, num):
    s, k = Sheet(700, 190), 23
    def at(v): return 28 + v * k
    s.rect(at(1) - 8, 84, 17 * k + 16, 24, BLUE, r=12, opacity=.3)
    s.arrow(at(0) - 8, 96, at(28) + 14, 96, GREY, 1.5, head=8)
    for v in range(0, 29):
        s.line(at(v), 91, at(v), 101, GREY, 1.5)
    for v in (0, 13, 26):
        s.dot(at(v), 96, ORANGE if v == 13 else INK, 8)
        s.text(at(v), 134, v, size=18, bold=True)
    s.text(at(18), 134, 18)
    s.text(at(1), 134, 1)
    s.text(at(9.5), 66, f"{t['line']}: {t['most']}")
    s.text(at(13), 173, t['multiple'])
    s.line(at(0), 146, at(0), 152, GREY)
    s.line(at(0), 152, at(26), 152, GREY)
    s.line(at(26), 152, at(26), 146, GREY)
    s.line(at(13), 146, at(13), 152, GREY)
    return s


def rope(t, num):
    s, k = Sheet(700, 270), 32
    a, b, c = (150, 210), (150 + 12 * k, 210), (150, 210 - 5 * k)
    s.poly([a, b, c], SAND, INK, 3)
    for (p, q), n in (((a, b), 12), ((b, c), 13), ((c, a), 5)):
        for i in range(n):
            s.dot(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n, ORANGE, 5)
    s.path('M150 192h18v18', stroke=INK, width=2)
    s.text(140, 130, t['tri'][0], at='end')
    s.text(342, 240, t['tri'][1])
    s.text(362, 108, t['tri'][2], at='start')
    s.add(kit.person(RENNAGRUN, 640, 236, 1, -1))
    return s


def map_of_steps(t, num):
    s = Sheet(700, 215)
    s.road(t['road'][:3])
    s.road(t['road'][3:], y=132)
    s.line(350, 82, 350, 107, INK, 2)
    s.line(350, 107, 110, 107, INK, 2)
    s.arrow(110, 107, 110, 128, INK, 2)
    return s


def draw(lang, t, num):
    pictures = (two_loads, trays, dials, ones, seating, small_enough, rope, map_of_steps)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
