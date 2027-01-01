"""The pictures of S4 6.6: 150 people, a boat with 32 seats, and what 4 remainder 22 means. People and seats are drawn from the division."""
import sys
from pathlib import Path

from landing import DARK, WOOD, foam, head
from lighthouse import guest, quay
from sheet import Sheet, both

import kit

sys.path.append(str(Path(__file__).parents[1]))
from pier import page, steps, written  # noqa: E402

N, SEATS = 150, 32
FULL, REST = divmod(N, SEATS)
assert (FULL, REST, SEATS - REST) == (4, 22, 10)

TEXT = {
    'en': dict(sing='In the evening many people sit in two rows on the quay and sing; beside them stands a sign: 4 trips', sign='4 trips', boat='The big boat from above with four rows of eight empty seats', log='The written division of 150 by 32 with the quotient 4 and the remainder 22', wrong='Oliver, Alice and the harbour master stand before the sign',
               five='Five boats from above: four are full, in the fifth one sit people only in the front rows', last='The last boat at night: two rows of singing people, Oliver, Alice and the cat Euclid at the front', home='A heap of stickers with the number 500, and an open album; each page has twelve empty places'),
    'vi': dict(sing='Buổi tối, nhiều người ngồi thành hai hàng trên bến và hát; bên cạnh là tấm biển: 4 chuyến', sign='4 chuyến', boat='Chiếc thuyền lớn nhìn từ trên xuống, có bốn hàng ghế trống, mỗi hàng tám ghế', log='Phép chia 150 cho 32 đã đặt tính, thương là 4, số dư là 22', wrong='Oliver, Alice và bà trưởng bến đứng trước tấm biển',
               five='Năm chiếc thuyền nhìn từ trên xuống: bốn chiếc kín chỗ, chiếc thứ năm có người ngồi ở mấy hàng ghế đầu', last='Chuyến thuyền cuối trong đêm: hai hàng người đang hát, Oliver, Alice và mèo Euclid ở mũi thuyền', home='Một chồng nhãn dán ghi số 500 và một cuốn sổ mở; mỗi trang có mười hai ô trống'),
}


def big_boat(s, x, y, k, taken=0, extra=()):
    """The big boat from above, 400 x 196 times k: four rows of eight seats. taken: how many are sitting there, from the left end of the front row. extra: drawings for the next seats."""
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><path d="M16 6 H306 Q376 20 396 98 Q376 176 306 190 H16 Q4 190 4 178 V18 Q4 6 16 6 Z" fill="{WOOD}"/>'
          f'<path d="M20 14 H302 Q366 28 384 98 Q366 168 302 182 H20 Q12 182 12 174 V22 Q12 14 20 14 Z" fill="#d6b384" stroke-width="1.4"/></g>')
    places = []
    for i in range(SEATS):
        row, column = divmod(i, 8)
        px, py = x + k * (37 + 38 * column), y + k * (35 + 42 * row)
        places.append((px, py))
        s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{15 * k:.1f}" fill="#fffaf0" stroke="{DARK}" stroke-width="{2 * k:.1f}"/>')
        if i < taken:
            s.add(head(px, py, .9 * k, i * 3 + row))
    for (px, py), drawing in zip(places[taken:], extra, strict=False):
        s.add(drawing(px, py))
    return places


def singer(x, y, k, i):
    """Somebody who sits on the quay and sings, seen from the front."""
    coat = ('#cf4a3c', '#3f78b5', '#5f8f5b', '#8161ab', '#d9a41c', '#4a5560', '#c98f4e')[i % 7]
    hair = ('#8a5a2b', '#2f2320', '#d9b25a', '#dcdcdc', '#a8492e')[i % 5]
    skin = (kit.SKIN, '#c98f62', '#8d5b3b')[i % 3]
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="#3b3a36" stroke-width="1.8" stroke-linejoin="round"><path d="M-9 0 V16 M9 0 V16" stroke="#4a4a55" stroke-width="8"/><path d="M-20 4 Q-20 -34 0 -34 Q20 -34 20 4 Z" fill="{coat}"/>'
            f'<circle cy="-48" r="16" fill="{skin}"/><path d="M-16 -48 Q-16 -68 0 -67 Q16 -68 16 -48 Q8 -58 0 -57 Q-8 -58 -16 -48 Z" fill="{hair}"/><circle cx="-5.5" cy="-49" r="1.8" fill="#2b2b2b" stroke="none"/><circle cx="5.5" cy="-49" r="1.8" fill="#2b2b2b" stroke="none"/><ellipse cy="-40" rx="4" ry="5" fill="#7a2b2b" stroke="none"/></g>')


