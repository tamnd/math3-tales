"""The pictures of D1 14.5, drawn from the paintings in sums.py."""
from itertools import combinations

from sheet import BLUE, GREY, INK, Sheet, both
from sums import HOOKS, THREE, TWO

RED, PURPLE = '#c2362b', '#7a4fa3'
LOOK = {'r': (RED, ''), 'b': (BLUE, '7 6'), 'p': (PURPLE, '1 7'), '': (GREY, '')}
TEXT = {
    'en': dict(
        spoon='{} spoonfuls', spoon1='1 spoonful', trap='a sum trap', twice='a trap with a second helping', none='no colour left', red5='red: 1 + 4 = 5', blue5='blue: 2 + 3 = 5',
        rims=['red', 'blue', 'purple'], hook='hook', dist='{} hooks', who=['the botanist', 'the dentist', 'the engraver'], trio='hooks {}, {} and {}', red='three red plates',
        road=[('Coloured plates', 'avoid a, b and a + b'), ('Two colours', 'four plates, not five'), ('Hang up the coats', 'distances are plates'),
              ('Force a trio', '6 or 17 guests'), ('Trio is a trap', 'a short and a short: a long'), ('Always an end', 'for each number of colours')],
        titles=['Plates 1, 3 and 4 with the same rim, and plates 1, 1 and 2 with the same rim', 'Plates 1 red, 2 blue, 3 blue, 4 red, and plate 5 without a colour',
                'Thirteen plates with three kinds of rims, and bows between plates with the sum 14', 'Guests at the hooks 2, 6 and 9 with the distances 4, 3 and 7',
                'Six guests at six hooks, with the red trio 1, 2, 6 on the left and the red trio 1, 5, 6 on the right', 'Six steps from the plates to the hooks and back']),
    'vi': dict(
        spoon='{} thìa', spoon1='1 thìa', trap='một cái bẫy cộng', twice='bẫy của người xin thêm', none='không còn màu nào', red5='đỏ: 1 + 4 = 5', blue5='xanh: 2 + 3 = 5',
        rims=['đỏ', 'xanh', 'tím'], hook='móc', dist='{} móc', who=['nhà thực vật học', 'ông nha sĩ', 'bà thợ khắc'], trio='móc {}, {} và {}', red='ba đĩa đỏ',
        road=[('Đĩa có viền màu', 'tránh a, b và a + b'), ('Hai màu', 'bốn đĩa, không phải năm'), ('Treo áo lên móc', 'khoảng cách là số đĩa'),
              ('Buộc phải có bộ ba', '6 hoặc 17 khách'), ('Bộ ba là cái bẫy', 'ngắn cộng ngắn bằng dài'), ('Luôn phải dừng', 'với mọi số màu')],
        titles=['Các đĩa 1, 3 và 4 có viền giống nhau, và các đĩa 1, 1 và 2 có viền giống nhau', 'Đĩa 1 đỏ, đĩa 2 xanh, đĩa 3 xanh, đĩa 4 đỏ, và đĩa 5 chưa có màu',
                'Mười ba đĩa với ba loại viền, và các đường cong nối hai đĩa có tổng 14', 'Các vị khách ở móc 2, 6 và 9, khoảng cách 4, 3 và 7',
                'Sáu vị khách ở sáu móc, bên trái là bộ ba đỏ 1, 2, 6, bên phải là bộ ba đỏ 1, 5, 6', 'Sáu bước từ đĩa ra móc áo rồi trở lại']),
}


def plate(s, x, y, n, rim, r=30):
    c, dash = LOOK[rim]
    s.path(f'M{x - r} {y} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0', fill='#fff', stroke=c, width=4.5, extra=f' stroke-dasharray="{dash}" stroke-linecap="round"' if dash else '')
    s.text(x, y + 6, n, bold=True, size=18)


def traps(t):
    s = Sheet(700, 300)
    for y, (a, b, c), word in ((60, (1, 3, 4), t['trap']), (200, (1, 1, 2), t['twice'])):
        for x, n in ((110, a), (250, b), (390, c)):
            plate(s, x, y, n, 'r')
            s.text(x, y + 56, t['spoon1'] if n == 1 else t['spoon'].format(n), size=15)
        s.text(180, y + 8, '+', size=26, bold=True)
        s.text(320, y + 8, '=', size=26, bold=True)
        s.text(450, y + 6, word, at='start', bold=True)
    return s


def chain(t):
    s = Sheet(700, 230)
    for i in range(5):
        plate(s, 90 + 130 * i, 80, i + 1, TWO.get(i + 1, ''), 38)
        word = t['rims'][{'r': 0, 'b': 1}[TWO[i + 1]]] if i < 4 else t['none']
        s.text(90 + 130 * i, 146, word, bold=True, size=15)
    s.text(610, 172, t['red5'], size=15)
    s.text(610, 194, t['blue5'], size=15)
    for x, y, words in ((220, 172, '1 + 1 = 2'), (480, 172, '2 + 2 = 4'), (350, 172, '1 + 3 = 4')):
        s.text(x, y, words, size=15)
    return s


