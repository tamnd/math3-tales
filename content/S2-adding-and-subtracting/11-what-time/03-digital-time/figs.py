"""The pictures of S2 11.3: a poster that says 9:5, five musicians in front of an empty square, and two trays for the minutes.

The times are data. The asserts say what lies in the trays for five and for fifty minutes.
"""
from math import cos, pi, radians, sin

import kit
from lane import BLUE, CREAM, DARK, GOLD, INK, RED, RUST, TRAY, guest, lane, table, table_width, tower, town_clock
from sheet import Sheet, both

BEGIN, READ, AGAIN = (9, 5), (9, 50), (10, 5)                       # what Oliver means, what the poster says later, and the second concert
tens = lambda minute: divmod(minute, 10)                             # noqa: E731
assert tens(BEGIN[1]) == (0, 5) and tens(READ[1]) == (5, 0)
assert READ[1] - BEGIN[1] == 45 and AGAIN[1] == BEGIN[1]
PLAYERS = (('drum', '#8a4b22'), ('trumpet', '#26211f'), ('flute', '#d9b25a'), ('fiddle', '#8d8a86'), ('bass', '#a8492e'))
assert len(PLAYERS) == 5
WORD = dict(en='CONCERT', vi='HÒA NHẠC')


def sign(hour, minute):
    return f'{hour}:{minute:02d}'


def note(x, y, k=1.0, colour=INK):
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0 V-30 L18 -35 V-6" fill="none" stroke="{colour}" stroke-width="4"/><ellipse cx="-5" cy="1" rx="6.5" ry="5" fill="{colour}"/><ellipse cx="13" cy="-5" rx="6.5" ry="5" fill="{colour}"/></g>'


def poster(s, x, y, k, lang, words, added=''):
    """A sheet 300 x 210 times k. added: the digit that Alice painted behind the others, in blue."""
    s.rect(x, y, 300 * k, 210 * k, CREAM, INK, max(1.6, 3 * k), r=4 * k)
    s.text(x + 150 * k, y + 52 * k, WORD[lang], size=round(40 * k, 1), bold=True)
    size = round((112 if len(words + added) < 5 else 96) * k, 1)
    s.add(f'<text x="{x + 150 * k:.1f}" y="{y + 164 * k:.1f}" font-size="{size}" font-weight="700" text-anchor="middle" fill="{RUST}">{words}<tspan fill="{BLUE}">{added}</tspan></text>')
    s.add(note(x + 26 * k, y + 201 * k, .5 * k), note(x + 268 * k, y + 201 * k, .5 * k))


def broad_hands(x, y, r, hour, minute):
    """Both hands once more over a clock. The short one is so broad that the long one cannot hide it at ten to ten."""
    g = ''
    for turn, far, width, colour in (((hour % 12 + minute / 60) / 12, .36, .17, RUST), (minute / 60, .57, .045, INK)):
        g += f'<path d="M{x} {y:.1f} L{x + r * far * sin(2 * pi * turn):.1f} {y - r * far * cos(2 * pi * turn):.1f}" stroke="{colour}" stroke-width="{r * width:.1f}" stroke-linecap="round"/>'
    return g + f'<circle cx="{x}" cy="{y:.1f}" r="{r * .1:.1f}" fill="{INK}"/>'


def board(s, x, y, lang, words, added=''):
    """The poster on two posts. y is the ground."""
    for a in (x + 10, x + 116):
        s.line(a, y, a, y - 150, DARK, 7)
    poster(s, x, y - 158, .42, lang, words, added)


