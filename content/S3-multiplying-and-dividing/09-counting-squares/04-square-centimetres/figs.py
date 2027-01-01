"""The pictures of S3 9.4: a felt of 12 square centimetres, and a floor of 20 square metres at the scale of 1 pixel to 1 centimetre."""
import kit
from market import CREAM, DARK, FELT, GOLD, cloth, squares
from sheet import Sheet, both

EDGE, BOARD, STONE, JOINT = '#3f6b43', '#cda678', '#b3b7b6', '#6f7574'
FELT_ROWS, FELT_COLUMNS = 3, 4
PATCH_ROWS, PATCH_COLUMNS = 15, 20              # what Oliver has covered at noon, in squares of 1 cm
FLOOR_ROWS, FLOOR_COLUMNS = 4, 5                # the floor in squares of 1 m
M = 100                                         # 1 m of the floor is 100 wide, so 1 cm is 1 wide
assert FELT_ROWS * FELT_COLUMNS == 12 and PATCH_ROWS * PATCH_COLUMNS == 300 and FLOOR_ROWS * FLOOR_COLUMNS == 20

TEXT = {
    'en': dict(a='A label with the words: felt for an egg, 12 squares. Below it a felt of twelve large squares and a felt of twelve small ones', b='A square with sides of one centimetre on a ruler, and a finger',
               c='An egg and a felt with rows of small squares', d='The floor from above, with a small green patch in one corner', e='The green patch from near by, and a plate',
               f='The floor with large squares of chalk, and the cat on one of them', g='A stamp, a door, a slice of bread and a carpet', order='Felt for one egg, 12 squares', here='The workshop from above'),
    'vi': dict(a='Một tấm nhãn ghi: nỉ lót một quả trứng, 12 ô. Bên dưới là tấm nỉ mười hai ô to và tấm nỉ mười hai ô nhỏ', b='Một ô vuông cạnh một xăng-ti-mét đặt trên thước kẻ, và một ngón tay',
               c='Một quả trứng và tấm nỉ có các hàng ô nhỏ', d='Sàn nhà nhìn từ trên xuống, ở một góc có một mảng xanh lá nhỏ', e='Mảng xanh lá nhìn gần, và một cái đĩa',
               f='Sàn nhà kẻ những ô to bằng phấn, mèo ngồi trên một ô', g='Con tem, cánh cửa, lát bánh mì và tấm thảm', order='Nỉ lót một quả trứng, 12 ô', here='Xưởng nhìn từ trên xuống'),
}


def stones(s, x, y):
    """The floor from above, 5 m wide and 4 m deep."""
    w, h = FLOOR_COLUMNS * M, FLOOR_ROWS * M
    s.rect(x, y, w, h, STONE, JOINT, 5)
    for k in range(13):                                 # rows of stones, not as high as 1 m, so that nobody counts them as squares
        top = y + k * h / 13
        s.line(x, top, x + w, top, '#a5aaa9', 1)
        for j in range(8):
            a = x + 22 + j * 64 + (k * 37) % 41
            if a < x + w:
                s.line(a, top, a, top + h / 13, '#a5aaa9', 1)


def patch(s, x, y):
    s.rect(x, y, PATCH_COLUMNS, PATCH_ROWS, FELT, EDGE, 1)


