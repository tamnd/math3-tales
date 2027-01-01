"""The pictures of S1 5.4: lanterns on the jetty and the same lanterns upside down in the calm water.

The places of the lanterns are data, and each one below is the mirror of the one above it. When the water has wrinkles there is none below.
"""
import runpy
from pathlib import Path

import kit
from landing import DARK, INK, WOOD, guest
from sheet import Sheet, both

A = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'adding.py'))
lantern, slate = A['lantern'], A['slate']

FOUR = [130, 270, 430, 570]
FIVE = [110, 230, 350, 470, 590]
for row, lights in ((FOUR, 8), (FIVE, 10)):
    assert len(row) + len(row) == lights                                # one above, one below
assert len(FOUR) + 0 == 4 and len(FIVE) + 0 == 5                        # none below

BOARDS, FOOT, WATER, K = 150, 236, 270, .8                              # the jetty, the lower end of a lantern, the surface of the water, the size


def evening(s, calm=True, boards=True):
    s.rect(0, 0, s.w, s.h, '#3b4a6b')
    s.rect(0, 150, s.w, 120, '#56608a')
    for x, y in ((60, 34), (190, 62), (390, 30), (520, 70), (650, 40)):
        s.dot(x, y, '#fff3c4', 2.6)
    s.path(f'M0 {WATER} V226 Q140 196 300 232 T560 226 T700 236 V{WATER} Z', fill='#34465a')
    s.rect(0, WATER, s.w, s.h - WATER, '#2b4a63')
    if calm:
        for x, y, w in ((40, 300, 50), (330, 292, 70), (620, 316, 54), (180, 412, 80), (480, 420, 70)):
            s.line(x, y, x + w, y, '#6f93a8', 1.6)
    else:
        for i, y in enumerate(range(286, s.h - 6, 17)):
            x0 = -30 + 23 * (i % 3)
            s.path(f'M{x0} {y} ' + 'q12 -11 24 0 t24 0 ' * 16, stroke='#86abbd', width=3, opacity=0, extra='stroke-linecap="round" stroke-opacity=".8"')
    if boards:
        s.rect(0, BOARDS, s.w, 13, WOOD, DARK, 1.8)
        for x in (24, 676):
            s.rect(x - 7, BOARDS - 12, 14, 190, DARK, r=2)


def hang(s, row, below=True, above=True):
    """The lanterns of one row, and their mirror pictures in calm water."""
    for x in row:
        if above:
            s.line(x, BOARDS + 12, x, FOOT - 80 * K + 2, INK, 2.2)
            s.add(lantern(x, FOOT, K, lit=True))
        if below:
            s.add(lantern(x, 2 * WATER - FOOT, K, lit=True, upside=True, opacity=.72))


def hand(x, y, k, up, sleeve, length=0):
    """A hand with its fingertips on the line y. up: how many fingers are stretched, from the forefinger on, and five has the thumb too. length below 0 turns it over."""
    assert 1 <= up <= 5
    flip = -1 if length < 0 else 1
    fingers = (-22, -7, 8, 22)
    g = ''.join(f'<path d="M{a} 62 L{a * 1.25:.1f} {9 if i < up else 54}" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>' for i, a in enumerate(fingers))
    thumb = f'<path d="M-24 84 L{"-58 9" if up == 5 else "-10 72"}"'
    shown = g + (thumb + f' stroke="{INK}" stroke-width="17" stroke-linecap="round" fill="none"/>' if up == 5 else '')
    shown += f'<path d="M-32 60 Q-34 100 -18 116 H18 Q34 100 31 60 Z" fill="{kit.SKIN}" stroke="{INK}" stroke-width="2"/>'
    shown += ''.join(f'<path d="M{a} 62 L{a * 1.25:.1f} {9 if i < up else 54}" stroke="{kit.SKIN}" stroke-width="12.5" stroke-linecap="round"/>' for i, a in enumerate(fingers))
    shown += thumb + f' stroke="{kit.SKIN}" stroke-width="{13 if up == 5 else 12}" stroke-linecap="round" fill="none"/>'
    shown += f'<path d="M-22 112 H22 L26 160 H-26 Z" fill="{sleeve}" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({k} {k * flip})">{shown}</g>'


TEXT = {
    'en': dict(calm='Four lanterns hang from the jetty, and four more hang upside down in the calm water', net='Oliver holds a long net under one of the lanterns in the water, and Ebba watches', wind='The water is full of wrinkles, there is no lantern in it, and Alice holds a slate with 4 + 0 =',
               five='Five lanterns hang from the jetty, and the picture ends at the surface of the water', hands='Five lanterns above and five below, and beside them two hands whose fingertips touch',
               paw='The cat puts a paw into the water, and only the five lanterns above are left', mirror='A hand with three fingers up in front of a mirror, and the same hand in the mirror'),
    'vi': dict(calm='Bốn chiếc đèn treo dưới cầu tàu, bốn chiếc nữa treo ngược trong làn nước phẳng lặng', net='Oliver đưa vợt dài xuống dưới một chiếc đèn trong nước, bác Ebba đứng nhìn', wind='Mặt nước đầy nếp nhăn, không còn chiếc đèn nào, Alice cầm tấm bảng ghi 4 + 0 =',
               five='Năm chiếc đèn treo dưới cầu tàu, bức tranh dừng ở mặt nước', hands='Năm chiếc đèn ở trên, năm chiếc ở dưới, bên cạnh là hai bàn tay chạm đầu ngón vào nhau',
               paw='Chú mèo thò chân xuống nước, chỉ còn năm chiếc đèn ở trên', mirror='Một bàn tay giơ ba ngón trước gương, trong gương cũng có bàn tay ấy'),
}


