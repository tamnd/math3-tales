"""Pictures of S3 5.2: a curtain with pockets on a wagon. Folded it shows two columns, opened once four, opened again eight.

ROWS, START and the set of full pockets are the data. A pocket is (row, column), and the columns are counted from the left.
"""
import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD
from market import cart, cloth, donkey, egg, guest, hen, label, nest, rack, yard
from sheet import Sheet, both

ROWS, START = 7, 2
WIDTHS = (START, START * 2, START * 4)
CELL = 36
assert [ROWS * w for w in WIDTHS] == [14, 28, 56]
CLOTH, POCKET, SEAM = '#e9b9a0', '#cf8c6e', '#8e4f36'


def pocket(x, y, full, k=1.0):
    """One pocket of the curtain, a square of CELL times k with its middle at (x, y). An egg looks out of a full one."""
    g = f'<path d="M{x - 12 * k:.1f} {y - 3 * k:.1f} Q{x:.1f} {y + 5 * k:.1f} {x + 12 * k:.1f} {y - 3 * k:.1f} Z" fill="#7a4028"/>'
    if full:
        g = egg(x, y - 2 * k, .74 * k)
    return g + (f'<path d="M{x - 13 * k:.1f} {y - 3 * k:.1f} Q{x:.1f} {y + 5 * k:.1f} {x + 13 * k:.1f} {y - 3 * k:.1f} L{x + 11 * k:.1f} {y + 15 * k:.1f} H{x - 11 * k:.1f} Z" fill="{POCKET}" stroke="{SEAM}" stroke-width="{1.8 * k:.1f}" stroke-linejoin="round"/>'
                f'<circle cx="{x:.1f}" cy="{y + 8 * k:.1f}" r="{2 * k:.1f}" fill="{GOLD}"/>')


def curtain(s, x, y, columns, full, k=1.0, folds=True):
    """The open part of the curtain, its top left corner at (x, y). full: the number of full columns. It returns at(row, column)."""
    c = CELL * k
    w, h = columns * c, ROWS * c
    for layer in ((2, 1) if columns == 2 else (1,) if columns == 4 else ()):       # what is still folded behind looks out below
        s.rect(x + 4 * layer, y + 5 * layer, w, h, '#c99a82', SEAM, 1.6)
    s.rect(x, y, w, h, CLOTH, SEAM, 2.4)
    at = lambda row, column: (x + (column - .5) * c, y + (row - .5) * c)
    s.add(*(pocket(*at(row, column), column <= full, k) for row in range(1, ROWS + 1) for column in range(1, columns + 1)))
    if folds:
        for column in range(2, columns, 2):
            s.line(x + column * c, y, x + column * c, y + h, '#fff6ea', 4)
            s.line(x + column * c, y, x + column * c, y + h, SEAM, 1.8, '7 5')
    return at


def wagon(s, x, y, columns, full):
    """Two carts hooked together, with a rod on two posts. The curtain hangs from the rod, and x is the left post."""
    s.add(cart(x + 82, y, .9), cart(x + 232, y, .9))
    s.rect(x, y - 318, 9, 270, WOOD, DARK, 2)
    s.rect(x + 306, y - 318, 9, 270, WOOD, DARK, 2)
    s.rect(x - 12, y - 326, 340, 10, WOOD, DARK, 2, r=4)
    for i in range(columns + 1):
        s.ring(x + 13 + i * CELL, y - 314, 4, 7, DARK, 2, '')
    return curtain(s, x + 13, y - 308, columns, full)


def note(s, x, y, words, size=40, turn=-4):
    s.add(f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-68" y="-46" width="136" height="92" rx="3" fill="{CREAM}" stroke="{DARK}" stroke-width="2.6"/>{egg(40, 12, .85)}'
          f'<text x="-18" y="24" font-family="Helvetica, Arial, sans-serif" font-size="{size}" font-weight="bold" text-anchor="middle" fill="{INK}">{words}</text><circle cx="0" cy="-36" r="5" fill="{RUST}" stroke="{DARK}"/></g>')


def sheet_of_dots(s, x, y, columns, filled):
    """Paper that was folded two times, with the folds and the dots."""
    c = 22
    for layer in ((2, 1) if columns == 2 else (1,) if columns == 4 else ()):
        s.rect(x + 4 * layer, y + 4 * layer, columns * c, ROWS * c, '#dcd6c6', INK, 1.4)
    s.rect(x, y, columns * c, ROWS * c, '#fff', INK, 2)
    for column in range(2, columns, 2):
        s.line(x + column * c, y, x + column * c, y + ROWS * c, '#8a8a8a', 2, '6 5')
    for row in range(ROWS):
        for column in range(filled):
            s.dot(x + (column + .5) * c, y + (row + .5) * c, RUST, 6)


