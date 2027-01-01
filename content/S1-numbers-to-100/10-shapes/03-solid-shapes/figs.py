"""The pictures of S1 10.3: three prints and a stripe in the sand, and the four solids that stand by the wall.

The prints are drawn from the sizes of the things: the crate is 70 wide, the can has a round foot of 32 and is 84 long, and the foot of the cone is too wide for the round print.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import INK, guest
from loft import (
    SHOW,
    ball,
    can,
    can_lying,
    cat_asleep,
    cone,
    cube,
    dent,
    oliver,
    paws,
    print_circle,
    print_dot,
    print_square,
    print_stripe,
    rake,
    room,
    round_path,
    sand,
    shadow,
)
from sheet import Sheet, both

CRATE, FOOT, LONG, CONE = 70, 32, 84, 1.36                                          # the side of the crate, the round foot and the length of the can, the size of the cone
THINGS = ['crate', 'can', 'ball', 'cone']
PRINTS = dict(square='crate', circle='can', dent='ball')
assert len(THINGS) == 4 and len(PRINTS) == 3 and [t for t in THINGS if t not in PRINTS.values()] == ['cone']
assert 34 * CONE > FOOT + 10                                                        # the cone stands on a round side too, but it does not fit

TEXT = {
    'en': dict(prints='A square, a circle and a small round dent are pressed into the smooth sand. A crate, a can, a ball and a paper cone stand by the wall, and Alma holds a rake',
               match='The crate, the can and the ball hang above the square, the circle and the dent, and the paper cone stands aside', stripe='Alice lifts the edge of an old sail. A broad long stripe runs through the sand, and small prints of paws run beside it',
               crate='The same crate on three different sides, with its red lid on top, in front and at the right, and before it each time a square print', can='The can stands beside a circle, lies beside a thin line, and rolls away from a long broad stripe',
               cat='Prints of paws lead through the sand to a heap of old sails, on which Euclid sleeps with sandy paws', home='A tray with flour and three prints in it, and beside it a tin, a small box and an orange',
               towers='Four towers with the letters A to D: a can on a crate, a crate on a ball, a cone on a can, and a can on the point of a cone'),
    'vi': dict(prints='Trên nền cát phẳng có một dấu vuông, một dấu tròn và một vết lõm nhỏ. Cái thùng, cái lon, quả bóng và cái nón giấy đứng sát tường, cô Alma cầm cái cào',
               match='Cái thùng, cái lon và quả bóng ở ngay phía trên dấu vuông, dấu tròn và vết lõm, cái nón giấy đứng riêng một chỗ', stripe='Alice nhấc mép cánh buồm cũ lên. Một vệt rộng và dài chạy trên cát, bên cạnh là những dấu chân nhỏ',
               crate='Vẫn cái thùng ấy đặt trên ba mặt khác nhau, nắp đỏ lúc ở trên, lúc ở trước, lúc ở bên phải, lần nào phía trước cũng có một dấu vuông', can='Cái lon đứng cạnh một dấu tròn, nằm cạnh một vệt mảnh, rồi lăn đi để lại một vệt dài và rộng',
               cat='Những dấu chân đi trên cát tới đống buồm cũ, chỗ Euclid đang ngủ, chân dính đầy cát', home='Khay bột có ba dấu in, bên cạnh là hộp thiếc, hộp giấy nhỏ và quả cam',
               towers='Bốn cái tháp mang chữ A đến D: lon đứng trên thùng, thùng đặt trên quả bóng, nón đứng trên lon, và lon đặt trên đỉnh nón'),
}


def draw(lang, t, num):
    # 1: three prints
    s = Sheet(700, 420)
    room(s, 172, (500, 18))
    s.add(cube(70, 200), can(190, 202), ball(290, 198), cone(396, 204, CONE))
    s.add(print_square(150, 316, CRATE), print_circle(312, 330, FOOT), print_dot(446, 300))
    s.add(rake(566, 226, 1.0, 8), guest('alma', 604, 388, 1.1, -1, -28))
    s.save('01', lang, t['prints'])

    # 2: who fits?
    s = Sheet(700, 400)
    sand(s, 0, lines=False)
    for x, y, half in ((126, 322, CRATE / 2), (300, 322, FOOT), (452, 322, 11)):
        s.line(x - half, 190, x - half, y - 26, SHOW, 3, '2 8')
        s.line(x + half, 190, x + half, y - 26, SHOW, 3, '2 8')
    s.add(print_square(126, 322, CRATE), print_circle(300, 322, FOOT), print_dot(452, 322))
    for thing in (cube(141, 180), can(300, 182), ball(452, 180)):
        s.add(thing.replace('fill-opacity=".30"', 'fill-opacity="0"'))
    s.add(cone(606, 262, CONE))
    s.save('02', lang, t['match'])

    # 3: the long stripe
    s = Sheet(700, 400)
    room(s, 104, None)
    s.add(print_stripe(196, 234, 440, LONG))
    step = 0
    for x in range(222, 640, 46):
        s.add(paws(x, 312 + (14 if step % 2 else -8), 0, .95))
        step += 1
    s.path('M0 148 L190 132 Q226 160 204 196 L214 300 Q120 330 0 318 Z', fill='#fffdf6', stroke=INK, width=2.4)
    s.path('M0 190 Q100 176 200 168 L205 196 Q100 206 0 220 Z M0 252 Q100 242 207 234 L210 258 Q100 268 0 280 Z', fill='#7fb0cc')
    s.add(kit.person('alice', 246, 198, 1.1, -1, -30), oliver(520, 186, 1.02, 1, 10))
    s.save('03', lang, t['stripe'])

    # 4: the crate
    s = Sheet(700, 300)
    sand(s, 0, lines=False)
    for x, lid in ((122, 'top'), (350, 'front'), (578, 'side')):
        s.add(cube(x, 138, 1.15, lid), print_square(x - 15, 222, CRATE * 1.15))
    for x in (222, 450):
        s.path(f'M{x - 24} 74 Q{x + 2} 40 {x + 26} 66', stroke=SHOW, width=4)
        s.poly([(x + 34, 78), (x + 32, 57), (x + 17, 70)], SHOW)
    s.save('04', lang, t['crate'])

    # 5: the can stands up, lies down, rolls
    s = Sheet(700, 400)
    sand(s, 0, lines=False)
    s.add(can(112, 194, 1.2), print_circle(112, 284, FOOT * 1.2))
    s.add(can_lying(336, 194, 1.2), dent(f'M{336 - LONG * .6:.1f} 270 h{LONG * 1.2:.1f} v11 h{-LONG * 1.2:.1f} Z'))
    s.add(dent(f'M{572 - LONG * .6:.1f} 120 h{LONG * 1.2:.1f} v250 h{-LONG * 1.2:.1f} Z'), can_lying(572, 130, 1.2))
    s.arrow(660, 350, 660, 120, SHOW, 4, '2 8', 16)
    s.save('05', lang, t['can'])

    # 6: the cat
    s = Sheet(700, 380)
    room(s, 150, None)
    s.add(shadow(500, 306, 176, 18))
    s.path('M330 304 Q322 262 384 254 Q398 212 470 220 Q560 204 612 244 Q684 256 676 304 Q600 318 500 314 Q392 318 330 304 Z', fill='#fffdf6', stroke=INK, width=2.4)
    s.path('M346 284 Q440 262 540 276 Q620 282 670 276 L674 292 Q600 300 520 294 Q430 284 336 302 Z', fill='#7fb0cc')
    s.path('M384 254 Q450 246 520 252 Q580 252 612 244', stroke=INK, width=1.8)
    s.add(cat_asleep(496, 228, 1.25))
    for i, x in enumerate(range(40, 320, 46)):
        s.add(paws(x, 330 - i * 5 + (12 if i % 2 else -10), -6, .95))
    s.add(can(112, 184, .95))
    s.save('06', lang, t['cat'])

    # 7: flour at home
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#fbf3e2')
    s.rect(30, 44, 390, 276, '#9aa7ad', INK, 2.4, 20)
    s.rect(48, 62, 354, 240, '#fdfaf0', '#6f7a80', 2, 10)
    for d in (round_path(128, 140, 40), 'M210 104 h112 v70 h-112 Z', round_path(226, 246, 13)):
        s.add(f'<path d="{d}" fill="#e6ddc6" stroke="#b9ab86" stroke-width="2.4"/>')
    g = shadow(510, 178, 54, 10) + f'<g stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M464 84 V168 A40 13 0 0 0 544 168 V84 Z" fill="#c9ced2"/><path d="M464 100 V152 A40 13 0 0 0 544 152 V100 A40 13 0 0 1 464 100 Z" fill="#6fa877"/>'
    g += '<path d="M524 88 V178 Q544 176 544 168 V84 Z" fill="#000" fill-opacity=".18" stroke="none"/><ellipse cx="504" cy="84" rx="40" ry="13" fill="#e9edef"/><ellipse cx="504" cy="84" rx="33" ry="9" fill="#d4dade" stroke-width="1.3"/></g>'
    g += shadow(620, 176, 58, 9) + f'<g stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M568 172 V126 h80 v46 Z" fill="#efc64f"/><path d="M568 126 l20 -18 h80 l-20 18 Z" fill="#f8de8f"/><path d="M648 172 V126 l20 -18 v46 Z" fill="#b8902c"/></g>'
    g += ball(560, 320, 1.1)
    a, b = g.rindex('<g transform="translate(560'), len(g)
    g = g[:a] + f'<g transform="translate(560 285)"><circle r="36" fill="#ef9a3d"/><path d="M17 -32 A36 36 0 1 1 -34 12 A45 45 0 0 0 17 -32 Z" fill="#000" fill-opacity=".16"/><ellipse cx="-14" cy="-16" rx="8" ry="5.5" transform="rotate(-40 -14 -16)" fill="#fff" fill-opacity=".7"/><circle r="36" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M2 -33 q12 -14 24 -6 q-10 12 -24 6 Z" fill="#6fa877" stroke="{INK}" stroke-width="1.6"/></g>' + g[b:]
    s.add(g)
    s.save('07', lang, t['home'])

    # 8: four towers
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf1dc')
    sand(s, 244, lines=False)
    bare = dict(a='fill-opacity=".30"', b='fill-opacity="0"')
    def on(thing):
        return thing.replace(bare['a'], bare['b'])
    s.add(cube(100, 268, 1.1), on(can(102, 184, 1.0)))
    s.add(ball(272, 268, 1.1), on(cube(286, 200, 1.1)))
    s.add(can(434, 268, 1.1), on(cone(434, 176, .94)))
    s.add(cone(600, 268, 1.05), on(can(600, 168, 1.05)))
    for x, name in ((100, 'A'), (272, 'B'), (434, 'C'), (600, 'D')):
        s.text(x, 312, name, INK, size=24, bold=True)
    s.save('08', lang, t['towers'])


both(draw, TEXT)
