"""The pictures of the workshop of S4 Chapter 6. Each division is calculated by steps() of pier.py and drawn in the way of each language's schools."""
import sys
from pathlib import Path

import kit
from landing import foam
from lighthouse import LEAF, bubble, guest, horn, packs, quay, room
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from pier import INK, page, ship, steps, written  # noqa: E402

TABLE = '#d6e3cf'
LIST = [24 * i for i in range(1, 10)]
TEXT = {
    'en': dict(sign='÷', play='Seven tins, three rolls and eight single peppermints on the quay, and six boats', dice='One red dice with four dots, three white dice with two, three and five dots, and three empty boxes before the sign ÷ 4',
               book='An open booklet: at the left the harbour master shouts, at the right stands the first round of 746 divided by 3', shout=('TWO EACH!', 'SIX GONE!', 'ONE LEFT!', 'OPEN IT!'), heap='Three tins, four rolls and five single peppermints, and three boats',
               paws='The written division of 868 by 7 with the quotient 124; three digits are hidden under black paw prints', notes='Four notes: 456 ÷ 6, 618 ÷ 6, 734 ÷ 9 and 913 ÷ 8', log='Three lines of the logbook: 612 ÷ 6 = 12, 434 ÷ 7 = 62 and 545 ÷ 5 = 19',
               three='Three pictures: a covered basket with 75 eggs and a box for six, 75 centimetres of string and a piece of 6 centimetres, a closed sack with 75 cherries, six plates and a cat', cm='75 cm', piece='6 cm', seven='Seven boats, each with the number 45, and a small heap under a cloth with a question mark',
               list='A list of the twenty-fours from 24 to 216, and beside it 864 divided by 24 without a quotient', door='Oliver holds a strip of paper with the line 3 × 6 − 2 ÷ 4 in front of the brass speaking tube', line='3 × 6 − 2 ÷ 4'),
    'vi': dict(sign=':', play='Bảy hộp, ba thỏi, tám viên kẹo bạc hà lẻ trên bến và sáu chiếc thuyền', dice='Một con xúc xắc đỏ bốn chấm, ba con trắng hai chấm, ba chấm, năm chấm, và ba ô trống đứng trước dấu chia cho 4',
               book='Một cuốn sổ nhỏ mở ra: bên trái bà trưởng bến đang hô, bên phải là lượt chia đầu tiên của 746 chia cho 3', shout=('CHIA! ĐƯỢC HAI!', 'NHÂN! HẾT SÁU!', 'TRỪ! CÒN MỘT!', 'MỞ RA! HẠ BỐN!'), heap='Ba hộp, bốn thỏi, năm viên kẹo bạc hà lẻ và ba chiếc thuyền',
               paws='Phép chia 868 cho 7 đã đặt tính, thương là 124; ba chữ số bị vết chân mèo màu đen che mất', notes='Bốn mảnh giấy: 456 : 6, 618 : 6, 734 : 9 và 913 : 8', log='Ba dòng trong sổ bến: 612 : 6 = 12, 434 : 7 = 62 và 545 : 5 = 19',
               three='Ba hình: giỏ phủ khăn đựng 75 quả trứng và hộp đựng sáu quả, 75 xăng-ti-mét dây và một đoạn 6 xăng-ti-mét, túi buộc kín đựng 75 quả anh đào, sáu cái đĩa và một con mèo', cm='75 cm', piece='6 cm', seven='Bảy chiếc thuyền, chiếc nào cũng ghi số 45, và một đống nhỏ phủ khăn có dấu hỏi',
               list='Bảng nhân với 24, từ 24 đến 216, bên cạnh là phép chia 864 cho 24 chưa có thương', door='Oliver cầm dải giấy ghi 3 × 6 − 2 : 4 đứng trước ống nói bằng đồng', line='3 × 6 − 2 : 4'),
}


def die(x, y, a, dots, colour='#ffffff', dot=INK):
    """A dice with its upper left corner at (x, y)."""
    spots = {1: 'e', 2: 'ai', 3: 'aei', 4: 'acgi', 5: 'acegi', 6: 'acdfgi'}[dots]
    g = f'<rect x="{x}" y="{y}" width="{a}" height="{a}" rx="{a * .17:.1f}" fill="{colour}" stroke="{INK}" stroke-width="2.4"/>'
    for spot in spots:
        row, column = divmod('abcdefghi'.index(spot), 3)
        g += f'<circle cx="{x + a * (.25 + .25 * column):.1f}" cy="{y + a * (.25 + .25 * row):.1f}" r="{a * .085:.1f}" fill="{dot}"/>'
    return g


