"""The eight pictures of D11 12.1, drawn from the numbers of sums.py."""
from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MEND, START, TAKE, bad, forward

WOOD, STONE, DARK = '#d9c3a0', '#9aa3a8', '#39485a'
TEXT = {
    'en': dict(
        takes=['one', 'three', 'four'], oliver='Oliver', champion='the champion', alice='Alice', good='good', bad='bad', start='start', then='then', lost='lost', won='won',
        takeone='take 1', takethree='take 3', takefour='take 4', only='the only way', best='this way wins', end='the end', wheel='remainder|by 7', takes_word='take', leaves='leaves', tail='then 1, then 0',
        road=[('The thicket', '169 games'), ('A position', 'what lies there, whose turn'), ('Begin at the end', '0 is bad'), ('Two sentences', 'one mark for each pile'), ('A wheel', 'remainder 0 or 2 is bad'), ('The sign', 'no luck, and it must end')],
        titles=['Twelve pebbles lie on a round table between Oliver, Alice and the champion, and under the table stand the three moves: one, three or four pebbles',
                'The piles 12, 8, 7, 3 and 0 in a row: Oliver takes four, the champion one, Oliver four, the champion three',
                'A tree from 12 to 11, 9 and 8 and from there to nine piles, and the pile 8 is marked in three places',
                'The strip from 0 to 5 twice: from 2 one way leads to the good pile 1, and from 5 a way leads to the bad pile 2',
                'The plan from nine: the champion leaves 8, 6 or 5, Alice answers with 7 or 2, and so on down to 0',
                'The strip from 0 to 14, where the piles 0, 2, 7, 9 and 14 are dark',
                'Seven remainders in a circle, where 0 and 2 are dark and each light one has an arrow to a dark one',
                'The steps of the tale: the thicket, a position, begin at the end, two sentences, a wheel, the sign']),
    'vi': dict(
        takes=['một viên', 'ba viên', 'bốn viên'], oliver='Oliver', champion='nhà vô địch', alice='Alice', good='thắng', bad='thua', start='đầu', then='rồi', lost='thua', won='thắng',
        takeone='lấy 1', takethree='lấy 3', takefour='lấy 4', only='lối duy nhất', best='lối này thắng', end='hết', wheel='số dư khi|chia cho 7', takes_word='lấy', leaves='để lại', tail='rồi 1, rồi 0',
        road=[('Bụi rậm', '169 ván'), ('Thế', 'còn lại gì, đến lượt ai'), ('Bắt đầu từ cuối', '0 là thế thua'), ('Hai câu', 'mỗi đống một dấu'), ('Bánh xe', 'số dư 0 hoặc 2 thì thua'), ('Dấu hiệu', 'không may rủi, phải kết thúc')],
        titles=['Mười hai viên sỏi nằm trên bàn tròn giữa Oliver, Alice và nhà vô địch, phía dưới bàn là ba nước đi: một, ba hoặc bốn viên',
                'Các đống 12, 8, 7, 3 và 0 xếp thành một dãy: Oliver lấy bốn, nhà vô địch lấy một, Oliver lấy bốn, nhà vô địch lấy ba',
                'Một cây đi từ 12 tới 11, 9 và 8, từ đó tới chín đống khác, và đống 8 được đánh dấu ở ba chỗ',
                'Dải giấy từ 0 tới 5 vẽ hai lần: từ 2 có một lối tới thế thắng 1, từ 5 có một lối tới thế thua 2',
                'Kế hoạch từ chín viên: nhà vô địch để lại 8, 6 hoặc 5, Alice đáp lại bằng 7 hoặc 2, cứ thế tới 0',
                'Dải giấy từ 0 tới 14, trong đó các đống 0, 2, 7, 9 và 14 có màu sẫm',
                'Bảy số dư xếp thành vòng tròn, trong đó 0 và 2 có màu sẫm, mỗi ô nhạt có một mũi tên về ô sẫm',
                'Các bước của truyện: bụi rậm, thế, bắt đầu từ cuối, hai câu, bánh xe, dấu hiệu']),
}


