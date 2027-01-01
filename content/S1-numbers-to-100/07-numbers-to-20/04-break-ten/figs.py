"""The pictures of S1 7.4: ten pears in a box with a bow, three beside it, and four for Carla.

LOOSE and the places in the box are data. Oliver's wrong way and Alice's way are computed from the same numbers.
"""
import sys
from pathlib import Path

import kit
from landing import DARK, INK, cloud, guest
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from quay import bow, box_side, closed_box, dish, open_box, pear, table, walker  # noqa: E402

BOX, LOOSE, WISH = 10, 3, 4
KEPT = BOX + (WISH - LOOSE)                                                       # Oliver: 4 - 3 = 1, so eleven stay
GIVEN = BOX + LOOSE - KEPT
assert (KEPT, GIVEN) == (11, 2) and GIVEN != WISH
TAKEN = [4, 9, 8, 3]                                                              # the places that Alice empties
STAY = [i for i in range(BOX) if i not in TAKEN]
EATERS = [2, 11, 5, 8]                                                            # the four passengers, and each has one pear
assert len(EATERS) == WISH
assert len(TAKEN) == WISH and len(STAY) == 6 and len(STAY) + LOOSE == BOX + LOOSE - WISH == 9

TEXT = {
    'en': dict(box='Oliver stands beside a closed box with a large red bow and a card with the number 10; three pears lie beside the box', wish='Carla has put down four empty plates; three pears lie beside the closed box, and Oliver stands behind them', two='Two plates have a pear and two are empty; the box is still closed, and Oliver hides a pear behind his back',
               open='The open box from above with ten pears in two rows of five, and three pears and the ribbon beside it', left='Four places of the box are empty, three pears lie beside it, and four pears lie on the plates', bite='Carla and her four passengers stand in a row, and each passenger has a pear at the mouth',
               cat='Euclid the cat wears the large red bow; beside him Oliver and Alice stand behind the open box with six pears, and three pears lie in front of it',
               home='A box with a scarf tied round it and a card with the number 10, and three toy bricks beside it'),
    'vi': dict(box='Oliver đứng cạnh chiếc hộp đóng kín, có nơ đỏ thật to và tấm thẻ ghi số 10; ba quả lê nằm bên cạnh hộp', wish='Bác Carla đặt xuống bốn cái đĩa không; ba quả lê nằm cạnh chiếc hộp đóng kín, Oliver đứng phía sau', two='Hai đĩa có lê, hai đĩa không; chiếc hộp còn đóng kín, Oliver giấu một quả lê sau lưng',
               open='Hộp mở nhìn từ trên xuống, có mười quả lê xếp hai dãy năm quả; ba quả lê và dải ruy băng nằm bên cạnh', left='Bốn ô trong hộp đã trống, ba quả lê nằm bên cạnh, bốn quả lê nằm trên đĩa', bite='Bác Carla và bốn người khách đứng thành một dãy, người khách nào cũng đưa một quả lê lên miệng',
               cat='Mèo Euclid đeo chiếc nơ đỏ thật to; bên cạnh, Oliver và Alice đứng sau chiếc hộp mở có sáu quả lê, trước hộp có ba quả lê',
               home='Một chiếc hộp buộc khăn có tấm thẻ ghi số 10, bên cạnh có ba khối đồ chơi'),
}
PEARS = ('#b9c94f', '#d9b23c', '#a8bd4a', '#cf9a3c')


def fruit(x, y, i=0, k=1.0, turn=0):
    return pear(x, y, k, turn, PEARS[i % 4])


def quay_floor(s, y):
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(130, 44, .8), cloud(560, 36, .7))
    s.rect(0, y - 46, s.w, 46, '#9dcbd8')
    s.rect(0, y, s.w, s.h - y, '#d9bd90')
    s.line(0, y, s.w, y, DARK, 3)