TEXT = {
    'en': dict(facts=['7 × 2 = 14', '7 × 4 = 28', '7 × 8 = 56'], once='28', again='and 28 again',
               t1='A folded curtain with pockets hangs on a wagon. One sees two columns with seven pockets each, and an egg in every pocket',
               t2='The curtain is opened once. At the left are two full columns, at the right two empty ones',
               t3='The curtain is opened again. At the left are four full columns, at the right four empty ones',
               t4='A note with the number 416 and an egg hangs at the nests. Three hens sit there, and a fourth one has her head under her wing',
               t5='At the left two full racks of ten and eight eggs beside them, at the right the same again',
               t6='Four full racks, and a fifth rack with a red frame that is full now too. Six eggs are still loose',
               t7='The full curtain with eight columns. Lines below it show two, four and eight columns: 14, 28 and 56',
               t8='The donkey in front of the wagon has turned round and looks at the full curtain',
               t9='Three steps with paper: folded with two columns of dots, opened once, opened twice'),
    'vi': dict(facts=['2 × 7 = 14', '4 × 7 = 28', '8 × 7 = 56'], once='28', again='thêm 28',
               t1='Tấm rèm có túi treo trên xe, đang gập lại. Nhìn thấy hai cột, mỗi cột bảy túi, túi nào cũng có một quả trứng',
               t2='Tấm rèm mở ra một lần. Bên trái hai cột đầy, bên phải hai cột trống',
               t3='Tấm rèm mở thêm lần nữa. Bên trái bốn cột đầy, bên phải bốn cột trống',
               t4='Tờ giấy ghi số 416 và hình quả trứng treo cạnh các ổ. Ba con gà mái ngồi đó, con thứ tư giấu đầu dưới cánh',
               t5='Bên trái hai vỉ mười đầy trứng và tám quả lẻ, bên phải cũng y như thế',
               t6='Bốn vỉ đầy trứng, và vỉ thứ năm trong khung đỏ giờ cũng đầy. Còn sáu quả để lẻ',
               t7='Tấm rèm đầy trứng có tám cột. Các vạch bên dưới chỉ hai cột, bốn cột và tám cột: 14, 28 và 56',
               t8='Con lừa đứng trước xe, quay lại nhìn tấm rèm đầy trứng',
               t9='Ba bước với tờ giấy: gập lại còn hai cột chấm, mở ra một lần, mở ra hai lần'),
}


def draw(lang, t, num):
    for name, columns, full in (('01', 2, 2), ('02', 4, 2), ('03', 8, 4)):
        s = Sheet(700, 390)
        yard(s, 250)
        x = 190
        if name == '01':
            s.add(kit.person('alice', 545, 366, 1.3, -1, 20))
        wagon(s, x, 366, columns, full)
        s.add(guest('quin', x + 380 if name != '02' else 380, 376, 1.3, -1, 45) if name != '01' else guest('quin', 340, 376, 1.3, -1, 45))
        if name != '01':
            s.add(kit.person('oliver', 92, 372, 1.35, 1, 30 if name == '02' else -50))
        s.save(name, lang, t['t' + name[1]])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#d8ab72')
    for y in range(0, 250, 42):
        s.line(0, y, 700, y, '#b98a50', 2)
    s.rect(0, 262, 700, 68, '#a97a48')
    s.line(0, 262, 700, 262, DARK, 3)
    note(s, 350, 92, str(2 * 2) + str(2 * 8), 46)
    for x, colour, asleep in ((110, 'brown', False), (275, 'white', False), (440, 'grey', True), (600, 'brown', False)):
        s.add(nest(x, 300, 0, 1.15), hen(x, 268, 1.25, 1 if x < 350 else -1, colour, asleep, True))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 258)
    cloth(s)
    for side, x in enumerate((180, 520)):
        for i in range(2):
            rack(s, x, 50 + 46 * i, .58)
        s.add(*(egg(x - 91 + 26 * i, 156, .8) for i in range(8)))
        label(s, x, 214, t['again'] if side else t['once'], 24)
    s.line(350, 30, 350, 234, '#fff', 4)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 220)                                            # ten of the sixteen loose eggs fill one more rack
    cloth(s)
    left = 2 * (28 % 10) - 10
    assert left == 6 == 56 - 5 * 10
    for x, y in ((180, 46), (520, 46), (180, 92), (520, 92), (180, 160)):
        rack(s, x, y, .58)
    s.rect(14, 135, 332, 50, 'none', RUST, 4, r=14)
    s.add(*(egg(520 - 91 + 26 * i, 160, .8) for i in range(left)))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 462)
    cloth(s)
    k, x, y = 1.06, 46, 28
    c = CELL * k
    curtain(s, x, y, 8, 8, k)
    for i, (w, words) in enumerate(zip(WIDTHS, t['facts'], strict=True)):
        a, b, yy = x + 2, x + w * c - 2, y + ROWS * c + 32 + 48 * i
        s.path(f'M{a} {yy - 9} V{yy + 9} M{a} {yy} H{b:.1f} M{b:.1f} {yy - 9} V{yy + 9}', stroke=INK, width=3.6, opacity=0)
        label(s, 490, yy, words, 26, 190)
        s.line(b + 6, yy, 393, yy, INK, 1.6, '3 6') if w < 8 else None
    s.add(guest('quin', 590, 282, 1.5, -1, 20))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 390)
    yard(s, 250, False)
    wagon(s, 60, 366, 8, 8)
    s.add(donkey(520, 366, 1.1, -1))
    s.save('08', lang, t['t8'])

    s = Sheet(700, 214)
    s.rect(0, 0, 700, 214, '#cfe2e3')
    for i, (x, columns, filled) in enumerate(((60, 2, 2), (210, 4, 4), (430, 8, 8))):
        sheet_of_dots(s, x, 30, columns, filled if i < 2 else 4)
        if i:
            s.arrow(x - 48, 107, x - 14, 107, INK, 3.5)
    s.save('09', lang, t['t9'])


both(draw, TEXT)
