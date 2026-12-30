"""The eight pictures of A1 12.6: twenty-four arrows, the rule of the judge, the scores, the shares, three guesses, two turns and an unfair sheet."""
from math import cos, radians

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import CARTS, FIRST, GUESSES, LOPSIDED, ONES, SECOND, SHEET, at, mixed, score, times

SHELL = '#efe3c8'
TEXT = {
    'en': dict(
        c=',', before='before the pull', after='after the pull', x='x', ax='Ax', line='the line of x', along='along the line: 3', aside='to the side: does not count', score='score', angle='direction of the arrow, in degrees', win='winner', lose='last',
        first='share of (1, 1), counts 4', second='share of (1, −1), counts 2', wall='score', exact='exact swing', off='squares of the orange numbers:', turn=['turn axes 1 and 2', 'turn axes 1 and 3'], fair='symmetric', unfair='not symmetric', best='best score',
        boxes=[('The rule', 'only along your own line'), ('Shares', 'an average of the λ'), ('The winner', 'is an eigenvector'), ('Flat top', 'a rough guess is good'), ('At a right angle', 'the second winner'), ('Jacobi', 'turn until it is diagonal')],
        titles=['A circle with 24 arrows, and the oval that the matrix makes of it. The arrows to the upper right and to the lower right keep their lines',
                'The arrow (1, 0) goes to (3, 1). Its shadow on its own line has the length 3',
                'A wave: the score over the direction from 0 to 360 degrees. It is 4 at 45 and 225 degrees and 2 at 135 and 315 degrees',
                'Four bars in two colours. The arrow at 45 degrees has only the first colour and the score 4, the arrow at 135 degrees only the second and the score 2',
                'Three shapes for three carts: 1, 1, 1 with the score 0.667, then 2, 3, 2 with 0.588, and the exact one with 0.586',
                'Three matrices. The first has 2 on the diagonal and 1 elsewhere, the second has 3, 1, 2 and two numbers root of 2, and the third is diagonal with 4, 1, 1',
                'Two arrows (1, 1) with their results: (4, 4) on the same line, and (5, 1) beside the line',
                'The road from the rule over the shares, the winner, the flat top and the right angle to the method of Jacobi']),
    'vi': dict(
        c=';', before='trước khi kéo', after='sau khi kéo', x='x', ax='Ax', line='đường thẳng của x', along='dọc theo đường thẳng: 3', aside='lệch sang bên: không tính', score='điểm số', angle='hướng của mũi tên, tính bằng độ', win='thắng', lose='chót',
        first='phần theo (1; 1), tính 4 điểm', second='phần theo (1; −1), tính 2 điểm', wall='điểm số', exact='dao động thật', off='tổng bình phương các số màu cam:', turn=['xoay trục 1 và 2', 'xoay trục 1 và 3'], fair='đối xứng', unfair='không đối xứng', best='điểm số cao nhất',
        boxes=[('Luật chơi', 'chỉ tính dọc đường mình'), ('Các phần', 'trung bình của các λ'), ('Người thắng', 'là vector riêng'), ('Đỉnh bằng phẳng', 'đoán gần đúng là tốt'), ('Vuông góc', 'người về nhì'), ('Jacobi', 'xoay thành ma trận chéo')],
        titles=['Hình tròn với 24 mũi tên và hình bầu dục mà ma trận tạo ra. Mũi tên lên góc phải và mũi tên xuống góc phải giữ nguyên phương',
                'Mũi tên (1; 0) chạy đến (3; 1). Bóng trên đường thẳng của nó dài 3',
                'Đường lượn sóng: điểm số theo hướng từ 0 đến 360 độ. Bằng 4 tại 45 và 225 độ, bằng 2 tại 135 và 315 độ',
                'Bốn thanh hai màu. Mũi tên 45 độ chỉ có màu thứ nhất và được 4 điểm, mũi tên 135 độ chỉ có màu thứ hai và được 2 điểm',
                'Ba hình dạng cho ba chiếc xe: 1, 1, 1 được 0,667, rồi 2, 3, 2 được 0,588, và hình đúng được 0,586',
                'Ba ma trận. Ma trận đầu có số 2 trên đường chéo chính và số 1 ở các chỗ khác, ma trận thứ hai có 3, 1, 2 và hai số căn của 2, ma trận thứ ba là ma trận chéo 4, 1, 1',
                'Hai mũi tên (1; 1) và nơi chúng đến: (4; 4) trên cùng đường thẳng, và (5; 1) nằm ngoài đường thẳng',
                'Con đường từ luật chơi qua các phần, người thắng, đỉnh bằng phẳng và góc vuông đến phương pháp Jacobi']),
}
ROOT = {round(2 ** .5, 9): '√2'}


