"""The four pictures of the workshop of T1 5: the coins after two walkers, eight rings, two rings that are one, the floor and the primes."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FIVE, TWINS, moons, squares

SUN, NIGHT = '#ffd36b', '#2f3f63'
TEXT = {
    'en': dict(sun='sun', moon='moon', turn='turn it over', floor='13 = 4 + 9', yes='two squares', no='never',
               titles=['Thirty coins in three rows, the odd ones with a moon and the even ones with a sun', 'The eight rings with five pieces of two kinds',
                       'Two rings with six pieces that are mirror images', 'A floor of thirteen tiles as two squares, and two rows of primes']),
    'vi': dict(sun='mặt trời', moon='mặt trăng', turn='lật lại', floor='13 = 4 + 9', yes='xếp được', no='không bao giờ',
               titles=['Ba mươi đồng xu trong ba hàng, đồng lẻ ngửa mặt trăng, đồng chẵn ngửa mặt trời', 'Tám vòng gồm năm mẩu thuộc hai loại',
                       'Hai vòng sáu mẩu là ảnh của nhau trong gương', 'Nền gạch mười ba viên gồm hai hình vuông, và hai hàng số nguyên tố']),
}


def coin(s, x, y, moon, r=18):
    if moon:
        s.dot(x, y, NIGHT, r)
        s.path(f'M{x + 3} {y - 11}a11 11 0 1 0 8 15a9 9 0 0 1 -8 -15z', '#fff6d8')
        return
    s.dot(x, y, INK, r)
    s.dot(x, y, SUN, r - 1.2)
    for k in range(8):
        a = pi * k / 4
        s.line(x + 8.5 * cos(a), y + 8.5 * sin(a), x + 13 * cos(a), y + 13 * sin(a), '#a85a00', 2)
    s.dot(x, y, '#c25a00', 5.5)


def coins(t, num):
    s = Sheet(700, 292)
    up = moons([1, 2])
    for n in range(1, 31):
        x, y = 62 + 64 * ((n - 1) % 10), 34 + 76 * ((n - 1) // 10)
        coin(s, x, y, n in up)
        s.text(x, y + 38, n, bold=True, size=15)
    for x, moon, name in ((230, False, t['sun']), (410, True, t['moon'])):
        coin(s, x, 266, moon, 15)
        s.text(x + 26, 271, name, at='start', size=15)
    return s


def piece(s, x, y, c, r=10):
    if c:
        s.rect(x - r + 1, y - r + 1, 2 * r - 2, 2 * r - 2, ORANGE, INK, 1.2, r=2)
    else:
        s.dot(x, y, INK, r + .6)
        s.dot(x, y, BLUE, r - .6)


def ring(s, x, y, w, big, r=10, names=()):
    s.ring(x, y, big, colour=GREY, width=1.6, dash='')
    for j, c in enumerate(w):
        a = -pi / 2 + 2 * pi * j / len(w)
        piece(s, x + big * cos(a), y + big * sin(a), c, r)
        if names:
            s.text(x + big * cos(a), y + big * sin(a) + 5, names[j], '#fff', bold=True, size=15)


def eight(t, num):
    s = Sheet(700, 232)
    for i, w in enumerate(FIVE):
        ring(s, 122 + 152 * (i % 4), 62 + 110 * (i // 4), w, 36)
    return s


def twins(t, num):
    s = Sheet(700, 206)
    first = TWINS[0]
    # the second ring is the first one seen in a mirror, so the picture shows what turning over does
    ring(s, 190, 102, first, 66, 15, (1, 2, 3, 4, 5, 6))
    ring(s, 510, 102, first[:1] + first[:0:-1], 66, 15, (1, 6, 5, 4, 3, 2))
    s.arrow(292, 102, 408, 102, GREY, 2.5)
    s.text(350, 88, t['turn'], bold=True)
    return s


def floor(t, num):
    s = Sheet(700, 268)
    for i in range(2):
        for j in range(2):
            s.rect(40 + 34 * i, 104 + 34 * j, 34, 34, '#f2c48f', INK, 1.6)
    for i in range(3):
        for j in range(3):
            s.rect(120 + 34 * i, 70 + 34 * j, 34, 34, '#bcd3ee', INK, 1.6)
    s.text(131, 204, t['floor'], bold=True, size=18)
    primes = [p for p in range(2, 32) if all(p % q for q in range(2, p))]
    s.text(276, 44, t['yes'], '#1f4f8f', 'start', bold=True)
    s.text(276, 164, t['no'], '#a85a00', 'start', bold=True)
    good = [p for p in primes if squares(p)]
    for i, p in enumerate(good):
        x = 302 + 78 * i
        s.rect(x - 26, 58, 52, 34, '#dce8f7', BLUE, 2, r=6)
        s.text(x, 81, p, bold=True, size=18)
        a, b = squares(p)[0]
        s.text(x, 112, f'{a * a} + {b * b}', GREY, size=15)
    for i, p in enumerate([p for p in primes if p not in good]):
        s.rect(276 + 70 * i, 178, 52, 34, '#fbe8d6', ORANGE, 2, r=6)
        s.text(302 + 70 * i, 201, p, bold=True, size=18)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((coins, eight, twins, floor), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
