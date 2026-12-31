"""The five pictures of the workshop of D1 11, drawn from the data in sums.py."""
from math import cos, pi, sin

from sheet import INK, ORANGE, SAND, Sheet, both
from sums import HOUSE, PRICE, STICKS

GOLD, WOOD, PEA, PICK = '#f6c945', '#cfc4ae', '#a9c77e', '#b98a4a'
NET = ['AB', 'BE', 'DE', 'EF', 'CF', 'FG']
AT = dict(A=(60, 50), B=(230, 40), C=(420, 40), D=(90, 190), E=(270, 180), F=(410, 170), G=(580, 110))
MAP = dict(P=(60, 62), Q=(230, 44), R=(430, 50), S=(120, 212), T=(290, 156), U=(470, 170), V=(330, 270), W=(640, 96))
TABLE = {1: (30, 34), 2: (92, 28), 3: (178, 42), 4: (46, 100), 5: (118, 166), 6: (114, 92), 7: (188, 138), 8: (46, 168)}
TEXT = {
    'en': dict(
        after='toothpicks: {}',
        titles=['Eight peas after one, three and five toothpicks. In the last picture three parts are left',
                'The map with the islands P to W and thirteen bridges with prices from 2 to 15',
                'The islands 1 to 6 round a circle without cables, and beside them four empty places',
                'Five islands like a house: the roof A over B and C, and D and E at the bottom',
                'The net of the seven islands. The cables from Arn to Bor and from Dun to Eld are orange']),
    'vi': dict(
        after='số que tăm: {}',
        titles=['Tám hạt đậu sau một, ba và năm que tăm. Ở hình cuối còn ba mảng',
                'Bản đồ với các đảo từ P đến W và mười ba chiếc cầu giá từ 2 đến 15',
                'Các đảo từ 1 đến 6 quanh một đường tròn, chưa có cáp, bên cạnh là bốn chỗ trống',
                'Năm hòn đảo thành hình ngôi nhà: nóc A ở trên B và C, D và E ở dưới cùng',
                'Tấm lưới của bảy hòn đảo. Cáp từ Arn đến Bor và từ Dun đến Eld màu cam']),
}


def isle(s, x, y, word='', fill=GOLD, r=16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
    if word:
        s.text(x, y + 5.5, word, bold=True)


def peas(t, num):
    s = Sheet(700, 246)
    for i, k in enumerate((1, 3, 5)):
        x = 8 + 232 * i
        s.rect(x, 8, 220, 230, SAND, r=9)
        for a, b in STICKS[:k]:
            s.line(x + TABLE[a][0], 10 + TABLE[a][1], x + TABLE[b][0], 10 + TABLE[b][1], PICK, 4)
        for px, py in TABLE.values():
            isle(s, x + px, 10 + py, fill=PEA, r=11)
        s.text(x + 110, 226, t['after'].format(k), bold=True)
    return s


def new_map(t, num):
    s = Sheet(700, 300)
    for a, b in PRICE:
        s.line(*MAP[a], *MAP[b], WOOD, 9)
    for (a, b), p in PRICE.items():
        x, y = (MAP[a][0] + MAP[b][0]) / 2, (MAP[a][1] + MAP[b][1]) / 2
        s.rect(x - 14, y - 12, 28, 24, '#fff', r=6)
        s.text(x, y + 6, str(p), bold=True)
    for v in MAP:
        isle(s, *MAP[v], v)
    return s


def telegram(t, num):
    s = Sheet(700, 230)
    for v in range(1, 7):
        isle(s, 190 + 86 * sin(pi * (v - 1) / 3), 115 - 86 * cos(pi * (v - 1) / 3), str(v))
    for i in range(4):
        s.rect(390 + 62 * i, 88, 52, 54, SAND, r=6)
        s.line(402 + 62 * i, 128, 430 + 62 * i, 128, INK, 2)
    return s


def house(t, num):
    s = Sheet(700, 250)
    p = dict(A=(350, 34), B=(270, 110), C=(430, 110), D=(270, 214), E=(430, 214))
    for a, b in HOUSE:
        s.line(*p[a], *p[b], ORANGE if a + b == 'BC' else WOOD, 9)
    for v in p:
        isle(s, *p[v], v)
    return s


def dance(t, num):
    s = Sheet(700, 240)
    p = {v: (a + 30, b + 6) for v, (a, b) in AT.items()}
    for a, b in NET:
        pair = a + b in ('AB', 'DE')
        s.line(*p[a], *p[b], ORANGE if pair else INK, 7 if pair else 3)
    for v in p:
        isle(s, *p[v], v)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip([peas, new_map, telegram, house, dance], t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