def draw(lang, t, num):
    s = Sheet(700, 360)
    cloth(s, BOARD)
    s.rect(155, 24, 390, 56, CREAM, DARK, 2.4, r=6)
    s.text(350, 60, t['order'], size=24, bold=True)
    squares(s, 240, 216, FELT_ROWS, FELT_COLUMNS, 81)        # 4 1/2 times as long as the small ones, so this felt is 18 cm long
    squares(s, 560, 216, FELT_ROWS, FELT_COLUMNS, 18)
    s.save('01', lang, t['a'])

    # the ruler, the square and the finger: 1 cm is 88 wide
    s = Sheet(700, 300)
    cloth(s, '#ead9bd')
    c, x0 = 88, 60
    s.rect(30, 176, 450, 78, '#f3d98b', DARK, 2.4, r=4)
    for k in range(0, 41):
        x = x0 + k * c / 10
        s.line(x, 178, x, 178 + (28 if k % 10 == 0 else 19 if k % 5 == 0 else 11), DARK, 2.2 if k % 10 == 0 else 1.2)
    for k in range(5):
        s.text(x0 + k * c, 236, str(k), size=24, bold=True)
    s.text(446, 236, 'cm', size=22)
    s.rect(x0, 88, c, c, FELT, EDGE, 3)
    # Nora's finger. Its nail is as large as the square
    s.path('M510 291 V120 Q510 40 575 40 Q640 40 640 120 V291 Z', fill='#a86f4a', stroke='#6f4323', width=3)
    s.path('M531 150 V92 Q531 62 575 62 Q619 62 619 92 V150 Q575 164 531 150 Z', fill='#e9c3ab', stroke='#6f4323', width=2.4)
    s.path('M524 214 q52 14 102 0', stroke='#6f4323', width=2.4, opacity=0)
    s.save('02', lang, t['b'])

    s = Sheet(700, 300)
    cloth(s, '#ead9bd')
    c = 42                                      # the egg is 5.7 cm high at this scale
    squares(s, 450, 150, FELT_ROWS, FELT_COLUMNS, c)
    s.add('<g transform="translate(-18 -6) scale(1.12)">')
    s.path('M190 32 C236 32 272 108 272 158 C272 210 238 246 190 246 C142 246 108 210 108 158 C108 108 144 32 190 32 Z', fill='#fdf0da', stroke='#9a7343', width=4)
    s.path('M150 100 Q162 66 184 56', stroke='#fff', width=10, opacity=0, extra='stroke-linecap="round"')
    s.add('</g>')
    s.save('03', lang, t['c'])

    s = Sheet(700, 470)
    s.text(350, 36, t['here'], size=22, bold=True)
    stones(s, 100, 54)
    patch(s, 104, 58)
    s.save('04', lang, t['d'])

    s = Sheet(700, 290)
    cloth(s, STONE)
    c = 13                                      # the squares and the plate, 20 cm across, at the same scale
    squares(s, 190, 145, PATCH_ROWS, PATCH_COLUMNS, c)
    s.add(f'<circle cx="520" cy="145" r="{10 * c}" fill="#fff" stroke="#8a9aa5" stroke-width="3"/><circle cx="520" cy="145" r="{6.2 * c:.0f}" fill="#f7fafb" stroke="#b9c6ce" stroke-width="3"/>')
    s.save('05', lang, t['e'])

    s = Sheet(700, 470)
    s.text(350, 36, t['here'], size=22, bold=True)
    stones(s, 100, 54)
    for k in range(FLOOR_COLUMNS + 1):
        s.line(100 + k * M, 54, 100 + k * M, 54 + FLOOR_ROWS * M, '#fff', 4)
    for k in range(FLOOR_ROWS + 1):
        s.line(100, 54 + k * M, 100 + FLOOR_COLUMNS * M, 54 + k * M, '#fff', 4)
    s.rect(100, 54, FLOOR_COLUMNS * M, FLOOR_ROWS * M, 'none', JOINT, 5)
    patch(s, 104, 58)
    s.add('<circle cx="114" cy="65.5" r="6" fill="#fff" stroke="#3f78b5" stroke-width="1.6"/>', kit.cat(146, 112, .75, look=-1))     # the milk on its tablecloth
    s.save('06', lang, t['f'])

    s = Sheet(700, 270)
    cloth(s)
    s.path('M52 92 h72 v88 h-72 Z', fill='#fff', stroke='#8a8a8a', width=2, extra='stroke-dasharray="5 4"')
    s.rect(60, 100, 56, 72, '#cfe6ee', '#3f78b5', 2)
    s.add(kit.cat(88, 166, .8))
    s.rect(196, 30, 104, 186, '#a9794c', DARK, 4)
    s.rect(210, 46, 76, 66, 'none', DARK, 2.4)
    s.rect(210, 128, 76, 72, 'none', DARK, 2.4)
    s.dot(288, 122, GOLD, 5)
    s.path('M352 196 V126 Q334 122 338 100 Q344 78 396 78 Q448 78 454 100 Q458 122 440 126 V196 Z', fill='#f2d6a0', stroke='#a9692f', width=7)
    s.rect(500, 70, 160, 120, '#b85c4a', '#5b2a20', 3)
    s.rect(514, 84, 132, 92, 'none', '#f3cf73', 4)
    s.poly([(580, 96), (622, 130), (580, 164), (538, 130)], '#f3cf73', '#5b2a20', 2)
    for letter, x in zip('ABCD', (88, 248, 396, 580), strict=True):
        s.text(x, 248, letter, size=24, bold=True)
    s.save('07', lang, t['g'])


both(draw, TEXT)
