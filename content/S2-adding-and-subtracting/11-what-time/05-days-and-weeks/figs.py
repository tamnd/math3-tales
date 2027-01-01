"""The pictures of S2 11.5: a ring of seven hooks with the names of the days, and a ribbon that hops from hook to hook.

The days are 0 (Monday) to 6 (Sunday). The asserts say where the ribbon hangs after one, seven and ten days.
"""
from math import cos, hypot, pi, sin

import kit
from lane import CREAM, DARK, GOLD, INK, RED, RUST, WOOD, guest, lane
from sheet import Sheet, both

DAYS = dict(en=('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'), vi=('thứ Hai', 'thứ Ba', 'thứ Tư', 'thứ Năm', 'thứ Sáu', 'thứ Bảy', 'Chủ nhật'))
TODAY, FEAST = 1, 10                                                       # Tuesday, and the feast is in ten days
later = lambda days: (TODAY + days) % 7                                    # noqa: E731
assert later(1) == 2 and later(7) == TODAY and FEAST - 7 == 3
FRIDAY = later(FEAST)
assert FRIDAY == later(3) == 4 and FRIDAY - 1 == 3                         # who counts today as one comes to Thursday
PLANK = '#d9b98a'


def place(cx, cy, k, i):
    a = 2 * pi * i / 7
    return cx + 236 * k * sin(a), cy - 168 * k * cos(a)


def hook(s, x, y, k, name, ribbon=False, start=False):
    """A board with the name of a day, and a hook under it. start: a golden frame for the day where the count begins."""
    w, h = 150 * k, 40 * k
    s.rect(x - w / 2, y - h / 2, w, h, CREAM, GOLD if start else INK, 7 * k if start else 2, r=5 * k)
    s.text(x, y + 9 * k, name, size=round(25 * k, 1), bold=True)
    s.path(f'M{x:.1f} {y + h / 2:.1f} v{12 * k:.1f} q0 {9 * k:.1f} {9 * k:.1f} {9 * k:.1f} q{9 * k:.1f} 0 {9 * k:.1f} {-9 * k:.1f}', stroke=DARK, width=5 * k)
    if ribbon:
        a, b = x + 9 * k, y + h / 2 + 17 * k
        s.add(f'<g transform="translate({a:.1f} {b:.1f}) scale({k})" stroke="#8e2319" stroke-width="1.6" stroke-linejoin="round"><path d="M-5 0 L-17 44 L-8 39 L-2 47 L5 2 Z M5 0 L17 44 L8 39 L2 47 L-5 2 Z" fill="{RED}"/><circle r="8" fill="{RED}"/></g>')


def ring(s, cx, cy, k, lang, at, hops=(), start=None):
    """The ring. at: the day with the ribbon. hops: the days that the arrows leave; they have the numbers 1, 2, 3 and so on."""
    def inside(turn, f):
        return cx + 236 * k * f * sin(2 * pi * turn / 7), cy + 24 * k - 168 * k * f * cos(2 * pi * turn / 7)

    for n, i in enumerate(hops):
        a, b, c = inside(i + .2, .58), inside(i + .48, .7), inside(i + .72, .56)
        s.path(f'M{a[0]:.1f} {a[1]:.1f} Q{b[0]:.1f} {b[1]:.1f} {c[0]:.1f} {c[1]:.1f}', stroke=RUST, width=5 * k, extra='stroke-linecap="round"')
        far = hypot(c[0] - b[0], c[1] - b[1])
        u, v = (c[0] - b[0]) / far * k, (c[1] - b[1]) / far * k
        s.poly([(c[0] + 20 * u, c[1] + 20 * v), (c[0] - 11 * v, c[1] + 11 * u), (c[0] + 11 * v, c[1] - 11 * u)], fill=RUST)
        x, y = inside(i + .47, .36)
        s.text(x, y + 10 * k, str(n + 1), colour=RUST, size=round(30 * k, 1), bold=True)
    for i, name in enumerate(DAYS[lang]):
        hook(s, *place(cx, cy, k, i), k, name, i == at, i == start)


def door(s):
    s.rect(0, 0, s.w, s.h, PLANK)
    for x in range(0, s.w + 1, 100):
        s.line(x, 0, x, s.h, '#bf9a66', 3)


