"""The seven pictures of the kingdom that cannot be cut. The curve of the water comes from sums.py."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import COLD, HOT, WARM, halving, water

DASH = '7 5'
KING = ('bernard', dict(coat='#9b2f3f', hair='#e9e6de'))

TEXT = {
    'en': dict(west='west part', east='east part', b='B', small='a smaller room', key_open='dashed edge: open, the edge does not belong to it', key_closed='solid edge: closed, the edge belongs to it',
               if_w='If E is west', if_e='If E is east', elder="elder child's door", younger="younger child's door", goes='still west here', sooner='east already here',
               hall='hall', cup='cupboard', c1='Hall and cupboard', c2='Two rooms', c3='Three rooms', one='connected', cut='a separation', no='no separation',
               obs='Observatory', his='House of History', corr='corridor', with_c='With the corridor: one piece', without='Without it: two sets, each open and closed',
               common='A common place', edge='A place at the edge', p='p', a='A', blue='The flag of the common place decides for both sets.', pt='Each room round p has somebody of A in it.',
               time='time', temp='temperature', deg='°C', below='below 50', above='above 50', here='exactly 50',
               titles=['A kingdom with a border from north to south. A baker lives on the border and each room round him has places on both sides', 'A road from the west to the east, and two cases for the place where the first stretch ends',
                       'Three small countries with the bubbles that are their open sets', 'Two houses with a corridor and the same two houses without it', 'Two connected sets with a common point, and a set with a point at its edge',
                       'A curve of the temperature that goes from 20 to 80 degrees and passes 50', 'The steps of the tale'],
               road=[('Four wishes', 'two open parts'), ('The baker', 'each line fails'), ('The road', 'no place for E'), ('Connected', 'no separation'), ('Flag test', 'one colour only'), ('Kettle', 'no value is skipped')]),
    'vi': dict(west='phần phía tây', east='phần phía đông', b='B', small='một khoảng nhỏ hơn', key_open='viền đứt: tập mở, không kể đường viền', key_closed='viền liền: tập đóng, kể cả đường viền',
               if_w='Nếu E thuộc phía tây', if_e='Nếu E thuộc phía đông', elder='cửa nhà người con lớn', younger='cửa nhà người con nhỏ', goes='chỗ này vẫn là tây', sooner='chỗ này đã là đông',
               hall='sảnh', cup='tủ', c1='Sảnh và tủ', c2='Hai phòng', c3='Ba phòng', one='liên thông', cut='một cách chia', no='không chia được',
               obs='Đài thiên văn', his='Nhà lịch sử', corr='hành lang', with_c='Có hành lang: một mảnh', without='Không có: hai tập, tập nào cũng vừa mở vừa đóng',
               common='Một chỗ chung', edge='Một chỗ ở mép', p='p', a='A', blue='Cờ ở chỗ chung quyết định cho cả hai tập.', pt='Quanh p, khoảng nào cũng có người của A.',
               time='thời gian', temp='nhiệt độ', deg='°C', below='dưới 50', above='trên 50', here='đúng 50',
               titles=['Vương quốc có đường biên từ bắc xuống nam. Bác thợ bánh ở ngay trên đường biên, khoảng nào quanh bác cũng có chỗ ở cả hai phía', 'Con đường từ tây sang đông, và hai trường hợp cho chỗ mà chặng đầu kết thúc',
                       'Ba xứ nhỏ cùng những bong bóng là các tập mở', 'Hai ngôi nhà khi có hành lang và khi không có hành lang', 'Hai tập liên thông có một điểm chung, và một tập có một điểm ở mép',
                       'Đường nhiệt độ đi từ 20 lên 80 độ và qua mức 50', 'Các bước của câu chuyện'],
               road=[('Bốn điều ước', 'hai phần đều mở'), ('Bác thợ bánh', 'vạch nào cũng hỏng'), ('Con đường', 'E không có chỗ'), ('Liên thông', 'không chia được'), ('Phép thử cờ', 'chỉ có một màu'), ('Ấm nước', 'không nhảy cóc')]),
}


def crown(s, x, y, k=1.0):
    pts = [(-15, 0), (-17, -17), (-8, -8), (0, -20), (8, -8), (17, -17), (15, 0)]
    s.poly([(x + k * a, y + k * b) for a, b in pts], '#e3b23c', INK, 1.3)


def king(s, x, y, k=1.0, look=1, arm=None):
    s.add(kit.person(KING, x, y, k, look, arm))
    crown(s, x, y - 131 * k, k)


def flag(s, x, y, colour, k=1.0):
    s.line(x, y, x, y - 30 * k, INK, 1.8)
    s.poly([(x, y - 30 * k), (x + 18 * k, y - 24 * k), (x, y - 18 * k)], colour)
    s.dot(x, y, INK, 2.5)


def blob(cx, cy, rx, ry, wave, n=90):
    return [(cx + (rx + wave * sin(5 * a) + wave * cos(3 * a)) * cos(a), cy + (ry + wave * sin(4 * a)) * sin(a)) for a in (2 * pi * i / n for i in range(n))]


def border(t, num):
    s = Sheet(700, 370)
    land = blob(300, 165, 200, 128, 9)
    for name, x, colour in (('w', 0, BLUE), ('e', 300, ORANGE)):
        s.add(f'<clipPath id="land-{name}"><rect x="{x}" y="0" width="{300 if x == 0 else 400}" height="370"/></clipPath>')
        s.poly(land, colour, opacity=.16)
        s.body[-1] = f'<g clip-path="url(#land-{name})">{s.body[-1]}</g>'
    s.poly(land, stroke=INK, width=2.5)
    top, bottom = min(p[1] for p in land if abs(p[0] - 300) < 12), max(p[1] for p in land if abs(p[0] - 300) < 12)
    s.line(300, top, 300, bottom, INK, 2.5)
    for r in (62, 28):
        s.add(f'<circle cx="300" cy="165" r="{r}" fill="#fff" fill-opacity=".55" stroke="{INK}" stroke-width="2" stroke-dasharray="{DASH}"/>')
    s.line(300, 103, 300, 227, INK, 2.5)
    s.dot(300, 165, INK, 11, t['b'])
    s.text(178, 175, t['west'], bold=True)
    s.text(436, 175, t['east'], bold=True)
    s.line(320, 145, 520, 62, GREY, 1.2)
    s.text(526, 60, t['small'], at='start', size=15)
    s.line(90, 325, 140, 325, INK, 2.5, DASH)
    s.text(150, 330, t['key_open'], at='start', size=15)
    s.line(90, 351, 140, 351, INK, 2.5)
    s.text(150, 356, t['key_closed'], at='start', size=15)
    king(s, 610, 300, 1.0, -1, 20)
    return s


def stretch(t, num):
    s = Sheet(700, 330)
    for row, (title, note, colour, side) in enumerate(((t['if_w'], t['goes'], BLUE, 1), (t['if_e'], t['sooner'], ORANGE, -1))):
        y, e = 90 + 160 * row, 455
        s.text(24, y - 56, title, at='start', bold=True)
        s.line(80, y, 620, y, PALE, 12)
        s.line(80, y, e - (side < 0) * 34, y, BLUE, 6)
        s.line(e, y, e + side * 34, y, colour, 6)
        s.add(f'<ellipse cx="{e}" cy="{y}" rx="44" ry="26" fill="{colour}" fill-opacity=".14" stroke="{INK}" stroke-width="2" stroke-dasharray="{DASH}"/>')
        s.dot(80, y, BLUE, 8)
        s.dot(620, y, ORANGE, 8)
        s.dot(e, y, colour, 11, 'E')
        s.text(24, y + 38, t['elder'], at='start', size=14)
        s.text(676, y + 38, t['younger'], at='end', size=14)
        s.line(e + side * 26, y - 6, e + side * 60, y - 40, GREY, 1.2)
        s.text(e + side * 64, y - 42, note, at='start' if side > 0 else 'end', size=15)
    return s


def countries(t, num):
    s = Sheet(700, 270)

    def bubble(x, y, rx, ry, colour):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{colour}" fill-opacity=".12" stroke="{INK}" stroke-width="1.8" stroke-dasharray="{DASH}"/>')
    s.text(120, 28, t['c1'], bold=True)
    bubble(120, 120, 100, 64, BLUE)
    bubble(80, 120, 34, 34, BLUE)
    s.dot(80, 112, INK, 5)
    s.dot(165, 112, INK, 5)
    s.text(80, 138, 'H')
    s.text(165, 138, 'C')
    s.text(120, 215, t['no'], size=15)
    s.text(120, 238, t['one'], size=15, bold=True)
    s.text(350, 28, t['c2'], bold=True)
    bubble(350, 120, 100, 64, BLUE)
    bubble(306, 120, 34, 34, BLUE)
    bubble(394, 120, 34, 34, BLUE)
    s.dot(306, 112, INK, 5)
    s.dot(394, 112, INK, 5)
    s.text(306, 138, 'H')
    s.text(394, 138, 'C')
    s.line(350, 46, 350, 194, ORANGE, 3)
    s.text(350, 215, t['cut'], size=15)
    s.text(350, 238, '{H} | {C}', size=15, bold=True)
    s.text(580, 28, t['c3'], bold=True)
    bubble(580, 118, 106, 72, BLUE)
    bubble(552, 152, 70, 29, BLUE)
    bubble(520, 152, 24, 21, BLUE)
    bubble(634, 92, 24, 21, BLUE)
    s.add(f'<ellipse cx="577" cy="122" rx="92" ry="26" fill="{BLUE}" fill-opacity=".06" stroke="{INK}" stroke-width="1.8" stroke-dasharray="{DASH}" transform="rotate(-28 577 122)"/>')
    for x, y, name in ((520, 158, '1'), (598, 160, '2'), (634, 98, '3')):
        s.text(x, y, name, bold=True)
    s.path('M560 40 Q604 100 664 160', stroke=ORANGE, width=3)
    s.text(580, 215, t['cut'], size=15)
    s.text(580, 238, '{1, 2} | {3}', size=15, bold=True)
    return s


def houses(t, num):
    s = Sheet(700, 400)
    for y, corridor in ((50, True), (240, False)):
        s.text(350, y - 18, t['with_c'] if corridor else t['without'], bold=True)
        fill = (GREY, GREY) if corridor else (BLUE, ORANGE)
        if corridor:
            s.path(f'M90 {y}H280V{y + 48}H420V{y}H610V{y + 120}H420V{y + 72}H280V{y + 120}H90Z', GREY, INK, 2.5, .15)
            s.text(350, y + 42, t['corr'], size=15)
        else:
            s.rect(90, y, 190, 120, fill[0], INK, 2.5, opacity=.18)
            s.rect(420, y, 190, 120, fill[1], INK, 2.5, opacity=.18)
        s.text(185, y + 28, t['obs'], bold=True)
        s.text(515, y + 28, t['his'], bold=True)
        for x in (185, 515):
            s.add(f'<circle cx="{x}" cy="{y + 78}" r="26" fill="#fff" fill-opacity=".7" stroke="{INK}" stroke-width="2" stroke-dasharray="{DASH}"/>')
            s.dot(x, y + 78, INK, 5)
    return s


def build(t, num):
    s = Sheet(700, 270)
    s.text(175, 26, t['common'], bold=True)
    s.add(f'<ellipse cx="115" cy="130" rx="90" ry="58" fill="{BLUE}" fill-opacity=".13" stroke="{INK}" stroke-width="2.5"/>',
          f'<ellipse cx="265" cy="130" rx="60" ry="76" fill="{BLUE}" fill-opacity=".13" stroke="{INK}" stroke-width="2.5"/>')
    for x, y in ((60, 140), (110, 115), (130, 170), (262, 95), (280, 150), (255, 192)):
        flag(s, x, y, BLUE)
    flag(s, 205, 138, BLUE, 1.35)
    s.dot(205, 138, INK, 6)
    s.text(175, 246, t['blue'], size=14)
    s.text(525, 26, t['edge'], bold=True)
    s.path('M400 190 C370 90 430 60 500 74 C560 86 600 100 604 136 C604 190 560 200 500 200 C450 206 410 214 400 190Z', BLUE, 'none', 2, .13)
    s.path('M400 190 C370 90 430 60 500 74 C560 86 600 100 604 136 C604 190 560 200 500 200 C450 206 410 214 400 190Z', stroke=INK, width=2.5, extra=f'stroke-dasharray="{DASH}"')
    for x, y in ((430, 130), (470, 175), (520, 120), (540, 180)):
        flag(s, x, y, BLUE)
    s.add(f'<circle cx="604" cy="136" r="34" fill="#fff" fill-opacity=".4" stroke="{INK}" stroke-width="1.8" stroke-dasharray="{DASH}"/>')
    flag(s, 604, 136, BLUE, 1.2)
    s.dot(604, 136, INK, 6)
    s.text(622, 158, t['p'], bold=True)
    s.text(412, 172, t['a'], bold=True)
    s.text(525, 246, t['pt'], size=14)
    return s


def kettle(t, num):
    s = Sheet(700, 330)
    x0, y0, w, k = 110, 285, 500, 2.9

    def at(u):
        return x0 + w * u, y0 - k * (water(u) - 5)
    m = halving(water, WARM, 0, 1)
    fifty = y0 - k * (WARM - 5)
    s.arrow(x0, y0, x0 + w + 40, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, 40, GREY, 1.5, head=8)
    s.line(x0, fifty, x0 + w + 20, fifty, INK, 1.8, '2 6')
    s.curve([at(i / 200) for i in range(201) if i / 200 <= m] + [at(m)], BLUE, 4)
    s.curve([at(m)] + [at(i / 200) for i in range(201) if i / 200 > m], ORANGE, 4)
    for v in (COLD, WARM, HOT):
        s.text(x0 - 12, y0 - k * (v - 5) + 5, f'{v} {t["deg"]}', at='end', size=15)
    s.dot(*at(0), BLUE, 6)
    s.dot(*at(1), ORANGE, 6)
    s.dot(*at(m), INK, 7)
    s.text(at(m)[0] - 12, fifty - 14, t['here'], at='end', bold=True)
    s.text(270, 268, t['below'], at='start')
    s.text(300, 70, t['above'], at='start')
    s.text(x0 + w + 40, y0 + 24, t['time'], at='end', size=15)
    s.text(x0, 28, t['temp'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((border, stretch, countries, houses, build, kettle, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
