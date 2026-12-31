"""The six pictures of F1 3.3: the ferry, the four nights, the three planks from the far bank, the two one-way bridges, the ropes, what lies on what."""
import runpy
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both

B = runpy.run_path(str(Path(__file__).resolve().parent.parent/'bridge.py'))
Stack, cliff, grass, ponver, PLANK, EDGE = (B[k] for k in ('Stack', 'cliff', 'grass', 'ponver', 'PLANK', 'EDGE'))

TEXT = {
    'en': dict(
        given='GIVEN', wanted='WANTED', p='n² is even', q='n is even', np='not: n² is not even', nq='not: n is not even',
        nights=['rain, wet', 'rain, dry', 'no rain, wet', 'no rain, dry'], first='Red: forbidden by "if rain, then wet" and by "if dry, then no rain"', conv='Grey: forbidden by "if wet, then rain", but it happens',
        steps=['n is odd', 'n² is odd', 'n² is not even'], hold='no hold', oliver="Oliver's bridge: n = 2k", alice="Alice's bridge: from the other side",
        gap='hole', short='shorter than 1 m', long='1 m or longer', two='2 metres',
        stack=[('If n² is even, then n is even', 'the order'), ('If n is not even, then n² is not even', 'three planks'), ('Contrapositive', 'both sentences forbid the same'), ('Odd times odd is odd', 'proved in 3.2'), ('The four nights', 'logic, Chapter 1')],
        titles=['A gorge with a rope across. Alice hangs in the basket, Oliver stands on the near bank with a round thing in his hand',
                'Four small pictures of a deck: with rain and wet, with rain and dry, wet without rain and with a pail, dry without rain',
                'On the near bank lies a smooth ball. From the far bank three planks lead back to the near bank',
                'Two bridges between the same two banks. An arrow goes to the left on the first and to the right on the second',
                'Above: two ropes shorter than 1 metre leave a hole. Below: a short and a long rope reach across',
                'The order lies on the three planks and on the rule of the contrapositive. These lie on 3.2 and on the four nights']),
    'vi': dict(
        given='ĐÃ CHO', wanted='CẦN CÓ', p='n² chẵn', q='n chẵn', np='phủ định: n² không chẵn', nq='phủ định: n không chẵn',
        nights=['mưa, ướt', 'mưa, khô', 'không mưa, ướt', 'không mưa, khô'], first='Đỏ: bị cấm bởi "nếu mưa thì ướt" và bởi "nếu khô thì không mưa"', conv='Xám: bị cấm bởi "nếu ướt thì mưa", nhưng vẫn xảy ra',
        steps=['n lẻ', 'n² lẻ', 'n² không chẵn'], hold='không có chỗ nắm', oliver='Cầu của Oliver: n = 2k', alice='Cầu của Alice: từ bờ bên kia',
        gap='hở', short='ngắn hơn 1 m', long='từ 1 m trở lên', two='2 mét',
        stack=[('Nếu n² chẵn thì n chẵn', 'đơn đặt hàng'), ('Nếu n không chẵn thì n² không chẵn', 'ba tấm ván'), ('Mệnh đề phản đảo', 'hai câu cùng cấm một điều'), ('Lẻ nhân lẻ ra lẻ', 'đã chứng minh ở 3.2'), ('Bốn kiểu đêm', 'logic, Chương 1')],
        titles=['Hẻm núi có dây chăng ngang. Alice ngồi trong giỏ, Oliver đứng ở bờ bên này, tay cầm một vật tròn',
                'Bốn hình nhỏ vẽ mặt cầu: mưa và ướt, mưa và khô, ướt mà không mưa vì có xô nước, khô và không mưa',
                'Bờ bên này có một quả cầu nhẵn. Từ bờ bên kia có ba tấm ván dẫn về bờ bên này',
                'Hai cây cầu nối cùng hai bờ. Cây thứ nhất có mũi tên sang trái, cây thứ hai có mũi tên sang phải',
                'Ở trên: hai sợi dây ngắn hơn 1 mét để lại khoảng hở. Ở dưới: một sợi ngắn và một sợi dài thì tới được',
                'Đơn đặt hàng nằm trên ba tấm ván và trên quy tắc về mệnh đề phản đảo. Bên dưới là 3.2 và bốn kiểu đêm']),
}


def ball(s, x, y, r=20):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#cfd6df" stroke="{INK}" stroke-width="1.8"/><circle cx="{x-r*.35}" cy="{y-r*.35}" r="{r*.22}" fill="#fff"/>')


def ferry(s, t, num):
    cliff(s, 10, 150, 200, 120)
    cliff(s, 490, 150, 200, 120, -1)
    grass(s, 10, 208, 149)
    grass(s, 492, 690, 149)
    s.text(100, 188, t['given'], bold=True)
    s.text(100, 216, t['p'], size=18)
    s.text(600, 188, t['wanted'], bold=True)
    s.text(600, 216, t['q'], size=18)
    s.line(160, 148, 160, 26, EDGE, 7)
    s.line(540, 148, 540, 26, EDGE, 7)
    s.path('M160 32 Q350 60 540 32', stroke=INK, width=2.5)
    s.line(372, 46, 346, 112, INK, 2)
    s.line(372, 46, 398, 112, INK, 2)
    s.add(person('alice', 372, 142, .78, 1, 30))
    s.path('M338 110 L406 110 L398 150 L346 150 Z', stroke=EDGE, width=2.5, fill=PLANK)
    for y in (122, 134):
        s.line(341, y, 403, y, EDGE, 1.3)
    s.add(person('oliver', 80, 148, .9, 1, 5))
    ball(s, 126, 72, 14)