def sign(s, x, y, words, k=1.0):
    s.line(x, y, x, y - 130 * k, '#8a6238', 10 * k)
    s.rect(x - 92 * k, y - 168 * k, 184 * k, 74 * k, '#fffdf4', '#8a6238', 4 * k, r=6)
    s.text(x, round(y - 118 * k, 1), words, size=round(35 * k), bold=True)


def draw(lang, t, num):
    # 1: a choir that nobody has ordered
    s = Sheet(700, 430)
    quay(s, 170, night=True, door_at=None)
    sign(s, 604, 250, t['sign'], .95)
    for i in range(REST):
        row, column = divmod(i, 11)
        s.add(singer(44 + 50 * column + 20 * row, 290 + 104 * row, 1.05, i + 2 * row))
    for x, y in ((300, 214), (352, 196), (150, 206), (470, 212)):
        s.add(f'<g stroke="#f6e7b0" stroke-width="3" fill="#f6e7b0"><path d="M{x} {y} v-24 l16 -5 v24" fill="none"/><circle cx="{x - 4}" cy="{y}" r="4.5"/><circle cx="{x + 12}" cy="{y - 5}" r="4.5"/></g>')
    s.save('01', lang, t['sing'])

    # 2: the big boat
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#9dcbd8')
    big_boat(s, 80, 28, 1.4)
    s.save('02', lang, t['boat'])

    # 3: the page of the log
    s = Sheet(700, 400 if lang == 'en' else 310)
    s.rect(0, 0, 700, s.h, '#dcbb8c')
    page(s, 130, 24, 440, s.h - 54)
    at = written(s, lang, N, SEATS, 196 if lang == 'en' else 176, 150 if lang == 'en' else 106, None, 52, 54)
    assert at['bottom'] < s.h - 40
    s.save('03', lang, t['log'])

    # 4: what did you want to know?
    s = Sheet(700, 420)
    quay(s, 190, night=True, door_at=None)
    sign(s, 350, 396, t['sign'], 1.25)
    s.add(guest('sorrel', 168, 398, 1.55, 1, 24), kit.person('oliver', 520, 398, 1.45, -1, -20), kit.person('alice', 616, 398, 1.45, -1, -34))
    s.save('04', lang, t['wrong'])

    # 5: four full boats and the last one
    s = Sheet(700, 560)
    s.rect(0, 0, 700, 560, '#9dcbd8')
    for i in range(FULL):
        big_boat(s, 20 + 340 * (i % 2), 12 + 178 * (i // 2), .8, SEATS)
    big_boat(s, 190, 368, .88, REST)
    s.save('05', lang, t['five'])

    # 6: the last trip
    s = Sheet(700, 400)
    quay(s, 390, night=True, door_at=None)
    s.rect(0, 300, 700, 100, '#1b2a44')
    for i in range(REST):
        row, column = divmod(i, 11)
        s.add(singer(70 + 40 * column + 20 * row, 192 + 46 * row, .9, i + 2 * row))
    s.add(kit.person('oliver', 560, 276, 1.05, -1, 20), kit.person('alice', 606, 276, 1.05, -1, 20))
    s.path('M26 222 H640 L690 204 Q676 300 610 334 H76 Q34 300 26 222 Z', fill=WOOD, stroke=DARK, width=3)
    s.line(32, 246, 680, 246, DARK, 2)
    s.add(kit.cat(648, 218, .5, '#e8923a', -1), foam(360, 336, 620))
    for x, y in ((120, 84), (210, 66), (330, 86), (440, 62)):
        s.add(f'<g stroke="#f6e7b0" stroke-width="3" fill="#f6e7b0"><path d="M{x} {y} v-24 l16 -5 v24" fill="none"/><circle cx="{x - 4}" cy="{y}" r="4.5"/><circle cx="{x + 12}" cy="{y - 5}" r="4.5"/></g>')
    s.save('06', lang, t['last'])

    # 7: at home
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#d6e3cf')
    for i in range(5):
        s.rect(30 + 5 * i, 118 - 8 * i, 150, 190, '#fffdf4', '#3b3a36', 2, r=5)
    for i in range(6):
        x, y = 92 + 66 * (i % 2), 118 + 42 * (i // 2)
        s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="{("#cf4a3c", "#3f78b5", "#edc03e", "#5f8f5b", "#8161ab", "#ee9dba")[i]}" stroke="#3b3a36" stroke-width="1.8"/>')
    s.text(125, 262, 500, size=42, bold=True)
    for p in range(2):
        x = 236 + 220 * p
        s.rect(x, 60, 220, 270, '#fffdf4', '#3b3a36', 2.4, r=6)
        for i in range(12):
            s.rect(x + 25 + 60 * (i % 3), 82 + 58 * (i // 3), 48, 46, '#f4eee1', '#a8977a', 2, r=5)
    s.save('07', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
