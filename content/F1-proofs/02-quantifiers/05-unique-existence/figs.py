"""The seven pictures of F1 2.5: none, one or more, the 64 cuts, two names at door 7 and at door 12, three streets, three equations, and what lies on what."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import CUTS, SEVEN, SHOP, opening

STREET = runpy.run_path(str(Path(__file__).parents[1] / 'street.py'))
door, key, planks = (STREET[k] for k in ('door', 'key', 'planks'))
TEXT = {
    'en': dict(
        cases=['none', 'exactly one', 'more than one'], tested='tried: 20', right='opens door 7: 1', empty='not tried: 43', lock='lock of door {}', wants='wants', any_='does not check', tooth=['tooth 1', 'tooth 2', 'tooth 3'],
        same='the same', may='may differ', one='b = c', stuck='b = c does not follow', letter='No. 7', streets=['nobody gets it', 'one door, one letter', 'which of the two?'],
        lines=['x² = -1', '2x + 1 = 7', 'x² = 4'], found=['none', 'one', 'two'],
        planks=[[(20, 660, 'Exactly one: "the" key to door 7', '')], [(20, 330, 'At least one', 'the key turns'), (350, 330, 'At most one', 'let there be two: b = c')],
                [(20, 330, 'There is', 'show a witness'), (350, 330, 'For all b and all c', 'both are arbitrary')]],
        titles=['Three doors. Under the painted door there is no key, under door 7 there is the key 3-1-4, and under door 12 there are four keys',
                'A field of 8 by 8 cuts. 20 of them are crossed out, one is marked as the right one, and 43 are empty',
                'The keys b and c one above the other, and between them what the lock of door 7 wants: 3, 1 and 4. All three teeth are the same',
                'The keys b and c one above the other at the lock of door 12. Teeth 2 and 3 are the same, tooth 1 may differ',
                'Three streets with three doors each. The first has no number 7, the second has one, and the third has two',
                'Three number lines from -4 to 4. No point for x² = -1, the point 3 for 2x + 1 = 7, and the points -2 and 2 for x² = 4',
                'Planks: at the bottom there is, and for all b and c. On them at least one and at most one. On top exactly one']),
    'vi': dict(
        cases=['không có', 'có một và chỉ một', 'có nhiều hơn một'], tested='đã thử: 20', right='mở được cửa 7: 1', empty='chưa thử: 43', lock='ổ khóa cửa {}', wants='đòi', any_='không kiểm tra', tooth=['răng 1', 'răng 2', 'răng 3'],
        same='giống nhau', may='có thể khác', one='b = c', stuck='không suy ra được b = c', letter='Số 7', streets=['không ai nhận', 'một cửa, một lá thư', 'cửa nào trong hai?'],
        lines=['x² = -1', '2x + 1 = 7', 'x² = 4'], found=['không có', 'một', 'hai'],
        planks=[[(20, 660, 'Có một và chỉ một chiếc chìa', '')], [(20, 330, 'Có ít nhất một', 'chiếc chìa xoay được'), (350, 330, 'Có nhiều nhất một', 'cứ cho là có hai: b = c')],
                [(20, 330, 'Tồn tại', 'đưa ra một vật chứng'), (350, 330, 'Với mọi b và mọi c', 'cả hai đều tùy ý')]],
        titles=['Ba cánh cửa. Dưới cửa vẽ không có chìa nào, dưới cửa 7 có chìa 3-1-4, dưới cửa 12 có bốn chiếc chìa',
                'Bảng 8 nhân 8 kiểu răng. 20 ô bị gạch chéo, một ô là kiểu mở được, 43 ô trống',
                'Chìa b và chìa c, một chiếc trên một chiếc dưới, ở giữa là điều ổ khóa cửa 7 đòi: 3, 1 và 4. Cả ba răng giống nhau',
                'Chìa b và chìa c ở ổ khóa cửa 12. Răng 2 và răng 3 giống nhau, răng 1 có thể khác',
                'Ba con phố, mỗi phố ba cửa. Phố đầu không có số 7, phố giữa có một, phố cuối có hai',
                'Ba trục số từ -4 đến 4. Không có điểm nào cho x² = -1, điểm 3 cho 2x + 1 = 7, hai điểm -2 và 2 cho x² = 4',
                'Những tấm ván: dưới cùng là tồn tại, và với mọi b, c. Trên đó là có ít nhất một và có nhiều nhất một. Trên cùng là có một và chỉ một']),
}


def cases(t):
    s = Sheet(700, 396)
    for i, (lock, name) in enumerate((('', ''), ('7', '7'), ('12', '12'))):
        x = 120 + i * 230
        s.text(x, 28, t['cases'][i], ORANGE if i == 1 else INK, bold=True)
        door(s, x - 32, 44, 64, 104, name, painted=not lock)
        found = opening(lock) if lock else []
        for j, cut in enumerate(found):
            key(s, x - 56, 184 + 52 * j, cut, tall=6)
            s.text(x + 64, 190 + 52 * j, '-'.join(map(str, cut)), at='start', size=14)
        if not found:
            s.rect(x - 62, 164, 124, 44, '#fff', GREY, 1.5, r=6)
            s.text(x, 192, 0, GREY, bold=True, size=18)
    for x in (235, 465):
        s.line(x, 20, x, 380, PALE, 2)
    return s


def field(t):
    s = Sheet(700, 372)
    for i, cut in enumerate(CUTS):
        x, y = 24 + i % 8 * 50, 18 + i // 8 * 42
        right, tried = cut == SEVEN, cut in SHOP
        s.rect(x, y, 48, 40, '#fbdcc0' if right else '#e6ecf2' if tried else '#fff', ORANGE if right else GREY, 3 if right else 1.2, r=3)
        s.text(x + 24, y + 25, '-'.join(map(str, cut)), INK if right or not tried else GREY, bold=right, size=14)
        if tried:
            s.line(x + 5, y + 35, x + 43, y + 5, BLUE, 2.6)
    for y, fill, edge, words in ((90, '#e6ecf2', GREY, t['tested']), (160, '#fbdcc0', ORANGE, t['right']), (230, '#fff', GREY, t['empty'])):
        s.rect(452, y, 40, 34, fill, edge, 3 if edge == ORANGE else 1.2, r=3)
        if words == t['tested']:
            s.line(457, y + 29, 487, y + 5, BLUE, 2.6)
        s.text(506, y + 23, words, at='start', bold=True)
    return s


def names(t, number, wants, b, c, end):
    s = Sheet(700, 372)
    for y, cut, name in ((44, b, 'b'), (268, c, 'c')):
        s.ring(82, y, 24, colour='#c79a2b', width=9, dash='')
        s.rect(106, y - 7, 394, 14, '#c79a2b')
        s.text(82, y + 6, name, italic=True, bold=True, size=18)
        for i, h in enumerate(cut):
            x = 190 + 110 * i
            free = wants[i] is None
            s.rect(x, y + 6, 66, h * 13, ORANGE if free else '#c79a2b')
            s.text(x + 33, y + 6 + h * 13 + 19, h, bold=True)
    s.rect(20, 142, 480, 66, '#e9edf1', INK, 1.8, r=8)
    s.text(96, 170, t['lock'].format(number), size=15, bold=True)
    s.text(96, 192, t['wants'], size=14)
    for i, w in enumerate(wants):
        x = 223 + 110 * i
        s.text(x, 166, t['tooth'][i], size=14)
        if w is None:
            s.text(x, 193, t['any_'], ORANGE, size=14, bold=True)
        else:
            s.text(x, 195, w, bold=True, size=20)
        s.text(520, 114 + 40 * i + 24, f'{t["tooth"][i]}:', at='start', size=15)
        s.text(582, 114 + 40 * i + 24, t['may'] if w is None else t['same'], ORANGE if w is None else BLUE, at='start', size=15, bold=True)
    s.text(604, 268, end if len(end) < 8 else '', bold=True, size=24, italic=True)
    if len(end) >= 8:
        s.text(604, 268, end, ORANGE, bold=True, size=14)
    return s


def seven(t):
    return names(t, 7, (3, 1, 4), SEVEN, SEVEN, t['one'])


def twelve(t):
    return names(t, 12, (None, 3, 1), (1, 3, 1), (2, 3, 1), t['stuck'])


def streets(t):
    s = Sheet(700, 270)
    for i, numbers in enumerate(((5, 6, 8), (6, 7, 8), (7, 8, 7))):
        x = 18 + i * 228
        s.rect(x + 66, 14, 76, 46, '#fdf8e8', INK, 1.6, r=2)
        s.path(f'M{x + 66} 14l38 16l38 -16', stroke=INK, width=1.2)
        s.text(x + 104, 52, t['letter'], size=14, bold=True)
        hits = [j for j, n in enumerate(numbers) if n == 7]
        for j, n in enumerate(numbers):
            door(s, x + 12 + j * 68, 116, 48, 90, n, fill='#d9b98c' if n == 7 else '#eee6da')
        for j in hits:
            s.arrow(x + 104, 64, x + 36 + j * 68, 112, ORANGE, 3)
        if not hits:
            s.line(x + 104, 66, x + 104, 84, GREY, 2.5)
            s.line(x + 94, 88, x + 114, 104, ORANGE, 3.5)
            s.line(x + 114, 88, x + 94, 104, ORANGE, 3.5)
        s.text(x + 104, 242, t['streets'][i], bold=True, size=15)
    return s


def lines(t):
    s = Sheet(700, 270)
    for i, (points, words) in enumerate((((), t['lines'][0]), ((3,), t['lines'][1]), ((-2, 2), t['lines'][2]))):
        y = 44 + i * 84
        s.text(20, y + 6, words, at='start', bold=True)
        s.arrow(150, y, 590, y, INK, 2)
        for k in range(-4, 5):
            x = 360 + k * 48
            s.line(x, y - 6, x, y + 6, INK, 1.6)
            s.text(x, y + 28, k, size=14)
        for k in points:
            s.dot(360 + k * 48, y, ORANGE, 9)
        s.text(612, y + 6, t['found'][i], ORANGE, at='start', bold=True)
    return s


def lies(t):
    s = Sheet(700, 212)
    planks(s, t['planks'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((cases, field, seven, twelve, streets, lines, lies), t['titles'], strict=True), 1):
        picture(t).save(f'{n:02d}', lang, title)


both(draw, TEXT)
