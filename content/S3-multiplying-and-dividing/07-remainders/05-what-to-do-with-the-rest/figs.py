"""The pictures of S3 7.5: 26 eggs in bags of four, a roof with holes, and a seventh bag that does not get full."""
import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD
from market import cloth, egg, guest, hall, hand, label, table
from sheet import Sheet, both

EGGS, BAG = 26, 4
FULL, REST = divmod(EGGS, BAG)
assert (FULL, REST) == (6, 2)
RAIN = '#4b86ad'


def bag(x, y, eggs=BAG, k=1.0):
    """A small net bag of string for four eggs, 96 x 146 times k, with its middle at (x, y). One can count the eggs in it."""
    assert 0 <= eggs <= BAG
    shape = 'M-13 -44 C-50 -24 -54 62 -32 66 H32 C54 62 50 -24 13 -44 Z'
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="{shape}" fill="#f6e3c5" stroke="{RUST}" stroke-width="3"/>'
    for x0 in (-33, -11, 11, 33):
        g += f'<path d="M{x0 * .33:.1f} -42 Q{x0 * 1.35:.1f} 10 {x0 * .85:.1f} 65" fill="none" stroke="{RUST}" stroke-width="1.3" opacity=".55"/>'
    for a, b in ((-17, 42), (17, 42), (-17, 2), (17, 2))[:eggs]:
        g += egg(a, b, 1.05)
    g += f'<path d="M-13 -44 L-22 -72 H22 L13 -44 Z" fill="#f6e3c5" stroke="{RUST}" stroke-width="3" stroke-linejoin="round"/><path d="M-16 -44 H16" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/></g>'
    return g


def pan(x, y, k=1.0, eggs=0):
    """A frying pan from the side; the end of its handle is at (x, y), and it is 130 k long to the right."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M0 0 L60 4" stroke="{DARK}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M56 -8 H132 L124 12 H64 Z" fill="#4a4a55" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            + ''.join(f'<path d="M{72 + 30 * i} -8 q9 -11 18 0 Z" fill="#f2b531" stroke="#b9802a" stroke-width="1.6"/>' for i in range(eggs)) + '</g>')


def drop(x, y, k=1.0):
    return f'<path d="M{x} {y - 11 * k} C{x + 3 * k} {y - 4 * k} {x + 7 * k} {y} {x + 7 * k} {y + 4 * k} A{7 * k} {7 * k} 0 0 1 {x - 7 * k} {y + 4 * k} C{x - 7 * k} {y} {x - 3 * k} {y - 4 * k} {x} {y - 11 * k} Z" fill="{RAIN}"/>'


def dish(x, y, k=1.0, eggs=REST):
    """A flat dish from the side with the eggs of the supper standing in it. (x, y) is the middle of its base."""
    return (''.join(egg(x + (34 * i - 17) * k, y - 24 * k, 1.05 * k) for i in range(eggs))
            + f'<path d="M{x - 52 * k} {y - 16 * k} H{x + 52 * k} L{x + 34 * k} {y} H{x - 34 * k} Z" fill="#fff" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')


def umbrella(x, y, k=1.0):
    """An open umbrella; its handle ends at (x, y), and its top is 190 k higher."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M0 0 V-176" stroke="{WOOD}" stroke-width="6"/>'
            f'<path d="M-104 -104 C-96 -196 96 -196 104 -104 Q78 -122 52 -104 Q26 -122 0 -104 Q-26 -122 -52 -104 Q-78 -122 -104 -104 Z" fill="#8a3b57"/></g>')


def wet(s, holes):
    """Holes in the roof of the hall, and under each of them a column of drops down to the height that is given."""
    for x, low in holes:
        s.add(f'<ellipse cx="{x}" cy="26" rx="20" ry="9" fill="#dfe7ea" stroke="{DARK}" stroke-width="2.4"/>')
        for i, y in enumerate(range(80, low, 34)):
            s.add(drop(x + (-5, 6, 0)[i % 3], y, .9))


def rain(s, x1, y1, x2, y2):
    for i, x in enumerate(range(x1 + 8, x2 - 8, 17)):
        for y in range(y1 + 8 + 13 * (i % 3), y2 - 22, 44):
            s.line(x, y, x - 4, y + 15, RAIN, 2.4)


