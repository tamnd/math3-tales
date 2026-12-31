"""The five pictures of the D1 7 workshop. All cards, throws and rounds come from sums.py."""
import sys
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EVENING, GOAL, LOWER, OLIVER, SUIT, UPPER, expected, times

sys.path.append(str(Path(__file__).parents[1]))
from washing import washing

GREEN, WOOD, GOLD = '#398d76', '#d8b98a', '#e9c65a'
CREW = (('Ada', '#7fb0e0', '#7b4b2a'), ('Ben', '#e3b62f', '#26211f'), ('Cora', '#8cc5a2', '#a8492e'), ('Dirk', '#e79a86', '#d9b25a'))
TEXT = {
    'en': dict(
        step='step', cards='cards', stays='stays', first="Oliver's die", second='the second die', more='4 or more', four='four slips', many='thirteen slips',
        expected='expected', evening='one evening', under='slips that lie right',
        titles=['Two strips of three boxes. The upper one, 3, 1, 2, stays, and the lower one, 1, 1, 2, moves one box to the right in each of the five steps',
                'A line with the cards 28, 15, 2. The digits 8, 7, 3 stay, a 2 goes from peg 0 to peg 1 and a 1 from peg 1 to peg 2',
                'The faces 1, 2, 2, 3, 3, 4, six empty faces, and outlines of height 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 over the sums 2 to 12',
                'Rounds with 0, 1, 2, 3, 4 or more right slips. Four slips: 12, 15, 10, 0, 3. Thirteen slips: 18, 8, 10, 2, 2',
                'Ada, Ben, Cora and Dirk on the pier, and in front of it four like rowing boats']),
    'vi': dict(
        step='bước', cards='thẻ', stays='giữ lại', first='con của Oliver', second='con thứ hai', more='≥ 4', four='bốn lá thăm', many='mười ba lá thăm',
        expected='dự đoán', evening='một buổi tối', under='số lá đúng chỗ',
        titles=['Hai dải giấy ba ô. Dải trên 3, 1, 2 nằm yên, dải dưới 1, 1, 2 đi sang phải một ô ở mỗi bước trong năm bước',
                'Một sợi dây có các thẻ 28, 15, 2. Các chữ số 8, 7, 3 giữ lại, số 2 đi từ kẹp số 0 sang kẹp số 1, số 1 đi từ kẹp số 1 sang kẹp số 2',
                'Các mặt 1, 2, 2, 3, 3, 4, sáu mặt còn trống, và các khung cao 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 trên các tổng từ 2 đến 12',
                'Số lượt có 0, 1, 2, 3, từ 4 lá đúng chỗ trở lên. Bốn lá thăm: 12, 15, 10, 0, 3. Mười ba lá thăm: 18, 8, 10, 2, 2',
                'Ada, Ben, Cora và Dirk trên cầu tàu, trước mặt là bốn chiếc thuyền chèo giống nhau']),
}


def strips(t, num):
    s, b = Sheet(700, 312), 29
    for k in range(5):
        x, y = (14 + k * 230, 10) if k < 3 else (129 + (k - 3) * 230, 164)
        s.rect(x, y, 212, 138, SAND, None, 0, 8)
        s.text(x + 106, y + 23, f'{t["step"]} {k + 1}', bold=True, size=15)
        left = x + 106 - 3.5 * b
        both_ = [c for c in range(2, 5) if k <= c < k + 3]
        for c in both_:
            s.rect(left + c * b - 1, y + 34, b + 2, 92, GOLD, None, 0, 3, .55)
        for i in range(3):
            s.cell(left + (2 + i) * b, y + 42, b, 34, UPPER[i], BLUE, .16, bold=2 + i in both_)
            s.cell(left + (k + i) * b, y + 84, b, 34, LOWER[2 - i], ORANGE, .2, bold=k + i in both_)
    return s


def carrying(t, num):
    s, cards = Sheet(700, 216), times([4, 1], [7, 2])
    at = washing(s, 210, 46, cards, 160, name=t['cards'], w=54, mist=False)
    s.text(158, 178, t['stays'], at='end', bold=True)
    send = 0
    for k, card in enumerate(cards):
        total, x = card + send, at(k)
        s.arrow(x, 94, x, 150, GREY, 2, head=9)
        s.cell(x - 22, 154, 44, 36, total % 10, GREEN, .25, bold=True)
        send = total // 10
        if send:
            s.arrow(x + 12, 128, x + 126, 80, ORANGE, 2.4, head=10)
            s.text(x + 72, 132, f'+ {send}', ORANGE, bold=True)
    return s


