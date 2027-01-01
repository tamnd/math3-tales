"""The pictures of S3 6.4: a tray of five rows and seven columns, and a goose on top of it.

The tray is always at the same place with the same size, so the child can compare the pictures.
"""
import kit
from landing import CREAM, DARK, INK
from market import LID, cloth, egg, label, tray, tray_size
from sheet import Sheet, both

ROWS, COLUMNS = 5, 7
NESTS = ROWS * COLUMNS
FIVES = [ROWS * n for n in range(1, COLUMNS + 1)]
SEVENS = [COLUMNS * n for n in range(1, ROWS + 1)]
assert NESTS == 35 and FIVES == [5, 10, 15, 20, 25, 30, 35] and SEVENS == [7, 14, 21, 28, 35]
K, X, Y = 1.35, 380, 244
FEATHER = 'stroke-linejoin="round" stroke-linecap="round"'


def above(x, y, w, h, turn=0):
    """The goose from above on her tray, with both wings spread: w x h, her middle at (x, y). Her head is at the top before the turn."""
    a, b = w / 2, h / 2
    down, across = b * 1.84 / 6, (a - 8) / 5
    wing = (f'M0 {-b * .8:.0f} C{a * .2:.0f} {-b * .98:.0f} {a * .7:.0f} {-b * 1.04:.0f} {a - 8:.0f} {-b * .92:.0f} ' + f'q12 {down / 2:.1f} 0 {down:.1f} ' * 6 + f'q{-across / 2:.1f} 18 {-across:.1f} 0 ' * 5 + 'Z')
    quills = ''.join(f'M{a * .34:.0f} {b * q:.0f} Q{a * .62:.0f} {b * (q - .1):.0f} {a * .9:.0f} {b * (q + .03):.0f} ' for q in (-.62, -.31, 0, .31, .62))
    one = f'<path d="{wing}" fill="#fff" stroke="{INK}" stroke-width="2.6"/><path d="{quills}" fill="none" stroke="#c9d3d6" stroke-width="3"/>'
    top = -b * .84
    return (f'<g transform="translate({x} {y}) rotate({turn})" {FEATHER}>{one}<g transform="scale(-1 1)">{one}</g>'
            f'<path d="M-17 {top + 60:.0f} L-14 {top - 18:.0f} Q-21 {top - 54:.0f} 0 {top - 56:.0f} Q21 {top - 54:.0f} 14 {top - 18:.0f} L17 {top + 60:.0f} Z" fill="#fff" stroke="{INK}" stroke-width="2.6"/><path d="M-9 {top - 53:.0f} L0 {top - 78:.0f} L9 {top - 53:.0f} Q0 {top - 60:.0f} -9 {top - 53:.0f} Z" fill="#e58a2e" stroke="{INK}" stroke-width="2.2"/>'
            f'<circle cx="-11" cy="{top - 36:.0f}" r="3.2" fill="{INK}"/><circle cx="11" cy="{top - 36:.0f}" r="3.2" fill="{INK}"/>'
            f'<path d="M0 {top + 18:.0f} C44 {top + 22:.0f} 74 {b * -.2:.0f} 62 {b * .3:.0f} Q46 {b * .74:.0f} 0 {b * 1.04:.0f} Q-46 {b * .74:.0f} -62 {b * .3:.0f} C-74 {b * -.2:.0f} -44 {top + 22:.0f} 0 {top + 18:.0f} Z" fill="#fff" stroke="{INK}" stroke-width="2.6"/>'
            f'<path d="M-14 {b * .68:.0f} L0 {b * .95:.0f} L14 {b * .68:.0f} M-30 0 q10 12 20 0 q10 12 20 0 q10 12 20 0 M-20 {b * .3:.0f} q10 12 20 0 q10 12 20 0" fill="none" stroke="#c9d3d6" stroke-width="3"/>'
            f'<path d="M-15 {top + 8:.0f} H15" stroke="{LID}" stroke-width="12"/><path d="M0 {top + 8:.0f} l-22 -12 v24 Z M0 {top + 8:.0f} l22 -12 v24 Z" fill="{LID}" stroke="{INK}" stroke-width="1.8"/></g>')