def draw(lang, t, num):
    # 1: the bow
    s = Sheet(700, 360)
    quay_floor(s, 236)
    s.add(kit.person('oliver', 84, 316, 1.5, 1, 32), closed_box(190, 316, 270, 130), bow(325, 156, 1.35))
    for i, x in enumerate((520, 584, 648)):
        s.add(fruit(x, 318, i, 1.05, (-6, 5, 0)[i]))
    s.save('01', lang, t['box'])

    # 2: four plates
    s = Sheet(700, 360)
    quay_floor(s, 220)
    s.add(guest('carla', 66, 282, 1.25, 1, -20), closed_box(150, 262, 200, 96), bow(250, 144, 1), kit.person('oliver', 630, 268, 1.3, -1, -30))
    for i in range(LOOSE):
        s.add(fruit(408 + 70 * i, 264, i, 1))
    for i in range(WISH):
        s.add(dish(150 + 124 * i, 322, 1.12))
    s.save('02', lang, t['wish'])

    # 3: two are empty, and one pear is behind a back
    s = Sheet(700, 360)
    quay_floor(s, 220)
    s.add(guest('carla', 66, 282, 1.25, 1, -40), closed_box(150, 262, 200, 96), bow(250, 144, 1))
    s.add(fruit(624, 236, 0, 1, 14), kit.person('oliver', 600, 268, 1.3, -1, -70), f'<path d="M607 176 Q634 186 626 214" fill="none" stroke="#fffaf0" stroke-width="13.5" stroke-linecap="round"/><path d="M607 176 Q634 186 626 214" fill="none" stroke="#2f6f8f" stroke-width="10.4" stroke-linecap="round"/><circle cx="626" cy="216" r="6.4" fill="{kit.SKIN}"/>')
    for i in range(WISH):
        x = 150 + 124 * i
        s.add(dish(x, 322, 1.12, fruit(x, 326, i + 1, .95) if i < GIVEN else ''))
    s.save('03', lang, t['two'])

    # 4: open
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#d9bd90')
    open_box(s, 54, 60, range(BOX), lambda x, y, i: fruit(x, y + 33, i, 1))
    s.path('M392 250 C430 200 470 280 510 236 S600 270 660 222', stroke='#8f2d22', width=17, opacity=0, extra='stroke-linecap="round"')
    s.path('M392 250 C430 200 470 280 510 236 S600 270 660 222', stroke='#cf4a3c', width=13, opacity=0, extra='stroke-linecap="round"')
    for i in range(LOOSE):
        s.add(fruit(446 + 84 * i, 152, i, 1.05, (-8, 6, -3)[i]))
    s.save('04', lang, t['open'])

    # 5: six and three
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#d9bd90')
    open_box(s, 54, 38, STAY, lambda x, y, i: fruit(x, y + 33, i, 1))
    for i in range(LOOSE):
        s.add(fruit(446 + 84 * i, 152, i, 1.05, (-8, 6, -3)[i]))
    for i in range(WISH):
        x = 104 + 164 * i
        s.add(dish(x, 318, 1.12, fruit(x, 322, TAKEN[i], .95)))
    s.save('05', lang, t['left'])

    # 6: four passengers bite
    s = Sheet(700, 360)
    quay_floor(s, 220)
    s.add(guest('carla', 76, 312, 1.55, 1, -30))
    for i, who in enumerate(EATERS):
        x = 210 + 126 * i
        s.add(walker(x, 312, 1.9, who))
        s.add(f'<path d="M{x + 8} 196 L{x + 30} 190" stroke="#fffaf0" stroke-width="14" stroke-linecap="round"/><path d="M{x + 8} 196 L{x + 30} 190" stroke="#4a4a55" stroke-width="10" stroke-linecap="round"/>', fruit(x + 37, 190, TAKEN[i], .8, 6), f'<circle cx="{x + 33}" cy="187" r="7" fill="{kit.SKIN}"/>')
    s.save('06', lang, t['bite'])

    # 7: the cat, and the nine pears
    s = Sheet(700, 380)
    quay_floor(s, 220)
    s.add(kit.person('oliver', 470, 250, 1.35, 1, -20), kit.person('alice', 392, 250, 1.35, 1, 20))
    s.add(box_side(34, 322, 306, 66, STAY, lambda x, y, i: fruit(x, y, i, .84), 47))
    for i in range(LOOSE):
        s.add(fruit(384 + 48 * i, 322, i, .84))
    s.add(kit.cat(590, 340, 2.2, '#26241f', -1), bow(584, 273, .9))
    s.save('07', lang, t['cat'])

    # 8: now you
    s = Sheet(700, 300)
    table(s)
    s.add(closed_box(120, 214, 250, 108, '#3f78b5'))
    s.add(f'<g stroke="{INK}" stroke-width="2" stroke-linejoin="round" fill="#3f78b5"><path d="M236 84 L196 52 L190 78 Z M254 84 L292 50 L300 78 Z"/><rect x="234" y="72" width="22" height="20" rx="6"/></g>')
    for (x, y, a), c in zip(((450, 150, -8), (530, 196, 10), (592, 132, 4)), ('#cf4a3c', '#edc03e', '#5f8f5b'), strict=True):
        s.add(f'<g transform="translate({x} {y}) rotate({a})" stroke="{INK}" stroke-width="2"><rect x="-26" y="-26" width="52" height="52" rx="5" fill="{c}"/><rect x="-15" y="-15" width="30" height="30" rx="3" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/></g>')
    s.save('08', lang, t['home'])


both(draw, TEXT)
