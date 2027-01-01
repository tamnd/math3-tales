"""The pictures of S4 3.2: two children one step apart in the fog, at 6499 and 6500, and the two white stones."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import CREAM, DARK, GOLD, INK, coast, road, strip
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from rounding import FAR, NEAR, big, bread, cheese, fog, hand, mouth, near, sandwich  # noqa: E402

OLIVER, ALICE, LOW, HIGH, HOME = 6499, 6500, 6000, 7000, 24873
assert ALICE - OLIVER == 1 and (near(OLIVER, 1000), near(ALICE, 1000)) == (LOW, HIGH) and near(HOME, 1000) == 25000

TEXT = {
    'en': dict(hands='Oliver and Alice shake hands in thick fog. He has a loaf of bread under his arm and has gone 6499 steps, she has a piece of cheese and has gone 6500', where='The coast road with the white stones 6000 and 7000 and a mark at each hundred steps. A round glass shows a place between them, where Oliver stands on step 6499 and Alice on step 6500',
               gone='The fog has gone. Oliver sits at the white stone 6000 with his bread, and Alice sits at the white stone 7000 with her cheese', sand='Two numbers in the sand, 6499 and 6500, one under the other',
               pieces='The road from 6000 to 7000 in ten pieces of a hundred steps. Oliver has 4 full pieces and 99 steps, and he stands a little before the line in the middle. Alice has 5 full pieces and stands on the line', lunch='Oliver and Alice sit on the grass at the road, each with a sandwich in the hand, and the black cat sits between them with a piece of cheese',
               home='A paper strip with the digits 2, 4, 8, 7, 3 in five boxes, with a dashed line between the boxes, and a short strip with three zeros'),
    'vi': dict(hands='Oliver và Alice bắt tay nhau trong sương dày. Cậu cắp ổ bánh mì và đã đi 6499 bước, cô bé cầm miếng pho mát và đã đi 6500 bước', where='Con đường ven biển với hai hòn đá trắng 6000 và 7000, cứ một trăm bước có một vạch. Chiếc kính tròn phóng to một chỗ ở giữa: Oliver đứng ở bước 6499, Alice đứng ở bước 6500',
               gone='Sương đã tan. Oliver ngồi bên hòn đá trắng 6000 với ổ bánh mì, Alice ngồi bên hòn đá trắng 7000 với miếng pho mát', sand='Hai số viết trên cát, 6499 ở trên và 6500 ở dưới',
               pieces='Đoạn đường từ 6000 đến 7000 chia thành mười khúc, mỗi khúc một trăm bước. Oliver đi được 4 khúc đầy và 99 bước, còn cách vạch chính giữa một chút. Alice đi được 5 khúc đầy, đứng đúng trên vạch', lunch='Oliver và Alice ngồi trên cỏ ven đường, mỗi bạn cầm một chiếc bánh kẹp, mèo đen ngồi giữa với một miếng pho mát',
               home='Băng giấy năm ô ghi các chữ số 2, 4, 8, 7, 3, giữa các ô có vạch đứt, và một băng giấy ngắn ghi ba chữ số 0'),
}


def sitting(who, x, y, k, look):
    """A child who sits on the grass: the person without legs, and the legs in front."""
    high, legs = (118, '#4a4a55') if who == 'oliver' else (104, '#7a4a2b')
    cut = round(high * .3 * k, 1)
    name = f'c{who}{int(x)}'
    return (f'<clipPath id="{name}"><rect x="{x - 90}" y="{y - 220}" width="180" height="{220 - cut * .1:.1f}"/></clipPath><g clip-path="url(#{name})">{kit.person(who, x, round(y + cut, 1), k, look, -38)}</g>'
            f'<path d="M{x - 8 * look * k} {y - 5 * k} H{x + 46 * look * k} v{-9 * k}" fill="none" stroke="{INK}" stroke-width="{15 * k}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{x - 8 * look * k} {y - 5 * k} H{x + 46 * look * k} v{-9 * k}" fill="none" stroke="{legs}" stroke-width="{11 * k}" stroke-linecap="round" stroke-linejoin="round"/>')


def held(who, x, y, k, look):
    """Where the hand of a sitting child is."""
    return hand(who, x, y + round((118 if who == 'oliver' else 104) * .3 * k, 1), k, look, -38)


def label(s, x, y, n, size=24):
    w = (len(big(n)) * .6 + .7) * size
    s.rect(round(x - w / 2, 1), y, round(w, 1), round(size * 1.35, 1), CREAM, DARK, 2, r=6)
    s.text(x, round(y + size * 1.03, 1), big(n), size=size, bold=True)


def pair(s, x, y, k):
    """Oliver and Alice shake hands, one step apart. Returns how far each one is from the middle."""
    gap = round(39 * k, 1)
    s.add(kit.person('oliver', x - gap, y, k, 1, -12), kit.person('alice', x + gap, y, k, -1, 12))
    return gap


def draw(lang, t, num):
    # 1: one step apart, in the fog
    s = Sheet(700, 420)
    coast(s, 110)
    s.path('M0 300 H700 V372 H0 Z', fill='#e9dab4', stroke='#b79f6c', width=2)
    fog(s, thick=.72, hole=(350, 240, 120, 120))
    pair(s, 350, 346, 1.75)
    s.add(bread(250, 232, 1.05, -14), cheese(452, 254, 1.05))
    fog(s, top=352, bottom=430, thick=0, seed=8)
    label(s, 276, 366, OLIVER)
    label(s, 424, 366, ALICE)
    s.save('01', lang, t['hands'])

    # 2: where are they on the road?
    s = Sheet(700, 400)
    coast(s, 150)
    fog(s, thick=.3)
    at = road(s, 70, 630, 346, LOW, HIGH, text=big, size=24)
    x = at((OLIVER + ALICE) / 2)[0]
    s.poly([(x - 82, 226), (x, 344), (x + 82, 226)], fill='#fffdf7', stroke=DARK, width=2.4)
    s.line(x + 92, 62, x + 206, 30, DARK, 18)
    s.line(x + 130, 51, x + 203, 31, GOLD, 11)
    s.add(f'<circle cx="{x}" cy="136" r="124" fill="#fffdf7" stroke="{DARK}" stroke-width="5"/>')
    s.poly([(x - 72, 224), (x, 336), (x + 72, 224)], fill='#fffdf7')
    s.path(f'M{x - 108} 196 H{x + 108}', stroke='#b79f6c', width=5)
    gap = pair(s, x, 194, 1.0)
    s.line(x - gap, 196, x - gap, 206, INK, 2.4)
    s.line(x + gap, 196, x + gap, 206, INK, 2.4)
    label(s, x - 42, 208, OLIVER, 22)
    label(s, x + 42, 208, ALICE, 22)
    for n in range(LOW + 100, HIGH, 100):
        s.line(at(n)[0], 335, at(n)[0], 363, DARK, 3)
    s.dot(x, 343, NEAR, 6)
    s.save('02', lang, t['where'])

    # 3: the fog has gone
    s = Sheet(700, 330)
    coast(s, 120)
    at = road(s, 110, 590, 268, LOW, HIGH, text=big, size=24)
    s.add(sitting('oliver', 40, 300, .95, 1), mouth(40, 300 + 34, .95, 1, 118, 'oh'), bread(92, 272, .7), sitting('alice', 660, 300, .95, -1), mouth(660, 300 + 30, .95, -1, 104, 'oh'), cheese(610, 272, .7))
    s.save('03', lang, t['gone'])

    # 4: in the sand
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#ecd9ae')
    for i in range(70):
        s.dot((i * 97 + 31) % 700, (i * 59 + 17) % 250, '#d8c08a', 2)
    for i, n in enumerate((OLIVER, ALICE)):
        for j, d in enumerate(str(n)):
            s.add(f'<text x="{230 + j * 84}" y="{104 + i * 106}" font-size="92" font-weight="600" fill="#a5844a" text-anchor="middle">{d}</text>')
    s.add(kit.person('oliver', 70, 236, 1.1, 1, -20), kit.person('alice', 630, 236, 1.1, -1, -20))
    s.save('04', lang, t['sand'])

    # 5: ten pieces of a hundred
    s = Sheet(700, 400)
    x0, wide, gap = 50, 60, 15                                                     # one step would be half a point wide, so the gap is drawn wider
    s.line(x0 + 5 * wide, 84, x0 + 5 * wide, 346, NEAR, 2.6, '7 6')
    for row, (n, who, colour) in enumerate(((OLIVER, 'oliver', FAR), (ALICE, 'alice', NEAR))):
        y, past = 118 + row * 176, n - LOW
        for i in range(10):
            s.rect(x0 + i * wide, y, wide, 44, '#fffaf0', DARK, 2)
        for i in range(past // 100):
            s.rect(x0 + i * wide + 3, y + 3, wide - 6, 38, colour, opacity=.45)
            s.text(x0 + (i + .5) * wide, y + 29, '100', size=19, bold=True)
        if past % 100:
            s.rect(x0 + past // 100 * wide + 3, y + 3, wide - gap - 3, 38, GOLD, opacity=.75)
            s.text(x0 + (past // 100 + .5) * wide - gap / 2, y + 29, str(past % 100), size=19, bold=True)
        u = x0 + 5 * wide - (gap + 8 if past % 100 else 0)
        s.add(kit.person(who, u, y - 4, .78, 1))
        for v, m in ((x0, LOW), (x0 + 5 * wide, ALICE), (x0 + 10 * wide, HIGH)):
            label(s, v + {LOW: 4, ALICE: 0, HIGH: -4}[m], y + 52, m, 20)
    assert (OLIVER - LOW) // 100 == 4 and (ALICE - LOW) // 100 == 5 and (OLIVER - LOW) % 100 == 99
    s.save('05', lang, t['pieces'])

    # 6: the sandwich
    s = Sheet(700, 360)
    coast(s, 110)
    s.path('M0 206 H700 V238 H0 Z', fill='#e9dab4', stroke='#b79f6c', width=2)
    for who, x, look in (('oliver', 200, 1), ('alice', 500, -1)):
        u, v = held(who, x, 326, 1.35, look)
        s.add(sitting(who, x, 326, 1.35, look), sandwich(u + 16 * look, v - 6, .95, -8 * look))
    s.add( kit.cat(352, 330, 1.35, '#26241f'), cheese(392, 322, .6))
    s.save('06', lang, t['lunch'])

    # 7: at home
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#eadcc4')
    digits = str(HOME)
    at, box = strip(s, 538, 24, tuple(digits), 92, folded=False), 92 * .74
    s.rect(round(at(2)[0] - box / 2, 1), 184, round(3 * box, 1), 54, '#fffdf7', DARK, 2.4, r=3)
    for i in range(3):
        s.text(at(i)[0], 224, '0', size=38, bold=True)
        if i:
            s.line(round(at(i)[0] + box / 2, 1), 184, round(at(i)[0] + box / 2, 1), 238, DARK, 1.6)
    s.save('07', lang, t['home'])


both(draw, TEXT)
