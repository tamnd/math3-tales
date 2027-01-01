"""The pictures of S2 9.2: a pencil on a ruler that begins at 3.

The pencil goes from 4 to 10, and later from 8 to 14. It is six steps both times, and seven marks touch it. The box that is made for "ten" is 10 long, and the second box is 6 long.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from building import BOARD_EDGE, CREAM, INK, RED, finger, pencil, ruler, site
from lane import guest
from sheet import Sheet, both

FIRST, LAST = 3, 15                                      # the numbers that are left on the ruler
PENCIL, MOVED, CRAYON = (4, 10), (8, 14), (5, 14)
STEPS = PENCIL[1] - PENCIL[0]
MARKS = len(range(PENCIL[0], PENCIL[1] + 1))
assert STEPS == MOVED[1] - MOVED[0] == 6 and MARKS == 7 and CRAYON[1] - CRAYON[0] == 9
UNIT = 46

TEXT = {
    'en': dict(crack='William holds his broken ruler, and a small piece of it falls into a gap in the floor', ten='A pencil lies on a broken ruler', rattle='The pencil lies in a box that is much too long, and the cat listens', begin='A finger points to the blunt end of the pencil on the ruler',
               marks='Seven dots on the marks under the pencil', hops='Six arches from mark to mark under the pencil', moved='The same pencil lies farther to the right on the ruler', end='The cat sits before the empty long box, and the pencil lies in a short box', home='A crayon lies on a whole ruler and begins at the 5'),
    'vi': dict(crack='Bác William cầm cây thước gãy, một mẩu thước rơi xuống khe sàn', ten='Cây bút chì nằm trên cây thước gãy', rattle='Cây bút chì nằm trong chiếc hộp dài quá, con mèo nghe ngóng', begin='Ngón tay chỉ vào đầu cùn của cây bút chì trên thước',
               marks='Bảy chấm tròn ở các vạch dưới cây bút chì', hops='Sáu vòng cung nối từ vạch này sang vạch kia dưới cây bút chì', moved='Vẫn cây bút chì ấy nằm lùi sang phải trên thước', end='Con mèo ngồi trước chiếc hộp dài rỗng, cây bút chì nằm trong hộp ngắn', home='Cây bút sáp nằm trên cây thước lành, bắt đầu từ số 5'),
}


def bench(s):
    s.rect(0, 0, s.w, s.h, '#e9d2a4')
    for y in range(60, int(s.h), 60):
        s.line(0, y, s.w, y, '#d8bd88', 2)


def broken(s, y):
    """The ruler of William across the sheet. Returns where the number n stands."""
    return ruler(s, 78, y, UNIT, FIRST, LAST, h=66, left=True, zero=24, start=FIRST, size=24)


def box(s, x, y, inside, high=62):
    """A wooden box from above; its inside is as wide as it says."""
    s.rect(x - 14, y - 14, inside + 28, high + 28, '#c99a5c', BOARD_EDGE, 3, r=4)
    s.rect(x, y, inside, high, CREAM, BOARD_EDGE, 2.4)


def crayon(s, x1, x2, y, h=34):
    """A green crayon that lies flat, with its blunt end at x1 and its tip at x2."""
    s.poly([(x2 - 34, y - h * .36), (x2 - 4, y - 7), (x2, y), (x2 - 4, y + 7), (x2 - 34, y + h * .36)], '#4f9a56', INK, 2.4)
    s.rect(x1, y - h / 2, x2 - x1 - 34, h, '#5fb067', INK, 2.4, r=3)
    s.rect(x1 + 26, y - h / 2 + 1.2, x2 - x1 - 86, h - 2.4, '#d3ebcb', INK, 1.6)


def draw(lang, t, num):
    s = Sheet(700, 380)                                                          # 1: crack
    site(s, 236, window=(470, 24, 130, 80), posts=(40, 660))
    s.rect(0, 300, 700, 12, '#4a3523')
    ruler(s, 236, 120, 24, FIRST, LAST, h=44, left=True, start=FIRST, size=18, numbers=False)
    s.add(guest('william', 160, 292, 1.6, 1, 5))
    s.add('<g transform="translate(262 318) rotate(38)"><path d="M0 0 H-46 V-30 H0 L-5 -22 L4 -14 L-4 -7 Z" fill="#f6df8f" stroke="#3c3c3c" stroke-width="2.4" stroke-linejoin="round"/><path d="M-38 -30 V-18 M-25 -30 V-18 M-12 -30 V-18" stroke="#3c3c3c" stroke-width="2.4"/></g>')
    s.rect(0, 312, 700, 68, '#dcc096')
    s.line(0, 312, 700, 312, '#8a6238', 3)
    for dx in (-14, 4, 22):
        s.line(236 + dx, 250, 236 + dx, 272, INK, 2.4)
    s.save('01', lang, t['crack'])

    s = Sheet(700, 210)                                                          # 2: the point is at the ten
    bench(s)
    at = broken(s, 106)
    pencil(s, at(PENCIL[0]), at(PENCIL[1]), 82, 30)
    s.save('02', lang, t['ten'])

    s = Sheet(700, 250)                                                          # 3: the long box
    bench(s)
    box(s, 24, 110, 10 * UNIT)
    a = 24 + 2 * UNIT
    pencil(s, a, a + STEPS * UNIT, 141, 30)
    for d in (0, 14, 28):
        s.path(f'M{a - 16 - d} 128 q-9 13 0 26', stroke=INK, width=2.6, opacity=0)
        s.path(f'M{a + STEPS * UNIT + 16 + d} 128 q9 13 0 26', stroke=INK, width=2.6, opacity=0)
    s.add(kit.cat(640, 330, 4.6, INK, -1))
    s.save('03', lang, t['rattle'])

    s = Sheet(700, 290)                                                          # 4: where does it begin?
    bench(s)
    at = broken(s, 190)
    pencil(s, at(PENCIL[0]), at(PENCIL[1]), 166, 30)
    s.add(finger(at(PENCIL[0]), 144, 1.15, 0, 'alice'))
    s.save('04', lang, t['begin'])

    s = Sheet(700, 240)                                                          # 5: the marks
    bench(s)
    at = broken(s, 86)
    pencil(s, at(PENCIL[0]), at(PENCIL[1]), 62, 30)
    dots = list(range(PENCIL[0], PENCIL[1] + 1))
    assert len(dots) == MARKS
    for n in dots:
        s.dot(at(n), 180, '#2f6f8f', 11)
    s.save('05', lang, t['marks'])

    s = Sheet(700, 270)                                                          # 6: the steps
    bench(s)
    at = broken(s, 86)
    pencil(s, at(PENCIL[0]), at(PENCIL[1]), 62, 30)
    hops = [(n, n + 1) for n in range(*PENCIL)]
    assert len(hops) == STEPS
    s.line(at(PENCIL[0]), 213, at(PENCIL[1]), 213, '#8a6238', 2.4)
    for a, b in hops:
        x1, x2 = at(a) + 4, at(b) - 4
        s.path(f'M{x1} 208 C{x1 + 5} 160 {x2 - 7} 160 {x2 - 1} 198', stroke=RED, width=4.5, opacity=0, extra='stroke-linecap="round"')
        s.poly([(x2 + 1, 210), (x2 - 9, 196), (x2 + 7, 194)], RED)
        s.text((x1 + x2) / 2, 244, str(b - PENCIL[0]), RED, size=26, bold=True)
    s.save('06', lang, t['hops'])

    s = Sheet(700, 210)                                                          # 7: the pencil begins at the 8
    bench(s)
    at = broken(s, 106)
    pencil(s, at(MOVED[0]), at(MOVED[1]), 82, 30)
    s.save('07', lang, t['moved'])

    s = Sheet(700, 330)                                                          # 8: the evening
    bench(s)
    box(s, 24, 40, STEPS * UNIT)
    pencil(s, 24, 24 + STEPS * UNIT, 71, 30)
    box(s, 24, 210, 10 * UNIT)
    s.add(kit.cat(640, 420, 4.6, INK, -1))
    s.save('08', lang, t['end'])

    s = Sheet(700, 210)                                                          # 9: at home
    s.rect(0, 0, 700, 210, '#f3e4c8')
    at = ruler(s, 50, 106, 40, 0, 15, h=66, size=22, zero=24)
    crayon(s, at(CRAYON[0]), at(CRAYON[1]), 80)
    s.save('09', lang, t['home'])

both(draw, TEXT)
