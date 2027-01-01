"""The pictures of S2 5.2: 52 take away 17. One red band is opened, and 5 bundles and 2 rods become 4 bundles and 12 rods.

START, WANTED, OPEN and LEFT are (bundles, loose rods). The asserts compare them with the words of the tale.
"""
import kit
from lane import DARK, INK, RED, RED_EDGE, WOOD, guest, hand_of, heap, heap_width, lane, rod, table
from sheet import Sheet, both

START, WANTED = (5, 2), (1, 7)                           # 52 and 17
OPEN = (START[0] - 1, START[1] + 10)                     # after the pling
LEFT = (OPEN[0] - WANTED[0], OPEN[1] - WANTED[1])
HOME, HOME_WANTED = (4, 1), (1, 5)                       # 41 and 15


def number(pair):
    return 10 * pair[0] + pair[1]


assert (number(START), number(WANTED), number(LEFT)) == (52, 17, 35)
assert START[1] < WANTED[1] and OPEN == (4, 12) and number(OPEN) == number(START)
assert 10 * (START[0] - WANTED[0]) + WANTED[1] - START[1] == 45                    # seven take away two: the wrong way gives another number
assert number(HOME) - number(HOME_WANTED) == 26 and HOME[1] < HOME_WANTED[1]


def nose(x, y, k, look):
    """Where the nose of kit.person('abel', x, y, k, look) is."""
    return x + look * 17 * k, y - 125 * k


def banded(x, y, k=1.0, look=1, arm=None):
    """Professor Abel with the red band round his nose and his glasses."""
    a, b = nose(x, y, k, look)
    return kit.person('abel', x, y, k, look, arm) + f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{5 * k:.1f}" fill="{kit.SKIN}" stroke="{INK}" stroke-width="1.6"/>' + opened(a, b + 1 * k, .42 * k, turn=90 * look)


def opened(x, y, k=1.0, colour=(RED, RED_EDGE), size=(24, 13, 9), turn=0):
    """A band that somebody has opened, with its middle at (x, y): no bow, and two loose ends at the lower side."""
    (c, edge), (rx, ry, w) = colour, size
    d = f'M{-rx * .5:.1f} {ry * 1.7:.1f} Q{-rx * .1:.1f} {ry * 1.25:.1f} {-rx * .42:.1f} {ry * .9:.1f} A{rx} {ry} 0 1 1 {rx * .42:.1f} {ry * .9:.1f} Q{rx * .2:.1f} {ry * 1.3:.1f} {rx * .62:.1f} {ry * 1.6:.1f}'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{d}" stroke="{edge}" stroke-width="{w + 4}"/><path d="{d}" stroke="{c}" stroke-width="{w}"/></g>'


def fishing_rod(x, y, far, high):
    return f'<path d="M{x} {y} L{far} {high}" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/>'


