"""The pictures of S3 3.2: full racks on the long shelf, loose eggs in a bowl, and a label with both numbers.

Each place on the shelf is drawn from its number: the tens stand as racks, and the ones lie in the bowl.
"""
import sys
from pathlib import Path

import kit
from landing import bundle
from market import CREAM, DARK, INK, RUST, cloth, guest, hand, hundred, label, rack_side
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from store import bowl, bowl_top, store  # noqa: E402

TENS, ORDER = 6, 60
WRONG = TENS + 10                                                  # six and ten, as Oliver hears it
SHELF = {34: (3, 4), 21: (2, 1), 16: (1, 6), 60: (6, 0), 43: (4, 3)}
assert all(10 * racks + loose == n for n, (racks, loose) in SHELF.items()) and WRONG == 16
STANDING, CARRIED = 4, 1
TO_COME = TENS - STANDING - CARRIED
assert TO_COME == 1

TEXT = {
    'en': dict(shelf='The long shelf with two places: three full racks and four eggs in a bowl over the label 34, two racks and one egg over the label 21',
               empty='Rufus points at an empty place on the shelf with an empty bowl and the label 60, and Oliver runs off', same='Two places side by side, each with one rack and a bowl with six eggs; one label says 60 and the other says 16',
               carry='Four full racks stand at the label 60, the bowl beside them is empty, and Rufus brings one more rack', zero='Six full racks and an empty bowl; an arrow goes from the 6 of the label to the racks, and an arrow from the 0 to the bowl',
               cat='Six racks over the label 60, the cat sleeps in the bowl, and Alice and Rufus look at it', hundred='The Hundred Tray with eggs in its first six rows and nothing in the last four', home='Four bundles of sticks, a bowl with three sticks, and an empty label'),
    'vi': dict(shelf='Kệ dài có hai chỗ: ba vỉ đầy và bát có bốn quả trứng trên nhãn 34, hai vỉ đầy và bát có một quả trên nhãn 21',
               empty='Chú Rufus chỉ vào chỗ trống trên kệ, có cái bát không và tờ nhãn 60; Oliver chạy đi lấy trứng', same='Hai chỗ cạnh nhau, chỗ nào cũng có một vỉ và cái bát đựng sáu quả trứng; một nhãn ghi 60, nhãn kia ghi 16',
               carry='Trên nhãn 60 đã có bốn vỉ đầy, cái bát bên cạnh trống, chú Rufus đang bê thêm một vỉ', zero='Sáu vỉ đầy và một cái bát trống; một mũi tên từ chữ số 6 trên nhãn chỉ vào các vỉ, một mũi tên từ chữ số 0 chỉ vào cái bát',
               cat='Sáu vỉ trên nhãn 60, mèo ngủ trong bát, Alice và chú Rufus đứng nhìn', hundred='Khay một trăm có trứng ở sáu hàng đầu, bốn hàng cuối trống', home='Bốn bó que, một cái bát có ba que và một tờ nhãn trống'),
}


def place(s, x, y, number, show=None, k=.8, size=32, cat=False):
    """One place on the shelf at y, with x as the middle of the racks. show: what stands there, if it is not what the number says."""
    racks, loose = show or SHELF[number]
    for i in range(racks):
        s.add(rack_side(x, y - 46 * k * i, k))
    s.add(bowl(x + 150 * k + 62 * k + 12, y, .92 * k + .08, loose, cat))
    label(s, x + 60, y + 48, number, size)


def draw(lang, t, num):
    # 1: two places on the shelf
    s = Sheet(700, 300)
    store(s, 400, 190, posts=(24, 346, 664))
    place(s, 126, 190, 34, k=.68)
    place(s, 470, 190, 21, k=.68)
    s.save('01', lang, t['shelf'])

    # 2: an empty place
    s = Sheet(700, 390)
    store(s, 340, 170, posts=(330, 672))
    place(s, 420, 170, 60, (0, 0))
    s.add(guest('rufus', 250, 374, 1.45, 1, 48), kit.person('oliver', 84, 374, 1.45, -1, 20))
    s.save('02', lang, t['empty'])

    # 3: one rack and six loose eggs, twice
    s = Sheet(700, 260)
    store(s, 400, 150, posts=(24, 346, 664))
    place(s, 126, 150, 60, SHELF[WRONG], k=.68)
    place(s, 470, 150, 16, k=.68)
    s.save('03', lang, t['same'])

    # 4: the racks come
    s = Sheet(700, 420)
    store(s, 364, 220, posts=(318, 664))
    place(s, 430, 220, 60, (STANDING, 0))
    s.add(guest('rufus', 134, 402, 1.5, 1, -12))
    hx, hy = hand('rufus', 134, 402, 1.5, 1, -12)
    s.add(rack_side(hx - 20, hy + 2, .8))
    s.add(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="7.5" fill="#eabf98" stroke="{INK}" stroke-width="1.2"/>')
    s.save('04', lang, t['carry'])

    # 5: the 6 and the 0
    s = Sheet(700, 430)
    store(s, 500, 262, posts=(40, 660))
    for i in range(TENS):
        s.add(rack_side(210, 262 - 37 * i, .8))
    s.add(bowl(530, 262, 1.15))
    s.rect(292, 322, 136, 92, CREAM, DARK, 2.6, r=6)
    s.text(326, 392, '6', size=68, bold=True)
    s.text(394, 392, '0', size=68, bold=True)
    for d in ('M322 334 Q300 300 232 286', 'M398 334 Q420 302 506 286'):
        s.path(d, stroke=CREAM, width=8, opacity=0, extra='stroke-linecap="round"')
        s.path(d, stroke=RUST, width=4, opacity=0, extra='stroke-linecap="round"')
    s.add(f'<path d="M0 -12 L-9 6 H9 Z" fill="{RUST}" transform="translate(222 283) rotate(-78)"/><path d="M0 -12 L-9 6 H9 Z" fill="{RUST}" transform="translate(516 283) rotate(78)"/>')
    s.save('05', lang, t['zero'])

    # 6: somebody in the bowl
    s = Sheet(700, 420)
    store(s, 364, 250, posts=(40, 400))
    for i in range(TENS):
        s.add(rack_side(146, 250 - 37 * i, .8))
    s.add(bowl(348, 250, 1.1, cat=True))
    label(s, 210, 300, 60, 34)
    s.add(kit.person('alice', 446, 402, 1.3, -1, 56), guest('rufus', 590, 402, 1.5, -1, 32))
    s.save('06', lang, t['cat'])

    # 7: the Hundred Tray
    s = Sheet(700, 420)
    cloth(s)
    hundred(s, 350, 210, .84, eggs=set(range(1, TENS * 10 + 1)), numbers=False)
    s.save('07', lang, t['hundred'])

    # 8: at home
    s = Sheet(700, 250)
    cloth(s, '#d6e3cf')
    for i in range(SHELF[43][0]):
        s.add(bundle(66 + 84 * i, 196, .98))
    bowl_top(s, 470, 128, 76)
    for i in range(SHELF[43][1]):
        s.add(f'<path d="M{446 + 24 * i} {92 + 4 * i} l{-6 + 6 * i} 68" stroke="#8d6f26" stroke-width="9" stroke-linecap="round"/><path d="M{446 + 24 * i} {92 + 4 * i} l{-6 + 6 * i} 68" stroke="#f0ce62" stroke-width="5.5" stroke-linecap="round"/>')
    label(s, 620, 128, '', 36, 104)
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
