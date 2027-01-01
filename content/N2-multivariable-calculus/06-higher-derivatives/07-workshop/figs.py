"""The four pictures of the workshop of N2 Chapter 6: the four towers, the plate and the ruler, the quiet pond and the round pond."""
from math import exp, log, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import TOWERS, R, gap

COIN = '#c9a13b'
TEXT = {
    'en': dict(
        coins='coins', card='card', north='N', ruler='ruler', edge='edge of the plate', t='way t', gap='gap', touch='they touch here', south='south, the warm bank', start='at the beginning', island='island', rest='at rest',
        titles=['Four towers under the corners of a card: north-west 4, north-east 8, south-west 3, south-east 5 coins',
                'The edge of a plate of radius 12 and a ruler that touches it. The gaps at 4 and at 8 centimetres are drawn',
                'A pond with four inner poles at 0. The south bank has 16, the other banks have 0',
                'A round pond with an island. Circles for the numbers 0, 2.5, 5, 7.5 and 10 lie farther and farther apart']),
    'vi': dict(
        coins='đồng', card='tấm bìa', north='B', ruler='cái thước', edge='mép đĩa', t='quãng t', gap='khe hở', touch='chỗ chạm', south='phía nam, bờ ấm', start='lúc đầu', island='đảo', rest='khi đã yên',
        titles=['Bốn chồng xu dưới bốn góc tấm bìa: tây bắc 4, đông bắc 8, tây nam 3, đông nam 5 đồng',
                'Mép cái đĩa bán kính 12 và cái thước chạm vào mép. Có vẽ khe hở ở quãng 4 và 8 xentimét',
                'Cái ao có bốn cọc phía trong mang số 0. Bờ nam mang số 16, các bờ kia mang số 0',
                'Cái ao tròn có hòn đảo. Các đường tròn mang số 0, 2,5, 5, 7,5 và 10 càng ra ngoài càng thưa']),
}


def towers(t, num):
    s = Sheet(700, 360)
    s.rect(240, 60, 230, 230, SAND, INK, 1.8, r=4)
    s.text(355, 182, t['card'], size=17)
    for name, (x, y) in dict(NW=(240, 60), NE=(470, 60), SW=(240, 290), SE=(470, 290)).items():
        s.dot(x, y, COIN, 34)
        s.ring(x, y, 34, 34, INK, 1.5, '')
        s.text(x, y + 8, TOWERS[name], bold=True, size=24)
        west = name.endswith('W')
        s.text(x + (-46 if west else 46), y + 6, t['coins'], at='end' if west else 'start', size=15)
    s.arrow(620, 130, 620, 60, INK, 2.5)
    s.text(620, 48, t['north'], bold=True)
    return s


def plate(t, num):
    s = Sheet(700, 290)
    x0, y0, u = 200, 220, 42

    def at(way):
        return x0 + u * way, y0 - u * gap(way)
    ways = [k / 10 for k in range(-38, 97)]
    s.poly([at(w) for w in ways] + [(x0 + u * 9.6, 10), (x0 - u * 3.8, 10)], SAND, opacity=.8)
    s.curve([at(w) for w in ways], INK, 4)
    s.rect(x0 - 170, y0, 620, 34, '#f0dfae', '#8a6d3b', 1.5)
    for k in range(-4, 11):
        s.line(x0 + u * k, y0, x0 + u * k, y0 + (14 if k % 2 == 0 else 8), '#8a6d3b', 1.5)
    for k in (0, 2, 4, 6, 8):
        s.text(x0 + u * k, y0 + 29, k, size=14)
    for k in (4, 8):
        s.line(*at(k), x0 + u * k, y0, ORANGE, 4)
    s.dot(x0, y0, BLUE, 6)
    s.text(x0, y0 - 16, t['touch'], size=15)
    s.text(x0 + u * 8 + 12, y0 - 60, t['gap'], ORANGE, at='start', bold=True)
    s.text(x0 + u * 4 + 12, y0 - 7, t['gap'], ORANGE, at='start', bold=True, size=14)
    s.text(x0 + u * 3.2, 70, t['edge'], size=16)
    s.text(x0 + u * 5, y0 + 58, f"{t['t']} (cm)", size=15)
    s.text(x0 - 110, y0 + 23, t['ruler'], size=15)
    return s


def pond(t, num):
    s = Sheet(700, 400)
    side, x0, y0 = 84, 182, 20
    for r in range(4):
        for c in range(4):
            bank_c, bank_r = c in (0, 3), r in (0, 3)
            if bank_c and bank_r:
                continue
            x, y = x0 + c * side + 4, y0 + r * side + 4
            value = 16 if r == 3 else 0
            s.rect(x, y, 76, 76, ORANGE if value else '#fff', r=2 if bank_c or bank_r else 10, opacity=.55 if value else 1)
            s.rect(x, y, 76, 76, 'none', GREY if bank_c or bank_r else BLUE, 1.2 if bank_c or bank_r else 3.5, r=2 if bank_c or bank_r else 10)
            s.text(x + 38, y + 46, value, bold=not (bank_c or bank_r), size=22)
    s.text(x0 + 2 * side, y0 + 4 * side + 24, t['south'], GREY, size=15)
    return s


def round_pond(t, num):
    s = Sheet(700, 400)
    cx, cy, u = 300, 200, 46
    for value in (10, 7.5, 5, 2.5, 0):
        r = exp(value * log(4) / 10)
        s.dot(cx, cy, '#fff', u * r)
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{u * r:.1f}" fill="{ORANGE}" fill-opacity="{.06 + .05 * value}"/>')
        s.ring(cx, cy, u * r, u * r, ORANGE if value == 5 else INK, 4 if value == 5 else 1.5, '')
    s.dot(cx, cy, SAND, u - 1)
    s.text(cx, cy + 6, t['island'], size=15)

    for k, value in enumerate((10, 7.5, 5, 2.5, 0)):
        r = exp(value * log(4) / 10)
        x, y = cx + u * r * sqrt(1 - (.9 - .22 * k)**2), cy - u * r * (.9 - .22 * k)
        s.line(x, y, 520, 60 + 62 * k, GREY, 1.2)
        bank = f'   (r = {round(r)})' if value in (0, 10) else ''
        s.text(530, 65 + 62 * k, num(value, 0 if value % 1 == 0 else 1) + bank, at='start', bold=value == 5)
    return s


def draw(lang, t, num):
    assert R == 12
    for n, (picture, title) in enumerate(zip((towers, plate, pond, round_pond), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
