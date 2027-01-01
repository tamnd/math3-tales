"""Pictures of tale S1 1.4. Eight ships blow their horns in the fog, and each horn gets a stroke of chalk."""
import kit
from landing import DARK, GOLD, INK, WOOD, foam, harbour, lighthouse, oak, tally
from sheet import Sheet, both

# the eight ships: place, size, direction, colour of the hull, colour of the funnel, mark on the funnel
SHIPS = [(86, 356, 1, 1, '#3b4a5a', '#cf4a3c', 'bar'), (222, 350, 1, 1, '#7a3b2e', '#edc03e', 'dot'), (352, 360, 1, 1, '#2f6b5e', '#ffffff', 'bar'), (486, 350, 1, 1, '#3b4a5a', '#5f9e78', 'star'),
         (618, 358, 1, 1, '#5b4a7a', '#e58a2e', 'bar'), (150, 252, .74, -1, '#2f6b5e', '#8161ab', 'dot'), (352, 246, .74, -1, '#7a3b2e', '#3f78b5', 'star'), (556, 252, .74, -1, '#3b4a5a', '#ee9dba', 'dot')]
GUESSES, EARLY, SEEN, SPOONS = (7, 9), 3, 4, 7
# three ways to draw a five, each stroke by stroke in a field of 84 x 76
GATE = ['M14 4 V72', 'M32 4 V72', 'M50 4 V72', 'M68 4 V72', 'M0 62 L84 14']
BOX = ['M12 6 V70', 'M12 6 H72', 'M72 6 V70', 'M12 70 H72', 'M12 70 L72 6']
SIGN = ['M8 6 H76', 'M42 6 V70', 'M42 36 H70', 'M18 34 V70', 'M2 70 H82']
assert len(GATE) == len(BOX) == len(SIGN) == 5
CHALK, WALL = '#fffdf7', '#5a5148'
assert len(SHIPS) == 8 and len({s[:2] for s in SHIPS}) == 8
assert len(SHIPS) not in GUESSES
assert divmod(len(SHIPS), 5) == (1, 3)                          # one five and three strokes more
assert SEEN == 4 and len(SHIPS) - SEEN == 4 and SPOONS == 5 + 2


def strokes(x, y, n, step, k=1.0):
    """A plain row of chalk strokes that all stand, like a fence."""
    return f'<g stroke="{CHALK}" stroke-width="{6 * k}" stroke-linecap="round">' + ''.join(f'<path d="M{x + step * i} {y} l{(2, -2, 1)[i % 3]} {62 * k}"/>' for i in range(n)) + '</g>'


def wall(s, x, y, w, h):
    """The old dark board of the landing, on which one can write with chalk."""
    s.rect(x, y, w, h, WALL, DARK, 5, r=4)
    for i in range(1, round(h / 62)):
        s.line(x + 4, y + h * i / round(h / 62), x + w - 4, y + h * i / round(h / 62), '#4b433b', 2)


def fog(s, strength=.9):
    s.rect(0, 0, s.w, s.h, '#e9edee', opacity=strength)
    s.add('<defs><radialGradient id="mist"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".55" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>')
    s.add('<g fill="url(#mist)">' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.5:.0f}" ry="{r * .5:.0f}"/>' for x, y, r in ((120, 90, 150), (420, 60, 170), (620, 130, 140), (260, 190, 190), (560, 250, 180), (90, 290, 150), (350, 330, 210), (660, 370, 130))) + '</g>')


def ship(x, y, k, look, hull, funnel, mark):
    """A large ship with a funnel, its water line at y, 110 k wide."""
    line = f'stroke="{INK}" stroke-width="2" stroke-linejoin="round"'
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})"><path d="M-30 -42 V-60 H20 V-42 Z" fill="#fffaf0" {line}/><path d="M-22 -51 h.1 M-10 -51 h.1 M2 -51 h.1 M12 -51 h.1" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    g += f'<path d="M-16 -60 L-13 -92 H7 L8 -60 Z" fill="{funnel}" {line}/>'
    sign = INK if funnel in ('#ffffff', '#edc03e', '#ee9dba') else '#fff'
    g += {'bar': f'<path d="M-14 -76 H7" stroke="{sign}" stroke-width="6"/>', 'dot': f'<circle cx="-3.5" cy="-76" r="5" fill="{sign}"/>', 'star': f'<path d="M-3.5 -84 L-1 -78 L5 -77.500 L0 -73.500 L2 -67.500 L-3.500 -71 L-9 -67.500 L-7 -73.500 L-12 -77.500 L-6 -78 Z" fill="{sign}"/>'}[mark]
    g += f'<path d="M36 -42 V-78" stroke="{INK}" stroke-width="2.6"/><path d="M-54 -42 H58 Q52 -4 40 8 H-42 Q-52 -8 -54 -42 Z" fill="{hull}" {line}/><path d="M-52 -33 H56" stroke="#fff" stroke-width="3" opacity=".8"/><path d="M-50 -1 H46 Q43 5 40 8 H-42 Q-47 4 -50 -1 Z" fill="#a8452e"/></g>'
    return g + foam(x, y + 3, 56 * k)


