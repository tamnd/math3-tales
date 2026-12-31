"""The pictures of tale 3.3: four brackets, eight pairs, a sum that stops early, digits, the balance of the crews, four questions to step 3."""
from math import comb

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CREWS, PAIRS

TEXT = {
    'en': dict(
        titles=['The crew BD takes 1 or x from four brackets', 'Eight pairs of crews, joined by rower D', 'Step 6 split into the stones of step 5',
                'Step 4 and step 5 read as numbers', 'The sixteen crews by size, balanced at 2', 'The line of step 3 with 1, −1, 2 and 10 put in for x'],
        stay='stays', go='goes', taken='taken', crews='all crews of two', empty='empty', even='even', odd='odd', d='D',
        step='step', left='left over', carry='carry 1', size='people in the boat', stones='stones', digits='digits',
        asks=['all crews', 'even minus odd', 'crews on two benches', 'the stones as digits']),
    'vi': dict(
        titles=['Đội BD lấy số 1 hoặc chữ x từ bốn dấu ngoặc', 'Tám cặp đội chèo, ghép nhờ tay chèo D', 'Bậc 6 tách thành các viên đá của bậc 5',
                'Bậc 4 và bậc 5 đọc thành số', 'Mười sáu đội xếp theo số người, cân bằng ở số 2', 'Dòng chữ của bậc 3 khi thay x bằng 1, −1, 2 và 10'],
        stay='ở lại', go='đi', taken='lấy ra', crews='mọi đội hai người', empty='trống', even='chẵn', odd='lẻ', d='D',
        step='bậc', left='còn lại', carry='nhớ 1', size='số người trên thuyền', stones='viên đá', digits='chữ số',
        asks=['mọi đội', 'chẵn trừ lẻ', 'các đội trên hai ghế', 'viên đá thành chữ số']),
}


def brackets(t, num):
    s = Sheet(700, 262)
    for i, r in enumerate('ABCD'):
        x, go = 90 + 112 * i, r in 'BD'
        s.dot(x, 34, ORANGE if go else BLUE, 16, r)
        s.text(x, 74, t['go'] if go else t['stay'], size=15)
        s.text(x - 36, 114, '(', size=26)
        s.text(x + 36, 114, ')', size=26)
        s.text(x, 113, '+', size=18)
        for dx, w, on in ((-20, '1', not go), (20, 'x', go)):
            if on:
                s.rect(x + dx - 13, 92, 26, 30, ORANGE if go else BLUE, r=5, opacity=.28)
            s.text(x + dx, 113, w, INK if on else GREY, size=20, bold=on, italic=w == 'x')
        s.arrow(x, 128, x, 156, GREY, 2)
        s.text(x, 180, 'x' if go else '1', size=20, bold=True, italic=go)
        if i:
            s.text(x - 56, 180, '·', size=20)
    s.arrow(470, 173, 515, 173, GREY, 2)
    s.text(552, 181, 'x²', size=24, bold=True)
    s.line(20, 204, 680, 204, GREY, 1, '5 5')
    s.text(24, 238, t['crews'], at='start', size=15)
    twos = [c for c in CREWS if len(c) == 2]
    for i, c in enumerate(sorted(twos)):
        s.cell(175 + 62 * i, 216, 54, 32, c, ORANGE, .5 if c == 'BD' else .18, bold=c == 'BD')
    s.text(610, 239, '6 · x²', size=19, bold=True)
    return s


