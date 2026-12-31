"""The seven pictures of F1 2.2: the witness, two working days, forty primes, a row in a square, a quarter, the blue doors, and what lies on what."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BLUE as BLUES
from sums import DOORS, FLAPS, prime

STREET = runpy.run_path(str(Path(__file__).parents[1] / 'street.py'))
door, planks, WOOD, BLUEDOOR, PAPER = (STREET[k] for k in ('door', 'planks', 'WOOD', 'BLUEDOOR', 'PAPER'))
TEXT = {
    'en': dict(
        witness='the witness', more='three more flaps',
        alice='Alice: a cat flap', oliver='Oliver: every bell', found='door 9', last='the twelfth bell, 17:20: now it is known',
        prime='a prime', times='41 rows with 41 cells: 1681', n='n =',
        row='one row: n stones', rows='n rows',
        half='half', quarter='a quarter', square='one half of the width, one half of the height',
        test='Is it blue?', yes='yes', no='no', flap='Has it a flap?', ok='yes, both', free='nobody asks',
        planks=[[(20, 206, 'There exists', 'one witness, and a reason'), (246, 206, 'For all: try each', 'only if there is an end'), (474, 206, 'For all: take any one', 'use only what all have')],
                [(20, 206, 'At least one', 'the truth set is not empty'), (246, 434, 'Each one, without exception', 'the truth set is the whole domain')],
                [(20, 660, 'A predicate and its domain', 'the slip with the hole, and what may go in')]],
        titles=['The twelve doors of the street. Doors 3, 7, 9 and 10 have a cat flap. A ring marks door 9, where the cat goes in, as the witness',
                'Two lines from ten to six o’clock. The line of Alice ends after five minutes. The line of Oliver has twelve parts of forty minutes, each with a cup',
                'The numbers 0 to 40 in cells. The cells 0 to 39 are filled and mean a prime. Number 40 is empty, and beside it is a square with 41 rows of 41 cells',
                'A square of stones with six rows and six columns that stand for n rows of n stones. The first row has another colour',
                'A square cake with a quarter in colour next to the same cake with one half in colour',
                'Twelve doors before the question whether they are blue. Doors 3 and 9 go to the test and both have a cat flap. The other ten pass by',
                'Planks: predicate and domain at the bottom, then at least one and each one, on top the ways to prove there exists and for all']),
    'vi': dict(
        witness='vật chứng', more='thêm ba lỗ mèo',
        alice='Alice: lỗ mèo', oliver='Oliver: mọi chuông', found='cửa 9', last='chuông thứ mười hai, 17:20: giờ mới biết',
        prime='số nguyên tố', times='41 hàng, mỗi hàng 41 ô: 1681', n='n =',
        row='một hàng: n viên', rows='n hàng',
        half='một nửa', quarter='một phần tư', square='một nửa chiều rộng, một nửa chiều cao',
        test='Cửa xanh không?', yes='có', no='không', flap='Có lỗ mèo không?', ok='có, cả hai', free='chẳng ai hỏi gì',
        planks=[[(20, 206, 'Tồn tại', 'một vật chứng, một lý do'), (246, 206, 'Với mọi: thử từng cái', 'chỉ khi có điểm cuối'), (474, 206, 'Với mọi: lấy tùy ý', 'một phần tử, điều chung')],
                [(20, 206, 'Có ít nhất một', 'tập đúng khác rỗng'), (246, 434, 'Từng phần tử, không trừ cái nào', 'tập đúng là cả miền')],
                [(20, 660, 'Vị từ và miền của biến', 'tờ phiếu có chỗ trống, và những gì được phép điền')]],
        titles=['Mười hai cánh cửa của phố. Các cửa 3, 7, 9 và 10 có lỗ mèo. Một vòng tròn đánh dấu cửa 9, nơi con mèo chui vào, là vật chứng',
                'Hai đường thời gian từ mười giờ đến mười tám giờ. Đường của Alice dừng sau năm phút. Đường của Oliver có mười hai đoạn bốn mươi phút, mỗi đoạn một tách trà',
                'Các số từ 0 đến 40 trong các ô. Các ô từ 0 đến 39 được tô, nghĩa là cho số nguyên tố. Ô 40 để trắng, bên cạnh là hình vuông 41 hàng 41 ô',
                'Hình vuông xếp bằng sỏi có sáu hàng sáu cột, thay cho n hàng n viên. Hàng đầu có màu khác',
                'Chiếc bánh vuông tô một phần tư, bên cạnh cũng chiếc bánh ấy tô một nửa',
                'Mười hai cánh cửa trước câu hỏi cửa có xanh không. Cửa 3 và cửa 9 vào chỗ kiểm tra và đều có lỗ mèo. Mười cửa kia đi qua',
                'Những tấm ván: vị từ và miền ở dưới cùng, rồi có ít nhất một và từng phần tử, trên cùng là các cách chứng minh tồn tại và với mọi']),
}


def cup(s, x, y, k=1.0):
    s.path(f'M{x - 9 * k} {y - 6 * k}h{18 * k}c0 {12 * k} {-4 * k} {14 * k} {-9 * k} {14 * k}s{-9 * k} {-2 * k} {-9 * k} {-14 * k}z', fill='#fff', stroke=INK, width=1.6)
    s.path(f'M{x + 9 * k} {y - 4 * k}c{8 * k} 0 {6 * k} {9 * k} {-2 * k} {8 * k}', stroke=INK, width=1.6)


def witness(t):
    s = Sheet(700, 210)
    for n in DOORS:
        door(s, 16 + (n - 1) * 57, 78, 40, 92, n, BLUEDOOR if n in BLUES else WOOD, n in FLAPS)
    x = 16 + 8 * 57 + 20
    s.ring(x, 124, 33, 64, ORANGE, 4, dash='')
    s.text(x, 28, t['witness'], ORANGE, bold=True)
    s.arrow(x, 36, x, 56, ORANGE, 2.5)
    s.path(f'M{x - 3} 160c-14 4 -20 22 -38 18', stroke=INK, width=6)       # the tail of the cat, still outside
    s.text(x - 166, 200, t['more'], at='middle', size=15)
    for n in (3, 7, 10):
        s.line(16 + (n - 1) * 57 + 20, 174, 16 + (n - 1) * 57 + 20, 184, GREY, 2)
    s.line(16 + 2 * 57 + 20, 184, 16 + 9 * 57 + 20, 184, GREY, 2)
    return s


def days(t):
    s, x0, unit = Sheet(700, 268), 30, 80                               # one hour is 80 long
    for h in range(9):
        s.line(x0 + h * unit, 40, x0 + h * unit, 216, PALE, 1.5)
        s.text(x0 + h * unit, 244, f'{10 + h}:00', size=14)
    s.text(x0, 30, t['alice'], at='start', bold=True)
    s.rect(x0, 44, unit / 12, 40, ORANGE)
    s.arrow(x0 + 70, 64, x0 + 14, 64, INK, 2)
    s.text(x0 + 78, 70, t['found'], at='start')
    s.text(x0, 122, t['oliver'], at='start', bold=True)
    for k in range(12):
        w = unit * 2 / 3
        s.rect(x0 + k * w, 140, w, 62, BLUE, '#fff', 2, opacity=.28 + .02 * k)
        s.text(x0 + k * w + 27, 160, str(k + 1), bold=True, size=15)
        cup(s, x0 + k * w + 25, 180, .85)
    x = x0 + 11 * unit * 2 / 3
    s.text(x - 14, 116, t['last'], at='end' if x > 560 else 'middle', size=15)
    s.arrow(x - 8, 112, x + 3, 137, INK, 2)
    return s


def forty(t):
    s = Sheet(700, 316)
    for n in range(41):
        r, c = divmod(n, 8)
        x, y = 24 + c * 40, 22 + r * 42
        if n == 40:
            x, y = 24, 22 + 5 * 42
        ok = prime(n * n + n + 41)
        s.rect(x, y, 36, 36, BLUE if ok else '#fff', None if ok else ORANGE, 3, r=4, opacity=.3 if ok else 1)
        s.text(x + 18, y + 24, n, bold=not ok, size=15)
    s.rect(100, 240, 18, 18, BLUE, r=3, opacity=.3)
    s.text(126, 255, t['prime'], at='start', size=15)
    s.arrow(64, 262, 398, 280, ORANGE, 2.5)
    a, x0, y0 = 5.6, 416, 40
    s.rect(x0, y0, 41 * a, 41 * a, '#fff', ORANGE, 2.5)
    for i in range(1, 41):
        s.line(x0 + i * a, y0, x0 + i * a, y0 + 41 * a, ORANGE, .5)
        s.line(x0, y0 + i * a, x0 + 41 * a, y0 + i * a, ORANGE, .5)
    s.text(x0 + 20.5 * a, 26, t['times'], size=15, bold=True)
    s.text(x0 + 20.5 * a, 300, f'{t["n"]} 40', size=15)
    return s


def row(t):
    s = Sheet(700, 268)
    for r in range(6):
        for c in range(6):
            s.dot(246 + c * 40, 32 + r * 40, ORANGE if r == 0 else GREY, 13)
    s.rect(226, 13, 240, 38, 'none', ORANGE, 3, r=18)
    s.text(484, 38, t['row'], at='start', bold=True)
    s.path('M212 22c-12 0 -10 4 -10 50c0 50 -2 56 -12 60c10 4 12 10 12 60c0 46 -2 50 10 50', stroke=INK, width=2.5)
    s.text(178, 138, t['rows'], at='end', bold=True)
    return s


def quarter(t):
    s = Sheet(700, 250)
    for x, w, h, name, part in ((130, 90, 90, t['quarter'], '1/4'), (390, 90, 180, t['half'], '1/2')):
        s.rect(x, 14, 180, 180, SAND, INK, 2)
        s.rect(x, 14 + 180 - h, w, h, ORANGE, None, opacity=.6)
        s.line(x + 90, 14, x + 90, 194, INK, 1.5, '5 5')
        s.line(x, 104, x + 180, 104, INK, 1.5, '5 5')
        s.text(x + 45, 104 + 50, part, bold=True, size=20)
        s.text(x + 90, 224, name, bold=True)
    s.text(350, 112, '<', size=30, bold=True)
    return s


def blue(t):
    s = Sheet(700, 316)
    for n in DOORS:
        x, y = 14 + (n - 1) % 4 * 46, 14 + (n - 1) // 4 * 98
        door(s, x + 4, y, 36, 78, n, BLUEDOOR if n in BLUES else WOOD, n in FLAPS)
    s.arrow(200, 150, 235, 150, INK, 3)
    s.poly([(240, 150), (320, 88), (400, 150), (320, 212)], PAPER, INK, 2)
    s.text(320, 156, t['test'], size=14, bold=True)
    s.arrow(362, 118, 426, 84, INK, 3)
    s.text(376, 86, t['yes'], bold=True)
    s.arrow(362, 182, 426, 224, INK, 3)
    s.text(374, 238, t['no'], bold=True)
    s.rect(434, 14, 252, 128, '#eef4fa', INK, 2, r=8)
    for i, n in enumerate(BLUES):
        door(s, 450 + i * 50, 46, 38, 82, n, BLUEDOOR, True)
    s.text(560, 38, t['flap'], bold=True, size=15)
    s.text(616, 96, t['ok'], bold=True, size=15)
    s.rect(434, 180, 252, 118, '#f6f3ee', GREY, 2, r=8)
    for i, n in enumerate(d for d in DOORS if d not in BLUES):
        s.rect(450 + i % 5 * 45, 214 + i // 5 * 40, 38, 32, WOOD, INK, 1.2, r=3)
        s.text(469 + i % 5 * 45, 236 + i // 5 * 40, n, size=15, bold=True)
    s.text(560, 204, t['free'], bold=True, size=15)
    return s


def lies(t):
    s = Sheet(700, 212)
    planks(s, t['planks'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((witness, days, forty, row, quarter, blue, lies), t['titles'], strict=True), 1):
        picture(t).save(f'{n:02d}', lang, title)


both(draw, TEXT)
