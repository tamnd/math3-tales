"""The pictures of S1 3.2: six loud people on this bank, and eight small children behind the reeds on the other one.

HERE and THERE hold the teams in the order in which they call. The caller i here stands just below the caller i there, so a pair is one above the other.
"""
import kit
from landing import CREAM, DARK, INK, duck, fifi, waves
from sheet import Sheet, both

HERE = [
    ('oliver', {}),
    ('dealer', dict(h=138, coat='#56684a', hair='#3b2f28')),                       # the grown-ups are the same as in 3.1, and there is one more
    ('boris', dict(h=150, coat='#8f3f3a', hair='#3b2f28')),
    ('nell', dict(h=132, coat='#8f4a63', hair='#d2a24a')),
    ('edmund', dict(h=134, coat='#7d6a52', hair='#2f2320')),
    ('clara', dict(h=126, coat='#54608f', hair='#5b3c22')),
]
THERE = [
    ('alice', dict(h=92)),
    ('oliver', dict(h=78, coat='#b5563c', hair='#26211f')),
    ('alice', dict(h=80, coat='#4f8f8a', hair='#8a5a2b')),
    ('alice', dict(h=70, coat='#8161ab', hair='#d9b25a')),
    ('oliver', dict(h=86, coat='#5f8f5b', hair='#d9b25a')),
    ('alice', dict(h=84, coat='#cf6f8a', hair='#26211f')),
    ('oliver', dict(h=70, coat='#3f78b5', hair='#a8492e')),
    ('alice', dict(h=76, coat='#c98f4e', hair='#3b2f28')),
]
STEP, LEFT, BANK, SHORE = 71, 46, 166, 392                                         # STEP is the same on both banks: that makes the pairs
RED, GREEN = '#cf4a3c', '#3f8f5b'

assert (len(HERE), len(THERE)) == (6, 8)
PAIRS = list(zip(HERE, THERE, strict=False))
assert len(PAIRS) == 6 and len(THERE) - len(PAIRS) == 2                            # six pairs, and two children have nobody


def paddle(x, y, k, colour, length=62, down=26):
    """A paddle that somebody holds up; (x, y) is the place of the hand, and the shaft goes on for down below it."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-linejoin="round"><path d="M0 {down} V{-length}" stroke-width="6" stroke-linecap="round"/><path d="M0 {down} V{-length}" stroke="#dcbb8c" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M-9 {-length} Q-11 {-length - 30} 0 {-length - 34} Q11 {-length - 30} 9 {-length} Q0 {-length + 9} -9 {-length} Z" fill="{colour}" stroke-width="2"/><path d="M-6 {-length - 14} H6" stroke="#fff" stroke-width="3"/></g>')


def caller(one, x, y, k, colour, up, length=62, body=True):
    """A person; up: the paddle is in the air. body False draws only the paddle, because the reeds hide the rest."""
    who, other = one
    h = other.get('h', 118)
    g = paddle(x + 21 * k, y + k * (-h + 3), k, colour, length, 26 if body else h - 8) if up else ''
    return g + (kit.person(one, x, y, k, 1, 70 if up else None) if body else '')


def river(s):
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.path('M0 126 Q150 92 330 118 T700 104 V190 H0 Z', fill='#c6d9c0')
    s.path(f'M0 {BANK - 12} H700 V{BANK + 12} Q350 {BANK + 24} 0 {BANK + 12} Z', fill='#a9c58f')
    s.rect(0, BANK + 15, s.w, s.h - BANK, '#9dcbd8')
    s.path(f'M0 {BANK + 12} Q350 {BANK + 24} 700 {BANK + 12}', stroke='#8a9f6a', width=3, opacity=0)
    waves(s, ((90, 210), (250, 226), (430, 212), (600, 230), (510, 268), (160, 262)))
    s.path(f'M0 {SHORE - 62} Q350 {SHORE - 84} 700 {SHORE - 62} V{s.h} H0 Z', fill='#bcd6a0', stroke='#8a9f6a', width=3)


def reeds(s, x1, x2, short=False):
    """The reeds on the other bank. short: Fifi has been there, and only the stubs are left."""
    for i, x in enumerate(range(x1, x2, 9)):
        high = (10 + 5 * (i * 7 % 3)) if short else 98 + 7 * (i * 7 % 5)
        lean = (i * 5 % 7) - 3
        s.path(f'M{x} {BANK + 8} Q{x + lean} {BANK - high / 2} {x + 2 * lean} {BANK + 8 - high}', stroke='#8d9a4e' if i % 2 else '#a9ad5c', width=6, opacity=0, extra='stroke-linecap="round"')
        if not short and i % 3 == 0:
            s.line(x + 2 * lean, BANK + 10 - high, x + 2 * lean, BANK + 32 - high, '#7a5230', 8)


def cake(x, y, k, layers):
    """A cake on a plate, with cream between the layers and cherries on top."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2"><ellipse cy="2" rx="46" ry="9" fill="#fff"/>'
    for i in range(layers):
        g += f'<path d="M{-36 + 6 * i} {-22 * i - 2} V{-22 * i - 22} H{36 - 6 * i} V{-22 * i - 2} Z" fill="#d9a066"/><path d="M{-36 + 6 * i} {-22 * i - 22} H{36 - 6 * i} v7 q-6 6 -12 0 t-12 0 t-12 0 t-12 0 T{-36 + 6 * i} {-22 * i - 15} Z" fill="{CREAM}" stroke-width="1.5"/>'
    return g + f'<circle cy="{-22 * layers - 6}" r="6" fill="{RED}"/></g>'


