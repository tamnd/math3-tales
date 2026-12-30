import os
import sys
from math import cos, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import alice, meet, oliver, ratio, rise, speed_ratio

RUST, SNOW, SKY = '#a8492e', '#eef3f5', '#dbe8ee'

TEXT = {
    'en': dict(
        post='the post', zero='0 metres, 0 seconds', hers='Alice: 4t', his='Oliver', half='half as steep', seconds='seconds after the post', metres='metres',
        ways='distances', speeds='speeds', quotient='quotient', start='start', after=['after 1 second', 'after 0.1 second', 'after 0.01 second'],
        rope='2 m', arcs=['20 cm', '40 cm'], rises=['1 cm', '4 cm'], real='(x² + 1)/(x + 1)', slopes='2x/1, the slopes', right='true limit 1', wrong='not the limit',
        steps=[('0/0', 'says nothing'), ('A little later', 'the quotient goes to ½'), ('The speeds', '2 against 4'),
               ('The instant c', 'shut in, goes along'), ('Twice', 'then read backwards'), ('Check first', 'is it 0/0? is there a limit?')],
        titles=['A framed photograph: two ponies with their noses at the same post, each with a sledge behind it',
                'The distances 4t and 4 times the root of 1 plus t minus 1 near the start, and the line 2t close to the second one',
                'Three bars from the start to t, with the instant c at about half of each',
                'A swing at the angles 0.1 and 0.2 radians, its seat one and four centimetres above its lowest place',
                'The curve of the quotient goes through the height 1 at the place 1, the quotient of the slopes through the height 2',
                'The steps of the tale in six boxes']),
    'vi': dict(
        post='cột mốc', zero='0 mét, 0 giây', hers='Alice: 4t', his='Oliver', half='dốc bằng một nửa', seconds='giây sau cột mốc', metres='mét',
        ways='quãng đường', speeds='vận tốc', quotient='thương', start='xuất phát', after=['sau 1 giây', 'sau 0,1 giây', 'sau 0,01 giây'],
        rope='2 m', arcs=['20 cm', '40 cm'], rises=['1 cm', '4 cm'], real='(x² + 1)/(x + 1)', slopes='2x/1, hai hệ số góc', right='giới hạn thật 1', wrong='không phải giới hạn',
        steps=[('0/0', 'chẳng nói lên điều gì'), ('Muộn hơn một chút', 'thương dần đến ½'), ('Hai vận tốc', '2 so với 4'),
               ('Thời điểm c', 'bị nhốt, phải đi theo'), ('Hai lần', 'rồi đọc ngược lại'), ('Kiểm tra trước', 'có 0/0 không? có giới hạn?')],
        titles=['Một tấm ảnh trong khung: hai con ngựa nhỏ có mũi ở ngang cùng một cột mốc, sau mỗi con là một chiếc xe trượt',
                'Quãng đường 4t và 4 lần căn của 1 cộng t trừ 1 ở gần lúc xuất phát, và đường thẳng 2t sát đường thứ hai',
                'Ba thanh từ lúc xuất phát đến t, thời điểm c nằm ở khoảng giữa mỗi thanh',
                'Cái xích đu ở góc 0,1 và 0,2 radian, chỗ ngồi cao hơn điểm thấp nhất một và bốn xentimét',
                'Đường cong của thương đi qua độ cao 1 tại chỗ 1, thương của hai hệ số góc đi qua độ cao 2',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def pony(s, x, y, k=1.0):
    """A small horse that looks to the right; (x, y) is the ground under it."""
    coat = '#7a5a3a'
    for dx in (-24, -15, 15, 24):
        s.line(x + dx * k, y - 26 * k, x + (dx + (3 if dx > 0 else -2)) * k, y, coat, 5.5 * k)
    s.add(f'<ellipse cx="{x}" cy="{y - 34 * k:.1f}" rx="{31 * k:.1f}" ry="{14 * k:.1f}" fill="{coat}"/>')
    s.poly([(x + 14 * k, y - 38 * k), (x + 31 * k, y - 66 * k), (x + 41 * k, y - 60 * k), (x + 30 * k, y - 30 * k)], coat, coat, 3)
    s.poly([(x + 30 * k, y - 67 * k), (x + 37 * k, y - 68 * k), (x + 55 * k, y - 54 * k), (x + 50 * k, y - 48 * k), (x + 36 * k, y - 53 * k)], coat, coat, 3)
    s.poly([(x + 31 * k, y - 68 * k), (x + 33 * k, y - 77 * k), (x + 37 * k, y - 68 * k)], coat)
    s.path(f'M{x + 27 * k} {y - 68 * k}Q{x + 12 * k} {y - 62 * k} {x + 10 * k} {y - 44 * k}', stroke=INK, width=4 * k)
    s.path(f'M{x - 30 * k} {y - 38 * k}Q{x - 44 * k} {y - 30 * k} {x - 40 * k} {y - 14 * k}', stroke=INK, width=4 * k)
    s.dot(x + 40 * k, y - 60 * k, '#fff', 1.6)


def sledge(s, x, y, who, k=1.0):
    """A sledge with one driver; (x, y) is the middle of its runner."""
    s.path(f'M{x - 34 * k} {y - 9 * k}V{y}H{x + 30 * k}Q{x + 44 * k} {y} {x + 44 * k} {y - 14 * k}', stroke=INK, width=2.5)
    s.rect(x - 38 * k, y - 16 * k, 72 * k, 7 * k, '#b08a5b', INK, 1.2)
    s.add(kit.person(who, x, y - 16 * k, .5 * k, arm=10))


def photo(t, num):
    s = Sheet(700, 330)
    s.rect(60, 14, 580, 302, '#b08a5b', INK, 2, 4)
    s.rect(80, 34, 540, 262, '#fff', INK, 1.5)
    s.rect(92, 46, 516, 200, SKY)
    s.rect(92, 128, 516, 118, SNOW)
    s.line(470, 240, 470, 70, '#7a5a3a', 6)
    s.rect(414, 54, 112, 30, '#fff', INK, 1.5, 4)
    s.text(470, 75, t['post'], bold=True, size=16)
    for who, y in (('alice', 150), ('oliver', 238)):
        s.line(110, y, 590, y, '#cfdbe0', 5)
        pony(s, 429, y - 2, .76)
        sledge(s, 316, y - 2, who, .95)
        s.line(352, y - 22, 408, y - 26, INK, 1.5)
    s.text(350, 278, t['zero'], italic=True, size=18)
    return s


def ways(t, num):
    s = Sheet(700, 330)
    p = Plane(90, 280, 520, 58)
    s.arrow(90, 280, 668, 280, GREY, 1.5, head=8)
    s.arrow(90, 280, 90, 26, GREY, 1.5, head=8)
    s.text(100, 30, t['metres'], at='start', size=15)
    s.text(668, 322, t['seconds'], at='end', size=15)
    for y in (0, 1, 2, 3, 4):
        s.text(78, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
        s.line(85, p(0, y)[1], 90, p(0, y)[1], GREY, 1.5)
    for x in (0, .1, .5, 1):
        s.text(p(x, 0)[0], 300, num(x), GREY, size=14)
        s.line(p(x, 0)[0], 280, p(x, 0)[0], 285, GREY, 1.5)
    s.line(*p(0, 0), *p(1, alice(1)), ORANGE, 3.5)
    s.line(*p(0, 0), *p(1, 2), INK, 2, '8 6')
    s.curve([p(k / 50, oliver(k / 50)) for k in range(51)], BLUE, 3.8)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(.62, 0)[0], p(0, 2.95)[1], t['hers'], ORANGE, at='end', bold=True)
    s.text(p(.8, 0)[0], p(0, 1.95)[1], t['half'], at='end', size=16)
    s.text(p(.84, 0)[0], p(0, .85)[1], t['his'], BLUE, bold=True)
    return s


def shut(t, num):
    s = Sheet(700, 290)
    s.text(150, 28, t['start'], bold=True)
    for k, time in enumerate((1, .1, .01)):
        y = 74 + 76 * k
        c = meet(time)
        assert abs(ratio(time) - speed_ratio(c)) < 1e-12
        x = 150 + 340 * c / time
        s.rect(150, y - 9, 340, 18, SAND, INK, 1.5)
        s.text(140, y + 6, '0', at='end', size=16)
        s.text(500, y + 6, f'{num(time)}', at='start', size=16)
        s.dot(x, y, ORANGE, 9)
        s.text(x, y + 32, 'c = ' + num(c, 4), at='middle', size=16)
        s.text(690, y + 6, f'{num(ratio(time), 4)}', BLUE, at='end', bold=True, size=17)
        s.text(330, y - 18, t['after'][k], size=15)
    s.text(690, 28, t['quotient'], BLUE, at='end', bold=True)
    s.text(500, 28, 't', at='start', bold=True, italic=True)
    return s


def swing(t, num):
    s = Sheet(700, 420)
    x0, y0, r = 230, 40, 330
    s.line(150, 40, 310, 40, '#7a5a3a', 9)
    seat = [(x0 + r * sin(a), y0 + r * cos(a)) for a in (0, .1, .2)]
    s.curve([(x0 + r * sin(k / 40 - .12), y0 + r * cos(k / 40 - .12)) for k in range(17)], GREY, 1.5)
    for k, (x, y) in enumerate(seat):
        s.line(x0, y0, x, y, INK if k else GREY, 2.5, None if k else '6 5')
        s.dot(x, y, RUST if k else GREY, 8)
    s.text(x0 - 14, 210, t['rope'], at='end')
    # the lower end once more, the heights drawn larger than the distances
    s.rect(370, 128, 316, 280, '#fff', INK, 1.5, 6)
    assert abs(rise(.2) - .04) < 2e-4
    q = Plane(430, 340, 420, 2600)
    s.line(390, 340, 672, 340, GREY, 1.5, '6 5')
    s.curve([q(2 * sin(a / 100), rise(a / 100)) for a in range(0, 25)], GREY, 2)
    for a, lift, arc in ((.1, t['rises'][0], t['arcs'][0]), (.2, t['rises'][1], t['arcs'][1])):
        x, y = q(2 * sin(a), rise(a))
        s.line(x, 340, x, y, ORANGE, 3.5)
        s.dot(x, y, RUST, 8)
        s.text(x - 10, y - 12, lift, ORANGE, at='end', bold=True)
        s.text(x, 364, arc, size=16)
    s.dot(*q(0, 0), GREY, 8)
    s.text(430, 364, '0', size=16)
    return s


def breakfast(t, num):
    s = Sheet(700, 340)
    p = Plane(110, 290, 230, 82)
    s.arrow(110, 290, 668, 290, GREY, 1.5, head=8)
    s.arrow(110, 290, 110, 24, GREY, 1.5, head=8)
    s.text(676, 295, 'x', at='start', size=15, italic=True)
    for y in (0, 1, 2, 3):
        s.text(98, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
        s.line(105, p(0, y)[1], 110, p(0, y)[1], GREY, 1.5)
    for x in (0, 1, 2):
        s.text(p(x, 0)[0], 312, num(x), GREY, size=14)
        s.line(p(x, 0)[0], 290, p(x, 0)[0], 295, GREY, 1.5)
    s.line(*p(1, 0), *p(1, 2), GREY, 1.5, '4 5')
    s.line(*p(0, 0), *p(1.52, 3.04), ORANGE, 3)
    s.curve([p(k / 50, ((k / 50) ** 2 + 1) / (k / 50 + 1)) for k in range(111)], BLUE, 3.8)
    s.dot(*p(1, 1), BLUE, 7)
    s.dot(*p(1, 2), ORANGE, 7)
    s.text(p(1, 0)[0] + 14, p(0, 1)[1] + 30, t['right'], BLUE, at='start', bold=True)
    s.text(p(1, 0)[0] - 16, p(0, 2)[1] - 4, t['wrong'], ORANGE, at='end', bold=True)
    s.text(p(1.55, 0)[0], p(0, 1.75)[1], t['real'], at='start', size=16)
    s.text(p(1.45, 0)[0] + 16, p(0, 2.8)[1], t['slopes'], at='start', size=16)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [photo, ways, shut, swing, breakfast, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