def stool(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="5" stroke-linecap="round"><path d="M-13 -24 L-17 0 M13 -24 L17 0 M0 -24 V-3"/><path d="M-20 -26 H20" stroke="#b98243" stroke-width="8"/></g>'


def player(x, y, k, kind, hair):
    """A musician in red, who looks to the right, with one instrument."""
    arm = dict(drum=-28, trumpet=18, flute=20, fiddle=-8, bass=24)[kind]
    hx, hy = 7 + 42 * cos(radians(arm)), -86 - 42 * sin(radians(arm))
    edge = f'stroke="{INK}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"'
    thing = dict(
        drum=f'<path d="M14 -62 V-36 Q36 -28 58 -36 V-62 Z" fill="#3f78b5" {edge}/><ellipse cx="36" cy="-62" rx="22" ry="7" fill="#fff" {edge}/><path d="M{hx:.0f} {hy:.0f} L36 -63" stroke="{DARK}" stroke-width="3.5" stroke-linecap="round"/>',
        trumpet=f'<path d="M15 -105 H58 L78 -119 V-91 L58 -105" fill="{GOLD}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M15 -105 H62" stroke="{GOLD}" stroke-width="6"/><path d="M34 -105 v13 h16 v-13" fill="none" stroke="{GOLD}" stroke-width="4"/>',
        flute='<path d="M10 -104 L68 -99" stroke="#4d5a63" stroke-width="7" stroke-linecap="round"/><path d="M12 -104 L66 -99.5" stroke="#d5dde2" stroke-width="4" stroke-linecap="round"/>',
        fiddle=f'<g transform="translate(34 -90) rotate(-8)"><path d="M-20 0 C-20 -12 -8 -11 -3 -7 C2 -11 14 -10 14 0 C14 10 2 11 -3 7 C-8 11 -20 12 -20 0 Z" fill="#b3632c" {edge}/><path d="M12 0 H40" stroke="{DARK}" stroke-width="5"/></g><path d="M22 -118 L50 -62" stroke="{DARK}" stroke-width="3" stroke-linecap="round"/>',
        bass=f'<path d="M50 -2 V-142" stroke="{DARK}" stroke-width="7" stroke-linecap="round"/><path d="M50 -6 C26 -6 24 -36 36 -46 C28 -56 32 -80 50 -80 C68 -80 72 -56 64 -46 C76 -36 74 -6 50 -6 Z" fill="#a4582a" {edge}/><path d="M50 -20 V-120" stroke="{CREAM}" stroke-width="1.8"/>')[kind]
    return f'<g transform="translate({x} {y}) scale({k})">{kit.person(("officer", dict(coat=RED, hair=hair)), 0, 0, 1, 1, arm)}{thing}</g>'


def band(s, x, y, step, k):
    for i, (kind, hair) in enumerate(PLAYERS):
        s.add(player(x + i * step, y - 36 * (i % 2), k, kind, hair))


TEXT = {
    'en': dict(poster='Oliver stands with a brush beside a poster. Under the word CONCERT it says 9:5', empty='The clock of the tower shows five past nine. Five musicians play on the square, with a drum, a trumpet, a flute, a fiddle and a bass. Only Oliver on a stool and the black cat listen',
               late='The clock shows ten to ten. Greta, Nell and Luka are on the square with stools. Alice points at the poster, which now says 9:50. The 0 is blue', five='Two trays on a table. The red tray for tens is empty. Five rods lie in the plain tray',
               two='Table A: no bundle in the red tray and five single rods, with the cards 0 and 5. Table B: five bundles in the red tray and no single rod, with the cards 5 and 0', clocks='Two clocks A and B. On A the long hand is at the 10, on B it is at the 1. Under them are the signs 9:05 and 9:50',
               full='The clock shows five past ten, and the poster says 10:05. The five musicians play, and Greta, Nell, Luka, Rosamund, Alice and Oliver listen. The cat sits beside the drum', boxes='An empty poster: one wide box, two dots, then a red box and a plain box'),
    'vi': dict(poster='Oliver cầm cọ đứng cạnh tấm áp phích. Dưới chữ HÒA NHẠC ghi 9:5', empty='Đồng hồ trên tháp chỉ 9 giờ 5 phút. Năm nhạc công chơi trên quảng trường với trống, kèn, sáo, vĩ cầm và đàn to. Chỉ có Oliver ngồi trên ghế đẩu và chú mèo đen nghe',
               late='Đồng hồ chỉ 10 giờ kém 10 phút. Bà Greta, bà Nell và chú Luka mang ghế đẩu ra quảng trường. Alice chỉ vào tấm áp phích, bây giờ ghi 9:50. Chữ số 0 màu xanh', five='Hai chiếc khay trên bàn. Khay đỏ để bó chục đang trống. Trong khay gỗ có năm que lẻ',
               two='Bàn A: khay đỏ không có bó nào, khay gỗ có năm que lẻ, thẻ ghi 0 và 5. Bàn B: khay đỏ có năm bó, khay gỗ không có que nào, thẻ ghi 5 và 0', clocks='Hai chiếc đồng hồ A và B. Trên đồng hồ A kim dài ở số 10, trên đồng hồ B kim dài ở số 1. Bên dưới là hai tấm biển 9:05 và 9:50',
               full='Đồng hồ chỉ 10 giờ 5 phút, tấm áp phích ghi 10:05. Năm nhạc công chơi đàn, bà Greta, bà Nell, chú Luka, bà Rosamund, Alice và Oliver ngồi nghe. Chú mèo ngồi cạnh trống', boxes='Một tấm áp phích trống: một ô rộng, hai chấm, rồi một ô đỏ và một ô màu gỗ'),
}


def draw(lang, t, num):
    # 1: nine, dots, five
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#e8d6b4')
    for y in range(0, 400, 50):
        s.line(0, y, 700, y, '#d3bd92', 2)
    poster(s, 60, 40, 1.42, lang, '9:5')
    s.add(kit.person('oliver', 610, 385, 2.1, -1, 42))
    hx, hy = 610 - 2.1 * (7 + 34 * cos(radians(42))), 385 + 2.1 * (-118 + 42 - 34 * sin(radians(42)))
    s.line(hx + 10, hy + 16, hx - 20, hy - 30, WOODEN, 8)
    s.line(hx - 20, hy - 30, hx - 28, hy - 43, RUST, 13)
    s.save('01', lang, t['poster'])

    # 2: an empty square
    s = Sheet(700, 430)
    lane(s, 180)
    s.add(tower(110, 390, 1.2, *BEGIN))
    board(s, 560, 330, lang, '9:5')
    band(s, 190, 380, 77, .92)
    s.add(stool(600, 412, 1.0), kit.person('oliver', 600, 412, 1.0, -1), kit.cat(520, 424, .7, look=-1))
    s.save('02', lang, t['empty'])

    # 3: everybody comes
    s = Sheet(700, 430)
    lane(s, 180)
    s.add(tower(110, 390, 1.2, *READ), broad_hands(110, 390 - 187 * 1.2, 33 * 1.2, *READ))
    board(s, 560, 370, lang, '9:5', '0')
    s.add(guest('greta', 225, 392, 1.0, 1))                                   # she sits on her own stool
    for name, x in (('nell', 318), ('luka', 410)):
        s.add(guest(name, x, 392, 1.0, 1), stool(x + 46, 400, .9))
    s.add(kit.person('alice', 520, 412, 1.1, 1, 30))
    s.save('03', lang, t['late'])

    # 4: five minutes in the trays
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f3e4c8')
    k = 1.05
    table(s, 350 - table_width(('red', 'plain'), k) / 2, 20, k, 0, *tens(BEGIN[1]), trays=('red', 'plain'))
    s.save('04', lang, t['five'])

    # 5: 05 and 50
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#f3e4c8')
    k = .68
    for x, name, minute in ((180, 'A', BEGIN[1]), (520, 'B', READ[1])):
        red, loose = tens(minute)
        table(s, x - table_width(('red', 'plain'), k) / 2, 10, k, 0, red, loose, trays=('red', 'plain'), digits=('', red, loose), legs=8)
        s.text(x, 284, name, size=30, bold=True)
    s.save('05', lang, t['two'])

    # 6: two clocks and two signs
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#e8d6b4')
    for x, name, time in ((180, 'A', READ), (520, 'B', BEGIN)):
        s.add(town_clock(x, 150, 132, *time), broad_hands(x, 150, 132, *time))
        s.text(x, 322, name, size=32, bold=True)
    for x, time in ((265, BEGIN), (435, READ)):
        s.rect(x - 70, 345, 140, 66, CREAM, INK, 2.4, r=5)
        s.text(x, 395, sign(*time), size=46, bold=True, colour=RUST)
    s.save('06', lang, t['clocks'])

    # 7: the second concert
    s = Sheet(700, 500)
    lane(s, 180)
    s.add(tower(80, 390, 1.2, *AGAIN))
    board(s, 560, 284, lang, sign(*AGAIN))
    band(s, 170, 344, 77, .88)
    for name, x in (('greta', 300), ('nell', 385), ('luka', 462), ('rosamund', 540)):
        s.add('' if name == 'greta' else stool(x, 488, 1.0), guest(name, x, 488, .82, -1))
    for name, x in (('alice', 603), ('oliver', 658)):
        s.add(stool(x, 488, .9), kit.person(name, x, 488, .82, -1))
    s.add(kit.cat(222, 388, .7, look=-1))
    s.save('07', lang, t['full'])

    # 8: boxes for a poster of one's own
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#cba06b')
    s.rect(80, 20, 540, 210, CREAM, INK, 3, r=6)
    for x, w, name in ((100, 170, None), (340, 120, 'red'), (475, 120, 'plain')):      # the hour may have two digits, so its box is wide
        fill, edge = TRAY[name] if name else ('#fff', INK)
        s.rect(x, 50, w, 150, fill, edge, 5, r=8)
        s.rect(x + 12, 62, w - 24, 126, '#fff', r=5, opacity=.75)
    for y in (95, 155):
        s.dot(305, y, INK, 11)
    s.save('08', lang, t['boxes'])


WOODEN = '#8a5a2b'
both(draw, TEXT)
