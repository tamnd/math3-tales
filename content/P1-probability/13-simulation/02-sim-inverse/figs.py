"""The pictures of P1 13.2: two curves, the stairs, reading backwards, the reason, the bars, the Sunday curve, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EVENING, served, wait, wait_ready

TEXT = {
    'en': dict(
        minutes='minutes', guests='served, of 100', house='the house', oliver='Oliver', height='height', wait='min',
        up='at most 0.632', border='border: 10 minutes', count='guests', law='expected', pot='the pot is ready',
        titles=['Two curves over the minutes 0 to 40. The straight line of Oliver reaches 100 guests at 20 minutes, the curve of the house is at 86 there',
                'Ten people on a rising staircase, with waiting times 0.5, 1.6, 2.9, 4.3, 6.0, 8.0, 10.5, 13.9, 19.0 and 30.0 minutes',
                'The curve of the served guests. A line at the height 0.2294 meets it over 2.6 minutes, a line at 0.7712 over 14.7 minutes',
                'The same curve with a border at 10 minutes. The heights from 0 to 0.632 are coloured, and they lead to times left of the border',
                'Bars of two minutes that fall from left to right, with the expected line on them',
                'The curve for Sundays jumps to 0.25 at the time 0. A line at 0.2294 meets the jump, a line at 0.7712 meets the curve over 11.9 minutes',
                'The road of the tale in six steps'],
        road=[('One hundred guests', 'half an hour later: 95'), ('Stretch it', 'right mean, wrong law'), ('The stairs', 'choose a guest'),
              ('Look down', 'height becomes time'), ('One border', 'the chance is right'), ('A jump', 'one value, own chance')]),
    'vi': dict(
        minutes='phút', guests='đã có trà, trên 100', house='khách sạn', oliver='Oliver', height='độ cao', wait='phút',
        up='không quá 0,632', border='mốc 10 phút', count='số khách', law='dự kiến', pot='trà có sẵn',
        titles=['Hai đường trên trục phút từ 0 đến 40. Đường thẳng của Oliver đạt 100 khách ở phút 20, lúc ấy đường cong của khách sạn mới ở 86',
                'Mười người trên một cầu thang đi lên, thời gian đợi là 0,5, 1,6, 2,9, 4,3, 6,0, 8,0, 10,5, 13,9, 19,0 và 30,0 phút',
                'Đường cong của số khách đã có trà. Đường ngang ở độ cao 0,2294 gặp đường cong tại 2,6 phút, đường ở 0,7712 gặp tại 14,7 phút',
                'Vẫn đường cong ấy với một mốc ở 10 phút. Các độ cao từ 0 đến 0,632 được tô màu, chúng dẫn đến những thời điểm bên trái mốc',
                'Các cột rộng hai phút thấp dần từ trái sang phải, trên đó có đường dự kiến',
                'Đường cong của Chủ nhật nhảy lên 0,25 tại phút 0. Đường ở 0,2294 gặp bước nhảy, đường ở 0,7712 gặp đường cong tại 11,9 phút',
                'Con đường của truyện qua sáu bước'],
        road=[('Một trăm khách', 'nửa giờ sau: 95 người'), ('Kéo giãn', 'chỉ đúng trung bình'), ('Cầu thang', 'chọn một vị khách'),
              ('Nhìn xuống', 'độ cao thành thời gian'), ('Một mốc', 'xác suất khớp'), ('Bước nhảy', 'một giá trị, một xác suất')]),
}
X0, Y0, UX, UY = 90, 330, 14, 2.7


def axes(s, t, num, heights=True):
    """Minutes 0 to 40 and heights 0 to 1 (or 0 to 100 guests)."""
    s.line(X0, Y0, X0 + 40 * UX + 18, Y0, GREY, 1.5)
    s.line(X0, Y0, X0, Y0 - 100 * UY - 12, GREY, 1.5)
    for m in range(0, 41, 5):
        s.line(X0 + m * UX, Y0, X0 + m * UX, Y0 + 5, GREY, 1.5)
        s.text(X0 + m * UX, Y0 + 22, m, GREY, size=14)
    for h in range(0, 101, 20):
        if h:
            s.line(X0, Y0 - h * UY, X0 + 40 * UX, Y0 - h * UY, PALE, 1)
        s.text(X0 - 10, Y0 - h * UY + 5, num(h / 100, 1) if heights else h, GREY, at='end', size=14)
    s.text(X0 + 20 * UX, Y0 + 46, t['minutes'], size=15)
    s.text(X0 - 40, Y0 - 100 * UY - 20, t['height'] if heights else t['guests'], at='start', size=15)


def at(m, h):
    return X0 + m * UX, Y0 - 100 * h * UY


def tea(s, start=0.0, colour=BLUE):
    s.curve([at(k / 4, start + (1 - start) * served(k / 4)) for k in range(161)], colour, 3)


def compare(t, num):
    s = Sheet(700, 392)
    axes(s, t, num, heights=False)
    tea(s)
    s.curve([at(0, 0), at(20, 1), at(40, 1)], ORANGE, 3)
    s.text(*[a + b for a, b in zip(at(15, .75), (-12, -8), strict=True)], t['oliver'], bold=True, at='end')
    s.text(*[a + b for a, b in zip(at(25, served(25)), (6, 28), strict=True)], t['house'], bold=True, at='start')
    return s


def stairs(t, num):
    s = Sheet(700, 400)
    cast = ['clara', 'edmund', 'nell', 'officer', 'dealer', 'bernard', 'sorrel', 'boris', 'magnus', 'clara']
    for k in range(10):
        x, y = 22 + 66 * k, 330 - 22 * k
        s.rect(x, y, 66, 352 - y, SAND, INK, 1.3)
        s.add(kit.person(cast[k], x + 33, y - 1, s=.62))
        s.text(x + 33, y + 17, num(wait((k + .5) / 10), 1), bold=True, size=15)
    s.text(55, 376, t['wait'], size=15)
    return s


def read(s, num, u, m, colour, under=0):
    x, y = at(m, u)
    if m:
        s.arrow(X0, y, x - 3, y, colour, 2.5)
        s.arrow(x, y, x, Y0 - 3, colour, 2.5)
        s.dot(x, y, colour, 5)
    s.text(X0 + 39 if under == 0 else x + 12, y - 9 if under == 0 else y + 6, num(u, 4), bold=True, size=15, at='start' if under else 'middle')
    s.text(x + 8, Y0 - 10, num(m, 1), bold=True, size=15, at='start')


def backwards(t, num):
    s = Sheet(700, 392)
    axes(s, t, num)
    tea(s)
    read(s, num, .2294, wait(.2294), ORANGE, 1)
    read(s, num, .7712, wait(.7712), INK)
    return s


def reason(t, num):
    s = Sheet(700, 392)
    axes(s, t, num)
    x, y = at(10, served(10))
    s.rect(X0, y, x - X0, Y0 - y, ORANGE, opacity=.13)
    tea(s)
    s.line(X0, Y0, X0, y, ORANGE, 8)
    s.line(x, Y0, x, y, INK, 2, '6 5')
    s.line(X0, y, x, y, INK, 2, '6 5')
    s.dot(x, y, INK, 5)
    s.text(X0 + 12, y - 10, t['up'], at='start', bold=True, size=15)
    s.text(x + 10, Y0 - 12, t['border'], at='start', bold=True, size=15)
    for u in (.12, .3, .47):
        m = wait(u)
        s.arrow(X0 + 6, at(0, u)[1], at(m, u)[0] - 2, at(0, u)[1], BLUE, 1.6, head=8)
        s.arrow(*at(m, u), at(m, u)[0], Y0 - 2, BLUE, 1.6, head=8)
    return s


def bars(t, num):
    s = Sheet(700, 370)
    x0, y0, ux, uy = 70, 310, 14, 1.35
    counts = [sum(2 * k < m <= 2 * k + 2 for m in EVENING) for k in range(20)]
    for v in (50, 100, 150):
        s.line(x0, y0 - v * uy, x0 + 40 * ux, y0 - v * uy, PALE, 1)
        s.text(x0 - 10, y0 - v * uy + 5, v, GREY, at='end', size=14)
    for k, c in enumerate(counts):
        s.rect(x0 + 2 * k * ux + 1.5, y0 - c * uy, 2 * ux - 3, c * uy, BLUE, opacity=.55)
    s.curve([(x0 + (2 * k + 1) * ux, y0 - 1000 * (served(2 * k + 2) - served(2 * k)) * uy) for k in range(20)], ORANGE, 3)
    s.line(x0, y0, x0 + 40 * ux + 12, y0, GREY, 1.5)
    for m in range(0, 41, 10):
        s.text(x0 + m * ux, y0 + 21, m, GREY, size=14)
    s.text(x0 + 20 * ux, y0 + 44, t['minutes'], size=15)
    s.text(x0 - 30, 28, t['count'], at='start', size=15)
    s.line(450, 90, 480, 90, ORANGE, 3)
    s.text(490, 95, t['law'], at='start', size=15)
    return s


def sunday(t, num):
    s = Sheet(700, 392)
    axes(s, t, num)
    tea(s, .25)
    s.line(X0, Y0, X0, at(0, .25)[1], ORANGE, 8)
    s.dot(*at(0, .25), ORANGE, 7)
    y = at(0, .2294)[1]
    s.arrow(X0 + 38, at(0, .1)[1] - 4, X0 + 12, at(0, .1)[1] - 4, INK, 1.8, head=9)
    s.text(X0 + 44, at(0, .1)[1] + 1, t['pot'], at='start', bold=True, size=15)
    s.line(X0, y, X0 + 74, y, INK, 2, '5 4')
    s.text(X0 + 80, y + 5, num(.2294, 4), bold=True, size=15, at='start')
    read(s, num, .7712, wait_ready(.7712), INK)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((compare, stairs, backwards, reason, bars, sunday, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