TEXT = {
    'en': dict(ask=('Bags to sell?', 'Bags to carry?', 'Eggs to fry?'), sign='Only full bags', line='26 ÷ 4 = 6 r 2', p1='A sign, six bags of four eggs, and two eggs beside them', p2='Rain comes through three holes in the roof of the hall. On the table stand six bags of eggs and a dish with two eggs',
               p3='In the kitchen stand six bags on the table, and Pim stands at the stove before a pan with nothing in it but butter', p4='The table in the hall: only a dish with two eggs stands on it, and the rain falls through the roof',
               p5='Oliver runs across the yard in the rain with a bag that holds two eggs', p6='The line 26 ÷ 4 = 6 r 2, and three pictures with a question each: a full bag with a coin, bags to sell; a bag with two eggs under an umbrella, bags to carry; and a pan, eggs to fry',
               p7='Pim cooks two eggs and holds an umbrella over the pan, because water drips through the ceiling', p8='26 beans and eight paper cups'),
    'vi': dict(ask=('Bán mấy túi?', 'Mang mấy túi?', 'Rán mấy quả?'), sign='Chỉ bán túi đầy', line='26 : 4 = 6 (dư 2)', p1='Tấm biển, sáu túi trứng mỗi túi bốn quả, và hai quả nằm bên cạnh', p2='Mưa dột qua ba lỗ thủng trên mái chợ. Trên bàn có sáu túi trứng và một cái đĩa đựng hai quả',
               p3='Trong bếp, sáu túi trứng đặt trên bàn, ông Pim đứng bên bếp lò, trong chảo mới chỉ có bơ', p4='Cái bàn ngoài chợ chỉ còn một đĩa hai quả trứng, mưa dột qua mái',
               p5='Oliver chạy qua sân dưới mưa, tay xách một túi có hai quả trứng', p6='Dòng 26 : 4 = 6 (dư 2) và ba hình, mỗi hình một câu hỏi: túi đầy với đồng tiền, bán mấy túi; túi hai quả dưới chiếc ô, mang mấy túi; chiếc chảo, rán mấy quả',
               p7='Ông Pim rán hai quả trứng, tay giơ ô che chảo vì trần bếp bị dột', p8='26 hạt đậu và tám cái cốc giấy'),
}


def stove(s, x, y):
    """The stove, 190 wide, with its upper left corner at (x, y). A pan on it has its handle at (x + 6, y - 12)."""
    s.rect(x, y, 190, 112, '#5d6670', INK, 2.6, r=4)
    s.rect(x + 22, y + 30, 88, 60, '#3a3f47', INK, 2, r=4)
    s.add(f'<path d="M{x + 36} {y + 88} q4 -26 12 -34 q2 14 10 18 q2 -20 14 -28 q2 24 14 44 Z" fill="#e8872e"/>')
    s.dot(x + 140, y + 38, GOLD, 6)
    s.dot(x + 164, y + 38, GOLD, 6)


def kitchen(s, ground):
    s.rect(0, 0, 700, ground, '#f3dfb8')
    s.rect(0, ground, 700, s.h - ground, '#c98a5e')
    for x in range(0, 700, 58):
        s.line(x, ground, x, s.h, '#a86d45', 1.6)
    s.line(0, ground, 700, ground, DARK, 2.4)


