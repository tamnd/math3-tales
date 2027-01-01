"""The pictures of 4.5: a letter with a thumb on it, a very small roll of ribbon, and a bag that tears."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))

import kit
from lighthouse import DARK, LEAF, MINT, RUST, room, stairs
from peppermint import at, bag, coin, note, paper, reel
from sheet import Sheet, both
from sums import BILL, CM, COINS, LETTER, METRES, NOTES, OLIVER

TEXT = {
    'en': dict(
        order="Yola's order", letter="The shop's letter", ribbon='green ribbon', m='m', cm='cm', one='1 metre', things=('a room', 'a bed', 'a string', 'a boat'),
        t1="Two papers. Yola's order says 25 m. On the shop's letter stands 2500, and a thumb covers what comes after it.", t2='An empty room with an open window and an open door. Outside on the stairs stand chairs, a table and the cat. A boy has come in with a small roll of ribbon under his arm, and Oliver stands in front of him.',
        t3="The shop's letter without the thumb: 2500 cm", t4='A strip of one metre with a hundred small squares, and a number at every tenth one', t5='At the left twenty-five notes, at the right two hundred and fifty coins in twenty-five columns of ten. One note and one column of coins have a red frame.',
        t6='Oliver on the stairs with a torn bag. Coins are jumping down the steps.', t7='Oliver stands against a measuring board. His head is at 130.', t8='A table with lengths in metres and in centimetres. In each row one number is missing.'),
    'vi': dict(
        order='Cô Yola đặt', letter='Cửa hàng ghi', ribbon='ruy băng xanh', m='m', cm='cm', one='1 mét', things=('căn phòng', 'cái giường', 'sợi dây', 'con thuyền'),
        t1='Hai tờ giấy. Tờ của cô Yola ghi 25 m. Tờ của cửa hàng ghi 2500, phía sau bị một ngón tay cái che mất.', t2='Căn phòng trống không, cửa sổ và cửa ra vào đều mở. Ngoài cầu thang có ghế, bàn và mèo Euclid. Một anh bán hàng vừa vào, cắp một cuộn ruy băng nhỏ bên nách, và Oliver đứng trước mặt anh.',
        t3='Tờ giấy của cửa hàng khi không còn ngón tay cái: 2500 cm', t4='Một dải dài một mét chia thành một trăm ô nhỏ, cứ mười ô lại ghi một số', t5='Bên trái là hai mươi lăm tờ tiền, bên phải là hai trăm năm mươi đồng xu xếp thành hai mươi lăm cột, mỗi cột mười đồng. Một tờ tiền và một cột tiền xu có khung đỏ.',
        t6='Oliver đứng trên cầu thang với cái túi bị thủng. Những đồng xu nảy xuống các bậc.', t7='Oliver đứng sát thước đo. Đầu cậu ở vạch 130.', t8='Bảng ghi độ dài bằng mét và bằng xăng-ti-mét. Hàng nào cũng thiếu một số.'),
}


def letters(s, t, thumb):
    """The letter of the shop, with or without the thumb."""
    x = 360 if thumb else 190
    paper(s, x, 40, 320, 190)
    s.text(x + 160, 82, t['letter'], size=24, bold=True)
    s.line(x + 30, 98, x + 290, 98, LEAF, 3)
    s.text(x + 160, 132, t['ribbon'], size=23)
    s.text(x + 112, 198, str(LETTER), size=56, bold=True)
    if thumb:
        s.add(at(x + 262, 180, 1.2, '<path d="M-44 -6 C-46 -26 -24 -32 -6 -28 L70 -14 L110 -2 V62 L34 44 C10 40 -40 24 -44 -6 Z" fill="#f2c79e"/><path d="M-40 -8 C-40 -20 -26 -24 -14 -22 C-10 -10 -12 2 -18 8 C-30 6 -40 2 -40 -8 Z" fill="#fbe6d2"/>'))
    else:
        s.text(x + 236, 198, t['cm'], size=44, bold=True, colour=RUST)


BOY = ('oliver', dict(coat='#6a4a7c', hair='#26211f', h=130))                # the boy from the shop


def emptied(s):
    """The open window and the open door of the empty room, with the furniture and the cat on the landing outside."""
    s.rect(448, 62, 104, 116, '#dff0f4', DARK, 5)                            # the opening of the window, with its two wings turned into the room
    s.rect(450, 132, 100, 44, '#9dcbd8')
    s.path('M458 148 q8 -6 16 0 M500 160 q8 -6 16 0', stroke='#ffffff', width=2.2)
    for side, x in ((-1, 448), (1, 552)):
        s.poly([(x, 62), (x + side * 40, 44), (x + side * 40, 198), (x, 178)], fill='#dff0f4', stroke=DARK, width=4)
        s.line(x, 120, x + side * 40, 121, DARK, 3)
    s.rect(440, 178, 120, 11, '#c9925a', DARK, 2, r=3)
    s.rect(34, 60, 226, 252, '#f5ead2', DARK, 5)                             # the opening of the door: the landing and the stairs that go on up
    s.path('M36 236 H64 V210 H92 V184 H120 V158 H148 V132 H176 V106 H204 V80 H232 V62 H258 V310 H36 Z', fill='#e6d3ac', stroke='#c9ae7c', width=2)
    s.rect(36.5, 272, 221, 38, '#c9a06a')
    for x in (70, 214):                                                      # the table with a chair on it, the cat on the chair, and a chair beside it
        s.rect(x - 5, 232, 10, 66, '#a97c48', DARK, 2)
    s.rect(56, 222, 172, 13, '#c9925a', DARK, 2.4, r=4)
    chair(s, 112, 222, .86)
    s.add(kit.cat(112, 183, .74))
    chair(s, 190, 222, .86, -1)
    s.poly([(260, 60), (300, 84), (300, 352), (260, 312)], fill='#a97c48', stroke=DARK, width=4)
    s.add('<circle cx="291" cy="222" r="5" fill="#e3b53a" stroke="#5a4632" stroke-width="2"/>')


def chair(s, x, y, k, look=1):
    """A chair of wood, 50 x 92 times k. (x, y) is the floor under the middle of its seat; its back is at the left."""
    s.add(at(x, y, k, '<path d="M-22 0 V-92 M22 0 V-44 M-10 -44 V-4 M12 -44 V-4" fill="none" stroke="#5a4632" stroke-width="8"/><path d="M-22 0 V-92 M22 0 V-44 M-10 -44 V-4 M12 -44 V-4" fill="none" stroke="#c9925a" stroke-width="4.5"/>'
                         '<path d="M-22 -86 H-12 M-22 -70 H-12" stroke="#c9925a" stroke-width="4"/><rect x="-27" y="-50" width="54" height="9" rx="3" fill="#c9925a"/>', look=look))


def draw(lang, t, num):
    s = Sheet(700, 280)
    s.rect(0, 0, 700, 280, '#dcbb8c')
    for y in (70, 140, 210):
        s.line(0, y, 700, y, '#c29c68', 2)
    paper(s, 24, 40, 300, 190)
    s.text(174, 82, t['order'], size=24, bold=True)
    s.line(54, 98, 294, 98, LEAF, 3)
    s.text(174, 132, t['ribbon'], size=23)
    s.text(174, 198, f"{METRES} {t['m']}", size=56, bold=True)
    letters(s, t, True)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 400)
    room(s, 200, 290, None)
    emptied(s)
    s.add(kit.person(BOY, 376, 374, 1.72, 1, arm=-75))
    s.add(f'<g transform="translate(376 374) scale(1.72)" stroke-linecap="round" stroke-linejoin="round">{reel(20, -50, .62)}<path d="M5 -92 L22 -79 L36 -62" fill="none" stroke="#ffffff" stroke-width="11"/>'
          '<path d="M5 -92 L22 -79 L36 -62" fill="none" stroke="#6a4a7c" stroke-width="8"/><circle cx="37" cy="-60" r="4.6" fill="#f0cba8"/><path d="M-18 -117 C-21 -146 15 -147 17 -121 Z" fill="#c2410c" stroke="#5a4632" stroke-width="1.6"/><path d="M-17 -118 L25 -119" stroke="#5a4632" stroke-width="4"/></g>')
    s.add(kit.person('oliver', 590, 376, 1.72, -1, arm=25))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, '#dcbb8c')
    for y in (70, 140, 210):
        s.line(0, y, 700, y, '#c29c68', 2)
    letters(s, t, False)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 220)
    x0, w = 25, 6.4
    s.line(x0, 34, x0 + CM * w, 34, RUST, 4)
    for u in (x0, x0 + CM * w):
        s.line(u, 20, u, 48, RUST, 4)
    s.rect(290, 14, 120, 40, '#ffffff')
    s.text(350, 43, t['one'], size=26, bold=True, colour=RUST)
    for i in range(CM):
        s.rect(round(x0 + w * i, 2), 80, w, 66, ('#5aa873', '#d5ecd6')[i // 10 % 2], '#2c5c3c', .9)
    s.rect(x0, 80, CM * w, 66, 'none', DARK, 2.6)
    for i in range(10, CM + 1, 10):
        s.line(x0 + w * i, 146, x0 + w * i, 162, DARK, 2.4)
        s.text(x0 + w * i - (6 if i == CM else 0), 186, str(i), size=21, bold=True)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 290)
    s.rect(10, 10, 300, 270, '#fff8e6', '#c9b88f', 2, r=14)
    s.rect(324, 10, 366, 270, '#fff8e6', '#c9b88f', 2, r=14)
    s.add(note(160, 50, 1.5))
    s.add(coin(507, 50, 2))
    for i in range(NOTES):
        s.add(note(44 + 58 * (i % 5), 112 + 36 * (i // 5), .84, ''))
    for i in range(COINS):
        s.add(coin(339 + 14 * (i % 25) + (i % 25) * .04, 104 + 17 * (i // 25), .5, ''))
    s.rect(44 - 29, 112 - 18, 58, 36, 'none', RUST, 4, r=4)                  # one note, and the column of ten coins that is worth as much
    s.rect(339 - 8.5, 94, 17, 173, 'none', RUST, 4, r=4)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 430)
    step = stairs(s, 0, 372, 186, 195, 70, 20, windows=False, doors=False, labels=())
    x, y = step(193)
    s.add(kit.person('oliver', x + 14, y, 1.55, -1))
    s.add(bag(x - 58, y - 46, .95))
    s.add(at(x - 58, y - 46, 1, f'<path d="M-15 -3 L-7 -16 L0 -6 L7 -15 L15 -3 Z" fill="{DARK}"/>'))
    for dx, dy in ((-62, -26), (-44, -12), (-78, -8), (-54, 10)):
        s.add(coin(x + dx, y + dy, .8))
    for n in range(186, 192):
        sx, sy = step(n)
        for i, (dx, dy) in enumerate(((-24, 13), (2, 13), (25, 36), (-10, 52), (17, 78))):
            s.add(coin(sx + dx + (n * 5) % 7 - 3, sy - dy - (0 if dy == 13 else (n * 7) % 11), .88 if i % 2 else 1))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 430)
    room(s, 200, 330, (620, 110))
    s.rect(150, 20, 92, 374, '#fff8e6', DARK, 2.6, r=4)
    base, k = 388, 2.4
    for v in range(0, 151, 10):
        y = base - k * v
        s.line(242 - (34 if v % 50 == 0 else 20), y, 242, y, DARK, 2.4)
        if v in (50, 100):
            s.text(180, y + 9, str(v), size=24, bold=True)
    high = base - k * OLIVER
    high_k = k * OLIVER / 116                                                # his head without the tuft of hair is 116 high in kit.person
    s.add(kit.person('oliver', 300, base, high_k, 1))
    s.line(150, high, 352, high, RUST, 5)
    s.text(184, high - 8, str(OLIVER), size=28, bold=True, colour=RUST)
    s.add(kit.person('alice', 500, base, 2.56, -1, arm=40))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 300)
    for i, (w, x) in enumerate(((230, 20), (210, 250), (220, 460))):
        for j in range(5):
            s.rect(x, 14 + 54 * j, w, 54, MINT if j == 0 else '#fffdf7', DARK, 2)
        if i:
            s.text(x + w / 2, 50, t['m' if i == 1 else 'cm'], size=28, bold=True)
    for j, (a, b) in enumerate((('4', '?'), ('2', '?'), ('?', '100'), ('?', '700'))):
        y = 104 + 54 * j
        s.text(135, y, t['things'][j], size=25)
        for x, v in ((355, a), (570, b)):
            s.text(x, y + 1, v, size=30, bold=True, colour=RUST if v == '?' else '#1f2933')
    s.save('08', lang, t['t8'])
    assert BILL == 2500


if __name__ == '__main__':
    both(draw, TEXT)
