"""The pictures of S2 2.2: the nose of Hanno goes along the white line in tens, and the six in the plain tray sleeps until the cat comes.

A number is a whole number, and trays() splits it into what lies in the blue, the red and the plain tray. The asserts compare the walk with the words of the tale.
"""
import kit
from lane import DARK, GOLD, RUST, bundle, hanno, jump, rod, table, wall, willow
from sheet import Sheet, both


def trays(n):
    return n // 100, n // 10 % 10, n % 10


WALK = [246, 256, 266, 276, 286, 296, 306]
RUN = [306, 406]
WOKEN = 405
assert all(b - a == 10 for a, b in zip(WALK, WALK[1:], strict=False)) and RUN[1] - RUN[0] == 100 and RUN[0] == WALK[-1]
assert {n % 10 for n in WALK + RUN} == {6}                                      # the six sleeps all the time
assert [trays(n) for n in (246, 296, 306, 406)] == [(2, 4, 6), (2, 9, 6), (3, 0, 6), (4, 0, 6)]
assert trays(RUN[1])[1:] == trays(RUN[0])[1:] and WOKEN == RUN[1] - 1 and trays(WOKEN) == (4, 0, 5)
HOME = [37, 47, 57, 67, 77, 87, 97, 107]
assert all(b - a == 10 for a, b in zip(HOME, HOME[1:], strict=False))

NOSE = (88, 68)                                                                  # how far the nose of hanno() is in front of his middle, and above his feet


def grass(x, y, k=1.0):
    return f'<path d="M{x - 9 * k} {y} q-3 {-14 * k} {-9 * k} {-20 * k} M{x - 3 * k} {y} q0 {-18 * k} {-4 * k} {-30 * k} M{x + 3 * k} {y} q1 {-16 * k} {6 * k} {-28 * k} M{x + 9 * k} {y} q3 {-10 * k} {10 * k} {-17 * k}" fill="none" stroke="#5f8f3a" stroke-width="{4 * k}" stroke-linecap="round"/>'


def thistle(x, y):
    return (f'<g transform="translate({x} {y})" stroke="{DARK}" stroke-width="1.6" stroke-linejoin="round"><path d="M0 0 V-46 M0 -12 L-14 -24 M0 -18 L13 -31" fill="none" stroke="#5f8f3a" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M-12 -58 L-15 -82 L-7 -72 L0 -86 L7 -72 L15 -82 L12 -58 Z" fill="#a667a8"/><ellipse cy="-52" rx="13" ry="12" fill="#6f9d49"/></g>')


def behind_the_wall(s, y, first, x, unit, nose=None, numbers=(), step=False, k=2.2, tufts=(), behind='', tree=297):
    """The lane behind the low wall with the white line at y. nose: the number at which the nose of Hanno is. behind: what is farther away than Hanno. tree: the number at which the willow stands."""
    s.rect(0, 0, s.w, y, '#dff0f4')
    s.path(f'M0 {y - 120} Q{s.w * .3} {y - 160} {s.w * .6} {y - 125} T{s.w} {y - 132} V{y} H0 Z', fill='#c6d9c0')
    at = lambda n: x + (n - first) * unit                                        # noqa: E731
    s.add(willow(at(tree), y - 44, 1.0), behind)
    if nose is not None:
        s.add(hanno(at(nose) - NOSE[0] * k, y - 46 + NOSE[1] * k, k, 1, step, grass=not step))
    for n in tufts:
        s.add(grass(at(n), y - 40, .8))
    at = wall(s, x, y, unit * 100, first, first + 100, numbers=list(numbers))
    s.rect(0, y + 62, s.w, s.h - y - 62, '#b7cf96')
    if nose is not None:
        s.line(at(nose), y - 44, at(nose), y - 18, GOLD, 4, '5 6')
        s.poly([(at(nose), y - 7), (at(nose) - 10, y - 24), (at(nose) + 10, y - 24)], fill=GOLD, stroke=DARK, width=1.5)
    return at


def boards(s, top, bottom):
    s.rect(0, 0, s.w, s.h, '#ecdcb4')
    s.rect(14, top, s.w - 28, bottom - top, '#c69a68', DARK, 3, r=8)


def card(s, x, y, word, w=74, h=96):
    s.rect(x, y, w, h, '#fffdf7', DARK, 2.5, r=7)
    s.text(x + w / 2, y + h * .72, word, size=62, bold=True)


