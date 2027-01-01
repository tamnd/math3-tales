"""The pictures of S3 1.4: nests with many eggs, with one, and with none. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from market import CREAM, DARK, INK, cart, cloth, donkey, guest, hen, nest, table, yard
from sheet import Sheet, both
from sums import MONDAY, TUESDAY, WEDNESDAY

sys.path.append(str(Path(__file__).parents[1]))
from henhouse import cup, inside, slate, straw

CAT, K = '#26241f', 1.06
AT = [84, 217, 350, 483, 616]                            # the middle of each nest


def bench(s, y, eggs, places=AT):
    s.rect(14, y - 2, 672, 13, '#c98f4e', DARK, 2, r=3)
    for x in (52, 636):
        s.rect(x, y + 11, 12, 26, DARK)
    for x, n in zip(places, eggs, strict=True):
        s.add(nest(x, y, n, K))


def egg_cup(x, y):
    """An empty egg cup, 34 wide and 34 high."""
    return f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-17 -36 Q-15 -14 -4 -12 V-6 L-11 0 H11 L4 -6 V-12 Q15 -14 17 -36 Q0 -30 -17 -36 Z" fill="#8fb7cf"/></g>'


TEXT = {
    'en': dict(monday='Five nests stand on a bench. One hen sits in the middle nest, and the four others all push toward it', one='Five eggs lie in the middle nest, and the four other nests are empty',
               both='Two drawings of Alice. On the upper one, one nest has five eggs and four are empty. On the lower one, each of the five nests has one egg', four='Four empty nests on the bench. In the middle there is only some loose straw',
               kitchen='Abel stands behind a table with four empty egg cups. The slate on the wall says 4, and Oliver has no basket', cart='A donkey stands before a cart with nothing on it, and Pim looks into the cart',
               cat='A black cat lies on his back in a nest in the grass and holds four paws in the air', home='Five cups with nothing in them', up='Monday', down='Tuesday'),
    'vi': dict(monday='Năm ổ nằm trên một cái ghế dài. Một cô gà nằm trong ổ giữa, bốn cô kia chen nhau về phía ổ ấy', one='Năm quả trứng nằm trong ổ giữa, bốn ổ kia trống',
               both='Hai bức vẽ của Alice. Bức trên có một ổ năm quả trứng, bốn ổ trống. Bức dưới có năm ổ, mỗi ổ một quả', four='Bốn ổ trống trên ghế dài. Ở giữa chỉ còn ít rơm vụn',
               kitchen='Ông Abel đứng sau chiếc bàn có bốn cốc đựng trứng bỏ không. Tấm bảng trên tường ghi số 4, còn Oliver chẳng mang giỏ nào', cart='Con lừa đứng trước chiếc xe chẳng chở gì, ông Pim nhìn vào xe',
               cat='Con mèo đen nằm ngửa trong một cái ổ trên cỏ, bốn bàn chân giơ lên trời', home='Năm cái cốc không có gì ở trong', up='Thứ Hai', down='Thứ Ba'),
}


def draw(lang, t, num):
    # 1: Monday, everybody wants the nest in the middle
    s = Sheet(700, 380)
    inside(s, 196)
    bench(s, 206, [0] * 5)
    s.add(hen(350, 186, 1.06, 1, 'grey', sit=True))
    for x, y, look, colour in ((150, 344, 1, 'brown'), (256, 318, 1, 'white'), (446, 318, -1, 'brown'), (552, 346, -1, 'white')):
        s.add(hen(x, y, 1.12, look, colour))
    s.save('01', lang, t['monday'])

    # 2: where the eggs lie
    s = Sheet(700, 250)
    inside(s, 190)
    bench(s, 200, MONDAY)
    s.save('02', lang, t['one'])

    # 3: both days
    s = Sheet(700, 440)
    s.rect(0, 0, 700, 440, '#c99a63')
    for y in (96, 210, 330):
        s.line(0, y, 700, y, '#a87a45', 2)
    for y, eggs, name, turn in ((16, MONDAY, t['up'], -.7), (228, TUESDAY, t['down'], .6)):
        page = Sheet(700, 196)
        page.rect(26, 4, 648, 192, '#a87a45', opacity=.5)
        page.rect(20, 0, 648, 190, '#fffdf7', '#8d7434', 1.6)
        page.text(42, 42, name, size=27, bold=True, at='start')
        page.rect(44, 166, 600, 9, 'none', DARK, 2.4, r=3)
        for x, n in zip((96, 220, 344, 468, 592), eggs, strict=True):
            page.add(nest(x, 167, n, 1.0))
        s.add(f'<g transform="translate(0 {y}) rotate({turn} 350 96)">{"".join(page.body)}</g>')
    s.save('03', lang, t['both'])

    # 4: Wednesday
    s = Sheet(700, 250)
    inside(s, 190)
    bench(s, 200, WEDNESDAY, AT[:2] + AT[3:])
    straw(s, 350, 190, 60)
    s.save('04', lang, t['four'])

    # 5: four of what?
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f3e6cd')
    for x in (262, 320, 378):
        s.add(f'<path d="M{x} 40 V72" stroke="{DARK}" stroke-width="3"/><path d="M{x - 24} 72 h48 q-2 30 -24 30 t-24 -30 Z" fill="#8f9aa0" stroke="{INK}" stroke-width="2"/>')
    s.line(236, 40, 404, 40, DARK, 6)
    s.add(kit.person('abel', 506, 372, 1.55, -1, 26))
    table(s, 400, 386, 560, 126)
    for x in (220, 284, 348, 412):
        s.add(egg_cup(x, 260))
    s.add(kit.person('oliver', 74, 384, 1.55, 1, 24))
    slate(s, 146, 166, .84, len(WEDNESDAY))
    s.save('05', lang, t['kitchen'])

    # 6: nothing on the cart
    s = Sheet(700, 400)
    yard(s, 250)
    s.add(donkey(548, 366, 1.05, 1), cart(366, 366, 1.1, 1), guest('pim', 190, 372, 1.35, 1, 10))
    s.save('06', lang, t['cart'])

    # 7: the nest in the evening
    s = Sheet(700, 360)
    for y, h, colour in ((0, 60, '#f2b27a'), (60, 50, '#f7c68c'), (110, 250, '#fbdca6')):
        s.rect(0, y, 700, h, colour)
    s.dot(580, 136, '#e9662c', 36)
    s.path('M0 150 Q200 106 400 140 T700 128 V360 H0 Z', fill='#93a868')
    for x, y in ((60, 220), (150, 320), (560, 226), (640, 300), (90, 270), (600, 340)):
        s.path(f'M{x} {y} l-5 -13 M{x + 5} {y} v-16 M{x + 10} {y} l5 -12', stroke='#647d43', width=3, opacity=0, extra='stroke-linecap="round"')
    s.add(nest(350, 340, 0, 2.6))
    s.add(f'<g transform="translate(350 238)" fill="{CAT}"><path d="M-84 6 C-88 -34 -40 -38 10 -36 C60 -36 88 -14 82 12 Q0 44 -84 6 Z"/><circle cx="-88" cy="-12" r="31"/><path d="M-116 -24 L-130 -50 L-98 -42 Z M-116 4 L-136 24 L-98 18 Z"/>'
          f'<path d="M80 4 C126 14 132 -32 108 -48" fill="none" stroke="{CAT}" stroke-width="14" stroke-linecap="round"/><path d="M-46 -20 L-62 -74 M-16 -24 L-10 -82 M34 -24 L26 -80 M62 -18 L78 -70" stroke="{CAT}" stroke-width="18" stroke-linecap="round"/>'
          f'<g fill="#e9a7a0"><circle cx="-62" cy="-76" r="6"/><circle cx="-10" cy="-84" r="6"/><circle cx="26" cy="-82" r="6"/><circle cx="78" cy="-72" r="6"/></g>'
          f'<path d="M-98 -24 q5 5 1 10 M-98 -4 q5 5 1 10" fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round"/></g>')
    s.save('07', lang, t['cat'])

    # 8: now you
    s = Sheet(700, 180)
    cloth(s)
    for i, x in enumerate((90, 220, 350, 480, 610)):
        s.add(cup(x - 8, 136, 1.35, ['#3f78b5', '#cf4a3c', '#4f8a5b', '#edc03e', '#8161ab'][i]))
    s.save('08', lang, t['home'])


both(draw, TEXT)
