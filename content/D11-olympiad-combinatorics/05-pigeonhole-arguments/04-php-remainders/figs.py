"""The nine pictures of D11 5.4, drawn from the tickets of sums.py."""
from itertools import combinations

from sheet import BLUE, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FOUR, LADY, MAN, SEVEN, good, pairs, saucers

THIRD = '#f6d9bd'
TEXT = {
    'en': dict(rule=['take exactly three', 'their sum must be', 'divisible by 3'], one='left over', box='{} left over', right='the box Oliver needs', wrong='the fullest box', rest=['the rests', 'together'], remainder='remainder {}', empty='empty',
               ask='Is a saucer empty?', yes='yes', no='no', five=['five tickets in two saucers:', 'one has at least three'], each=['one ticket from', 'each saucer'], three=['r + r + r = 3r'], sums='the four sums', left='{} left over', half='half', pair='pair', total='8 + 14 + 17 + 33 = 72 = 4 · 18',
               road=[('Three out of five', 'sum divisible by 3?'), ('Ten sums as things', 'fail: wrong box is full'), ('Only the remainder', '104 counts as a 2'),
                     ('Three saucers', 'tickets are the things'), ('One empty, or none', 'three alike, or 0 + 1 + 2'), ('Pairs of pairs', 'seven tickets for the 4')],
               titles=['Five tickets with the numbers 25, 47, 64, 82 and 104, and the rule for paying',
                       'Three boxes with the ten choices of three tickets. Box 0 holds one, box 1 holds six, box 2 holds three',
                       'The numbers 25, 64 and 82 as rows of threes with one left over each, and the three rests together',
                       'Saucer 0 is empty, saucer 1 holds 25, 64 and 82, saucer 2 holds 47 and 104',
                       'Saucer 0 holds 30, saucer 1 holds 16 and 82, saucer 2 holds 47 and 59. One ticket of each is marked',
                       'The question whether a saucer is empty, with a door for yes and a door for no',
                       'Saucer 0 holds 30 and 51, saucer 1 holds 64 and 82, saucer 2 is empty. Below stand the four sums',
                       'Seven tickets, the pairs 16, 22 and 50, their halves 8, 11 and 25, and the sum 72',
                       'Six steps from ten sums to the pairs of pairs']),
    'vi': dict(rule=['lấy đúng ba tấm', 'tổng của chúng phải', 'chia hết cho 3'], one='còn thừa', box='còn thừa {}', right='hộp Oliver cần', wrong='hộp đầy nhất', rest=['các phần', 'thừa ghép lại'], remainder='số dư {}', empty='trống',
               ask='Có đĩa nào trống không?', yes='có', no='không', five=['năm tấm trong hai đĩa:', 'một đĩa có ít nhất ba'], each=['mỗi đĩa', 'lấy một tấm'], three=['r + r + r = 3r'], sums='bốn tổng', left='còn thừa {}', half='một nửa', pair='cặp', total='8 + 14 + 17 + 33 = 72 = 4 · 18',
               road=[('Năm tấm lấy ba', 'tổng chia hết cho 3?'), ('Mười tổng làm đồ vật', 'hỏng: đầy nhầm hộp'), ('Chỉ cần số dư', 'tấm 104 giá là 2'),
                     ('Ba cái đĩa', 'đồ vật là tấm phiếu'), ('Trống hay không trống', 'ba tấm giống nhau, 0 + 1 + 2'), ('Ghép cặp các cặp', 'bảy tấm cho số 4')],
               titles=['Năm tấm phiếu 25, 47, 64, 82 và 104 cùng quy tắc trả phiếu',
                       'Ba hộp chứa mười cách chọn ba tấm phiếu. Hộp 0 có một, hộp 1 có sáu, hộp 2 có ba',
                       'Các số 25, 64 và 82 xếp thành hàng những đoạn ba, mỗi số thừa 1, và ba phần thừa ghép lại',
                       'Đĩa 0 trống, đĩa 1 có 25, 64 và 82, đĩa 2 có 47 và 104',
                       'Đĩa 0 có 30, đĩa 1 có 16 và 82, đĩa 2 có 47 và 59. Mỗi đĩa có một tấm được đánh dấu',
                       'Câu hỏi có đĩa nào trống không, với một cửa cho có và một cửa cho không',
                       'Đĩa 0 có 30 và 51, đĩa 1 có 64 và 82, đĩa 2 trống. Bên dưới là bốn tổng',
                       'Bảy tấm phiếu, các cặp 16, 22 và 50, một nửa của chúng là 8, 11 và 25, và tổng 72',
                       'Sáu bước từ mười phép cộng đến việc ghép cặp các cặp']),
}


def ticket(s, x, y, words, fill=SAND, w=58, h=34, width=2):
    s.rect(x - w / 2, y - h / 2, w, h, fill, INK, width, 4)
    s.text(x, y + 6, words, bold=True, size=17)


def saucer(s, x, y, rx, ry, name, tickets, marked=(), empty=''):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx - 13}" ry="{ry - 11}" fill="none" stroke="{PALE}" stroke-width="2"/>')
    s.text(x, y - ry - 12, name, bold=True)
    places = {0: [], 1: [(0, 0)], 2: [(-33, 0), (33, 0)], 3: [(-33, -20), (33, -20), (0, 22)]}[len(tickets)]
    for n, (dx, dy) in zip(tickets, places, strict=False):
        ticket(s, x + dx, y + dy, n, THIRD if n in marked else SAND, width=3.5 if n in marked else 2)
    if not tickets:
        s.text(x, y + 5, empty, '#666', italic=True)


def first(s, t):
    for k, n in enumerate(MAN):
        ticket(s, 75 + 86 * k, 70, n, w=70, h=44)
    for k, words in enumerate(t['rule']):
        s.text(570, 50 + 25 * k, words, bold=k == 0)


