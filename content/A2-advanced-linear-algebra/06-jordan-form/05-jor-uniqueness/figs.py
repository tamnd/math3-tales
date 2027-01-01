"""The six pictures of A2 6.5: the show, two sets that agree at first, the falls as rows, Number Eight, and a machine with two numbers."""
import sys
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CALLS, EIGHT_CALLS, falls

sys.path.append(str(Path(__file__).parents[1]))
from stairs import DARK, WOOD, left, stair

TEXT = {
    'en': dict(
        stove='stove', behind='behind the curtain', beats=['at the start', 'after 1 beat', 'after 2 beats'], sets=['2 and 2', '3 and 1'], total=['4 left', '2 left', '0 left', '1 left'],
        fall=['1st fall: 2', '2nd fall: 1', '3rd fall: 1'], falls='the falls', columns='the stairs', named=['3', '1'], eight=['go to 0 in the end', 'never lost'], beat=['0 beats', '1 beat', '2 beats', '3 beats', '4 beats'],
        lost='lost: ', number=['number 2', 'number 3'], left=['3 left', '2 left', '1 left'],
        road=[('A curtain', 'one number after each beat'), ('The calls', 'the ranks of the powers'), ('The first fall', 'how many stairs'),
              ('The k-th fall', 'how many are long enough'), ('No second set', 'the calls are the machine’s'), ('Similar plates', 'the same calls')],
        titles=['Alice stands behind a curtain beside a machine with four dials and calls 4, 2, 1, 0. In front of the curtain Edmund sits near a stove with a carpet over his head, his back to the curtain',
                'Two sets of stairs with coins. The set 2 and 2 keeps 4, 2, 0 coins, the set 3 and 1 keeps 4, 2, 1 coins',
                'Dots in rows of 2, 1 and 1. The first column has three dots, the second one dot',
                'Five columns of heights 8, 6, 5, 4, 4. The lower four cells of each are blue, the upper part is orange and shrinks 4, 2, 1, 0, 0',
                'A blue stair with two steps and an orange single step, at the start, after one beat and after two. The blue coins go, the orange coin stays',
                'Six steps: a curtain, the calls, the first fall, the k-th fall, no second set, similar plates']),
    'vi': dict(
        stove='lò sưởi', behind='sau màn', beats=['lúc đầu', 'sau 1 nhịp', 'sau 2 nhịp'], sets=['2 và 2', '3 và 1'], total=['còn 4', 'còn 2', 'còn 0', 'còn 1'],
        fall=['độ tụt thứ nhất: 2', 'độ tụt thứ hai: 1', 'độ tụt thứ ba: 1'], falls='các độ tụt', columns='các cầu thang', named=['3', '1'], eight=['cuối cùng về 0', 'không bao giờ mất'],
        beat=['0 nhịp', '1 nhịp', '2 nhịp', '3 nhịp', '4 nhịp'], lost='mất ', number=['số 2', 'số 3'], left=['còn 3', 'còn 2', 'còn 1'],
        road=[('Tấm màn', 'mỗi nhịp một con số'), ('Dãy hạng', 'hạng của các lũy thừa'), ('Độ tụt đầu tiên', 'có mấy cầu thang'),
              ('Độ tụt thứ k', 'mấy chiếc đủ dài'), ('Không có bộ thứ hai', 'hạng là của cỗ máy'), ('Đồng dạng', 'cùng dãy hạng')],
        titles=['Alice đứng sau màn, bên cỗ máy bốn mặt số, đọc 4; 2; 1; 0. Trước màn, ông Edmund ngồi gần lò sưởi, đầu trùm thảm, quay lưng về phía màn',
                'Hai bộ cầu thang có đồng xu. Bộ 2 và 2 lần lượt còn 4; 2; 0 đồng xu, bộ 3 và 1 lần lượt còn 4; 2; 1 đồng xu',
                'Các chấm xếp thành ba hàng 2; 1 và 1. Cột thứ nhất có ba chấm, cột thứ hai có một chấm',
                'Năm cột cao 8; 6; 5; 4; 4. Bốn ô dưới của mỗi cột màu xanh, phần trên màu cam và nhỏ dần: 4; 2; 1; 0; 0',
                'Một cầu thang xanh hai bậc và một bậc rời màu cam, lúc đầu, sau một nhịp và sau hai nhịp. Đồng xu xanh mất dần, đồng xu cam vẫn còn',
                'Sáu bước: tấm màn, dãy hạng, độ tụt đầu tiên, độ tụt thứ k, không có bộ thứ hai, đồng dạng']),
}


