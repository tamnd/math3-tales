"""The six pictures of the workshop of A2 Chapter 4, drawn from the plates in sums.py."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CORNER, FLIP, FOUR, MACHINES, TURN, apply, side

GREEN = '#3f7f5f'
PLUM = '#7a5195'
BUTTER = '#f6d978'
CRUST = '#b07a3e'
RODS = (BLUE, ORANGE, GREEN, PLUM)
TEXT = {
    'en': dict(
        sep=', ', reading='reading', left='the answer is on the left', right='the answer is on the right', angle='the pencil stands at this many degrees',
        start='start', turn='turn', flip='flip', needs='needs', button='one beat',
        titles=['The reading of plate A from 0 to 180 degrees, a curve that starts at 1, crosses the zero line at 45 and at 135 degrees and ends at 1',
                'A plane with a line through the lamp along (2, 1), a blue arrow on it and an orange arrow to the left of it',
                'Two rows of toast slices: turn and flip bring the bitten corner back to the upper right, flip and turn bring it to the lower left',
                'Four dots: e1 points to e4, e4 points to e2, e3 points to e1 and to e2',
                'The plate K with the names of the rods beside its rows and above its columns; the six cells below the main diagonal are framed',
                'A machine with eight dials and a button, with Alice on the left beside the button and Oliver on the right']),
    'vi': dict(
        sep='; ', reading='độ lệch', left='kết quả nằm bên trái', right='kết quả nằm bên phải', angle='cây bút nghiêng bao nhiêu độ',
        start='lúc đầu', turn='xoay', flip='lật', needs='nhờ', button='một nhịp',
        titles=['Độ lệch của tấm biển A từ 0 đến 180 độ: đường cong bắt đầu ở 1, cắt mức 0 tại 45 và 135 độ, rồi kết thúc ở 1',
                'Mặt phẳng với đường thẳng qua đèn dọc theo (2; 1), một mũi tên xanh nằm trên đường ấy và một mũi tên cam ở bên trái',
                'Hai hàng lát bánh mì: xoay rồi lật đưa góc bị cắn trở lại trên bên phải, lật rồi xoay đưa góc ấy xuống dưới bên trái',
                'Bốn chấm tròn: e1 chỉ đến e4, e4 chỉ đến e2, e3 chỉ đến e1 và e2',
                'Tấm biển K với tên các thanh ở cạnh các hàng và trên các cột; sáu ô dưới đường chéo chính có khung',
                'Cỗ máy có tám mặt số và một nút bấm, Alice đứng bên trái cạnh nút bấm, Oliver đứng bên phải']),
}


def minus(v):
    return str(v).replace('-', '\u2212')


def name(t, v):
    return '(' + t['sep'].join(minus(x) for x in v) + ')'


def reading(t, num):
    s = Sheet(700, 320)
    x0, y0, wide, high = 90, 150, 540, 95
    for g in (1, -1):
        s.line(x0, y0 - high * g, x0 + wide, y0 - high * g, PALE, 1)
    for d in range(0, 181, 45):
        x = x0 + wide * d / 180
        s.line(x, y0 - high - 8, x, y0 + high + 8, PALE, 1)
        s.text(x, y0 + high + 30, d, GREY, size=15)
    s.line(x0, y0, x0 + wide + 12, y0, INK, 1.5)
    s.text(x0 + wide / 2, y0 + high + 56, t['angle'], size=15)
    for g in (1, 0, -1):
        s.text(x0 - 14, y0 - high * g + 5, minus(g), GREY, at='end', size=15)
    s.text(x0 - 14, 24, t['reading'], at='start', size=16, bold=True)
    s.curve([(x0 + wide * d / 180, y0 - high * side(MACHINES['A'], (cos(radians(d)), sin(radians(d))))) for d in range(181)], BLUE, 3)
    for d, v in ((45, (1, 1)), (135, (-1, 1))):
        x = x0 + wide * d / 180
        s.dot(x, y0, ORANGE, 7)
        s.text(x + (14 if d == 45 else -14), y0 - 14, name(t, v), ORANGE, 'start' if d == 45 else 'end', bold=True)
    s.text(x0 + wide / 2, y0 - high - 14, t['left'], size=15)
    s.text(x0 + wide / 2, y0 + 34, t['right'], size=14)
    return s


def pencil(t, num):
    s = Sheet(700, 360)
    x0, y0, unit = 350, 180, 75
    s.line(x0 - 290, y0, x0 + 290, y0, PALE, 2)
    s.line(x0, 12, x0, 348, PALE, 2)
    v = (2, 1)
    long = hypot(*v)
    c, d = v[0] / long, v[1] / long
    s.path(f'M{x0 - 270 * c:.1f} {y0 + 270 * d:.1f}L{x0 + 270 * c:.1f} {y0 - 270 * d:.1f}', stroke='#d9a441', width=14, extra='stroke-opacity=".35" stroke-linecap="round"')
    p, q = (w / long for w in apply(MACHINES['A'], v))
    s.arrow(x0, y0, x0 + unit * p, y0 - unit * q, ORANGE, 4)
    s.arrow(x0, y0, x0 + unit * c, y0 - unit * d, BLUE, 5)
    s.dot(x0, y0, INK, 5)
    s.text(x0 + unit * c - 6, y0 + 26, name(t, v), BLUE, bold=True, size=18)
    s.text(x0 + unit * p + 6, y0 - unit * q - 12, name(t, apply(MACHINES['A'], v)), ORANGE, bold=True, size=18)
    return s


def slice_of(s, x, y, corner, butter):
    """A slice with its middle at (x, y). corner says where the bite is, butter if the butter is on top."""
    a, b, r = 39, corner, 17
    ends = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    k = ends.index(b)
    way = [(x + a * u, y - a * w) for u, w in ends[k + 1:] + ends[:k]]
    u, w = b
    first = (x + a * u - r * u, y - a * w) if u * w > 0 else (x + a * u, y - a * w + r * w)
    last = (x + a * u, y - a * w + r * w) if u * w > 0 else (x + a * u - r * u, y - a * w)
    d = f'M{first[0]} {first[1]}' + ''.join(f'L{p} {q}' for p, q in way) + f'L{last[0]} {last[1]}A{r} {r} 0 0 1 {first[0]} {first[1]}Z'
    s.path(d, fill=BUTTER if butter else CRUST, stroke='#7a4f22', width=4, extra='stroke-linejoin="round"')


def toast(t, num):
    s = Sheet(700, 300)
    for row, order in enumerate((('turn', 'flip'), ('flip', 'turn'))):
        y, v, butter = 78 + 142 * row, CORNER, True
        for k in range(3):
            x = 120 + 230 * k
            if k:
                what = order[k - 1]
                v = apply({'turn': TURN, 'flip': FLIP}[what], v)
                butter ^= what == 'flip'
                s.arrow(x - 172, y, x - 58, y, INK, 3)
                s.text(x - 115, y - 14, t[what], bold=True, size=18)
            slice_of(s, x, y, v, butter)
    return s


def needs(t, num):
    s = Sheet(700, 290)
    at, r = [(290, 62), (480, 228), (150, 228), (480, 62)], 27
    for j in range(4):
        for i in range(4):
            if i != j and FOUR[i][j]:
                (x, y), (a, b) = at[j], at[i]
                q = hypot(a - x, b - y)
                s.arrow(x + (a - x) / q * (r + 3), y + (b - y) / q * (r + 3), a - (a - x) / q * (r + 5), b - (b - y) / q * (r + 5), GREY, 3)
    for j, (x, y) in enumerate(at):
        s.dot(x, y, RODS[j], r)
        s.text(x, y + 7, f'e{j + 1}', 'white', bold=True, size=19)
    s.text(385, 48, t['needs'], GREY, size=16)
    return s


def plate(t, num):
    s = Sheet(700, 310)
    x0, y0, w, h = 230, 58, 66, 54
    for i in range(4):
        s.text(x0 - 28, y0 + i * h + 33, f'e{i + 1}', RODS[i], bold=True, size=18)
        s.text(x0 + (i + .5) * w, y0 - 16, f'e{i + 1}', RODS[i], bold=True, size=18)
        for j in range(4):
            s.cell(x0 + j * w, y0 + i * h, w - 4, h - 4, FOUR[i][j], RODS[j] if FOUR[i][j] else SAND, .22 if FOUR[i][j] else .7, bold=bool(FOUR[i][j]))
            if i > j:
                s.rect(x0 + j * w, y0 + i * h, w - 4, h - 4, 'none', INK, 2.4, 4)
    return s


def eight(t, num):
    s = Sheet(700, 320)
    s.rect(150, 24, 400, 250, '#dfe3e6', INK, 2.5, 12)
    for k in range(8):
        x, y = 205 + 97 * (k % 4), 78 + 88 * (k // 4)
        s.add(f'<circle cx="{x}" cy="{y}" r="32" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        s.line(x, y, x, y - 23, ORANGE, 3)
        s.dot(x, y, INK, 3.5)
        s.text(x, y + 24, k + 1, GREY, size=14)
    s.dot(192, 238, '#c8372d', 15)
    s.ring(192, 238, 19, 19, INK, 2, '')
    s.text(224, 244, t['button'], at='start', size=16)
    s.line(20, 300, 680, 300, GREY, 2)
    s.add(kit.person('alice', 92, 300, .85, look=1), kit.person('oliver', 612, 300, .85, look=-1), kit.cat(655, 300, .7, '#4a4a4a', -1))
    return s


def draw(lang, t, num):
    for k, (make, title) in enumerate(zip((reading, pencil, toast, needs, plate, eight), t['titles'], strict=True), 1):
        make(t, num).save(f'{k:02}', lang, title)


both(draw, TEXT)