def clock(t, num):
    s = Sheet(700, 392)
    k, cy = 40, 214
    for cx, pull, word in ((130, False, t['before']), (460, True, t['after'])):
        s.text(cx, 26, word, bold=True)
        tips = [times(SHEET, at(15 * i)) if pull else at(15 * i) for i in range(24)]
        rim = [times(SHEET, at(3 * i)) if pull else at(3 * i) for i in range(121)]
        s.poly([(cx + k * x, cy - k * y) for x, y in rim], SHELL, '#a5744f', 2)
        for i, (x, y) in enumerate(tips):
            colour, width = (ORANGE, 4) if i in (3, 15) else (BLUE, 4) if i in (9, 21) else (GREY, 1.5)
            s.arrow(cx, cy, cx + k * x, cy - k * y, colour, width, head=9 if pull or width > 2 else 7)
    s.arrow(206, cy, 286, cy, INK, 3)
    s.text(246, cy - 14, 'A', bold=True, italic=True, size=18)
    return s


def rule(t, num):
    s = Sheet(700, 290)
    x0, y0, k = 90, 216, 130
    s.line(40, y0, 660, y0, GREY, 1.4, '7 5')
    s.text(660, y0 + 26, t['line'], '#555', 'end', size=15)
    s.arrow(x0, y0, x0 + 3 * k, y0 - k, BLUE, 3.5)
    s.arrow(x0, y0, x0 + k, y0, ORANGE, 5, head=14)
    s.line(x0 + 3 * k, y0 - k + 8, x0 + 3 * k, y0, GREY, 2, '4 5')
    s.path(f'M{x0 + 3 * k - 14} {y0}v-14h14', stroke=GREY, width=1.6)
    s.text(x0 + k / 2, y0 + 26, t['x'], ORANGE, bold=True, italic=True, size=20)
    s.text(x0 + 1.6 * k, y0 - .53 * k - 18, t['ax'], BLUE, bold=True, italic=True, size=20)
    s.text(x0 + 3 * k + 12, y0 - k + 2, f"(3{t['c']} 1)", at='start', bold=True)
    s.text(x0 + k, y0 + 26, f"(1{t['c']} 0)", bold=True)
    s.text(x0 + 3 * k + 12, y0 - k / 2 + 6, t['aside'], '#555', 'start', size=14)
    s.line(x0, y0 + 46, x0 + 3 * k, y0 + 46, INK, 1.6)
    for x in (x0, x0 + 3 * k):
        s.line(x, y0 + 40, x, y0 + 52, INK, 1.6)
    s.text(x0 + 1.5 * k, y0 + 66, t['along'], bold=True, size=15)
    return s


def wave(t, num):
    s = Sheet(700, 270)
    x0, y0, kx, ky = 60, 270, 1.66, 68

    def p(w, r):
        return x0 + kx * w, y0 - ky * r + 62
    for r in (2, 3, 4):
        s.line(*p(0, r), *p(360, r), PALE, 1.4)
        s.text(x0 - 12, p(0, r)[1] + 5, num(r), '#555', 'end', size=15)
    s.arrow(x0, p(0, 1.6)[1], x0, p(0, 4.5)[1], GREY, 1.4, head=8)
    s.arrow(x0, p(0, 1.6)[1], p(372, 0)[0], p(0, 1.6)[1], GREY, 1.4, head=8)
    s.text(x0 + 10, p(0, 4.5)[1] + 8, t['score'], '#555', 'start', size=14)
    for w in range(0, 361, 45):
        s.text(p(w, 0)[0], p(0, 1.6)[1] + 20, num(w), '#555', size=14)
    s.text(p(180, 0)[0], p(0, 1.6)[1] + 42, t['angle'], '#555', size=14)
    s.curve([p(w, score(SHEET, at(w))) for w in range(0, 361, 3)], INK, 2.6)
    for i in range(24):
        w = 15 * i
        special = w in (45, 225, 135, 315)
        s.dot(*p(w, score(SHEET, at(w))), ORANGE if w in (45, 225) else BLUE if special else GREY, 8 if special else 4)
    for w, word, colour, dy in ((45, t['win'], ORANGE, -16), (225, t['win'], ORANGE, -16), (135, t['lose'], BLUE, -16), (315, t['lose'], BLUE, -16)):
        s.text(p(w, 0)[0], p(w, score(SHEET, at(w)))[1] + dy, word, colour, bold=True)
    return s


