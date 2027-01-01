"""The seven pictures of D11 5.1, drawn from the tickets of Oliver."""
from math import cos, radians, sin

from sheet import BLUE, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HOOKS, SEVEN, SIX, hook, pairs

WOOD, TEAL = '#b08a5b', '#2f7f6f'
TEXT = {
    'en': dict(bet='The bet', rule=['two of the seven tickets', 'sum or difference', 'ends in 0'], empty='empty', last='last digit', ring='sum 10', alone='alone', hooks='Six hooks', sums='sum', diffs='difference',
               groups='groups', boxes='possible sums', ten='ten tickets', nine='nine tickets',
               road=[('"Two of them must"', 'the sign'), ('What are the things?', 'coats, tickets, groups'), ('What are the boxes?', 'what fits together'),
                     ('Count', 'more things than boxes?'), ('Two in one box', 'but not which two'), ('One thing fewer', 'an example that fails')],
               titles=['A bowl and seven tickets with the numbers 18, 45, 61, 73, 134, 156 and 207, beside them the rule of the bet',
                       'Ten hooks with the labels 0 to 9. Seven of them hold one ticket, and 0, 2 and 9 are empty',
                       'The digits 0 to 9 in a ring. Lines join 1 and 9, 2 and 8, 3 and 7, 4 and 6',
                       'Six hooks with seven tickets. The hook 3 or 7 and the hook 4 or 6 hold two tickets each',
                       'A table of six by six: sums of two different digits from 0 to 5 above the diagonal, differences below it',
                       'Bars: 1023 groups and 936 sums for ten tickets, 511 groups and 846 sums for nine tickets',
                       'Six steps: the sign, the things, the boxes, the count, two in one box, and one thing fewer']),
    'vi': dict(bet='Luật chơi', rule=['hai trong bảy phiếu', 'tổng hoặc hiệu có', 'chữ số cuối là 0'], empty='trống', last='chữ số cuối', ring='tổng bằng 10', alone='một mình', hooks='Sáu móc', sums='tổng', diffs='hiệu',
               groups='số nhóm', boxes='số tổng có thể có', ten='mười phiếu', nine='chín phiếu',
               road=[('"Thế nào cũng có hai"', 'dấu hiệu'), ('Món đồ là gì?', 'áo, phiếu, nhóm phiếu'), ('Hộp là gì?', 'gom thứ hợp nhau'),
                     ('Đếm', 'món có nhiều hơn hộp?'), ('Hai món một hộp', 'nhưng không rõ hai món nào'), ('Bớt đi một món', 'ví dụ bị hỏng')],
               titles=['Một cái tô và bảy tấm phiếu mang số 18, 45, 61, 73, 134, 156 và 207, bên cạnh là luật chơi',
                       'Mười móc ghi từ 0 đến 9. Bảy móc treo mỗi móc một phiếu, các móc 0, 2 và 9 trống',
                       'Các chữ số từ 0 đến 9 xếp vòng tròn. Đoạn thẳng nối 1 với 9, 2 với 8, 3 với 7, 4 với 6',
                       'Sáu móc và bảy phiếu. Móc 3 hoặc 7 và móc 4 hoặc 6 mỗi móc treo hai phiếu',
                       'Bảng sáu hàng sáu cột: phía trên đường chéo là tổng của hai chữ số khác nhau từ 0 đến 5, phía dưới là hiệu',
                       'Các cột ngang: mười phiếu có 1023 nhóm và 936 tổng, chín phiếu có 511 nhóm và 846 tổng',
                       'Sáu bước: dấu hiệu, món đồ, hộp, đếm, hai món chung một hộp, và bớt đi một món']),
}


def ticket(s, x, y, words, fill=SAND, w=62, h=40):
    """A ticket whose middle is at (x, y), with a small hole at its top."""
    s.rect(x - w / 2, y - h / 2, w, h, fill, INK, 1.8, r=7)
    s.text(x, y + 9, words, bold=True, size=17)
    s.add(f'<circle cx="{x}" cy="{y - h / 2 + 7}" r="3" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')


def peg(s, x, y, colour=INK):
    """A coat hook on the wall. Its lowest point is at (x, y + 16)."""
    s.path(f'M{x} {y - 12}V{y + 6}a7 7 0 0 0 14 0v-3', stroke=colour, width=4, extra='stroke-linecap="round"')
    s.dot(x, y - 14, colour, 4.5)


def wall(s, x, y, w, h=34):
    s.rect(x, y, w, h, WOOD, r=5, opacity=.35)


