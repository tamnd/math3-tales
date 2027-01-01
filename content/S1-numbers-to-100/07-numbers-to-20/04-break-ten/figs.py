"""The pictures of S1 7.4: ten pears in a box with a bow, three beside it, and four for Carla.

LOOSE and the places in the box are data. Oliver's wrong way and Alice's way are computed from the same numbers.
"""
import sys
from pathlib import Path

import kit
from landing import DARK, INK, cloud, guest
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from quay import bow, closed_box, dish, open_box, pear, table  # noqa: E402

BOX, LOOSE, WISH = 10, 3, 4
KEPT = BOX + (WISH - LOOSE)                                                       # Oliver: 4 - 3 = 1, so eleven stay
GIVEN = BOX + LOOSE - KEPT
assert (KEPT, GIVEN) == (11, 2) and GIVEN != WISH
TAKEN = [4, 9, 8, 3]                                                              # the places that Alice empties
STAY = [i for i in range(BOX) if i not in TAKEN]
assert len(TAKEN) == WISH and len(STAY) == 6 and len(STAY) + LOOSE == BOX + LOOSE - WISH == 9

TEXT = {
    'en': dict(box='Oliver stands beside a closed box with a large red bow and a card with the number 10; three pears lie beside the box', wish='Carla has put down four empty plates, and there are three pears', two='Two plates have a pear and two are empty; Oliver holds the closed box, and one pear lies beside it',
               open='The open box from above with ten pears in two rows of five, and three pears and the ribbon beside it', left='Four places of the box are empty, three pears lie beside it, and four pears lie on the plates', cat='Euclid the cat wears the large red bow, and Oliver stands beside him',
               home='A box with a scarf tied round it and a card with the number 10, and three toy bricks beside it'),
    'vi': dict(box='Oliver đứng cạnh chiếc hộp đóng kín, có nơ đỏ thật to và tấm thẻ ghi số 10; ba quả lê nằm bên cạnh hộp', wish='Bác Carla đặt xuống bốn cái đĩa không, bên cạnh có ba quả lê', two='Hai đĩa có lê, hai đĩa không; Oliver ôm chiếc hộp còn đóng kín, cạnh hộp có một quả lê',
               open='Hộp mở nhìn từ trên xuống, có mười quả lê xếp hai dãy năm quả; ba quả lê và dải ruy băng nằm bên cạnh', left='Bốn ô trong hộp đã trống, ba quả lê nằm bên cạnh, bốn quả lê nằm trên đĩa', cat='Mèo Euclid đeo chiếc nơ đỏ thật to, Oliver đứng bên cạnh',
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
    s.add(guest('carla', 84, 300, 1.5, 1, -20))
    for i in range(LOOSE):
        s.add(fruit(470 + 76 * i, 236, i, 1))
    for i in range(WISH):
        s.add(dish(210 + 124 * i, 312, 1.12))
    s.save('02', lang, t['wish'])

    # 3: two are empty
    s = Sheet(700, 360)
    quay_floor(s, 220)
    s.add(guest('carla', 66, 282, 1.25, 1, -40), closed_box(330, 262, 200, 96), bow(430, 144, 1), kit.person('oliver', 566, 268, 1.3, -1, 24))
    s.add(fruit(648, 268, 0, 1))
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

    # 6: the cat
    s = Sheet(700, 340)
    quay_floor(s, 220)
    s.add(kit.person('oliver', 210, 306, 1.5, 1, 4), kit.cat(390, 306, 2.3, '#26241f'), bow(398, 236, .95))
    s.add(kit.person('alice', 560, 306, 1.5, -1, -40))
    s.save('06', lang, t['cat'])

    # 7: now you
    s = Sheet(700, 300)
    table(s)
    s.add(closed_box(120, 214, 250, 108, '#3f78b5'))
    s.add(f'<g stroke="{INK}" stroke-width="2" stroke-linejoin="round" fill="#3f78b5"><path d="M236 84 L196 52 L190 78 Z M254 84 L292 50 L300 78 Z"/><rect x="234" y="72" width="22" height="20" rx="6"/></g>')
    for (x, y, a), c in zip(((450, 150, -8), (530, 196, 10), (592, 132, 4)), ('#cf4a3c', '#edc03e', '#5f8f5b'), strict=True):
        s.add(f'<g transform="translate({x} {y}) rotate({a})" stroke="{INK}" stroke-width="2"><rect x="-26" y="-26" width="52" height="52" rx="5" fill="{c}"/><rect x="-15" y="-15" width="30" height="30" rx="3" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/></g>')
    s.save('07', lang, t['home'])


both(draw, TEXT)
