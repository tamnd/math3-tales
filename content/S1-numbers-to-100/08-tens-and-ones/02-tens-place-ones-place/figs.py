"""The pictures of S1 8.2: the shed with two doors, the slates 2 and 4 in place of 4 and 2, and a roof that is too short.

WISH is the number that Benno needs, and WRITTEN is what Oliver writes. The roof has one place for each reed of WISH.
"""
import kit
from landing import CREAM, DARK, INK, WOOD, bundle, duck, guest, meadow, reed, shed
from sheet import Sheet, both

WISH, WRITTEN = (4, 2), (2, 4)                            # (bundles at the left door, loose reeds at the right door)
AT_HOME = (1, 3)


def worth(slates):
    return 10 * slates[0] + slates[1]


assert (worth(WISH), worth(WRITTEN)) == (42, 24) and WISH == WRITTEN[::-1]
assert worth(WRITTEN) + 2 * 10 - 2 == worth(WISH)         # two bundles more, and two reeds fewer
LANES = worth(WISH)


def roof_house(s, x, y, reeds, duck_at=238, rain=False):
    """The duck house of 8.1 from the front, 420 wide, with its lower left corner at (x, y). The roof slopes towards the reader.
    It has 42 places for reeds, and `reeds` of them are full, from the left. Each reed has its own round end at the eaves."""
    ridge, eaves = y - 268, y - 146
    top = lambda i: x + 34 + 352 * i / LANES              # noqa: E731
    foot = lambda i: x - 14 + 448 * i / LANES             # noqa: E731
    s.rect(x, y - 92, 420, 92, '#a98355', DARK, 2)
    for b in (30, 61):
        s.line(x, y - b, x + 420, y - b, DARK, 1.4)
    s.add(duck(x + duck_at, y - 4, 1.95, -1))
    for a in (0, 404):
        s.rect(x + a, y - 158, 16, 158, WOOD, DARK, 2)
    s.rect(x - 8, y - 166, 436, 13, WOOD, DARK, 2)
    s.rect(x + 24, ridge - 2, 372, 11, WOOD, DARK, 2)
    for a in range(0, LANES + 1, 6):                       # the bare rafters
        s.line(top(a), ridge + 6, foot(a) + (12 if a == 0 else -12 if a == LANES else 0), y - 160, DARK, 9)
        s.line(top(a), ridge + 6, foot(a) + (12 if a == 0 else -12 if a == LANES else 0), y - 160, WOOD, 5.5)
    for i in range(reeds):
        down = eaves + 7 * (i % 2)
        fill = ('#dcc177', '#ead596')[i % 2]
        s.poly([(top(i), ridge - 6), (top(i + 1), ridge - 6), (foot(i + 1), down), (foot(i), down)], fill, '#8d7434', 1.3)
        s.dot((foot(i) + foot(i + 1)) / 2, down, '#f4e6b4', 5.2)
        s.add(f'<circle cx="{(foot(i) + foot(i + 1)) / 2:.1f}" cy="{down}" r="5.2" fill="none" stroke="#8d7434" stroke-width="1.5"/>')
    assert reeds <= LANES
    if rain:
        pour(s, ridge - 14, x - 26, x + 446)
        for i in range(40):                               # the rain falls through the part without reeds
            a, b = foot(reeds) + 8 + (i * 71) % (foot(LANES) - foot(reeds) - 24), ridge + 14 + (i * 43) % 236
            s.line(a, b, a - 4, b + 13, '#5f93ad', 3)


def pour(s, top, left, right):
    """Rain on the whole sheet, but not on the house between left and right below the line top."""
    for i in range(70):
        a, b = (i * 97) % 690 + 8, (i * 61) % 300 + 8
        if b < top or not left < a < right:
            s.line(a, b, a - 5, b + 15, '#5f93ad', 2.6)