def thirteen(t):
    s, rim = Sheet(700, 330), {n: c for c, some in THREE.items() for n in some}
    at = {n: 41 + 47.5 * (n - 1) for n in range(1, 15)}
    for a in range(1, 7):
        b, c = 14 - a, LOOK[rim[a]]
        x1, x2, up = at[a], at[b], 165 - 19 - 4
        r = (x2 - x1) / 2
        s.path(f'M{x1} {up} A{r} {r * .42} 0 0 1 {x2} {up}', stroke=c[0], width=2.5, extra=f' stroke-dasharray="{c[1]}" stroke-linecap="round"' if c[1] else '')
        assert rim[a] == rim[b]
    for n, x in at.items():
        plate(s, x, 165, n, rim.get(n, ''), 19)
    for i, (c, some) in enumerate(THREE.items()):
        y = 228 + 34 * i
        s.line(110, y - 5, 160, y - 5, LOOK[c][0], 4, LOOK[c][1])
        s.text(176, y, t['rims'][i], at='start', bold=True)
        s.text(270, y, ', '.join(map(str, some)), at='start')
    s.text(at[14], 212, '?', bold=True, size=20)
    return s


def hooks(t):
    s, rim = Sheet(700, 300), {n: c for c, some in THREE.items() for n in some}
    at = {n: 70 + 62 * (n - 1) for n in range(1, 11)}
    s.line(30, 176, 670, 176, INK, 4)
    for n, x in at.items():
        s.path(f'M{x} 176 v12 a6 6 0 0 0 12 0', stroke=INK, width=2.5)
        s.text(x, 214, n, INK if n in HOOKS else GREY, bold=n in HOOKS)
    for p, q in combinations(HOOKS, 2):
        c, dash = LOOK[rim[q - p]]
        r = (at[q] - at[p]) / 2
        if q - p == 7:
            s.path(f'M{at[p]} 160 A{r} {110} 0 0 1 {at[q]} 160', stroke=c, width=3.8, extra=f' stroke-dasharray="{dash}" stroke-linecap="round"')
            s.text((at[p] + at[q]) / 2, 38, t['dist'].format(q - p), bold=True)
        else:
            s.path(f'M{at[p]} 160 A{r} {46} 0 0 1 {at[q]} 160', stroke=c, width=3.2, extra=f' stroke-dasharray="{dash}" stroke-linecap="round"' if dash else '')
            s.text((at[p] + at[q]) / 2, 102, t['dist'].format(q - p), bold=True)
    for n, letter, word in zip(HOOKS, 'BDE', t['who'], strict=True):
        s.dot(at[n], 160, INK, 13, letter)
        s.text(at[n], 248, word, size=15)
    s.text(350, 284, '4 + 3 = 7', bold=True)
    return s


def six(t):
    s, rim = Sheet(700, 360), TWO | {5: 'r'}
    for x0, trio in ((50, (1, 2, 6)), (400, (1, 5, 6))):
        at = {n: x0 + 50 * (n - 1) for n in range(1, 7)}
        s.line(x0 - 26, 160, x0 + 276, 160, INK, 4)
        for n, x in at.items():
            s.path(f'M{x} 160 v12 a6 6 0 0 0 12 0', stroke=INK, width=2.5)
            s.text(x, 198, n, INK if n in trio else GREY, bold=n in trio)
        for p, q in combinations(trio, 2):
            assert rim[q - p] == 'r'
            r, high = (at[q] - at[p]) / 2, {1: 24, 4: 50, 5: 104}[q - p]
            s.path(f'M{at[p]} 144 A{r} {high} 0 0 1 {at[q]} 144', stroke=RED, width=3.4)
            s.text((at[p] + at[q]) / 2, 144 - high - 9, q - p, bold=True)
        for n, x in at.items():
            s.dot(x, 144, INK if n in trio else GREY, 12, n)
        s.text(x0 + 125, 228, t['trio'].format(*trio), bold=True)
    for i, n in enumerate((1, 4, 5)):
        plate(s, 200 + 90 * i, 292, n, rim[n], 26)
    s.text(245, 300, '+', bold=True, size=22)
    s.text(335, 300, '=', bold=True, size=22)
    s.text(430, 298, t['red'], at='start', bold=True)
    return s


def draw(lang, t, num):
    road = Sheet(700, 206)
    road.road(t['road'])
    for i, s in enumerate((traps(t), chain(t), thirteen(t), hooks(t), six(t), road)):
        s.save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
