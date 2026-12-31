"""The eight pictures of D1 2.5, drawn from the plans, the dinners and the lamp patterns in sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GUESTS, KEPT, PATTERNS, RINGS, SMALL, turn

WOOD = '#d9bd8b'
SEAT = {'A': '#f6b27a', 'B': '#cfe0f5', 'C': '#cfe0f5'}
GLASS = {'r': '#cf3a2e', 'w': '#ffffff'}
TEXT = {
    'en': dict(
        plan='plan', chair='chair', left='{} left', first='first', bench=['B on the left of C', 'B on the right of C'], sides=['the table', 'in the lid'], turns='turn by', sum='ticks', pile='pile',
        road=[('Round table', 'a dinner is a ring'), ('Division rule', '720 / 6 = 120'), ('A sits first', '5! = 120'), ('One bench', '2 · 24 = 48'), ('Mirror image', '120 / 2 = 60'), ('Lamps', '24 ticks / 4 = 6 rings')],
        titles=['Six round tables with six captains. From one to the next everybody has moved on by one chair',
                'Six tables for four guests in two rows. Each table in the lower row is the mirror image of the one above it',
                'A round table where Captain A sits. The other five chairs are numbered from his left, with 5, 4, 3, 2 and 1 captains to choose from',
                'Two round tables with a bench for B and C and four chairs. On one bench B sits on the left of C, on the other on the right',
                'A dinner with the captains A to F and its mirror image beside it',
                'Sixteen patterns of four lamps in six piles with 1, 4, 4, 2, 4 and 1 patterns',
                'A table of ticks: four turns, sixteen patterns. The rows have 16, 2, 4 and 2 ticks, and each of the six piles has 4',
                'The steps of the tale: round table, division rule, A sits first, one bench, mirror image, lamps']),
    'vi': dict(
        plan='sơ đồ', chair='ghế', left='còn {}', first='thứ nhất', bench=['B bên trái C', 'B bên phải C'], sides=['bàn tiệc', 'trong nắp nồi'], turns='xoay', sum='số dấu', pile='chồng',
        road=[('Bàn tròn', 'bữa tiệc là một vòng'), ('Quy tắc chia', '720 : 6 = 120'), ('A ngồi trước', '5! = 120'), ('Một ghế dài', '2 · 24 = 48'), ('Ảnh trong gương', '120 : 2 = 60'), ('Khay đèn', '24 dấu : 4 = 6 vòng')],
        titles=['Sáu bàn tròn với sáu thuyền trưởng. Từ bàn này sang bàn kế tiếp, mọi người dời đi một ghế',
                'Sáu bàn cho bốn khách, xếp hai dòng. Mỗi bàn ở dòng dưới là ảnh trong gương của bàn ở trên',
                'Bàn tròn có thuyền trưởng A đã ngồi. Năm ghế còn lại đánh số từ bên trái ông, với 5, 4, 3, 2 và 1 người để chọn',
                'Hai bàn tròn, mỗi bàn có một ghế dài cho B, C và bốn ghế thường. Ở bàn này B ngồi bên trái C, ở bàn kia B ngồi bên phải C',
                'Một bữa tiệc với các thuyền trưởng từ A đến F, bên cạnh là ảnh trong gương của nó',
                'Mười sáu kiểu của bốn ngọn đèn trong sáu chồng, có 1, 4, 4, 2, 4 và 1 kiểu',
                'Bảng dấu: bốn lần xoay, mười sáu kiểu. Các dòng có 16, 2, 4 và 2 dấu, và mỗi chồng trong sáu chồng có 4 dấu',
                'Các bước của truyện: bàn tròn, quy tắc chia, A ngồi trước, một ghế dài, ảnh trong gương, khay đèn']),
}


def spot(x, y, r, i, n):
    """The place of chair i (from 0) of n. Chair 0 is at the top, and the next ones follow as on a clock."""
    a = 2 * pi * i / n - pi / 2
    return x + r * cos(a), y + r * sin(a)


def seat(s, x, y, who, r, size):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{SEAT.get(who, "#ffffff")}" stroke="{INK}" stroke-width="1.5"/>')
    s.text(x, y + size * .36, who, size=size, bold=True)


def table(s, x, y, plan, r=40, disc=15, size=17, numbers=True):
    """A round table with the guests of the plan. The table has the radius r, and the guests sit on its edge."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r - 6}" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>')
    for i, who in enumerate(plan):
        seat(s, *spot(x, y, r + 8, i, len(plan)), who, disc, size)
        if numbers:
            a, b = spot(x, y, r - 17, i, len(plan))
            s.text(a, b + 5, i + 1, size=14)