def banks(s, here=(), there=(), hidden=True):
    """Both banks with the teams. here and there: how many paddles are up on each side."""
    river(s)
    for i, one in enumerate(THERE):
        up = i < there
        if up or not hidden:
            s.add(caller(one, LEFT + STEP * i, BANK + 6, .84, GREEN, up, 74 + .9 * (92 - one[1]['h']) if hidden else 46, body=not hidden))
    if hidden:
        reeds(s, 8, 636)
        s.add(fifi(664, BANK + 10, .84, -1))
    else:
        reeds(s, 8, 606, short=True)
        s.add(fifi(662, BANK + 10, .8, -1))
    for i, one in enumerate(HERE):
        s.add(caller(one, LEFT + STEP * i, SHORE, .94, RED, i < here, 44))
    s.add(cake(560, SHORE - 4, 1.08, 3), cake(652, SHORE - 2, .6, 1))


def shout(s, x, y, k, colour=INK):
    for i in range(3):
        s.path(f'M{x + k * 9 * i} {y - k * (7 + 6 * i)} q{k * (6 + 4 * i)} {k * (7 + 6 * i)} 0 {k * (14 + 12 * i)}', stroke=colour, width=2.6, opacity=0, extra='stroke-linecap="round"')


TEXT = {
    'en': dict(banks='Oliver and some tall people stand on this bank beside a big and a small cake, high reeds stand on the other bank, and a goat stands beside them', first='Oliver holds up a red paddle, and just opposite a green paddle looks out over the reeds',
               six='Everybody on this bank holds up a red paddle, and opposite each one a green paddle stands over the reeds', goat='Fifi the goat chews, and some reeds hang out of her mouth',
               seen='The reeds are gone, and a row of small children with green paddles stands on the other bank opposite the tall people with red paddles',
               box='A cereal box stands in the middle of the table. On each side spoons lie one below the other, and beside them stands a cup for the spoons that are left'),
    'vi': dict(banks='Oliver cùng mấy người cao lớn đứng ở bờ bên này, cạnh một chiếc bánh to và một chiếc bánh nhỏ, bờ bên kia là đám sậy cao và một chú dê', first='Oliver giơ mái chèo đỏ, ngay phía đối diện có một mái chèo xanh ló lên khỏi đám sậy',
               six='Ở bờ bên này ai cũng giơ mái chèo đỏ, đối diện mỗi người là một mái chèo xanh trên đám sậy', goat='Dê Fifi đang nhai, mấy cọng sậy còn thò ra ngoài miệng',
               seen='Đám sậy biến mất, một hàng trẻ con cầm mái chèo xanh đứng ở bờ bên kia, đối diện những người cao lớn cầm mái chèo đỏ',
               box='Hộp ngũ cốc đứng giữa bàn. Mỗi bên có mấy chiếc thìa xếp từ trên xuống dưới, bên cạnh là chiếc cốc đựng những chiếc thìa chưa xếp'),
}


