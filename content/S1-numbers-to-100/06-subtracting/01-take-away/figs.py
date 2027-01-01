"""The pictures of S1 6.1: a ferry from above, a plank to the shore, and the passengers on both sides of it.

The eight passengers are data: each has a seat and a hat. Each picture says who walks, who is ashore and who sits; the asserts compare that with the words of the tale.
"""
import kit
from landing import CREAM, DARK, INK, WOOD, duck, ferry, guest, harbour, head, lighthouse, oak, seat
from sheet import Sheet, both

RED, BLUE, GREEN, PURPLE, YELLOW, GREY = '#cf4a3c', '#3f78b5', '#5f8f5b', '#8161ab', '#edc03e', '#4a5560'
HATS = {1: BLUE, 2: YELLOW, 3: RED, 4: GREEN, 5: PURPLE, 6: RED, 7: GREY, 8: YELLOW}       # the seat of each passenger and the colour of the hat
GO = (3, 5, 7)                                                                            # they get off at the landing
STAY = [n for n in HATS if n not in GO]
assert (len(HATS), len(GO), len(STAY)) == (8, 3, 5)

X, Y, K = 14, 232, 1.06                                                                   # the ferry
PLANK = (354, 506, 322)                                                                   # from, to, and the height of its middle
SHORE = 498

TEXT = {
    'en': dict(full='The ferry from above, with a hat on many of its seats, and Farlo with a plank on the landing', walk='Hats on the plank, on their way to the shore, and hats on the ferry',
               sign='The plank lies between the ferry and the shore, and over it stands the minus sign', none='The ferry at the lighthouse: the plank lies there, and nobody walks',
               all='The ferry at the oak tree: the seats are empty, and the hats are ashore', cat='Euclid the cat sits on a seat of the empty ferry',
               table='Spoons lie on both sides of a ruler, and a plate stands on the left'),
    'vi': dict(full='Con đò nhìn từ trên xuống, nhiều ghế có mũ, chú Farlo đứng trên bến cạnh tấm ván', walk='Mấy chiếc mũ đang qua ván lên bờ, mấy chiếc còn trên đò',
               sign='Tấm ván nằm giữa đò và bờ, phía trên là dấu trừ', none='Đò ở chỗ hải đăng: ván đã bắc mà chẳng ai đi',
               all='Đò ở chỗ cây sồi: ghế trống cả, mũ đều ở trên bờ', cat='Mèo Euclid ngồi trên một chiếc ghế của con đò vắng',
               table='Thìa nằm ở hai phía của một cây thước, bên trái có chiếc đĩa'),
}


def shore(s):
    """The landing stage on the right, from above, with its boards."""
    s.rect(SHORE, 186, 700 - SHORE, s.h - 186, WOOD)
    s.line(SHORE, 186, SHORE, s.h, DARK, 3)
    for y in range(212, s.h, 30):
        s.line(SHORE, y, 700, y, DARK, 1)
    for y in (206, s.h - 20):
        s.dot(SHORE, y, DARK, 8)


def plank(s, colour='#e3c48f'):
    a, b, y = PLANK
    s.rect(a, y - 17, b - a, 34, colour, DARK, 2.4, r=3)
    for x in range(a + 22, b, 26):
        s.line(x, y - 15, x, y + 15, DARK, .9)


def scene(seated, walking=(), ashore=(), out=True, height=430, place=None):
    """One stop. seated, walking and ashore are numbers of HATS: each passenger is in one place only."""
    places = [*seated, *walking, *ashore]
    assert len(places) == len(set(places)) and set(places) <= set(HATS)
    s = Sheet(700, height)
    harbour(s, sun=(150, 62), ends=False)
    if place:
        s.path('M700 180 V136 Q640 126 590 160 L584 180 Z', fill='#a9c58f')
        s.add(place(640, 150, 1.05))
        s.rect(0, 172, 700, 14, WOOD)
        s.line(0, 172, 700, 172, DARK, 2)
    shore(s)
    ferry(s, X, Y, K, seated, lambda x, y, k, n: head(x, y, k, 0, HATS[n]))
    if out:
        plank(s)
    for i, n in enumerate(walking):
        s.add(head(PLANK[0] + 32 + 46 * i, PLANK[2], 1.0, 0, HATS[n]))
    spots = [(560, 270), (628, 296), (566, 340), (636, 366), (572, 400)]
    for n, (x, y) in zip(ashore, spots, strict=False):
        s.add(head(x, y, 1.0, 0, HATS[n]))
    return s


