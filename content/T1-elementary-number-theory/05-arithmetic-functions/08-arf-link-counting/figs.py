"""The eight pictures of T1 5.8: three heaps longer than the drawer, thirty cards in three hoops, the balance of four cards, the choices in pairs,
the hoop for 4, three ladders, six rings, the road."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CUTS, HOOPS, LADDER, SETS, TWELVE, balance, free, rounds

GREEN = '#2f8462'
WOOD = '#7a4a2b'
PRIME = {2: BLUE, 3: ORANGE, 5: GREEN}
DASH = {2: '', 3: '10 5', 5: '2 5'}
BEAD = (BLUE, ORANGE)
TEXT = {
    'en': dict(
        drawer='the drawer: 360', heaps='the three heaps together: 372', over='12 too many', card='card', rounds='hoops at once',
        without='without the 2', withit='with the 2', none='no hoop', two='hoop for 2', four='hoop for 4',
        ladders=['an ordinary ladder', 'choices of three hoops', 'the divisors of 12'], empty='none',
        strings=['1 string', '2 strings', '4 strings'], turns=['1 turn', '2 turns', '4 turns'],
        road=[('Minus twelve cards', '180 + 120 + 72 = 372'), ('One card at a time', '1 − 3 + 3 − 1 = 0'), ('A favourite hoop', 'every pair gives 0'), ('The stamps', 'μ writes the signs'), ('Three ladders', 'one rule for all'), ('Six rings', '24 ÷ 4 = 6')],
        titles=['A long bar for the drawer and below it three bars end to end that stick out', 'The cards 1 to 30 lying in three overlapping hoops', 'Four small graphs of the sum for the cards 7, 4, 6 and 30', 'Eight choices of hoops in four pairs with opposite signs',
                'A hoop for 4 that lies inside the hoop for 2, with the cards 1 to 16', 'A ladder, the choices of three hoops and the divisors of 12, each step with its stamp', 'The six rings of four beads with their strings and turns', 'The steps of the tale']),
    'vi': dict(
        drawer='ngăn kéo: 360', heaps='ba chồng thẻ nối lại: 372', over='thừa 12', card='thẻ', rounds='số vòng cùng gọi',
        without='không có vòng 2', withit='có vòng 2', none='không vòng nào', two='vòng số 2', four='vòng số 4',
        ladders=['chiếc thang bình thường', 'các cách chọn ba vòng', 'các ước của 12'], empty='không',
        strings=['1 chuỗi', '2 chuỗi', '4 chuỗi'], turns=['1 phép xoay', '2 phép xoay', '4 phép xoay'],
        road=[('Âm mười hai tấm', '180 + 120 + 72 = 372'), ('Từng tấm thẻ một', '1 − 3 + 3 − 1 = 0'), ('Vòng yêu thích', 'cặp nào cũng bằng 0'), ('Những con dấu', 'μ viết các dấu'), ('Ba chiếc thang', 'chung một quy tắc'), ('Sáu chiếc vòng', '24 : 4 = 6')],
        titles=['Một thanh dài cho ngăn kéo, bên dưới là ba thanh nối nhau dài hơn', 'Các thẻ từ 1 đến 30 nằm trong ba chiếc vòng gối lên nhau', 'Bốn đồ thị nhỏ về tổng của các thẻ 7, 4, 6 và 30', 'Tám cách chọn vòng xếp thành bốn cặp mang dấu trái nhau',
                'Vòng số 4 nằm gọn trong vòng số 2, cùng các thẻ từ 1 đến 16', 'Chiếc thang, các cách chọn ba vòng và các ước của 12, mỗi bậc có con dấu', 'Sáu vòng bốn hạt với số chuỗi và số phép xoay', 'Các chặng của câu chuyện']),
}


def hoop(s, x, y, p, r=13):
    s.ring(x, y, r, colour=PRIME[p], width=4, dash='')
    s.text(x, y + 5, p, bold=True, size=14)


def tag(s, x, y, n, w=30, fill='#fffaf0'):
    s.rect(x - w / 2, y - 12, w, 24, fill, INK, 1.1, r=3)
    s.text(x, y + 5, n, size=14, bold=True)


def stamp(s, x, y, v, r=12):
    s.dot(x, y, {1: BLUE, -1: ORANGE, 0: '#a8a8a8'}[v], r)
    if v:
        s.line(x - r * .5, y, x + r * .5, y, '#fff', r / 5)
    if v == 1:
        s.line(x, y - r * .5, x, y + r * .5, '#fff', r / 5)


def heaps(t, num):
    s = Sheet(700, 232)
    k, x = 1.55, 58
    s.text(x, 26, t['drawer'], at='start', bold=True)
    s.rect(x, 36, 360 * k, 44, SAND, WOOD, 2.5, r=4)
    for i in range(1, 60):
        s.line(x + 6 * k * i, 42, x + 6 * k * i, 74, '#cdb58c', 1)
    s.text(x, 112, t['heaps'], at='start', bold=True)
    at = x
    for p, n in zip(HOOPS, rounds(360)[1], strict=True):
        s.rect(at, 122, n * k, 44, PRIME[p], INK, 1.5, opacity=.3, r=4)
        s.text(at + n * k / 2 + 12, 150, n, bold=True, size=18)
        hoop(s, at + n * k / 2 - 26, 144, p)
        at += n * k
    end = x + 360 * k
    s.line(end, 30, end, 186, INK, 1.8, '6 4')
    s.line(end, 178, at, 178, INK, 2.5)
    s.line(at, 170, at, 186, INK, 1.8)
    s.text((end + at) / 2, 208, t['over'], bold=True)
    return s


def thirty(t, num):
    s = Sheet(700, 446)
    for p, x, y in ((2, 270, 152), (3, 430, 152), (5, 350, 288)):
        s.add(f'<circle cx="{x}" cy="{y}" r="136" fill="{PRIME[p]}" fill-opacity=".09" stroke="{PRIME[p]}" stroke-width="5" stroke-dasharray="{DASH[p]}"/>')
    spots = {
        (2,): [(168, 122), (204, 92), (244, 62), (166, 160), (204, 130), (244, 100), (180, 198), (216, 168)],
        (3,): [(460, 72), (500, 104), (526, 146), (482, 150)], (5,): [(318, 382), (382, 382)],
        (2, 3): [(333, 94), (367, 94), (333, 124), (367, 124)], (2, 5): [(258, 232), (270, 262)], (3, 5): [(434, 246)], (2, 3, 5): [(350, 196)],
        (): [(576, 270), (612, 270), (648, 270), (576, 304), (612, 304), (648, 304), (594, 338), (630, 338)]}
    for n in range(1, 31):
        x, y = spots[tuple(h for h in HOOPS if n % h == 0)].pop(0)
        tag(s, x, y, n, fill='#ffe39a' if n in (6, 30) else '#fffaf0')
    assert not any(spots.values()) and len(free(30)) == 8
    s.text(612, 244, t['none'], bold=True, size=15)
    for p, x, y in ((2, 120, 58), (3, 580, 58), (5, 500, 404)):
        s.dot(x, y, PRIME[p], 17)
        s.text(x, y + 6, p, '#fff', bold=True, size=17)
    return s


def rest(t, num):
    s = Sheet(700, 262)
    for i, c in enumerate((7, 4, 6, 30)):
        x0, y = 66 + 165 * i, lambda v: 104 - 42 * v
        for v in (-2, -1, 0, 1):
            s.line(x0, y(v), x0 + 118, y(v), INK if v == 0 else PALE, 2 if v == 0 else 1.3)
            if i == 0:
                s.text(x0 - 16, y(v) + 5, num(v), at='end', size=15)
        pts = [(x0 + 14 + 30 * k, y(v)) for k, v in enumerate(balance(c))]
        s.curve(pts, ORANGE if balance(c)[-1] == 0 else BLUE, 3)
        for k, (a, b) in enumerate(pts):
            s.dot(a, b, ORANGE if balance(c)[-1] == 0 else BLUE, 6)
            s.text(a, 214, k, GREY, size=14)
        s.text(x0 + 59, 32, f"{t['card']} {c}", bold=True)
    s.text(372, 246, t['rounds'], GREY, size=15)
    return s


def pairs(t, num):
    s = Sheet(700, 250)
    s.text(158, 72, t['without'], at='end', bold=True, size=15)
    s.text(158, 192, t['withit'], at='end', bold=True, size=15)
    for i, c in enumerate(((), (3,), (5,), (3, 5))):
        x = 178 + 130 * i
        for y, d in ((26, c), (146, (2, *c))):
            s.rect(x, y, 112, 80, '#fbf6ea', WOOD, 1.8, r=8)
            for k, p in enumerate(d):
                hoop(s, x + 56 - 17 * (len(d) - 1) + 34 * k, y + 26, p, 14)
            if not d:
                s.text(x + 56, y + 31, t['none'], GREY, size=14)
            stamp(s, x + 56, y + 61, (-1) ** len(d), 12)
        s.arrow(x + 40, 108, x + 40, 143, GREY, 2)
        hoop(s, x + 68, 126, 2, 11)
    return s


def barrel(t, num):
    s = Sheet(700, 292)
    s.add(f'<circle cx="250" cy="146" r="132" fill="{BLUE}" fill-opacity=".09" stroke="{BLUE}" stroke-width="5"/>')
    s.add('<circle cx="298" cy="150" r="68" fill="#7b3fa0" fill-opacity=".13" stroke="#7b3fa0" stroke-width="5" stroke-dasharray="10 5"/>')
    for n, x, y in ((2, 200, 62), (6, 164, 112), (10, 164, 168), (14, 202, 220), (4, 278, 130), (8, 318, 130), (12, 278, 172), (16, 318, 172)):
        tag(s, x, y, n)
    for i, n in enumerate((1, 3, 5, 7, 9, 11, 13, 15)):
        tag(s, 556 + 36 * (i % 4), 128 + 36 * (i // 4), n)
    s.line(338, 46, 430, 34, BLUE, 1.6)
    s.text(438, 39, t['two'], '#1f4f8f', 'start', bold=True)
    s.line(357, 118, 430, 88, '#7b3fa0', 1.6)
    s.text(438, 92, t['four'], '#5f2d80', 'start', bold=True)
    return s


def step(s, x, y, label, v, w=34):
    s.rect(x - w / 2, y - 14, w, 28, '#fbf6ea', WOOD, 1.8, r=5)
    s.text(x, y + 5, label, size=14, bold=True)
    stamp(s, x + w / 2 + 4, y - 14, v, 9)


def three(t, num):
    s = Sheet(700, 306)
    for x, words in zip((98, 336, 588), t['ladders'], strict=True):
        s.text(x, 298, words, bold=True, size=15)
    for x in (72, 112):
        s.line(x, 262, x, 22, WOOD, 4)
    for i, (n, v) in enumerate(list(LADDER.items())[:4]):
        y = 236 - 62 * i
        s.line(72, y, 112, y, WOOD, 4)
        step(s, 92, y, n, v, 30)
    at = {c: (336 + (0 if len(c) in (0, 3) else 84 * i), 236 - 62 * len(c))
          for k in range(4) for i, c in zip((-1, 0, 1), [c for c in SETS if len(c) == k], strict=False)}
    for a, (x, y) in at.items():
        for b, (u, v) in at.items():
            if len(b) == len(a) + 1 and set(a) < set(b):
                s.line(x, y, u, v, GREY, 1.8)
    for c, (x, y) in at.items():
        step(s, x, y, ', '.join(map(str, c)) or t['empty'], SETS[c], 58)
    place = {1: (588, 236), 2: (548, 174), 3: (628, 174), 4: (548, 112), 6: (628, 112), 12: (588, 50)}
    for a, b in ((1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)):
        s.line(*place[a], *place[b], GREY, 1.8)
    for d, (x, y) in place.items():
        step(s, x, y, d, TWELVE[d])
    return s


def bead(s, x, y, c, r):
    """Blue beads are round and orange ones are square, so that one can tell them apart without the colour."""
    if c:
        s.rect(x - r + 1, y - r + 1, 2 * r - 2, 2 * r - 2, BEAD[c], INK, 1.2, r=2)
    else:
        s.dot(x, y, INK, r + .6)
        s.dot(x, y, BEAD[c], r - .6)


def six(t, num):
    s = Sheet(700, 196)
    for i, w in enumerate(sorted(CUTS, key=lambda w: (CUTS[w], w))):
        x, y, k = 62 + 115 * i, 58, CUTS[w]
        s.ring(x, y, 34, colour=GREY, width=1.6, dash='')
        for j, c in enumerate(w):
            a = -pi / 2 + pi * j / 2
            bead(s, x + 34 * cos(a), y + 34 * sin(a), c, 11)
        at = {1: 0, 2: 1, 4: 2}
        s.text(x, 128, t['strings'][at[k]], size=14)
        s.text(x, 149, t['turns'][at[4 // k]], size=14)
        s.text(x, 178, f'{k} · {4 // k} = 4', bold=True, size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((heaps, thirty, rest, pairs, barrel, three, six, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
