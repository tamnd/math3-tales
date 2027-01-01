"""The pictures of S4 6.6: 150 people, a boat with 32 seats, and what 4 remainder 22 means. People and seats are drawn from the division."""
import sys
from pathlib import Path

import kit
from landing import DARK, WOOD, foam, head
from lighthouse import guest, quay
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from pier import page, stars, written  # noqa: E402

N, SEATS = 150, 32
FULL, REST = divmod(N, SEATS)
assert (FULL, REST, SEATS - REST) == (4, 22, 10)

TEXT = {
    'en': dict(sing='In the evening many people sit in two rows on the quay and sing; beside them stands a sign: 4 trips', sign='4 trips', boat='The big boat from above with four rows of eight empty seats', log='The written division of 150 by 32 with the quotient 4 and the remainder 22', wrong='Oliver, Alice and the harbour master stand before the sign: 4 trips', word='trips',
               new='Oliver has painted a red 5 over the 4 on the sign; on the hill eleven houses have lit windows, and the boatman comes in his nightcap',
               five='Five boats from above: four are full, in the fifth one sit people only in the front rows', last='The last trip at night: in two rows of sixteen seats sit singing people, Oliver, Alice and the cat Euclid; some seats are empty, and the boatman stands at the back', home='A heap of stickers with the number 500, and an open album; each page has twelve empty places'),
    'vi': dict(sing='Buổi tối, nhiều người ngồi thành hai hàng trên bến và hát; bên cạnh là tấm biển: 4 chuyến', sign='4 chuyến', boat='Chiếc thuyền lớn nhìn từ trên xuống, có bốn hàng ghế trống, mỗi hàng tám ghế', log='Phép chia 150 cho 32 đã đặt tính, thương là 4, số dư là 22', wrong='Oliver, Alice và bà trưởng bến đứng trước tấm biển: 4 chuyến', word='chuyến',
               new='Oliver đã sơn số 5 màu đỏ đè lên số 4 trên tấm biển; trên đồi mười một ngôi nhà sáng đèn, bác lái thuyền đội mũ ngủ đi tới',
               five='Năm chiếc thuyền nhìn từ trên xuống: bốn chiếc kín chỗ, chiếc thứ năm có người ngồi ở mấy hàng ghế đầu', last='Chuyến thuyền cuối trong đêm: hai hàng ghế, mỗi hàng mười sáu ghế, có người đang hát, Oliver, Alice và mèo Euclid; vài ghế còn trống, bác lái thuyền đứng ở cuối thuyền', home='Một chồng hình dán ghi số 500 và một cuốn sổ mở; mỗi trang có mười hai ô trống'),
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


def boatman(x, y, k=1.0, look=1, arm=None):
    """The boatman, who comes straight from his bed: a striped nightcap with a bobble."""
    cap = ('<path d="M-17 -121 Q-14 -146 6 -144 Q26 -142 30 -116 Q16 -126 17 -119 Z" fill="#efe7d2" stroke="#3b3a36" stroke-width="2" stroke-linejoin="round"/><path d="M-6 -142 L-4 -122 M9 -143 L9 -122" stroke="#cf4a3c" stroke-width="3.4"/>'
           '<path d="M-18 -120 H18" stroke="#3b3a36" stroke-width="8" stroke-linecap="round"/><path d="M-18 -120 H18" stroke="#cf4a3c" stroke-width="5" stroke-linecap="round"/><circle cx="31" cy="-112" r="6" fill="#cf4a3c" stroke="#3b3a36" stroke-width="2"/>')
    return kit.person(('bernard', dict(coat='#2f6b5e', hair='#8d8a86')), x, y, k, look, arm) + f'<g transform="translate({x} {y}) scale({k * look} {k}) translate(0 -7)">{cap}</g>'


def house(x, y, k, i):
    """A small house with light in its window. (x, y) is the middle of the lower edge."""
    wall, top = ('#c9b79a', '#a9b4bd', '#c79a86')[i % 3], ('#6e3a30', '#3f4a5c', '#5a4632')[i % 3]
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="#1b2a44" stroke-width="2" stroke-linejoin="round"><rect x="-17" y="-26" width="34" height="26" fill="{wall}"/><path d="M-22 -25 L0 -46 L22 -25 Z" fill="{top}"/>'
            '<rect x="-7" y="-20" width="14" height="13" fill="#ffd95e"/></g>')


