"""The pictures of tale S4 8.3. The partner of each dancer is 36 divided by the number, and the program draws it from that."""
# ruff: noqa: E501
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit  # noqa: E402
from lighthouse import BRASS, CREAM, DARK, GOLD, INK, RUST, STONE, _at, room  # noqa: E402
from mirrors import card, dancer  # noqa: E402
from sheet import Sheet, both  # noqa: E402

ALL, HOME = 36, 28
FLOOR = '#e3c08c'
COAT = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 0, 8: 1, 9: 2, 12: 3, 18: 0, 36: 4}       # each dancer keeps his colour, and the colours do not show who belongs to whom

TEXT = {
    'en': dict(t1='A music box with the number 36, and dancers of tin with numbers wait beside it', t2='1 dances with 36, and 2 dances with 18', t3='3 and 12, 4 and 9, and 5 sits with a cup of tea', t4='6 stands alone on the dance floor',
               t5='Six dances with his own picture in the mirror', t6='The numbers from 1 to 9 in a row, with a bridge from each number to its partner', t7='Nine dancers and a mirror', t8='An empty list for the dance of 28'),
    'vi': dict(t1='Chiếc hộp nhạc đặt số 36, bên cạnh là các vũ công thiếc mang số đang chờ', t2='1 nhảy với 36, 2 nhảy với 18', t3='3 với 12, 4 với 9, còn 5 ngồi uống trà', t4='6 đứng một mình giữa sàn',
               t5='6 nhảy với hình của mình trong gương', t6='Các số đứng thành một hàng, mỗi số có một chiếc cầu nối với bạn nhảy', t7='Chín vũ công và một tấm gương', t8='Danh sách còn trống cho buổi khiêu vũ của số 28'),
}


def box(x, y, k, number):
    """The music box with a handle and a dial, 130 k wide. (x, y) is the middle of its base."""
    g = f'<path d="M66 -52 H84 V-74" fill="none" stroke-width="7"/><circle cx="84" cy="-78" r="8" fill="{GOLD}"/><rect x="-66" y="-96" width="132" height="96" rx="6" fill="#8f2d3a"/><rect x="-72" y="-108" width="144" height="16" rx="5" fill="{BRASS}"/>'
    g += f'<rect x="-36" y="-74" width="72" height="50" rx="8" fill="{CREAM}"/><path d="M-56 -84 v60 M56 -84 v60" stroke="{GOLD}" stroke-width="3"/><text x="0" y="-36" font-size="34" font-weight="600" text-anchor="middle" fill="{INK}" stroke="none">{number}</text>'
    return _at(x, y, k, g)


def partner(n):
    assert ALL % n == 0
    return ALL // n


def pair(s, x, y, n, k=1.0):
    """Two dancers who hold hands: n and its partner. x is the place of the hands."""
    d = 40 * k
    s.add(dancer(x - d, y, n, COAT[n], k, left=-38, right=12), dancer(x + d, y, partner(n), COAT[partner(n)], k, left=12, right=-38))


def dance_floor(s, top=90):
    s.rect(0, 0, s.w, s.h, '#dcebf2')
    s.path(f'M0 {top} H{s.w} V{s.h} H0 Z', fill=FLOOR, stroke=DARK, width=2.4)
    for y in range(top + 40, s.h, 40):
        s.line(0, y, s.w, y, '#d0a76c', 1.6)


def mirror(s, x, y, w, h):
    """A standing mirror with a frame of brass."""
    s.rect(x - 9, y - 9, w + 18, h + 18, BRASS, DARK, 2.4, r=6)
    s.rect(x, y, w, h, '#d3e6ee', DARK, 1.8)
    s.path(f'M{x + 10} {y + 46} l26 -30 M{x + 12} {y + 66} l38 -44', stroke='#fff', width=4, opacity=0)


