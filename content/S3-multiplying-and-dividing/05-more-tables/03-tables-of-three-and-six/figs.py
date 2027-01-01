"""Pictures of S3 5.3: eight stools with two legs, one more leg for each, and the same again upside down on top.

STOOLS, OLD and NEW are the data: how many stools, legs at first, and legs that come to each one.
"""
import kit
from landing import DARK, INK, WOOD
from market import cloth, donkey, guest, label, yard
from sheet import Sheet, both

STOOLS, OLD, NEW = 8, 2, 1
LEGS = OLD + NEW
assert STOOLS * OLD == 16 and STOOLS * LEGS == 24 and STOOLS * LEGS * 2 == 48
PALE, GREEN, RED = '#f7e3ad', '#7ba06f', '#cf4a3c'
PITCH, FIRST = 82, 63
FEET = ((-14, -28), (14, 28), (0, 0))                              # where a leg begins at the seat and where its foot is; the third one is in front


def stool(x, y, k=1.0, legs=3, colour=WOOD, third=PALE, up=False, socks=False, turn=0):
    """A stool 66 wide and 68 high. It stands at (x, y), or it lies there on its seat with its legs in the air."""
    wood = (colour, colour, third)
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke-linecap="round" stroke-linejoin="round">'
    if up:
        seat = f'<path d="M-33 -12 V-5 A33 11 0 0 0 33 -5 V-12 Z" fill="{colour}" stroke="{DARK}" stroke-width="2.4"/><ellipse cy="-12" rx="33" ry="11" fill="{colour}" stroke="{DARK}" stroke-width="2.4"/>'
        ends = [(a, -12 + (4 if i == 2 else -2), b, -64 + (6 if i == 2 else 0)) for i, (a, b) in enumerate(FEET)]
    else:
        seat = f'<path d="M-33 -62 V-54 A33 11 0 0 0 33 -54 V-62 Z" fill="{colour}" stroke="{DARK}" stroke-width="2.4"/><ellipse cy="-62" rx="33" ry="11" fill="{colour}" stroke="{DARK}" stroke-width="2.4"/>'
        ends = [(a, -50, b, -5 + (6 if i == 2 else 0)) for i, (a, b) in enumerate(FEET)]
    bars = ''
    for i, (x1, y1, x2, y2) in enumerate(ends[:legs]):
        bars += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{DARK}" stroke-width="11"/><path d="M{x1} {y1} L{x2} {y2}" stroke="{wood[i]}" stroke-width="6.4"/>'
        if socks:
            xs, ys = x2 + (x1 - x2) * .3, y2 + (y1 - y2) * .3
            bars += f'<path d="M{xs:.1f} {ys:.1f} L{x2} {y2}" stroke="#7d2018" stroke-width="15"/><path d="M{xs:.1f} {ys:.1f} L{x2} {y2}" stroke="{RED}" stroke-width="11"/><path d="M{xs - 5:.1f} {ys:.1f} h10" stroke="#fff" stroke-width="3.4"/>'
    return g + (seat + bars if up else bars + seat) + '</g>'


def place(n):
    return FIRST + PITCH * (n - 1)


def ground(s, y):
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.rect(0, y, s.w, s.h - y, '#e6d2a5')
    s.line(0, y, s.w, y, '#c3a970', 2)


