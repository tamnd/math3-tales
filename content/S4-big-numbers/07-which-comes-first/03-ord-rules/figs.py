"""The pictures of Who Was at the Plate First?: twenty pancakes, two people who come one after the other, and a cat."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import CREAM, DARK, INK, ROOMS, RUST, guest, room
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from kitchen import flat, pancake, slate, table, tray  # noqa: E402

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
               trays='Four trays with six cups each. Two of them stand beside Vesta, the keeper of the lighthouse.',
               end='Euclid sits before a small plate with a pancake. On the slate stands 20 − 5 − 3 − 1.',
               steps='Three steps of paper. On the highest one stand brackets, on the next one times and divided by, and on the lowest one plus and minus.'),
    'vi': dict(cat='Trong bếp có một đĩa bánh kếp, chồng mười hai chiếc. Mèo đen Euclid ngồi bên cạnh, mắt nhìn đi chỗ khác. Bác Tibor chỉ tay vào mèo. Trên bảng đen ghi 20 − 5 − 3.',
               again='Hai mươi chiếc bánh kếp nhìn từ trên xuống, xếp thành bốn hàng, mỗi hàng năm chiếc.',
               two='Hai câu chuyện. Ở câu chuyện thứ nhất, năm chiếc bánh đi từ đĩa sang Oliver, rồi ba chiếc đi từ đĩa sang Alice. Ở câu chuyện thứ hai, năm chiếc sang Oliver, rồi ba chiếc quay lại đĩa.',
               queue='Mọi người xếp hàng trước đĩa 20 chiếc bánh. Oliver đứng đầu, cầm tấm thẻ − 5. Alice đứng sau cậu, cầm tấm thẻ − 3.',
               trays='Bốn khay, mỗi khay sáu cái chén. Hai khay đặt cạnh bác Vesta, người gác hải đăng.',
               end='Mèo Euclid ngồi trước một chiếc đĩa nhỏ có một chiếc bánh kếp. Trên bảng đen ghi 20 − 5 − 3 − 1.',
               steps='Ba bậc thang bằng giấy. Bậc cao nhất có dấu ngoặc, bậc giữa có dấu nhân và dấu chia, bậc thấp nhất có dấu cộng và dấu trừ.'),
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
    s.add(guest('tibor', 566, 388, 1.3, -1, 24))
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
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, ROOMS[0])
    s.rect(0, 300, 700, 60, '#dcbb8c', DARK, 2)
    each = CUPS // TRAYS
    for y in (92, 176):
        s.rect(18, y, 290, 11, '#b98a55', DARK, 2, r=3)
        s.add(tray(163, y, each, 1.04))
    for i in range(WANTED):
        s.add(tray(526, 92 + i * 84, each, 1.04))
        s.rect(381, 92 + i * 84, 290, 11, '#b98a55', DARK, 2, r=3)
    s.line(344, 26, 344, 200, DARK, 3, '8 8')
    s.add(guest('vesta', 526, 350, .96, 1, 60))
    s.save('05', lang, t['trays'])


def cats_share(lang, t):
    s = Sheet(700, 360)
    room(s, 0, 286, None)
    slate(s, 56, 24, 300, 80, (f'{LINE} − {CAT}',), 40)
    plate(s, 540, 322, 170, 32)
    s.add(pancake(540, 323, 1.28))
    s.add(kit.cat(424, 330, 1.75, '#26241f', 1))
    s.add(guest('tibor', 200, 350, 1.15, 1, -8))
    s.save('06', lang, t['end'])


def paper_steps(lang, t):
    s = Sheet(700, 370)
    s.rect(0, 0, 700, 370, '#eef3ee')
    for i, (signs, colour) in enumerate((('( )', '#f3d9a4'), ('×  ÷' if lang == 'en' else '×  :', '#bcd9e6'), ('+  −', '#cfe0b4'))):
        s.rect(50 + i * 200, 40 + i * 90, 200, 290 - i * 90, colour, DARK, 2.4)
        s.text(150 + i * 200, 110 + i * 90, signs, size=54, bold=True)
    s.save('07', lang, t['steps'])


def draw(lang, t, num):
    for picture in (suspect, from_above, two_stories, queue, cups, cats_share, paper_steps):
        picture(lang, t)


both(draw, TEXT)