def draw(lang, t, num):
    # 1: calm water
    s = Sheet(700, 430)
    evening(s)
    hang(s, FOUR)
    s.add(guest('ebba', 350, BOARDS, .82, 1, -30), kit.person('oliver', 196, BOARDS, .82, 1), kit.person('alice', 500, BOARDS, .82, -1), kit.cat(614, BOARDS, .8, '#15171c', -1))
    s.save('01', lang, t['calm'])

    # 2: the net
    s = Sheet(700, 430)
    evening(s)
    hang(s, FOUR)
    s.add(guest('ebba', 200, BOARDS, .82, 1, -20), kit.person('alice', 530, BOARDS, .82, -1), kit.cat(614, BOARDS, .8, '#15171c', -1))
    s.line(366, 112, 398, 352, '#e6c774', 5)
    s.path('M396 346 Q428 328 462 346 Q458 400 430 404 Q402 400 396 346 Z', fill='#f3e6c4', stroke='#f3e6c4', width=2.4, opacity=.22)
    s.path('M408 346 Q414 384 424 402 M430 340 V404 M450 346 Q446 384 436 402 M400 364 Q430 374 460 362 M406 384 Q430 392 454 382', stroke='#f3e6c4', width=1.5, opacity=0)
    s.add(kit.person('oliver', 344, BOARDS, .82, 1, -18))
    s.save('02', lang, t['net'])

    # 3: wrinkles
    s = Sheet(700, 430)
    evening(s, calm=False)
    hang(s, FOUR, below=False)
    s.add(guest('ebba', 120, BOARDS, .82, 1, -20), kit.person('oliver', 300, BOARDS, .82, -1, -40), kit.person('alice', 420, BOARDS, .82, 1, 0), kit.cat(216, BOARDS, .8, '#15171c'))
    slate(s, 456, 62, 206, 68, '', 44)
    s.text(476, 112, f'{len(FOUR)} + 0 =', colour=A['CHALK'], size=44, bold=True, at='start')
    s.save('03', lang, t['wind'])

    # 4: one more
    s = Sheet(700, WATER + 8)
    evening(s, calm=False)
    hang(s, FIVE, below=False)
    s.add(guest('ebba', 534, BOARDS, .82, 1, -30), kit.person('oliver', 170, BOARDS, .82, 1), kit.person('alice', 290, BOARDS, .82, 1), kit.cat(412, BOARDS, .8, '#15171c'))
    s.save('04', lang, t['five'])

    # 5: ten lights and ten fingers
    s = Sheet(700, 430)
    evening(s)
    small = [82 + 80 * i for i in range(len(FIVE))]
    hang(s, small)
    s.rect(462, 0, 238, 430, '#fbf3e2')
    s.line(462, 0, 462, 430, DARK, 3)
    s.add(hand(584, 215, 1.28, 5, '#d9a41c', 1), hand(584, 215, 1.28, 5, '#d9a41c', -1))
    s.save('05', lang, t['hands'])

    # 6: the paw
    s = Sheet(700, 430)
    evening(s)
    hang(s, FIVE, below=False)
    for rx in (40, 120, 210, 310, 420, 540):
        s.add(f'<ellipse cx="560" cy="332" rx="{rx}" ry="{rx * .2:.0f}" fill="none" stroke="#86abbd" stroke-width="3" clip-path="url(#w)"/>')
    s.add(f'<defs><clipPath id="w"><rect x="0" y="{WATER + 3}" width="700" height="{430 - WATER}"/></clipPath></defs>')
    s.path('M588 352 Q592 326 628 322 H700 V430 H588 Z', fill='#77808a', stroke=INK, width=2.4)
    s.add(kit.cat(648, 326, 1.05, '#15171c', -1))
    s.add('<path d="M640 312 Q606 312 574 334" fill="none" stroke="#15171c" stroke-width="10" stroke-linecap="round"/>')
    s.save('06', lang, t['paw'])

    # 7: now you
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#e7efe2')
    s.rect(210, 26, 280, 250, WOOD, DARK, 2.4, r=12)
    s.rect(226, 42, 248, 218, '#d6e8ee', DARK, 1.6, r=5)
    s.path('M246 210 L330 58 M262 226 L286 184', stroke='#fff', width=6, opacity=0)
    s.add(hand(350, 86, 1.05, 3, '#2f6f8f'))
    s.rect(210, 260, 280, 16, WOOD, DARK, 2)
    s.rect(0, 276.5, 700, 144, '#e7efe2')
    s.add(hand(350, 292, 1.3, 3, '#2f6f8f'))
    s.save('07', lang, t['mirror'])


both(draw, TEXT)