def pairs(t, num):
    s = Sheet(700, 232)
    for i, (a, b) in enumerate(PAIRS):
        x, y = 22 + 168 * (i % 4), 20 + 92 * (i // 4)
        for dx, c in ((0, a), (90, b)):
            s.cell(x + dx, y, 62, 46, c or t['empty'], BLUE if len(c) % 2 == 0 else ORANGE, .28)
        s.arrow(x + 76, y + 23, x + 87, y + 23, INK, 2, head=6)
        s.arrow(x + 76, y + 23, x + 65, y + 23, INK, 2, head=6)
    for x, colour, w in ((250, BLUE, t['even'] + ': 8'), (385, ORANGE, t['odd'] + ': 8')):
        s.rect(x, 200, 20, 20, colour, r=4, opacity=.28)
        s.text(x + 28, 216, w, at='start')
    return s


def early(t, num):
    s = Sheet(700, 236)
    top = [146 + 92 * k for k in range(6)]
    low = [100 + 92 * k for k in range(7)]
    s.text(16, 48, f"{t['step']} 5", at='start', size=15)
    s.text(16, 142, f"{t['step']} 6", at='start', size=15)
    for k in range(3):
        for j in (k - 1, k):
            if 0 <= j:
                s.arrow(top[j] + (-10 if j == k else 10), 60, low[k] + (12 if j == k else -12), 116, ORANGE if (j, k) == (2, 2) else GREY, 2)
    for k, x in enumerate(top):
        last = k == 2
        s.rect(x - 30, 26, 60, 34, ORANGE if last else SAND, ORANGE if last else GREY, r=6)
        s.text(x, 49, comb(5, k), '#fff' if last else INK if k < 2 else GREY, bold=last)
    for k, x in enumerate(low):
        inside = k <= 2
        s.rect(x - 30, 118, 60, 34, SAND, INK if inside else '#d5d2cb', r=6)
        s.text(x, 141, comb(6, k), INK if inside else '#a5a29b', bold=inside)
        if inside:
            s.text(x - 41, 141, '−' if k == 1 else '+' if k else '', ORANGE, size=20, bold=True)
    y = 200
    for x, words, gone in ((100, '1', [(-9, 9)]), (192, '− (1 + 5)', [(-16, -2), (16, 30)]), (290, '+ (5 + 10)', [(-24, -9)])):
        s.text(x, y, words, size=19)
        for u, v in gone:
            s.line(x + u, y - 6, x + v, y - 6, ORANGE, 2.5)
    s.arrow(362, y - 6, 400, y - 6, GREY, 2)
    s.text(414, y, '10', ORANGE, at='start', size=21, bold=True)
    s.text(446, y, t['left'], at='start', size=15)
    return s


def digits(t, num):
    s = Sheet(700, 250)
    w = 46
    for x0, stones, value, name in ((40, [1, 4, 6, 4, 1], '14641', '11⁴'), (330, [1, 5, 10, 10, 5, 1], '161051', '11⁵')):
        for i, a in enumerate(stones):
            x = x0 + i * (w + 8)
            big = a > 9
            s.rect(x, 34, w, 36, ORANGE if big else SAND, ORANGE if big else GREY, r=6)
            s.text(x + w / 2, 58, a, '#fff' if big else INK, bold=big, size=17)
            s.arrow(x + w / 2, 76, x + w / 2, 150, GREY, 2)
            if big:
                s.arrow(x + w / 2 - 5, 100, x + w / 2 - w - 1, 142, ORANGE, 2.5)
            s.rect(x, 156, w, 40, BLUE, r=6, opacity=.16)
            s.text(x + w / 2, 183, value[i], bold=True, size=20)
        wide = len(stones) * (w + 8) - 8
        s.text(x0 + wide / 2, 228, f"{name} = {int(value) // 1000}\u2009{value[-3:]}", bold=True, size=18)
        s.text(x0, 24, f"{t['step']} {len(stones) - 1}", at='start', size=15)
    for i in (2, 3):
        s.text(330 + i * 54 + w / 2, 24, t['carry'], ORANGE, size=15, bold=True)
    return s


def balance(t, num):
    s = Sheet(700, 318)
    for k in range(5):
        x = 134 + 108 * k
        for j, c in enumerate(sorted(c for c in CREWS if len(c) == k)):
            s.cell(x - 40, 206 - 33 * j, 80, 29, c or t['empty'], BLUE if k % 2 == 0 else ORANGE, .25)
        s.text(x, 264, k, bold=True)
    s.rect(70, 238, 560, 8, INK, r=3)
    s.poly([(350, 270), (332, 298), (368, 298)], ORANGE)
    s.text(20, 24, t['size'] + ': 0, 1, 2, 3, 4', at='start', size=15)
    return s


def asked(t, num):
    s = Sheet(700, 290)
    for i, w in enumerate(('1', '3x', '3x²', 'x³')):
        s.rect(112 + 78 * i, 14, 58, 36, SAND, GREY, r=6)
        s.text(141 + 78 * i, 38, w, size=18, bold=True)
        if i:
            s.text(102 + 78 * i, 38, '+', size=18)
    s.text(432, 38, '=', size=18)
    s.text(452, 38, '(1 + x)³', at='start', size=18, bold=True)
    for r, (x, words) in enumerate(zip((1, -1, 2, 10), t['asks'], strict=True)):
        y, colour = 92 + 54 * r, (BLUE, ORANGE)[r % 2]
        s.rect(14, y - 25, 672, 46, colour, r=6, opacity=.1)
        s.text(28, y + 4, f'x = {x}'.replace('-', '−'), at='start', size=17, bold=True)
        for k, part in enumerate((1, 3, 3, 1)):
            s.text(141 + 78 * k, y + 4, abs(part * x ** k), size=18)
            if k:
                s.text(102 + 78 * k, y + 4, '−' if x < 0 and k % 2 else '+', size=18)
        s.text(432, y + 4, '=', size=18)
        s.text(452, y + 4, (1 + x) ** 3, colour, 'start', 18, bold=True)
        s.text(518, y + 4, words, at='start', size=15)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((brackets, pairs, early, digits, balance, asked), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