def draw(lang, t, num):
    # 1: who is more?
    s = Sheet(700, 410)
    banks(s, 0, 0)
    for i, one in enumerate(HERE):
        shout(s, LEFT + STEP * i + 24, SHORE - .94 * (one[1].get('h', 118) - 20), .72, '#c2410c')
    shout(s, LEFT + STEP * 4, 34, .5, '#c2410c')                                   # the little peep from the reeds
    s.save('01', lang, t['banks'])

    # 2: the first pair
    s = Sheet(700, 410)
    banks(s, 1, 1)
    s.save('02', lang, t['first'])

    # 3: this bank has no paddle left
    s = Sheet(700, 410)
    banks(s, len(HERE), len(PAIRS))
    s.save('03', lang, t['six'])

    # 4: lunch
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#dff0f4')
    s.path('M0 250 Q180 222 360 246 T700 238 V340 H0 Z', fill='#a9c58f')
    for i, x in enumerate([*range(8, 190, 20), *range(560, 700, 20)]):
        lean, high = (i * 5 % 9) - 4, 210 + 11 * (i * 7 % 5)
        s.path(f'M{x} 322 Q{x + lean} {322 - high / 2} {x + 3 * lean} {322 - high}', stroke='#8d9a4e' if i % 2 else '#a9ad5c', width=13, opacity=0, extra='stroke-linecap="round"')
        if i % 3 == 0:
            s.line(x + 3 * lean, 326 - high, x + 3 * lean, 372 - high, '#7a5230', 17)
    for i, x in enumerate(range(205, 560, 21)):
        s.line(x, 318, x + (i * 5 % 7) - 3, 290 - 9 * (i * 7 % 3), '#8d9a4e' if i % 2 else '#a9ad5c', 12)
    s.add(fifi(360, 308, 3.2))
    for dx, dy, colour in ((74, 32, '#8d9a4e'), (84, 2, '#a9ad5c'), (70, 58, '#8d9a4e')):
        s.path(f'M506 172 q{dx * .55:.0f} {dy * .2 - 6:.0f} {dx} {dy}', stroke=INK, width=10, opacity=0, extra='stroke-linecap="round"')
        s.path(f'M506 172 q{dx * .55:.0f} {dy * .2 - 6:.0f} {dx} {dy}', stroke=colour, width=7, opacity=0, extra='stroke-linecap="round"')
    s.save('04', lang, t['goat'])

    # 5: no reeds any more
    s = Sheet(700, 410)
    banks(s, len(HERE), len(THERE), hidden=False)
    s.save('05', lang, t['seen'])

    # 6: now you
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#fbf3e2')
    s.add('<ellipse cx="350" cy="188" rx="342" ry="144" fill="#dcb98a"/><ellipse cx="350" cy="180" rx="342" ry="144" fill="#ecd2a8"/>')
    laid, left = 3, (0, 2)                                                         # three pairs lie there, and on the right two spoons are left
    assert left[1] - left[0] == 2
    s.add(f'<g stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M300 74 L382 62 V268 L300 284 Z" fill="#e58a2e"/><path d="M382 62 L412 74 V282 L382 268 Z" fill="#b8641a"/><path d="M300 284 L382 268 L412 282 L330 300 Z" fill="#b8641a" stroke="none"/></g>')
    s.add(f'<ellipse cx="341" cy="206" rx="31" ry="15" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>', *(f'<circle cx="{x}" cy="{y}" r="5.5" fill="#edc03e" stroke="{INK}" stroke-width="1.4"/>' for x, y in ((327, 203), (341, 199), (354, 203), (340, 210))))
    s.add(duck(340, 166, .9))
    for side, x in enumerate((118, 470)):
        for i in range(laid):
            s.add(spoon(x + 26, 84 + 50 * i))
        cup(s, (74, 634)[side], 248, left[side])
    s.save('06', lang, t['box'])


def spoon(x, y, turn=0):
    return (f'<g transform="translate({x} {y}) rotate({turn})" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"><path d="M-6 0 L70 0" stroke-width="11"/><path d="M-6 0 L70 0" stroke="#c98f4e" stroke-width="7"/><ellipse cx="-26" rx="24" ry="14" fill="#c98f4e"/></g>')


def cup(s, x, y, spoons):
    """A cup with spoons in it that stand with the bowl up."""
    for i in range(spoons):
        s.add(spoon(x - 13 + 26 * i, y - 58, 82 + 16 * i))
    s.add(f'<g transform="translate({x} {y}) scale(1.25)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-24 -24 L-19 24 Q0 30 19 24 L24 -24 Q0 -16 -24 -24 Z" fill="#3f78b5"/>'
          + ('' if spoons else '<ellipse cy="-24" rx="24" ry="7" fill="#dbe8f2"/>') + '</g>')


both(draw, TEXT)
