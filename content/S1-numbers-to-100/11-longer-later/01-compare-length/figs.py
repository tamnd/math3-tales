"""The pictures of S1 11.1: Oliver on a crate, two children back to back, and two oars that hang on hooks of different height.

All heights are data. The asserts compare them with the words of the tale: who is longer, and what sticks out further at the top.
"""
import kit
from landing import BOATS, CRATE, DARK, INK, WOOD, cloud, crate, duck, guest, waves
from sheet import Sheet, both

OLIVER, ALICE, BOX = 118, 104, 32                                                  # heights in the units of kit.person
BLUE, RED = 200, 230                                                               # the two oars
RED_FOOT, BLUE_FOOT = 0, 52                                                        # how high their lower ends hang over the same line
SPOONS = dict(soup=170, tea=128)                                                   # the two spoons at home
HIDDEN = dict(soup=104, tea=34)                                                    # what the fist hides of each

assert OLIVER + BOX > OLIVER > ALICE and OLIVER - ALICE < BOX                      # on the floor he is still taller, but only a little
assert RED > BLUE and BLUE_FOOT + BLUE > RED_FOOT + RED                            # the red oar is longer, and the blue one sticks out further
assert SPOONS['soup'] > SPOONS['tea'] and SPOONS['soup'] - HIDDEN['soup'] < SPOONS['tea'] - HIDDEN['tea']


