"""The four pictures of the workshop of T1 Chapter 12: the wheel of the play, the walk of the raisin, the chains of the trick, and the twelve chapters on one dial."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import CHAINS, DIALS, EXAMPLE, reach

TEXT = {
    'en': dict(
        sum='21 = 2 · 9 + 3', here='two squares can stop here', gap='a gap', dial='dial of', tail='tail', loop='loop', none='no tail',
        ask=['what comes back?', 'what divides?', 'what is left over?'],
        chapters=['bells', 'dance', 'cave', 'two hills', 'office', 'two squares', 'gears', 'field', 'village', 'road', 'door', 'twelve locks'],
        titles=['The wheel of 9 with bright places 0, 1, 2, 4, 5, 7 and 8. The arrow points to 3, which is a gap',
                'Three dials. On 9 the walk is a loop of six places, on 10 it has a tail of one, on 12 it has a tail of two and a loop of two',
                'Two rows of numbers, 2, 8, 30, 112 and 3, 27, 240, 2,133, with the rule how each comes from the two before it',
                'A dial with twelve places, one for each chapter, and three questions in the middle']),
    'vi': dict(
        sum='21 = 2 · 9 + 3', here='hai bình phương đến được', gap='khe hở', dial='mặt số', tail='đuôi', loop='vòng', none='không có đuôi',
        ask=['cái gì quay về?', 'số nào là ước?', 'còn dư bao nhiêu?'],
        chapters=['chuông', 'trường nhảy', 'hang', 'hai ngọn đồi', 'hồ sơ', 'hai hình vuông', 'bánh răng', 'thửa ruộng', 'ngôi làng', 'con đường', 'cánh cửa', 'mười hai ổ khóa'],
        titles=['Bánh xe 9 với các chỗ sáng 0, 1, 2, 4, 5, 7, 8. Mũi tên chỉ vào số 3, là một khe hở',
                'Ba mặt số. Trên mặt số 9 đường đi là một vòng sáu chỗ, trên mặt số 10 có đuôi dài một, trên mặt số 12 có đuôi dài hai và vòng dài hai',
                'Hai hàng số 2, 8, 30, 112 và 3, 27, 240, 2133, kèm quy tắc tính mỗi số từ hai số trước nó',
                'Mặt số mười hai chỗ, mỗi chương một chỗ, và ba câu hỏi ở giữa']),
}


def spot(cx, cy, r, v, m):
    return cx + r * sin(2 * pi * v / m), cy - r * cos(2 * pi * v / m)


def bead(s, x, y, v, fill, edge, r=18, width=2, colour=INK):
    s.dot(x, y, edge, r)
    s.dot(x, y, fill, r - width)
    s.text(x, y + 6, v, colour, bold=True, size=17)


def wheel(t, num):
    s, cx, cy, r = Sheet(700, 292), 190, 146, 108
    k, count, n, m = EXAMPLE
    ok = reach(k, count, m)
    s.ring(cx, cy, r, r, GREY, 2, dash='')
    s.arrow(*spot(cx, cy, 16, n % m, m), *spot(cx, cy, r - 24, n % m, m), BLUE, 4)
    s.dot(cx, cy, INK, 6)
    for v in range(m):
        lit = v in ok
        bead(s, *spot(cx, cy, r, v, m), v, '#f4c08e' if lit else '#fff', BLUE if v == n % m else ORANGE if lit else GREY, 21, 4 if v == n % m else 2, INK if lit else GREY)
    s.text(370, 92, t['sum'], BLUE, at='start', size=19, bold=True)
    s.dot(382, 140, ORANGE, 12)
    s.dot(382, 140, '#f4c08e', 10)
    s.text(404, 146, t['here'], at='start', size=17)
    s.dot(382, 180, GREY, 12)
    s.dot(382, 180, '#fff', 10)
    s.text(404, 186, t['gap'], at='start', size=17)
    return s


def raisins(t, num):
    s, r = Sheet(700, 292), 88
    for i, m in enumerate((9, 10, 12)):
        cx, cy, (seen, tail, loop) = 118 + 232 * i, 118, DIALS[m]
        s.ring(cx, cy, r, r, GREY, 1.5, dash='')
        for a, b in zip(seen, seen[1:] + [seen[tail]], strict=True):
            (x, y), (u, v) = spot(cx, cy, r, a, m), spot(cx, cy, r, b, m)
            k = 18 / ((u - x)**2 + (v - y)**2)**.5
            colour = BLUE if seen.index(a) < tail else ORANGE
            # the two arrows of a loop of two lie side by side
            dx, dy = ((v - y) * k * .32, -(u - x) * k * .32) if loop == 2 and seen.index(a) >= tail else (0, 0)
            s.arrow(x + (u - x) * k + dx, y + (v - y) * k + dy, u - (u - x) * k + dx, v - (v - y) * k + dy, colour, 2.5, head=10)
        for v in range(m):
            here = v in seen
            on_tail = here and seen.index(v) < tail
            bead(s, *spot(cx, cy, r, v, m), v, '#c9d8f5' if on_tail else '#f4c08e' if here else '#fff', BLUE if on_tail else ORANGE if here else GREY, 16, 2, INK if here else GREY)
        s.text(cx, 248, f"{t['dial']} {m}", size=17, bold=True)
        s.text(cx, 276, (f"{t['tail']} {tail}, " if tail else f"{t['none']}, ") + f"{t['loop']} {loop}", size=16)
    return s


def chains(t, num):
    s = Sheet(700, 246)
    for i, k in enumerate((2, 3)):
        y, row = 40 + 112 * i, CHAINS[k][:4]
        s.text(40, y + 30, f"k = {k}", at='start', size=18, bold=True)
        for j, v in enumerate(row):
            x = 130 + 142 * j
            s.cell(x, y, 92, 46, v if t is TEXT['vi'] else f'{v:,}', ORANGE if j == 0 else BLUE, .4 if j == 0 else .14, bold=True)
            if j < 3:
                s.arrow(x + 97, y + 23, x + 137, y + 23, INK, 2)
        for j in (2, 3):
            s.text(130 + 142 * j + 46, y + 70, f'{k * k} · {row[j - 1]} − {row[j - 2]}', size=16)
        s.text(130 + 142 + 46, y + 70, f'{k * k} · {k} − 0', size=16)
    return s


def volume(t, num):
    s, cx, cy = Sheet(700, 404), 350, 202
    s.ring(cx, cy, 214, 150, GREY, 2, dash='')
    for i, words in enumerate(t['chapters']):
        a = 2 * pi * (i + 1) / 12
        x, y = cx + 214 * sin(a), cy - 150 * cos(a)
        bead(s, x, y, i + 1, '#f4c08e', ORANGE, 19)
        if i in (5, 11):
            s.text(x, y + (42 if i == 5 else -28), words, size=16)
        else:
            s.text(x + (28 if i < 5 else -28), y + 6 + (-12 if i in (0, 10) else 12 if i in (4, 6) else 0), words, at='start' if i < 5 else 'end', size=16)
    s.rect(cx - 112, cy - 58, 224, 116, PALE, INK, 1.2, r=14)
    for k, words in enumerate(t['ask']):
        s.text(cx, cy - 24 + 32 * k, words, size=18, bold=True)
    return s


def draw(lang, t, num):
    pictures = (wheel, raisins, chains, volume)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