def turns(t, num):
    s = Sheet(700, 414)
    for k in range(6):
        x, y = 118 + 232 * (k % 3), 84 + 214 * (k // 3)
        table(s, x, y, turn(GUESTS, k), 58, 17, 18)
        s.text(x, y + 106, f'{t["plan"]} {k + 1}', size=16)
    return s


def four(t, num):
    s = Sheet(700, 392)
    first = [p[0] for p in SMALL]
    upper = [q for q in first if q < turn(q[::-1])]
    assert len(upper) == 3
    for i, plan in enumerate(upper):
        mirror = plan[0] + plan[:0:-1]
        assert mirror in first
        for j, q in enumerate((plan, mirror)):
            x, y = 118 + 232 * i, 70 + 194 * j
            table(s, x, y, q, 44, 16, 18)
            s.text(x, y + 88, ' '.join(turn(q, -k) for k in range(2)), size=16)
            s.text(x, y + 108, ' '.join(turn(q, -k) for k in range(2, 4)), size=16)
    return s


def first(t, num):
    s = Sheet(700, 300)
    x, y, r = 350, 152, 92
    s.add(f'<circle cx="{x}" cy="{y}" r="{r - 18}" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>')
    seat(s, *spot(x, y, r + 14, 0, 6), 'A', 26, 24)
    for i in range(1, 6):
        a, b = spot(x, y, r + 14, i, 6)
        s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="26" fill="#ffffff" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 4"/>')
        s.text(a, b + 6, t['left'].format(6 - i), BLUE, size=16, bold=True)
        if i == 3:
            s.text(a + 36, b + 14, f'{t["chair"]} {i}', at='start', size=16)
        else:
            s.text(a + (36 if i < 3 else -36), b + 6, f'{t["chair"]} {i}', at='start' if i < 3 else 'end', size=16)
    s.path(f'M{x + 40} {y - 34} A52 52 0 1 1 {x - 40} {y - 34}', stroke=INK, width=2)
    s.arrow(x - 45, y - 25, x - 40, y - 34, INK, 2)
    return s


def glasses(t, num):
    s = Sheet(700, 268)
    for i, pair in enumerate(('BC', 'CB')):
        x, y = 176 + 348 * i, 128
        s.add(f'<circle cx="{x}" cy="{y}" r="60" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>')
        s.rect(x - 52, y - 108, 104, 46, SAND, ORANGE, 2.5, r=10)
        # the guest whose left neighbour is on the right side of the sheet, because he looks at the table
        seat(s, x - 25, y - 85, pair[1], 19, 20)
        seat(s, x + 25, y - 85, pair[0], 19, 20)
        for k, who in enumerate('DEFA', 1):
            seat(s, *spot(x, y, 84, k, 5), who, 19, 20)
        s.text(x, 256, t['bench'][i], size=17, bold=True)
    return s


def mirror(t, num):
    s = Sheet(700, 262)
    s.line(350, 14, 350, 216, GREY, 2, '7 6')
    for i, plan in enumerate((GUESTS, GUESTS[0] + GUESTS[:0:-1])):
        x = 176 + 348 * i
        table(s, x, 116, plan, 74, 20, 21, False)
        s.text(x, 250, t['sides'][i], size=17, bold=True)
    return s


def tray(s, x, y, pattern, r=17, lamp=8.5):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r + 10}" fill="#efe3cb" stroke="{GREY}" stroke-width="1.3"/>')
    for i, c in enumerate(pattern):
        a, b = spot(x, y, r - .5, i, 4)
        s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{lamp}" fill="{GLASS[c]}" stroke="{INK}" stroke-width="1.4"/>')


def follow(pile):
    """The pile in the order of the turns."""
    return [turn(pile[-1], k) for k in range(len(pile))]


def lamps(t, num):
    s = Sheet(700, 268)
    x = 14
    for row, group in enumerate(([RINGS[0], RINGS[1], RINGS[2]], [RINGS[3], RINGS[4], RINGS[5]])):
        x = 14 + (0 if row == 0 else 66)
        for pile in group:
            w = 68 * len(pile) + 12
            y = 10 + 128 * row
            s.rect(x, y, w, 114, SAND, GREY, r=6)
            for k, pattern in enumerate(follow(pile)):
                tray(s, x + 40 + 68 * k, y + 42, pattern)
            s.text(x + w / 2, y + 100, len(pile), size=18, bold=True)
            x += w + 14
    return s


def ticks(t, num):
    s = Sheet(700, 262)
    x, left = 92, 84
    s.text(left, 34, t['turns'], at='end', size=15)
    for k in range(4):
        s.text(left - 8, 86 + 36 * k, k, at='end', size=18, bold=True)
        s.text(684, 86 + 36 * k, len(KEPT[k]), at='end', size=18, bold=True)
    s.text(left, 238, t['sum'], at='end', size=15)
    s.text(684, 238, sum(map(len, KEPT)), ORANGE, at='end', size=18, bold=True)
    done = 0
    for pile in RINGS:
        w = 32 * len(pile)
        s.rect(x, 8, w, 202, SAND, GREY, 1.2, r=4)
        count = 0
        for j, pattern in enumerate(follow(pile)):
            cx = x + 16 + 32 * j
            tray(s, cx, 30, pattern, 7, 4.8)
            done += 1
            for k in range(4):
                if pattern in KEPT[k]:
                    count += 1
                    y = 80 + 36 * k
                    s.poly([(cx - 7, y), (cx - 2, y + 6), (cx + 8, y - 8)], stroke=ORANGE, width=3.2, closed=False)
        assert count == 4
        s.text(x + w / 2, 238, count, size=18, bold=True)
        x += w + 8
    assert done == len(PATTERNS)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((turns, four, first, glasses, mirror, lamps, ticks, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