def champion(x, y, s=1.0, look=1, arm=-50):
    """The champion: a white suit, a dark bow tie and short hair."""
    a = arm * pi / 180
    hx, hy = 7 + 40 * cos(a), -96 - 40 * sin(a)
    suit, edge = '#fdfcf8', '#77736a'
    return (f'<g transform="translate({x} {y}) scale({s * look} {s})" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M-13 -104C-6 -108 6 -108 13 -104L17 -40L14 -3H4L1 -38L-3 -3H-13L-16 -40Z" fill="{suit}" stroke="{edge}" stroke-width="1.8"/>'
            f'<path d="M4 -106L8 -70L8 -42" fill="none" stroke="{edge}" stroke-width="1.2"/><path d="M7 -98L{hx:.1f} {hy:.1f}" stroke="{edge}" stroke-width="11"/><path d="M7 -98L{hx:.1f} {hy:.1f}" stroke="{suit}" stroke-width="7.5"/>'
            f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="4.8" fill="#d9a27a"/><path d="M-12 -2H-2M5 -2H16" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="1" cy="-121" r="15" fill="#d9a27a"/><path d="M-14 -118C-19 -140 12 -146 16 -126C8 -131 -4 -131 -9 -126C-9 -121 -11 -118 -14 -118Z" fill="#4a4038"/>'
            f'<path d="M1 -106l8 -4v8zM17 -106l-8 -4v8z" fill="{INK}"/><circle cx="6" cy="-122" r="1.7" fill="{INK}"/><circle cx="13" cy="-122" r="1.7" fill="{INK}"/>'
            f'<path d="M5 -114q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4"/></g>')


def stone(s, x, y, r=9, fill=STONE):
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r * .78:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.3"/>')


