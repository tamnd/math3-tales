"""The eight pictures of D11 2.2, drawn from the games of sums.py."""
from itertools import combinations

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import OLIVER, SHAKES, THREE7, N, odd_guests, play

TEXT = {
    'en': dict(
        up='U', down='D', start='start', goal='goal', upright='upright', move='move', kinds=['up by 2', 'stays', 'down by 2'], before='before', after='after', start0='start',
        even='even number of upright cups', odd='odd number of upright cups', guests=['Ada', 'Ben', 'Cleo', 'Dan', 'Emil'], never='never reached',
        road=[('One cup left', 'whatever one tries'), ('Three kinds', '+2, 0, -2'), ('Invariant', 'the number stays even'),
              ('Other start', 'one cup upright'), ('Handshakes', 'two cups each time'), ('Three at a time', 'parity is silent')],
        titles=['Seven cups upside down, and below them seven upright cups',
                'Six rows of seven cups: after 0, 1, 2, 3, 4 and 5 moves there are 0, 2, 4, 6, 6 and 6 upright cups',
                'Three pairs of cups before and after a move: the number of upright cups goes up by 2, stays, goes down by 2',
                'Eight stepping stones from 0 to 7. Jumps join 0, 2, 4 and 6, and the 7 stays alone',
                'The eight states of three cups in two groups of four. Lines join all states of one group, and no line joins the groups',
                'Five guests in a ring with four handshakes. The numbers are 3, 2, 2, 1, 0, and two cups are upright',
                'Four rows of seven cups: with three cups at a time there are 0, 3, 4 and 7 upright cups',
                'Six steps: one cup left, three kinds of moves, invariant, other start, handshakes, three at a time']),
    'vi': dict(
        up='N', down='U', start='lúc đầu', goal='đích', upright='số cốc ngửa', move='nước', kinds=['tăng 2', 'giữ nguyên', 'giảm 2'], before='trước', after='sau', start0='lúc đầu',
        even='số cốc ngửa chẵn', odd='số cốc ngửa lẻ', guests=['Ada', 'Ben', 'Cleo', 'Dan', 'Emil'], never='không đến được',
        road=[('Còn sót một chiếc', 'dù thử cách nào'), ('Ba loại nước đi', '+2, 0, \u22122'), ('Bất biến', 'số cốc ngửa luôn chẵn'),
              ('Xuất phát khác', 'sẵn một chiếc ngửa'), ('Bắt tay', 'mỗi lần lật hai cốc'), ('Mỗi lần ba chiếc', 'bất biến im lặng')],
        titles=['Bảy chiếc cốc úp, bên dưới là bảy chiếc cốc ngửa',
                'Sáu hàng, mỗi hàng bảy chiếc cốc: sau 0, 1, 2, 3, 4 và 5 nước có 0, 2, 4, 6, 6 và 6 chiếc ngửa',
                'Ba cặp cốc trước và sau một nước đi: số cốc ngửa tăng 2, giữ nguyên, giảm 2',
                'Tám phiến đá từ 0 đến 7. Các bước nhảy nối 0, 2, 4 và 6, còn số 7 đứng một mình',
                'Tám trạng thái của ba chiếc cốc chia thành hai nhóm bốn. Mọi trạng thái trong cùng nhóm được nối với nhau, hai nhóm không nối với nhau',
                'Năm người khách đứng vòng tròn với bốn lần bắt tay. Các số là 3, 2, 2, 1, 0, và có hai chiếc cốc ngửa',
                'Bốn hàng, mỗi hàng bảy chiếc cốc: khi lật mỗi lần ba chiếc thì có 0, 3, 4 và 7 chiếc ngửa',
                'Sáu bước: còn sót một chiếc, ba loại nước đi, bất biến, xuất phát khác, bắt tay, mỗi lần ba chiếc']),
}
TEXT['en']['road'][1] = ('Three kinds', '+2, 0, \u22122')


def cup(s, x, y, up, t, k=1.0, label=True):
    """A cup whose middle is (x, y). An upright one is wide at the top and blue, the other is wide at the bottom and pale."""
    a, b, h = (19 * k, 13 * k, 17 * k) if up else (13 * k, 19 * k, 17 * k)
    mid = x + 16 * k
    s.path(f'M{mid:.1f} {y - 8 * k:.1f}c{13 * k:.1f} {-3 * k:.1f} {13 * k:.1f} {17 * k:.1f} 0 {14 * k:.1f}', stroke=INK, width=2)
    s.poly([(x - a, y - h), (x + a, y - h), (x + b, y + h), (x - b, y + h)], '#fff', INK, 1.5)
    s.poly([(x - a, y - h), (x + a, y - h), (x + b, y + h), (x - b, y + h)], BLUE if up else SAND, INK, 1.5, opacity=.35 if up else 1)
    if label:
        s.text(x, y + 6, t['up'] if up else t['down'], bold=up, size=15)