def draw(lang, t, num):
    s = Sheet(700, 330)
    room(s, 300, 210, window=(600, 104))
    s.add(box(150, 196, 1.25, ALL), kit.person('clara', 290, 226, 1.1, -1, 54))
    for i in range(9):
        s.add(dancer(46 + i * 76, 314, i + 1, COAT[i + 1], .86))
    s.add(kit.person('alice', 462, 222, 1.1, -1, -20), kit.person('oliver', 400, 222, 1.1, -1, -30))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 210)
    dance_floor(s, 60)
    pair(s, 190, 186, 1, 1.35)
    pair(s, 510, 186, 2, 1.35)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 230)
    dance_floor(s, 60)
    pair(s, 136, 196, 3, 1.3)
    pair(s, 356, 196, 4, 1.3)
    assert ALL % 5
    s.add(_at(594, 210, 1.0, f'<path d="M-34 0 V-44 M34 0 V-44 M-34 -44 V-116" stroke-width="7"/><rect x="-40" y="-52" width="80" height="11" rx="3" fill="{RUST}"/>'))
    s.add(dancer(594, 170, 5, 4, 1.15, left=-60, right=10))
    s.add(_at(648, 90, 1.0, '<path d="M-11 -14 H11 L8 2 H-8 Z" fill="#7fb0d6"/><path d="M11 -11 q9 2 0 9" fill="none" stroke-width="3"/><path d="M-4 -20 q4 -6 0 -12 M4 -20 q4 -6 0 -12" fill="none" stroke="#8a8a8a"/>'))
    s.save('03', lang, t['t3'])

    s = Sheet(700, 240)
    dance_floor(s, 70)
    assert partner(6) == 6
    s.add(dancer(350, 218, 6, 5, 1.5, left=-38, right=14))
    s.add(kit.person('oliver', 80, 220, 1.3, 1), kit.person('alice', 620, 222, 1.3, -1))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 290)
    dance_floor(s, 110)
    mirror(s, 372, 24, 200, 234)
    s.add('<g opacity=".7">' + dancer(456, 246, '', 5, 1.5, left=14, right=-38) + _at(456, 246, 1.5, f'<rect x="-14" y="-50" width="28" height="31" rx="6" fill="#fff" stroke-width="1.8"/><g transform="scale(-1 1)"><text x="0" y="-25" font-size="27" font-weight="600" text-anchor="middle" fill="{INK}" stroke="none">6</text></g>') + '</g>')
    s.add(dancer(286, 262, 6, 5, 1.5, left=-38, right=14))
    s.save('05', lang, t['t5'])

    asked = [n for n in range(1, ALL + 1) if ALL % n == 0]                  # the bridges, one inside the other
    assert asked == [1, 2, 3, 4, 6, 9, 12, 18, 36]
    s = Sheet(700, 330)
    x = {n: 46 + i * 76 for i, n in enumerate(asked)}
    for i, n in enumerate(asked[:4]):
        a, b, c = x[n], x[partner(n)], ('#cf4a3c', '#2f6f8f', '#4d7c5a', '#a06a1e')[i]
        s.path(f'M{a} 244 C{a} {16 + i * 52} {b} {16 + i * 52} {b} 244', stroke=c, width=5, opacity=0)
    s.path(f'M{x[6] - 10} 244 C{x[6] - 30} 186 {x[6] + 30} 186 {x[6] + 10} 244', stroke='#7a4a72', width=5, opacity=0)
    s.line(16, 268, 684, 268, DARK, 3)
    for n in asked:
        card(s, x[n], 268, n, 58, 46, CREAM, 26)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 400)                                                     # the whole ball
    dance_floor(s, 100)
    for i, n in enumerate((1, 2)):
        pair(s, 150 + i * 400, 192, n, 1.1)
    s.add(kit.person('clara', 300, 190, 1.0, -1, 0), kit.person('oliver', 352, 190, 1.0, 1, -30), kit.person('alice', 400, 190, 1.0, 1, 10))
    pair(s, 110, 366, 3, 1.1)
    pair(s, 330, 366, 4, 1.1)
    mirror(s, 578, 232, 96, 142)
    s.add('<g opacity=".7">' + dancer(624, 368, '', 5, 1.1, left=14, right=-38) + '</g>', dancer(520, 376, 6, 5, 1.1, left=-38, right=14))
    s.add(_at(624, 368, 1.1, '<rect x="-14" y="-50" width="28" height="31" rx="6" fill="#fff" stroke-width="1.8"/>'))
    s.add(f'<g transform="translate(624 368) scale(-1.1 1.1)"><text x="0" y="-25" font-size="27" font-weight="600" text-anchor="middle" fill="{INK}">6</text></g>')
    s.save('07', lang, t['t7'])

    s = Sheet(700, 250)                                                     # the list for 28
    s.rect(0, 0, 700, 250, '#efe2c8')
    s.rect(180, 14, 340, 222, STONE, DARK, 2.4, r=6)
    card(s, 350, 46, HOME, 76, 46, '#fff', 30)
    for i in range(3):
        y = 104 + i * 50
        card(s, 262, y, 1 if i == 0 else '', 76, 42, '#fff', 26)
        card(s, 438, y, HOME if i == 0 else '', 76, 42, '#fff', 26)
        s.line(306, y, 394, y, RUST, 4)
    s.save('08', lang, t['t8'])


both(draw, TEXT)
