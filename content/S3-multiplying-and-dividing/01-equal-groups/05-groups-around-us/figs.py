"""The pictures of S3 1.5: which things are the groups, and how many are in each. The numbers come from sums.py."""
import sys
from math import cos, pi, sin
from pathlib import Path

import kit
from landing import oak
from market import CREAM, DARK, INK, cloth, guest, hen, hen_house, table
from sheet import Sheet, both
from sums import CHICKS, CUPS, MOTHERS, SHADE, SPOONS, SUN

sys.path.append(str(Path(__file__).parents[1]))
from henhouse import button, cup, family, spoon

CAT, SAND, RED, YELLOW = '#26241f', '#e6d2a5', '#cf4a3c', '#f2c230'
COLOURS = ['brown', 'white', 'grey', 'brown', 'white', 'grey', 'brown', 'white']


def ground(s, horizon=None):
    """The sand of the yard from above, or with a strip of grass and sky behind it."""
    s.rect(0, 0, s.w, s.h, SAND)
    if horizon:
        s.rect(0, 0, s.w, horizon, '#dff0f4')
        s.path(f'M0 {horizon - 30} Q{s.w * .4:.0f} {horizon - 62} {s.w} {horizon - 34} V{horizon} H0 Z', fill='#bcd6a0')
    for i in range(14):
        x, y = (i * 211 + 40) % s.w, (i * 97 + 30) % s.h
        if y > (horizon or 0) + 14:
            s.path(f'M{x} {y} h14 m9 4 h7', stroke='#c3a970', width=2.4, opacity=0, extra='stroke-linecap="round"')


def group(s, x, y, small, r=23, ring=46):
    """One large button with small ones in a half ring below it."""
    s.add(button(x, y, r, RED))
    for i in range(small):
        a = pi * (i + .5) / small if small > 3 else pi * (i + .7) / (small + .4)
        s.add(button(x + ring * cos(a) * 1.12, y + ring * sin(a), 10.5, YELLOW))


def walking_cat(x, y, k=1.0):
    """Euclid walks to the right and looks back to the left."""
    return (f'<g transform="translate({x} {y}) scale({k})" fill="{CAT}"><path d="M-74 0 V-52 C-80 -96 -40 -104 10 -98 C50 -96 74 -84 74 -52 V0 H56 V-38 H-52 V0 Z"/><circle cx="74" cy="-106" r="27"/><path d="M98 -118 L94 -152 L72 -130 Z M70 -130 L50 -148 L52 -114 Z"/>'
            f'<path d="M-70 -72 C-104 -84 -96 -130 -112 -146" fill="none" stroke="{CAT}" stroke-width="12" stroke-linecap="round"/><circle cx="62" cy="-108" r="3.8" fill="{CREAM}"/></g>')


TEXT = {
    'en': dict(pim='Pim looks out of the window of the hen house. Alice and Oliver stand at a table with a box full of large and small buttons', alice='Three large buttons, and five small buttons beside each of them',
               walk='Five hens walk over the yard, and three chicks run behind each. Before three of the hens lies a large button', two='On the left Alice with three large buttons and five small ones beside each. On the right Oliver with five large buttons and three small ones beside each',
               sun='Eight hens stand in the sun, and three hens stand in the shadow of a tree', cat='Two hens with three chicks each walk to the hen house. Behind them walks a black cat and looks back',
               home='Picture A: two cups with four spoons each. Picture B: four cups with two spoons each'),
    'vi': dict(pim='Ông Pim nhìn ra từ cửa sổ chuồng gà. Alice và Oliver đứng bên chiếc bàn có hộp đầy cúc to và cúc nhỏ', alice='Ba cái cúc to, cạnh mỗi cái có năm cái cúc nhỏ',
               walk='Năm cô gà đi qua sân, sau mỗi cô có ba chú gà con. Trước mặt ba cô có một cái cúc to', two='Bên trái là Alice với ba cái cúc to, mỗi cái kèm năm cúc nhỏ. Bên phải là Oliver với năm cái cúc to, mỗi cái kèm ba cúc nhỏ',
               sun='Tám cô gà đứng ngoài nắng, ba cô gà đứng dưới bóng cây', cat='Hai cô gà, mỗi cô dẫn ba chú gà con, đi về chuồng. Đằng sau là một con mèo đen đang ngoái lại nhìn',
               home='Hình A: hai cái cốc, mỗi cốc bốn cái thìa. Hình B: bốn cái cốc, mỗi cốc hai cái thìa'),
}