def nights(s, t, num):
    for i, words in enumerate(t['nights']):
        x, rain, wet = 14+171*i, i in (0, 1), i in (0, 2)
        s.rect(x, 12, 158, 150, '#f3f6fa', GREY, 1.4, r=8)
        if rain:
            s.path(f'M{x+46} 54 a16 16 0 0 1 6 -30 a22 22 0 0 1 42 -2 a17 17 0 0 1 12 32 Z', stroke='#77818f', width=1.5, fill='#c4ccd6')
            for k in range(5):
                s.line(x+50+13*k, 60, x+45+13*k, 76, BLUE, 2.4)
        s.rect(x+20, 104, 118, 14, '#8fb6df' if wet else PLANK, '#2a6fbb' if wet else EDGE, 2, r=2)
        s.rect(x+30, 118, 10, 16, EDGE)
        s.rect(x+118, 118, 10, 16, EDGE)
        if wet:
            for k in (46, 78, 110):
                s.path(f'M{x+k} 122 q-5 8 0 11 q5 -3 0 -11', stroke=BLUE, width=1, fill=BLUE)
        if i == 2:
            s.path(f'M{x+58} 78 L{x+88} 70 L{x+92} 94 L{x+70} 100 Z', stroke=INK, width=1.8, fill='#b9bec6')
            s.path(f'M{x+62} 97 q-8 -2 -14 6', stroke=BLUE, width=4)
        s.text(x+79, 154, words, bold=True, size=15)
        if i in (1, 2):
            c = '#c62828' if i == 1 else GREY
            s.line(x+10, 20, x+148, 136, c, 5)
            s.line(x+148, 20, x+10, 136, c, 5)
    s.text(350, 192, t['first'], colour='#c62828', bold=True)
    s.text(350, 218, t['conv'], colour='#5f6670', bold=True)


def three(s, t, num):
    cliff(s, 10, 130, 200, 120)
    cliff(s, 490, 130, 200, 120, -1)
    grass(s, 10, 208, 129)
    grass(s, 492, 690, 129)
    ball(s, 60, 106)
    s.text(14, 74, t['hold'], at='start', size=15, colour='#5f6670')
    s.text(100, 166, t['p'], bold=True)
    s.text(100, 196, t['np'], size=15)
    s.text(600, 166, t['q'], bold=True)
    s.text(600, 196, t['nq'], size=15)
    for i, words in enumerate(t['steps'][::-1]):
        x, w = ((180, 138), (320, 96), (418, 96))[i]
        s.rect(x, 112, w, 24, PLANK, EDGE, 2, r=3)
        s.text(x+w/2, 129, f'{3-i}. {words}', bold=True, size=14)
    s.arrow(490, 92, 224, 92, ORANGE, 4, head=14)
    s.add(person('alice', 596, 128, .85, -1, 0))


def one_way(s, t, num):
    for y, words, left, colour in ((40, t['oliver'], True, BLUE), (156, t['alice'], False, ORANGE)):
        s.rect(20, y, 150, 60, '#d3cec5', '#a59e92', 2)
        s.rect(530, y, 150, 60, '#d3cec5', '#a59e92', 2)
        s.text(95, y+36, t['p'], bold=True)
        s.text(605, y+36, t['q'], bold=True)
        s.rect(164, y+22, 372, 18, PLANK, EDGE, 2, r=3)
        a, b = (520, 180) if left else (180, 520)
        s.arrow(a, y+31, b, y+31, colour, 5, head=15)
        s.text(350, y+6, words, bold=True, size=16)


def ropes(s, t, num):
    a, b = 130, 570
    for y, first, second in ((60, .8, .75), (160, .6, 1.5)):
        s.rect(20, y-22, a-20, 58, '#d3cec5', '#a59e92', 2)
        s.rect(b, y-22, 110, 58, '#d3cec5', '#a59e92', 2)
        m = (b-a)/2
        reach = a+(first+second)*m
        knot = a+first*m
        s.line(a, y, knot, y, BLUE, 7)
        s.line(knot, y, min(reach, b+22), y, ORANGE, 7)
        s.dot(knot, y, INK, 7)
        s.text((a+knot)/2, y+28, t['short'], size=15)
        s.text((knot+min(reach, b))/2, y+28, t['short'] if second < 1 else t['long'], size=15)
        if reach < b:
            s.line(reach, y, b, y, '#c62828', 3, '5 6')
            s.text((reach+b)/2, y-14, t['gap'], colour='#c62828', bold=True)
    s.size(a, 20, b, 20)
    s.text((a+b)/2, 12+30, t['two'], bold=True, size=15)


def lies(s, t, num):
    p, w = Stack(s), t['stack']
    p.put('claim', 350, 12, 330, *w[0], kind='top')
    p.put('work', 188, 116, 336, *w[1])
    p.put('rule', 530, 116, 290, *w[2])
    p.put('odd', 188, 220, 260, *w[3], kind='rock')
    p.put('night', 530, 220, 260, *w[4], kind='rock')
    p.on('claim', 'work', 'rule')
    p.on('work', 'odd')
    p.on('rule', 'night')
    p.draw()


PICTURES = [(ferry, 282), (nights, 234), (three, 262), (one_way, 232), (ropes, 212), (lies, 290)]


def draw(lang, t, num):
    for n, (picture, high) in enumerate(PICTURES):
        s = Sheet(700, high)
        picture(s, t, num)
        s.save(f'{n+1:02d}', lang, t['titles'][n])


both(draw, TEXT)
