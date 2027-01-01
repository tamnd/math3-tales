"""The pictures of S1 11.4: Carla's clock at two o'clock, at half past two and at three o'clock, and the ferry that waits.

The times are data, and the asserts work out where the hands stand. At half past two the short hand is in the middle between the 2 and the 3.
"""
from math import cos, radians, sin

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, clock, duck, ferry_side, guest, harbour, hut, waves
from sheet import Sheet, both

TWO, HALF, THREE = (2, 0), (2, 30), (3, 0)


def turns(hour, minute):
    """How far the short hand and the long hand have turned from the 12, in degrees."""
    return (hour % 12 + minute / 60) * 30, minute * 6


assert turns(*TWO) == (60, 0) and turns(*THREE) == (90, 0)                         # at the full hour the long hand stands at the 12 and the short one on a number
assert turns(*HALF) == (75, 180) and 75 - 60 == 90 - 75                            # at half past it stands in the middle, and the long hand at the 6
assert turns(3, 30)[0] == 105                                                      # Oliver's half past three would be after the 3


def planks(s):
    """The blue wall of the ticket hut from near."""
    s.rect(0, 0, s.w, s.h, '#5b8dc0')
    for x in range(0, s.w, 50):
        s.line(x, 0, x, s.h, '#3f78b5', 2)
    s.rect(0, s.h - 34, s.w, 34, WOOD)
    s.line(0, s.h - 34, s.w, s.h - 34, DARK, 2.5)


def field(s, x, y, r, first, last):
    """The part of the face between two numbers, as a yellow glow over the clock."""
    a, b = radians(first * 30 - 90), radians(last * 30 - 90)
    s.path(f'M{x} {y} L{x + r * cos(a):.1f} {y + r * sin(a):.1f} A{r} {r} 0 0 1 {x + r * cos(b):.1f} {y + r * sin(b):.1f} Z', fill=GOLD, opacity=.32)