def first(s, t):
    s.path('M70 170h150c0 56-30 78-75 78s-75-22-75-78z', '#8db0cf', INK, 2.5)
    s.rect(60, 160, 170, 14, '#a9c4dc', INK, 2.5, r=7)
    for x, y, turn in ((112, 150, -18), (150, 142, 8), (186, 152, 20)):
        s.add(f'<g transform="rotate({turn} {x} {y})"><rect x="{x - 22}" y="{y - 16}" width="44" height="30" rx="5" fill="{SAND}" stroke="{INK}" stroke-width="1.6"/></g>')
    s.rect(60, 160, 170, 14, '#a9c4dc', INK, 2.5, r=7)
    for k, number in enumerate(SEVEN):
        ticket(s, 300 + 78 * (k % 4) + 39 * (k // 4), 62 + 62 * (k // 4), str(number))
    s.rect(290, 168, 330, 104, '#fff', INK, 1.8, r=9)
    s.text(455, 192, t['bet'], bold=True)
    for k, words in enumerate(t['rule']):
        s.text(455, 214 + 21 * k, words, size=15)


def second(s, t):
    wall(s, 15, 46, 670)
    for d in range(10):
        x = 48 + 67 * d
        s.text(x, 34, d, bold=True, size=18)
        peg(s, x - 7, 64, INK)
        mine = [n for n in SEVEN if n % 10 == d]
        for n in mine:
            ticket(s, x, 112, str(n), w=56)
        if not mine:
            s.text(x, 112, t['empty'], '#666', size=15, italic=True)


def third(s, t):
    cx, cy, r = 350, 165, 108
    at = {d: (cx + r * sin(radians(36 * d)), cy - r * cos(radians(36 * d))) for d in range(10)}
    s.ring(cx, cy, r, colour=PALE, width=2, dash='')
    for a, b in ((d for d in h) for h in HOOKS if len(h) == 2):
        s.line(*at[a], *at[b], BLUE, 5)
    for d, (x, y) in at.items():
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="18" fill="{"#fff" if d % 5 else SAND}" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 6, d, bold=True, size=18)
    s.text(cx, 27, t['alone'], size=15)
    s.text(cx, 313, t['alone'], size=15)
    s.line(520, 165, 556, 165, BLUE, 5)
    s.text(566, 170, t['ring'], at='start', size=15)


def fourth(s, t, lang):
    wall(s, 15, 46, 670)
    word = ' hoặc ' if lang == 'vi' else ' or '
    shared = {hook(a) for a, b in pairs(SEVEN)}
    for k, digits in enumerate(HOOKS):
        x = 75 + 110 * k
        s.text(x, 34, word.join(map(str, digits)), bold=True, size=17)
        peg(s, x - 7, 64)
        mine = [n for n in SEVEN if hook(n) == k]
        for j, n in enumerate(mine):
            ticket(s, x, 112 + 46 * j, str(n), '#f6d9bd' if k in shared else SAND)
        if k in shared:
            s.rect(x - 42, 86, 84, 98, stroke=ORANGE, width=3, r=10)
            s.text(x, 210, f'{mine[0]} + {mine[1]}', size=15)
            s.text(x, 230, f'= {sum(mine)}', size=15, bold=True)
        if not mine:
            s.text(x, 117, t['empty'], '#666', size=15, italic=True)


def fifth(s, t):
    x0, y0, w, h = 196, 58, 52, 34
    for i, n in enumerate(SIX):
        s.text(x0 + w * i + w / 2, y0 - 10, n % 10, bold=True, size=17)
        s.text(x0 - 16, y0 + h * i + 23, n % 10, bold=True, size=17)
        for j, m in enumerate(SIX):
            a, b = n % 10, m % 10
            x, y = x0 + w * j, y0 + h * i
            if i == j:
                s.rect(x + 2, y + 2, w - 4, h - 4, PALE, r=4)
            else:
                s.cell(x + 2, y + 2, w - 4, h - 4, a + b if j > i else a - b, BLUE if j > i else ORANGE, .16)
    s.text(x0 + w * 3, 26, t['last'], size=15)
    s.rect(540, 86, 22, 22, BLUE, r=4, opacity=.16)
    s.text(572, 103, t['sums'], at='start', size=15)
    s.rect(540, 210, 22, 22, ORANGE, r=4, opacity=.16)
    s.text(572, 227, t['diffs'], at='start', size=15)


def sixth(s, t):
    k = .36
    for i, (name, groups, sums) in enumerate(((t['ten'], 1023, 936), (t['nine'], 511, 846))):
        y = 28 + 104 * i
        s.text(128, y + 37, name, at='end', bold=True)
        for j, (length, words, colour) in enumerate(((groups, t['groups'], ORANGE), (sums, t['boxes'], BLUE))):
            s.bar(146, y + 34 * j, k * length, 26, colour, .75)
            s.text(146 + k * length + 10, y + 34 * j + 19, f'{length} {words}' if lang_is_en else f'{words}: {length}', at='start', size=15)
    s.line(146, 14, 146, 210, INK, 2)


def seventh(s, t):
    s.road(t['road'], w=206)


def draw(lang, t, num):
    global lang_is_en
    lang_is_en = lang == 'en'
    for k, (paint, high) in enumerate(((first, 290), (second, 150), (third, 328), (lambda s, t: fourth(s, t, lang), 245), (fifth, 280), (sixth, 226), (seventh, 214))):
        s = Sheet(700, high)
        paint(s, t)
        s.save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