def show(lang, t, num):
    s = Sheet(700, 300)
    s.line(20, 276, 680, 276, DARK, 3)
    # the machine and Alice behind the curtain
    s.rect(34, 176, 140, 100, SAND, DARK, 2.5, r=6)
    for i in range(4):
        s.ring(70 + 68 * (i % 2), 202 + 46 * (i // 2), 17, colour=INK, width=2, dash='')
    s.add(person('alice', 232, 274, .95, 1, 24))
    for x in range(292, 372, 16):
        s.rect(x, 20, 16, 256, ORANGE if (x - 292) % 32 else '#d9713f', '#a8522a', 1, opacity=.75)
    s.rect(278, 12, 108, 12, DARK, DARK, 1, r=4)
    s.text(150, 128, t['behind'], GREY, size=15)
    for i, c in enumerate(CALLS):
        s.rect(66 + 52 * i, 40, 42, 42, '#fff', INK, 2, r=10)
        s.text(87 + 52 * i, 69, str(c), size=24, bold=True)
    # Edmund on his chair, with his back to the curtain, and the stove
    s.add(person('edmund', 476, 274, .95, 1, 10))
    s.rect(432, 214, 88, 14, DARK, INK, 1.5, r=3)
    s.rect(436, 228, 80, 48, WOOD, DARK, 2)
    for x in (440, 504):
        s.line(x, 228, x, 276, DARK, 7)
    s.path('M436 214Q438 128 476 124Q516 126 518 214Z', fill='#8d6b94', stroke=DARK, width=2)
    for y in (150, 172, 194):
        s.path(f'M{444 - (y - 150) * .12:.0f} {y}Q476 {y - 12} {508 + (y - 150) * .16:.0f} {y}', stroke='#e9dcc0', width=3)
    s.rect(590, 150, 70, 118, '#6b6b6b', INK, 2.5, r=8)
    s.rect(604, 206, 42, 34, ORANGE, INK, 2, r=4)
    s.rect(616, 40, 18, 110, '#6b6b6b', INK, 2)
    s.line(600, 268, 600, 276, INK, 4)
    s.line(650, 268, 650, 276, INK, 4)
    s.text(556, 140, t['stove'], size=15)
    return s


def coins(sizes, beats):
    return [[''] * max(k - beats, 0) + [None] * min(beats, k) for k in sizes]


def pair(lang, t, num):
    s, w, h = Sheet(700, 306), 34, 24
    for k, word in enumerate(t['beats']):
        s.text(190 + 200 * k, 24, word, bold=True)
    for row, sizes in enumerate(((2, 2), (3, 1))):
        y = 128 + 142 * row
        s.text(20, y - 24, t['sets'][row], at='start', size=18, bold=True)
        for k in range(3):
            x = 116 + 200 * k
            for size, balls in zip(sizes, coins(sizes, k), strict=True):
                stair(s, x, y, size, w, h, balls, r=9)
                x += size * w + 12
            now = left(sizes, k)[k]
            s.text(190 + 200 * k, y + 24, t['total'][{4: 0, 2: 1, 0: 2, 1: 3}[now]], size=16, bold=k == 2, colour=ORANGE if k == 2 else INK)
    return s


def rows(lang, t, num):
    s, gap = Sheet(700, 214), 48
    f = falls(CALLS)
    s.text(150, 26, t['falls'], at='middle', bold=True)
    s.text(500, 26, t['columns'], bold=True)
    for j, k in enumerate(f):
        y = 66 + j * gap
        s.rect(238, y - 20, 24 + 60 * k, 40, SAND, 'none', 0, r=8)
        s.text(220, y + 6, t['fall'][j], at='end', size=16)
        for i in range(k):
            s.dot(274 + 56 * i, y, BLUE, 13)
    for i, k in enumerate((f.count(2) * 3, 1)):
        s.add(f'<rect x="{253 + 56 * i}" y="43" width="42" height="{46 + (k - 1) * gap}" rx="20" fill="none" stroke="{ORANGE}" stroke-width="2.2" stroke-dasharray="6 5"/>')
    s.arrow(394, 112, 436, 112, width=2.5)
    stair(s, 462, 172, 3, 44, 30)
    stair(s, 616, 172, 1, 44, 30)
    s.text(528, 198, t['named'][0], bold=True)
    s.text(638, 198, t['named'][1], bold=True)
    return s


def eight(lang, t, num):
    s, w, h, base = Sheet(700, 292), 62, 25, 240
    for k, r in enumerate(EIGHT_CALLS):
        x = 40 + 100 * k
        for j in range(r):
            s.rect(x, base - (j + 1) * h, w, h, BLUE if j < 4 else ORANGE, '#fff', 2, opacity=.75)
        s.text(x + w / 2, base - r * h - 10, str(r), size=20, bold=True)
        s.text(x + w / 2, base + 22, t['beat'][k], size=15)
    for k, f in enumerate(falls(EIGHT_CALLS)):
        s.text(121 + 100 * k, base + 44, t['lost'] + str(f), ORANGE if f else GREY, size=15, bold=True)
    s.line(30, base, 520, base, INK, 2)
    s.text(526, 96, t['eight'][0], ORANGE, at='start', size=16, bold=True)
    s.text(526, 196, t['eight'][1], BLUE, at='start', size=16, bold=True)
    return s


def numbers(lang, t, num):
    s, w, h = Sheet(700, 206), 44, 32
    for k in range(3):
        x = 24 + 228 * k
        s.text(x + 88, 24, t['beats'][k], bold=True)
        stair(s, x, 140, 2, w, h, [''] * max(2 - k, 0) + [None] * k, BLUE, '#bcd5f0', r=12)
        stair(s, x + 118, 140, 1, 52, h, [''], ORANGE, '#f8d5b0', r=12)
        s.text(x + 44, 164, t['number'][0], BLUE, size=15)
        s.text(x + 144, 164, t['number'][1], ORANGE, size=15)
        s.text(x + 88, 192, t['left'][k], size=17, bold=True)
        if k < 2:
            s.arrow(x + 184, 110, x + 216, 110, width=2.5)
    return s


def draw(lang, t, num):
    for i, make in enumerate((show, pair, rows, eight, numbers)):
        make(lang, t, num).save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 212)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
