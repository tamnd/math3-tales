"""The pictures of S1 10.3: three prints and a stripe in the sand, and the four solids that stand by the wall.

The prints are drawn from the sizes of the things: the crate is 70 wide, the can has a round foot of 32 and is 84 long, and the foot of the cone is too wide for the round print.
Each picture keeps these sizes to one another, so the cone is always wider than the can.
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
    'en': dict(prints='A square, a circle and a small round dent are pressed into the smooth sand. A crate, a can, a ball and a paper cone stand by the wall, an old sail lies in front, and Alma holds a rake',
               match='The crate, the can and the ball hang above the square, the circle and the dent, and the paper cone stands aside', stripe='Alice pulls an old sail aside. A broad long stripe runs through the sand, and small prints of paws run beside it',
               crate='The same crate three times, as it falls over to the right. Its red lid is on top, then at the right side, and then out of sight. Each time there is a square print before it', can='The can stands beside a circle, lies beside a thin line, and rolls away from a long broad stripe',
               cat='The can stands beside a long broad stripe. Prints of paws run along it to a heap of old sails, on which Euclid sleeps with sandy paws', home='A tray with flour and three prints in it, and beside it a tin, a small box and an orange',
               towers='Four towers with the letters A to D: a can on a crate, a crate on a ball, a cone on a can, and a can on the point of a cone'),
    'vi': dict(prints='Trên nền cát phẳng có một dấu vuông, một dấu tròn và một vết lõm nhỏ. Cái thùng, cái lon, quả bóng và cái nón giấy đứng sát tường, phía trước có một cánh buồm cũ, cô Alma cầm cái cào',
               match='Cái thùng, cái lon và quả bóng ở ngay phía trên dấu vuông, dấu tròn và vết lõm, cái nón giấy đứng riêng một chỗ', stripe='Alice kéo cánh buồm cũ sang một bên. Một vệt rộng và dài chạy trên cát, bên cạnh là những dấu chân nhỏ',
               crate='Vẫn cái thùng ấy vẽ ba lần, mỗi lần đổ sang phải một lượt. Nắp đỏ ở trên, rồi ở bên phải, rồi không thấy đâu. Lần nào phía trước cũng có một dấu vuông', can='Cái lon đứng cạnh một dấu tròn, nằm cạnh một vệt mảnh, rồi lăn đi để lại một vệt dài và rộng',
               cat='Cái lon đứng cạnh một vệt dài và rộng. Những dấu chân đi dọc theo vệt ấy tới đống buồm cũ, chỗ Euclid đang ngủ, chân dính đầy cát', home='Khay bột có ba dấu in, bên cạnh là lon đồ hộp, hộp giấy nhỏ và quả cam',
               towers='Bốn cái tháp mang chữ A đến D: lon đứng trên thùng, thùng đặt trên quả bóng, nón đứng trên lon, và lon đặt trên đỉnh nón'),
}


def draw(lang, t, num):
    # 1: three prints
    s = Sheet(700, 420)
    room(s, 172, (500, 18))
    s.add(cube(70, 200), can(190, 202), ball(290, 198), cone(396, 204, CONE))
    s.add(print_square(150, 306, CRATE), print_circle(312, 320, FOOT), print_dot(446, 290))
    s.path('M0 372 Q120 358 226 374 Q330 388 418 380 L436 420 H0 Z', fill='#fffdf6', stroke=INK, width=2.4)
    s.path('M0 390 Q120 376 230 391 Q330 404 424 396 L430 408 Q330 417 228 405 Q120 391 0 404 Z', fill='#7fb0cc')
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
    for x, lid in ((122, 'top'), (350, 'side'), (578, None)):                       # it falls over its right edge: the lid goes from the top to the right side and then below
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
    s.add(print_stripe(70, 246, 380, LONG * .95))
    s.add(shadow(500, 306, 176, 18))
    s.path('M330 304 Q322 262 384 254 Q398 212 470 220 Q560 204 612 244 Q684 256 676 304 Q600 318 500 314 Q392 318 330 304 Z', fill='#fffdf6', stroke=INK, width=2.4)
    s.path('M346 284 Q440 262 540 276 Q620 282 670 276 L674 292 Q600 300 520 294 Q430 284 336 302 Z', fill='#7fb0cc')
    s.path('M384 254 Q450 246 520 252 Q580 252 612 244', stroke=INK, width=1.8)
    s.add(cat_asleep(496, 228, 1.25))
    for i, x in enumerate(range(64, 324, 46)):
        s.add(paws(x, 322 + (12 if i % 2 else -10), 0, .95))
    s.add(can(112, 176, .95))
    s.save('06', lang, t['cat'])

    # 7: flour at home
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#fbf3e2')
    wide, deep = 108, 70                                                           # the lower face of the small box, and so its print
    s.rect(30, 44, 390, 276, '#9aa7ad', INK, 2.4, 20)
    s.rect(48, 62, 354, 240, '#fdfaf0', '#6f7a80', 2, 10)
    for d in (round_path(128, 140, 40), f'M210 104 h{wide} v{deep} h{-wide} Z', round_path(226, 246, 13)):
        s.add(f'<path d="{d}" fill="#e6ddc6" stroke="#b9ab86" stroke-width="2.4"/>')
    g = f'<g transform="translate(-20 0)">{shadow(510, 178, 54, 10)}<g stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M464 84 V168 A40 13 0 0 0 544 168 V84 Z" fill="#c9ced2"/><path d="M464 100 V152 A40 13 0 0 0 544 152 V100 A40 13 0 0 1 464 100 Z" fill="#6fa877"/>'
    g += '<path d="M524 88 V178 Q544 176 544 168 V84 Z" fill="#000" fill-opacity=".18" stroke="none"/><ellipse cx="504" cy="84" rx="40" ry="13" fill="#e9edef"/><ellipse cx="504" cy="84" rx="33" ry="9" fill="#d4dade" stroke-width="1.3"/></g></g>'
    p, q = round(deep * 30 / 70), round(deep * 24 / 70)                             # the same slant as the crate
    g += shadow(612, 176, 72, 9) + f'<g stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M542 174 v-44 h{wide} v44 Z" fill="#efc64f"/><path d="M542 130 l{p} {-q} h{wide} l{-p} {q} Z" fill="#f8de8f"/><path d="M{542 + wide} 174 v-44 l{p} {-q} v44 Z" fill="#b8902c"/></g>'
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
    k = .9
    s.add(cube(104, 268, k), on(can(104, 268 - 78 * k, k)))
    s.add(ball(272, 268, k), on(cube(282, 268 - 64 * k, k)))
    s.add(can(434, 268, k), on(cone(434, 268 - 84 * k, CONE * k)))
    s.add(cone(600, 268, CONE * k), on(can(600, 268 - 100 * CONE * k, k)))
    for x, name in ((100, 'A'), (272, 'B'), (434, 'C'), (600, 'D')):
        s.text(x, 316, name, INK, size=24, bold=True)
    s.save('08', lang, t['towers'])


both(draw, TEXT)