def bell(x, y, k=1.0, swing=0):
    """The bell of the ferry on its post. (x, y) is the foot of the post, and the post is 100 high. swing: the bell rings."""
    g = f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0 V-100 H30" fill="none" stroke="{DARK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<g transform="translate(28 -98) rotate({swing})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><circle cx="0" cy="34" r="5" fill="{INK}"/><path d="M-5 4 H5 Q12 8 12 20 Q13 28 19 32 H-19 Q-13 28 -12 20 Q-12 8 -5 4 Z" fill="{GOLD}"/></g>'
    if swing:
        g += f'<path d="M-2 -62 q-8 -10 -6 -22 M60 -58 q9 -10 7 -24 M70 -52 q13 -14 10 -34" fill="none" stroke="{RUST}" stroke-width="3.4" stroke-linecap="round"/>'
    return g + '</g>'


def bag(x, y, k=1.0):
    """A paper bag with three rolls. (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><circle cx="-9" cy="-38" r="9" fill="#d99a4a"/><circle cx="9" cy="-38" r="9" fill="#d99a4a"/><circle cx="0" cy="-43" r="9" fill="#e2aa5e"/>'
            f'<path d="M-18 0 L-20 -36 L-13 -32 L-6 -36 L0 -32 L7 -36 L13 -32 L20 -36 L18 0 Z" fill="{CREAM}"/></g>')


TEXT = {
    'en': dict(two='A large clock at two o\'clock on a blue wall. Carla stands at the left, and Oliver and Alice at the right', half='Oliver looks up at the large clock with a bag of rolls. The long hand points straight down, and the short hand stands between the 2 and the 3',
               rings='Oliver walks away with his bag, while the ferry lies at the landing with Alice in it and the bell rings', three='Three clocks: two o\'clock, half past two, three o\'clock. The short hand goes from the 2 to the 3',
               leaves='The ferry is on the water with Oliver, Alice, the cat and Carla with her long oar', home='A paper clock with twelve numbers, and on it a short strip and a long strip as hands'),
    'vi': dict(two='Chiếc đồng hồ to trên vách xanh chỉ 2 giờ đúng. Bác Carla đứng bên trái, Oliver và Alice đứng bên phải', half='Oliver ôm túi bánh mì, ngẩng nhìn chiếc đồng hồ to. Kim dài chỉ thẳng xuống, kim ngắn ở giữa số 2 và số 3',
               rings='Oliver ôm túi bánh đi về, trong khi con đò vẫn nằm ở bến, Alice ngồi trong đò và chuông đang rung', three='Ba chiếc đồng hồ: 2 giờ đúng, 2 giờ rưỡi, 3 giờ đúng. Kim ngắn đi từ số 2 đến số 3',
               leaves='Con đò trên mặt nước chở Oliver, Alice và chú mèo, bác Carla cầm mái chèo dài', home='Chiếc đồng hồ giấy có mười hai số, trên đó một dải giấy ngắn và một dải giấy dài làm kim'),
}


def draw(lang, t, num):
    # 1: two o'clock
    s = Sheet(700, 360)
    planks(s)
    s.add(clock(350, 170, 142, *TWO), guest('carla', 110, 342, 1.45, 1, 30), kit.person('oliver', 560, 342, 1.45, -1, -55), kit.person('alice', 640, 342, 1.45, -1, -55))
    s.save('01', lang, t['two'])

    # 2: what Oliver sees when he comes back
    s = Sheet(700, 360)
    planks(s)
    s.add(clock(420, 170, 142, *HALF), kit.person('oliver', 150, 342, 1.5, 1, -25), bag(206, 288, 1.1))
    s.save('02', lang, t['half'])

    # 3: he goes home, and the ferry rings
    s = Sheet(700, 360)
    harbour(s, sun=(120, 40))
    s.add(hut(300, 174, *HALF, k=.78), kit.person('oliver', 560, 172, .9, 1, -35), bag(588, 142, .7))
    s.add(bell(296, 282, 1.0, 16), guest('carla', 140, 296, .95, 1, 30), kit.person('alice', 262, 300, .95, 1, 32), kit.cat(206, 284, .85, '#26241f'))
    s.add(ferry_side(230, 306, 1.0))
    s.save('03', lang, t['rings'])

    # 4: the short hand creeps from the 2 to the 3
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#f6efe0')
    for x, time in ((122, TWO), (350, HALF), (578, THREE)):
        s.add(clock(x, 125, 102, *time))
        field(s, x, 125, 97, 2, 3)
    for x in (236, 464):
        s.arrow(x - 9, 125, x + 9, 125, RUST, 4, head=10)
    s.save('04', lang, t['three'])

    # 5: out on the water
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 150, '#dff0f4')
    s.add('<circle cx="560" cy="56" r="28" fill="#fbdc86"/>')
    s.path('M0 152 Q120 96 260 134 T520 128 T700 150 V160 H0 Z', fill='#c6d9c0')
    s.rect(0, 146, 700, 194, '#9dcbd8')
    waves(s, [(60, 190), (600, 200), (30, 300), (520, 318), (330, 322), (640, 280)])
    s.add(guest('carla', 215, 250, 1.1, -1, -20), bell(470, 236, .95), kit.person('oliver', 330, 256, 1.1, 1, -20), kit.person('alice', 405, 256, 1.1, -1, -20), bag(368, 222, .8))
    s.line(172, 138, 98, 312, DARK, 7)
    s.add(ferry_side(345, 264, 1.35), kit.cat(440, 222, .9, '#26241f', -1))
    s.add(duck(600, 268, .9, -1), duck(655, 246, .7, -1))
    s.save('05', lang, t['leaves'])

    # 6: the paper clock
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#cba06b')
    for y in (76, 158, 240):
        s.line(0, y, 700, y, '#b98f5e', 2)
    x, y, r = 250, 160, 138
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    for n in range(1, 13):
        a = radians(n * 30 - 90)
        s.text(round(x + .83 * r * cos(a), 1), round(y + .83 * r * sin(a) + 9, 1), str(n), size=26, bold=True)
    for (turn, length), width, colour in zip(((turns(*HALF)[0], 66), (turns(*HALF)[1], 92)), (17, 11), (RUST, INK), strict=True):
        s.add(f'<rect x="{x - width / 2}" y="{y - length}" width="{width}" height="{length + 12}" rx="2" fill="{colour}" transform="rotate({turn:.0f} {x} {y})"/>')
    s.add('<g transform="translate(560 150) rotate(24)"><rect x="-9" y="-92" width="18" height="168" fill="#edc03e" stroke="#3b3a36" stroke-width="2"/><path d="M-9 76 L0 102 L9 76 Z" fill="#f0cba8" stroke="#3b3a36" stroke-width="2"/><path d="M-3 93 L0 102 L3 93 Z" fill="#3b3a36"/></g>')
    s.save('06', lang, t['home'])


both(draw, TEXT)
