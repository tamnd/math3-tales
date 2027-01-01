"""The pictures of S1 6.3: two sides pull on one rope, and then they shake hands, one from the left with one from the right.

Nobody goes away in this tale, so no picture has an empty seat, a crossed-out thing or an arrow. The two sides differ by their hats: pointed and red on the left, flat and blue on the right.
"""
from math import cos, radians, sin

import kit
from landing import CREAM, DARK, INK, WOOD, guest, meadow, rope
from sheet import Sheet, both

LEFT, RIGHT = 6, 4
PAIRS = min(LEFT, RIGHT)
MORE = LEFT - PAIRS
assert (PAIRS, MORE, LEFT + RIGHT) == (4, 2, 10)
RED, BLUE = '#cf4a3c', '#3f78b5'

COATS = [('#7a8f5a', '#4a3326'), ('#c98f4e', '#2f2320'), ('#8a7a9c', '#8a5a2b'), ('#5b8f8a', '#c9742e'), ('#b0785a', '#2b2622'), ('#6f7f8f', '#a8492e')]
COATS_RIGHT = [('#d0a85c', '#2f2320'), ('#8d7434', '#c9742e'), ('#7f6a8f', '#4a3326'), ('#5f8f5b', '#8a5a2b')]
TALL = 124

TEXT = {
    'en': dict(start='Two sides hold one rope: pointed red hats on the left and flat blue hats on the right. Farlo stands behind the middle of the rope', fall='The rope has run to the left. The red hats tumble backwards, and the blue hats are dragged along',
               pairs='Red hats and blue hats stand hand in hand in pairs, and at the end stand red hats whose hands are empty', rows='A row of red hats above a row of blue hats, and hands between them',
               even='The rope again, with as many red hats as blue hats, and two red hats who watch from a bench', bird='A sparrow sleeps on the yellow ribbon in the middle of the rope, and both sides still hold on', table='Spoons lie in a row, and forks lie below them, one fork for each spoon as far as they go'),
    'vi': dict(start='Hai đội cầm chung một sợi dây: đội mũ nhọn đỏ bên trái, đội mũ dẹt xanh bên phải. Chú Farlo đứng sau chỗ giữa dây', fall='Sợi dây chạy tuột về bên trái. Đội mũ đỏ ngã ngửa, đội mũ xanh bị lôi theo',
               pairs='Mũ đỏ và mũ xanh nắm tay nhau từng đôi, cuối hàng là những bạn mũ đỏ tay không', rows='Hàng mũ đỏ ở trên, hàng mũ xanh ở dưới, tay nối tay ở giữa',
               even='Lại kéo co, mũ đỏ đông bằng mũ xanh, hai bạn mũ đỏ ngồi ghế xem', bird='Một con chim sẻ ngủ trên dải ruy băng vàng giữa sợi dây, hai đội vẫn cầm dây', table='Thìa xếp thành hàng, nĩa xếp hàng bên dưới, mỗi chiếc nĩa dưới một chiếc thìa'),
}


def red_hat():
    """A pointed hat; the origin is the middle of the head, whose radius is 15.5."""
    return f'<path d="M-17 -5 L1 -40 L17 -5 Z" fill="{RED}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M-12 -14 H12" stroke="#fff" stroke-width="3.5"/><circle cx="1" cy="-41" r="4.5" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'


def blue_hat():
    return f'<path d="M-15 -6 V-19 Q0 -25 15 -19 V-6 Z" fill="{BLUE}" stroke="{INK}" stroke-width="1.8"/><path d="M-25 -6 H25" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M-25 -6 H25" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>'


def player(side, i, x, y, k=.9, look=None, lean=0, arm=0):
    """Player i of a side. lean turns the whole body round the feet."""
    coat, hair = (COATS if side == 'left' else COATS_RIGHT)[i]
    look = look or (1 if side == 'left' else -1)
    body = kit.person(('clara', dict(h=TALL, coat=coat, hair=hair)), 0, 0, 1, 1, arm)
    hat = red_hat() if side == 'left' else blue_hat()
    return f'<g transform="translate({x} {y}) rotate({lean}) scale({k * look} {k})">{body}<g transform="translate(0 {17 - TALL})">{hat}</g></g>'


def own_hand(i, x, y, k):
    """Red hat i shakes hands with himself: the second arm comes to the hand of the first one."""
    shoulder, angle = 36 - TALL, radians(-24)
    hx, hy = 7 + 42 * cos(angle), shoulder + 6 - 42 * sin(angle)
    shake = ''.join(f'<path d="M{hx + dx:.1f} {hy - 10:.1f} q3 -5 0 -10" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>' for dx in (-7, 2, 11))
    return player('left', i, x, y, k, arm=-24) + (f'<g transform="translate({x} {y}) scale({k})"><path d="M-9 {shoulder + 8} L10 {shoulder + 38} L{hx - 2:.1f} {hy + 3:.1f}" fill="none" stroke="#fff" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
                                                 f'<path d="M-9 {shoulder + 8} L10 {shoulder + 38} L{hx - 2:.1f} {hy + 3:.1f}" fill="none" stroke="{COATS[i][0]}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{hx:.1f}" cy="{hy + 1:.1f}" r="6.4" fill="{kit.SKIN}"/>{shake}</g>')