def goal(t, num):
    s = Sheet(700, 210)
    for y, name, row in ((50, t['start'], [False] * N), (150, t['goal'], [True] * N)):
        s.text(20, y + 6, name, at='start', bold=True)
        for k, up in enumerate(row):
            cup(s, 140 + 80 * k, y, up, t)
    for k in range(N):
        s.text(140 + 80 * k, 105, k + 1, GREY, size=15)
    return s


def rows(t, moves, h=62):
    games = play(N, moves)
    s = Sheet(700, h * len(games) + 46)
    s.text(600, 26, t['upright'], size=15)
    for k in range(N):
        s.text(150 + 56 * k, 26, k + 1, GREY, size=15)
    for i, row in enumerate(games):
        y = 64 + h * i
        s.text(16, y + 6, t['start0'] if not i else f"{t['move']} {i}", at='start', size=15)
        for k, up in enumerate(row):
            cup(s, 150 + 56 * k, y, up, t, .9)
            if i < len(moves) and k + 1 in moves[i]:
                s.ring(150 + 56 * k + 2, y, 29, 27, ORANGE, 2, '')
        s.text(600, y + 6, sum(row), bold=True, size=19)
    return s


def kinds(t, num):
    s = Sheet(700, 240)
    for i, (a, b) in enumerate(((False, False), (False, True), (True, True))):
        x = 165 + 210 * i
        for dx, v in ((-32, a), (32, b)):
            cup(s, x + dx, 50, v, t)
            cup(s, x + dx, 148, not v, t)
        s.arrow(x, 76, x, 122, ORANGE, 3)
        s.text(x, 212, t['kinds'][i], bold=True)
    s.text(16, 56, t['before'], at='start', size=15)
    s.text(16, 154, t['after'], at='start', size=15)
    return s


def stones(t, num):
    s = Sheet(700, 190)
    for n in range(8):
        x, even = 60 + 78 * n, n % 2 == 0
        s.add(f'<ellipse cx="{x}" cy="120" rx="30" ry="17" fill="{BLUE if even else SAND}" fill-opacity="{.3 if even else 1}" stroke="{INK}" stroke-width="1.5"{"" if even else chr(32) + "stroke-dasharray=" + chr(34) + "5 4" + chr(34)}/>')
        s.text(x, 126, n, bold=even or n == 7, size=18)
        if even and n < 6:
            s.path(f'M{x + 6} 96Q{x + 78} 20 {x + 146} 92', stroke=BLUE, width=2.5)
            s.poly([(x + 150, 97), (x + 149, 84), (x + 138, 91)], BLUE)
            s.poly([(x + 6, 97), (x + 7, 84), (x + 18, 91)], BLUE)
    s.text(606, 164, t['never'], bold=True, size=15)
    s.text(60, 164, t['start'], size=15)
    return s


def islands(t, num):
    s = Sheet(700, 350)
    for side, words in ((0, t['even']), (1, t['odd'])):
        states = [v for v in ((a, b, c) for a in (False, True) for b in (False, True) for c in (False, True)) if sum(v) % 2 == side]
        cx = 180 + 340 * side
        place = [(cx - 88, 60), (cx + 88, 60), (cx - 88, 250), (cx + 88, 250)]
        for p, q in combinations(place, 2):
            s.line(*p, *q, ORANGE, 2.5)
        for (x, y), state in zip(place, states, strict=True):
            s.rect(x - 62, y - 28, 124, 56, '#fff', INK, 1.5, 9)
            for k, up in enumerate(state):
                cup(s, x - 40 + 38 * k, y, up, t, .72)
        s.text(cx, 318, words, bold=True)
    s.line(350, 20, 350, 330, GREY, 1.5, '5 6')
    return s


def party(t, num):
    s = Sheet(700, 330)
    count, odd = odd_guests(SHAKES)
    place = dict(A=(350, 60), B=(490, 145), C=(430, 275), D=(210, 145), E=(270, 275))
    side = dict(A=1, B=1, C=1, D=-1, E=-1)
    for a, b in SHAKES:
        s.line(*place[a], *place[b], ORANGE, 3)
    for g, name in zip('ABCDE', t['guests'], strict=True):
        x, y = place[g]
        s.dot(x, y, INK, 7)
        d = side[g]
        cup(s, x + d * 45, y, g in odd, t, .95)
        s.text(x + d * 85, y + 6, f'{name}, {count[g]}', at='start' if d > 0 else 'end', bold=g in odd)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


PICTURES = (goal, lambda t, num: rows(t, OLIVER), kinds, stones, islands, party, lambda t, num: rows(t, THREE7), road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