def spoon(x, y, turn=0, colour='#c98f4e', end=66):
    """A wooden spoon that turns about (x, y). end: how far the handle goes from there; the bowl goes 64 the other way."""
    return (f'<g transform="translate({x} {y}) rotate({turn})" stroke="{INK}" stroke-width="2.4"><path d="M-4 {end} L-3 -20 H3 L4 {end} Q0 {end + 4} -4 {end} Z" fill="{colour}"/><ellipse cy="-40" rx="14" ry="23" fill="{colour}"/>'
            f'<ellipse cy="-41" rx="8" ry="15" fill="none" stroke-width="1.4" opacity=".5"/></g>')


TEXT = {
    'en': dict(fog='Fog over the landing. One can see only a little of each thing', first='Oliver has drawn some strokes of chalk on the old board', fence='Many strokes of chalk side by side, like a fence',
               signs='Three rows on the board. In each row a sign of five strokes grows, stroke by stroke: a gate, a box and a sign from China', sack='An old sack hangs over a part of the fence', five='The fence, and under it the same strokes again: four that stand with one across them, and some more', clear='The fog has gone, and large ships lie on the water',
               nose='Professor Abel holds a large handkerchief in front of his nose', spoons='Spoons on a table: some stand side by side, and one lies across them'),
    'vi': dict(fog='Sương mù trên bến. Thứ gì cũng chỉ thấy lờ mờ một chút', first='Oliver đã vạch mấy vạch phấn lên tấm bảng gỗ cũ', fence='Nhiều vạch phấn đứng cạnh nhau như một hàng rào',
               signs='Ba hàng trên bảng. Ở mỗi hàng, một hình năm vạch lớn dần, mỗi lần thêm một vạch: cái cổng, ô vuông và một chữ của Trung Quốc', sack='Một chiếc bao cũ che mất một phần hàng rào', five='Hàng rào phấn, bên dưới là các vạch ấy vẽ lại: bốn vạch đứng có một vạch vắt ngang qua, rồi thêm mấy vạch nữa', clear='Sương đã tan, nhiều con tàu lớn đậu trên mặt nước',
               nose='Giáo sư Abel đưa chiếc khăn tay to lên mũi', spoons='Mấy chiếc thìa trên bàn: có thìa xếp dọc cạnh nhau, có thìa vắt ngang qua'),
}


