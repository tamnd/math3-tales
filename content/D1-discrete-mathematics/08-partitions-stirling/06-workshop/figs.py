"""Pictures of the workshop of D1 Chapter 8. All numbers come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BUNS, CARDS, move, rings

WOOD = '#c9a878'
GOLD = '#f2d98d'
FIRST = (7, 3)
TEXT = {
    'en': dict(
        before='the start', after='after one move', new='new row', place='dancer', card='holds', found='The ring of dancer 1:', rounds='27 rounds', together='who sat together', knows='who knows whom',
        pairs=['baker 1 and tailor 2', 'tailor 2 and gardener 3', 'postwoman 4 and clockmaker 5', 'clockmaker 5 and tailor 2'],
        titles=['Ten coins in rows of seven and three, and the same coins after one move', 'Eight cards in a row and the ring of dancer 1', 'How often each heap of buns comes in 27 rounds', 'Three boats with six passengers, and four pairs who know each other']),
    'vi': dict(
        before='lúc đầu', after='sau một nước đi', new='hàng mới', place='người', card='nắm tay', found='Vòng của người 1:', rounds='27 lượt', together='sáng nay ai ngồi với ai', knows='ai quen ai',
        pairs=['bác thợ bánh 1 và bác thợ may 2', 'bác thợ may 2 và bác làm vườn 3', 'cô đưa thư 4 và bác thợ đồng hồ 5', 'bác thợ đồng hồ 5 và bác thợ may 2'],
        titles=['Mười đồng xu xếp thành hàng bảy và hàng ba, và vẫn những đồng xu ấy sau một nước đi', 'Tám tấm thẻ xếp thành dãy và vòng của người số 1', 'Mỗi đống bánh gặp mấy lần trong 27 lượt', 'Ba chiếc thuyền chở sáu người khách, và bốn cặp quen nhau']),
}


def coins(s, x, y, heap, hot):
    a = 34
    s.line(x, y + 2, x, y - 116, INK, 3)
    s.line(x, y + 2, x + 7.4 * a, y + 2, INK, 3)
    for i, row in enumerate(heap):
        for j in range(row):
            s.dot(x + 4 + (j + .5) * a, y - (i + .5) * a, ORANGE if hot(i, j) else GOLD, 15)
            s.ring(x + 4 + (j + .5) * a, y - (i + .5) * a, 15, colour=INK, width=1.3, dash='')


def still(t, num):
    s = Sheet(700, 210)
    after = move(FIRST)
    for x, words in ((40, t['before']), (400, t['after'])):
        s.text(x + 126, 30, words, INK, bold=True)
    coins(s, 40, 180, FIRST, lambda i, j: j == FIRST[i] - 1)
    s.arrow(322, 120, 374, 120, INK, 2.5)
    coins(s, 400, 180, after, lambda i, j: i == len(after) - 1)
    s.text(490, 101, t['new'], ORANGE, 'start', bold=True)
    return s


def cards(t, num):
    s = Sheet(700, 270)
    ring = rings([c - 1 for c in CARDS])[0]
    at = [150 + 68 * i for i in range(8)]
    s.text(100, 124, t['place'], BLUE, 'end')
    s.text(100, 184, t['card'], INK, 'end')
    for i, card in enumerate(CARDS):
        on = i + 1 in ring
        s.text(at[i], 124, str(i + 1), ORANGE if on else BLUE, size=18, bold=True)
        s.rect(at[i] - 22, 142, 44, 64, '#fbe3cc' if on else '#fff', ORANGE if on else INK, 2 if on else 1.3, 5)
        s.text(at[i], 183, str(card), INK, size=24, bold=True)
    for k, a in enumerate(ring):
        b = ring[(k + 1) % len(ring)]
        x, u, h = at[a - 1], at[b - 1], 16 + 13 * abs(a - b)
        out, into = x + 9, u - 9  # an arrow starts on the right of a number and ends on its left
        s.path(f'M{out} 104 C{out} {104 - h * 1.3:.0f} {into} {104 - h * 1.3:.0f} {into} 98', 'none', ORANGE, 2.5)
        s.dot(out, 104, ORANGE, 4)
        s.poly([(into, 108), (into - 6, 96), (into + 6, 96)], ORANGE, None)
    s.text(350, 246, t['found'] + ' ' + ' → '.join(map(str, (*ring, 1))), INK, size=17)
    return s


def rounds(t, num):
    s = Sheet(700, 230)
    s.text(686, 28, t['rounds'], GREY, 'end')
    for r, (heap, _, often) in enumerate(BUNS):
        y = 48 * r + 24
        s.text(130, y + 24, ' + '.join(map(str, heap)), INK, 'end', 18, True)
        for i in range(often):
            s.rect(150 + 38 * i, y, 32, 32, '#f0a35e', INK, 1.2, 3)
        s.text(150 + 38 * often + 12, y + 23, str(often), BLUE, 'start', 18, True)
    return s


def boat(s, x, y, who, r=17):
    w = len(who) * 2.2 * r + 1.8 * r
    for i, p in enumerate(who):
        s.dot(x + (i - (len(who) - 1) / 2) * 2.2 * r, y - .75 * r, BLUE, r, str(p))
    s.path(f'M{x - w / 2:.1f} {y} L{x + w / 2:.1f} {y} L{x + w / 2 - r:.1f} {y + 1.4 * r:.1f} L{x - w / 2 + r:.1f} {y + 1.4 * r:.1f} Z', WOOD, INK, 1.2)


def door(t, num):
    s = Sheet(700, 230)
    s.line(330, 14, 330, 216, PALE, 2)
    s.text(165, 30, t['together'], INK, bold=True)
    s.text(515, 30, t['knows'], INK, bold=True)
    boat(s, 90, 96, (1, 6))
    boat(s, 235, 96, (2, 5))
    boat(s, 165, 178, (3, 4))
    for i, pair in enumerate(t['pairs']):
        s.rect(370, 48 + 42 * i, 290, 32, SAND, GREY, 1, 4)
        s.text(515, 69 + 42 * i, pair, INK)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((still, cards, rounds, door), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