def palm(x, y, up, k=1.0, left=False):
    """A hand with up fingers of five. Two fingers are the first and the middle one, and the thumb lies across. Returns the places above the fingers, from left to right."""
    skin, o = kit.SKIN, f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"'
    fingers = [(-27, 62, -13), (-9, 74, -4), (10, 70, 5), (28, 54, 14)]                # from the first finger to the little one
    g, tips = '', []
    for i, (a, length, turn) in enumerate(fingers):
        if up == 5 or i < up:
            g += f'<g transform="translate({a} -44) rotate({turn})"><rect x="-8.5" y="{-length}" width="17" height="{length + 16}" rx="8.5" fill="{skin}" {o}/></g>'
            tips.append((a + turn * 1.25, -44 - length - 18))
    g += f'<path d="M-36 -46 Q0 -58 37 -44 L32 -2 Q28 20 20 30 V52 H-20 V30 Q-32 18 -34 -4 Z" fill="{skin}" {o}/><path d="M-26 52 h52 v22 h-52 Z" fill="#2f6f8f" {o}/>'
    if up == 5:
        g += f'<g transform="translate(-32 4) rotate(-52)"><rect x="-9.5" y="-50" width="19" height="62" rx="9.5" fill="{skin}" {o}/></g><path d="M-33 -6 Q-28 14 -18 20 L-10 0 L-20 -24 Z" fill="{skin}"/>'
        tips.insert(0, (-88, -34))
    else:
        g += ''.join(f'<rect x="{a - 9}" y="-54" width="18" height="30" rx="9" fill="{skin}" {o}/>' for a, _, _ in fingers[up:])
        g += f'<g transform="translate(-26 2) rotate(62)"><rect x="-9" y="-46" width="18" height="52" rx="9" fill="{skin}" {o}/></g>'
    m = -1 if left else 1
    places = [(x + k * m * a, y + k * b) for a, b in tips]
    return f'<g transform="translate({x} {y}) scale({k * m} {k})">{g}</g>', places if not left else places[::-1]


def bean(x, y, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn})"><path d="M-13 2 C-14 -9 -4 -11 1 -7 C6 -11 15 -7 13 3 C11 11 -11 12 -13 2 Z" fill="#8a3b2c" stroke="#4d1d14" stroke-width="2"/></g>'


TEXT = {
    'en': dict(sits='The goose sits on a tray, seen from above, with both wings spread. One sees only the column at the left, five nests, and a label with 35', hand='Five fingers, and above them the numbers 5, 10, 15, 20 and 25. Beside the hand lies the label 35', hands='Five fingers and two more fingers, with the numbers from 5 to 35 above them',
               open='The tray without the goose: five rows with seven nests in each', turned='The goose sits on the tray the other way round. One sees only the row at the top, seven nests, and the label 35', card='A card with three corners: 35 at the top, 5 and 7 below', egg='One large egg lies in a nest of the tray, and the other nests are empty',
               home='A cloth lies over rows of beans. One sees a column of four beans, and a paper with the number 24'),
    'vi': dict(sits='Cô ngỗng ngồi trên chiếc khay, nhìn từ trên xuống, hai cánh xòe rộng. Chỉ còn thấy cột dọc bên trái có năm ổ và tấm nhãn ghi 35', hand='Năm ngón tay, bên trên ghi các số 5, 10, 15, 20, 25. Cạnh bàn tay có tấm nhãn ghi 35', hands='Năm ngón tay và thêm hai ngón tay nữa, bên trên ghi các số từ 5 đến 35',
               open='Chiếc khay không có cô ngỗng: năm hàng ngang, mỗi hàng bảy ổ', turned='Cô ngỗng ngồi quay đầu về phía ngược lại. Chỉ còn thấy hàng ngang trên cùng có bảy ổ và tấm nhãn ghi 35', card='Tấm thẻ ba góc: số 35 ở trên, số 5 và số 7 ở dưới', egg='Một quả trứng to nằm trong một ổ của chiếc khay, các ổ khác không có gì',
               home='Tấm khăn phủ lên mấy hàng đậu. Chỉ còn thấy một cột bốn hạt đậu và mẩu giấy ghi số 24'),
}


