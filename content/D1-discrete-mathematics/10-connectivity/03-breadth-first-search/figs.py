"""The eight pictures of D1 10.3. The rings, the lists and the arrows come from the search in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BRIDGES, FAR, ORDER, ROWS, RUN, TOLD, back

VI = dict(Boat='Thuyền', Net='Lưới', Fish='Cá', Salt='Muối', Bell='Chuông', Shell='Ốc', Kite='Diều', Moss='Rêu', Goat='Dê', Mill='Cối', Lamp='Đèn')
TEXT = {
    'en': dict(name={x: x for x in VI}, feet=['nothing', '1 foot', '2 feet', '3 feet', '4 feet'], length='length', start='at the start', after='after {}', front='front', end='back',
               ring='ring {}', free='costs nothing: 2 + 3 = 5', more='one more: 1 + 1 = 2, and not 1',
               road=[('The rumour', 'one foot per bridge'), ('The rings', 'all with one distance'), ('The queue', 'first come, first served'), ('No bridge jumps', 'so nothing is shorter'), ('Told by whom', 'a shortest way back'), ('Between two islands', 'triangle, diameter, ∞')],
               titles=['Fish, Kite, Moss, Goat and Mill in a row; the fish has the lengths 0, 1, 2, 3 and 4', 'The map in five columns: Fish; Net, Salt, Bell, Kite; Boat, Shell, Moss; Goat, Lamp; Mill',
                       'Four states of the waiting list: Fish; then Bell, Kite, Net, Salt; then Kite, Net, Salt, Shell; then Net, Salt, Shell, Moss', 'The five columns with the bridge from Bell to Kite inside one column, and a crossed-out dashed line from Net to Goat',
                       'Arrows from each island to the one that told it; the way Mill, Goat, Moss, Kite, Fish is thick', "The map with Oliver's numbers: Net 1, Boat 2, Salt 3, Bell 1, Kite 2, Shell 2, Moss 3, Goat 4, Mill 5, Lamp 6",
                       'Left: Boat, Fish and Lamp on one way with two and three bridges. Right: the triangle Bell, Fish, Kite', 'Six steps from the rumour to the rules of distance']),
    'vi': dict(name=VI, feet=['chưa có', '1 gang', '2 gang', '3 gang', '4 gang'], length='chiều dài', start='lúc đầu', after='sau {}', front='đầu', end='cuối',
               ring='vòng {}', free='không mất thêm: 2 + 3 = 5', more='mất thêm một: 1 + 1 = 2, thay vì 1',
               road=[('Tin đồn', 'mỗi cây cầu một gang'), ('Các vòng', 'cùng một khoảng cách'), ('Hàng đợi', 'đến trước, ra trước'), ('Không cầu nào nhảy', 'nên không ngắn hơn được'), ('Nghe từ ai', 'đường ngắn nhất để về'), ('Giữa hai đảo', 'tam giác, đường kính, ∞')],
               titles=['Cá, Diều, Rêu, Dê và Cối xếp thành hàng; con cá có chiều dài 0, 1, 2, 3 và 4', 'Bản đồ xếp thành năm cột: Cá; Lưới, Muối, Chuông, Diều; Thuyền, Ốc, Rêu; Dê, Đèn; Cối',
                       'Bốn trạng thái của danh sách chờ: Cá; rồi Chuông, Diều, Lưới, Muối; rồi Diều, Lưới, Muối, Ốc; rồi Lưới, Muối, Ốc, Rêu', 'Năm cột, cây cầu Chuông Diều nằm trong một cột, và một nét đứt bị gạch chéo từ Lưới sang Dê',
                       'Mũi tên từ mỗi đảo đến đảo đã kể tin; lối Cối, Dê, Rêu, Diều, Cá vẽ đậm', 'Bản đồ với các số của Oliver: Lưới 1, Thuyền 2, Muối 3, Chuông 1, Diều 2, Ốc 2, Rêu 3, Dê 4, Cối 5, Đèn 6',
                       'Bên trái: Thuyền, Cá, Đèn trên cùng một lối với hai và ba cây cầu. Bên phải: tam giác Chuông, Cá, Diều', 'Sáu bước từ tin đồn đến các quy tắc của khoảng cách']),
}
PLACE = dict(Boat=(50, 150), Net=(160, 70), Salt=(160, 230), Fish=(265, 150), Bell=(365, 75), Shell=(485, 45), Kite=(385, 225), Moss=(495, 165), Goat=(585, 90), Mill=(648, 170), Lamp=(585, 250))
COLUMN = dict(Fish=(60, 175), Net=(205, 70), Salt=(205, 140), Bell=(205, 210), Kite=(205, 280), Boat=(350, 105), Shell=(350, 210), Moss=(350, 280), Goat=(495, 210), Lamp=(495, 280), Mill=(640, 245))
PLAIN = '#b9b2a2'


def island(s, t, n, x, y, hot=False, dim=False):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="36" ry="17" fill="{PALE if dim else SAND}" stroke="{ORANGE if hot else INK}" stroke-width="{2.5 if hot else 1.5}"/>')
    s.text(x, y + 5, t['name'][n], size=14)


def fish(s, x, y, w):
    """A fish of the length w, its nose at the right end x + w."""
    h = 11
    s.path(f'M{x + w:.0f} {y} C {x + w * .8:.0f} {y - h * 1.3:.0f} {x + w * .4:.0f} {y - h:.0f} {x + 12} {y} C {x + w * .4:.0f} {y + h:.0f} {x + w * .8:.0f} {y + h * 1.3:.0f} {x + w:.0f} {y} Z', ORANGE, INK, 1)
    s.poly([(x + 14, y), (x, y - 9), (x, y + 9)], ORANGE, INK, 1)
    s.dot(x + w - 8, y - 2, INK, 1.8)


def short(a, b, r1=1.0, r2=1.0):
    """The part of the line from a to b between the two ellipses."""
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    k = 1 / ((dx / 40) ** 2 + (dy / 21) ** 2) ** .5
    return x1 + dx * k * r1, y1 + dy * k * r1, x2 - dx * k * r2, y2 - dy * k * r2


def columns(s, t, lines=True, y0=46):
    for k in range(5):
        x = 60 + 145 * k
        s.rect(x - 48, y0, 96, 262, PALE, 'none', 0, 10)
        s.text(x, 32, t['ring'].format(k), bold=True)
    if lines:
        for a, b in BRIDGES:
            s.line(*COLUMN[a], *COLUMN[b], PLAIN, 4)


def draw(lang, t, num):
    s = Sheet(700, 190)
    way = back('Mill')[::-1]
    xs = [48, 150, 278, 428, 600]
    for i in range(len(way)):
        if i:
            s.line(xs[i - 1], 140, xs[i], 140, PLAIN, 6)
    for i, n in enumerate(way):
        island(s, t, n, xs[i], 140, hot=not i)
        s.text(xs[i], 34, t['feet'][i], bold=True)
        if i:
            fish(s, xs[i] - 20 * i - 6, 78, 40 * i + 12)
    s.text(48, 84, '0', GREY, size=20)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 320)
    columns(s, t)
    for n, p in COLUMN.items():
        island(s, t, n, *p, hot=n == 'Fish')
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 290)
    states = [(t['start'], ['Fish'], [])] + [(t['after'].format(t['name'][u]), q, new) for u, new, q in ROWS[:3]]
    s.text(192, 26, t['front'], at='middle', size=15)
    s.text(554, 26, t['end'], at='middle', size=15)
    s.arrow(500, 21, 250, 21, GREY, 1.5, head=9)
    for i, (label, q, new) in enumerate(states):
        y = 40 + 62 * i
        s.text(16, y + 29, label, at='start')
        for j, n in enumerate(q):
            s.rect(140 + 122 * j, y, 106, 46, '#fff' if n not in new else SAND, ORANGE if n in new else INK, 2.5 if n in new else 1.2, 6)
            s.text(193 + 122 * j, y + 29, f"{t['name'][n]} {FAR[n]}", bold=n in new)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 320)
    columns(s, t, False)
    for a, b in BRIDGES:
        same = FAR[a] == FAR[b]
        s.line(*COLUMN[a], *COLUMN[b], BLUE if same else PLAIN, 6 if same else 4)
    x1, y1, x2, y2 = 236, 85, 468, 197
    s.line(x1, y1, x2, y2, ORANGE, 3, '8 6')
    mx, my = 420, 174
    s.line(mx - 12, my - 12, mx + 12, my + 12, INK, 3.5)
    s.line(mx - 12, my + 12, mx + 12, my - 12, INK, 3.5)
    for n, p in COLUMN.items():
        island(s, t, n, *p)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 320)
    columns(s, t, False)
    thick = set(back('Mill')[:-1])
    for v, u in TOLD.items():
        s.arrow(*short(COLUMN[v], COLUMN[u]), BLUE if v in thick else GREY, 5 if v in thick else 2.5, head=15 if v in thick else 11)
    for n, p in COLUMN.items():
        island(s, t, n, *p, hot=n == 'Fish')
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 300)
    used = [(u, v) for u in ORDER for v in ORDER[u]]
    for a, b in BRIDGES:
        if (a, b) not in used and (b, a) not in used:
            s.line(*PLACE[a], *PLACE[b], PLAIN, 3)
    for u, v in used:
        s.arrow(*short(PLACE[u], PLACE[v]), BLUE, 4, head=13)
    for n, (x, y) in PLACE.items():
        island(s, t, n, x, y, hot=n == 'Fish')
        up = -26 if n not in ('Salt', 'Kite', 'Lamp', 'Moss') else 36
        dx = 0 if n not in ('Mill',) else 26
        s.text(x + dx, y + up, RUN[n], ORANGE if RUN[n] > FAR[n] else INK, size=18, bold=True)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 230)
    row = ['Boat', 'Net', 'Fish', 'Kite', 'Moss', 'Lamp']
    at = {n: (42 + 76 * i, 120 + (26 if i % 2 else -26)) for i, n in enumerate(row)}
    for a, b in zip(row, row[1:], strict=False):
        s.line(*at[a], *at[b], BLUE if a in ('Boat', 'Net') else ORANGE, 5)
    for n in row:
        island(s, t, n, *at[n], hot=n == 'Fish')
    s.text(232, 212, t['free'], bold=True)
    tri = dict(Bell=(505, 146), Fish=(580, 54), Kite=(655, 146))
    s.line(*tri['Bell'], *tri['Fish'], BLUE, 5)
    s.line(*tri['Fish'], *tri['Kite'], ORANGE, 5)
    s.line(*tri['Bell'], *tri['Kite'], INK, 3)
    for n, p in tri.items():
        island(s, t, n, *p, hot=n == 'Fish')
    s.text(570, 212, t['more'], bold=True, size=15 if lang == 'en' else 14)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
