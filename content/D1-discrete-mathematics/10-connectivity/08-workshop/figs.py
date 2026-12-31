"""The five pictures of the workshop of D1 Chapter 10. The drawings and the numbers come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import DRAWINGS, FAR

VI = dict(Boat='Thuyền', Net='Lưới', Fish='Cá', Salt='Muối', Bell='Chuông', Shell='Ốc', Kite='Diều', Moss='Rêu', Goat='Dê', Mill='Cối', Lamp='Đèn')
TEXT = {
    'en': dict(name={x: x for x in VI}, drawing=dict(house='the house', letter='the letter', cellar='the house with a cellar', panes2='two window panes', panes4='four window panes'), knight='the knight',
               titles=['Six dominoes in a ring: 0-0, 0-1, 1-1, 1-2, 2-2, 2-0', 'Five drawings of lines between dots with letters: a house, a letter, a house with a cellar, two window panes, four window panes',
                       'A corner of a chessboard with 0 in the corner, 1 on two squares and a question mark on the next square of the diagonal', 'A chessboard with the number of jumps on each square, from 0 in one corner to 6 in the opposite corner',
                       'The map of the eleven inner islands on dark water; only Lamp is bright, and its neighbours Mill and Moss have a little light']),
    'vi': dict(name=VI, drawing=dict(house='ngôi nhà', letter='phong thư', cellar='ngôi nhà có hầm', panes2='cửa sổ hai ô', panes4='cửa sổ bốn ô'), knight='quân mã',
               titles=['Sáu quân đô-mi-nô thành một vòng: 0-0, 0-1, 1-1, 1-2, 2-2, 2-0', 'Năm hình vẽ gồm các nét nối những chấm có chữ: ngôi nhà, phong thư, ngôi nhà có hầm, cửa sổ hai ô, cửa sổ bốn ô',
                       'Một góc bàn cờ có số 0 ở góc, số 1 ở hai ô và dấu hỏi ở ô kế tiếp trên đường chéo', 'Bàn cờ có số bước nhảy trên từng ô, từ 0 ở một góc đến 6 ở góc đối diện',
                       'Bản đồ mười một đảo bên trong trên mặt nước tối; chỉ Đảo Đèn sáng, hai đảo bên cạnh là Cối và Rêu được một chút ánh sáng']),
}
SPOTS = {
    'house': dict(A=(0, 0), B=(1, 0), C=(1, 1), D=(0, 1), E=(.5, 1.6)),
    'letter': dict(A=(0, 0), B=(1, 0), C=(1, 1), D=(0, 1)),
    'cellar': dict(A=(0, 0), B=(1, 0), C=(1, 1), D=(0, 1), E=(.5, 1.6), F=(.5, -.6)),
    'panes2': dict(A=(0, 1), B=(.75, 1), C=(1.5, 1), D=(0, 0), E=(.75, 0), F=(1.5, 0)),
    'panes4': dict(A=(0, 1.5), B=(.75, 1.5), C=(1.5, 1.5), D=(0, .75), E=(.75, .75), F=(1.5, .75), G=(0, 0), H=(.75, 0), I=(1.5, 0)),
}
PIPS = {0: [], 1: [(0, 0)], 2: [(-1, -1), (1, 1)]}
PLACE = dict(Boat=(50, 150), Net=(160, 70), Salt=(160, 230), Fish=(265, 150), Bell=(365, 75), Shell=(485, 45), Kite=(385, 225), Moss=(495, 165), Goat=(585, 90), Mill=(648, 170), Lamp=(585, 250))
BRIDGES = 'Boat Net,Net Fish,Fish Salt,Salt Boat,Fish Bell,Bell Kite,Kite Fish,Bell Shell,Kite Moss,Moss Goat,Goat Mill,Mill Lamp,Lamp Moss'
LIGHT = '#e8d9ae'
NIGHT = '#33475a'


def domino(s, x, y, a, b, upright=False):
    w, h = (44, 88) if upright else (88, 44)
    s.rect(x, y, w, h, '#ffffff', INK, 2, 7)
    if upright:
        s.line(x + 6, y + 44, x + 38, y + 44, INK, 1.5)
    else:
        s.line(x + 44, y + 6, x + 44, y + 38, INK, 1.5)
    for i, n in enumerate((a, b)):
        cx, cy = (x + 22, y + 22 + 44 * i) if upright else (x + 22 + 44 * i, y + 22)
        for px, py in PIPS[n]:
            s.dot(cx + 10 * px, cy + 10 * py, INK, 5)


def board(s, x0, y0, side, n, cut=False):
    for i in range(n):
        for j in range(n):
            s.rect(x0 + side * i, y0 + side * (n - 1 - j), side, side, LIGHT if (i + j) % 2 else '#b89b6a', 'none', 0)
    if cut:
        s.poly([(x0, y0), (x0, y0 + side * n), (x0 + side * n, y0 + side * n)], 'none', INK, 2, closed=False)
    else:
        s.rect(x0, y0, side * n, side * n, 'none', INK, 2)
    return lambda i, j: (x0 + side * (i + .5), y0 + side * (n - 1 - j + .5))


def draw(lang, t, num):
    # 1 six tiles in a ring
    s = Sheet(700, 220)
    x, y = 240, 40
    domino(s, x, y, 0, 0)
    domino(s, x + 92, y, 0, 1)
    domino(s, x + 184, y, 1, 1, True)
    domino(s, x + 140, y + 92, 2, 1)
    domino(s, x + 48, y + 92, 2, 2)
    domino(s, x, y + 48, 0, 2, True)
    s.save('01', lang, t['titles'][0])

    # 2 the five drawings
    s = Sheet(700, 440)
    where = dict(house=(84, 165), letter=(309, 165), cellar=(534, 165), panes2=(150, 378), panes4=(427, 398))
    under = dict(house=205, letter=205, cellar=250, panes2=418, panes4=428)
    for key, (x, y) in where.items():
        k = 82
        at = {n: (x + k * a, y - k * b) for n, (a, b) in SPOTS[key].items()}
        for e in DRAWINGS[key][1]:
            s.line(*at[e[0]], *at[e[1]], BLUE, 3.5)
        for n, (a, b) in at.items():
            s.dot(a, b, INK, 11)
            s.text(a, b + 5, n, '#ffffff', size=14, bold=True)
        middle = x + k * max(a for a, _ in SPOTS[key].values()) / 2
        s.text(middle, under[key], t['drawing'][key], size=15)
    s.save('02', lang, t['titles'][1])

    # 3 the first two jumps
    s = Sheet(700, 270)
    at = board(s, 240, 20, 56, 4, True)
    for p in ((1, 2), (2, 1)):
        (x1, y1), (x2, y2) = at(0, 0), at(*p)
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        s.arrow(x1 + (x2 - x1) * 20 / d, y1 + (y2 - y1) * 20 / d, x2 - (x2 - x1) * 18 / d, y2 - (y2 - y1) * 18 / d, BLUE, 3)
        s.text(x2, y2 + 8, '1', bold=True, size=22)
    x, y = at(0, 0)
    s.text(x, y + 8, '0', bold=True, size=22)
    s.text(228, y + 5, t['knight'], at='end', size=15)
    x, y = at(1, 1)
    s.rect(x - 14, y - 15, 28, 30, '#ffffff', ORANGE, 2, 4)
    s.text(x, y + 8, '?', ORANGE, bold=True, size=22)
    s.save('03', lang, t['titles'][2])

    # 4 the whole board
    s = Sheet(700, 370)
    at = board(s, 182, 16, 42, 8)
    for p, d in FAR.items():
        x, y = at(*p)
        if p in ((1, 1), (7, 7)):
            s.rect(x - 18, y - 18, 36, 36, '#ffffff', ORANGE, 3, 4)
        s.text(x, y + 7, str(d), bold=p in ((0, 0), (1, 1), (7, 7)), size=20)
    s.save('04', lang, t['titles'][3])

    # 5 the dark islands
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, NIGHT, 'none', 0)
    x, y = PLACE['Lamp']
    for r, o in ((105, .10), (70, .16), (45, .25)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .46:.0f}" fill="#ffd257" opacity="{o}"/>')
    for e in BRIDGES.split(','):
        a, b = e.split()
        s.line(*PLACE[a], *PLACE[b], '#8a8f92', 3)
    for n, (x, y) in PLACE.items():
        fill = {'Lamp': '#ffe49a', 'Mill': '#8c8872', 'Moss': '#8c8872'}.get(n, '#4a5a69')
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="36" ry="17" fill="{fill}" stroke="{GREY if n != "Lamp" else INK}" stroke-width="1.5"/>')
        s.text(x, y + 5, t['name'][n], INK if n == 'Lamp' else '#ffffff', size=14, bold=n == 'Lamp')
    s.save('05', lang, t['titles'][4])


both(draw, TEXT)
