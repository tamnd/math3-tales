"""The pictures of the workshop of D1 Chapter 6, drawn from the plate, the coins and the boards of sums.py."""
from math import cos, pi, sin

from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import ORDERS, mix, plate, tower

LONG, WARM = '#a9c6e4', '#f0b98a'
COIN = {1: ORANGE, 2: '#7fa8cc', 3: '#d8cfbd'}
# The dots on the rim, in degrees. For five dots no three lines meet inside.
RIM = {2: (200, 340), 3: (90, 210, 330), 4: (50, 130, 225, 318), 5: (90, 162, 234, 306, 18)}
TEXT = {
    'en': dict(
        dots='dots', pieces='pieces', start='start', coin={1: 'small', 2: 'middle', 3: 'large'}, place='place', twos='b times', ones='c times', total='sum', board='board B', cloth='cloth',
        left='start', right='goal', no='not allowed',
        titles=['Four round sheets with 2, 3, 4 and 5 dots on the rim and all lines between them: 2, 4, 8 and 16 pieces',
                'Eight pictures: the start and the seven moves of three coins: small, middle, small, large, small, middle, small',
                'Board B begins with 4 and 2, and a cloth hides the places 3 to 5. With b = 1 and c = 0 the sum is 2, 4, 8, 16, 32',
                'Three posts in a line. Arrows go between neighbouring posts, and the arrow from the left post to the right one is crossed out',
                'A washing line between two houses with pegs and the numbers 1, 1, 2, 3, 5, 8. It goes on behind the second house']),
    'vi': dict(
        dots='điểm', pieces='mảnh', start='lúc đầu', coin={1: 'nhỏ', 2: 'vừa', 3: 'to'}, place='chỗ thứ', twos='b lần', ones='c lần', total='tổng', board='bảng B', cloth='vải che',
        left='xuất phát', right='đích', no='không được',
        titles=['Bốn hình tròn có 2, 3, 4 và 5 điểm trên vòng tròn và mọi đoạn thẳng nối chúng: 2, 4, 8 và 16 mảnh',
                'Tám hình: lúc đầu và bảy lần chuyển ba đồng xu: nhỏ, vừa, nhỏ, to, nhỏ, vừa, nhỏ',
                'Bảng B bắt đầu bằng 4 và 2, vải che các chỗ từ 3 đến 5. Với b = 1 và c = 0, tổng là 2, 4, 8, 16, 32',
                'Ba cọc thẳng hàng. Mũi tên nối các cọc cạnh nhau, còn mũi tên từ cọc trái sang cọc phải bị gạch chéo',
                'Sợi dây phơi giữa hai ngôi nhà, có kẹp mang các số 1, 1, 2, 3, 5, 8. Sợi dây chạy tiếp ra sau ngôi nhà thứ hai']),
}


def plates(t, num):
    s = Sheet(700, 232)
    for i, n in enumerate(range(2, 6)):
        x, y, r = 92 + i * 172, 92, 74
        dots = [(x + r * cos(a * pi / 180), y - r * sin(a * pi / 180)) for a in RIM[n]]
        s.dot(x, y, SAND, r)
        s.ring(x, y, r, colour=INK, width=2, dash=None)
        for a in range(n):
            for b in range(a):
                s.line(*dots[a], *dots[b], INK, 1.8)
        for p in dots:
            s.dot(*p, ORANGE, 6)
        s.text(x, 196, f"{n} {t['dots']}")
        s.text(x, 220, f"{plate(range(n))[2]} {t['pieces']}", bold=True)
    return s


def coins(t, num):
    s = Sheet(700, 292)
    moves, seen = tower(3)
    for i, piles in enumerate([[(3, 2, 1), (), ()]] + seen):
        x, y = 20 + (i % 4) * 170, 92 + (i // 4) * 142
        # The way ends on the second square here, so the small coin goes from 1 to 2 to 3 to 1.
        for j, pile in enumerate((piles[0], piles[2], piles[1])):
            s.line(x + j * 52, y, x + j * 52 + 46, y, INK, 3)
            for h, c in enumerate(pile):
                w = 6 + 12 * c
                s.rect(x + j * 52 + 23 - w / 2, y - 18 * (h + 1), w, 15, COIN[c], INK, 1.4, r=3)
        s.text(x + 75, y + 28, t['start'] if i == 0 else f"{i}: {t['coin'][moves[i - 1][0]]}", bold=i > 0)
    return s


def boards(t, num):
    s = Sheet(700, 272)
    rows = ((f"{t['twos']} 2ⁿ", mix(1, 0), SAND), (f"{t['ones']} (−1)ⁿ", mix(0, 0), SAND), (t['total'], mix(1, 0), LONG), (t['board'], ORDERS['B'], WARM))
    s.text(168, 30, t['place'], at='end')
    for i in range(5):
        s.text(235 + i * 92, 30, str(i + 1))
    for r, (name, values, fill) in enumerate(rows):
        y = 44 + r * 54 + (10 if r == 3 else 0)
        s.text(168, y + 28, name, at='end', bold=r > 1)
        for i, v in enumerate(values):
            if r == 3 and i > 1:
                continue
            s.rect(194 + i * 92, y, 82, 42, fill, INK, 1.5, r=5)
            s.text(235 + i * 92, y + 28, str(v), size=20, bold=r > 1)
    s.rect(376, 212, 270, 48, GREY, None, r=8)
    s.text(511, 242, t['cloth'], colour='#ffffff', bold=True)
    return s


def posts(t, num):
    s = Sheet(700, 236)
    for i in range(3):
        x = 130 + i * 220
        s.line(x, 96, x, 196, INK, 6)
        s.line(x - 70, 196, x + 70, 196, INK, 5)
    for h, w in enumerate((110, 78, 46)):
        s.rect(130 - w / 2, 172 - h * 24, w, 21, (LONG, WARM, SAND)[h], INK, 1.5, r=5)
    for x in (130, 350):
        s.arrow(x + 82, 140, x + 146, 140, INK)
        s.arrow(x + 146, 164, x + 82, 164, INK)
    s.curve([(130 + 440 * i / 40, 80 - 200 * (i / 40) * (1 - i / 40)) for i in range(41)], GREY, 2.5)
    s.line(338, 18, 362, 42, ORANGE, 4)
    s.line(338, 42, 362, 18, ORANGE, 4)
    s.text(384, 24, t['no'], at='start')
    s.text(130, 224, t['left'])
    s.text(570, 224, t['right'])
    return s


def washing(t, num):
    s = Sheet(700, 236)
    s.line(96, 70, 700, 58, INK, 2.5)
    for i, v in enumerate((1, 1, 2, 3, 5, 8)):
        x = 150 + i * 68
        y = 70 - 12 * (x - 96) / 604
        s.rect(x - 8, y - 10, 16, 44, WARM, INK, 1.5, r=4)
        s.text(x, y + 62, str(v), size=22, bold=True)
    for x in (0, 566):
        s.rect(x, 20, 96, 190, SAND, INK, 2)
        for y in (44, 124):
            s.rect(x + 32, y, 32, 40, LONG, INK, 1.5)
    s.line(662, 59, 700, 58, INK, 2.5)
    s.line(0, 210, 700, 210, INK, 3)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((plates, coins, boards, posts, washing)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
