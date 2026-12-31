"""The seven pictures of D1 2.2, drawn from the crews, the courses and the numbers at the buoys in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CAPS, CREW, EAST, MORNING, NORTH, PAIRS, SIZES, buoys, course

COATS = ('#5f7f9a', '#d8a24a', '#8a6fa0', '#6b8f5e', '#2f6b8f', '#a8735a', '#55606e', '#b58b45', '#2f7f8f', '#8d8a86')
TEXT = {
    'en': dict(
        shore='on the landing', called='24 times in one morning', crew='crew', pile='24 papers, one crew',
        seats='seats in the boat', crews='crews', landing='landing', house='lighthouse', east='east', north='north',
        road=[('Lists', '10 · 9 · 8 · 7 = 5040'), ('Equal piles', '4! = 24 papers each'), ('Combination', '5040 / 24 = 210'), ('Who stays', '4 go, 6 stay'), ('Courses', '4 stretches north'), ('Left plus below', '126 + 84 = 210')],
        titles=['Ten people with the caps 1 to 10. The caps 2, 5, 7 and 9 are marked',
                'Six piles with two papers each. The papers of a pile show the same two numbers in both orders',
                'Twenty-four papers with the numbers 2, 5, 7 and 9 in all orders, in four rows of six',
                'Eleven bars for 0 to 10 seats with the heights 1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1',
                'A grid of buoys, six to the east and four to the north. The course goes north on the stretches 2, 5, 7 and 9',
                'The same grid with a number at each buoy. The number is 1 along two edges and 210 at the lighthouse',
                'The steps of the tale: lists, equal piles, combination, who stays, courses, left plus below']),
    'vi': dict(
        shore='trên bến', called='24 lượt trong một buổi sáng', crew='đội', pile='24 tờ giấy, một đội',
        seats='số chỗ trong thuyền', crews='số đội', landing='bến', house='hải đăng', east='đông', north='bắc',
        road=[('Danh sách', '10 · 9 · 8 · 7 = 5040'), ('Chồng bằng nhau', 'mỗi chồng 4! = 24 tờ'), ('Tổ hợp', '5040 : 24 = 210'), ('Người ở lại', '4 đi, 6 ở'), ('Đường đi', '4 chặng về phía bắc'), ('Trái cộng dưới', '126 + 84 = 210')],
        titles=['Mười người đội mũ số 1 đến 10. Bốn chiếc mũ 2, 5, 7 và 9 được đánh dấu',
                'Sáu chồng, mỗi chồng hai tờ giấy ghi cùng hai số theo hai thứ tự',
                'Hai mươi bốn tờ giấy ghi các số 2, 5, 7 và 9 theo mọi thứ tự, bốn hàng, mỗi hàng sáu tờ',
                'Mười một cột ứng với 0 đến 10 chỗ ngồi, cao 1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1',
                'Lưới phao, sáu chặng về phía đông và bốn chặng về phía bắc. Đường đi hướng về phía bắc ở các chặng 2, 5, 7 và 9',
                'Cũng lưới ấy, bên mỗi phao có một con số. Dọc hai mép là số 1, ở hải đăng là 210',
                'Các bước của truyện: danh sách, chồng bằng nhau, tổ hợp, người ở lại, đường đi, trái cộng dưới']),
}


def row(t, num):
    s = Sheet(700, 220)
    s.line(14, 176, 686, 176, '#b58b45', 7)
    for i, cap in enumerate(CAPS):
        x, hot = 48 + 67 * i, cap in CREW
        s.path(f'M{x - 20} 172 L{x - 16} 112 Q{x} 98 {x + 16} 112 L{x + 20} 172 Z', COATS[i], INK, 1.4)
        s.add(f'<circle cx="{x}" cy="86" r="17" fill="#f0cba8" stroke="{INK}" stroke-width="1.4"/>', f'<circle cx="{x - 6}" cy="88" r="1.8" fill="{INK}"/><circle cx="{x + 6}" cy="88" r="1.8" fill="{INK}"/>')
        s.path(f'M{x - 20} 78 Q{x - 22} 48 {x} 48 Q{x + 22} 48 {x + 20} 78 Z', '#ffffff', ORANGE if hot else INK, 4 if hot else 1.6)
        s.text(x, 72, cap, size=19, bold=True)
        if hot:
            s.arrow(x, 12, x, 40, ORANGE, 2.6)
    s.text(350, 208, t['called'], ORANGE, size=17, bold=True)
    return s


def paper(s, x, y, w, h, words, size=18, bold=False, edge=INK):
    s.rect(x, y, w, h, '#ffffff', edge, 1.5, r=2)
    s.text(x + w / 2, y + h / 2 + size * .36, words, size=size, bold=bold)


def small(t, num):
    s = Sheet(700, 172)
    for i, (crew, lists) in enumerate(PAIRS.items()):
        x = 24 + 114 * i
        s.rect(x - 8, 10, 98, 112, SAND, GREY, r=6)
        for k, a in enumerate(lists):
            paper(s, x + 4, 22 + 48 * k, 74, 38, f'{a[0]}, {a[1]}')
        s.text(x + 41, 150, f'{t["crew"]} {crew[0]} {crew[1]}', size=16, bold=True)
    return s


def pile(t, num):
    s = Sheet(700, 240)
    s.rect(14, 10, 672, 186, SAND, GREY, r=8)
    for i, a in enumerate(MORNING):
        paper(s, 28 + 109 * (i % 6), 22 + 42 * (i // 6), 99, 34, ' '.join(map(str, a)), 18)
    s.text(350, 226, t['pile'], size=17, bold=True)
    return s


def bars(t, num):
    s = Sheet(700, 330)
    base, unit = 270, .84
    for k, n in enumerate(SIZES):
        x = 44 + 58 * k
        hot = k in (4, 6)
        s.rect(x, base - max(n * unit, 3), 40, max(n * unit, 3), ORANGE if hot else BLUE, r=1, opacity=.85 if hot else .45)
        s.text(x + 20, base - n * unit - 8, n, size=16, bold=hot)
        s.text(x + 20, base + 22, k, size=16)
    s.line(34, base, 676, base, INK, 1.6)
    s.text(350, 318, t['seats'], GREY, size=15)
    s.text(40, 30, t['crews'], GREY, at='start', size=15)
    return s


X0, Y0, U, V = 110, 276, 82, 56


def at(x, y):
    return X0 + U * x, Y0 - V * y


def grid(s, t):
    for x in range(EAST + 1):
        s.line(*at(x, 0), *at(x, NORTH), PALE, 2)
    for y in range(NORTH + 1):
        s.line(*at(0, y), *at(EAST, y), PALE, 2)
    s.arrow(X0 + 200, Y0 + 44, X0 + 270, Y0 + 44, GREY, 2)
    s.text(X0 + 280, Y0 + 49, t['east'], GREY, at='start', size=15)
    s.arrow(36, Y0 - 90, 36, Y0 - 150, GREY, 2)
    s.text(36, Y0 - 68, t['north'], GREY, size=15)
    s.text(X0, Y0 + 40, t['landing'], size=16, bold=True)
    s.text(X0 + U * EAST, Y0 - V * NORTH - 28, t['house'], size=16, bold=True)


def way(t, num):
    s = Sheet(700, 330)
    grid(s, t)
    points = course(CREW)
    for k, (a, b) in enumerate(zip(points, points[1:], strict=False), 1):
        north = a[0] == b[0]
        (x1, y1), (x2, y2) = at(*a), at(*b)
        s.line(x1, y1, x2, y2, ORANGE if north else BLUE, 6 if north else 3.5)
        if north:
            s.text(x1 + 12, (y1 + y2) / 2 + 6, k, ORANGE, at='start', size=19, bold=True)
        else:
            s.text((x1 + x2) / 2, y1 + 20, k, BLUE, size=16)
    for x in range(EAST + 1):
        for y in range(NORTH + 1):
            s.dot(*at(x, y), INK if (x, y) in points else GREY, 5 if (x, y) in points else 3.5)
    return s


def numbers(t, num):
    s = Sheet(700, 330)
    grid(s, t)
    n = buoys()
    for (x, y), v in n.items():
        cx, cy = at(x, y)
        hot = (x, y) == (EAST, NORTH)
        near = (x, y) in ((EAST - 1, NORTH), (EAST, NORTH - 1))
        s.add(f'<circle cx="{cx}" cy="{cy}" r="19" fill="{ORANGE if hot else "#ffffff"}" stroke="{ORANGE if near else INK}" stroke-width="{3 if near else 1.5}"/>')
        s.text(cx, cy + 6, v, '#ffffff' if hot else INK, size=17, bold=hot or near)
    s.arrow(X0 + U * 5 + 22, Y0 - V * 4, X0 + U * 6 - 22, Y0 - V * 4, ORANGE, 2.5)
    s.arrow(X0 + U * 6, Y0 - V * 3 - 21, X0 + U * 6, Y0 - V * 4 + 21, ORANGE, 2.5, head=8)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((row, small, pile, bars, way, numbers, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
