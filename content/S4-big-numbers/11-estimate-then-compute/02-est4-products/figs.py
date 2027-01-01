"""The pictures of S4 11.2: a plan of 28 rows with 43 chairs, and sheets of coloured paper that lie on it as rugs. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from lane import euclid_asleep
from sheet import INK, Sheet, both
from sums import CHAIRS, HOME, LARGE, NEAR, ROWS, SMALL

sys.path.append(str(Path(__file__).parents[1]))
from office import BLUE, GREEN, YELLOW, big, chairs, grid, rug, sheet

A, X0, Y0, WOOD = 11.5, 74, 64, '#e7d3b1'
TEXT = {
    'en': dict(rows='{} rows', chairs='{} chairs in each row', stage='stage', by='{} rows with {} chairs',
               titles=('A plan of the hall with 28 rows of 43 chairs, and a cat on it', 'A small blue rug covers 20 rows with 40 chairs', 'A big yellow rug is larger than the whole field of chairs', 'A green rug is too long at the bottom and too narrow at the right side', 'Oliver has a sheet with the number 12 040', 'Oliver first wrote 840 and 11 200, and then 84 and 1120', 'The cat lies on the plan again', '32 rows of 57 points between two frames')),
    'vi': dict(rows='{} hàng', chairs='mỗi hàng {} ghế', stage='sân khấu', by='{} hàng, mỗi hàng {} ghế',
               titles=('Sơ đồ phòng có 28 hàng, mỗi hàng 43 ghế, và một con mèo nằm trên', 'Tấm thảm xanh dương nhỏ che 20 hàng, mỗi hàng 40 ghế', 'Tấm thảm vàng lớn hơn cả khu ghế', 'Tấm thảm xanh lá dài quá ở phía dưới và hẹp quá ở bên cạnh', 'Oliver cầm tờ giấy ghi số 12 040', 'Lúc đầu Oliver viết 3440 và 8600, sau sửa thành 344 và 860', 'Con mèo lại nằm lên sơ đồ', '32 hàng, mỗi hàng 57 chấm, giữa hai khung')),
}
FIRST = {'en': (['  28', '× 43'], ['  84', '1120'], ['  840', '11200']), 'vi': (['  43', '  28'], [' 344', ' 860'], [' 3440', ' 8600'])}


def plan(s, t, high, stage=True, label=True, mark=None):
    """The plan of the hall on the desk; high is the lower edge of the paper."""
    s.rect(0, 0, s.w, s.h, '#c9a97c')
    sheet(s, 14, 12, 672, high - 12, WOOD)
    if stage:
        s.rect(X0 + 130, 22, CHAIRS * A - 260, 30, '#9b2f3f', INK, 2, r=4)
        s.text(X0 + CHAIRS * A / 2, 44, t['stage'], '#fff', size=20, bold=True)
    chairs(s, X0, Y0, ROWS, CHAIRS, A)
    if label:
        down = Y0 + ROWS * A
        s.path(f'M{X0 - 14} {Y0} h-8 V{down} h8', stroke=INK, width=2.4)
        s.add(f'<g transform="rotate(-90 {X0 - 34} {Y0 + ROWS * A / 2})">')
        s.text(X0 - 34, Y0 + ROWS * A / 2, t['rows'].format(ROWS), size=22, bold=True)
        s.add('</g>')
        s.path(f'M{X0} {down + 10} v8 H{X0 + CHAIRS * A} v-8', stroke=INK, width=2.4)
        s.text(X0 + CHAIRS * A / 2, down + 42, t['chairs'].format(CHAIRS), size=22, bold=True)


def under(s, y, words, colour):
    """A label of the rug below the plan."""
    w = len(words) * 12 + 30
    s.rect(X0, y - 27, w, 38, '#fffdf7', colour, 3.5, r=6)
    s.text(X0 + w / 2, y, words, size=22, bold=True)


def sheet_of(s, lang, x, y, parts, total, p=34, size=40):
    """A written multiplication on a sheet of paper; (x, y) is the corner of the sheet."""
    top = FIRST[lang][0]
    wide = max(len(r) for r in parts + [total])
    sheet(s, x, y, 90 + wide * p, 300)
    right = x + 30 + wide * p
    put = lambda row, v: grid(s, right - (len(row) - 1) * p, v, [row], p, 40, size)        # noqa: E731
    put(top[0], y + 50)
    put(top[1], y + 98)
    if lang == 'vi':
        s.text(right - 2 * p - 20, y + 78, '×', size=36, bold=True)
    s.line(x + 24, y + 114, right + 20, y + 114, INK, 3.5)
    put(parts[0], y + 158)
    put(parts[1], y + 206)
    if lang == 'vi':
        s.text(x + 26, y + 186, '+', size=34, bold=True)
    else:
        s.text(x + 26, y + 206, '+', size=34, bold=True)
    s.line(x + 24, y + 222, right + 20, y + 222, INK, 3.5)
    put(total, y + 268)


def draw(lang, t, num):
    title = iter(t['titles'])

    s = Sheet(700, 460)
    plan(s, t, 450)
    s.add(euclid_asleep(370, 236, 2.1))
    s.save('01', lang, next(title))

    s = Sheet(700, 460)
    plan(s, t, 450, label=False)
    rug(s, X0, Y0, *SMALL, A, BLUE)
    under(s, 428, t['by'].format(*SMALL), BLUE)
    s.save('02', lang, next(title))

    s = Sheet(700, 480)
    plan(s, t, 470, label=False)
    rug(s, X0, Y0, *LARGE, A, YELLOW)
    under(s, 448, t['by'].format(*LARGE), YELLOW)
    s.save('03', lang, next(title))

    s = Sheet(700, 480)
    plan(s, t, 470, label=False)
    rug(s, X0, Y0, *NEAR, A, GREEN)
    under(s, 448, t['by'].format(*NEAR), GREEN)
    s.save('04', lang, next(title))

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#ece6dc')
    s.rect(0, 300, 700, 60, '#dcbb8c')
    sheet(s, 232, 46, 330, 130)
    s.text(397, 136, big(12040), size=76, bold=True)
    s.add(kit.person('oliver', 150, 346, 2.05, 1, 38), kit.person('alice', 640, 346, 1.7, -1, 20))
    s.save('05', lang, next(title))

    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#ece6dc')
    sheet_of(s, lang, 50, 18, FIRST[lang][2], '12040')
    s.arrow(330, 168, 384, 168, INK, 5, head=18)
    sheet_of(s, lang, 414, 18, FIRST[lang][1], '1204')
    s.save('06', lang, next(title))

    s = Sheet(700, 460)
    plan(s, t, 450)
    s.add(euclid_asleep(236, 176, 2.1))
    s.save('07', lang, next(title))

    s = Sheet(700, 470)
    a, x0, y0 = 10.4, 44, 36
    rows, columns = HOME
    for i in range(rows):
        s.path(f'M{x0 + a / 2} {y0 + a * (i + .5):.1f}h{(columns - 1) * a + .1:.1f}', stroke='#8a6238', width=5, extra=f'stroke-linecap="round" stroke-dasharray="0.1 {a - .1:.1f}"')
    s.rect(x0, y0, 50 * a, 30 * a, 'none', BLUE, 5)
    s.rect(x0 - 8, y0 - 8, 60 * a + 8, 40 * a + 8, 'none', YELLOW, 6)
    s.save('08', lang, next(title))


both(draw, TEXT)
