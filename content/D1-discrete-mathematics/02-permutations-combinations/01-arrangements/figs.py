"""The eight pictures of D1 2.1, drawn from the signals and the books in sums.py."""
from itertools import permutations

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COW, FLAGS, MAYOR, SIGNALS, SMALL, START, next_line

WOOD = '#b58b45'
CLOTH = {1: '#cf3a2e', 2: '#2a6fbb', 3: '#f2c53d', 4: '#ffffff', 5: '#2b2b2b', 6: '#7fb08a'}
TEXT = {
    'en': dict(
        read='read from the top', mayor='the mayor is coming', cow='a cow is coming',
        places=['at the top', 'in the middle', 'at the foot'], drawer='in the drawer', choices=['6 choices', '5 choices', '4 choices'],
        block='top flag', all='all six flags: 6 · 5 · 4 · 3 · 2 · 1 = 720', first='the signal', rest='the other three flags, in 3! = 6 orders',
        steps=['stop at the 2', 'the next larger is 3', 'change places', 'turn the tail round'],
        road=[('Order counts', 'mayor or cow'), ('Six, five, four', 'the product rule'), ('Falling factorial', 'k factors'), ('Permutation', 'all things, n!'), ('Dictionary order', 'small numbers first'), ('Next line', 'nothing left out')],
        titles=['Two masts. On the left red, blue, yellow from the top, for the mayor. On the right yellow, blue, red, for the cow',
                'Six masts with the flags 1, 2 and 3 in all six orders',
                'Three steps of a choice. The drawer has six flags, then five, then four, and the mast gets one flag at each step',
                'Six blocks with twenty numbers of three digits each, all 120 signals',
                'A mast with the flags 1, 2, 3 at the left, and six masts that continue it with the flags 4, 5 and 6 in all orders',
                'Four groups of four bars with the heights 2431, 2431, 3421 and 3124',
                'Twenty-four lines from 1234 to 4321 in four columns. The lines 2431 and 3124 are marked',
                'The steps of the tale: order counts, six five four, falling factorial, permutation, dictionary order, next line']),
    'vi': dict(
        read='đọc từ trên xuống', mayor='thị trưởng sắp đến', cow='một con bò sắp đến',
        places=['trên cùng', 'ở giữa', 'dưới cùng'], drawer='trong ngăn kéo', choices=['6 lựa chọn', '5 lựa chọn', '4 lựa chọn'],
        block='lá trên cùng', all='cả sáu lá cờ: 6 · 5 · 4 · 3 · 2 · 1 = 720', first='tín hiệu', rest='ba lá còn lại, theo 3! = 6 thứ tự',
        steps=['dừng ở số 2', 'số lớn hơn kề nó là 3', 'đổi chỗ', 'viết ngược đoạn đuôi'],
        road=[('Có kể thứ tự', 'thị trưởng hay con bò'), ('Sáu, năm, bốn', 'quy tắc nhân'), ('Giai thừa giảm', 'k thừa số'), ('Hoán vị', 'dùng hết, n!'), ('Thứ tự từ điển', 'số nhỏ đứng trước'), ('Dòng kế tiếp', 'không sót dòng nào')],
        titles=['Hai cột cờ. Bên trái từ trên xuống là đỏ, xanh, vàng, báo thị trưởng. Bên phải là vàng, xanh, đỏ, báo con bò',
                'Sáu cột cờ treo ba lá 1, 2 và 3 theo đủ sáu thứ tự',
                'Ba bước chọn. Ngăn kéo có sáu lá, rồi năm, rồi bốn, mỗi bước cột cờ thêm một lá',
                'Sáu khối, mỗi khối hai mươi số có ba chữ số, đủ 120 tín hiệu',
                'Bên trái là cột cờ có ba lá 1, 2, 3, bên phải là sáu cột treo tiếp ba lá 4, 5, 6 theo mọi thứ tự',
                'Bốn nhóm, mỗi nhóm bốn cột cao thấp theo các số 2431, 2431, 3421 và 3124',
                'Hai mươi bốn dòng từ 1234 đến 4321 xếp thành bốn cột. Hai dòng 2431 và 3124 được đánh dấu',
                'Các bước của truyện: có kể thứ tự, sáu năm bốn, giai thừa giảm, hoán vị, thứ tự từ điển, dòng kế tiếp']),
}


def flag(s, x, y, n, w=54, h=34):
    """The flag n with its corner at (x, y). The number says which one it is, so colour is never alone."""
    s.rect(x, y, w, h, CLOTH[n], INK, 1.4)
    if n == 6:
        for k in (0, 2, 4):
            s.rect(x, y + k * h / 5, w, h / 5, '#2f6b4a')
        s.rect(x, y, w, h, 'none', INK, 1.4)
    r = min(h * .36, 11)
    s.add(f'<circle cx="{x + w / 2}" cy="{y + h / 2}" r="{r:.1f}" fill="#fff" stroke="{INK}" stroke-width="1"/>')
    s.text(x + w / 2, y + h / 2 + 5, n, size=14, bold=True)