def second(s, t):
    choices = list(combinations(MAN, 3))
    for r in range(3):
        x = 15 + 230 * r
        mine = [c for c in choices if sum(c) % 3 == r]
        s.text(x + 105, 28, t['box'].format(r), bold=True)
        s.rect(x, 42, 210, 176, '#fff', ORANGE if r == 0 else INK, 4 if r == 0 else 2, 6)
        for k, c in enumerate(mine):
            s.text(x + 105, 68 + 27 * k, ' + '.join(map(str, c)) + f' = {sum(c)}', size=15)
    s.text(120, 244, t['right'], ORANGE, size=15, bold=True)
    s.text(350, 244, t['wrong'], size=15, bold=True)


def third(s, t):
    u = 5.6
    for k, n in enumerate((25, 64, 82)):
        y = 24 + 46 * k
        s.text(48, y + 18, n, at='end', bold=True, size=18)
        for j in range(n // 3):
            s.rect(62 + 3 * u * j, y, 3 * u - 1.5, 26, BLUE, r=1, opacity=.35)
        s.rect(62 + 3 * u * (n // 3), y, 2.2 * u, 26, ORANGE, INK, 1.5, 1)
    s.text(590, 66, t['rest'][0], size=15)
    s.text(590, 86, t['rest'][1], size=15)
    for k in range(3):
        s.rect(570 + 2.2 * u * k, 100, 2.2 * u, 26, ORANGE, INK, 1.5, 1)


def three_saucers(s, t, tickets, marked=(), y=104):
    for r, mine in enumerate(saucers(tickets)):
        saucer(s, 120 + 230 * r, y, 102, 62, t['remainder'].format(r), mine, marked, t['empty'])


def fourth(s, t):
    three_saucers(s, t, MAN, (25, 64, 82))
    s.text(350, 194, '25 + 64 + 82 = 171 = 3 · 57', bold=True)


def fifth(s, t):
    three_saucers(s, t, LADY, (30, 16, 47))
    s.text(350, 194, '30 + 16 + 47 = 93 = 3 · 31', bold=True)


def sixth(s, t):
    s.rect(215, 12, 270, 42, SAND, INK, 2, 8)
    s.text(350, 39, t['ask'], bold=True, size=17)
    for x, word, lines, end in ((175, t['yes'], t['five'], 'r + r + r = 3r'), (525, t['no'], t['each'], '0 + 1 + 2 = 3')):
        s.arrow(350 + (-60 if x < 350 else 60), 54, x, 96, INK)
        s.text(x + (22 if x < 350 else -22), 78, word, bold=True, at='end' if x < 350 else 'start')
        s.rect(x - 155, 98, 310, 170, '#fff', INK, 2, 6)
        for k, words in enumerate(lines):
            s.text(x, 124 + 21 * k, words, size=15)
        s.text(x, 255, end, bold=True, size=17)
    full = ((70, 0), (175, 3), (280, 2)), ((420, 1), (525, 1), (630, 3))
    for side, group in enumerate(full):
        for x, count in group:
            s.add(f'<ellipse cx="{x}" cy="195" rx="44" ry="30" fill="#fff" stroke="{INK}" stroke-width="2"/>')
            for dx, dy in {0: [], 1: [(0, 0)], 2: [(-14, 0), (14, 0)], 3: [(-16, 8), (16, 8), (0, -12)]}[count]:
                mark = (side == 0 and count == 3) or (side == 1 and (count == 1 or dy < 0))
                s.rect(x + dx - 11, 195 + dy - 7, 22, 14, ORANGE if mark else SAND, INK, 2.5 if mark else 1.5, 2)


def seventh(s, t):
    three_saucers(s, t, FOUR)
    for k, c in enumerate(combinations(FOUR, 3)):
        x, y = 190 + 330 * (k % 2), 198 + 28 * (k // 2)
        s.text(x, y, ' + '.join(map(str, c)) + f' = {sum(c)}', size=15)
        s.text(x + 82, y, t['left'].format(sum(c) % 3), ORANGE, 'start', 15, True)


def eighth(s, t):
    found = pairs(SEVEN)
    place = {n: 70 + 93 * k for k, n in enumerate([5, 11, 8, 14, 17, 33, 26])}
    used = good([sum(p) // 2 for p in found], 2)[0]
    for a, b in found:
        x, half = (place[a] + place[b]) / 2, (a + b) // 2
        for n in (a, b):
            s.line(place[n], 47, x, 88, INK, 2)
        s.rect(x - 52, 88, 104, 32, '#fff', INK, 2, 6)
        s.text(x, 110, f'{a} + {b} = {a + b}', size=14)
        s.line(x, 120, x, 148, INK, 2)
        s.rect(x - 52, 148, 104, 32, THIRD if half in used else '#fff', INK, 3.5 if half in used else 2, 6)
        s.text(x, 170, f'{t["half"]}: {half}', size=15, bold=half in used)
        if half in used:
            s.line(x, 182, 395, 212, INK, 2)
    for n, x in place.items():
        ticket(s, x, 30, n, PALE if n == 26 else SAND)
    s.rect(330, 212, 130, 32, THIRD, INK, 3.5, 6)
    s.text(395, 234, '11 + 25 = 36', bold=True)
    s.text(395, 272, t['total'], bold=True)


def ninth(s, t):
    s.road(t['road'], w=206)


def draw(lang, t, num):
    for k, (paint, high) in enumerate(((first, 130), (second, 256), (third, 160), (fourth, 210), (fifth, 210), (sixth, 282), (seventh, 242), (eighth, 286), (ninth, 214))):
        s = Sheet(700, high)
        paint(s, t)
        s.save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
