"""The pictures of The Hasty Machine: two calculators, rolls in bags, and what each display shows after each key."""
# ruff: noqa: E501
import sys
from pathlib import Path

from lighthouse import CREAM, DARK, INK, ROOMS
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from kitchen import at, calculator, cook, note, roll  # noqa: E402

LOOSE, BAGS, EACH = 2, 3, 4
PRESSED = (str(LOOSE), '+', str(BAGS), '×', str(EACH), '=')
WEEK = (14, 20, 17, 12, 24, 16, 17)
SUM = f'{LOOSE} + {BAGS} × {EACH}'
OPS = {'+': lambda a, b: a + b, '−': lambda a, b: a - b, '×': lambda a, b: a * b, '÷': lambda a, b: a // b}


def hasty(keys):
    """What the red machine shows after each key: it does each sign as soon as the next one comes."""
    shown, total, sign, number = [], None, '', 0
    for key in keys:
        if key.isdigit():
            number = int(key)
            shown.append(number)
            continue
        total = OPS[sign](total, number) if sign else number
        sign = key if key != '=' else ''
        shown.append(total)
    return shown


def waiting(keys):
    """What the blue machine shows after each key: a plus or a minus waits until the times beside it is done."""
    shown, stack, number = [], [], 0
    for key in keys:
        if key.isdigit():
            number = int(key)
            shown.append(number)
            continue
        while stack and (stack[-1][1] in '×÷' or key not in '×÷'):
            a, sign = stack.pop()
            number = OPS[sign](a, number)
        if key != '=':
            stack.append((number, key))
        shown.append(number)
    return shown


assert hasty(PRESSED) == [2, 2, 3, 5, 4, 20] and waiting(PRESSED) == [2, 2, 3, 3, 4, 14]
assert LOOSE + BAGS * EACH == waiting(PRESSED)[-1]
TURNED = ('3', '×', '4', '+', '5', '=')
assert hasty(TURNED) == waiting(TURNED) == [3, 3, 4, 12, 5, 17]

TEXT = {
    'en': dict(two='Two calculators on a shelf, a small red one and a large blue one. On a note beside them stands 2 + 3 × 4. The red one shows 20, and the blue one shows 14.',
               rolls='Two loose rolls and three bags with four rolls each.',
               keys='A table. The keys 2, plus, 3, times, 4, equals stand on top. Under them the red machine shows 2, 2, 3, 5, 4, 20, and the blue one shows 2, 2, 3, 3, 4, 14.',
               empty='The red calculator, and beside it the keys 5, 3, 4, plus and times in a muddle. Above them are five empty places for keys, then the equals key and a 17.',
               same='The keys 3, times, 4, plus. Under them both calculators with empty displays. On each of them the plus key is lit.',
               bill='Tibor sits with a long strip of paper with seven numbers and only plus signs between them. The red calculator lies beside it.'),
    'vi': dict(two='Hai chiếc máy tính trên giá, một chiếc nhỏ màu đỏ và một chiếc lớn màu xanh dương. Mảnh giấy bên cạnh ghi 2 + 3 × 4. Máy đỏ hiện 20, máy xanh dương hiện 14.',
               rolls='Hai ổ bánh mì nhỏ để rời và ba túi, mỗi túi bốn ổ.',
               keys='Một bảng. Hàng trên cùng là các phím 2, cộng, 3, nhân, 4, bằng. Phía dưới, máy đỏ lần lượt hiện 2, 2, 3, 5, 4, 20, còn máy xanh dương hiện 2, 2, 3, 3, 4, 14.',
               empty='Máy tính đỏ, bên cạnh là các phím 5, 3, 4, cộng và nhân nằm lộn xộn. Phía trên có năm chỗ trống cho phím, rồi đến phím bằng và số 17.',
               same='Các phím 3, nhân, 4, cộng. Phía dưới là hai chiếc máy tính, màn hình còn trống. Trên mỗi máy, phím cộng sáng lên.',
               bill='Bác Tibor cầm một dải giấy dài ghi bảy số, ở giữa chỉ có dấu cộng. Máy tính đỏ nằm bên cạnh.'),
}


def key(s, x, y, words, k=1.0):
    """A key with its middle at (x, y), 56 k wide."""
    s.add(at(x, y, k, f'<rect x="-28" y="-28" width="56" height="56" rx="9" fill="{CREAM if words.isdigit() else "#e6d3b4"}"/>'
             f'<text y="13" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="36" font-weight="700" fill="{INK}" stroke="none">{words}</text>', line=2))


def two_machines(lang, t):
    s = Sheet(700, 390)
    s.rect(0, 0, 700, 390, ROOMS[0])
    s.rect(30, 332, 640, 16, '#b98a55', DARK, 2, r=3)
    for x in (90, 610):
        s.path(f'M{x - 9} 348 V376 H{x + 9} V348 Z', '#8a5f3c', DARK, 1.6)
    calculator(s, 66, 86, str(hasty(PRESSED)[-1]), 1.12)
    calculator(s, 446, 53, str(waiting(PRESSED)[-1]), 1.06, hasty=False)
    note(s, 340, 196, 176, 84, SUM, 36, -4)
    s.save('01', lang, t['two'])


def rolls(lang, t):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#e9d3a8')
    for i in range(LOOSE):
        s.add(roll(72 + i * 10, 138 + i * 84, 1.9))
    for b in range(BAGS):
        x = 240 + b * 178
        s.add(at(x, 262, 1, '<path d="M-62 -178 L-46 -150 C-90 -130 -86 0 -66 0 H66 C86 0 90 -130 46 -150 L62 -178 Q30 -166 0 -176 Q-30 -166 -62 -178 Z" fill="#fffdf6"/>'))
        for i in range(EACH):
            s.add(roll(x + (i % 2 - .5) * 72, 168 + (i // 2) * 66, 1.6))
        s.add(at(x, 112, 1, '<path d="M-46 0 H46" stroke="#cf4a3c" stroke-width="7"/>'))
    s.save('02', lang, t['rolls'])


def machine(s, x, y, red, k=1.0):
    """A small machine without a number, as the name of a row."""
    calculator(s, x, y, '', k * (1.0 if red else .88), hasty=red)


def after_each_key(lang, t):
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#eef3ee')
    for i, (k, red, blue) in enumerate(zip(PRESSED, hasty(PRESSED), waiting(PRESSED), strict=True)):
        x = 172 + i * 95
        key(s, x, 46, k, 1.15)
        for y, shown, colour in ((152, red, '#c9533f'), (290, blue, '#3f6f95')):
            s.rect(x - 41, y - 36, 82, 72, '#dfe9cf', colour, 6, r=8)
            s.text(x, y + 16, str(shown), size=46, bold=True)
    machine(s, 26, 98, True, .5)
    machine(s, 20, 228, False, .54)
    s.save('03', lang, t['keys'])


def empty_places(lang, t):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#fbf3e2')
    for i in range(len(TURNED) - 1):
        s.rect(38 + i * 86, 38, 72, 72, '#fff', DARK, 2.6, r=10)
    key(s, 506, 74, '=', 1.25)
    s.rect(566, 36, 104, 76, '#dfe9cf', '#c9533f', 6, r=8)
    s.text(618, 92, str(hasty(TURNED)[-1]), size=50, bold=True)
    for x, y, words in ((70, 196, '4'), (168, 268, '+'), (262, 184, '5'), (352, 276, '×'), (440, 200, '3')):
        assert words in TURNED
        key(s, x, y, words, 1.25)
    calculator(s, 538, 142, '', .84)
    s.save('04', lang, t['empty'])


def both_right(lang, t):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, ROOMS[0])
    done = TURNED.index('+') + 1
    assert hasty(TURNED)[done - 1] == waiting(TURNED)[done - 1] == 12       # the answer: the displays stay empty
    for i, words in enumerate(TURNED[:done]):
        key(s, 218 + i * 88, 50, words, 1.25)
    s.rect(30, 372, 640, 14, '#b98a55', DARK, 2, r=3)
    calculator(s, 126, 128, '', 1.12, press=('+',))
    calculator(s, 388, 107, '', 1.01, hasty=False, press=('+',))
    s.save('05', lang, t['same'])


def long_bill(lang, t):
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, ROOMS[0])
    s.rect(0, 372, 700, 58, '#dcbb8c', DARK, 2)
    s.add(cook(130, 414, 1.9, 1, 16))
    s.path('M256 22 H394 V392 q-18 14 -35 0 t-35 0 t-34 0 t-34 0 Z', '#fffdf6', DARK, 2)
    for i, n in enumerate(WEEK):
        s.text(372, 66 + i * 50, str(n), at='end', size=38, bold=True)
        if i:
            s.text(290, 66 + i * 50, '+', size=38, bold=True)
    calculator(s, 452, 106, '', 1.25)
    s.save('06', lang, t['bill'])


def draw(lang, t, num):
    for picture in (two_machines, rolls, after_each_key, empty_places, both_right, long_bill):
        picture(lang, t)


both(draw, TEXT)