def mast(s, x, y, signal, w=54, h=34, gap=5, places=None):
    """A mast at x whose top is at y, with a signal to the right of it."""
    places = places or len(signal)
    foot = y + 14 + places * (h + gap)
    s.line(x, y, x, foot + 12, WOOD, 6)
    s.dot(x, y, WOOD, 6)
    for i, n in enumerate(signal):
        flag(s, x + 4, y + 12 + i * (h + gap), n, w, h)
    return foot


def two(t, num):
    s = Sheet(700, 290)
    for x, signal, words in ((120, MAYOR, t['mayor']), (450, COW, t['cow'])):
        mast(s, x, 26, signal, 96, 56, 8)
        s.arrow(x + 130, 44, x + 130, 214, GREY, 2)
        s.text(x + 50, 268, words, size=17, bold=True)
    s.text(350, 20, t['read'], GREY, size=15)
    return s


def six(t, num):
    s = Sheet(700, 190)
    for i, signal in enumerate(permutations((1, 2, 3))):
        x = 34 + i * 114
        mast(s, x, 18, signal, 58, 34)
        s.text(x + 33, 176, ', '.join(map(str, signal)), size=16)
    return s


def choose(t, num):
    s = Sheet(700, 330)
    signal = (1, 2, 5)
    for i in range(3):
        x = 20 + i * 232
        left = [n for n in FLAGS if n not in signal[:i]]
        s.text(x + 98, 24, t['places'][i], size=17, bold=True)
        s.rect(x, 40, 196, 108, SAND, INK, r=6)
        s.text(x + 98, 170, f"{t['drawer']}: {len(left)}", GREY, size=14)
        for k, n in enumerate(left):
            px, py = x + 12 + (k % 3) * 60, 52 + (k // 3) * 46
            flag(s, px, py, n, 52, 34)
            if n == signal[i]:
                s.rect(px - 4, py - 4, 60, 42, 'none', ORANGE, 3, r=5)
        mast(s, x + 66, 186, signal[:i + 1], 46, 28, 4, places=3)
        s.text(x + 120, 214 + 32 * i, t['choices'][i], size=15, bold=True, at='start')
        if i < 2:
            s.arrow(x + 200, 94, x + 228, 94, INK, 2)
    return s


def everything(t, num):
    s = Sheet(700, 330)
    for b, top in enumerate(FLAGS):
        x, y = 16 + (b % 3) * 230, 14 + (b // 3) * 160
        s.rect(x, y, 208, 146, '#ffffff', GREY, r=6)
        flag(s, x + 8, y + 10, top, 34, 24)
        s.text(x + 50, y + 27, t['block'], GREY, at='start', size=14)
        s.text(x + 200, y + 27, '20', at='end', size=15, bold=True)
        mine = [m for m in SIGNALS if m[0] == top]
        assert len(mine) == 20
        for k, m in enumerate(mine):
            s.text(x + 24 + (k % 5) * 40, y + 58 + (k // 5) * 25, ''.join(map(str, m)), size=16, bold=m in (MAYOR, COW), colour=ORANGE if m in (MAYOR, COW) else INK)
    return s


def grow(t, num):
    s = Sheet(700, 292)
    mast(s, 50, 62, (1, 2, 3), 54, 30, 4)
    s.text(84, 214, t['first'], size=15, bold=True)
    for i, rest in enumerate(permutations((4, 5, 6))):
        x = 222 + i * 80
        mast(s, x, 42, (1, 2, 3) + rest, 44, 27, 4)
        s.rect(x - 7, 42 + 12 + 3 * 31 - 2, 62, 94, 'none', ORANGE, 2.2, r=4)
    s.arrow(128, 120, 200, 120, INK, 2.4)
    s.text(445, 26, t['rest'], ORANGE, size=15, bold=True)
    s.text(350, 284, t['all'], size=16)
    return s


def step(t, num):
    s = Sheet(700, 240)
    i, j, swapped, new = next_line(START)
    rows = [(START, {i}), (START, {i, j}), (swapped, {i, j}), (new, set(range(i + 1, 4)))]
    for k, (row, hot) in enumerate(rows):
        x = 24 + k * 172
        for c, n in enumerate(row):
            h = 34 * n
            s.rect(x + c * 33, 176 - h, 27, h, ORANGE if c in hot else BLUE, r=2, opacity=.9 if c in hot else .3)
            s.text(x + c * 33 + 13.5, 198, n, size=18, bold=c in hot)
        s.text(x + 63, 226, t['steps'][k], size=14)
        if k < 3:
            s.arrow(x + 138, 120, x + 164, 120, INK, 2)
    return s


def small_book(t, num):
    s = Sheet(700, 240)
    s.rect(20, 10, 660, 220, SAND, INK, r=8)
    for a in range(1, 4):
        s.line(20 + 165 * a, 22, 20 + 165 * a, 218, PALE, 2)
    marks = (START, next_line(START)[3])
    for k, line in enumerate(SMALL):
        x, y = 20 + 165 * (k // 6), 44 + 32 * (k % 6)
        if line in marks:
            s.rect(x + 50, y - 20, 84, 28, ORANGE, r=5, opacity=.25)
        s.text(x + 34, y, k + 1, GREY, size=14, at='end')
        s.text(x + 92, y, ' '.join(map(str, line)), size=18, bold=line in marks)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (two, six, choose, everything, grow, step, small_book, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
