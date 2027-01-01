"""The pictures of S1 11.2: one rope, measured with the shoes of Oliver, with holes between them, and with the shoes of the professor.

Everything is counted in small parts: a shoe of the professor is 3 parts long and a shoe of Oliver 2. The asserts compare the three ropes with the place of the ferry.
"""
import kit
from landing import CREAM, DARK, INK, RUST, WOOD, duck, ferry_side, foam, guest, harbour, rope, waves
from sheet import Sheet, both

ABEL, OLIVER, HOLE = 3, 2, 3                                                       # the length of each shoe and of each hole, in parts
NEED = 6 * ABEL                                                                    # from the post to the hook of the ferry when it lies at the ladder
SHORT, LONG = 6 * OLIVER, 6 * OLIVER + 5 * HOLE

assert NEED == 9 * OLIVER == 18                                                    # six large shoes are as long as nine small ones
assert SHORT == 4 * ABEL < NEED < LONG                                             # the first rope is too short, the second one is too long

PURPLE, TEAL = '#7d6aa6', '#3f93ad'
SIZE = .72                                                                         # the ferry in the scene is 260 * SIZE wide
LADDER = 52                                                                        # so far behind the front end of the ferry stands the ladder when everything is right
assert (LONG - NEED) * 15 > LADDER + 17 + 40                                       # with the long rope there is open water between the ladder and the ferry
POST, WATER, PART = 60, 288, 15                                                    # the scene at the landing: the post, the water line, and one part of rope


def shoe(x, y, length, colour):
    """A shoe from the side that stands on y. Its heel is exactly at x and its toe exactly at x + length."""
    k = length / 100
    return (f'<g transform="translate({x:.1f} {y}) scale({k:.3f})" stroke="{INK}" stroke-width="{2.2 / k:.2f}" stroke-linejoin="round"><path d="M2 -6 V-44 Q2 -50 8 -50 H36 Q40 -36 62 -30 Q98 -24 98 -6 Z" fill="{colour}"/>'
            f'<path d="M1 0 V-8 H99 V0 Z" fill="#fffdf7"/><path d="M42 -37 l9 -8 M51 -33 l8 -8 M60 -30 l7 -7" fill="none" stroke="#fffdf7" stroke-width="5" stroke-linecap="round"/></g>')


def shoes(s, x, y, n, length, colour, hole=0):
    """n shoes in one row, each heel where the toe before it ends, or a hole later. Returns where the row ends."""
    for i in range(n):
        s.add(shoe(x + i * (length + hole), y, length, colour))
    return x + n * length + (n - 1) * hole


def boards(s, y):
    """The boards of the landing from near."""
    s.rect(0, 0, s.w, y, '#dff0f4')
    s.rect(0, y * .55, s.w, y * .45, '#9dcbd8')
    waves(s, [(90, y * .72), (330, y * .8), (560, y * .7)])
    s.rect(0, y, s.w, s.h - y, WOOD)
    s.line(0, y, s.w, y, DARK, 2.5)
    for d in range(round(y) + 34, s.h, 34):
        s.line(0, d, s.w, d, DARK, 1)


def frayed(s, x, y, side):
    """The end of an old rope, like a broom."""
    for dy in (-15, -9, -3, 4, 10, 16):
        s.path(f'M{x} {y} q{side * 10} {dy * .3:.1f} {side * 24} {dy}', stroke='#7a5a2c', width=2.6, opacity=0, extra='stroke-linecap="round"')


def mooring(s, part=None, old=False, aside=0):
    """The landing with the post, the ladder and the ferry. part: the length of the rope in parts. With a rope that reaches, the ferry hangs at its end."""
    harbour(s, sun=(606, 44))
    ladder = POST + NEED * PART + LADDER
    for x in (ladder - 17, ladder + 17):
        s.line(x, 166, x, 262, DARK, 5)
    for y in (196, 216, 236, 256):
        s.line(ladder - 17, y, ladder + 17, y, DARK, 4)
    hook = POST + max(NEED, part or 0) * PART
    s.add(ferry_side(hook + 130 * SIZE, WATER + aside, SIZE))
    y = WATER - 14
    s.rect(POST - 9, 196, 18, 132, DARK, INK, 1.5, r=4)
    s.add(f'<ellipse cx="{POST}" cy="197" rx="12" ry="5" fill="{WOOD}" stroke="{INK}"/>', foam(POST, WATER + 22, 20))
    if old:
        rope(s, f'M{POST} {y} Q{POST + 40} {y + 6} {POST + 72} {y + 34}')
        frayed(s, POST + 72, y + 34, 1)
        rope(s, f'M{hook} {y} Q{hook - 30} {y + 4} {hook - 58} {y + 32}')
        frayed(s, hook - 58, y + 32, -1)
    elif part >= NEED:
        rope(s, f'M{POST} {y} H{hook}')
    else:
        rope(s, f'M{POST} {y} H{POST + part * PART}')
        s.add(f'<circle cx="{POST + part * PART}" cy="{y}" r="7" fill="#e9cf97" stroke="#7a5a2c" stroke-width="2"/>')
    s.add(f'<circle cx="{POST}" cy="{y}" r="9" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="{hook + 4}" cy="{y + aside}" r="7" fill="{CREAM}" stroke="{INK}" stroke-width="3.5"/>')


