"""The pictures of S2 2.3: the cart has nine big bundles, two trays have nine things each, and one rod more fills them all.

ROWS has for each of the three rows how many things lie there before the last one comes. The asserts compare the sums with the words of the tale.
"""
import kit
from lane import DARK, GOLD, INK, RUST, TINT, TRAY, WOOD, bundle, cart, cart_place, cottage, lane, raft, rod, table
from sheet import Sheet, both

ROWS = (9, 9, 9)                                                                 # big bundles on the cart, red bundles, loose rods
PLACES = 10                                                                      # the cart has room for ten big bundles
before = 100 * ROWS[0] + 10 * ROWS[1] + ROWS[2]
assert before == 999 and before + 1 == 1000 == 100 * PLACES
carried = 1                                                                      # one rod more comes, and each row hands one thing on to the next
for row in reversed(ROWS):
    assert row + carried == 10
    carried = (row + carried) // 10
assert carried == 1                                                              # one full cart


def arrow(s, x1, x2, y):
    s.line(x1, y, x2 - 14, y, INK, 5)
    s.poly([(x2, y), (x2 - 18, y - 11), (x2 - 18, y + 11)], fill=INK)


def glow(s, x, y, w, h):
    """A golden patch behind the one thing that comes last."""
    s.rect(x - w / 2, y - h, w, h, '#f6dc8a', GOLD, 3, r=12)


def gap(x, y, k=1.0):
    """A big bundle from which one rod has slipped out: a dark slot between its neighbours, and the bands still go round."""
    slot = ''.join(f'<rect x="4.2" y="{a}" width="4.6" height="{h}" fill="{INK}"/>' for a, h in ((-113, 23), (-77, 15), (-32, 32)))
    return raft(x, y, k) + f'<g transform="translate({x} {y}) scale({k})">{slot}</g>'


def plate(s, x, y, r=100):
    s.add(f'<ellipse cx="{x}" cy="{y + 8}" rx="{r}" ry="{r * .8}" fill="#b98f5a" opacity=".5"/><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8}" fill="#ffffff" stroke="#8c9197" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="{r * .84}" ry="{r * .65}" fill="none" stroke="#c9ced3" stroke-width="2.4"/>')


