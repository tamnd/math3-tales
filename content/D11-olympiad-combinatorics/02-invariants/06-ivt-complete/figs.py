"""The six pictures of D11 2.6, drawn from the lamps of sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ALONE, START, SWEEP, N, after, colours, sweep

TEXT = {
    'en': dict(
        letters='RYB', lever='lever', start='start', lit='lit', dark='dark', count=['red', 'yellow', 'blue'], wish='wish',
        families=['yellow is different', 'red is different', 'blue is different', 'all alike'], each='1,024 pictures', here='over the door',
        road=[('One dark lamp', 'it wanders to 11'), ('Lit lamps', 'the count is silent'), ('Three colours', 'one of each per lever'),
              ('Eleven', 'twelve never come'), ('Left to right', 'all the colours allow'), ('Count both', '1,024 and 1,024')],
        titles=['Twelve lamps in a row, number 5 is dark. Below are ten levers, each under three neighbouring lamps',
                'Five rows of twelve lamps. Dark are 5, then 6 and 7, then 8, then 9 and 10, then 11',
                'Twelve lamps with the letters R, Y, B in turn. Lever 6 works on the lamps 6, 7 and 8, which are blue, red and yellow',
                'Seven rows. The levers 1, 2, 3, 4, 7 and 10 lead from the start to the picture in which only lamp 2 is lit',
                'Four frames with one row of lamps each: dark is number 5, number 4, number 6, or none',
                'Six steps: one dark lamp, lit lamps, three colours, eleven, left to right, count both']),
    'vi': dict(
        letters='ĐVX', lever='cần', start='lúc đầu', lit='sáng', dark='tắt', count=['đỏ', 'vàng', 'xanh lam'], wish='điều ước',
        families=['vàng khác kiểu', 'đỏ khác kiểu', 'xanh lam khác kiểu', 'cả ba cùng kiểu'], each='1024 hình', here='trên cửa',
        road=[('Một ngọn tắt', 'chỗ tối dời đến 11'), ('Số ngọn sáng', 'số đếm im lặng'), ('Ba màu', 'mỗi cần một ngọn mỗi màu'),
              ('Mười một', 'không bao giờ mười hai'), ('Từ trái sang phải', 'hình màu cho phép'), ('Đếm cả hai phía', '1024 và 1024')],
        titles=['Mười hai ngọn đèn thành hàng, số 5 tắt. Bên dưới là mười cái cần, mỗi cần dưới ba ngọn cạnh nhau',
                'Năm hàng, mỗi hàng mười hai ngọn đèn. Các ngọn tắt là 5, rồi 6 và 7, rồi 8, rồi 9 và 10, rồi 11',
                'Mười hai ngọn đèn với các chữ Đ, V, X lần lượt. Cần 6 tác động lên các ngọn 6, 7 và 8, là xanh lam, đỏ và vàng',
                'Bảy hàng. Các cần 1, 2, 3, 4, 7 và 10 dẫn từ lúc đầu đến hình chỉ có ngọn số 2 sáng',
                'Bốn khung, mỗi khung một hàng đèn: tắt là số 5, số 4, số 6, hoặc không ngọn nào',
                'Sáu bước: một ngọn tắt, số ngọn sáng, ba màu, mười một, từ trái sang phải, đếm cả hai phía']),
}
RED, YELLOW = '#d11f2b', '#f5c400'  # only for the three colours of the story; a letter always stands beside them
FILL = ((RED, .62), (YELLOW, .7), (BLUE, .45))


def lamp(s, x, y, lit, name=None, r=15):
    """A lit lamp is white and has rays, a dark one is grey and has none."""
    if lit:
        for k in range(8):
            a = pi * k / 4 + pi / 8
            s.line(x + (r + 3) * cos(a), y + (r + 3) * sin(a), x + (r + 7) * cos(a), y + (r + 7) * sin(a), ORANGE, 2)
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{"#fff" if lit else "#b9b9b9"}" stroke="{ORANGE if lit else INK}" stroke-width="2"/>')
    if name is not None:
        s.text(x, y + 5.5, name, bold=True, size=15)


def tag(s, x, y, c, t):
    s.rect(x - 14, y - 12, 28, 24, '#fff', INK, 1.5, 4)
    s.rect(x - 14, y - 12, 28, 24, FILL[c][0], None, 1, 4, FILL[c][1])
    s.text(x, y + 5.5, t['letters'][c], bold=True, size=15)


def place(k):
    return 44 + 55.6 * (k - 1)


def start(t, num):
    s = Sheet(700, 250)
    for k, lit in enumerate(START, 1):
        lamp(s, place(k), 36, lit, k)
    for k in range(1, 11):
        x, y = place(k + 1), 92 + 46 * ((k - 1) % 3)
        s.line(place(k), y, place(k + 2), y, BLUE, 3)
        for j in range(3):
            s.line(place(k + j), y, place(k + j), y - 10, BLUE, 3)
        s.rect(x - 15, y - 1, 30, 25, '#fff', BLUE, 2, 5)
        s.text(x, y + 17, k, bold=True, size=15)
    s.text(350, 240, f"{t['lever']} 1 \u2192 1, 2, 3;  {t['lever']} 10 \u2192 10, 11, 12", size=15)
    return s


def rows(s, t, levers, y0, h, r=12):
    """Rows of lamps, one for each lever. The three lamps of the next lever have a frame."""
    def at(k):
        return 168 + 44 * (k - 1)
    for k in range(1, N + 1):
        s.text(at(k), 24, k, GREY, size=15)
    for i, row in enumerate(after(START, levers)):
        y = y0 + h * i
        s.text(16, y + 6, t['start'] if not i else f"{t['lever']} {levers[i - 1]}", at='start', bold=True, size=15)
        if i:
            k = levers[i - 1]
            s.rect(at(k) - 21, y - 21, 130, 42, BLUE, None, 1, 8, .18)
        for k, lit in enumerate(row, 1):
            lamp(s, at(k), y, lit, r=r)
    return at


def wander(t, num):
    s = Sheet(700, 296)
    rows(s, t, SWEEP, 56, 52)
    return s


def painted(t, num):
    s = Sheet(700, 180)
    for k, lit in enumerate(START, 1):
        lamp(s, place(k), 34, lit, k)
        tag(s, place(k), 80, (k - 1) % 3, t)
    s.line(place(6), 112, place(8), 112, BLUE, 3)
    for k in (6, 7, 8):
        s.arrow(place(k), 112, place(k), 96, BLUE, 3, head=8)
    s.rect(place(7) - 42, 112, 84, 28, '#fff', BLUE, 2, 5)
    s.text(place(7), 132, f"{t['lever']} 6", bold=True)
    s.text(20, 168, ',  '.join(f'{t["letters"][c]} = {t["count"][c]}: {colours(START)[c]} {t["lit"]}' for c in range(3)), at='start', size=15)
    return s


def wish(t, num):
    levers, _ = sweep(START, ALONE)
    s = Sheet(700, 52 * 7 + 68)
    at = rows(s, t, levers, 88, 52)
    for k in range(1, N + 1):
        tag(s, at(k), 46, (k - 1) % 3, t)
    return s


def families(t, num):
    s = Sheet(700, 290)
    for i, (name, out) in enumerate(zip(t['families'], (5, 4, 6, 0), strict=True)):
        x, y = 12 + 346 * (i % 2), 10 + 140 * (i // 2)
        s.rect(x, y, 330, 126, '#fff', ORANGE if i == 0 else INK, 3 if i == 0 else 1.5, 10)
        s.text(x + 14, y + 26, name, at='start', bold=True)
        s.text(x + 316, y + 26, t['each'], at='end', size=15)
        for k in range(1, N + 1):
            lamp(s, x + 22 + 26 * (k - 1), y + 62, k != out, r=7)
        now = colours(tuple(int(k != out) for k in range(1, N + 1)))
        for c in range(3):
            tag(s, x + 40 + 62 * c, y + 104, c, t)
            s.text(x + 66 + 62 * c, y + 110, now[c], bold=True)
        if i == 0:
            s.text(x + 316, y + 110, t['here'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


PICTURES = (start, wander, painted, wish, families, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