def rolled(s, x, y):
    """The rest of the new rope in a ring."""
    for r in (40, 29, 18):
        rope(s, f'M{x - r * 1.5:.0f} {y} A{r * 1.5:.0f} {r * .62:.0f} 0 1 1 {x + r * 1.5:.0f} {y} A{r * 1.5:.0f} {r * .62:.0f} 0 1 1 {x - r * 1.5:.0f} {y} Z')


def feet(x, y, k, look, colour):
    """Shoes for kit.person in the colour that they have in the close pictures."""
    return ''.join(f'<path d="M{x + look * dx * k:.1f} {y - 7 * k:.1f} V{y - 3 * k:.1f} h{look * 7 * k:.1f}" fill="none" stroke="{colour}" stroke-width="{9 * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<path d="M{x + look * (dx - 4) * k:.1f} {y + k:.1f} h{look * 16 * k:.1f}" stroke="#fffdf7" stroke-width="{2.4 * k:.1f}" stroke-linecap="round"/>' for dx in (-6, 7))


def oliver(x, y, k, look=1, arm=None):
    """Oliver in his teal shoes."""
    return kit.person('oliver', x, y, k, look, arm) + feet(x, y, k, look, TEAL)


def professor(s, x, y, k, socks=False, line=70, drop=150):
    """The professor fishes. With socks he has given his shoes away."""
    s.add(kit.person('abel', x, y, k, 1, 18))
    if socks:
        for dx in (-6, 7):
            s.path(f'M{x + dx * k:.1f} {y - 22 * k:.1f} V{y - 3 * k:.1f} h{9 * k:.1f}', stroke='#cf4a3c', width=9 * k, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')
            for d in (21, 12):
                s.line(x + (dx - 4) * k, y - d * k, x + (dx + 4) * k, y - d * k, '#fffdf7', 3 * k)
    else:
        s.add(feet(x, y, k, 1, PURPLE))
    s.line(x + 38 * k, y - 113 * k, x + line, y - 142 * k, DARK, 3.5)
    s.line(x + line, y - 142 * k, x + line, y - 142 * k + drop, INK, 1.6)


TEXT = {
    'en': dict(old='The ferry lies at the landing beside a ladder, and its rope is torn in the middle. The professor is fishing in purple shoes', six='Six small shoes stand in a row along a rope, heel to toe', short='The new rope is tied to the post and ends before it reaches the ferry',
               holes='Six small shoes stand along a longer rope with holes between them, and a cat sits in one hole', long='With the longer rope the ferry has floated past the ladder, and there is water under the ladder', two='A large shoe and a small shoe with their heels on one line',
               fit='The ferry lies beside the ladder again, and the new rope reaches it. The professor stands in striped socks',
               rows='Six large shoes and nine small shoes stand along ropes of the same length', socks='The professor stands on the landing in striped socks, and an old green shoe hangs on his fishing line'),
    'vi': dict(old='Con đò nằm ở bến, cạnh cái thang, sợi dây buộc đò đứt ở giữa. Giáo sư đi giày tím đang câu cá', six='Sáu chiếc giày nhỏ xếp dọc sợi dây, gót chạm mũi', short='Sợi dây mới buộc vào cọc, chưa tới con đò đã hết',
               holes='Sáu chiếc giày nhỏ xếp dọc một sợi dây dài hơn, giữa các chiếc giày có chỗ hở, một chú mèo ngồi trong chỗ hở', long='Dây dài quá nên con đò trôi qua khỏi cái thang, dưới thang chỉ có nước', two='Một chiếc giày to và một chiếc giày nhỏ, hai gót giày ngang nhau',
               fit='Con đò lại nằm cạnh cái thang, sợi dây mới vừa tới nơi. Giáo sư chỉ đi tất kẻ sọc',
               rows='Sáu chiếc giày to và chín chiếc giày nhỏ xếp dọc hai sợi dây dài bằng nhau', socks='Giáo sư đi tất kẻ sọc đứng trên bến, đầu dây câu có một chiếc giày cũ màu xanh lá'),
}


def draw(lang, t, num):
    # 1: the old rope
    s = Sheet(700, 360)
    mooring(s, old=True)
    s.add(guest('carla', 300, 172, .82, 1, -30), oliver(220, 172, .82), kit.person('alice', 165, 172, .82, 1))
    professor(s, 560, 172, .82)
    s.save('01', lang, t['old'])

    # 2: six shoes of Oliver
    u = 23
    s = Sheet(700, 250)
    boards(s, 120)
    x0, y = 42, 176
    rope(s, f'M{x0} {y + 12} H{x0 + LONG * u - 120} Q{x0 + LONG * u - 30} {y + 12} {x0 + LONG * u - 30} {y + 38}', 1.3)
    rolled(s, 600, y + 34)
    end = shoes(s, x0, y, 6, OLIVER * u, TEAL)
    assert end == x0 + SHORT * u
    s.line(end, y - 52, end, y + 34, RUST, 3.5, '8 7')
    s.save('02', lang, t['six'])

    # 3: too short
    s = Sheet(700, 360)
    mooring(s, SHORT, aside=12)
    s.add(guest('carla', 220, 172, .82, 1, -30), oliver(310, 172, .82, -1, -30), kit.person('alice', 455, 172, .82, -1))
    professor(s, 560, 172, .82)
    s.save('03', lang, t['short'])

    # 4: with holes
    s = Sheet(700, 250)
    boards(s, 120)
    end = x0 + LONG * u
    rope(s, f'M{x0} {y + 12} H{end}', 1.3)
    s.add(kit.cat(x0 + (3 * OLIVER + 2 * HOLE) * u + HOLE * u / 2 - 2, y, .8, '#26241f'))
    assert shoes(s, x0, y, 6, OLIVER * u, TEAL, HOLE * u) == end
    s.line(end, y - 52, end, y + 34, RUST, 3.5, '8 7')
    s.save('04', lang, t['holes'])

    # 5: too long
    s = Sheet(700, 360)
    mooring(s, LONG)
    s.add(guest('carla', 440, 172, .82, 1, -20), oliver(310, 172, .82), kit.person('alice', 250, 172, .82, 1), duck(486, 346, .7), duck(560, 352, .7, -1), duck(634, 346, .6, -1))
    professor(s, 560, 172, .82)
    s.save('05', lang, t['long'])

    # 6: two shoes, heels on one line
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f6efe0')
    for base in (166, 292):
        s.rect(90, base, 520, 16, WOOD, DARK, 2, r=3)
    s.add(shoe(190, 166, ABEL * 90, PURPLE), shoe(190, 292, OLIVER * 90, TEAL))
    s.line(190, 20, 190, 318, RUST, 3.5, '8 7')
    s.save('06', lang, t['two'])

    # 7: it fits
    s = Sheet(700, 360)
    mooring(s, NEED)
    s.add(guest('carla', 310, 172, .82, -1, 30), oliver(220, 172, .82, 1, 60), kit.person('alice', 165, 172, .82, 1, 60), kit.cat(470, 172, .6, '#26241f'))
    s.add(shoe(243, 172, 24, PURPLE), shoe(271, 172, 24, PURPLE))
    professor(s, 560, 172, .82, socks=True)
    s.save('07', lang, t['fit'])

    # 8: the same rope, two rows
    u, x0 = 34, 44
    s = Sheet(700, 330)
    boards(s, 90)
    ends = []
    for y, n, length, colour in ((156, 6, ABEL, PURPLE), (270, 9, OLIVER, TEAL)):
        rope(s, f'M{x0} {y + 12} H{x0 + NEED * u}', 1.3)
        ends.append(shoes(s, x0, y, n, length * u, colour))
    assert ends[0] == ends[1] == x0 + NEED * u
    for x in (x0, ends[0]):
        s.line(x, 88, x, 302, RUST, 3.5, '8 7')
    s.save('08', lang, t['rows'])

    # 9: in socks
    s = Sheet(700, 360)
    harbour(s, sun=(120, 44), ends=False)
    professor(s, 240, 174, 1.05, socks=True, line=190, drop=162)
    s.add(f'<g transform="translate(430 186) rotate(64)">{shoe(0, 30, 66, "#6f9a58")}</g>')
    for dx, dy in ((-16, 84), (2, 96), (-4, 116)):
        s.add(f'<path d="M{430 + dx} {176 + dy} q-5 9 0 12 q5 -3 0 -12" fill="#fff"/>')
    s.add(shoe(150, 172, 40, PURPLE), shoe(104, 172, 40, PURPLE), oliver(530, 172, .95, -1, 20), kit.person('alice', 620, 172, .95, -1, -50), kit.cat(335, 172, .8, '#26241f'))
    s.save('09', lang, t['socks'])


both(draw, TEXT)
