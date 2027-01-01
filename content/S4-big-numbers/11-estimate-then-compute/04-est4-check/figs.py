"""The pictures of S4 11.4: a calculating machine, a page with seven columns, and two answers that look alike. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from landing import RUST
from lighthouse import room
from sheet import INK, Sheet, both
from sums import ASKED, CARDS, COLUMNS, LETTERS, PRINTED

sys.path.append(str(Path(__file__).parents[1]))
from office import desk, eleanor, letters, machine, sheet

TEXT = {
    'en': dict(about='about', box=('{} letters on this page', 'and not one mistake'), later=('Yesterday there were', '{} letters on this page,', 'and one mistake.'), titles=(
        'Alice stands at a calculating machine with ten keys, a window and a crank', 'A page with seven columns, above the first stands 608, and the machine shows 476', 'The key 0 stays down, and the strip of paper says 68 times 7', 'The machine shows 4256, and on the slip stands about 4200', 'A box in the newspaper: 4265 letters on this page and not one mistake',
        '608 times 7, with 8 times 7 marked, and the cards 4256 and 4265', 'The box of the next day: 4256 letters, and one mistake', 'Three slips of the machine')),
    'vi': dict(about='khoảng', box=('Trang này có {} chữ cái', 'và không một lỗi nào'), later=('Trang báo hôm qua', 'có {} chữ cái', 'và một lỗi sai.'), titles=(
        'Alice đứng bên chiếc máy tính có mười phím, một ô cửa sổ và một tay quay', 'Trang báo có bảy cột, trên cột đầu ghi 608, còn máy thì hiện 476', 'Phím số 0 bị kẹt, và băng giấy ghi 68 nhân 7', 'Máy hiện 4256, trên mẩu giấy ghi khoảng 4200', 'Một ô tin trên báo: trang này có 4265 chữ cái và không một lỗi nào',
        '608 nhân 7, có tô màu 8 nhân 7, và hai tấm thẻ 4256 và 4265', 'Ô tin hôm sau: 4256 chữ cái và một lỗi sai', 'Ba mẩu giấy của chiếc máy')),
}


def draw(lang, t, num):
    title = iter(t['titles'])

    s = Sheet(700, 400)
    room(s, 700, 290, (110, 70))
    desk(s, 250, 290, 420, 90)
    s.add(machine(450, 291, 1.15, ''), kit.person('alice', 170, 384, 1.6, 1, 55))
    s.save('01', lang, next(title))

    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#ece6dc')
    sheet(s, 24, 20, 430, 360)
    for c in range(COLUMNS):
        x = 38 + 58 * c
        s.text(x + 25, 52, LETTERS if c == 0 else '?', RUST, size=21, bold=True)
        letters(s, x, 74, 48, 24)
    s.rect(132, 306, 214, 56, '#fff', INK, 2.4)
    s.add(machine(576, 380, .88, ASKED * COLUMNS, 0, size=44))
    s.save('02', lang, next(title))

    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#ece6dc')
    s.add(machine(226, 384, 1.72, ASKED * COLUMNS, 0))
    sheet(s, 470, 120, 206, 130)
    s.text(573, 178, f'{ASKED} × {COLUMNS}', size=42, bold=True)
    s.text(573, 228, f'= {ASKED * COLUMNS}', size=42, bold=True)
    s.save('03', lang, next(title))

    s = Sheet(700, 400)
    room(s, 700, 290, None)
    desk(s, 190, 290, 320, 90)
    s.add(machine(350, 291, 1.1, LETTERS * COLUMNS), kit.person('alice', 92, 384, 1.5, 1, 40), eleanor(604, 384, 1.5, -1))
    sheet(s, 14, 30, 210, 84, turn=-3)
    s.text(119, 82, f"{t['about']} {600 * COLUMNS}", size=30, bold=True)
    s.save('04', lang, next(title))

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#fffdf7')
    for x in (16, 484):
        letters(s, x, 24, 200, 29)
    letters(s, 246, 24, 208, 6)
    letters(s, 246, 240, 208, 5)
    s.rect(118, 80, 464, 144, '#fff', INK, 5)
    s.text(350, 142, t['box'][0].format(PRINTED), size=32, bold=True)
    s.text(350, 192, t['box'][1], size=32, bold=True)
    s.save('05', lang, next(title))

    s = Sheet(700, 370)
    s.rect(0, 0, 700, 370, '#ece6dc')
    for x, sign, c in ((206, '6', INK), (254, '0', INK), (302, '8', RUST), (364, '×', INK), (426, '7', RUST)):
        s.text(x, 128, sign, c, size=80, bold=True)
    s.path('M302 146 Q364 200 426 146', stroke=RUST, width=4)
    s.text(364, 212, 56, RUST, size=34, bold=True)
    for x, n in ((90, LETTERS * COLUMNS), (390, PRINTED)):
        sheet(s, x, 240, 220, 104)
        for i, d in enumerate(str(n)):
            s.text(x + 44 + 44 * i, 314, d, RUST if i == 3 else INK, size=62, bold=True)
    s.save('06', lang, next(title))

    s = Sheet(700, 380)
    room(s, 700, 290, None)
    sheet(s, 40, 26, 430, 200)
    s.rect(54, 40, 402, 172, 'none', INK, 5)
    for i, words in enumerate(t['later']):
        s.text(255, 86 + 48 * i, words.format(LETTERS * COLUMNS), size=29, bold=True)
    s.add(kit.person('alice', 545, 366, 1.45, -1, 45), eleanor(636, 366, 1.45, -1))
    s.save('07', lang, next(title))

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#cfe2e3')
    for i, (a, b, c) in enumerate(CARDS):
        x = 18 + 226 * i
        sheet(s, x, 34, 210, 176)
        s.text(x + 105, 104, f'{a} × {b}', size=44, bold=True)
        s.text(x + 105, 174, f'= {c}', size=44, bold=True)
    s.save('08', lang, next(title))


both(draw, TEXT)