def sign(s, x, y, k):
    """The boards over the doors: a bundle at the left and one reed at the right. (x, y) and k are those of the shed."""
    for a, thing in ((106, bundle(x + 106 * k, y - 217 * k, .46 * k)), (294, reed(x + 294 * k, y - 220 * k, .56 * k))):
        s.rect(x + (a - 40) * k, y - 294 * k, 80 * k, 82 * k, CREAM, DARK, 2.5, r=6)
        s.add(thing)


def inside(s, x, y, k, slates):
    """The open shed: the doors are folded back with their slates, and one sees what stands in the two rooms. Nothing touches."""
    shed(s, x, y, k=k, open_left=True, open_right=True)
    sign(s, x, y, k)
    for hinge, way, digit in ((24, -1, slates[0]), (376, 1, slates[1])):
        point = lambda a, b, hinge=hinge, way=way: (x + k * (hinge + way * a), y - k * (b - a * .1))       # noqa: E731
        s.poly([point(0, 184), point(86, 184), point(86, 0), point(0, 0)], '#cba06b', DARK, 2.5)
        for a in (21, 43, 65):
            s.line(*point(a, 184), *point(a, 0), DARK, 1.3)
        s.poly([point(11, 166), point(75, 166), point(75, 92), point(11, 92)], '#3f4a4d', DARK, 4)
        s.text(*point(43, 105), digit, colour='#fffdf7', size=round(54 * k), bold=True)
    tens, ones = slates
    s.add(*(bundle(x + k * (16 + 158 * (i + .5) / tens), y - 4 * k, min(.84, 1.68 / tens) * k) for i in range(tens)))
    s.add(*(reed(x + k * (212 + 164 * (i + .5) / ones), y - 4 * k, 1.15 * k) for i in range(ones)))


TEXT = {
    'en': dict(doors='A reed shed with two closed doors. Over the left door is a picture of a bundle, and over the right door a picture of one reed. The two slates are empty', slates='Oliver stands beside the shed with chalk. The left slate says 2 and the right slate says 4',
               open='The doors are folded back, with the slates 2 and 4 on them. Two bundles stand in the left room and four loose reeds in the right room', short='It rains. The roof of the duck house covers the head of the duck and not its tail',
               two='Two sheds side by side with the slates 2 and 4, and 4 and 2. Under each slate lie as many bundles or reeds as it says', whole='The roof of the duck house is full, and the duck stands in the dry', table='Two sheets of paper lie side by side, one with a bundle of straws and the number 1, one with loose straws and the number 3'),
    'vi': dict(doors='Kho sậy có hai cánh cửa đóng. Trên cửa trái vẽ một bó sậy, trên cửa phải vẽ một cây sậy. Hai tấm bảng còn trống', slates='Oliver cầm phấn đứng cạnh kho sậy. Bảng bên trái ghi số 2, bảng bên phải ghi số 4',
               open='Hai cánh cửa mở ra hai bên, trên cửa vẫn thấy bảng ghi số 2 và số 4. Ngăn bên trái có hai bó sậy, ngăn bên phải có bốn cây sậy lẻ', short='Trời mưa. Mái nhà che được đầu vịt mà không che được đuôi vịt',
               two='Hai kho sậy cạnh nhau, một kho ghi 2 và 4, một kho ghi 4 và 2. Dưới mỗi bảng có đúng từng ấy bó sậy hoặc cây sậy', whole='Mái nhà vịt đã lợp kín, vịt đứng khô ráo', table='Hai tờ giấy đặt cạnh nhau, một tờ có một bó ống hút và số 1, một tờ có mấy ống hút lẻ và số 3'),
}


def chalk(s, x, y):
    s.rect(x, y, 5, 15, '#fffdf7', INK, 1, r=2)