def draw(lang, t, num):
    # 1: what is for sale
    s = Sheet(700, 430)
    cloth(s)
    label(s, 350, 52, t['sign'], 28, 290)
    for i in range(FULL):
        s.add(bag(92 + 118 * (i % 3), 166 + 168 * (i // 3)))
    s.add(egg(520, 250, 1.3, turn=-20), egg(596, 262, 1.3, turn=24))
    s.save('01', lang, t['p1'])

    # 2: the roof
    s = Sheet(700, 360)
    hall(s, 318, behind=False)
    table(s, 350, 340, 560, 96)
    for i in range(FULL):
        s.add(bag(126 + 68 * i, 200, k=.66))
    s.add(dish(556, 244, .9))
    wet(s, ((158, 130), (330, 130), (556, 190)))
    s.save('02', lang, t['p2'])

    # 3: in the kitchen
    s = Sheet(700, 360)
    kitchen(s, 300)
    table(s, 198, 336, 384, 92)
    for i in range(FULL):
        s.add(bag(40 + 63 * i, 200, k=.62))
    stove(s, 502, 232)
    s.add(guest('pim', 452, 340, 1.6, 1, -18, holds=False))
    s.add('<path d="M584 211 q3 -12 14 -12 h16 q9 0 11 7 q12 -1 18 5 Z" fill="#f2c84b" stroke="#b9802a" stroke-width="1.8" stroke-linejoin="round"/>', pan(506, 220, 1.02))
    s.save('03', lang, t['p3'])

    # 4: still out there
    s = Sheet(700, 360)
    hall(s, 318, behind=False)
    table(s, 350, 340, 560, 96)
    s.add(dish(556, 244, .9))
    wet(s, ((158, 240), (330, 240), (556, 190)))
    s.save('04', lang, t['p4'])

    # 5: one bag more
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#c3d0d6')
    s.rect(0, 262, 700, 78, '#a9b98a')
    for x, y in ((180, 306), (470, 318), (610, 290)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="46" ry="8" fill="#8fb3c6"/>')
    rain(s, 0, 0, 700, 262)
    s.rect(556, 66, 104, 204, WOOD, INK, 2.6)
    s.add(f'<circle cx="574" cy="176" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>')
    s.add(kit.person('oliver', 250, 300, 2, 1, 0))
    s.add(bag(250 + 2 * 45, 300 - 2 * 76 + 74, REST, .98))
    for y in (190, 226, 262):
        s.line(150, y, 190, y, '#fffdf7', 4)
    s.save('05', lang, t['p5'])

    # 6: one line and three questions
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, CREAM)
    s.text(350, 58, t['line'], size=42, bold=True)
    for i in range(3):
        x = 122 + 228 * i
        s.rect(x - 102, 92, 204, 244, '#fffdf7', DARK, 2.4, r=10)
        s.text(x, 320, t['ask'][i], RUST, size=25, bold=True)
    s.add(bag(100, 204, k=1.05), f'<circle cx="184" cy="146" r="25" fill="{GOLD}" stroke="#a87c1c" stroke-width="3"/><circle cx="184" cy="146" r="17" fill="none" stroke="#a87c1c" stroke-width="2"/>')
    s.add(umbrella(362, 280, .8), bag(318, 234, REST, k=.66))
    s.add(pan(510, 222, 1.02))
    s.path('M588 196 q-8 -12 0 -24 t0 -24 M610 196 q-8 -12 0 -24 t0 -24', stroke='#8b9aa5', width=3.4, opacity=0, extra='stroke-linecap="round"')
    s.save('07', lang, t['p6'])

    # 7: supper
    s = Sheet(700, 400)
    kitchen(s, 344)
    s.rect(0, 0, 700, 20, '#d9c295', DARK, 2)
    s.add('<ellipse cx="404" cy="20" rx="42" ry="9" fill="#a9b6b4"/>')
    for y in (50, 84):
        s.add(drop(404, y))
    stove(s, 330, 262)
    s.add(guest('pim', 232, 374, 1.85, 1, 24, holds=False))
    hx, hy = hand('pim', 232, 374, 1.85, 1, 24)
    s.add(f'<g transform="rotate(20 {hx:.1f} {hy:.1f})">{umbrella(hx, hy + 14, .8)}</g>')
    s.add(pan(336, 250, 1.05, REST))
    s.save('06', lang, t['p7'])

    # 8: at home
    s = Sheet(700, 330)
    cloth(s, '#f3dfb8')
    for i in range(EGGS):
        x, y = 48 + 44 * (i % 7), 64 + 62 * (i // 7)
        s.add(f'<ellipse cx="{x + (i * 5) % 7 - 3}" cy="{y + (i * 3) % 8 - 4}" rx="15" ry="10" fill="#b5673c" stroke="{INK}" stroke-width="1.8" transform="rotate({(i * 47) % 90 - 45} {x} {y})"/>')
    for i in range(8):
        x, y = 402 + 82 * (i % 4), 110 + 140 * (i // 4)
        s.add(f'<g stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M{x - 29} {y - 34} L{x - 21} {y + 36} H{x + 21} L{x + 29} {y - 34} Z" fill="#fffdf7"/><ellipse cx="{x}" cy="{y - 34}" rx="29" ry="9" fill="#dfe3e0"/></g>')
    s.save('08', lang, t['p8'])


both(draw, TEXT)