def friends(s, x=430, arm=None):
    s.add(kit.person('oliver', x, 172, .8, -1, arm), kit.person('alice', x + 46, 172, .8, -1))


def draw(lang, t, num):
    # 1: the ferry has come
    s = scene(HATS, out=False)
    friends(s, 420)
    s.add(guest('farlo', 560, 172, .84, -1, -30))
    s.rect(524, 300, 152, 34, '#e3c48f', DARK, 2.4, r=3)
    for x in range(546, 676, 26):
        s.line(x, 302, x, 332, DARK, .9)
    s.save('01', lang, t['full'])

    # 2: three go over the plank
    s = scene(STAY, GO)
    friends(s, 430, -20)
    s.add(guest('farlo', 560, 172, .84, -1, -10))
    s.save('02', lang, t['walk'])

    # 3: the plank is the sign
    s = scene(STAY, ashore=GO, height=480)
    s.rect(0, 0, 700, 212, CREAM)
    s.line(0, 212, 700, 212, DARK, 2)
    s.text(188, 150, '8', size=120, bold=True)
    s.rect(376, 102, 108, 15, INK, r=3)
    s.text(598, 150, '3', size=120, bold=True)
    for x in (188, 430, 598):
        s.line(x, 174, x, 200, '#c2410c', 3)
        s.poly([(x, 208), (x - 8, 194), (x + 8, 194)], fill='#c2410c')
    s.save('03', lang, t['sign'])

    # 4: nobody at the lighthouse
    s = scene(STAY, place=lighthouse)
    friends(s, 250)
    s.add(guest('farlo', 500, 172, .84, -1, 20), duck(606, 338, .8, -1))
    s.save('04', lang, t['none'])

    # 5: all at the oak
    s = scene((), ashore=STAY, place=oak)
    friends(s, 380, 40)
    s.add(guest('farlo', 500, 172, .84, -1, 60))
    s.save('05', lang, t['all'])

    # 6: one cat and many seats
    s = scene((), place=oak)
    x, y = seat(X, Y, 8, K)
    s.add(kit.cat(x, y + 14, .9, '#26241f'))
    friends(s, 400, 20)
    s.add(guest('farlo', 530, 172, .84, -1, -40))
    s.save('06', lang, t['cat'])

    # 7: now you
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    s.add('<ellipse cx="350" cy="182" rx="338" ry="138" fill="#dcb98a"/><ellipse cx="350" cy="174" rx="338" ry="138" fill="#ecd2a8"/>')
    s.add(f'<ellipse cx="190" cy="172" rx="150" ry="98" fill="#fff" stroke="{INK}" stroke-width="2"/><ellipse cx="190" cy="172" rx="118" ry="74" fill="none" stroke="#c3d0d6" stroke-width="3"/>')
    s.rect(360, 152, 120, 34, '#edc03e', INK, 2, r=2)
    for i in range(1, 12):
        s.line(360 + 10 * i, 153, 360 + 10 * i, 165 if i % 5 else 171, INK, 1.4)
    at_home, away = [(112 + 39 * i, 172) for i in range(5)], [(526 + 44 * i, 172) for i in range(3)]
    assert (len(at_home), len(away)) == (len(STAY), len(GO))
    for x, y in at_home + away:
        s.add(f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="1.8"><path d="M-3.5 -8 L-4.5 56 Q0 62 4.5 56 L3.5 -8 Z" fill="#c3d0d6"/><ellipse cy="-28" rx="13" ry="21" fill="#dfe7ea"/><ellipse cy="-28" rx="8" ry="15" fill="#c3d0d6" stroke="none"/></g>')
    s.save('07', lang, t['table'])


both(draw, TEXT)
