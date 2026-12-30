"""The pictures of T1 3.3: the waiting goats, the halls by 4, the half product, the fold, the growing halls, two dials and the round of 2 in the hall of 23."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, PALE, SAND, Sheet, both
from sums import ROUND23, opens, upper

CAVE = runpy.run_path(str(Path(__file__).resolve().parent.parent/'cave.py'))
gunn, goat, gate, spot, chip = (CAVE[k] for k in ('gunn', 'goat', 'gate', 'spot', 'chip'))

TEXT = {
    'en': {
        'titles': ['Goats in front of the last gate of the hall of 7', 'Halls by the remainder after division by 4', 'The numbers 1 to 6 and 12 to 7 in two rows',
                   'The doubles of 1 to 6 are folded', 'Even numbers in the halls 3, 11 and 19', 'A dial with 4 places and a dial with 8 places',
                   'The powers of 2 in the hall of 23', 'The steps of the tale'],
        'hall': 'the hall of 7', 'grass': 'the meadow', 'left': 'leaves', 'four': 'by 4', 'lastopen': 'last gate open', 'lastshut': 'last gate shut', 'minus': 'minus',
        'prod': '1 · 2 · 3 · 4 · 5 · 6 = 720 ≡ 5', 'square': '5 · 5 = 25 ≡ −1', 'fold': 'fold', 'land': 'the doubles', 'low': 'lower half', 'up': 'upper half',
        'h': 'hall', 'folds': 'folds', 'last': 'last gate', 'two': 'gate 2', 'by4': 'p modulo 4', 'by8': 'p modulo 8', 'open': 'open', 'shut': 'shut', 'step': 'step',
        'back': 'back at 1', 'fact': '2047 = 23 · 89', 'times': 'each arrow: times 2', 'one': 'fold', 'many': 'folds',
        'road': [('The last gate', 'is half of the round even?'), ('By four', 'open for 1, shut for 3'), ('New primes', '4k + 1 has no end'),
                 ('The fold', 'each fold is a minus'), ('By eight', 'gate 2: open for 1 and 7'), ('A factor', '23 divides 2047')],
    },
    'vi': {
        'titles': ['Đàn dê trước cổng cuối của gian 7', 'Các gian xếp theo số dư khi chia cho 4', 'Các số từ 1 đến 6 và từ 12 về 7 trong hai hàng',
                   'Gấp các số sau khi nhân đôi', 'Các số chẵn trong gian 3, 11 và 19', 'Mặt đồng hồ 4 vạch và mặt đồng hồ 8 vạch',
                   'Các lũy thừa của 2 trong gian 23', 'Các bước của câu chuyện'],
        'hall': 'gian 7', 'grass': 'đồng cỏ', 'left': 'chia 4 dư', 'four': '', 'lastopen': 'cổng cuối mở', 'lastshut': 'cổng cuối đóng', 'minus': 'đổi dấu',
        'prod': '1 · 2 · 3 · 4 · 5 · 6 = 720 ≡ 5', 'square': '5 · 5 = 25 ≡ −1', 'fold': 'nếp gấp', 'land': 'các số nhân đôi', 'low': 'nửa dưới', 'up': 'nửa trên',
        'h': 'gian', 'folds': 'gấp', 'last': 'cổng cuối', 'two': 'cổng 2', 'by4': 'p modulo 4', 'by8': 'p modulo 8', 'open': 'mở', 'shut': 'đóng', 'step': 'bước',
        'back': 'trở về 1', 'fact': '2047 = 23 · 89', 'times': 'mỗi mũi tên: nhân 2', 'one': 'lần gấp', 'many': 'lần gấp',
        'road': [('Cổng cuối', 'nửa vòng có chẵn không?'), ('Chia cho bốn', 'dư 1 thì mở, dư 3 thì đóng'), ('Số nguyên tố mới', '4k + 1 không bao giờ hết'),
                 ('Nếp gấp', 'mỗi lần gấp một dấu trừ'), ('Chia cho tám', 'cổng 2 mở khi dư 1, 7'), ('Một ước', '23 là ước của 2047')],
    },
}


def waiting(t):
    s = Sheet(700, 290)
    s.rect(560, 60, 126, 206, '#dcebd3')
    for i in range(16):
        x = 566+i*7.6
        s.path(f'M{x:.1f} 266 q2 -18 {4 if i % 2 else -3} -30', stroke='#4d7c5a', width=2.4)
    s.text(622, 90, t['grass'], bold=True)
    s.line(14, 266, 686, 266, INK, 2)
    gate(s, 470, 140, 6, False, 86, 124)
    s.text(110, 44, t['hall'], bold=True)
    s.add(goat(420, 266, 1.1, 1), goat(330, 266, .95, 1, '#cbb497'), goat(246, 266, 1.0, 1, '#8f8172', True), goat(166, 266, .8, 1))
    s.add(gunn(80, 266, 1, 1, 10))
    return s


def byfour(t):
    s = Sheet(700, 190)
    for j, r in enumerate((1, 3)):
        y = 52+j*82
        s.text(20, y+6, f"{t['left']} {r} {t['four']}".strip(), at='start', bold=True)
        group = [p for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31) if p % 4 == r]
        for i, p in enumerate(group):
            chip(s, 178+i*62, y, p, opens(-1, p), 21, 18)
        s.text(178+len(group)*62-14, y+6, t['lastopen' if r == 1 else 'lastshut'], at='start')
    return s


def rows(t):
    s = Sheet(700, 230)
    for k in range(1, 7):
        x = 110+(k-1)*74
        s.cell(x, 26, 54, 42, k, BLUE, 1, '#fff', True)
        s.arrow(x+27, 72, x+27, 104, INK, 1.8)
        s.cell(x, 108, 54, 42, 13-k, SAND, 1, INK, True)
        s.text(x+27, 172, f'≡ −{k}', GREY, size=15)
    s.text(96, 94, t['minus'], at='end', size=15)
    s.text(230, 212, t['prod'], bold=True)
    s.text(520, 212, t['square'], bold=True)
    return s


def fold(t):
    s = Sheet(700, 290)
    x0, w, y = 38, 48, 176
    for k in range(1, 13):
        x = x0+(k-1)*w+(24 if k > 6 else 0)
        double = k % 2 == 0
        s.cell(x, y, 44, 40, k, (BLUE if k > 6 else PALE) if double else '#fff', 1, '#fff' if double and k > 6 else INK, double)
        s.rect(x, y, 44, 40, 'none', INK, 1.2, 4)
    mid = x0+6*w+10
    s.line(mid, 60, mid, 236, INK, 1.8, '6 5')
    s.text(mid, 48, t['fold'], bold=True)
    for k in upper(13):
        a, b = x0+(k-1)*w+46, x0+(12-k)*w+22
        s.path(f'M{a} {y-4} C{a} {y-30-(k-6)*17} {b} {y-30-(k-6)*17} {b} {y-10}', stroke=BLUE, width=2)
        s.poly([(b, y-2), (b-5, y-12), (b+5, y-12)], BLUE)
    s.text(x0+3*w, 262, t['low'])
    s.text(x0+9*w+24, 262, t['up'])
    s.rect(500, 26, 20, 18, PALE, INK, 1.2)
    s.rect(524, 26, 20, 18, BLUE, INK, 1.2)
    s.text(552, 41, t['land'], at='start', size=15)
    return s


def grow(t):
    s = Sheet(700, 230)
    for j, p in enumerate((3, 11, 19)):
        y = 44+j*62
        s.text(20, y+6, f"{t['h']} {p}", at='start', bold=True)
        for k in range(1, p):
            x = 104+(k-1)*28
            if k % 2:
                s.text(x, y+5, k, GREY, size=14)
            else:
                chip(s, x, y, k, k in upper(p), 13, 14)
        m = 104+(p/2-1)*28
        s.line(m, y-24, m, y+24, INK, 1.8, '5 4')
        n = len(upper(p))
        s.text(104+(p-1)*28-4, y+6, f"{n} {t['one'] if n == 1 else t['many']}", at='start', bold=True)
    return s


def dials(t):
    s = Sheet(700, 290)
    for cx, n, good, head, name in ((190, 4, (1,), 'last', 'by4'), (500, 8, (1, 7), 'two', 'by8')):
        s.text(cx, 30, t[head], bold=True)
        s.ring(cx, 160, 86, colour=GREY, dash=None)
        for k in range(n):
            x, y = spot(cx, 160, 86, k, n)
            if k % 2:
                chip(s, x, y, k, k in good, 19, 17)
            else:
                s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{SAND}"/>')
                s.text(x, y+5, k, GREY, size=14)
        s.text(cx, 165, t[name], size=15)
    chip(s, 318, 130, '', True, 9)
    s.text(334, 135, t['open'], at='start', size=15)
    chip(s, 318, 162, '', False, 9)
    s.text(334, 167, t['shut'], at='start', size=15)
    return s


def round23(t):
    s = Sheet(700, 170)
    for k, v in enumerate(ROUND23):
        x = 12+k*57.5
        ends = k in (0, 11)
        s.cell(x, 50, 40, 38, v, BLUE if ends else SAND, 1, '#fff' if ends else INK, ends)
        if k < 11:
            s.arrow(x+42, 69, x+55.5, 69, INK, 1.6, 6)
        s.text(x+20, 110, k, GREY, size=14)
    s.text(12, 30, t['times'], at='start', size=15)
    s.text(688, 30, t['back'], at='end', bold=True)
    s.text(12, 142, t['step'], GREY, at='start', size=14)
    s.text(688, 146, t['fact'], at='end', bold=True)
    return s


def draw(lang, t, num):
    for i, f in enumerate((waiting, byfour, rows, fold, grow, dials, round23)):
        f(t).save(f'{i+1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