def draw(lang, t, num):
    # 1: the window
    s = Sheet(700, 400)
    ground(s, 250)
    s.rect(0, 0, 330, 300, '#d8ab72', DARK, 2.4)
    for y in range(44, 300, 44):
        s.line(0, y, 330, y, '#b98a4e', 1.8)
    s.poly([(0, 0), (356, 0), (340, 30), (0, 30)], '#c9503f', DARK, 2)
    s.rect(98, 74, 152, 138, '#4b3724', DARK, 4)
    s.add(f'<defs><clipPath id="w"><rect x="100" y="60" width="200" height="150"/></clipPath></defs><g clip-path="url(#w)">{guest("pim", 168, 330, 1.72, 1, 8)}</g>')
    s.rect(88, 208, 172, 13, '#c98f4e', DARK, 2, r=3)
    s.add(kit.person('alice', 416, 360, 1.5, -1, 30), kit.person('oliver', 634, 360, 1.5, -1, -66))
    table(s, 520, 384, 330, 92)
    s.rect(462, 262, 116, 30, '#f6efdf', DARK, 2.2, r=4)
    for i, (x, y) in enumerate(((478, 258), (504, 255), (530, 259), (558, 256), (491, 246), (545, 245), (518, 243))):
        s.add(button(x, y, 12 if i % 2 else 7.5, RED if i % 2 else YELLOW))
    s.add(button(386, 285, 13, RED), button(604, 286, 8, YELLOW))
    s.save('01', lang, t['pim'])

    # 2: Alice's buttons
    s = Sheet(700, 230)
    cloth(s)
    for x in (130, 350, 570):
        group(s, x, 86, MOTHERS, 34, 72)
    s.save('02', lang, t['alice'])

    # 3: the real hens
    s = Sheet(700, 440)
    ground(s)
    places = [(226, 122), (566, 122), (226, 262), (566, 262), (396, 402)]
    assert len(places) == MOTHERS
    for i, (x, y) in enumerate(places):
        s.add(family(x, y, CHICKS, 1.1, COLOURS[i]))
        if i < CHICKS:
            s.add(button(x + 74, y - 14, 17, RED))
    s.save('03', lang, t['walk'])

    # 4: two pictures with the same number of small buttons
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 130, '#f3e6cd')
    s.add(kit.person('alice', 175, 176, 1.35, 1, -70), kit.person('oliver', 525, 176, 1.35, -1, -70))
    s.rect(0, 122, 700, 308, '#cfe2e3', DARK, 2)
    s.line(350, 122, 350, 430, DARK, 3, '8 8')
    for x, y in ((92, 182), (258, 182), (175, 312)):
        group(s, x, y, MOTHERS, 26, 54)
    for x, y in ((436, 182), (608, 182), (436, 272), (608, 272), (522, 358)):
        group(s, x, y, CHICKS, 23, 42)
    s.save('04', lang, t['two'])

    # 5: sun and shade
    s = Sheet(700, 420)
    ground(s, 180)
    s.dot(60, 58, '#f6c84c', 30)
    s.add('<ellipse cx="574" cy="318" rx="124" ry="88" fill="#b7a67c"/>', oak(566, 262, 1.05))
    sun = ((60, 262), (172, 250), (284, 266), (388, 244), (66, 378), (180, 364), (290, 384), (386, 366))
    shade = ((510, 318), (636, 322), (566, 388))
    assert (len(sun), len(shade)) == (SUN, SHADE)
    for i, (x, y) in enumerate(sun + shade):
        s.add(hen(x, y, .98, -1 if i % 3 == 2 else 1, COLOURS[i % 8]))
    s.save('05', lang, t['sun'])

    # 6: who comes last
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f0c9a0')
    s.dot(96, 196, '#e8743a', 44)
    s.path('M0 196 Q240 160 420 186 T700 180 V360 H0 Z', fill='#a9b583')
    s.path('M0 232 Q350 212 700 230 V360 H0 Z', fill='#d9bd8c')
    s.add(hen_house(612, 272, 1.25))
    s.add(family(498, 334, CHICKS, .92, 'white'), family(302, 334, CHICKS, .92, 'brown'))
    s.add(walking_cat(82, 340, .58))
    s.save('06', lang, t['cat'])

    # 7: now you
    s = Sheet(700, 330)
    cloth(s)
    s.line(350, 16, 350, 314, '#fff', 5)
    s.text(36, 46, 'A', INK, size=32, bold=True)
    s.text(384, 46, 'B', INK, size=32, bold=True)
    for x in (110, 252):
        for j in range(CUPS):
            s.add(spoon(x - 36 + 24 * j, 160 - 6 * (j % 2), .95, 66 + 16 * j))
        s.add(cup(x, 256, 1.2, '#3f78b5'))
    for x, y in ((464, 146), (604, 146), (464, 296), (604, 296)):
        for j in range(SPOONS):
            s.add(spoon(x - 12 + 24 * j, y - 78, .8, 76 + 28 * j))
        s.add(cup(x, y, 1.0, '#3f78b5'))
    s.save('07', lang, t['home'])


both(draw, TEXT)