def draw(lang, t, num):
    s = Sheet(700, 380)
    harbour(s, ends=False)
    s.add(oak(662, 138), kit.person('oliver', 250, 172, arm=10), kit.person('alice', 420, 172, look=-1, arm=40))
    fog(s, .8)
    s.add(f'<g opacity=".3">{lighthouse(32, 134)}</g><circle cx="32" cy="34" r="46" fill="#fbdc86" opacity=".35"/><circle cx="32" cy="34" r="20" fill="#fbdc86" opacity=".9"/>')
    s.add('<g transform="translate(560 172)"><path d="M-7 -49 L-6 -62 L2 -53 Z M4 -53 L11 -61 L11 -48 Z" fill="#26241f"/><circle cx="-2" cy="-43" r="3.4" fill="#e3a72c"/><circle cx="7" cy="-43" r="3.4" fill="#e3a72c"/></g>')
    s.add(f'<g opacity=".8"><path d="M432 90 C446 98 440 120 444 130" fill="none" stroke="#2f2320" stroke-width="8" stroke-linecap="round"/><circle cx="442" cy="114" r="4.500" fill="{kit.RED}"/></g>')
    s.save('01', lang, t['fog'])

    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#e9edee')
    fog(s, 0)
    s.rect(0, 330, 700, 50, WOOD)
    s.line(0, 330, 700, 330, DARK, 3)
    wall(s, 30, 40, 480, 290)
    s.add(strokes(104, 104, EARLY, 74, 1.7), f'<path d="M288 148 l-18 -8" stroke="{CHALK}" stroke-width="10" stroke-linecap="round"/>', kit.person('oliver', 358, 346, 2, -1, arm=38))
    s.save('02', lang, t['first'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#e9edee')
    wall(s, 20, 20, 660, 260)
    s.add(strokes(155, 76, len(SHIPS), 56, 2.0))
    s.save('03', lang, t['fence'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#e9edee')
    wall(s, 20, 20, 660, 260)
    s.add(strokes(155, 76, len(SHIPS), 56, 2.0))
    x0 = 155 + 56 * SEEN - 30
    s.path(f'M{x0} 44 Q{x0 + 130} 62 {x0 + 256} 44 Q{x0 + 244} 130 {x0 + 262} 236 Q{x0 + 190} 228 {x0 + 130} 240 Q{x0 + 60} 228 {x0 - 6} 238 Q{x0 + 8} 140 {x0} 44 Z', fill='#c9a77a', stroke=DARK, width=3)
    for i in range(1, 6):
        s.path(f'M{x0 + 14 + 42 * i} 60 Q{x0 + 20 + 42 * i} 140 {x0 + 8 + 42 * i} 222', stroke='#b18f60', width=2, opacity=0)
    s.rect(x0 + 150, 150, 46, 40, '#a8452e', DARK, 2, r=3)
    s.path(f'M{x0 + 150} 158 h-7 M{x0 + 150} 172 h-7 M{x0 + 196} 160 h7 M{x0 + 196} 176 h7', stroke=CHALK, width=2.4, opacity=0)
    for x in (x0 + 4, x0 + 252):
        s.dot(x, 46, GOLD, 6)
    s.save('04', lang, t['sack'])

    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#e9edee')
    wall(s, 20, 20, 660, 360)
    s.add(f'<g opacity=".5">{strokes(155, 52, len(SHIPS), 56, 1.25)}</g>', tally(148, 186, len(SHIPS), 3.1))
    s.save('05', lang, t['five'])

    s = Sheet(700, 410)
    harbour(s)
    wall(s, 290, 76, 130, 72)
    s.rect(300, 148, 8, 24, DARK)
    s.rect(402, 148, 8, 24, DARK)
    s.add(tally(308, 92, len(SHIPS), .8), kit.person('oliver', 250, 172, arm=20), kit.person('alice', 462, 172, arm=30), kit.cat(520, 172, .8, '#26241f'))
    for data in sorted(SHIPS, key=lambda d: d[1]):
        s.add(ship(*data))
    s.save('06', lang, t['clear'])

    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#dff0f4')
    s.rect(0, 200, 700, 180, '#9dcbd8')
    s.rect(0, 330, 700, 20, WOOD, DARK, 2)
    for x in (80, 330, 590):
        s.rect(x, 350, 16, 30, DARK)
    s.add(kit.person('oliver', 90, 330, 1.7, arm=62), f'<path d="M134 137 l4 -14" stroke="{CHALK}" stroke-width="8" stroke-linecap="round"/>', kit.person('alice', 205, 330, 1.7, arm=-60))
    s.add(kit.person('abel', 500, 330, 1.9, -1, arm=46))
    s.add(f'<path d="M436 80 Q470 66 492 82 Q506 100 496 124 Q500 148 484 160 Q462 150 446 164 Q432 140 436 118 Q424 98 436 80 Z" fill="#fff" stroke="{INK}" stroke-width="2.6"/><path d="M450 92 q8 24 2 50 M472 92 q-4 26 4 46" fill="none" stroke="#cfd8dc" stroke-width="3"/><circle cx="446" cy="146" r="9" fill="{kit.SKIN}"/>')
    for r in (26, 44, 62):
        s.path(f'M{424 - r} {112 - r * .6:.0f} Q{412 - r * 1.25:.0f} 116 {424 - r} {120 + r * .6:.0f}', stroke='#d9730d', width=5, opacity=0, extra='stroke-linecap="round"')
    s.save('07', lang, t['nose'])

    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#faf3e3')
    s.add('<ellipse cx="350" cy="182" rx="345" ry="150" fill="#dcb888"/><ellipse cx="350" cy="174" rx="345" ry="148" fill="#ead0a5"/>')
    for i in range(SPOONS - 1):
        s.add(spoon(190 + 44 * i if i < 4 else 470 + 62 * (i - 4), 172))
    s.add(f'<g transform="translate(326 190) scale(1.5)">{spoon(0, 0, 68, "#dcb071", 110)}</g>')
    s.save('08', lang, t['spoons'])

    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#e9edee')
    wall(s, 20, 20, 660, 360)
    for row, sign in enumerate((GATE, BOX, SIGN)):
        for n in range(1, 6):
            s.path(' '.join(sign[:n]), stroke=CHALK, width=6, opacity=0, extra=f'stroke-linecap="round" transform="translate({72 + 118 * (n - 1)} {52 + 110 * row})"')
    s.save('09', lang, t['signs'])


both(draw, TEXT)