def hammer(x, y, turn):
    return f'<g transform="translate({x} {y}) rotate({turn})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-4 22 V-52 H4 V22 Z" fill="{WOOD}"/><path d="M-20 -66 H16 L26 -58 L16 -48 H-20 Z" fill="#7d8790"/></g>'


def pancakes(x, y, n):
    """A plate with n pancakes. (x, y) is the middle of the plate."""
    g = f'<ellipse cx="{x}" cy="{y}" rx="44" ry="10" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    return g + ''.join(f'<ellipse cx="{x + (-1) ** i * 2}" cy="{y - 6 - 9 * i}" rx="32" ry="8" fill="#e0a44e" stroke="{DARK}" stroke-width="1.8"/>' for i in range(n)) + f'<path d="M{x - 9} {y - 13 - 9 * (n - 1)} h16 v7 h-16 Z" fill="#ffe98a" stroke="{DARK}" stroke-width="1.4"/>'


def flat_cake(x, y, done):
    """One pancake, seen a little from above, with a piece of butter: brown for a day that is done, pale for a day that is still to come."""
    edge, top, middle = ('#7a4618', '#b87333', '#945521') if done else ('#d9b56e', '#fff0c4', '#f9dd9a')
    return (f'<path d="M{x - 20} {y - 2} v6 a20 13 0 0 0 40 0 v-6 Z" fill="{edge}" stroke="{INK}" stroke-width="1.8"/><ellipse cx="{x}" cy="{y - 2}" rx="20" ry="13" fill="{top}" stroke="{INK}" stroke-width="1.8"/>'
            f'<ellipse cx="{x}" cy="{y - 2}" rx="14" ry="8.5" fill="{middle}"/><path d="M{x - 6} {y - 4} l6 -4 l7 3 l-6 4 Z" fill="#ffe14d" stroke="{DARK}" stroke-width="1"/>')


TEXT = {
    'en': dict(ring='Seven hooks in a ring, each with the name of a day. A red ribbon hangs at Tuesday. Oliver stands beside the ring with a hammer', one='The ring of hooks. An arrow with the number 1 goes from Tuesday on to the next hook', six='The ring of hooks. Six arrows go from Tuesday on to Monday, and the ribbon hangs at Monday',
               seven='The ribbon hangs at Tuesday again. In the middle of the ring are ten pancakes, seven brown and three pale', count='Four hooks in two rows: Tuesday, Wednesday, Thursday, Friday. In row A the numbers 1, 2, 3 stand at Tuesday, Wednesday and Thursday. In row B three arrows with 1, 2, 3 go from Tuesday to Friday',
               feast='The ribbon hangs at Friday. Beside the ring stands a table with three plates of pancakes. Rosamund, Luka, Alice, Nell and Oliver stand behind it, and the cat sits in front', cups='Seven cups in a ring. A bean lies beside the red cup'),
    'vi': dict(ring='Bảy cái móc xếp thành vòng, mỗi móc có tên một ngày. Dải ruy băng đỏ treo ở thứ Ba. Oliver cầm búa đứng bên cạnh', one='Vòng bảy cái móc. Một mũi tên ghi số 1 đi từ thứ Ba sang móc bên cạnh', six='Vòng bảy cái móc. Sáu mũi tên đi từ thứ Ba tới thứ Hai, ruy băng treo ở thứ Hai',
               seven='Ruy băng lại treo ở thứ Ba. Giữa vòng có mười chiếc bánh, bảy chiếc nâu sậm, ba chiếc nhạt màu', count='Hai hàng, hàng nào cũng có bốn móc: thứ Ba, thứ Tư, thứ Năm, thứ Sáu. Ở hàng A, các số 1, 2, 3 nằm ở thứ Ba, thứ Tư, thứ Năm. Ở hàng B, ba mũi tên ghi 1, 2, 3 đi từ thứ Ba tới thứ Sáu',
               feast='Ruy băng treo ở thứ Sáu. Cạnh vòng móc là bàn có ba đĩa bánh. Bà Rosamund, chú Luka, Alice, bà Nell và Oliver đứng sau bàn, chú mèo ngồi phía trước', cups='Bảy chiếc cốc xếp thành vòng. Cạnh chiếc cốc đỏ có một hạt đậu'),
}