TEXT = {
    'en': dict(nose='Hanno the donkey eats grass on top of a wall with a white line, and his nose points at the sixth tiny tick after 240', one='Two big bundles, four red bundles and six loose rods lie in the trays with the digits 2, 4 and 6, and a red bundle comes',
               hops='Five equal hops on the white line lead from 246 over 256, 266, 276 and 286 to 296, where Hanno eats grass', full='Two big bundles, nine red bundles and six loose rods lie in the trays, and one more red bundle comes',
               tied='Three big bundles and six loose rods lie in the trays, and the red tray is empty', run='One long hop leads from 306 to 406, where the nose of Hanno is now, beside a thistle', more='Four big bundles and six loose rods lie in the trays with the digits 4, 0 and 6, and the red tray is empty',
               cat='Euclid the cat sits beside the trays with four big bundles and five loose rods, and one rod has rolled away', home='The cards 3 and 7 lie side by side, and eight more cards with the digits 4 to 9, 1 and 0 lie beside them'),
    'vi': dict(nose='Chú lừa Hanno ăn cỏ trên bờ tường có đường sơn trắng, mũi chỉ vào vạch bé tí thứ sáu sau số 240', one='Trong khay có hai bó to, bốn bó đỏ, sáu que lẻ, dưới khay là các chữ số 2, 4, 6, và một bó đỏ nữa đang tới',
               hops='Năm bước nhảy bằng nhau trên đường sơn trắng đi từ 246 qua 256, 266, 276, 286 tới 296, Hanno đang gặm cỏ ở đó', full='Trong khay có hai bó to, chín bó đỏ, sáu que lẻ, và một bó đỏ nữa đang tới',
               tied='Trong khay có ba bó to và sáu que lẻ, khay đỏ trống', run='Một bước nhảy dài đi từ 306 tới 406, mũi Hanno bây giờ ở đó, ngay cạnh một cây kế', more='Trong khay có bốn bó to và sáu que lẻ, khay đỏ trống, dưới khay là các chữ số 4, 0, 6',
               cat='Mèo Euclid ngồi cạnh ba cái khay có bốn bó to và năm que lẻ, một que đã lăn ra ngoài', home='Hai tấm thẻ 3 và 7 nằm cạnh nhau, bên cạnh là tám tấm thẻ mang các chữ số từ 4 đến 9, 1 và 0'),
}


def draw(lang, t, num):
    # 1: the nose is at a number
    s = Sheet(700, 400)
    behind_the_wall(s, 300, 200, 36, 6.2, 246, range(200, 301, 10), tufts=(246, 256, 266, 276, 286, 296))
    s.save('01', lang, t['nose'])

    # 2: one red bundle comes
    s = Sheet(700, 460)
    boards(s, 86, 448)
    place = table(s, 37, 100, .9, *trays(WALK[0]), digits=True, top=False)
    gx, gy = place.edge('red')
    s.add(bundle(gx - 64, 62, .5, 76))
    s.add(f'<path d="M{gx + 6} 40 Q{gx + 40} 44 {gx + 40} 92" fill="none" stroke="{RUST}" stroke-width="4" stroke-dasharray="1 8" stroke-linecap="round"/>')
    s.save('02', lang, t['one'])

    # 3: five steps of ten
    s = Sheet(700, 350)
    at = behind_the_wall(s, 250, 240, 30, 9.6, WALK[5], WALK[:6], k=1.5, tufts=(306,))
    for a, b in zip(WALK, WALK[1:6], strict=False):
        jump(s, at(a), at(b), 240, 44, '#c2410c')
    s.save('03', lang, t['hops'])

    # 4: a tenth red bundle
    s = Sheet(700, 410)
    boards(s, 86, 396)
    place = table(s, 37, 100, .9, *trays(WALK[5]), top=False)
    s.add(bundle(gx - 64, 62, .5, 76))
    s.add(f'<path d="M{gx + 6} 40 Q{gx + 40} 44 {gx + 40} 92" fill="none" stroke="{RUST}" stroke-width="4" stroke-dasharray="1 8" stroke-linecap="round"/>')
    s.save('04', lang, t['full'])

    # 5: three hundred and six
    s = Sheet(700, 400)
    boards(s, 20, 386)
    table(s, 37, 36, .9, *trays(WALK[6]), digits=True, top=False)
    s.save('05', lang, t['tied'])

    # 6: a hundred at once
    s = Sheet(700, 430)
    a, b = (30 + (n - 300) * 5.5 for n in RUN)
    hop = f'<path d="M{a} 284 Q{(a + b) / 2} -128 {b + 2} 268" fill="none" stroke="#c2410c" stroke-width="4.4" stroke-linecap="round" stroke-dasharray="1 9"/>'
    behind_the_wall(s, 330, 300, 30, 5.5, RUN[1], RUN, step=True, behind=hop)
    s.add(thistle(b + 32, 290))
    s.save('06', lang, t['run'])

    # 7: only the blue tray has changed
    s = Sheet(700, 400)
    boards(s, 20, 386)
    table(s, 37, 36, .9, *trays(RUN[1]), digits=True, top=False)
    s.save('07', lang, t['more'])

    # 8: the six is awake
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#ecdcb4')
    s.rect(14, 24, 590, 286, '#c69a68', DARK, 3, r=8)
    table(s, 30, 38, .8, *trays(WOKEN), top=False)
    s.add(rod(560, 342, .6, 96), kit.cat(640, 270, 1.5, '#26241f', -1))
    s.add(f'<path d="M596 250 Q612 330 574 334" fill="none" stroke="{RUST}" stroke-width="4" stroke-dasharray="1 8" stroke-linecap="round"/>')
    s.save('08', lang, t['cat'])

    # 9: cards at home
    s = Sheet(700, 240)
    s.rect(0, 0, 700, 240, '#e9d3ac')
    card(s, 50, 60, '3')
    card(s, 132, 60, '7')
    for i, word in enumerate('45678910'):
        card(s, 290 + 96 * (i % 4), 16 + 108 * (i // 4), word)
    s.save('09', lang, t['home'])


both(draw, TEXT)