def draw(lang, t, num):
    # 1: two doors, and nothing on the slates yet
    s = Sheet(700, 420)
    meadow(s)
    shed(s, 150, 380, k=1.1)
    sign(s, 150, 380, 1.1)
    s.add(kit.cat(74, 384, 1.25, '#26241f'), duck(648, 388, 1.0, -1))
    s.save('01', lang, t['doors'])

    # 2: what Oliver writes
    s = Sheet(700, 420)
    meadow(s)
    shed(s, 90, 380, *WRITTEN, k=1.1)
    sign(s, 90, 380, 1.1)
    s.add(kit.person('oliver', 610, 388, 1.5, -1, 35))
    chalk(s, 556, 256)
    s.save('02', lang, t['slates'])

    # 3: what Alice has brought
    s = Sheet(700, 420)
    meadow(s)
    inside(s, 104, 380, 1.03, WRITTEN)
    s.add(kit.person('alice', 652, 392, 1.4, -1, -40))
    s.save('03', lang, t['open'])

    # 4: the roof is too short
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#c3d2d8')
    s.rect(0, 330, 700, 100, '#98b87d')
    roof_house(s, 52, 392, worth(WRITTEN), rain=True)
    s.add(guest('benno', 604, 396, 1.3, -1, 40))
    s.save('04', lang, t['short'])

    # 5: the same two digits
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#bcd6a0')
    for x, slates in ((36, WRITTEN), (388, WISH)):
        shed(s, x, 216, *slates, k=.69)
        sign(s, x, 216, .69)
        tens, ones = slates
        s.add(*(bundle(x + .69 * 106 + 32 * (i - (tens - 1) / 2) - 12, 392, .41) for i in range(tens)))
        s.add(*(reed(x + .69 * 294 + 22 * (i - (ones - 1) / 2), 392, .62) for i in range(ones)))
        s.rect(x - 18, 296, .69 * 400 + 36, 112, 'none', DARK, 2.5, r=10)
        s.line(x + .69 * 200, 296, x + .69 * 200, 408, DARK, 2.5)
        for a in (106, 294):
            s.arrow(x + .69 * a, 226, x + .69 * a, 288, DARK, 4, head=14)
    s.save('05', lang, t['two'])

    # 6: the whole roof
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#c3d2d8')
    s.rect(0, 330, 700, 100, '#98b87d')
    roof_house(s, 52, 392, worth(WISH))
    pour(s, 110, 26, 498)
    s.add(guest('benno', 604, 396, 1.3, -1, -30))
    s.save('06', lang, t['whole'])

    # 7: now you
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f0dfc2')
    s.rect(0, 322, 700, 38, WOOD)
    s.line(0, 322, 700, 322, DARK, 2.5)
    colours = ['#e8836f', '#7fb0d6', '#f0cf62', '#9cc28a']
    for i, digit in enumerate(AT_HOME):
        x = 70 + 290 * i
        s.rect(x, 20, 270, 282, '#fffdf7', INK, 2)
        s.rect(x + 95, 34, 80, 66, '#fff3c4', INK, 2, r=3)
        s.text(x + 135, 84, digit, size=50, bold=True)
    for i in range(10 * AT_HOME[0]):
        s.add(f'<path d="M{150 + 11 * i} 116 V{286 - 6 * (i % 2)}" stroke="{INK}" stroke-width="10.5" stroke-linecap="round"/><path d="M{150 + 11 * i} 116 V{286 - 6 * (i % 2)}" stroke="{colours[i % 4]}" stroke-width="7.5" stroke-linecap="round"/>')
    s.rect(141, 192, 118, 15, '#b5622d', DARK, 1.5, r=5)
    for i in range(AT_HOME[1]):
        s.add(f'<path d="M{435 + 60 * i} 118 L{429 + 66 * i} 284" stroke="{INK}" stroke-width="10.5" stroke-linecap="round"/><path d="M{435 + 60 * i} 118 L{429 + 66 * i} 284" stroke="{colours[i]}" stroke-width="7.5" stroke-linecap="round"/>')
    s.save('07', lang, t['table'])


both(draw, TEXT)