def paw(x, y, k=1.0, turn=0):
    """The print of a wet black paw that covers one digit."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" fill="#26211f"><ellipse cy="6" rx="21" ry="18"/><ellipse cx="-21" cy="-12" rx="7" ry="10"/><ellipse cx="-8" cy="-21" rx="7.5" ry="11"/><ellipse cx="8" cy="-21" rx="7.5" ry="11"/><ellipse cx="21" cy="-12" rx="7" ry="10"/></g>')


def note(s, x, y, w, h, words, size=42, turn=0):
    s.add(f'<g transform="rotate({turn} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#fffdf4" stroke="{INK}" stroke-width="2"/><text x="{x + w / 2}" y="{y + h / 2 + size * .35:.1f}" text-anchor="middle" font-size="{size}" font-weight="700" fill="{INK}">{words}</text></g>')


def draw(lang, t, num):
    div, vi = t['sign'], lang == 'vi'

    # 1: what the play begins with, as things on the quay
    s = Sheet(700, 400)
    quay(s, 190, door_at=None)
    for i in range(6):
        s.add(ship(i + 1, 64 + 114 * i, 130, 1.0, True), foam(64 + 114 * i, 134, 50))
    at = packs(s, 40, 384, tins=7, rolls=3, mints=8, k=1.0, gap=40)
    assert (len(at['tin']), len(at['roll']), len(at['mint'])) == (7, 3, 8) and at['end'] < 690
    s.save('01', lang, t['play'])

    # 2: one throw of the game
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, TABLE)
    s.add(die(50, 36, 108, 4, '#cf4a3c', '#fff'))
    for i, dots in enumerate((2, 3, 5)):
        s.add(die(290 + 130 * i, 36, 108, dots))
    s.rect(130, 190, 440, 110, '#fffdf4', INK, 2, r=6)
    for i in range(3):
        s.rect(164 + 76 * i, 212, 62, 66, '#fff', '#c2410c', 3, r=6)
    s.text(434, 266, div, size=58, bold=True)
    s.text(506, 266, 4, size=58, bold=True)
    s.save('02', lang, t['dice'])

    # 3: the booklet, first pair of pages
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, TABLE)
    s.rect(18, 18, 664, 394, '#26365e', '#1a2440', 2.4, r=9)
    s.rect(28, 28, 322, 374, '#fffdf4', '#8a8276', 1.6)
    s.rect(350, 28, 322, 374, '#fffdf4', '#8a8276', 1.6)
    bubble(s, 50, 48, 280, 186, (150, 262), t['shout'], 29, True)
    s.add(guest('sorrel', 120, 396, 1.0, 1, 40))
    assert steps(746, 3)[0] == (0, 7, 2, 6, 1)
    written(s, lang, 746, 3, 392 if not vi else 368, 158, 4, 50 if not vi else 40, 52 if not vi else 46)
    s.save('03', lang, t['book'])

    # 4: puzzle 1
    s = Sheet(700, 380)
    quay(s, 190, door_at=None)
    for i in range(3):
        s.add(ship(i + 1, 130 + 220 * i, 130, 1.1, True), foam(130 + 220 * i, 134, 60))
    at = packs(s, 90, 364, tins=3, rolls=4, mints=5, k=1.15, gap=60)
    assert at['end'] < 690
    s.save('04', lang, t['heap'])

    # 5: puzzle 2
    s = Sheet(700, 620 if not vi else 380)
    s.rect(0, 0, 700, s.h, '#dcbb8c')
    page(s, 150, 24, 400, s.h - 54)
    at = written(s, lang, 868, 7, 222 if not vi else 184, 146 if not vi else 104, None, 52 if not vi else 48, 54, INK)
    for place, turn in ((('n', 1), -14), (('q', 1), 10), (('d', 0), 22)):
        x, y = at[place]
        s.add(paw(x, y - 16, .84, turn))
    assert at['bottom'] < s.h - 36
    s.save('05', lang, t['paws'])

    # 6: puzzle 3
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, TABLE)
    for (n, d), (x, y, turn) in zip(((456, 6), (618, 6), (734, 9), (913, 8)), ((50, 34, -2), (370, 40, 2), (56, 184, 1.5), (366, 188, -1.5)), strict=True):
        note(s, x, y, 284, 108, f'{n} {div} {d}', 58, turn)
    s.save('06', lang, t['notes'])

    # 7: puzzle 4
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#dcbb8c')
    page(s, 80, 26, 540, 270, False)
    for i, (n, d, q) in enumerate(((612, 6, 12), (434, 7, 62), (545, 5, 19))):
        s.text(350, 98 + 80 * i, f'{n} {div} {d} = {q}', size=56, bold=True)
        s.line(100, 116 + 80 * i, 600, 116 + 80 * i, '#d9e4ea', 2)
    s.save('07', lang, t['log'])

    # 8: puzzle 5
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, TABLE)
    for i in range(3):
        s.rect(14 + 228 * i, 20, 216, 360, '#fffdf4', INK, 2, r=10)
    s.path('M62 158 Q122 62 182 158', stroke='#8a6238', width=7, opacity=0)          # a covered basket: nobody can count the eggs
    s.path('M44 154 H200 L184 236 H60 Z', fill='#c99a5b', stroke=INK, width=2.2)
    for i in range(3):
        s.line(50 + 4 * i, 174 + 20 * i, 194 - 4 * i, 174 + 20 * i, '#8a6238', 2)
    s.path('M40 162 Q60 122 122 122 Q184 122 204 162 L180 176 L152 162 L122 178 L92 162 L64 176 Z', fill='#fff', stroke=INK, width=2.2)
    s.add(f'<ellipse cx="122" cy="146" rx="11" ry="14" fill="#f3dfc4" stroke="{INK}" stroke-width="1.8"/>')
    s.text(122, 72, 75, size=44, bold=True)
    s.path('M40 280 H204 L192 352 H52 Z', fill='#a9bd8a', stroke=INK, width=2.2)
    for i in range(6):
        s.add(f'<ellipse cx="{76 + 46 * (i % 3)}" cy="{290 + 30 * (i // 3)}" rx="19" ry="12" fill="#7f9462" stroke="{INK}" stroke-width="1.6"/>')
    s.text(350, 72, t['cm'], size=44, bold=True)
    s.path('M264 118 H436 Q446 136 436 154 H264 Q254 172 264 190 H436', stroke='#c2410c', width=7, opacity=0)
    s.path('M308 304 H392', stroke='#c2410c', width=7, opacity=0)
    s.line(308, 290, 308, 318, INK, 2.4)
    s.line(392, 290, 392, 318, INK, 2.4)
    s.text(350, 354, t['piece'], size=34, bold=True)
    s.path('M560 108 Q504 132 520 212 Q578 228 636 212 Q652 132 596 108 Z', fill='#efe2c4', stroke=INK, width=2.2)       # a sack that is tied up
    s.path('M550 90 Q578 102 606 90 L596 110 H560 Z', fill='#efe2c4', stroke=INK, width=2.2)
    s.line(558, 109, 598, 109, '#c2410c', 5)
    for x, y in ((564, 182), (592, 176)):                # a picture of two cherries on it
        s.add(f'<path d="M{x} {y - 10} Q{x + 4} {y - 30} 582 138" fill="none" stroke="{LEAF}" stroke-width="2.6"/><circle cx="{x}" cy="{y}" r="12" fill="#b3202c" stroke="{INK}" stroke-width="1.6"/>')
    s.text(578, 72, 75, size=44, bold=True)
    for i in range(6):
        s.add(f'<ellipse cx="{516 + 62 * (i % 3)}" cy="{254 + 42 * (i // 3)}" rx="26" ry="15" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.add(kit.cat(578, 374, .84, '#e8923a', 1))
    s.save('08', lang, t['three'])

    # 9: puzzle 6
    s = Sheet(700, 430)
    quay(s, 300, door_at=None)
    s.rect(0, 0, 700, 294, '#9dcbd8')
    for i in range(7):
        x, y = (82 + 178 * i, 112) if i < 4 else (171 + 178 * (i - 4), 246)
        s.add(ship(i + 1, x, y, 1.02), foam(x, y + 4, 56))
        s.rect(x - 32, y - 10, 64, 34, '#fffdf4', INK, 2, r=5)
        s.text(x, y + 18, 45, size=30, bold=True)
    s.path('M262 412 Q280 340 350 336 Q420 340 438 412 Z', fill='#c9574a', stroke=INK, width=2.4)
    s.text(350, 402, '?', '#fff', size=54, bold=True)
    s.save('09', lang, t['seven'])

    # 10: puzzle 7
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#dcbb8c')
    page(s, 26, 26, 240, 376, False)
    for i, value in enumerate(LIST):
        left = f'24 × {i + 1}' if vi else f'{i + 1} × 24'
        s.text(44, 66 + 39 * i, f'{left} = {value}', at='start', size=29, bold=True)
    page(s, 300, 26, 372, 376)
    written(s, lang, 864, 24, 322 if not vi else 316, 190 if not vi else 130, 0, 48, 50)
    s.save('10', lang, t['list'])

    # 11: the next door
    s = Sheet(700, 360)
    room(s, None, 240, None)
    s.add(horn(560, 190, 1.9).replace('translate(560.0 190.0)', 'translate(620 180) scale(-1 1)'), f'<path d="M700 180 H626" stroke="#7a5a1c" stroke-width="27"/><path d="M700 180 H622" stroke="{"#c9a03a"}" stroke-width="22"/>')
    s.add(kit.person('oliver', 110, 346, 1.6, 1, 16))
    s.rect(172, 218, 350, 72, '#fffdf4', INK, 2.2, r=4)
    s.text(347, 270, t['line'], size=50, bold=True)
    s.save('11', lang, t['door'])


assert LIST[2] == 72 and LIST[5] == 144

if __name__ == '__main__':
    both(draw, TEXT)