def landing(s, floor, horizon=150):
    """The boards of the landing from near: sky, water and a wooden floor whose edge is at y = floor."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(150, 46), cloud(560, 62, .75))
    s.rect(0, horizon, s.w, s.h - horizon, '#9dcbd8')
    waves(s, [(x, horizon + d) for x, d in ((30, 26), (190, 44), (330, 22), (480, 48), (620, 28)) if horizon + d < floor - 8])
    s.rect(0, floor, s.w, s.h - floor, WOOD)
    s.line(0, floor, s.w, floor, DARK, 2.5)
    for y in range(round(floor) + 26, s.h, 24):
        s.line(0, y, s.w, y, DARK, 1)
    for i, x in enumerate(range(60, s.w, 105)):
        s.line(x + 40 * (i % 2), floor + 2, x + 40 * (i % 2), min(floor + 26, s.h), DARK, 1)


def hull(x, y, w, h, colour):
    """A boat that lies upside down on the boards; its rim is on y."""
    return (f'<path d="M{x - w} {y} Q{x - w * .9} {y - h * .9} {x - w * .55} {y - h} H{x + w * .55} Q{x + w * .9} {y - h * .9} {x + w} {y} Z" fill="{colour}" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M{x - w * .93} {y - h * .36} H{x + w * .93} M{x - w * .82} {y - h * .7} H{x + w * .82}" stroke="{DARK}" stroke-width="1.6" opacity=".6" fill="none"/>'
            f'<path d="M{x - w * .6} {y - h} H{x + w * .6}" stroke="{DARK}" stroke-width="7" stroke-linecap="round"/>')


def oar(x, foot, length, colour):
    """An oar that stands on its blade: the lower end is at y = foot and the grip is length above it."""
    top, blade = foot - length, min(74, length * .36)
    return (f'<g stroke="{INK}" stroke-width="2" stroke-linejoin="round"><rect x="{x - 5}" y="{top}" width="10" height="{length - blade + 8:.1f}" rx="5" fill="#dcbb8c"/>'
            f'<path d="M{x - 5} {foot - blade:.1f} Q{x - 19} {foot - blade * .7:.1f} {x - 17} {foot - 8} Q{x} {foot + 8} {x + 17} {foot - 8} Q{x + 19} {foot - blade * .7:.1f} {x + 5} {foot - blade:.1f} Z" fill="{colour}"/>'
            f'<rect x="{x - 7}" y="{top + 18}" width="14" height="22" fill="{colour}"/></g>')


def wall(s, floor):
    """The blue wall of the ticket hut from near, with its window, and the boards in front of it."""
    s.rect(0, 0, s.w, s.h, '#5b8dc0')
    for x in range(0, s.w, 50):
        s.line(x, 0, x, floor, '#3f78b5', 2)
    s.rect(0, floor, s.w, s.h - floor, WOOD)
    s.line(0, floor, s.w, floor, DARK, 2.5)


def spoon(x, bowl_top, length, w, colour):
    """A spoon that stands on the end of its handle."""
    foot = bowl_top + length
    return (f'<g fill="{colour}" stroke="{INK}" stroke-width="2"><path d="M{x - 4} {bowl_top + w * 1.9:.1f} L{x - 6} {foot - 5} Q{x} {foot + 5} {x + 6} {foot - 5} L{x + 4} {bowl_top + w * 1.9:.1f} Z"/>'
            f'<ellipse cx="{x}" cy="{bowl_top + w:.1f}" rx="{w * .68:.1f}" ry="{w}"/></g><ellipse cx="{x}" cy="{bowl_top + w:.1f}" rx="{w * .42:.1f}" ry="{w * .7:.1f}" fill="#fff" opacity=".45"/>')


TEXT = {
    'en': dict(hidden='Oliver and Alice look over a boat that lies upside down, and his head is far above hers', feet='The same two children without the boat: Oliver stands on a crate',
               back='Oliver and Alice stand back to back on the boards, and he is a little taller', hooks='A blue and a red oar hang on a blue wall. The blue one hangs higher at both ends', floor='The two oars stand on the boards, and the red one is longer',
               cat='The cat sits on the crate beside a duck', home='A fist holds two spoons, and beside it the same spoons stand on a table'),
    'vi': dict(hidden='Oliver và Alice nhìn qua một chiếc thuyền úp, đầu Oliver cao hơn hẳn đầu Alice', feet='Vẫn hai bạn ấy, không còn chiếc thuyền che: Oliver đứng trên thùng gỗ',
               back='Oliver và Alice đứng áp lưng trên sàn gỗ, Oliver cao hơn một chút', hooks='Mái chèo xanh và mái chèo đỏ treo trên vách xanh. Cả hai đầu mái chèo xanh đều ở cao hơn', floor='Hai mái chèo đứng trên sàn gỗ, mái chèo đỏ dài hơn',
               cat='Chú mèo ngồi trên thùng gỗ, bên cạnh một con vịt', home='Một nắm tay cầm hai chiếc thìa, bên cạnh vẫn hai chiếc thìa ấy đứng trên mặt bàn'),
}


def draw(lang, t, num):
    k, floor = 1.62, 322

    # 1 and 2: with the boat in front, and without it
    for name, title, covered in (('01', 'hidden', True), ('02', 'feet', False)):
        s = Sheet(700, 380)
        landing(s, floor)
        s.add(crate(270 - CRATE * BOX * k / CRATE / 2, floor + 4, BOX * k / CRATE))
        s.add(kit.person('oliver', 270, floor + 4 - BOX * k, k, 1, -60), kit.person('alice', 420, floor + 4, k, -1, -60))
        if covered:
            s.add(hull(350, 372, 290, 118, BOATS['yellow']))
        s.save(name, lang, t[title])

    # 3: back to back
    s = Sheet(700, 380)
    landing(s, floor)
    s.add(crate(560, floor + 4, BOX * k / CRATE))
    s.add(kit.person('alice', 333, floor + 4, k, -1, -75), kit.person('oliver', 372, floor + 4, k, 1, -75), kit.cat(200, floor + 4, 1.25, '#26241f'))
    for x, high in ((333, ALICE), (372, OLIVER)):
        y = floor + 4 - high * k
        s.line(x - 62 if x < 350 else x, y - 7, x if x < 350 else x + 62, y - 7, '#c2410c', 3, '7 6')
    s.save('03', lang, t['back'])

    # 4: on the hooks. The lower end of the red oar is the line from which both are measured
    s = Sheet(700, 400)
    floor = 352
    wall(s, floor)
    low = 318
    for x, foot, length, colour in ((310, low - BLUE_FOOT, BLUE, BOATS['blue']), (400, low - RED_FOOT, RED, BOATS['red'])):
        s.add(oar(x, foot, length, colour))
        s.path(f'M{x - 15} {foot - length + 52} h30 v-9 M{x - 15} {foot - length + 52} v-9', stroke=INK, width=5, opacity=0, extra='stroke-linecap="round"')
    s.add(guest('carla', 560, 372, 1.5, -1, 12), kit.person('oliver', 150, 372, 1.5, 1, 20))
    s.save('04', lang, t['hooks'])

    # 5: both on the boards
    s = Sheet(700, 400)
    wall(s, floor)
    low = 366
    for x, length, colour in ((320, BLUE, BOATS['blue']), (390, RED, BOATS['red'])):
        s.add(oar(x, low - 2, length, colour))
    s.line(250, low + 4, 460, low + 4, '#fffdf7', 4)
    s.add(guest('carla', 540, 376, 1.5, -1, 5), kit.person('oliver', 180, 376, 1.5, 1, 5), kit.person('alice', 90, 376, 1.5, 1))
    s.save('05', lang, t['floor'])

    # 6: the cat is tall now
    s = Sheet(700, 300)
    landing(s, 230, 110)
    s.add(crate(300, 262, 1.9), kit.cat(344, 262 - 1.9 * CRATE + 4, 1.5, '#26241f'), duck(510, 266, 1.25, -1), duck(600, 262, 1.05, -1))
    s.save('06', lang, t['cat'])

    # 7: two spoons in a fist, and on the table
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#f6efe0')
    s.rect(0, 286, 700, 54, WOOD)
    s.line(0, 286, 700, 286, DARK, 2.5)
    s.line(350, 30, 350, 262, '#d8cbb0', 3, '4 10')
    for x, name, w, colour in ((142, 'soup', 27, '#c9d2d6'), (204, 'tea', 19, '#e6c774')):
        s.add(spoon(x, 142 - (SPOONS[name] - HIDDEN[name]), SPOONS[name], w, colour))
    s.add(f'<g fill="{kit.SKIN}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M100 148 Q98 140 110 140 H232 Q246 142 246 156 V226 Q244 262 214 266 L210 286 H138 L134 266 Q102 260 100 226 Z"/>'
          '<path d="M246 168 Q262 176 256 196 Q248 210 226 206" /><path d="M102 168 H226 M101 194 H226 M103 220 H222" fill="none"/></g>')
    for x, name, w, colour in ((470, 'soup', 27, '#c9d2d6'), (550, 'tea', 19, '#e6c774')):
        s.add(spoon(x, 284 - SPOONS[name], SPOONS[name], w, colour))
    s.save('07', lang, t['home'])


both(draw, TEXT)