def draw(lang, t, num):
    # 1: a choir that nobody has ordered
    s = Sheet(700, 430)
    quay(s, 170, night=True, door_at=None)
    stars(s, 108)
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
    stars(s, 128)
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

    # 6: the new sign
    s = Sheet(700, 430)
    quay(s, 200, night=True, door_at=None)
    stars(s, 138)
    s.path('M250 196 Q330 92 470 84 Q610 76 700 128 V196 Z', fill='#33455a', stroke='#1b2a44', width=2)
    for i, (x, y) in enumerate(((342, 176), (396, 184), (450, 176), (504, 184), (558, 176), (612, 184), (664, 176), (424, 128), (478, 122), (532, 122), (588, 128))):
        s.add(house(x, y, 1.0, i))
    s.line(300, 404, 300, 250, '#8a6238', 15)
    s.rect(160, 226, 280, 112, '#fffdf4', '#8a6238', 6, r=8)
    word, left = t['word'], 208 if lang == 'en' else 198
    s.text(left, 300, FULL, size=56, bold=True, colour='#cfc8b8')
    s.text(left + 7, 303, FULL + 1, size=60, bold=True, colour='#c2410c')
    s.text(left + 36, 302, word, size=52, bold=True, at='start')
    s.add(kit.person('oliver', 96, 410, 1.4, 1, 34), boatman(572, 412, 1.35, -1, -20))
    s.add('<g stroke-linecap="round"><path d="M138 307 L166 288" stroke="#8a6238" stroke-width="6"/><path d="M165 289 L176 281" stroke="#c2410c" stroke-width="11"/></g>')
    s.save('06', lang, t['new'])

    # 7: the last trip
    s = Sheet(700, 400)
    quay(s, 390, night=True, door_at=None)
    stars(s, 300)
    s.rect(0, 300, 700, 100, '#1b2a44')
    s.add(boatman(54, 262, 1.0, 1, 4))
    s.line(20, 322, 96, 172, '#8a6238', 7)                                       # the rudder in his hand
    for row in range(2):                                                         # two rows of sixteen seats: eleven singers in each
        for column in range(SEATS // 2):
            x, y = 112 + 33.6 * column + 9 * row, 188 + 46 * row
            s.rect(x - 13, y - 30, 26, 44, '#f1dfba', DARK, 2, r=6)
            if column < 11:
                s.add(singer(x, y, .8, column + 13 * row))
            elif column < 13 and not row:
                s.add(kit.person(('oliver', 'alice')[column - 11], round(x), 242, .9, -1, -75))
    s.add(kit.cat(round(121 + 33.6 * 13), 224, .56, '#e8923a', -1))
    s.path('M26 222 H640 L690 204 Q676 300 610 334 H76 Q34 300 26 222 Z', fill=WOOD, stroke=DARK, width=3)
    s.line(32, 246, 680, 246, DARK, 2)
    s.add(foam(360, 336, 620))
    for x, y in ((120, 84), (210, 66), (330, 86), (440, 62)):
        s.add(f'<g stroke="#f6e7b0" stroke-width="3" fill="#f6e7b0"><path d="M{x} {y} v-24 l16 -5 v24" fill="none"/><circle cx="{x - 4}" cy="{y}" r="4.5"/><circle cx="{x + 12}" cy="{y - 5}" r="4.5"/></g>')
    s.save('07', lang, t['last'])

    # 8: at home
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
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
