"""The pictures of S3 7.2: 23 eggs in boxes of 6, and the book that forgot five of them."""
import kit
from landing import CREAM, GOLD, INK, RUST
from market import closed_box, cloth, egg, egg_box, guest, hall, hen, table
from sheet import Sheet, both

EGGS, BOX = 23, 6
FULL, REST = divmod(EGGS, BOX)
assert (FULL, REST) == (3, 5)
PAPER = '#fffdf7'


def book(s, x, y, w, h):
    """An open book from above: two pages with a fold in the middle at x. y is its top."""
    s.rect(x - w / 2 - 9, y - 7, w + 18, h + 16, '#4f8a5b', INK, 2.4, r=8)
    for side in (-1, 1):
        s.path(f'M{x} {y + 6} Q{x + side * w * .25} {y - 8} {x + side * w / 2} {y} V{y + h} Q{x + side * w * .25} {y + h - 8} {x} {y + h + 6} Z', PAPER, INK, 1.8)


def shut_book(x, y):
    """The same book, shut, and it stands on the table."""
    return f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2.4"><rect x="-32" y="-84" width="64" height="84" rx="4" fill="#4f8a5b"/><path d="M-22 -84 V0" stroke-width="2"/><rect x="-10" y="-68" width="32" height="20" rx="3" fill="{PAPER}" stroke-width="1.6"/></g>'


def pencil(x, y, turn):
    return (f'<g transform="translate({x} {y}) rotate({turn})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M0 0 L16 -7 V7 Z" fill="#f0cba8"/><rect x="16" y="-7" width="82" height="14" fill="{GOLD}"/>'
            '<rect x="98" y="-7" width="12" height="14" rx="3" fill="#cf4a3c"/></g>')


def bean(x, y, turn):
    return f'<path d="M-15 -3 C-15 -15 15 -15 15 -2 C15 9 5 10 1 5 C-3 1 -15 11 -15 -3 Z" transform="translate({x} {y}) rotate({turn})" fill="#8f3d33" stroke="{INK}" stroke-width="1.8"/>'


TEXT = {
    'en': dict(boxes='3 boxes', night='Last night', line=(('23', 124), ('÷', 208), ('6', 284), ('=', 356), ('3', 426), ('r', 500), ('5', 560)), names=('eggs', 'in a box', 'full boxes', 'left over'), at=(124, 284, 426, 560),
               p1='Pim stands behind the table with three shut boxes, five eggs and a green book', p2='The open book with one line: 3 boxes', p3='Three full egg boxes from above, and five eggs beside them',
               p4='The line 23 ÷ 6 = 3 r 5, and under each number what it stands for', p5='Three shut boxes with the numbers 6, 12 and 18, and five eggs with a question mark', p6='Pim stands before a grey hen that looks away from him',
               p7='Twenty-three beans, four loops of string and a slip of paper with a pencil'),
    'vi': dict(boxes='3 hộp', night='Tối qua', line=(('23', 112), (':', 188), ('6', 262), ('=', 336), ('3', 402), ('(dư 5)', 548)), names=('quả trứng', 'quả một hộp', 'hộp đầy', 'quả còn lại'), at=(112, 262, 402, 590),
               p1='Ông Pim đứng sau chiếc bàn có ba hộp đậy nắp, năm quả trứng và cuốn sổ xanh', p2='Cuốn sổ mở ra, chỉ có một dòng: 3 hộp', p3='Ba hộp đầy trứng nhìn từ trên xuống, bên dưới là năm quả trứng',
               p4='Dòng 23 : 6 = 3 (dư 5), dưới mỗi số có ghi số ấy đếm gì', p5='Ba hộp đậy nắp với các số 6, 12, 18, và năm quả trứng với dấu hỏi', p6='Ông Pim đứng trước một cô gà mái xám đang quay mặt đi',
               p7='Hai mươi ba hạt đậu, bốn vòng dây và một mẩu giấy với chiếc bút chì'),
}


def draw(lang, t, num):
    # 1: the table in the morning
    s = Sheet(700, 390)
    hall(s, 340)
    s.add(guest('pim', 500, 330, 1.45, -1))
    table(s, 350, 372, 670, 112)
    s.add(*[closed_box(130, 261 - 58 * i) for i in range(FULL)])
    s.add(*[egg(266 + 42 * i, 243) for i in range(REST)], shut_book(604, 260))
    s.save('01', lang, t['p1'])

    # 2: the line that Oliver wrote
    s = Sheet(700, 330)
    cloth(s)
    book(s, 350, 46, 560, 230)
    s.text(210, 96, t['night'], size=22)
    s.text(210, 170, t['boxes'], size=46, bold=True)
    for i in range(1, 6):
        s.line(374, 62 + 36 * i, 606, 62 + 36 * i, '#d5dfe6', 2)
    s.add(pencil(420, 250, -24))
    s.save('02', lang, t['p2'])

    # 3: last night
    s = Sheet(700, 360)
    cloth(s)
    for i in range(FULL):
        egg_box(s, 128 + 222 * i, 158, 1.15)
    s.add(*[egg(350 + 56 * (i - 2), 290, 1.1) for i in range(REST)])
    s.save('03', lang, t['p3'])

    # 4: the whole line
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, CREAM)
    s.rect(40, 34, 620, 182, PAPER, INK, 2, r=10)
    for words, x in t['line']:
        s.text(x, 112, words, size=56, bold=True)
    for name, x in zip(t['names'], t['at'], strict=True):
        s.line(x, 128, x, 152, RUST, 3)
        s.text(x, 178, name, RUST, size=21, bold=True)
    s.save('04', lang, t['p4'])

    # 5: Pim counts from the book
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, CREAM)
    for i in range(FULL):
        x = 84 + 142 * i
        s.add(closed_box(x, 130, .84))
        s.text(x, 192, num(BOX * (i + 1)), size=34, bold=True)
    s.add(*[egg(484 + 42 * i, 113) for i in range(REST)])
    s.text(568, 192, '?', RUST, size=38, bold=True)
    s.save('05', lang, t['p5'])

    # 6: Rosa
    s = Sheet(700, 330)
    hall(s, 290)
    s.add(guest('pim', 250, 312, 1.5, 1, 0), hen(470, 312, 1.5, 1, 'grey'))
    s.save('06', lang, t['p6'])

    # 7: at home
    s = Sheet(700, 360)
    cloth(s, '#f3dfb8')
    for x in (86, 212, 338, 464):
        s.ring(x, 102, 57, 57, '#3f78b5', 5, '')
    s.rect(544, 46, 124, 112, PAPER, INK, 2, r=5)
    s.add(pencil(562, 132, -38))
    places = [(76 + 50 * (i % 12) + 25 * (i // 12), 230 + 62 * (i // 12)) for i in range(EGGS)]
    assert len(set(places)) == EGGS
    s.add(*[bean(x, y, (i * 53) % 140 - 70) for i, (x, y) in enumerate(places)])
    s.save('07', lang, t['p7'])


both(draw, TEXT)