def slip(s, x, y, beans):
    """A small piece of paper with two beans, and a third one of another colour."""
    s.rect(x - 30, y - 30, 60, 60, '#fff', INK, 1.8, r=4)
    for (dx, dy), colour in zip(((-13, -11), (13, -11), (0, 13)), ('#7a4028', '#7a4028', '#f1e2bd'), strict=True):
        if beans > 0:
            s.add(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="8" ry="11" fill="{colour}" stroke="{INK}" stroke-width="2"/>')
        beans -= 1


TEXT = {
    'en': dict(two='8 × 2 = 16', more='and 8 more', three='8 × 3 = 24', six='8 × 6 = 48',
               t1='Alice falls backwards from a stool with two legs. Quin stands beside her',
               t2='Eight stools lie on their seats, and each one has two legs in the air',
               t3='One stool stands on three legs, and the third leg is pale. Seven stools with two legs lie beside it',
               t4='All eight stools stand. Each one has two brown legs and one pale leg',
               t5='Eight green stools with three legs lie upside down on the eight brown ones. All legs are bare',
               t6='The same stools with a red sock on each leg: 24 legs above, 24 legs below, 48 together',
               t7='Quin stands beside a stool with three bare legs and points at it, and the donkey watches',
               t8='Eight pieces of paper in a row with two beans each. Three of them have a third bean already'),
    'vi': dict(two='2 × 8 = 16', more='thêm 8', three='3 × 8 = 24', six='6 × 8 = 48',
               t1='Alice ngã ngửa khỏi chiếc ghế hai chân. Bác Quin đứng bên cạnh',
               t2='Tám chiếc ghế nằm úp mặt xuống đất, chiếc nào cũng chổng hai chân lên trời',
               t3='Một chiếc ghế đứng bằng ba chân, chân thứ ba màu nhạt. Bảy chiếc ghế hai chân nằm bên cạnh',
               t4='Cả tám chiếc ghế đều đứng. Chiếc nào cũng có hai chân nâu và một chân màu nhạt',
               t5='Tám chiếc ghế xanh ba chân nằm úp trên tám chiếc ghế nâu. Chân ghế chưa đi tất',
               t6='Vẫn những chiếc ghế ấy, chân nào cũng đi tất đỏ: phía trên 24 chân, phía dưới 24 chân, tất cả 48',
               t7='Bác Quin đứng bên một chiếc ghế ba chân không đi tất, chỉ tay vào nó, con lừa đứng nhìn',
               t8='Tám mảnh giấy xếp một hàng, mỗi mảnh có hai hạt đậu. Ba mảnh đã có hạt thứ ba'),
}


def draw(lang, t, num):
    s = Sheet(700, 350)
    yard(s, 220)
    s.add(stool(330, 322, 1.6, 2, turn=-24), f'<g transform="translate(262 300) rotate(-38)">{kit.person("alice", 0, 0, 1.45, 1, 70)}</g>')
    s.path('M112 214 q6 -36 32 -56 M134 232 q0 -16 6 -30', stroke=INK, width=3.4, opacity=0, extra='stroke-linecap="round"')
    s.add(guest('quin', 520, 336, 1.45, -1, -30))
    s.save('01', lang, t['t1'])

    for name in ('02', '03', '04'):
        s = Sheet(700, 150)
        ground(s, 62)
        for n in range(1, STOOLS + 1):
            stands = name == '04' or (name == '03' and n == 1)
            s.add(stool(place(n), 124 if stands else 130, 1.12, 3 if stands else 2, up=not stands))
        s.save(name, lang, t['t' + name[1]])

    for name in ('05', '06'):
        socks = name == '06'
        top = 52 if socks else 0
        s = Sheet(700, 330 if socks else 220)
        ground(s, top + 150)
        for n in range(1, STOOLS + 1):
            s.add(stool(place(n), top + 196, 1.12, socks=socks), stool(place(n), top + 126, 1.12, colour=GREEN, third=GREEN, up=True, socks=socks))
        if socks:
            label(s, 112, 32, t['three'], 26)
            label(s, 112, 296, t['three'], 26)
            label(s, 560, 296, t['six'], 32)
        s.save(name, lang, t['t' + name[1]])

    s = Sheet(700, 350)
    yard(s, 220, False)
    s.add(donkey(120, 330, 1.15, 1), stool(450, 326, 1.5), guest('quin', 570, 338, 1.45, -1, -32))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 130)
    cloth(s)
    for n in range(1, STOOLS + 1):
        slip(s, place(n), 65, 3 if n <= 3 else 2)
    s.save('08', lang, t['t8'])


both(draw, TEXT)