def sitter(i, x, y, k):
    """Red hat i sits on a bench whose seat is at y, looks at us and claps."""
    coat, hair = COATS[i]
    legs = ''.join(f'<path d="M{dx} 4 V30 h{4 if dx > 0 else -4}" fill="none" stroke="#3b3a36" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for dx in (-8, 8))
    arms = ''.join(f'<path d="M{side * 13} -44 L{side * 20} -26 L{side * 4} -30" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>' for side in (-1, 1) for colour, w in (('#fff', 10), (coat, 7)))
    return (f'<g transform="translate({x} {y}) scale({k})">{legs}<path d="M-12 -50 H12 L17 2 H-17 Z" fill="{coat}" stroke="{coat}" stroke-width="6" stroke-linejoin="round"/>{arms}<circle cx="-4" cy="-31" r="4.6" fill="{kit.SKIN}"/><circle cx="4" cy="-31" r="4.6" fill="{kit.SKIN}"/>'
            + face(0, -69, red_hat(), hair, 1) + '</g>')


def ribbon(s, x, y, k=1):
    s.add(f'<g transform="translate({x} {y}) scale({k}) translate({-x} {-y})">' + f'<path d="M{x - 7} {y - 9} h14 v18 h-14 Z" fill="#edc03e" stroke="{INK}" stroke-width="1.8"/><path d="M{x - 5} {y + 9} l-5 24 l10 -7 l8 8 l-4 -25 Z" fill="#edc03e" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/></g>')


def field(height=400):
    s = Sheet(700, height)
    meadow(s, 110)
    return s


def watchers(s, x=350, y=212, arm=None):
    s.add(guest('farlo', x, y, .9, -1, arm), kit.person('oliver', x + 78, y, .84, -1), kit.person('alice', x + 122, y, .84, -1), kit.cat(x - 70, y, .8, '#26241f'))


def draw(lang, t, num):
    ground, k = 356, .9
    hands = ground - (TALL - 42) * k
    left_x, right_x = [44 + 49 * i for i in range(LEFT)], [420 + 60 * i for i in range(RIGHT)]

    # 1: both sides have taken hold
    s = field()
    watchers(s, 350, 212, 70)
    for i, x in enumerate(left_x):
        s.add(player('left', i, x, ground, k, lean=-7))
    for i, x in enumerate(right_x):
        s.add(player('right', i, x, ground, k, lean=7))
    rope(s, f'M8 {hands + 6} L350 {hands} L692 {hands + 6}', .9)
    ribbon(s, 350, hands)
    s.line(350, ground - 14, 350, ground + 24, '#fff', 5)
    s.save('01', lang, t['start'])

    # 2: the rope runs away
    s = field()
    watchers(s, 420, 212, 40)
    for i, x in enumerate(left_x):
        s.add(player('left', i, x + 70, ground + (6 if i % 2 else -6), k, lean=(-44, -36, -48, -38, -46, -34)[i], arm=24))
    for i in range(RIGHT):
        s.add(player('right', i, 410 + 72 * i, ground, k, lean=-24, arm=8))
    rope(s, f'M4 {hands + 34} Q120 {hands + 4} 240 {hands + 14} T640 {hands + 12}', .9)
    ribbon(s, 262, hands + 18)
    s.line(350, ground - 14, 350, ground + 24, '#fff', 5)
    for x in (452, 524, 596, 668):
        s.path(f'M{x - 20} {ground + 8} h36 M{x - 4} {ground + 16} h30', stroke='#7f9d63', width=3, opacity=0, extra='stroke-linecap="round"')
    s.save('02', lang, t['fall'])

    # 3: hand in hand
    s = Sheet(700, 290)
    meadow(s, 76)
    g, q = 236, .84
    reach = (7 + 42 * cos(radians(50))) * q                                             # the hands of a pair meet
    for i in range(PAIRS):
        x = 36 + 116 * i
        s.add(player('left', i, x, g, q, arm=-50), player('right', i, x + 2 * reach, g, q, arm=-50))
    assert MORE == 2
    s.add(own_hand(PAIRS, 510, g, q), player('left', PAIRS + 1, 612, g, q, arm=4))
    s.save('03', lang, t['pairs'])

    # 4: two rows, one above the other
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, CREAM)
    top, low = 86, 272
    s.text(52, top + 22, str(LEFT), size=64, bold=True)
    s.text(52, low + 18, str(RIGHT), size=64, bold=True)
    spots = [144 + 98 * i for i in range(LEFT)]
    for i, x in enumerate(spots):
        coat = COATS[i][0]
        paired = i < RIGHT
        s.line(x, top + 20, x, top + (86 if paired else 62), coat, 11)
        if paired:
            s.line(x, low - 46, x, low - 92, COATS_RIGHT[i][0], 11)
            s.dot(x - 4, top + 92, kit.SKIN, 9)
            s.dot(x + 4, low - 92, kit.SKIN, 9)
            s.add(face(x, low, blue_hat(), COATS_RIGHT[i][1]))
        else:
            s.dot(x, top + 70, kit.SKIN, 9)
        s.add(face(x, top, red_hat(), COATS[i][1]))
    s.save('04', lang, t['rows'])

    # 5: as many on the left as on the right
    s = field()
    s.add(guest('farlo', 350, 212, .9, -1, 70), kit.person('oliver', 428, 212, .84, -1), kit.person('alice', 472, 212, .84, -1))
    for x in (104, 228):
        s.rect(x - 5, 188, 10, 30, WOOD, DARK, 2)
    s.rect(88, 178, 156, 12, WOOD, DARK, 2, r=3)
    for j in range(MORE):
        s.add(sitter(PAIRS + j, 134 + 64 * j, 180, .9))
    even = [100 + 60 * i for i in range(PAIRS)]
    for i, x in enumerate(even):
        s.add(player('left', i, x, ground, k, lean=-9), player('right', PAIRS - 1 - i, 700 - x, ground, k, lean=9))
    rope(s, f'M40 {hands + 6} L350 {hands} L660 {hands + 6}', .9)
    ribbon(s, 350, hands)
    s.line(350, ground - 14, 350, ground + 24, '#fff', 5)
    s.save('05', lang, t['even'])

    # 6: the sparrow
    s = Sheet(700, 410)
    meadow(s, 130, sea=False)
    s.line(350, 350, 350, 410, '#fff', 11)
    for side, x, look, who in (('left', -46, 1, (PAIRS - 2, PAIRS - 1)), ('right', 746, -1, (1, 0))):  # the same people as in picture 5 stand at the middle
        for j, i in enumerate(who):
            s.add(player(side, i, x + 104 * j * look, 382, 2.1, lean=-6 * look))
    rope(s, 'M0 212 L700 212', 2)
    ribbon(s, 350, 212, 2)
    s.add('<g transform="translate(350 200)"><path d="M-44 -18 L-72 -32 L-66 -14 L-40 -6 Z" fill="#6b4a2f" stroke="#3b3a36" stroke-width="2" stroke-linejoin="round"/><path d="M-46 -14 Q-40 -52 0 -54 Q40 -50 40 -18 Q32 2 -6 2 Q-38 2 -46 -14 Z" fill="#c9a06c" stroke="#3b3a36" stroke-width="2.4"/>'
          '<path d="M-38 -22 Q-20 -44 12 -28 Q-2 -6 -38 -22 Z" fill="#8a6238" stroke="#3b3a36" stroke-width="1.8"/><circle cx="26" cy="-50" r="21" fill="#a9784a" stroke="#3b3a36" stroke-width="2.4"/><path d="M14 -42 Q28 -30 44 -44 Q40 -28 26 -29 Q16 -30 14 -42 Z" fill="#f3e6c4"/><path d="M46 -52 L60 -44 L45 -41 Z" fill="#edc03e" stroke="#3b3a36" stroke-width="1.8"/><path d="M26 -54 q6 5 12 0" fill="none" stroke="#3b3a36" stroke-width="2.4" stroke-linecap="round"/><path d="M-6 2 v9 M10 1 v10" stroke="#3b3a36" stroke-width="3.4"/></g>')
    s.save('06', lang, t['bird'])

    # 7: now you
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#fbf3e2')
    s.rect(24, 24, 652, 352, '#ecd2a8', '#dcb98a', 4, r=26)
    for i in range(LEFT):
        x = 110 + 96 * i
        s.add(f'<g transform="translate({x} 108)" stroke="{INK}" stroke-width="2"><path d="M-5 0 L-6 78 Q0 86 6 78 L5 0 Z" fill="#c3d0d6"/><ellipse cy="-24" rx="19" ry="30" fill="#dfe7ea"/><ellipse cy="-24" rx="12" ry="22" fill="#c3d0d6" stroke="none"/></g>')
        if i < RIGHT:
            s.add(f'<g transform="translate({x} 270)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-5 0 L-6 78 Q0 86 6 78 L5 0 Z" fill="#c3d0d6"/><path d="M-17 -50 V-16 Q-16 2 0 2 Q16 2 17 -16 V-50 H11 V-20 H3 V-50 H-3 V-20 H-11 V-50 Z" fill="#dfe7ea"/></g>')
    s.save('07', lang, t['table'])


def face(x, y, hat, hair, k=1.5):
    return f'<g transform="translate({x} {y}) scale({k})"><circle r="17" fill="{hair}"/><circle cy="2" r="15.5" fill="{kit.SKIN}" stroke="{INK}" stroke-width="1.2"/><circle cx="-5" cy="1" r="1.8" fill="{INK}"/><circle cx="5" cy="1" r="1.8" fill="{INK}"/><path d="M-4 8 q4 3.5 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>{hat}</g>'


both(draw, TEXT)
