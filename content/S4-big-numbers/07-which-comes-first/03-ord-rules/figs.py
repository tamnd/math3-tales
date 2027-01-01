"""The pictures of Who Was at the Plate First?: twenty pancakes, two people who come one after the other, and a cat."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import CREAM, DARK, INK, ROOMS, RUST, guest, room
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from kitchen import at, bare_tray, cook, cup, flat, pancake, slate, table  # noqa: E402

BAKED, OLIVER, ALICE, CAT = 20, 5, 3, 1
LEFT = BAKED - OLIVER - ALICE
assert (LEFT, BAKED - (OLIVER - ALICE)) == (12, 18)
LINE = f'{BAKED} − {OLIVER} − {ALICE}'
CUPS, TRAYS, WANTED = 24, 4, 2
assert (CUPS // TRAYS * WANTED, CUPS // (TRAYS * WANTED)) == (12, 3)

TEXT = {
    'en': dict(cat='In the kitchen stands a plate with a stack of twelve pancakes. Beside it sits Euclid, the black cat, and looks away. Tibor points at the cat. On his slate stands 20 − 5 − 3.',
               again='Twenty pancakes from above, in four rows of five.',
               two='Two stories. In the first one, five pancakes go from the plate to Oliver, and then three go from the plate to Alice. In the second one, five go to Oliver, and three come back to the plate.',
               queue='A queue before the plate with 20 pancakes. Oliver stands first and holds a card with − 5. Alice stands behind him and holds a card with − 3.',
               trays='Twenty-four empty cups stand on two shelves. Under them are four empty trays. Two of them stand beside Vesta, the keeper of the lighthouse.',
               end='On the table stands the large plate with a stack of eleven pancakes. On the floor Euclid sits before a small plate with one pancake. On the slate stands 20 − 5 − 3 − 1.',
               steps='Three steps of paper. On the highest one stand brackets, on the next one times and divided by, and on the lowest one plus and minus. A button lies on the highest step.'),
    'vi': dict(cat='Trong bếp có một đĩa bánh kếp, chồng mười hai chiếc. Mèo đen Euclid ngồi bên cạnh, mắt nhìn đi chỗ khác. Bác Tibor chỉ tay vào mèo. Trên bảng con ghi 20 − 5 − 3.',
               again='Hai mươi chiếc bánh kếp nhìn từ trên xuống, xếp thành bốn hàng, mỗi hàng năm chiếc.',
               two='Hai câu chuyện. Ở câu chuyện thứ nhất, năm chiếc bánh đi từ đĩa sang Oliver, rồi ba chiếc đi từ đĩa sang Alice. Ở câu chuyện thứ hai, năm chiếc sang Oliver, rồi ba chiếc quay lại đĩa.',
               queue='Mọi người xếp hàng trước đĩa 20 chiếc bánh. Oliver đứng đầu, cầm tấm thẻ − 5. Alice đứng sau cậu, cầm tấm thẻ − 3.',
               trays='Hai mươi tư cái chén không trên hai tầng giá. Phía dưới là bốn chiếc khay trống. Hai khay đặt cạnh bác Vesta, người gác hải đăng.',
               end='Trên bàn là đĩa lớn có chồng mười một chiếc bánh kếp. Dưới sàn, mèo Euclid ngồi trước một chiếc đĩa nhỏ có một chiếc bánh. Trên bảng con ghi 20 − 5 − 3 − 1.',
               steps='Ba bậc thang bằng giấy. Bậc cao nhất có dấu ngoặc, bậc giữa có dấu nhân và dấu chia, bậc thấp nhất có dấu cộng và dấu trừ. Trên bậc cao nhất có một cái cúc áo.'),
}


def plate(s, x, y, w=150, h=30):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="#fff" stroke="{INK}" stroke-width="2"/><ellipse cx="{x}" cy="{y}" rx="{w * .34}" ry="{h * .3}" fill="none" stroke="#9fb7c4" stroke-width="1.6"/>')


def suspect(lang, t):
    s = Sheet(700, 400)
    room(s, 0, 300, None)
    table(s, 250, 276, 420, 84)
    plate(s, 180, 268, 170, 26)
    for i in range(LEFT):
        s.add(pancake(180, 268 - i * 14, 1.28))
    s.add(kit.cat(372, 276, 1.75, '#26241f', 1))
    slate(s, 440, 24, 224, 80, (LINE,), 38)
    s.add(cook(566, 388, 1.3, -1, 24))
    s.save('01', lang, t['cat'])


def from_above(lang, t):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#b9895a')
    s.add(f'<ellipse cx="350" cy="180" rx="318" ry="168" fill="#fff" stroke="{INK}" stroke-width="2.6"/><ellipse cx="350" cy="180" rx="292" ry="148" fill="#f4f7f9" stroke="#9fb7c4" stroke-width="2"/>')
    for i in range(BAKED):
        s.add(flat(350 + (i % 5 - 2) * 80, 180 + (i // 5 - 1.5) * 61, 1.32))
    s.save('02', lang, t['again'])


def two_stories(lang, t):
    s = Sheet(700, 490)
    for lane, colour in enumerate(('#fbf3e2', '#eaf1ee')):
        y = lane * 238
        s.rect(0, y, 700, 232 + 20 * lane, colour)
        plate(s, 350, y + 176, 190, 56)
        s.text(350, y + 190, f'{BAKED}', size=40, bold=True)
        s.add(kit.person('oliver', 62, y + 214, 1.3, 1, 20))
        for i in range(OLIVER):
            s.add(flat(158 + i * 38, y + 62, .82))
        s.arrow(268, y + 152, 132, y + 106, RUST, 5, head=17)
        if lane == 0:
            s.add(kit.person('alice', 636, y + 214, 1.3, -1, 20))
            for i in range(ALICE):
                s.add(flat(452 + i * 38, y + 62, .82))
            s.arrow(432, y + 152, 566, y + 106, RUST, 5, head=17)
        else:
            s.arrow(120, y + 168, 246, y + 190, RUST, 5, head=17)
            for i in range(ALICE):
                s.add(flat(134 + i * 38, y + 212, .82))
    s.save('03', lang, t['two'])


def queue(lang, t):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, ROOMS[0])
    s.rect(0, 282, 700, 48, '#dcbb8c', DARK, 2)
    table(s, 130, 200, 200, 96)
    plate(s, 130, 190, 180, 42)
    s.text(130, 203, f'{BAKED}', size=36, bold=True)
    for who, x, number, h in (('oliver', 350, OLIVER, 118), ('alice', 540, ALICE, 104)):
        s.add(kit.person(who, x, 308, 1.65, -1, 2))
        top = 308 - (h - 42) * 1.65
        s.rect(x - 116, top - 32, 82, 58, CREAM, DARK, 2.4, r=6)
        s.text(x - 75, top + 11, f'− {number}', size=38, bold=True)
    s.save('04', lang, t['queue'])


def cups(lang, t):
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, ROOMS[0])
    s.rect(0, 352, 700, 68, '#dcbb8c', DARK, 2)
    for row in range(2):
        y = 62 + row * 68
        s.rect(18, y, 664, 11, '#b98a55', DARK, 2, r=3)
        for i in range(CUPS // 2):
            s.add(cup(48 + i * 54, y, 1.3, full=False))
    for i in range(TRAYS):
        s.rect((16, 300)[i // WANTED], 232 + (i % WANTED) * 74, 260, 11, '#b98a55', DARK, 2, r=3)
        s.add(bare_tray((146, 430)[i // WANTED], 232 + (i % WANTED) * 74, k=.96))
    s.add(guest('vesta', 634, 406, 1.35, -1, 20))
    s.save('05', lang, t['trays'])


def cats_share(lang, t):
    s = Sheet(700, 400)
    room(s, 0, 300, None)
    slate(s, 40, 24, 300, 80, (f'{LINE} − {CAT}',), 40)
    table(s, 528, 250, 300, 110)
    plate(s, 528, 242, 170, 26)
    for i in range(LEFT - CAT):
        s.add(pancake(528, 242 - i * 14, 1.28))
    plate(s, 384, 372, 124, 26)
    s.add(pancake(384, 373, .9))
    s.add(kit.cat(254, 382, 1.6, '#26241f', 1))
    s.add(cook(100, 388, 1.15, 1, 52))
    s.save('06', lang, t['end'])


def paper_steps(lang, t):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#eef3ee')
    for i, (signs, colour) in enumerate((('( )', '#f3d9a4'), ('×  ÷' if lang == 'en' else '×  :', '#bcd9e6'), ('+  −', '#cfe0b4'))):
        s.rect(50 + i * 200, 70 + i * 90, 200, 290 - i * 90, colour, DARK, 2.4)
        s.text(150 + i * 200, 140 + i * 90, signs, size=54, bold=True)
    holes = ''.join(f'<circle cx="{a}" cy="{b}" r="3" fill="#fff" stroke-width="1.2"/>' for a in (-5, 5) for b in (-5, 5))
    s.add(at(94, 47, 1, f'<circle r="21" fill="#cf4a3c"/><circle r="15" fill="none" stroke="#fff" stroke-width="1.6"/>{holes}'))
    s.save('07', lang, t['steps'])


def draw(lang, t, num):
    for picture in (suspect, from_above, two_stories, queue, cups, cats_share, paper_steps):
        picture(lang, t)


both(draw, TEXT)