def dice(t, num):
    s = Sheet(700, 330)
    for y, name, faces in ((14, t['first'], OLIVER), (62, t['second'], '??????')):
        s.text(190, y + 25, name, at='end', bold=True)
        for k, face in enumerate(faces):
            s.rect(214 + k * 50, y, 38, 38, '#fff', INK, 1.6, 7)
            s.text(233 + k * 50, y + 26, face, GREY if face == '?' else INK, size=19, bold=True)
    base, u = 296, 28
    s.line(70, base, 640, base, INK, 1.6)
    for k, n in enumerate(GOAL):
        x = 84 + k * 50
        s.rect(x, base - n * u, 40, n * u, PALE, None, 0, 0, .25)
        s.poly([(x, base), (x, base - n * u), (x + 40, base - n * u), (x + 40, base)], 'none', INK, 2.2)
        s.text(x + 20, base - n * u - 7, n, size=14)
        s.text(x + 20, base + 21, k + 2, bold=True)
    return s


def rounds(t, num):
    s, base, u = Sheet(700, 308), 236, 9.4
    for j, (n, found, name) in enumerate(((4, EVENING, t['four']), (13, SUIT, t['many']))):
        x0 = 24 + j * 340
        s.text(x0 + 156, 24, name, bold=True)
        s.line(x0, base, x0 + 312, base, INK, 1.6)
        hope = [expected(n, k) for k in range(4)]
        for k, (h, f) in enumerate(zip([*hope, 40 - sum(hope)], [*found[:4], sum(found[4:])], strict=True)):
            x = x0 + 10 + k * 61
            s.rect(x + 7, base - f * u, 34, f * u, BLUE, None, 0, 0, .55)
            if h:
                s.poly([(x, base), (x, base - h * u), (x + 48, base - h * u), (x + 48, base)], 'none', ORANGE, 2.4)
            s.text(x + 24, base - f * u + (15 if f and h >= f else -7), f, bold=True)
            s.text(x + 24, base + 20, t['more'] if k == 4 else k, size=15)
        s.text(x0 + 156, base + 42, t['under'], size=14)
    s.rect(236, 290, 16, 11, 'none', ORANGE, 2.2)
    s.text(259, 301, t['expected'], at='start', size=14)
    s.rect(372, 290, 16, 11, BLUE, None, 0, 0, .55)
    s.text(395, 301, t['evening'], at='start', size=14)
    return s


def boat(s, x, y):
    s.path(f'M{x - 62} {y}C{x - 48} {y + 34} {x + 44} {y + 34} {x + 62} {y - 4}Z', WOOD, INK, 1.8)
    for dx in (-24, 12):
        s.line(x + dx, y + 1, x + dx + 12, y + 1, INK, 4)
    s.line(x - 12, y - 14, x + 30, y + 36, '#8a6a40', 4)
    s.path(f'M{x + 26} {y + 28}l14 14l-6 6l-14 -14Z', '#8a6a40', INK, 1)


def pier(t, num):
    s = Sheet(700, 306)
    s.rect(0, 180, 700, 126, '#dbe8ee')
    for x in (70, 250, 430, 610):
        s.rect(x, 172, 14, 52, '#8a6a40', INK, 1.2)
    s.rect(30, 160, 640, 16, WOOD, INK, 1.4, 2)
    for k, (name, coat, hair) in enumerate(CREW):
        x = 140 + k * 140
        s.add(person(('clara' if name in ('Ada', 'Cora') else 'edmund', dict(coat=coat, hair=hair)), x, 160, .92, 1 if k < 2 else -1))
        s.text(x, 24, name, bold=True)
    for k in range(4):
        boat(s, 100 + k * 166, 244)
    for x, y in ((40, 292), (190, 214), (356, 214), (522, 214), (300, 296), (640, 294)):
        s.path(f'M{x} {y}q8 -5 16 0q8 5 16 0', 'none', '#7fa6b8', 1.8)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((strips, carrying, dice, rounds, pier), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