def heap(s, x, y, n, r=9, fill=STONE):
    """n pebbles in rows, the widest row below. (x, y) is the middle of the bottom row."""
    left, row = n, 0
    wide = next(k for k in range(1, 9) if k * (k + 1) // 2 >= n)
    while left:
        k = min(wide - row, left)
        for i in range(k):
            stone(s, x + (i - (k - 1) / 2) * 2.1 * r, y - row * 1.5 * r, r, fill)
        left -= k
        row += 1


def box(s, x, y, n, t=None, w=42, h=42):
    """One place of the strip: a bad pile is dark and has a ring, a good one is light."""
    dark = bad(n)
    s.rect(x - w / 2, y - h / 2, w, h, DARK if dark else SAND, INK, r=5)
    s.text(x, y + 6, n, '#ffffff' if dark else INK, size=18, bold=True)
    if t:
        s.text(x, y + h / 2 + 19, t['bad'] if dark else t['good'], size=14, bold=dark)


def hop(s, x1, x2, y, high, colour=INK, width=2.2, dash=''):
    """An arrow in an arc over the strip from x1 to x2; it stands on the height y."""
    top = y - high
    s.path(f'M{x1} {y}C{x1} {top} {x2} {top} {x2} {y - 7}', 'none', colour, width, extra=f'stroke-dasharray="{dash}"' if dash else '')
    s.poly([(x2, y), (x2 - 5, y - 10), (x2 + 5, y - 10)], fill=colour)


def table(t, num):
    s = Sheet(700, 318)
    s.add(kit.person('oliver', 74, 190, 1.0, 1, -25), kit.person('alice', 158, 190, 1.0, 1, -25), champion(566, 190, 1.12, -1, -30))
    s.add(f'<ellipse cx="350" cy="160" rx="176" ry="48" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><path d="M174 160v10c0 64 352 64 352 0v-10" fill="#b99b70" stroke="{INK}" stroke-width="2"/><ellipse cx="350" cy="160" rx="176" ry="48" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>')
    heap(s, 350, 178, START, 11)
    for k, x in zip(TAKE, (130, 350, 570), strict=True):
        s.rect(x - 84, 240, 168, 64, '#ffffff', GREY, r=8)
        for i in range(k):
            stone(s, x + (i - (k - 1) / 2) * 24, 260, 10)
        s.text(x, 293, t['takes'][TAKE.index(k)], size=16, bold=True)
    return s


def olivers_game(t, num):
    s = Sheet(700, 172)
    piles, xs = [12, 8, 7, 3, 0], [70, 215, 355, 490, 625]
    for x, n in zip(xs, piles, strict=True):
        if n:
            heap(s, x, 74, n, 9)
        else:
            s.line(x - 30, 82, x + 30, 82, GREY, 2, dash='5 5')
        s.text(x, 114, n, size=22, bold=True)
    for k, (x1, x2) in enumerate(zip(xs, xs[1:], strict=False)):
        who, colour = (t['oliver'], BLUE) if k % 2 == 0 else (t['champion'], ORANGE)
        s.arrow(x1 + 24, 108, x2 - 24, 108, colour, 2.4)
        m = (x1 + x2) / 2
        s.text(m, 140, who, size=15, bold=True)
        s.text(m, 160, f"{t['takes_word']} {piles[k] - piles[k + 1]}", size=15)
    return s


def thicket(t, num):
    s = Sheet(700, 290)
    one, two = forward()
    ends = [44 + 76.5 * i for i in range(9)]
    mids = [ends[1], ends[4], ends[7]]
    for x in mids:
        s.line(350, 52, x, 122, INK, 2)
    for i, x in enumerate(ends):
        s.line(mids[i // 3], 140, x, 212, INK, 2)
        for d in (-16, 0, 16):
            s.line(x, 238, x + d, 272, GREY, 1.4, dash='3 4')

    def knot(x, y, n):
        s.add(f'<circle cx="{x}" cy="{y}" r="20" fill="{ORANGE if n == 8 else "#ffffff"}" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 6, n, '#ffffff' if n == 8 else INK, size=18, bold=True)
    knot(350, 36, START)
    for x, way in zip(mids, one, strict=True):
        knot(x, 130, way[-1])
    for x, way in zip(ends, two, strict=True):
        knot(x, 222, way[-1])
    return s


def marks(t, num):
    s = Sheet(700, 236)
    for left, n, goal, note in ((34, 2, 1, t['only']), (384, 5, 2, t['best'])):
        xs = [left + 24 + 48 * k for k in range(6)]
        for k in TAKE:
            if k <= n:
                hop(s, xs[n], xs[n - k], 148, 40 + 22 * k, ORANGE if n - k == goal else GREY, 3 if n - k == goal else 1.8)
        for k, x in enumerate(xs[:n + 1]):
            box(s, x, 172, k, t)
        s.text(left + 144, 36, note, size=16, bold=True)
    s.line(350, 24, 350, 222, PALE, 2)
    return s


def plan(t, num):
    s = Sheet(700, 430)
    rows = [44, 124, 204, 284, 364]
    names = [t['alice'], t['champion'], t['alice'], t['champion'], t['alice']]
    for y, name in zip(rows, names, strict=True):
        s.text(12, y - 3, name, at='start', size=15, bold=True)
        s.text(12, y + 16, t['leaves'], GREY, at='start', size=14)

    def go(a, b, ya, yb, k, colour):
        s.arrow(a, ya + 24, b + (a - b) * .06, yb - 24, colour, 2.2)
        m, h = a + (b - a) * .5, (ya + yb) / 2
        s.add(f'<circle cx="{m:.1f}" cy="{h:.1f}" r="10" fill="#ffffff"/>')
        s.text(m, h + 5, k, size=14)
    for k, x in zip(TAKE, (300, 490, 620), strict=True):
        go(430, x, rows[0], rows[1], k, ORANGE)
        rest = 9 - k
        go(x, x, rows[1], rows[2], MEND[rest % 7], BLUE)
        answer = rest - MEND[rest % 7]
        if answer == 7:
            for j, u in zip(TAKE, (180, 300, 400), strict=True):
                go(x, u, rows[2], rows[3], j, ORANGE)
                mend = 7 - j if 7 - j in TAKE else MEND[7 - j]   # with 3 or 4 left she takes them all
                go(u, u, rows[3], rows[4], mend, BLUE)
                box(s, u, rows[3], 7 - j)
                box(s, u, rows[4], 7 - j - mend)
        box(s, x, rows[1], rest)
        box(s, x, rows[2], answer)
    box(s, 430, rows[0], 9)
    for x in (490, 620):   # from 2 there is one move, and then Alice takes the last one
        go(x, x, rows[2], rows[3], 1, ORANGE)
        go(x, x, rows[3], rows[4], 1, BLUE)
        box(s, x, rows[3], 1)
        box(s, x, rows[4], 0)
    s.text(180, 410, t['tail'], size=14)
    return s


def strip(t, num):
    s = Sheet(700, 130)
    for n in range(15):
        box(s, 28 + 46 * n, 50, n, t, 42, 48)
    s.size(28, 114, 28 + 46 * 7, 114)
    s.size(28 + 46 * 7, 114, 28 + 46 * 14, 114)
    for m in (3.5, 10.5):
        s.rect(28 + 46 * m - 14, 104, 28, 20, '#ffffff')
        s.text(28 + 46 * m, 120, '7', size=16, bold=True)
    return s


def wheel(t, num):
    s = Sheet(700, 370)
    cx, cy, r = 350, 190, 142
    at = [(cx + r * sin(2 * pi * k / 7), cy - r * cos(2 * pi * k / 7)) for k in range(7)]
    for a, k in MEND.items():
        b = (a - k) % 7
        (x1, y1), (x2, y2) = at[a], at[b]
        d = hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        s.arrow(x1 + 29 * ux, y1 + 29 * uy, x2 - 30 * ux, y2 - 30 * uy, BLUE, 2.6)
    for n, (x, y) in enumerate(at):
        dark = n in (0, 2)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="26" fill="{DARK if dark else SAND}" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 7, n, '#ffffff' if dark else INK, size=21, bold=True)
        ox, oy = cx + (r + 74) * sin(2 * pi * n / 7), cy - (r + 44) * cos(2 * pi * n / 7)
        word = t['bad'] if dark else f"{t['takes_word']} {MEND[n]}"
        s.text(ox + (62 if n == 0 else 0), oy + (34 if n == 0 else 6), word, size=16, bold=True)
    for i, part in enumerate(t['wheel'].split('|')):
        s.text(92, 40 + 20 * i, part, size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [table, olivers_game, thicket, marks, plan, strip, wheel, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