def shares(t, num):
    s = Sheet(700, 296)
    x0, long = 150, 420
    for i, w in enumerate((45, 75, 0, 135)):
        y = 40 + 50 * i
        part = cos(radians(w - 45)) ** 2
        a, b = at(w)
        s.arrow(52 - 17 * a, y + 14 + 17 * b, 52 + 17 * a, y + 14 - 17 * b, INK, 2.4, head=9)
        s.text(136, y + 20, f'{num(w)}°', at='end', size=15)
        if part > .001:
            s.rect(x0, y, long * part, 28, ORANGE, r=2, opacity=.75)
            s.text(x0 + long * part / 2, y + 20, f'{num(100 * part, 0)} %', bold=True, size=15)
        if part < .999:
            s.rect(x0 + long * part, y, long * (1 - part), 28, BLUE, r=2, opacity=.6)
            s.text(x0 + long * (1 + part) / 2, y + 20, f'{num(100 - 100 * part, 0)} %', bold=True, size=15)
        s.text(630, y + 21, num(score(SHEET, at(w))), bold=True, size=19)
    s.text(630, 26, t['score'], '#555', size=15)
    for x, colour, opacity, words in ((40, ORANGE, .75, t['first']), (370, BLUE, .6, t['second'])):
        s.rect(x, 254, 18, 18, colour, r=2, opacity=opacity)
        s.text(x + 26, 268, words, at='start', size=15)
    return s


def guesses(t, num):
    s = Sheet(700, 236)
    names = [f"(1{t['c']} 1{t['c']} 1)", f"(2{t['c']} 3{t['c']} 2)", f"(1{t['c']} √2{t['c']} 1)"]
    for i, g in enumerate(GUESSES):
        x0, y0, colour = 20 + 232 * i, 144, ORANGE if i == 2 else BLUE
        s.text(x0 + 98, 28, names[i], bold=True, size=17)
        s.line(x0, y0, x0 + 196, y0, INK, 2)
        for x in (x0, x0 + 196):
            s.line(x, y0 - 78, x, y0, INK, 5)
        for j, v in enumerate(g):
            x, far = x0 + 38 + 52 * j, 40 * v / max(g)
            s.rect(x - 13, y0 - 26, 26, 18, '#fff', GREY, 1.3, 3)  # the place of rest
            s.rect(x - 13 + far, y0 - 26, 26, 18, '#a5744f', INK, 1.2, 3, opacity=.75)
            for side in (-7, 7):
                s.dot(x + far + side, y0 - 5, INK, 4)
            s.line(x, y0 - 62, x, y0 - 30, PALE, 1.5)
            s.arrow(x, y0 - 50, x + far, y0 - 50, colour, 4, head=10)
        s.text(x0 + 98, 184, t['score'] if i < 2 else f"{t['score']}, {t['exact']}", '#555', size=15)
        s.text(x0 + 98, 212, num(score(CARTS, g), 3), ORANGE if i == 2 else INK, bold=True, size=20)
    return s


def two_turns(t, num):
    s = Sheet(700, 268)
    for k, m in enumerate((ONES, FIRST, SECOND)):
        x, y = 24 + 250 * k, 56
        rows = [[ROOT.get(round(v, 9)) or num(round(v, 9)) for v in row] for row in m]
        s.matrix(x, y, rows, 46, 42, fill=lambda i, j, m=m: (BLUE, .28) if i == j else (ORANGE, .38) if abs(m[i][j]) > 1e-9 else ('#8d8d8d', .07))
        s.text(x + 74, 252, num(round(mixed(m), 6)), ORANGE, bold=True, size=20)
        if k < 2:
            s.arrow(x + 168, 124, x + 232, 124, INK, 2.6)
            s.text(x + 200, 28, t['turn'][k], '#555', size=14)
            s.line(x + 200, 36, x + 200, 112, PALE, 1.4)
    s.text(24, 222, t['off'], '#555', 'start', size=15)
    return s


def unfair(t, num):
    s = Sheet(700, 344)
    k = 50
    for x0, m, word in ((60, SHEET, t['fair']), (396, LOPSIDED, t['unfair'])):
        y0 = 270
        end = times(m, (1, 1))
        s.arrow(x0 - 26, y0, x0 + 278, y0, GREY, 1.3, head=8)
        s.arrow(x0, y0 + 26, x0, y0 - 228, GREY, 1.3, head=8)
        s.line(x0 - 18, y0 + 18, x0 + 4.4 * k, y0 - 4.4 * k, GREY, 1.4, '6 5')
        s.arrow(x0, y0, x0 + k * end[0], y0 - k * end[1], BLUE, 3.2)
        s.arrow(x0, y0, x0 + k, y0 - k, ORANGE, 5, head=14)
        s.text(x0 + 126, 22, word, bold=True)
        s.text(x0 + 32, y0 - k - 14, f"(1{t['c']} 1)", ORANGE, bold=True)
        s.text(x0 + k * end[0] + (12 if end[0] == end[1] else 0), y0 - k * end[1] + (22 if end[0] == end[1] else -14), f"({end[0]}{t['c']} {end[1]})", BLUE, 'start' if end[0] == end[1] else 'middle', bold=True)
        s.text(x0 + 126, 326, f"{t['best']}: {num(max(score(m, at(w)) for w in range(360)))}", size=15)
    return s


def road(t, num):
    s = Sheet(700, 216)
    s.road(t['boxes'])
    return s


def draw(lang, t, num):
    pictures = (clock, rule, wave, shares, guesses, two_turns, unfair, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