def straw(x, y, k=1.0, colour='#e9a9a0'):
    """A drinking straw with stripes, 120 k long, standing on (x, y)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><rect x="-5" y="-120" width="10" height="120" rx="2" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    return g + ''.join(f'<path d="M-5 {a} L5 {a - 9}" stroke="{colour}" stroke-width="5"/>' for a in range(-8, -112, -17)) + '</g>'


def pack(x, y, k=1.0):
    """Ten straws in a rubber band, standing on (x, y)."""
    spots = sorted([(-18 + 12 * i, -14) for i in range(4)] + [(-12 + 12 * i, -7) for i in range(3)] + [(-6 + 12 * i, 0) for i in range(2)] + [(0, 7)], key=lambda p: p[1])
    assert len(spots) == 10
    return ''.join(straw(x + a * k, y + b * k, k) for a, b in spots) + f'<rect x="{x - 26 * k:.1f}" y="{y - 58 * k:.1f}" width="{52 * k:.1f}" height="{12 * k:.1f}" rx="{6 * k:.1f}" fill="#c99a3b" stroke="{DARK}" stroke-width="2"/>'


TEXT = {
    'en': dict(start='Five red bundles and two loose rods lie on the counting table. Greta weaves at the left on her high stool, and Alice and Oliver stand behind the table',
               nose='A red band flies in a high curve from the hand of Boris over the table and the cat to the nose of Professor Abel',
               both='Two tables, one above the other. Above are five red bundles and two loose rods. Below are four red bundles and twelve loose rods',
               goes='Four bundles and twelve loose rods. One bundle and seven rods are only an outline',
               evening='Professor Abel fishes on the landing in the evening, with the red band on his nose. The cat sits beside him, and a fish under the red float looks up',
               home='Four packs of ten straws and one loose straw, and beside them an empty cup for the rubber band'),
    'vi': dict(start='Năm bó đỏ và hai que lẻ nằm trên bàn đếm. Bà Greta ngồi đan bên trái, Alice và Oliver đứng sau bàn',
               nose='Sợi dây đỏ bay vòng lên cao, từ tay bác Boris qua bàn, qua mèo Euclid, tới mũi giáo sư Abel',
               both='Hai bàn, một trên một dưới. Bàn trên có năm bó đỏ và hai que lẻ. Bàn dưới có bốn bó đỏ và mười hai que lẻ',
               goes='Bốn bó và mười hai que lẻ. Một bó và bảy que chỉ còn nét đứt',
               evening='Buổi chiều, giáo sư Abel đứng câu trên cầu tàu, sợi dây đỏ vẫn ở trên mũi. Mèo Euclid ngồi bên cạnh, dưới cái phao đỏ có con cá đang ngước lên',
               home='Bốn bó ống hút, mỗi bó mười ống, một ống hút lẻ, bên cạnh là chiếc cốc không để bỏ dây chun'),
}


def draw(lang, t, num):
    # 1: two loose rods
    s = Sheet(700, 430)
    lane(s, 150, houses=False)
    s.add(kit.person('alice', 306, 240, 1.15, 1, 10), kit.person('oliver', 470, 246, 1.15, -1, 0))
    table(s, 196, 186, .7, red=START[0], loose=START[1], trays=('red', 'plain'))
    s.add(guest('greta', 96, 410, 1.25), kit.cat(640, 408, 1.2, INK, -1))
    s.save('01', lang, t['start'])

    # 2: pling
    s = Sheet(700, 430)
    lane(s, 180, houses=False)
    s.add(guest('boris', 92, 412, 1.45, 1, 40))
    table(s, 196, 262, .4, red=OPEN[0], loose=9, trays=('red', 'plain'), legs=40)
    s.add(''.join(rod(314, 270 + 6.5 * i, .4, 90) for i in range(3)))          # nine fill the grooves, and three lie on the edge
    assert 9 + 3 == OPEN[1]
    s.add(kit.cat(470, 408, 1.1, INK, 1))
    x1, y1 = hand_of('boris', 92, 412, 1.45, 1, 40)
    x2, y2 = nose(612, 412, 1.08, -1)
    s.path(f'M{x1 + 8:.0f} {y1 - 14:.0f} C{x1 + 90:.0f} 20 {x2 - 130:.0f} 10 {x2 - 6:.0f} {y2 - 22:.0f}', stroke='#c2410c', width=4, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 10"')
    s.add(fishing_rod(545, 334, 690, 236), banded(612, 412, 1.08, -1, -30))
    for a, b in ((-24, -10), (-16, -24), (0, -30)):
        s.line(x1 + a * .5, y1 + b * .5 - 8, x1 + a, y1 + b - 12, INK, 3.5)
    s.save('02', lang, t['nose'])

    # 3: before and after, one above the other
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 206, '#f7ecd2')
    s.rect(0, 224, 700, 206, '#f7ecd2')
    k, a = .96, 30
    b = a + heap_width(0, START[0], 0, k) + 30                                      # the loose rods begin at the same place,
    for y, (ten, one) in ((186, START), (410, OPEN)):
        s.add(heap(a, y, 0, ten, 0, k), heap(b, y, 0, 0, one, k))
    assert b + heap_width(0, 0, OPEN[1], k) < 690
    s.save('03', lang, t['both'])

    # 4: seven rods and one bundle go
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#f7ecd2')
    s.add(heap(40, 196, 0, *OPEN, 1.04, gone=(0, *WANTED)))
    s.save('04', lang, t['goes'])

    # 5: the evening
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#fdeccb')
    s.dot(590, 112, '#f6b65c', 40)
    s.rect(0, 180, 700, 180, '#9dcbd8')
    for x, y in ((470, 216), (600, 236), (530, 296), (620, 322)):
        s.path(f'M{x} {y} q10 -7 20 0 t20 0', stroke='#fff', width=2.6, opacity=0)
    s.rect(0, 284, 420, 20, WOOD)
    s.line(0, 284, 420, 284, DARK, 2.5)
    for x in (40, 200, 384):
        s.rect(x - 8, 304, 16, 56, DARK)
    s.add(banded(290, 284, 1.6, 1, 12), fishing_rod(366, 112, 500, 44))
    s.line(500, 44, 500, 262, INK, 1.4)
    s.dot(500, 264, '#cf4a3c', 8)
    s.add(kit.cat(150, 284, 1.5, INK, 1))
    s.add(f'<g transform="translate(560 322) rotate(28)" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"><path d="M30 0 L58 -18 V18 Z" fill="#4f7f93"/><ellipse rx="36" ry="18" fill="#6fa3b5"/><circle cx="-18" cy="-5" r="6" fill="#fff"/><circle cx="-20" cy="-6" r="2.6" fill="{INK}"/><path d="M-34 6 q7 1 10 -2 M2 -8 q8 8 0 16" fill="none"/></g>')
    s.save('05', lang, t['evening'])

    # 6: now you
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dcb98a')
    for y in (76, 170, 264):
        s.line(0, y, 700, y, '#c9a473', 2)
    for i in range(HOME[0]):
        s.add(pack(70 + 82 * i, 226, 1.25))
    for i in range(HOME[1]):
        s.add(straw(410 + 43 * i, 234, 1.25))
    s.add(f'<path d="M520 130 L532 240 H618 L630 130 Z" fill="#5b8fce" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M629 150 C672 146 672 212 622 208" fill="none" stroke="{INK}" stroke-width="15"/><path d="M629 150 C672 146 672 212 622 208" fill="none" stroke="#5b8fce" stroke-width="9"/><ellipse cx="575" cy="130" rx="55" ry="15" fill="#27476b" stroke="{INK}" stroke-width="3"/><path d="M526 136 Q575 156 624 136 Q600 118 575 118 Q550 118 526 136 Z" fill="#3c658f"/>')
    s.save('06', lang, t['home'])


both(draw, TEXT)
