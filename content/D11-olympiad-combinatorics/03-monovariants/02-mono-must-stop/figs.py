"""The eight pictures of D11 3.2, drawn from the run in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import INSIDE, LEFT, MOVES, PAIRS, RESTLESS, RUN, hop, inside, restless

TEXT = {
    'en': dict(
        lb='left bowl', rb='right bowl', inside='both in one bowl', across='from bowl to bowl', start='start', hop='hop', gone='after hop', own='pushed here by 2', other='pushed here by 1',
        before='before', after='after', rest='at rest', f='pairs inside one bowl', r='restless marbles', x='hops', bite='bites', left='what is left',
        e1='3 inside, 1 across', e2='1 inside, 3 across', pair='1 pair inside',
        road=[('Something repeats', 'while it is not in order'), ('One number f', 'the pairs inside'), ('Each move', 'f falls by 1 or more'),
              ('A floor', 'f is never below 0'), ('So it stops', 'after 8 moves at most')],
        titles=['Two bowls with the marbles A, B, C, E and D, F, G; lines join the eleven pairs that push each other',
                'Marble F is pushed by D and G in its own bowl and by E in the other one', 'Six small pictures of the two bowls, from the start to the last hop',
                'The lines of marble E before and after its hop', 'Two lines over the hops: the restless marbles 5, 4, 3, 1, 2, 0 and the pairs inside 8, 7, 6, 4, 3, 2',
                'Bars for 1, 1/2, 1/4, 1/8, 1/16, 1/32, 1/64', 'Two marbles hop together from the left bowl to the right one and back again',
                'Five steps: something repeats, one number, each move, a floor, so it stops']),
    'vi': dict(
        lb='bát trái', rb='bát phải', inside='cùng một bát', across='khác bát', start='lúc đầu', hop='cú nhảy', gone='sau cú nhảy', own='ở đây 2 viên đẩy F', other='ở đây 1 viên đẩy F',
        before='trước', after='sau', rest='đã yên', f='số cặp cùng bát', r='số viên bồn chồn', x='số cú nhảy', bite='số lần ăn', left='phần còn lại',
        e1='3 cùng bát, 1 khác bát', e2='1 cùng bát, 3 khác bát', pair='1 cặp cùng bát',
        road=[('Luật lặp lại', 'chừng nào còn chưa ổn'), ('Một con số f', 'số cặp cùng bát'), ('Mỗi nước đi', 'f giảm ít nhất 1'),
              ('Cái sàn', 'f không xuống dưới 0'), ('Vậy phải dừng', 'sau nhiều nhất 8 nước')],
        titles=['Hai bát với các viên bi A, B, C, E và D, F, G; các đoạn nối là mười một cặp đẩy nhau',
                'Viên F bị D và G đẩy trong bát mình, bị E đẩy từ bát kia', 'Sáu hình nhỏ của hai bát, từ lúc đầu đến cú nhảy cuối cùng',
                'Các đoạn nối của viên E trước và sau cú nhảy', 'Hai đường theo số cú nhảy: số viên bồn chồn 5, 4, 3, 1, 2, 0 và số cặp cùng bát 8, 7, 6, 4, 3, 2',
                'Các cột 1, 1/2, 1/4, 1/8, 1/16, 1/32, 1/64', 'Hai viên bi cùng nhảy từ bát trái sang bát phải rồi lại nhảy về',
                'Năm bước: luật lặp lại, một con số, mỗi nước đi, cái sàn, phải dừng']),
}
# each marble has one place in each bowl, so that the eye can follow it; the unit is the half width of a bowl
LSPOT = {'A': (-.45, -.55), 'B': (-.62, .25), 'C': (.28, -.55), 'E': (.5, .1), 'F': (.02, .72)}
RSPOT = {'D': (.1, -.74), 'G': (.55, -.15), 'F': (-.05, .70), 'C': (-.6, -.38), 'E': (.35, .55), 'B': (-.5, -.06)}
GLASS = '#3a6ea5'


def place(m, left, cx, cy, rx, ry, gap):
    if m in left:
        u, v = LSPOT[m]
        return cx - gap + u * rx, cy + v * ry
    u, v = RSPOT[m]
    return cx + gap + u * rx, cy + v * ry


def bowls(s, cx, cy, rx, ry, gap, left, r=14, nxt=None, only=None, names='ABCDEFG', fade=True):
    for side in (-1, 1):
        s.add(f'<ellipse cx="{cx+side*gap}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{SAND}" stroke="{GREY}" stroke-width="2"/>')
    at = {m: place(m, left, cx, cy, rx, ry, gap) for m in names}
    both_in = inside(left)
    for p in sorted(PAIRS, key=lambda p: p in both_in):
        if only and only not in p:
            continue
        colour = ORANGE if p in both_in else '#9a9a9a'
        s.line(*at[p[0]], *at[p[1]], colour, 3.2 if p in both_in else 1.8)
    for m, (x, y) in at.items():
        if only and not any(only in p and m in p for p in PAIRS):
            s.dot(x, y, '#c9d3de', r, m)
            continue
        if m == nxt:
            s.ring(x, y, r + 4, colour=INK, width=3, dash='')
        s.dot(x, y, GLASS, r, m)
    return at


def legend(s, x, y, t):
    for dx, colour, w, word in ((0, ORANGE, 3.2, t['inside']), (230, '#9a9a9a', 2, t['across'])):
        s.line(x + dx, y, x + dx + 34, y, colour, w)
        s.text(x + dx + 44, y + 5, word, at='start')


def table(t, num):
    s = Sheet(700, 350)
    bowls(s, 350, 165, 145, 128, 155, LEFT, 16)
    s.text(195, 24, t['lb'])
    s.text(505, 24, t['rb'])
    legend(s, 160, 325, t)
    return s


def first(t, num):
    s = Sheet(700, 300)
    bowls(s, 350, 150, 145, 118, 155, LEFT, 16, nxt='F', only='F')
    s.text(195, 292, t['other'])
    s.text(505, 292, t['own'], bold=True)
    s.text(195, 22, t['lb'])
    s.text(505, 22, t['rb'])
    return s


def film(t, num):
    s = Sheet(700, 690)
    for n, left in enumerate(RUN):
        cx, cy = 176 + n % 2 * 348, 128 + n // 2 * 230
        s.text(cx, cy - 98, t['start'] if n == 0 else f"{t['gone']} {n} ({MOVES[n-1]})", size=15, bold=n > 0)
        bowls(s, cx, cy, 76, 84, 79, left, 12, nxt=MOVES[n] if n < 5 else None)
    return s


def focus(t, num):
    s = Sheet(700, 290)
    for cx, left, word, note in ((172, RUN[2], t['before'], t['e1']), (528, RUN[3], t['after'], t['e2'])):
        bowls(s, cx, 138, 76, 92, 78, left, 13, nxt='E', only='E')
        s.text(cx, 26, word, bold=True)
        s.text(cx, 264, note)
    s.arrow(337, 138, 363, 138, BLUE, 3)
    return s


def chart(t, num):
    s = Sheet(700, 330)
    p = s.plane(70, 272, 88, (0, 5), (0, 8), unit_y=27, grid=True, names=(t['x'], ''), numbers=True, num=num)
    for data, colour, word in ((INSIDE, BLUE, t['f']), (RESTLESS, ORANGE, t['r'])):
        pts = [p(i, v) for i, v in enumerate(data)]
        s.curve(pts, colour, 3)
        for x, y in pts:
            s.dot(x, y, colour, 5)
        x, y = p(1.15, 7.3) if data is INSIDE else p(.25, 2.3)
        s.text(x, y, word, at='start', bold=True)
    return s


def biscuit(t, num):
    s, x0, y0, h = Sheet(700, 290), 80, 238, 200
    s.line(x0 - 10, y0, 660, y0, GREY, 1.5)
    for n in range(7):
        v, x = 2.0 ** -n, x0 + n * 82
        s.rect(x, y0 - v * h, 54, v * h, '#d9a860', '#8a6230', 1.2, 2)
        s.text(x + 27, y0 - v * h - 9, '1' if n == 0 else f'1/{2**n}', bold=True)
        s.text(x + 27, y0 + 20, n, size=15)
    s.text(370, y0 + 42, t['bite'], size=15)
    s.text(300, 60, t['left'], size=17, at='start')
    return s


def wide(t, num):
    s = Sheet(700, 200)
    for n, x in enumerate((110, 350, 590)):
        for side in (-1, 1):
            s.add(f'<ellipse cx="{x+side*48}" cy="92" rx="44" ry="56" fill="{SAND}" stroke="{GREY}" stroke-width="2"/>')
        cx = x + (48 if n == 1 else -48)
        s.line(cx, 66, cx, 118, ORANGE, 3.5)
        s.dot(cx, 66, GLASS, 13, 'X')
        s.dot(cx, 118, GLASS, 13, 'Y')
        s.text(x, 176, t['pair'])
        s.text(x, 24, t['start'] if n == 0 else f"{t['hop']} {n}", size=15)
        if n < 2:
            s.arrow(x + 100, 92, x + 140, 92, INK, 2.5)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, f in enumerate([table, first, film, focus, chart, biscuit, wide, road]):
        f(t, num).save(f'{n + 1:02}', lang, t['titles'][n])


assert hop(LEFT, 'F') == RUN[1] and not restless(RUN[-1])
both(draw, TEXT)
