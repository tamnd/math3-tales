"""The seven pictures of P1 9.2."""
import runpy
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import STAY, THREE_DICE, TWO_DAYS, TWO_DICE, UMBRELLAS

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-gf-pgf') / 'figs.py'))
hanger, cupboard, power, ARCHIVIST = ONE['hanger'], ONE['cupboard'], ONE['power'], ONE['ARCHIVIST']
TEXT = {
    'en': dict(
        plate='two dice behind the plate', first='first pull: 4', book='the register', monday='Monday', tuesday='Tuesday', sum='sum',
        times='×', gives='gives', chance='chance', ways='ways', dial='sum on the dial', three='sum of three dice', of='of 216',
        two='two independent days', same='the same umbrellas twice', total='sum of the two entries', total3='sum 3', plane='G(s)',
        road=[('Two tickets', 'chances multiply'), ('Their pegs', 'exponents add'), ('Two hangers', 'multiply: hanger of the sum'),
              ('n equal terms', 'the power G(s)ⁿ'), ('Two Poisson counts', 'the means add'), ('Not independent', 'no product')],
        titles=['Alice, Oliver and the archivist before the cupboard. The hand of the dial points at 4',
                'A square of sixteen cells with the products of the chances. The four cells with the sum 3 are joined by an orange line',
                'Two hangers with the tickets 0.2, 0.4, 0.1 and 0.3, and below them a hanger with seven tickets for the sums 0 to 6',
                'Blocks in columns for the sums 2 to 12: 1, 2, 3, 4, 5, 6, 5, 4, 3, 2 and 1 blocks',
                'Bars for the sums 3 to 18 of three dice. The bar at 9 has the height 25, and the bars at 10 and 11 have the height 27',
                'Bars for the sums 0 to 6. The copied count has bars at 0, 2, 4 and 6 only',
                'Six boxes: two tickets, their pegs, two hangers, n equal terms, two Poisson counts, not independent']),
    'vi': dict(
        plate='hai con xúc xắc ở sau tấm sắt', first='lần kéo đầu: 4', book='cuốn sổ', monday='thứ Hai', tuesday='thứ Ba', sum='tổng',
        times='×', gives='ra', chance='xác suất', ways='số cách', dial='tổng trên mặt đồng hồ', three='tổng của ba con xúc xắc', of='trên 216',
        two='hai ngày độc lập', same='cùng những chiếc ô, đếm hai lần', total='tổng của hai lần ghi', total3='tổng 3', plane='G(s)',
        road=[('Hai tấm thẻ', 'nhân hai xác suất'), ('Hai chiếc mấu', 'cộng hai số mũ'), ('Hai móc áo', 'nhân: móc áo của tổng'),
              ('n số hạng như nhau', 'lũy thừa G(s)ⁿ'), ('Hai biến Poisson', 'cộng hai kỳ vọng'), ('Không độc lập', 'không được nhân')],
        titles=['Alice, Oliver và ông giữ kho đứng trước chiếc tủ. Kim đồng hồ chỉ số 4',
                'Hình vuông mười sáu ô ghi tích các xác suất. Bốn ô có tổng 3 nối với nhau bằng đường màu cam',
                'Hai móc áo có các thẻ 0,2; 0,4; 0,1; 0,3, và bên dưới là một móc áo có bảy thẻ cho các tổng từ 0 đến 6',
                'Các khối xếp thành cột cho tổng 2 đến 12: 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 khối',
                'Các cột cho tổng 3 đến 18 của ba con xúc xắc. Cột 9 cao 25, cột 10 và cột 11 cao 27',
                'Các cột cho tổng 0 đến 6. Trường hợp đếm hai lần chỉ có cột ở 0, 2, 4 và 6',
                'Sáu ô: hai tấm thẻ, hai chiếc mấu, hai móc áo, n số hạng như nhau, hai biến Poisson, không độc lập']),
}


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 290, '#f1efe8')
    s.rect(0, 290, 700, 40, '#d9d2c2')
    cupboard(s, 270, 50, 160, 240, 4)
    s.text(350, 32, t['plate'], size=15)
    s.text(446, 130, t['first'], at='start', size=15, bold=True)
    s.add(kit.person('alice', 232, 292, .95, 1, 20), kit.person('oliver', 164, 292, .95, 1))
    s.rect(520, 226, 130, 64, '#8a6a42', INK, 2)
    s.poly([(538, 226), (584, 220), (584, 200), (538, 206)], '#fff', INK, 1.5)
    s.poly([(584, 220), (630, 226), (630, 206), (584, 200)], '#fff', INK, 1.5)
    s.text(585, 262, t['book'], '#fff', size=14)
    s.add(kit.person(ARCHIVIST, 676, 292, 1, -1))
    s.save('01', lang, next(names))

    s = Sheet(700, 296)
    p = [float(c) for c in UMBRELLAS]
    x0, y0, w, h = 210, 70, 96, 52
    for i in range(4):
        for j in range(4):
            on = i + j == 3
            s.rect(x0 + w * j, y0 + h * i, w - 5, h - 5, ORANGE if on else BLUE, r=4, opacity=.28 if on else .06 + .05 * ((i + j) % 2))
    for total in range(1, 6):
        a, b = max(0, total - 3), min(3, total)
        s.line(x0 + w * (b + .92), y0 + h * (a + .02), x0 + w * (a + .02), y0 + h * (b + .92), ORANGE if total == 3 else GREY, 3 if total == 3 else 1.2, '' if total == 3 else '5 5')
    for i in range(4):
        s.text(x0 - 16, y0 + h * i + 30, i, at='end', bold=True)
        s.text(x0 + w * i + w / 2 - 2, y0 - 10, i, bold=True)
        for j in range(4):
            x, y = x0 + w * j + w / 2 - 2.5, y0 + h * i + h / 2 - 2.5
            s.rect(x - 24, y - 13, 48, 26, '#fff', r=6)
            s.text(x, y + 6, num(p[i] * p[j], 2), bold=i + j == 3)
    s.text(x0 + 2 * w, 30, t['tuesday'], size=15)
    s.text(x0 - 40, y0 + 2 * h + 4, t['monday'], at='end', size=15)
    s.text(x0 + 4 * w + 14, y0 + 20, t['total3'], at='start', bold=True)
    s.save('02', lang, next(names))

    s = Sheet(700, 342)
    small = [num(float(c)) for c in UMBRELLAS]
    hanger(s, 175, 16, 300, small, [power(k) for k in range(4)], tw=50, high=36, drop=10, size=15)
    s.text(350, 104, t['times'], size=30, bold=True)
    hanger(s, 525, 16, 300, small, [power(k) for k in range(4)], tw=50, high=36, drop=10, size=15)
    s.arrow(350, 146, 350, 178, ORANGE, 4, head=14)
    hanger(s, 350, 192, 560, [num(float(c), 2) for c in TWO_DAYS], [power(k) for k in range(7)], tw=56, high=40, drop=10, colour=ORANGE, size=15)
    s.save('03', lang, next(names))

    s = Sheet(700, 300)
    for k in range(2, 13):
        x, n = 70 + 46 * (k - 1), int(36 * TWO_DICE[k])
        for i in range(n):
            s.rect(x + 2, 236 - 33 * (i + 1), 42, 30, ORANGE if k == 7 else BLUE, r=3, opacity=.75)
        s.text(x + 23, 236 - 33 * n - 6, n, bold=True)
        s.text(x + 23, 258, k)
    s.line(104, 238, 632, 238, GREY, 1.5)
    s.text(368, 286, t['dial'], size=15)
    s.text(100, 40, t['ways'], size=15)
    s.save('04', lang, next(names))

    s = Sheet(700, 300)
    for k in range(3, 19):
        x, n = 60 + 37 * (k - 3), int(216 * THREE_DICE[k])
        on = k in (9, 10)
        s.rect(x + 3, 236 - 7 * n, 31, 7 * n, ORANGE if on else BLUE, opacity=.8)
        s.text(x + 18.5, 236 - 7 * n - 6, n, bold=on, size=15)
        s.text(x + 18.5, 258, k, size=15, bold=on)
    s.line(56, 237, 656, 237, GREY, 1.5)
    s.text(356, 286, t['three'], size=15)
    s.text(60, 40, f"{t['ways']} {t['of']}", at='start', size=15)
    s.save('05', lang, next(names))

    s = Sheet(700, 330)
    base = 250
    for v in (.1, .2, .3, .4):
        s.line(90, base - 480 * v, 670, base - 480 * v, PALE, 1)
        s.text(80, base - 480 * v + 5, num(v), GREY, at='end', size=14)
    for k in range(7):
        x = 134 + 80 * k
        for dx, law, colour in ((-31, TWO_DAYS, BLUE), (1, STAY, ORANGE)):
            v = float(law[k])
            if v:
                s.rect(x + dx, base - 480 * v, 30, 480 * v, colour, opacity=.85)
        s.text(x, base + 22, k)
    s.line(90, base, 670, base, GREY, 1.5)
    s.text(380, base + 46, t['total'], size=15)
    s.text(80, 38, t['chance'], size=15)
    s.rect(420, 12, 16, 16, BLUE)
    s.text(444, 26, t['two'], at='start', size=15)
    s.rect(420, 38, 16, 16, ORANGE)
    s.text(444, 52, t['same'], at='start', size=15)
    s.save('06', lang, next(names))

    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    s.save('07', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