def draw(lang, t, num):
    # 1: seven hooks and a hammer
    s = Sheet(700, 460)
    door(s)
    ring(s, 268, 205, .84, lang, TODAY)
    s.add(kit.person('oliver', 620, 445, 1.5, -1, 35), hammer(563, 326, -14))
    s.save('01', lang, t['ring'])

    # 2, 3: one hop, six hops
    for name, hops, title in (('02', 1, 'one'), ('03', 6, 'six')):
        s = Sheet(700, 450)
        door(s)
        ring(s, 350, 198, 1, lang, TODAY if hops == 1 else later(hops), [later(d) for d in range(hops)], start=TODAY)
        s.save(name, lang, t[title])

    # 4: home again, and three days are left
    s = Sheet(700, 450)
    door(s)
    ring(s, 350, 198, 1, lang, later(7), start=TODAY)
    for d in range(FEAST):
        x, y = 350 + 44 * (d % 5 - 2), 186 + 42 * (d // 5)
        s.add(flat_cake(x, y, d < 7))
    s.save('04', lang, t['seven'])

    # 5: two ways of counting
    s = Sheet(700, 400)
    door(s)
    for name, y in (('A', 60), ('B', 260)):
        s.text(34, y + 12, name, size=34, bold=True)
        for j in range(4):
            x = 140 + 152 * j
            hook(s, x, y, .96, DAYS[lang][TODAY + j], ribbon=j == 0)
            if name == 'A' and j < 3:
                s.text(x + (54 if j == 0 else 9), y + 82, str(j + 1), colour=RUST, size=36, bold=True)
            if name == 'B' and j < 3:
                s.path(f'M{x + 34} {y + 56} Q{x + 80} {y + 104} {x + 134} {y + 62}', stroke=RUST, width=5)
                s.arrow(x + 122, y + 73, x + 138, y + 56, RUST, 5, head=15)
                s.text(x + 82, y + 118, str(j + 1), colour=RUST, size=36, bold=True)
    s.save('05', lang, t['count'])

    # 6: the feast
    s = Sheet(700, 470)
    lane(s, 130, houses=False)
    s.rect(0, 0, 402, 400, PLANK, DARK, 4)
    for x in range(100, 400, 100):
        s.line(x, 2, x, 398, '#bf9a66', 3)
    ring(s, 200, 180, .64, lang, FRIDAY)
    s.add(guest('luka', 517, 388, 1.12, 1), guest('nell', 604, 388, 1.12, -1))
    for who, x in (('rosamund', 470), ('alice', 560), ('oliver', 645)):
        s.add(guest(who, x, 400, 1.15, 1) if who == 'rosamund' else kit.person(who, x, 400, 1.15, -1))
    for a in (440, 672):
        s.line(a, 380, a, 452, DARK, 9)
    s.rect(416, 366, 276, 20, '#f7f3e8', INK, 2.4, r=4)
    for i in range(3):
        s.add(pancakes(464 + 90 * i, 362, 3))
    s.add(kit.cat(556, 458, .9))
    s.save('06', lang, t['feast'])

    # 7: seven cups
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#cba06b')
    for i, colour in enumerate((RED, '#4f86c6', '#f2c230', '#6aa35a', '#ffffff', '#8c6bb1', '#e58a3a')):
        x, y = 350 + 235 * sin(2 * pi * i / 7), 168 - 118 * cos(2 * pi * i / 7)
        s.add(f'<path d="M{x + 24:.1f} {y - 10:.1f} q22 0 18 16 q-4 12 -20 8" fill="none" stroke="{INK}" stroke-width="5"/><path d="M{x - 27:.1f} {y - 22:.1f} L{x - 21:.1f} {y + 24:.1f} Q{x:.1f} {y + 32:.1f} {x + 21:.1f} {y + 24:.1f} L{x + 27:.1f} {y - 22:.1f} Z" fill="{colour}" stroke="{INK}" stroke-width="2.2"/><ellipse cx="{x:.1f}" cy="{y - 22:.1f}" rx="27" ry="8" fill="{CREAM}" stroke="{INK}" stroke-width="2.2"/>')
        if i == 0:
            s.add(f'<path d="M{x - 8:.1f} {y + 56:.1f} q-14 -2 -12 -14 q4 -12 14 -6 q4 3 10 2 q10 2 4 12 q-6 8 -16 6 Z" fill="#7b3f1d" stroke="{INK}" stroke-width="1.6"/>')
    s.save('07', lang, t['cups'])


both(draw, TEXT)