def slip(s, x, y, colour=None, h=66, turn=0):
    """A strip of paper, plain or with a thick coloured line."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn})"><rect x="-6" y="{-h / 2}" width="12" height="{h}" fill="#fff7dc" stroke="{DARK}" stroke-width="2"/>' + (f'<rect x="-6" y="-9" width="12" height="18" fill="{colour}"/>' if colour else '') + '</g>')


TEXT = {
    'en': dict(stands='Hanno the donkey stands still with his ears back, and on the cart behind him lie nine big bundles, five below and four above', left='Nine big bundles lie on the cart, and on the table stand an empty blue tray, a red tray with nine red bundles and a plain tray with nine loose rods',
               collar='A willow rod sticks out of the back of the collar of Oliver, and Alice looks at it', rows='Three rows: nine rods and one more become a red bundle, nine red bundles and one more become a big bundle, nine big bundles and one more fill the cart',
               thousand='A full cart with the digit 1, and three empty trays with the digit 0 each', goes='Hanno walks with ten big bundles on the cart, and Alice and Oliver run behind it',
               stops='Hanno stands still again, one of the ten big bundles has a gap, and behind the cart a rod lies in the grass', home='Nine plain strips, nine strips with a red mark and nine with a blue mark lie on three plates, and one more plain strip comes'),
    'vi': dict(stands='Chú lừa Hanno đứng yên, tai cụp ra sau, trên chiếc xe phía sau có chín bó to, năm bó ở dưới, bốn bó ở trên', left='Trên xe có chín bó to, trên bàn có ba khay: khay xanh trống, khay đỏ có chín bó đỏ, khay trơn có chín que lẻ',
               collar='Một que liễu thò ra sau cổ áo Oliver, Alice đứng nhìn', rows='Ba hàng: chín que thêm một que thành một bó đỏ, chín bó đỏ thêm một bó thành một bó to, chín bó to thêm một bó thì đầy xe',
               thousand='Chiếc xe đầy mang chữ số 1, ba khay trống, mỗi khay mang chữ số 0', goes='Hanno kéo chiếc xe có mười bó to, Alice và Oliver chạy theo sau',
               stops='Hanno lại đứng yên, một trong mười bó to hở một khe, phía sau xe có một que nằm trong cỏ', home='Trên ba cái đĩa có chín băng giấy trắng, chín băng có nét đỏ, chín băng có nét xanh, và một băng trắng nữa đang tới'),
}


def draw(lang, t, num):
    # 1: Hanno does not go
    s = Sheet(700, 400)
    lane(s, 130)
    s.add(cart(206, 350, 1.14, ROWS[0], 1))
    s.add(kit.person('abel', 652, 372, 1.0, -1, 8))
    s.save('01', lang, t['stands'])

    # 2: what is there
    s = Sheet(700, 360)
    lane(s, 90, houses=False)
    s.add(cottage(560, 104, .8))
    s.add(cart(172, 318, .96, ROWS[0], 1, donkey=False))
    table(s, 362, 136, .47, 0, ROWS[1], ROWS[2], legs=36)
    s.save('02', lang, t['left'])

    # 3: a rod in the collar
    s = Sheet(700, 340)
    lane(s, 130)
    s.add(rod(250, 200, 1.15, -14))
    s.add(kit.person('oliver', 280, 330, 2.0, 1, -40), kit.person('alice', 470, 330, 2.0, -1, 8))
    s.add(f'<path d="M212 42 l-16 -12 M206 62 l-20 -3 M230 30 l-5 -18" stroke="{RUST}" stroke-width="5" stroke-linecap="round"/>')
    s.save('03', lang, t['collar'])

    # 4: three times nine and one more
    s = Sheet(700, 470)
    s.rect(0, 0, 700, 470, '#f4ead2')
    for y in (158, 316):
        s.line(24, y, 676, y, '#d8c79c', 3)
    for i in range(ROWS[2]):
        s.add(rod(48 + 30 * i, 138, .9))
    glow(s, 372, 146, 42, 130)
    s.add(rod(372, 138, .9))
    arrow(s, 430, 500, 86)
    s.add(bundle(590, 140, .9))
    for i in range(ROWS[1]):
        s.add(bundle(46 + 41 * i, 290, .68))
    glow(s, 432, 300, 54, 122)
    s.add(bundle(432, 290, .68))
    arrow(s, 480, 532, 246)
    s.add(raft(608, 298, .92))
    for i in range(ROWS[0]):
        s.add(raft(44 + 49 * i, 422, .32))
    glow(s, 492, 434, 62, 72)
    s.add(raft(492, 422, .32))
    arrow(s, 534, 572, 400)
    s.add(cart(632, 436, .34, PLACES, 1, donkey=False))
    s.save('04', lang, t['rows'])

    # 5: a one and three zeros
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#ecdcb4')
    s.add(cart(150, 262, .8, PLACES, 1, donkey=False))
    place = table(s, 306, 96, .54, top=False)
    size = .54 * 1.6
    for x, word, tray in ((150, '1', None), *((place.digit(name)[0], '0', name) for name in ('blue', 'red', 'plain'))):
        s.rect(x - 23 * size, 282, 46 * size, 42 * size, TINT[tray] if tray else '#fffdf7', TRAY[tray][1] if tray else WOOD, 3, r=5)
        s.text(x, 282 + 33 * size, word, size=33, bold=True)
    s.save('05', lang, t['thousand'])

    # 6: he goes
    s = Sheet(700, 380)
    lane(s, 130)
    s.add(cart(330, 340, .98, PLACES, 1, step=True))
    s.add(kit.person('alice', 44, 356, .96, 1, 20), kit.person('oliver', 118, 366, .96, 1, 30))
    s.save('06', lang, t['goes'])

    # 7: he stops
    s = Sheet(700, 380)
    lane(s, 130, houses=False)
    s.add(f'<ellipse cx="196" cy="334" rx="17" ry="11" fill="#a9a39a" stroke="{DARK}" stroke-width="2.4"/>')
    s.add(cart(330, 330, .98, PLACES, 1))
    hx, hy = cart_place(330, 330, .98, 1)
    s.poly([(hx - 26, hy - 34), (hx - 14, hy - 14), (112, 204), (168, 150)], fill='#fffdf7')
    s.add(f'<circle cx="98" cy="112" r="92" fill="#fffdf7" stroke="{DARK}" stroke-width="3"/>', gap(98, 170, 1.12))
    s.add('<ellipse cx="100" cy="352" rx="84" ry="20" fill="#b7cf96"/><path d="M40 352 q-2 -14 -8 -20 M50 354 q0 -16 4 -24 M150 352 q0 -14 6 -22 M160 354 q4 -10 10 -14" fill="none" stroke="#5f8f3a" stroke-width="4" stroke-linecap="round"/>')
    s.add(rod(70, 354, .48, 84))
    s.save('07', lang, t['stops'])

    # 8: three plates at home
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e9d3ac')
    for x, colour, n in ((120, '#1d4ed8', ROWS[0]), (350, '#c2410c', ROWS[1]), (580, None, ROWS[2])):
        plate(s, x, 214, 108)
        for i in range(n):
            slip(s, x - 66 + 16.5 * i, 214, colour, 62)
    slip(s, 566, 70, None, 66, 74)
    s.add(f'<path d="M610 66 Q646 74 644 120" fill="none" stroke="{RUST}" stroke-width="4" stroke-dasharray="1 8" stroke-linecap="round"/>')
    s.save('08', lang, t['home'])


both(draw, TEXT)