def draw(lang, t, num):
    w, h = tray_size(ROWS, COLUMNS, K)
    left = X - w / 2

    def board(s, **more):
        at = tray(s, X, Y, ROWS, COLUMNS, K, eggs=False, **more)
        label(s, left - 62, Y + 70, NESTS, 34, string=False)
        s.path(f'M{left - 62} {Y + 42} C{left - 62} {Y + 10} {left - 30} {Y + 12} {left + 6} {Y + 10}', stroke='#8d7434', width=3, opacity=0)
        return at

    # 1: only the column at the left can be seen. The wings reach beyond the right edge
    s = Sheet(700, 466)
    cloth(s)
    at = board(s)
    a, b = at(1, 2)[0] - 21 * K, X + w / 2 + 18
    assert a > at(1, 1)[0] + 19.5 * K                                        # the first column is free
    s.add(above((a + b) / 2, Y + 6, b - a + 8, h + 40))
    s.save('01', lang, t['sits'])

    # 2: one hand is full
    s = Sheet(700, 300)
    cloth(s)
    g, tips = palm(300, 206, 5, 1.25)
    s.add(g)
    for (x, y), n in zip(tips, FIVES[:5], strict=True):
        s.text(round(x), round(y + 4), n, size=28, bold=True)
    label(s, 580, 150, NESTS, 44)
    s.save('02', lang, t['hand'])

    # 3: and two fingers more
    s = Sheet(700, 300)
    cloth(s)
    g, tips = palm(210, 206, 5, 1.25)
    q, more = palm(470, 206, 2, 1.25)
    s.add(g, q)
    for (x, y), n in zip(tips + more, FIVES, strict=True):
        s.text(round(x) + (4 if n == 35 else -6 if n == 30 else 0), round(y + 4), n, size=28, bold=True)
    label(s, 620, 150, NESTS, 40)
    s.save('03', lang, t['hands'])

    # 4: the goose has got up
    s = Sheet(700, 466)
    cloth(s)
    board(s)
    s.save('04', lang, t['open'])

    # 5: now she sits the other way round, and only the first row can be seen
    s = Sheet(700, 530)
    cloth(s)
    at = board(s)
    a, b = at(2, 1)[1] - 24 * K, Y + h / 2 + 26
    assert a > at(1, 1)[1] + 19.5 * K
    s.add(above(X, (a + b) / 2 + 2, w + 40, b - a, 180))
    s.save('05', lang, t['turned'])

    # 6: the card with three numbers
    s = Sheet(700, 360)
    cloth(s)
    s.poly([(350, 26), (566, 330), (134, 330)], fill=CREAM, stroke=DARK, width=3)
    for x, y, n in ((350, 130, NESTS), (212, 306, ROWS), (488, 306, COLUMNS)):
        s.text(x, y, n, size=60, bold=True)
    s.save('06', lang, t['card'])

    # 7: what the label does not say
    s = Sheet(700, 466)
    cloth(s)
    at = board(s)
    s.add(egg(*at(3, 5), 1.65, 'plain', 14))
    s.save('07', lang, t['egg'])

    # 8: at home
    s = Sheet(700, 340)
    cloth(s)
    for j in range(4):
        s.add(bean(222, 70 + 66 * j, (-12, 20, -25, 8)[j]))
    s.path('M262 30 Q300 22 340 32 T430 28 T520 34 T600 26 L636 36 Q628 90 640 140 T632 236 T640 300 Q600 314 560 304 T470 308 T380 302 T262 306 Q272 250 262 200 T268 110 Z', fill='#d98f8a', stroke='#8a3f3a', width=2.6)
    s.path('M300 60 Q330 170 306 280 M420 60 Q400 160 430 280 M540 62 Q560 170 534 282', stroke='#b8655f', width=3, opacity=0)
    label(s, 104, 170, 24, 46)
    s.save('08', lang, t['home'])


both(draw, TEXT)
