"""The seven pictures of D1 10.7. The map, the distances and the colours come from sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BAD, BRIDGES, COLOUR, FAR, NAMES, RING, WAVE

TEXT = {
    'en': dict(names=dict(zip(NAMES, NAMES, strict=True), Comma='Comma'), red='red', white='white', hook='hook', eye='eye', fits='fits', far='distance', start='start', fail='red or white?', five='five bridges', six='six bridges', same='same distance', k='two equal threads',
               road=[('Paint one landing', 'Anchor red, the rest follows'), ('Go out in waves', 'even red, odd white'), ('A bad bridge', 'Goose 3, Hat 3'), ('Two threads back', '2 + 2 + 1 = 5'), ('An odd ring', 'two colours never fit'), ('No odd ring', 'the map is bipartite')],
               titles=['A bridge with a red and a white end, and the map of nine islands with eleven places for bridges', 'The nine islands with two colours and the distance from Anchor; the bridge from Goose to Hat does not fit', 'The nine islands with numbers 1 to 6, from Goose to Ink',
                       'A ring of five islands, coloured by turns', 'Two threads from the ends of a bad bridge to the point where they meet', 'A ring of six islands, coloured by turns', 'Six steps from the first pot to the rule']),
    'vi': dict(names=dict(zip(NAMES, ['Mỏ Neo', 'Thùng', 'Nến', 'Trống', 'Trứng', 'Nĩa', 'Ngỗng', 'Mũ', 'Mực'], strict=True), Comma='Dấu Phẩy'), red='đỏ', white='trắng', hook='móc', eye='khuyên', fits='vừa', far='khoảng cách', start='nơi bắt đầu', fail='đỏ hay trắng?', five='năm cây cầu', six='sáu cây cầu', same='cùng khoảng cách', k='hai sợi chỉ dài bằng nhau',
               road=[('Sơn một bến', 'Mỏ Neo đỏ, rồi hết chọn'), ('Đi ra từng lớp', 'chẵn đỏ, lẻ trắng'), ('Một cây cầu hỏng', 'Ngỗng 3, Mũ 3'), ('Hai sợi chỉ về', '2 + 2 + 1 = 5'), ('Có vòng lẻ', 'hai màu không khớp'), ('Không có vòng lẻ', 'đồ thị hai phía')],
               titles=['Một cây cầu có đầu đỏ và đầu trắng, và bản đồ chín hòn đảo với mười một chỗ đặt cầu', 'Chín hòn đảo với hai màu và khoảng cách từ Mỏ Neo; cây cầu từ Ngỗng đến Mũ không vừa', 'Chín hòn đảo với các số từ 1 đến 6, từ Ngỗng đến Mực',
                       'Một vòng năm hòn đảo, hai màu thay phiên', 'Hai sợi chỉ từ hai đầu một cây cầu hỏng về nơi gặp nhau', 'Một vòng sáu hòn đảo, hai màu thay phiên', 'Sáu bước từ thùng sơn đầu tiên đến quy tắc']),
}
PLAIN = '#b9b2a2'
RED = '#a8352a'
PLACE = dict(Anchor=(62, 160), Barrel=(190, 95), Candle=(190, 225), Drum=(325, 54), Egg=(325, 160), Fork=(325, 285), Goose=(640, 160), Hat=(490, 160), Ink=(408, 220))


def landing(s, x, y, word, colour=None, more=None):
    fill = RED if colour == 'R' else '#ffffff' if colour == 'W' else SAND
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="43" ry="18" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>')
    s.text(x, y + 5, word, '#ffffff' if colour == 'R' else INK, size=14, bold=True)
    if more is not None:
        s.add(f'<circle cx="{x:.1f}" cy="{y - 27:.1f}" r="11" fill="#fff" stroke="{BLUE}" stroke-width="1.5"/>')
        s.text(x, y - 22, more, BLUE, size=14, bold=True)


def bridge(s, a, b, wide=8):
    """A bridge with a red half and a white half; a is the red end."""
    (x1, y1), (x2, y2) = a, b
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    s.line(x1, y1, x2, y2, INK, wide + 3)
    s.line(x1, y1, mx, my, RED, wide)
    s.line(mx, my, x2, y2, '#ffffff', wide)


def quarter(s, t, lines, colours, more):
    for a, b in BRIDGES:
        lines(s, a, b, PLACE[a], PLACE[b])
    for n, (x, y) in PLACE.items():
        landing(s, x, y, t['names'][n], colours.get(n), more.get(n))


def ring(s, t, names, cx, cy, r, colours):
    n = len(names)
    at = {q: (cx + r * 1.45 * cos(pi / 2 - 2 * pi * i / n), cy - r * sin(pi / 2 - 2 * pi * i / n)) for i, q in enumerate(names)}
    for i in range(n):
        s.line(*at[names[i - 1]], *at[names[i]], ORANGE if {names[i - 1], names[i]} == set(BAD) else BLUE, 5)
    for q, (x, y) in at.items():
        landing(s, x, y, t['names'][q], colours.get(q))
    return at


def draw(lang, t, num):
    # 1 the bridge and the places
    s = Sheet(700, 420)
    bridge(s, (235, 55), (465, 55), 16)
    for x, word, iron, fill, ink in ((170, 'red', 'hook', RED, '#ffffff'), (530, 'white', 'eye', '#ffffff', INK)):
        s.rect(x - 60, 28, 120, 54, fill, INK, 1.6, 6)
        s.text(x, 51, t[word], ink, bold=True)
        s.text(x, 71, t[iron], ink, size=14)
    dy = 104
    for a, b in BRIDGES:
        s.line(PLACE[a][0], PLACE[a][1] + dy, PLACE[b][0], PLACE[b][1] + dy, GREY, 2.5, '6 6')
    for n, (x, y) in PLACE.items():
        landing(s, x, y + dy, t['names'][n])
    s.save('01', lang, t['titles'][0])

    # 2 the painting by distance
    s = Sheet(700, 336)

    def laid(s, a, b, p, q):
        if (a, b) == BAD:
            s.line(*p, *q, ORANGE, 5, '9 7')
        else:
            s.line(*p, *q, PLAIN, 6)
    quarter(s, t, laid, COLOUR, {n: str(d) for n, d in FAR.items()})
    s.save('02', lang, t['titles'][1])

    # 3 Oliver paints again
    s = Sheet(700, 336)
    order = {n: str(i + 1) for i, row in enumerate(WAVE) for n in row}
    quarter(s, t, laid, {n: 'RW'[c == 'R'] for n, c in COLOUR.items()}, order)
    s.save('03', lang, t['titles'][2])

    # 4 the ring of five
    s = Sheet(700, 290)
    five = [RING[(2 - i) % 5] for i in range(5)]  # from Goose back to Barrel and on to Hat
    at = ring(s, t, five, 350, 150, 96, {q: COLOUR[q] for q in five[1:]})
    x, y = at['Goose']
    s.text(x + 56, y - 8, t['fail'], ORANGE, at='start', bold=True)
    s.text(350, 160, t['five'], bold=True)
    s.save('04', lang, t['titles'][3])

    # 5 two equal threads
    s = Sheet(700, 250)
    xs = [70, 235, 400, 565]
    s.line(xs[0], 125, xs[1], 125, PLAIN, 4, '3 7')
    for sign in (-1, 1):
        s.line(xs[1], 125, xs[2], 125 + 50 * sign, BLUE, 5)
        s.line(xs[2], 125 + 50 * sign, xs[3], 125 + 70 * sign, BLUE, 5)
    s.line(xs[3], 55, xs[3], 195, ORANGE, 6)
    for x, y in ((xs[0], 125), (xs[1], 125), (xs[2], 75), (xs[2], 175), (xs[3], 55), (xs[3], 195)):
        s.add(f'<circle cx="{x}" cy="{y}" r="14" fill="{SAND}" stroke="{INK}" stroke-width="1.6"/>')
    s.text(xs[0], 162, t['start'], size=15)
    s.text(330, 225, t['k'], BLUE, bold=True, size=15)
    s.text(xs[3] - 16, 131, t['same'], ORANGE, at='end', bold=True, size=15)
    s.save('05', lang, t['titles'][4])

    # 6 the ring of six with the small island
    s = Sheet(700, 290)
    six = ['Barrel', 'Drum', 'Goose', 'Comma', 'Hat', 'Egg']
    ring(s, t, six, 350, 145, 105, {q: 'RW'[i % 2] for i, q in enumerate(six)})
    s.text(350, 150, t['six'], bold=True)
    s.save('06', lang, t['titles'][5])

    # 7 the road
    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
